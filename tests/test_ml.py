"""Tests for ML module"""
import pytest
import numpy as np
from ml.anomaly_detection import anomaly_detector
from ml.fault_prediction import fault_predictor
from ml.rul_prediction import rul_predictor


def test_anomaly_detector_initialization():
    """Test anomaly detector initialization"""
    assert anomaly_detector is not None
    assert not anomaly_detector.is_trained


def test_anomaly_detector_training():
    """Test anomaly detector training"""
    X = np.random.randn(100, 5)
    anomaly_detector.train(X)
    assert anomaly_detector.is_trained


def test_anomaly_detection():
    """Test anomaly detection"""
    X_normal = np.random.randn(10, 5)
    X_anomaly = np.ones((5, 5)) * 10  # Anomalous data
    
    anomaly_detector.train(X_normal)
    
    predictions = anomaly_detector.detect(X_anomaly)
    assert len(predictions) == 5


def test_fault_predictor_initialization():
    """Test fault predictor initialization"""
    assert fault_predictor is not None
    assert len(fault_predictor.models) > 0


def test_rul_predictor_initialization():
    """Test RUL predictor initialization"""
    assert rul_predictor is not None
    assert not rul_predictor.is_trained
