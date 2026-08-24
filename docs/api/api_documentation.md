# API Documentation

## Base URL
```
http://localhost:8000/api
```

## Health Check
- **Endpoint**: `GET /health`
- **Description**: Check API health status
- **Response**: 
```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```

## Telemetry Endpoints

### Get Current Telemetry
- **Endpoint**: `GET /telemetry/current`
- **Description**: Retrieve the latest telemetry data point
- **Response**:
```json
{
  "timestamp": "2024-01-01T12:00:00",
  "engine_rpm": 5000,
  "temperature": 75.5,
  "oil_pressure": 45.2,
  "fuel_flow": 8.5,
  "vibration": 2.1,
  "exhaust_gas_temp": 150.0,
  "altitude": 1000,
  "airspeed": 40
}
```

### Get Telemetry History
- **Endpoint**: `GET /telemetry/history?minutes=60`
- **Parameters**: 
  - `minutes` (int, 1-1440): Time window in minutes
- **Description**: Get telemetry data for the specified time window
- **Response**: Array of telemetry records

### Record Telemetry
- **Endpoint**: `POST /telemetry/record`
- **Request Body**:
```json
{
  "engine_rpm": 5000,
  "temperature": 75.5,
  "oil_pressure": 45.2,
  "fuel_flow": 8.5,
  "vibration": 2.1,
  "exhaust_gas_temp": 150.0,
  "altitude": 1000,
  "airspeed": 40
}
```
- **Response**:
```json
{
  "id": 1,
  "timestamp": "2024-01-01T12:00:00"
}
```

### Get Telemetry Statistics
- **Endpoint**: `GET /telemetry/stats?minutes=60`
- **Parameters**: 
  - `minutes` (int, 1-1440): Time window in minutes
- **Description**: Get statistical summary of telemetry data
- **Response**:
```json
{
  "rpm": {
    "mean": 4500,
    "std": 250,
    "min": 4000,
    "max": 5500
  },
  "temperature": {
    "mean": 75.0,
    "std": 2.5,
    "min": 70.0,
    "max": 80.0
  },
  "total_records": 120
}
```

## Diagnostics Endpoints

### Get Health Status
- **Endpoint**: `GET /diagnostics/health-status`
- **Description**: Get current engine health status
- **Response**:
```json
{
  "health_score": 85.5,
  "timestamp": "2024-01-01T12:00:00",
  "status": "healthy"
}
```

### Get Faults
- **Endpoint**: `GET /diagnostics/faults`
- **Description**: Get detected faults
- **Response**:
```json
{
  "faults": [
    {
      "type": "overheating",
      "severity": "high",
      "timestamp": "2024-01-01T12:00:00"
    }
  ],
  "fault_count": 1
}
```

### Get RUL Prediction
- **Endpoint**: `GET /diagnostics/rul`
- **Description**: Get Remaining Useful Life prediction
- **Response**:
```json
{
  "rul_hours": 500,
  "confidence": 0.85,
  "prediction_date": "2024-01-01T12:00:00"
}
```

### Run Diagnostic
- **Endpoint**: `POST /diagnostics/run-diagnostic`
- **Description**: Run comprehensive diagnostic analysis
- **Response**: Combined health, faults, and RUL information

## Simulation Endpoints

### Start Simulation
- **Endpoint**: `POST /simulation/start`
- **Request Body**:
```json
{
  "scenario": "takeoff"
}
```
- **Response**:
```json
{
  "status": "started",
  "scenario": "takeoff",
  "timestamp": "2024-01-01T12:00:00"
}
```

### Get Simulation Status
- **Endpoint**: `GET /simulation/status`
- **Response**:
```json
{
  "status": "running",
  "progress": 45.5,
  "elapsed_time": 120,
  "timestamp": "2024-01-01T12:00:00"
}
```

### Stop Simulation
- **Endpoint**: `POST /simulation/stop`
- **Response**:
```json
{
  "status": "stopped",
  "timestamp": "2024-01-01T12:00:00"
}
```

### Inject Fault
- **Endpoint**: `POST /simulation/inject-fault?fault_type=overheating&severity=0.8`
- **Parameters**:
  - `fault_type` (string): Type of fault
  - `severity` (float, 0-1): Fault severity
- **Response**:
```json
{
  "fault_injected": true,
  "fault_type": "overheating",
  "severity": 0.8,
  "timestamp": "2024-01-01T12:00:00"
}
```

## Replay Endpoints

### List Missions
- **Endpoint**: `GET /replay/missions`
- **Description**: Get list of recorded missions
- **Response**:
```json
[
  {
    "id": 1,
    "mission_name": "Mission A",
    "start_time": "2024-01-01T10:00:00",
    "end_time": "2024-01-01T11:00:00",
    "is_completed": true,
    "risk_level": "low"
  }
]
```

### Start Replay
- **Endpoint**: `POST /replay/start/{mission_id}?speed=1.0`
- **Parameters**:
  - `mission_id` (int): Mission ID
  - `speed` (float, 0.1-10.0): Replay speed multiplier
- **Response**:
```json
{
  "replay_status": "started",
  "mission_id": 1,
  "speed": 1.0,
  "timestamp": "2024-01-01T12:00:00"
}
```

### Get Replay Status
- **Endpoint**: `GET /replay/status`
- **Response**:
```json
{
  "status": "playing",
  "progress": 25.0,
  "speed": 1.0,
  "timestamp": "2024-01-01T12:00:00"
}
```

### Pause Replay
- **Endpoint**: `POST /replay/pause`
- **Response**:
```json
{
  "replay_status": "paused"
}
```

### Resume Replay
- **Endpoint**: `POST /replay/resume`
- **Response**:
```json
{
  "replay_status": "resumed"
}
```

## Error Handling

All error responses follow this format:
```json
{
  "detail": "Error message description",
  "status_code": 400
}
```

Common HTTP Status Codes:
- `200`: Success
- `400`: Bad Request
- `404`: Not Found
- `500`: Internal Server Error
