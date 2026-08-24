from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database.database import get_db
from backend.services import mission_service

router = APIRouter()


@router.post("/start")
async def start_simulation(
    scenario: dict,
    db: Session = Depends(get_db)
):
    """Start engine simulation with specified scenario"""
    return await mission_service.start_simulation(db, scenario)


@router.get("/status")
async def get_simulation_status(db: Session = Depends(get_db)):
    """Get current simulation status"""
    return await mission_service.get_simulation_status(db)


@router.post("/stop")
async def stop_simulation(db: Session = Depends(get_db)):
    """Stop current simulation"""
    return await mission_service.stop_simulation(db)


@router.post("/inject-fault")
async def inject_fault(
    fault_type: str,
    severity: float,
    db: Session = Depends(get_db)
):
    """Inject a fault into the simulation"""
    return await mission_service.inject_fault(db, fault_type, severity)
