from sqlalchemy import Column, Integer, Float, String, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class TelemetryRecord(Base):
    """Telemetry data model"""
    __tablename__ = "telemetry"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    engine_rpm = Column(Float)
    temperature = Column(Float)
    oil_pressure = Column(Float)
    fuel_flow = Column(Float)
    vibration = Column(Float)
    exhaust_gas_temp = Column(Float)
    altitude = Column(Float)
    airspeed = Column(Float)


class HealthIndex(Base):
    """Engine health index model"""
    __tablename__ = "health_index"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    health_score = Column(Float)
    anomaly_score = Column(Float)
    fault_probability = Column(Float)
    rul_hours = Column(Float)


class MissionRecord(Base):
    """Mission execution record"""
    __tablename__ = "missions"

    id = Column(Integer, primary_key=True, index=True)
    mission_name = Column(String, index=True)
    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime, nullable=True)
    is_completed = Column(Boolean, default=False)
    risk_level = Column(String)
