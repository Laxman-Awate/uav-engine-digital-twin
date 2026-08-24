"""Fault prediction - Predict engine faults"""
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler


class FaultPredictor:
    """Predicts imminent engine faults"""
    
    FAULT_TYPES = ["overheating", "injector_fault", "lubrication_fault", "sensor_drift"]
    
    def __init__(self):
        self.models = {}
        self.scaler = StandardScaler()
        self.is_trained = False
        
        # Initialize one classifier per fault type
        for fault_type in self.FAULT_TYPES:
            self.models[fault_type] = RandomForestClassifier(n_estimators=100, random_state=42)
    
    def train(self, X: np.ndarray, y: dict):
        """Train fault prediction models
        
        Args:
            X: Feature matrix
            y: Dict with fault_type -> binary labels
        """
        X_scaled = self.scaler.fit_transform(X)
        
        for fault_type, labels in y.items():
            if fault_type in self.models:
                self.models[fault_type].fit(X_scaled, labels)
        
        self.is_trained = True
    
    def predict(self, X: np.ndarray) -> dict:
        """Predict fault probabilities"""
        if not self.is_trained:
            return {ft: np.zeros(len(X)) for ft in self.FAULT_TYPES}
        
        X_scaled = self.scaler.transform(X)
        predictions = {}
        
        for fault_type, model in self.models.items():
            predictions[fault_type] = model.predict_proba(X_scaled)[:, 1]
        
        return predictions
    
    def get_primary_fault(self, X: np.ndarray) -> str:
        """Get the most likely fault type"""
        predictions = self.predict(X)
        
        max_prob = -1
        primary_fault = None
        
        for fault_type, probs in predictions.items():
            if probs.max() > max_prob:
                max_prob = probs.max()
                primary_fault = fault_type
        
        return primary_fault if max_prob > 0.5 else "healthy"


fault_predictor = FaultPredictor()
