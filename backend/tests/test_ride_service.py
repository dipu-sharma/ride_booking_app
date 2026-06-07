import unittest
from unittest.mock import MagicMock, AsyncMock, patch
from src.features.ride.service import RideService
from src.database.models.ride import Ride, RideStatus
from src.database.models.user import User
from fastapi import HTTPException
import datetime

class TestRideService(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.db = AsyncMock()
        self.service = RideService(self.db)
        # Mock repository
        self.service.repository = AsyncMock()

    async def test_accept_ride_success(self):
        # Setup mock ride
        mock_ride = Ride(
            id=1,
            pickup_lat=12.9716,
            pickup_lng=77.5946,
            status=RideStatus.REQUESTED
        )
        self.service.repository.get.return_value = mock_ride
        
        # Setup mock driver within 1km (at the same location)
        mock_driver = User(
            id=2,
            current_lat=12.9716,
            current_lng=77.5946
        )
        mock_result = MagicMock()
        mock_result.scalars.return_value.first.return_value = mock_driver
        self.db.execute.return_value = mock_result
        
        # Call accept_ride
        await self.service.accept_ride(ride_id=1, driver_id=2)
        
        # Verify update was called
        self.service.repository.update.assert_called_once()
        args, kwargs = self.service.repository.update.call_args
        self.assertEqual(kwargs['status'], RideStatus.ACCEPTED)
        self.assertEqual(kwargs['driver_id'], 2)

    async def test_accept_ride_too_far(self):
        # Setup mock ride
        mock_ride = Ride(
            id=1,
            pickup_lat=12.9716,
            pickup_lng=77.5946,
            status=RideStatus.REQUESTED
        )
        self.service.repository.get.return_value = mock_ride
        
        # Setup mock driver far away (Delhi)
        mock_driver = User(
            id=2,
            current_lat=28.6139,
            current_lng=77.2090
        )
        mock_result = MagicMock()
        mock_result.scalars.return_value.first.return_value = mock_driver
        self.db.execute.return_value = mock_result
        
        # Call accept_ride and expect 403
        with self.assertRaises(HTTPException) as cm:
            await self.service.accept_ride(ride_id=1, driver_id=2)
        
        self.assertEqual(cm.exception.status_code, 403)
        self.assertIn("Driver too far", cm.exception.detail)

    async def test_create_ride_generates_otp(self):
        ride_in = MagicMock()
        ride_in.dict.return_value = {
            "pickup_lat": 12.9716,
            "pickup_lng": 77.5946,
            "pickup_address": "Test Pickup",
            "dropoff_lat": 12.9816,
            "dropoff_lng": 77.6046,
            "dropoff_address": "Test Dropoff"
        }
        
        self.service.repository.create.side_effect = lambda x: x
        
        ride = await self.service.create_ride(rider_id=1, ride_in=ride_in)
        
        self.assertIsNotNone(ride.otp)
        self.assertEqual(len(ride.otp), 4)

    async def test_start_ride_valid_otp(self):
        mock_ride = Ride(id=1, driver_id=2, status=RideStatus.ACCEPTED, otp="1234")
        self.service.repository.get.return_value = mock_ride
        
        await self.service.start_ride(ride_id=1, driver_id=2, otp="1234")
        
        self.service.repository.update.assert_called_with(
            1, 
            status=RideStatus.IN_PROGRESS, 
            started_at=unittest.mock.ANY
        )

    async def test_start_ride_invalid_otp(self):
        mock_ride = Ride(id=1, driver_id=2, status=RideStatus.ACCEPTED, otp="1234")
        self.service.repository.get.return_value = mock_ride
        
        with self.assertRaises(HTTPException) as cm:
            await self.service.start_ride(ride_id=1, driver_id=2, otp="9999")
        
        self.assertEqual(cm.exception.status_code, 400)
        self.assertEqual(cm.exception.detail, "Invalid OTP")

if __name__ == '__main__':
    unittest.main()
