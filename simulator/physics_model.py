"""Physics model - Physical laws governing engine behavior"""
import numpy as np


class PhysicsModel:
    """Represents physical laws for engine dynamics"""
    
    def __init__(self):
        self.g = 9.81  # Gravity
        self.air_density = 1.225  # kg/m3
        self.dt = 0.1  # Time step
    
    def calculate_thrust(self, rpm: float, altitude: float) -> float:
        """Calculate thrust from RPM and altitude"""
        air_density = self.air_density * np.exp(-altitude / 10500)  # Barometric formula
        
        # Simplified thrust calculation
        thrust = (rpm / 8000) * 500 * air_density / self.air_density  # 500N max thrust
        return max(0, thrust)
    
    def calculate_fuel_consumption(self, rpm: float, duration: float) -> float:
        """Calculate fuel consumption"""
        # Simplified fuel consumption: gallons per hour
        fuel_rate = (rpm / 8000) * 2  # 2 GPH at max RPM
        return fuel_rate * duration / 3600
    
    def calculate_cooling_rate(self, temperature: float, airspeed: float) -> float:
        """Calculate rate of temperature change due to cooling"""
        ambient_temp = 15
        h_conv = 10 + 0.05 * airspeed  # Convection coefficient
        
        cooling_rate = h_conv * (temperature - ambient_temp)
        return -cooling_rate
    
    def calculate_thermal_load(self, rpm: float) -> float:
        """Calculate heat generation from engine"""
        # Simplified: thermal load proportional to RPM
        thermal_load = (rpm / 8000) * 100  # kW at max RPM
        return thermal_load
    
    def update_temperature(self, current_temp: float, thermal_load: float, airspeed: float) -> float:
        """Update engine temperature based on thermal load and cooling"""
        cooling_rate = self.calculate_cooling_rate(current_temp, airspeed)
        temp_change = (thermal_load - cooling_rate) * self.dt / 100
        
        new_temp = current_temp + temp_change
        return max(15, new_temp)  # Minimum ambient temperature


physics_model = PhysicsModel()
