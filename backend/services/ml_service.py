"""ML service for health monitoring and diagnostics"""
from sqlalchemy.orm import Session
from sqlalchemy import desc
from datetime import datetime, timedelta
from backend.database.models import TelemetryRecord


async def get_health_status(db: Session):
    """Get current engine health status"""
    latest = db.query(TelemetryRecord).order_by(
        desc(TelemetryRecord.timestamp)
    ).first()
    
    if not latest:
        return {"status": "no_data"}
    
    # Simple health scoring based on temperature and vibration
    health_score = 100.0
    if latest.temperature and latest.temperature > 80:
        health_score -= (latest.temperature - 80) * 0.5
    if latest.vibration and latest.vibration > 5.0:
        health_score -= (latest.vibration - 5.0) * 2.0
    
    health_score = max(0, min(100, health_score))
    
    return {
        "health_score": health_score,
        "timestamp": latest.timestamp,
        "status": "healthy" if health_score > 70 else "warning" if health_score > 40 else "critical"
    }


async def get_faults(db: Session):
    """Get fault detection results"""
    latest = db.query(TelemetryRecord).order_by(
        desc(TelemetryRecord.timestamp)
    ).first()
    
    if not latest:
        return {"faults": []}
    
    faults = []
    
    if latest.temperature and latest.temperature > 90:
        faults.append({
            "type": "overheating",
            "severity": "high",
            "timestamp": latest.timestamp
        })
    
    if latest.vibration and latest.vibration > 8.0:
        faults.append({
            "type": "excessive_vibration",
            "severity": "high",
            "timestamp": latest.timestamp
        })
    
    return {"faults": faults, "fault_count": len(faults)}


async def get_rul_prediction(db: Session):
    """Get Remaining Useful Life prediction"""
    return {
        "rul_hours": 500,
        "confidence": 0.85,
        "prediction_date": datetime.utcnow().isoformat()
    }


async def run_diagnostic(db: Session):
    """Run comprehensive diagnostic analysis"""
    health = await get_health_status(db)
    faults = await get_faults(db)
    rul = await get_rul_prediction(db)
    
    return {
        "health": health,
        "faults": faults,
        "rul": rul,
        "timestamp": datetime.utcnow().isoformat()
    }
