"""Engine model - Physical model of UAV engine"""
import numpy as np


class EngineModel:
    """Physical model of UAV engine"""
    
    def __init__(self):
        self.state = {
            "rpm": 0,
            "temperature": 25.0,
            "oil_pressure": 0,
            "fuel_flow": 0,
            "throttle": 0,
            "altitude": 0,
            "airspeed": 0
        }
        self.time = 0
        self.dt = 0.1  # Time step in seconds
    
    def update(self, throttle: float, altitude: float = 0, airspeed: float = 0) -> dict:
        """Update engine state based on control inputs"""
        self.state["throttle"] = np.clip(throttle, 0, 1)
        self.state["altitude"] = altitude
        self.state["airspeed"] = airspeed
        
        # Simple engine dynamics
        target_rpm = self.state["throttle"] * 8000  # Max RPM 8000
        self.state["rpm"] += (target_rpm - self.state["rpm"]) * 0.1 * self.dt
        
        # Temperature dynamics
        base_temp = 25 + self.state["rpm"] / 100
        self.state["temperature"] = base_temp + np.random.normal(0, 0.5)
        
        # Pressure dynamics
        self.state["oil_pressure"] = self.state["rpm"] / 100 + np.random.normal(0, 0.2)
        
        # Fuel flow
        self.state["fuel_flow"] = self.state["throttle"] * 10
        
        self.time += self.dt
        return self.state
    
    def get_state(self) -> dict:
        """Get current engine state"""
        return self.state.copy()


engine_model = EngineModel()
