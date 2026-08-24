"""Fault injection - Tools for injecting faults into simulation"""
from datetime import datetime
from typing import Dict, List


class FaultInjector:
    """Manages fault injection for testing and validation"""
    
    FAULT_TYPES = {
        "overheating": {"temperature_increase": 20},
        "injector_fault": {"fuel_flow_reduction": 0.3},
        "lubrication_fault": {"oil_pressure_reduction": 0.4},
        "sensor_drift": {"measurement_bias": 0.1},
        "compressor_degradation": {"efficiency_loss": 0.2}
    }
    
    def __init__(self):
        self.active_faults = {}
    
    def inject_fault(self, fault_id: str, fault_type: str, severity: float, start_time: float = 0, duration: float = None):
        """Inject a fault at specified time"""
        if fault_type not in self.FAULT_TYPES:
            raise ValueError(f"Unknown fault type: {fault_type}")
        
        self.active_faults[fault_id] = {
            "type": fault_type,
            "severity": max(0, min(1, severity)),  # Clamp to [0, 1]
            "start_time": start_time,
            "duration": duration,
            "created_at": datetime.utcnow()
        }
    
    def remove_fault(self, fault_id: str):
        """Remove a fault"""
        if fault_id in self.active_faults:
            del self.active_faults[fault_id]
    
    def get_fault_effects(self, current_time: float) -> Dict:
        """Get combined effects of all active faults at current time"""
        effects = {}
        
        for fault_id, fault in list(self.active_faults.items()):
            # Check if fault is active at current time
            if current_time < fault["start_time"]:
                continue
            
            if fault["duration"] and current_time > fault["start_time"] + fault["duration"]:
                self.remove_fault(fault_id)
                continue
            
            fault_type = fault["type"]
            severity = fault["severity"]
            
            if fault_type not in effects:
                effects[fault_type] = 0
            
            effects[fault_type] += severity
        
        return effects
    
    def list_faults(self) -> List:
        """List all active faults"""
        return [{
            "fault_id": fid,
            "type": f["type"],
            "severity": f["severity"],
            "start_time": f["start_time"]
        } for fid, f in self.active_faults.items()]


fault_injector = FaultInjector()
