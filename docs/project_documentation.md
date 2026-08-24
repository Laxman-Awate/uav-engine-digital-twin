# UAV Engine Digital Twin - Project Documentation

## Overview

The UAV Engine Digital Twin is a comprehensive system for monitoring, diagnosing, and predicting the health of UAV engines. It combines real-time telemetry monitoring, machine learning-based anomaly detection, and predictive maintenance capabilities.

## Key Features

- **Real-time Telemetry Monitoring**: Continuous engine parameter monitoring and visualization
- **Health Index Calculation**: Comprehensive engine health assessment
- **Fault Detection**: Automatic detection of engine faults and anomalies
- **RUL Prediction**: Remaining Useful Life forecasting
- **Mission Risk Assessment**: Real-time mission risk evaluation
- **Mission Simulation**: Engine simulation with configurable scenarios
- **Mission Replay**: Playback and analysis of recorded missions

## System Architecture

### Components

1. **Frontend** - React-based web interface
2. **Backend** - FastAPI REST API server
3. **Simulator** - Engine physics and telemetry simulation
4. **Machine Learning** - Anomaly detection, fault prediction, RUL prediction
5. **Mission Management** - Mission execution and replay

### Technology Stack

- **Frontend**: React, Vite, Axios, Recharts
- **Backend**: FastAPI, SQLAlchemy, SQLite
- **ML**: Scikit-learn, NumPy, Pandas
- **Testing**: Pytest

## Installation

### Prerequisites
- Python 3.8+
- Node.js 14+
- npm or yarn

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Frontend Setup

```bash
cd frontend
npm install
```

## Running the Application

### Start Backend

```bash
python backend/main.py
```

The API will be available at `http://localhost:8000`

### Start Frontend

```bash
cd frontend
npm run dev
```

The UI will be available at `http://localhost:5173`

## API Documentation

### Telemetry Endpoints

- `GET /api/telemetry/current` - Get latest telemetry
- `GET /api/telemetry/history?minutes=60` - Get telemetry history
- `POST /api/telemetry/record` - Record new telemetry
- `GET /api/telemetry/stats?minutes=60` - Get telemetry statistics

### Diagnostics Endpoints

- `GET /api/diagnostics/health-status` - Get engine health status
- `GET /api/diagnostics/faults` - Get fault detection results
- `GET /api/diagnostics/rul` - Get RUL prediction
- `POST /api/diagnostics/run-diagnostic` - Run comprehensive diagnostic

### Simulation Endpoints

- `POST /api/simulation/start` - Start simulation
- `GET /api/simulation/status` - Get simulation status
- `POST /api/simulation/stop` - Stop simulation
- `POST /api/simulation/inject-fault` - Inject a fault

### Replay Endpoints

- `GET /api/replay/missions` - List available missions
- `POST /api/replay/start/{mission_id}` - Start mission replay
- `GET /api/replay/status` - Get replay status
- `POST /api/replay/pause` - Pause replay
- `POST /api/replay/resume` - Resume replay

## Testing

### Run Backend Tests

```bash
pytest tests/
```

### Run Specific Test File

```bash
pytest tests/test_backend.py -v
```

## Performance Metrics

### Health Index Calculation
- Temperature impact: 0-30 points
- Vibration impact: 0-30 points
- Oil pressure impact: 0-20 points
- Base score: 100 points

### RUL Prediction Categories
- **Good**: > 500 hours
- **Fair**: 200-500 hours
- **Poor**: 50-200 hours
- **Critical**: < 50 hours

## Data Storage

- **Database**: SQLite (development), can be configured for PostgreSQL (production)
- **Data Directory**: `./data/` contains sample and processed data
- **ML Models**: `./ml/models/` contains pre-trained models

## Future Enhancements

1. WebSocket support for real-time streaming
2. Advanced ML models (LSTM, attention mechanisms)
3. Multi-engine fleet management
4. Cloud integration (Azure, AWS)
5. Mobile app support
6. Advanced visualization dashboards
7. Predictive maintenance scheduling

## Contributing

Contributions are welcome! Please follow the coding standards and add tests for new features.

## License

MIT License - See LICENSE file for details

## Support

For issues and questions, please create an issue in the repository.
