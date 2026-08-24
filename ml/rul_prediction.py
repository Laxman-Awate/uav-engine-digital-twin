"""RUL prediction - Predict Remaining Useful Life"""
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler


class RULPredictor:
    """Predicts Remaining Useful Life of engine"""
    
    def __init__(self):
        self.model = GradientBoostingRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def train(self, X: np.ndarray, y: np.ndarray):
        """Train RUL prediction model
        
        Args:
            X: Feature matrix
            y: RUL values in hours
        """
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled, y)
        self.is_trained = True
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Predict RUL"""
        if not self.is_trained:
            return np.full(len(X), 1000)  # Default 1000 hours
        
        X_scaled = self.scaler.transform(X)
        predictions = self.model.predict(X_scaled)
        
        # Ensure predictions are positive and reasonable
        return np.clip(predictions, 1, 10000)
    
    def predict_confidence(self, X: np.ndarray) -> np.ndarray:
        """Get prediction confidence based on model uncertainty"""
        if not self.is_trained:
            return np.full(len(X), 0.5)
        
        # Use prediction variance as confidence measure
        X_scaled = self.scaler.transform(X)
        
        # Get predictions from individual trees
        predictions = np.array([tree.predict(X_scaled) for tree in self.model.estimators_])
        variance = np.var(predictions, axis=0)
        
        # Convert variance to confidence (higher variance = lower confidence)
        confidence = 1 / (1 + variance)
        return confidence
    
    def get_rul_category(self, rul_hours: float) -> str:
        """Categorize RUL"""
        if rul_hours > 500:
            return "good"
        elif rul_hours > 200:
            return "fair"
        elif rul_hours > 50:
            return "poor"
        else:
            return "critical"


rul_predictor = RULPredictor()
