"""Tests for simulator module"""
import pytest
from simulator.engine_model import engine_model
from simulator.telemetry_generator import telemetry_generator
from simulator.fault_injection import fault_injector


def test_engine_model_initialization():
    """Test engine model initialization"""
    state = engine_model.get_state()
    assert state["rpm"] == 0
    assert state["temperature"] >= 20


def test_engine_model_update():
    """Test engine model update"""
    engine_model.update(throttle=0.5, altitude=100, airspeed=30)
    state = engine_model.get_state()
    assert state["rpm"] > 0
    assert state["temperature"] > 25


def test_telemetry_generation():
    """Test telemetry generation"""
    engine_state = {"rpm": 5000, "temperature": 70, "oil_pressure": 50}
    telemetry = telemetry_generator.generate(engine_state)
    assert "timestamp" in telemetry
    assert "engine_rpm" in telemetry
    assert "temperature" in telemetry


def test_fault_injection():
    """Test fault injection"""
    fault_injector.inject_fault("fault1", "overheating", 0.8)
    effects = fault_injector.get_fault_effects(0)
    assert "overheating" in effects
    assert effects["overheating"] == 0.8
