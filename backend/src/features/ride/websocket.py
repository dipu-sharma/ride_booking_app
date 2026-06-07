from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from typing import Dict, List
import json
import logging
from src.config.database import AsyncSessionLocal
from src.features.user.service import UserService
from src.features.user.schemas.user_schemas import DriverStatusUpdate

router = APIRouter()

# Connection manager to track active WebSockets
class ConnectionManager:
    def __init__(self):
        # {user_id: websocket}
        self.active_connections: Dict[int, WebSocket] = {}

    async def connect(self, websocket: WebSocket, user_id: int):
        await websocket.accept()
        self.active_connections[user_id] = websocket
        logging.info(f"User {user_id} connected via WebSocket")

    def disconnect(self, user_id: int):
        if user_id in self.active_connections:
            del self.active_connections[user_id]
            logging.info(f"User {user_id} disconnected")

    async def send_personal_message(self, message: dict, user_id: int):
        if user_id in self.active_connections:
            await self.active_connections[user_id].send_json(message)

manager = ConnectionManager()

@router.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: int):
    await manager.connect(websocket, user_id)
    try:
        while True:
            # Receive location updates from clients
            data = await websocket.receive_text()
            message = json.loads(data)
            
            # If driver sends location, update DB and relay to rider
            if message.get("type") == "location_update":
                lat = message.get("lat")
                lng = message.get("lng")
                
                # Persist location to DB
                async with AsyncSessionLocal() as db:
                    user_service = UserService(db)
                    await user_service.update_driver_status(
                        user_id, 
                        DriverStatusUpdate(is_available=True, current_lat=lat, current_lng=lng)
                    )
                    await db.commit()
                
                # Relay to target rider if exists
                target_rider_id = message.get("rider_id")
                if target_rider_id:
                    await manager.send_personal_message({
                        "type": "driver_location",
                        "lat": lat,
                        "lng": lng,
                        "driver_id": user_id
                    }, target_rider_id)
                    
    except WebSocketDisconnect:
        manager.disconnect(user_id)
