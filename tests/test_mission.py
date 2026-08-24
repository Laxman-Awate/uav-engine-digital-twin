"""Tests for mission module"""
import pytest
from mission.mission_engine import mission_engine
from mission.mission_risk import risk_assessor


def test_mission_engine_initialization():
    """Test mission engine initialization"""
    assert mission_engine is not None
    assert mission_engine.current_mission is None


def test_mission_risk_assessment():
    """Test mission risk assessment"""
    risk_result = risk_assessor.assess_risk(
        engine_health=80,
        rul_hours=500,
        fault_probability=0.1,
        environmental_factor=1.0
    )
    
    assert "overall_risk" in risk_result
    assert "risk_level" in risk_result
    assert "component_risks" in risk_result
    assert risk_result["overall_risk"] >= 0
    assert risk_result["overall_risk"] <= 1


def test_risk_level_classification():
    """Test risk level classification"""
    # High health, high RUL - low risk
    risk_low = risk_assessor.assess_risk(90, 1000, 0.05)
    assert risk_low["risk_level"] == "low"
    
    # Low health, low RUL - critical risk
    risk_critical = risk_assessor.assess_risk(20, 10, 0.9)
    assert risk_critical["risk_level"] == "critical"
