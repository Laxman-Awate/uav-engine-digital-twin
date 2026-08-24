"""Anomaly detection - Detect anomalous engine behavior"""
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler


class AnomalyDetector:
    """Detects anomalies in engine telemetry data"""
    
    def __init__(self, contamination: float = 0.05):
        self.model = IsolationForest(contamination=contamination, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def train(self, X: np.ndarray):
        """Train anomaly detection model"""
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled)
        self.is_trained = True
    
    def detect(self, X: np.ndarray) -> np.ndarray:
        """Detect anomalies in new data"""
        if not self.is_trained:
            return np.zeros(len(X), dtype=bool)
        
        X_scaled = self.scaler.transform(X)
        predictions = self.model.predict(X_scaled)
        # Predictions: -1 for anomaly, 1 for normal
        return predictions == -1
    
    def get_anomaly_scores(self, X: np.ndarray) -> np.ndarray:
        """Get anomaly scores for samples"""
        if not self.is_trained:
            return np.zeros(len(X))
        
        X_scaled = self.scaler.transform(X)
        return -self.model.score_samples(X_scaled)
    
    def predict_probability(self, X: np.ndarray) -> np.ndarray:
        """Get anomaly probability for samples"""
        scores = self.get_anomaly_scores(X)
        # Convert scores to probabilities using sigmoid-like function
        return 1 / (1 + np.exp(-scores))


anomaly_detector = AnomalyDetector()
