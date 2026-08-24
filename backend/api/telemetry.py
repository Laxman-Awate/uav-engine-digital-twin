from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from backend.database.database import get_db
from backend.database.models import TelemetryRecord
from backend.services import telemetry_service

router = APIRouter()


@router.get("/current")
async def get_current_telemetry(db: Session = Depends(get_db)):
    """Get the latest telemetry data"""
    return await telemetry_service.get_latest_telemetry(db)


@router.get("/history")
async def get_telemetry_history(
    minutes: int = Query(60, ge=1, le=1440),
    db: Session = Depends(get_db)
):
    """Get telemetry history for the last N minutes"""
    return await telemetry_service.get_telemetry_history(db, minutes)


@router.post("/record")
async def record_telemetry(
    telemetry_data: dict,
    db: Session = Depends(get_db)
):
    """Record new telemetry data"""
    return await telemetry_service.record_telemetry(db, telemetry_data)


@router.get("/stats")
async def get_telemetry_stats(
    minutes: int = Query(60, ge=1, le=1440),
    db: Session = Depends(get_db)
):
    """Get statistical summary of telemetry data"""
    return await telemetry_service.get_telemetry_stats(db, minutes)
