"""Mission risk - Assess mission risk in real-time"""
import numpy as np


class MissionRiskAssessor:
    """Assesses mission risk based on engine health and conditions"""
    
    def __init__(self):
        self.risk_factors = {}
    
    def assess_risk(self, engine_health: float, rul_hours: float, fault_probability: float, 
                   environmental_factor: float = 1.0) -> dict:
        """Assess overall mission risk
        
        Args:
            engine_health: Health index (0-100)
            rul_hours: Remaining useful life in hours
            fault_probability: Probability of fault (0-1)
            environmental_factor: Environmental risk factor (1.0 = nominal)
        """
        
        # Calculate component risks
        health_risk = self._calculate_health_risk(engine_health)
        rul_risk = self._calculate_rul_risk(rul_hours)
        fault_risk = fault_probability
        
        # Combine risks
        overall_risk = self._combine_risks([health_risk, rul_risk, fault_risk]) * environmental_factor
        overall_risk = np.clip(overall_risk, 0, 1)
        
        return {
            "overall_risk": float(overall_risk),
            "risk_level": self._get_risk_level(overall_risk),
            "component_risks": {
                "health_risk": float(health_risk),
                "rul_risk": float(rul_risk),
                "fault_risk": float(fault_risk)
            },
            "mission_recommendation": self._get_recommendation(overall_risk)
        }
    
    def _calculate_health_risk(self, health: float) -> float:
        """Calculate risk from engine health"""
        if health > 80:
            return 0.1
        elif health > 60:
            return 0.3
        elif health > 40:
            return 0.6
        else:
            return 0.95
    
    def _calculate_rul_risk(self, rul_hours: float) -> float:
        """Calculate risk from limited RUL"""
        if rul_hours > 500:
            return 0.05
        elif rul_hours > 200:
            return 0.2
        elif rul_hours > 50:
            return 0.6
        else:
            return 0.95
    
    def _combine_risks(self, risks: list) -> float:
        """Combine multiple risk factors"""
        if not risks:
            return 0.0
        # Use maximum risk (conservative approach)
        return max(risks)
    
    def _get_risk_level(self, risk: float) -> str:
        """Get risk level label"""
        if risk < 0.2:
            return "low"
        elif risk < 0.4:
            return "moderate"
        elif risk < 0.6:
            return "high"
        else:
            return "critical"
    
    def _get_recommendation(self, risk: float) -> str:
        """Get mission recommendation"""
        if risk < 0.2:
            return "Mission can proceed normally"
        elif risk < 0.4:
            return "Mission can proceed with caution"
        elif risk < 0.6:
            return "Mission not recommended; schedule maintenance"
        else:
            return "Mission prohibited; immediate maintenance required"


risk_assessor = MissionRiskAssessor()
