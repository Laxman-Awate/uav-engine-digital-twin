"""Telemetry generator - Generates realistic telemetry data"""
import numpy as np
from datetime import datetime


class TelemetryGenerator:
    """Generates realistic telemetry data from engine model"""
    
    def __init__(self):
        self.faults = {}
        self.noise_levels = {
            "temperature": 0.5,
            "rpm": 5,
            "vibration": 0.1,
            "oil_pressure": 0.2,
            "fuel_flow": 0.1
        }
    
    def generate(self, engine_state: dict) -> dict:
        """Generate telemetry data with noise"""
        telemetry = {
            "timestamp": datetime.utcnow().isoformat(),
            "engine_rpm": engine_state.get("rpm", 0) + np.random.normal(0, self.noise_levels["rpm"]),
            "temperature": engine_state.get("temperature", 25) + np.random.normal(0, self.noise_levels["temperature"]),
            "oil_pressure": engine_state.get("oil_pressure", 0) + np.random.normal(0, self.noise_levels["oil_pressure"]),
            "fuel_flow": engine_state.get("fuel_flow", 0) + np.random.normal(0, self.noise_levels["fuel_flow"]),
            "vibration": np.random.exponential(2),  # Vibration follows exponential distribution
            "exhaust_gas_temp": engine_state.get("temperature", 25) * 2 + np.random.normal(0, 2),
            "altitude": engine_state.get("altitude", 0),
            "airspeed": engine_state.get("airspeed", 0)
        }
        
        # Apply fault effects
        for fault_id, fault in self.faults.items():
            telemetry = self._apply_fault(telemetry, fault)
        
        return telemetry
    
    def _apply_fault(self, telemetry: dict, fault: dict) -> dict:
        """Apply fault effects to telemetry"""
        fault_type = fault.get("type", "")
        severity = fault.get("severity", 0)
        
        if fault_type == "overheating":
            telemetry["temperature"] += severity * 10
        elif fault_type == "injector_fault":
            telemetry["fuel_flow"] *= (1 - severity * 0.5)
        elif fault_type == "lubrication_fault":
            telemetry["oil_pressure"] *= (1 - severity * 0.3)
        
        return telemetry
    
    def inject_fault(self, fault_id: str, fault_type: str, severity: float):
        """Inject a fault into the generator"""
        self.faults[fault_id] = {
            "type": fault_type,
            "severity": np.clip(severity, 0, 1),
            "start_time": datetime.utcnow()
        }
    
    def remove_fault(self, fault_id: str):
        """Remove a fault"""
        if fault_id in self.faults:
            del self.faults[fault_id]


telemetry_generator = TelemetryGenerator()
