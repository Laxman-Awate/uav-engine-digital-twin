"""Degradation prediction - Predict engine degradation over time"""
import numpy as np
from sklearn.linear_model import LinearRegression


class DegradationPredictor:
    """Predicts engine degradation trajectory"""
    
    def __init__(self):
        self.health_index_model = LinearRegression()
        self.is_trained = False
    
    def train(self, time_steps: np.ndarray, health_indices: np.ndarray):
        """Train degradation model
        
        Args:
            time_steps: Time values (hours of operation)
            health_indices: Corresponding health index values
        """
        X = time_steps.reshape(-1, 1)
        self.health_index_model.fit(X, health_indices)
        self.is_trained = True
    
    def predict_degradation(self, current_time: float, forecast_hours: int = 100) -> dict:
        """Predict degradation trajectory"""
        if not self.is_trained:
            return {"error": "Model not trained"}
        
        future_times = np.arange(current_time, current_time + forecast_hours)
        health_predictions = self.health_index_model.predict(future_times.reshape(-1, 1))
        
        return {
            "times": future_times.tolist(),
            "health_indices": np.clip(health_predictions, 0, 100).tolist(),
            "degradation_rate": float(self.health_index_model.coef_[0])
        }
    
    def estimate_end_of_life(self, current_time: float, current_health: float, critical_threshold: float = 20) -> float:
        """Estimate time to end of life"""
        if not self.is_trained or abs(self.health_index_model.coef_[0]) < 0.001:
            return float('inf')
        
        # Calculate time for health to reach critical threshold
        if self.health_index_model.coef_[0] >= 0:
            return float('inf')  # Health is not degrading
        
        time_to_eol = (critical_threshold - current_health) / self.health_index_model.coef_[0]
        return max(0, current_time + time_to_eol)
    
    def get_degradation_rate(self) -> float:
        """Get current degradation rate (health index points per hour)"""
        if self.is_trained:
            return float(self.health_index_model.coef_[0])
        return 0.0


degradation_predictor = DegradationPredictor()
