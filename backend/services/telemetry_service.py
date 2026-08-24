"""Telemetry service for handling telemetry data operations"""
from sqlalchemy.orm import Session
from sqlalchemy import desc
from datetime import datetime, timedelta
from backend.database.models import TelemetryRecord
import numpy as np


async def get_latest_telemetry(db: Session):
    """Get the most recent telemetry record"""
    latest = db.query(TelemetryRecord).order_by(desc(TelemetryRecord.timestamp)).first()
    if latest:
        return {
            "timestamp": latest.timestamp,
            "engine_rpm": latest.engine_rpm,
            "temperature": latest.temperature,
            "oil_pressure": latest.oil_pressure,
            "fuel_flow": latest.fuel_flow,
            "vibration": latest.vibration,
            "exhaust_gas_temp": latest.exhaust_gas_temp,
            "altitude": latest.altitude,
            "airspeed": latest.airspeed,
        }
    return None


async def get_telemetry_history(db: Session, minutes: int):
    """Get telemetry history for the last N minutes"""
    cutoff_time = datetime.utcnow() - timedelta(minutes=minutes)
    records = db.query(TelemetryRecord).filter(
        TelemetryRecord.timestamp >= cutoff_time
    ).order_by(TelemetryRecord.timestamp).all()
    
    return [{
        "timestamp": r.timestamp,
        "engine_rpm": r.engine_rpm,
        "temperature": r.temperature,
        "oil_pressure": r.oil_pressure,
        "fuel_flow": r.fuel_flow,
        "vibration": r.vibration,
        "exhaust_gas_temp": r.exhaust_gas_temp,
        "altitude": r.altitude,
        "airspeed": r.airspeed,
    } for r in records]


async def record_telemetry(db: Session, telemetry_data: dict):
    """Record new telemetry data"""
    record = TelemetryRecord(**telemetry_data)
    db.add(record)
    db.commit()
    db.refresh(record)
    return {"id": record.id, "timestamp": record.timestamp}


async def get_telemetry_stats(db: Session, minutes: int):
    """Get statistical summary of telemetry data"""
    cutoff_time = datetime.utcnow() - timedelta(minutes=minutes)
    records = db.query(TelemetryRecord).filter(
        TelemetryRecord.timestamp >= cutoff_time
    ).all()
    
    if not records:
        return {"status": "no_data"}
    
    rpms = [r.engine_rpm for r in records if r.engine_rpm is not None]
    temps = [r.temperature for r in records if r.temperature is not None]
    
    return {
        "rpm": {
            "mean": float(np.mean(rpms)) if rpms else None,
            "std": float(np.std(rpms)) if rpms else None,
            "min": float(np.min(rpms)) if rpms else None,
            "max": float(np.max(rpms)) if rpms else None,
        },
        "temperature": {
            "mean": float(np.mean(temps)) if temps else None,
            "std": float(np.std(temps)) if temps else None,
            "min": float(np.min(temps)) if temps else None,
            "max": float(np.max(temps)) if temps else None,
        },
        "total_records": len(records)
    }
