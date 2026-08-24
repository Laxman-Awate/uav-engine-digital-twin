"""Mission engine - Manages mission execution"""
from datetime import datetime


class MissionEngine:
    """Orchestrates mission execution and monitoring"""
    
    def __init__(self):
        self.current_mission = None
        self.mission_history = []
        self.start_time = None
    
    def start_mission(self, mission_profile):
        """Start a new mission"""
        self.current_mission = {
            "profile": mission_profile,
            "start_time": datetime.utcnow(),
            "status": "running",
            "events": []
        }
        self.start_time = datetime.utcnow()
        return self.current_mission
    
    def end_mission(self):
        """End current mission"""
        if self.current_mission:
            self.current_mission["end_time"] = datetime.utcnow()
            self.current_mission["status"] = "completed"
            self.mission_history.append(self.current_mission)
            self.current_mission = None
    
    def log_event(self, event_type: str, data: dict):
        """Log mission event"""
        if self.current_mission:
            self.current_mission["events"].append({
                "type": event_type,
                "timestamp": datetime.utcnow(),
                "data": data
            })
    
    def get_mission_status(self):
        """Get current mission status"""
        if self.current_mission:
            elapsed = (datetime.utcnow() - self.current_mission["start_time"]).total_seconds()
            return {
                "status": self.current_mission["status"],
                "elapsed_time": elapsed,
                "events_count": len(self.current_mission["events"])
            }
        return {"status": "no_active_mission"}
    
    def get_mission_history(self):
        """Get mission history"""
        return self.mission_history


mission_engine = MissionEngine()
