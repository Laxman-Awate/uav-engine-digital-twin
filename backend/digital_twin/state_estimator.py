"""State estimator - Estimates engine state from noisy sensor data"""
import numpy as np
from scipy import stats


class StateEstimator:
    """Estimates true engine state from sensor measurements"""
    
    def __init__(self):
        self.estimated_state = {}
        self.measurement_history = []
        self.window_size = 10
    
    def add_measurement(self, measurement: dict):
        """Add new sensor measurement"""
        self.measurement_history.append(measurement)
        if len(self.measurement_history) > self.window_size:
            self.measurement_history.pop(0)
    
    def estimate_state(self):
        """Estimate state using statistical methods"""
        if not self.measurement_history:
            return {}
        
        estimated = {}
        for key in self.measurement_history[0].keys():
            values = [m[key] for m in self.measurement_history if key in m]
            if values:
                # Use median for robustness to outliers
                estimated[key] = float(np.median(values))
        
        return estimated
    
    def get_uncertainty(self, parameter: str):
        """Get uncertainty estimate for a parameter"""
        values = [m[parameter] for m in self.measurement_history if parameter in m]
        if values:
            return float(np.std(values))
        return 0.0


state_estimator = StateEstimator()
