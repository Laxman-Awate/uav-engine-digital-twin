from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database.database import get_db
from backend.services import ml_service

router = APIRouter()


@router.get("/health-status")
async def get_health_status(db: Session = Depends(get_db)):
    """Get current engine health status and anomalies"""
    return await ml_service.get_health_status(db)


@router.get("/faults")
async def get_fault_analysis(db: Session = Depends(get_db)):
    """Get fault detection and diagnostics"""
    return await ml_service.get_faults(db)


@router.get("/rul")
async def get_rul_prediction(db: Session = Depends(get_db)):
    """Get Remaining Useful Life prediction"""
    return await ml_service.get_rul_prediction(db)


@router.post("/run-diagnostic")
async def run_diagnostic(db: Session = Depends(get_db)):
    """Run comprehensive diagnostic analysis"""
    return await ml_service.run_diagnostic(db)
