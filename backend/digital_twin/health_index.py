"""Health index calculator"""
import numpy as np


class HealthIndexCalculator:
    """Calculates engine health index from multiple parameters"""
    
    def __init__(self):
        self.thresholds = {
            "temperature_warning": 80,
            "temperature_critical": 95,
            "vibration_warning": 5.0,
            "vibration_critical": 8.0,
            "oil_pressure_low": 20,
            "fuel_flow_abnormal": 10
        }
    
    def calculate(self, telemetry: dict) -> float:
        """Calculate health index (0-100)"""
        health = 100.0
        
        # Temperature impact
        temp = telemetry.get("temperature", 70)
        if temp > self.thresholds["temperature_critical"]:
            health -= 30
        elif temp > self.thresholds["temperature_warning"]:
            health -= 10 * (temp - self.thresholds["temperature_warning"]) / 15
        
        # Vibration impact
        vibration = telemetry.get("vibration", 0)
        if vibration > self.thresholds["vibration_critical"]:
            health -= 30
        elif vibration > self.thresholds["vibration_warning"]:
            health -= 10 * (vibration - self.thresholds["vibration_warning"]) / 3.0
        
        # Oil pressure impact
        oil_pressure = telemetry.get("oil_pressure", 30)
        if oil_pressure < self.thresholds["oil_pressure_low"]:
            health -= 20
        
        return max(0, min(100, health))
    
    def get_health_status(self, health_index: float) -> str:
        """Get health status label"""
        if health_index >= 80:
            return "excellent"
        elif health_index >= 60:
            return "good"
        elif health_index >= 40:
            return "fair"
        elif health_index >= 20:
            return "poor"
        else:
            return "critical"


health_calculator = HealthIndexCalculator()
