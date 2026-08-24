"""Sensor fusion - Combines multiple sensor inputs"""
import numpy as np


class SensorFusion:
    """Fuses data from multiple sensors for accurate state estimation"""
    
    def __init__(self):
        self.sensor_weights = {
            "temperature": 1.0,
            "vibration": 0.8,
            "oil_pressure": 0.9,
            "fuel_flow": 0.7,
            "rpm": 1.0
        }
    
    def fuse_sensors(self, sensor_data: dict) -> dict:
        """Fuse multiple sensor inputs"""
        fused_data = {}
        
        total_weight = sum(self.sensor_weights.values())
        
        for sensor, weight in self.sensor_weights.items():
            if sensor in sensor_data:
                normalized_weight = weight / total_weight
                fused_data[sensor] = {
                    "value": sensor_data[sensor],
                    "weight": normalized_weight,
                    "confidence": 0.9  # Placeholder confidence
                }
        
        return fused_data
    
    def get_fused_value(self, fused_data: dict) -> float:
        """Calculate weighted average of fused sensors"""
        if not fused_data:
            return 0.0
        
        total_weighted = 0.0
        total_weight = 0.0
        
        for sensor_info in fused_data.values():
            if "value" in sensor_info and "weight" in sensor_info:
                total_weighted += sensor_info["value"] * sensor_info["weight"]
                total_weight += sensor_info["weight"]
        
        if total_weight == 0:
            return 0.0
        
        return total_weighted / total_weight


sensor_fusion = SensorFusion()
