import os
from dotenv import load_dotenv

load_dotenv()

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

# API Configuration
API_TITLE = "UAV Engine Digital Twin API"
API_VERSION = "1.0.0"
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

# WebSocket
WEBSOCKET_HEARTBEAT_INTERVAL = 30  # seconds

# ML Model paths
MODEL_ANOMALY_PATH = "./ml/models/anomaly_model.pkl"
MODEL_FAULT_PATH = "./ml/models/fault_model.pkl"
MODEL_RUL_PATH = "./ml/models/rul_model.pkl"

# Telemetry
TELEMETRY_BUFFER_SIZE = 1000
TELEMETRY_UPDATE_INTERVAL = 1  # seconds
