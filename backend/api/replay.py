from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from backend.database.database import get_db
from backend.services import mission_service

router = APIRouter()


@router.get("/missions")
async def list_missions(db: Session = Depends(get_db)):
    """List all recorded missions"""
    return await mission_service.list_missions(db)


@router.post("/start/{mission_id}")
async def start_replay(
    mission_id: int,
    speed: float = Query(1.0, ge=0.1, le=10.0),
    db: Session = Depends(get_db)
):
    """Start replaying a recorded mission"""
    return await mission_service.start_replay(db, mission_id, speed)


@router.get("/status")
async def get_replay_status(db: Session = Depends(get_db)):
    """Get current replay status"""
    return await mission_service.get_replay_status(db)


@router.post("/pause")
async def pause_replay(db: Session = Depends(get_db)):
    """Pause current replay"""
    return await mission_service.pause_replay(db)


@router.post("/resume")
async def resume_replay(db: Session = Depends(get_db)):
    """Resume paused replay"""
    return await mission_service.resume_replay(db)
