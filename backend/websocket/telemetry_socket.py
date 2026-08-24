"""WebSocket handler for real-time telemetry streaming"""
from fastapi import WebSocket
from datetime import datetime
import json
import asyncio


class TelemetrySocket:
    def __init__(self):
        self.active_connections = []
    
    async def connect(self, websocket: WebSocket):
        """Accept a new WebSocket connection"""
        await websocket.accept()
        self.active_connections.append(websocket)
    
    async def disconnect(self, websocket: WebSocket):
        """Remove a WebSocket connection"""
        self.active_connections.remove(websocket)
    
    async def broadcast(self, data: dict):
        """Broadcast data to all connected clients"""
        for connection in self.active_connections:
            try:
                await connection.send_json(data)
            except Exception as e:
                print(f"Error broadcasting to client: {e}")
    
    async def handle_client(self, websocket: WebSocket):
        """Handle individual client connection"""
        await self.connect(websocket)
        try:
            while True:
                data = await websocket.receive_text()
                # Process incoming data if needed
                print(f"Received: {data}")
        except Exception as e:
            print(f"WebSocket error: {e}")
        finally:
            await self.disconnect(websocket)


telemetry_socket = TelemetrySocket()
