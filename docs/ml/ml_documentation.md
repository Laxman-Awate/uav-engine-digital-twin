# Machine Learning Documentation

## Overview

The ML module provides anomaly detection, fault prediction, and remaining useful life (RUL) prediction for UAV engines.

## Components

### 1. Data Preprocessing

**Module**: `preprocessing.py`

Handles data loading, cleaning, and normalization:
- Load CSV data files
- Handle missing values (forward fill, backward fill)
- Remove outliers using z-score method
- Normalize features to [0, 1]
- Standardize features (zero mean, unit variance)
- Create sequences for time-series models

**Example Usage**:
```python
from ml.preprocessing import preprocessor
import pandas as pd

# Load and preprocess data
data = preprocessor.load_data("data/engine_data.csv")
data_clean = preprocessor.handle_missing_values(data)
data_clean = preprocessor.remove_outliers(data_clean, ['temperature', 'rpm'])
X_normalized = preprocessor.normalize_features(data_clean, ['temperature', 'rpm', 'oil_pressure'])
```

### 2. Feature Engineering

**Module**: `feature_engineering.py`

Automatically generates features from raw sensor data:
- Rolling statistics (mean, std, min, max) with configurable windows
- Time derivatives (rate of change, acceleration)
- Interaction features between multiple sensors
- Ratio features

**Example Usage**:
```python
from ml.feature_engineering import feature_engineer

# Create engineered features
data_features = feature_engineer.create_all_features(data)
```

### 3. Anomaly Detection

**Module**: `anomaly_detection.py`

Uses Isolation Forest for unsupervised anomaly detection:
- Detects anomalies in engine telemetry
- Provides anomaly scores for samples
- Estimates probability of anomaly

**Key Methods**:
- `train(X)`: Train the model
- `detect(X)`: Detect anomalies (returns boolean array)
- `get_anomaly_scores(X)`: Get anomaly scores
- `predict_probability(X)`: Get anomaly probabilities

**Example Usage**:
```python
from ml.anomaly_detection import anomaly_detector
import numpy as np

# Train on normal data
normal_data = np.random.randn(1000, 5)
anomaly_detector.train(normal_data)

# Detect anomalies
test_data = np.random.randn(10, 5)
anomalies = anomaly_detector.detect(test_data)
scores = anomaly_detector.get_anomaly_scores(test_data)
```

### 4. Fault Prediction

**Module**: `fault_prediction.py`

Predicts specific fault types using Random Forest:
- Overheating
- Injector fault
- Lubrication fault
- Sensor drift

**Key Methods**:
- `train(X, y)`: Train fault models
- `predict(X)`: Get fault probabilities
- `get_primary_fault(X)`: Get most likely fault

**Fault Types**:
```
- "overheating": Engine temperature exceeds safe limits
- "injector_fault": Fuel injection system malfunction
- "lubrication_fault": Oil pressure or flow issues
- "sensor_drift": Sensor reading drift or bias
```

### 5. RUL Prediction

**Module**: `rul_prediction.py`

Predicts remaining useful life using Gradient Boosting:
- Estimates hours remaining before maintenance needed
- Provides confidence intervals
- Categorizes RUL into urgency levels

**RUL Categories**:
- `"good"`: > 500 hours
- `"fair"`: 200-500 hours
- `"poor"`: 50-200 hours
- `"critical"`: < 50 hours

**Example Usage**:
```python
from ml.rul_prediction import rul_predictor

# Train RUL model
training_features = np.random.randn(100, 10)
training_rul = np.random.rand(100) * 1000

rul_predictor.train(training_features, training_rul)

# Predict RUL
test_data = np.random.randn(5, 10)
rul_predictions = rul_predictor.predict(test_data)
confidence = rul_predictor.predict_confidence(test_data)
```

### 6. Degradation Prediction

**Module**: `degradation_prediction.py`

Models engine degradation over time:
- Fits linear degradation model
- Predicts health trajectory
- Estimates end-of-life

**Example Usage**:
```python
from ml.degradation_prediction import degradation_predictor

# Train on historical health index data
time_data = np.array([0, 100, 200, 300, 400, 500])
health_data = np.array([100, 95, 88, 78, 65, 50])

degradation_predictor.train(time_data, health_data)

# Predict future degradation
future_times = 500
degradation = degradation_predictor.predict_degradation(current_time=500, forecast_hours=100)
eol_time = degradation_predictor.estimate_end_of_life(500, 65)
```

### 7. Explainability

**Module**: `explainability.py`

Provides interpretable explanations for ML predictions:
- Explains anomaly detection results
- Identifies contributing factors to faults
- Provides maintenance recommendations
- Interprets RUL predictions

**Example Usage**:
```python
from ml.explainability import explainer

# Explain anomaly detection
sample = {"temperature": 95, "rpm": 7000, "vibration": 8}
anomaly_score = 0.75
explanation = explainer.explain_anomaly(sample, anomaly_score)

# Explain fault prediction
fault_predictions = {"overheating": 0.85, "injector_fault": 0.2}
fault_explanation = explainer.explain_fault_prediction(fault_predictions, sample)

# Explain RUL
rul_explanation = explainer.explain_rul(rul_hours=250, confidence=0.88)
```

## Model Training

### Training Data Format

Telemetry features should include:
- `engine_rpm`: Engine revolutions per minute
- `temperature`: Engine temperature (°C)
- `oil_pressure`: Oil pressure (psi)
- `fuel_flow`: Fuel flow rate (gal/hr)
- `vibration`: Vibration level
- `exhaust_gas_temp`: Exhaust gas temperature
- `altitude`: Flight altitude (meters)
- `airspeed`: Aircraft airspeed (m/s)

### Training Pipeline

1. Load data from CSV files in `data/` directory
2. Preprocess (handle missing values, remove outliers)
3. Engineer features
4. Split into train/test sets
5. Train models
6. Evaluate performance
7. Save trained models to `ml/models/`

## Sample Data

Sample datasets are located in `data/sample/`:
- `normal_engine.csv`: Normal engine operation
- `overheating.csv`: Overheating fault scenario
- `injector_fault.csv`: Injector fault scenario
- `lubrication_fault.csv`: Lubrication fault scenario
- `sensor_drift.csv`: Sensor drift scenario

## Performance Metrics

Models are evaluated using:
- **Classification**: Precision, Recall, F1-Score, ROC-AUC
- **Regression**: RMSE, MAE, R²
- **Anomaly Detection**: Precision, Recall for anomalies

## Model Updates

Models should be retrained periodically with new data:
1. Collect new telemetry and fault labels
2. Combine with historical data
3. Retrain models
4. Validate on test set
5. Deploy new models

## Inference Latency

Target latency for predictions:
- Anomaly detection: < 10ms
- Fault prediction: < 20ms
- RUL prediction: < 30ms

These latencies allow for real-time analysis of telemetry data.
