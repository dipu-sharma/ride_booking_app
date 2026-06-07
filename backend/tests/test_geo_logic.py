import unittest
from src.core.geo_utils import haversine

class TestGeoUtils(unittest.TestCase):
    def test_haversine_same_point(self):
        # Distance between same point should be 0
        self.assertEqual(haversine(12.9716, 77.5946, 12.9716, 77.5946), 0)

    def test_haversine_one_km(self):
        # Roughly 1km difference
        # 12.9716, 77.5946 to 12.9806, 77.5946 is ~1km
        dist = haversine(12.9716, 77.5946, 12.9806, 77.5946)
        self.assertAlmostEqual(dist, 1.0, delta=0.1)

    def test_haversine_far_away(self):
        # Bangalore to Delhi (~1700km)
        dist = haversine(12.9716, 77.5946, 28.6139, 77.2090)
        self.assertGreater(dist, 1700)
        self.assertLess(dist, 1800)

    def test_haversine_none(self):
        self.assertEqual(haversine(None, 77.5946, 12.9716, 77.5946), float('inf'))

if __name__ == '__main__':
    unittest.main()
