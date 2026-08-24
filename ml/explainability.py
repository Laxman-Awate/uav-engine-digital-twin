"""Explainability - Explain ML model predictions"""
import numpy as np
from typing import Dict, List


class ModelExplainer:
    """Provides explainability for ML model predictions"""
    
    def __init__(self):
        self.feature_importance = {}
    
    def explain_anomaly(self, sample: Dict, anomaly_score: float) -> Dict:
        """Explain anomaly detection result"""
        explanation = {
            "is_anomaly": anomaly_score > 0.5,
            "anomaly_score": float(anomaly_score),
            "contributing_factors": []
        }
        
        # Identify which parameters deviate from normal
        thresholds = {
            "temperature": (50, 95),
            "oil_pressure": (15, 60),
            "vibration": (0, 8),
            "engine_rpm": (0, 8500)
        }
        
        for param, (min_val, max_val) in thresholds.items():
            if param in sample:
                value = sample[param]
                if value < min_val or value > max_val:
                    deviation = min(
                        abs(value - min_val) / (min_val + 0.1) if value < min_val else 0,
                        abs(value - max_val) / (max_val + 0.1) if value > max_val else 0
                    )
                    explanation["contributing_factors"].append({
                        "parameter": param,
                        "value": value,
                        "normal_range": (min_val, max_val),
                        "contribution": float(deviation)
                    })
        
        return explanation
    
    def explain_fault_prediction(self, predictions: Dict, sample: Dict) -> Dict:
        """Explain fault prediction"""
        max_fault = max(predictions.items(), key=lambda x: x[1])[0] if predictions else "none"
        max_prob = predictions.get(max_fault, 0) if max_fault else 0
        
        return {
            "predicted_fault": max_fault,
            "confidence": float(max_prob),
            "all_predictions": {k: float(v) for k, v in predictions.items()},
            "risk_indicators": self._identify_risk_indicators(sample, max_fault)
        }
    
    def _identify_risk_indicators(self, sample: Dict, fault_type: str) -> List:
        """Identify parameters that indicate fault risk"""
        indicators = []
        
        fault_indicators = {
            "overheating": ["temperature"],
            "injector_fault": ["fuel_flow", "engine_rpm"],
            "lubrication_fault": ["oil_pressure", "vibration"]
        }
        
        for param in fault_indicators.get(fault_type, []):
            if param in sample:
                indicators.append({
                    "parameter": param,
                    "value": sample[param],
                    "relevance": "high"
                })
        
        return indicators
    
    def explain_rul(self, predicted_rul: float, confidence: float) -> Dict:
        """Explain RUL prediction"""
        return {
            "predicted_rul_hours": float(predicted_rul),
            "confidence": float(confidence),
            "urgency": self._get_rul_urgency(predicted_rul),
            "recommended_action": self._get_maintenance_recommendation(predicted_rul)
        }
    
    def _get_rul_urgency(self, rul_hours: float) -> str:
        """Get urgency level based on RUL"""
        if rul_hours > 500:
            return "low"
        elif rul_hours > 200:
            return "medium"
        elif rul_hours > 50:
            return "high"
        else:
            return "critical"
    
    def _get_maintenance_recommendation(self, rul_hours: float) -> str:
        """Get maintenance recommendation"""
        if rul_hours > 200:
            return "Continue normal operations"
        elif rul_hours > 50:
            return "Schedule maintenance within 2 weeks"
        else:
            return "Immediate maintenance required"


explainer = ModelExplainer()
