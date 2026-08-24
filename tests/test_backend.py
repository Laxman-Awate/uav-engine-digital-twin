"""Tests for backend"""
import pytest
from fastapi.testclient import TestClient
from backend.main import app


client = TestClient(app)


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "version" in data


def test_telemetry_current():
    """Test get current telemetry"""
    response = client.get("/api/telemetry/current")
    assert response.status_code == 200 or response.status_code == 404  # May be empty


def test_telemetry_history():
    """Test get telemetry history"""
    response = client.get("/api/telemetry/history?minutes=60")
    assert response.status_code == 200


def test_health_status():
    """Test get health status"""
    response = client.get("/api/diagnostics/health-status")
    assert response.status_code == 200
