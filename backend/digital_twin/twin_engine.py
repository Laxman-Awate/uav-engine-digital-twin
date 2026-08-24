"""Twin engine - Main digital twin engine"""
import numpy as np
from datetime import datetime


class DigitalTwinEngine:
    """Main engine for digital twin operations"""
    
    def __init__(self):
        self.state = {}
        self.start_time = datetime.utcnow()
    
    def initialize_state(self):
        """Initialize engine state"""
        self.state = {
            "rpm": 0,
            "temperature": 25.0,
            "oil_pressure": 0,
            "fuel_flow": 0,
            "vibration": 0,
            "health_index": 100.0
        }
    
    def update_state(self, telemetry_data: dict):
        """Update engine state with telemetry data"""
        self.state.update(telemetry_data)
        return self.state
    
    def get_state(self):
        """Get current engine state"""
        return self.state
    
    def calculate_health_index(self):
        """Calculate overall health index"""
        temp = self.state.get("temperature", 0)
        vibration = self.state.get("vibration", 0)
        
        health = 100.0
        if temp > 80:
            health -= (temp - 80) * 0.5
        if vibration > 5.0:
            health -= (vibration - 5.0) * 2.0
        
        return max(0, min(100, health))


twin_engine = DigitalTwinEngine()
