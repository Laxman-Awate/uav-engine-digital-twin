"""Mission replay - Replay recorded missions"""
from datetime import datetime


class MissionReplayer:
    """Replays recorded mission data"""
    
    def __init__(self):
        self.replay_data = []
        self.is_replaying = False
        self.current_index = 0
        self.replay_speed = 1.0
        self.replay_start_time = None
    
    def load_mission(self, mission_id: int, mission_data: list):
        """Load mission data for replay"""
        self.replay_data = mission_data
        self.current_index = 0
        self.is_replaying = False
        return {"status": "mission_loaded", "data_points": len(mission_data)}
    
    def start_replay(self, speed: float = 1.0):
        """Start replaying mission"""
        if not self.replay_data:
            return {"error": "No mission loaded"}
        
        self.replay_speed = max(0.1, min(10.0, speed))
        self.is_replaying = True
        self.current_index = 0
        self.replay_start_time = datetime.utcnow()
        
        return {
            "status": "replay_started",
            "speed": self.replay_speed,
            "total_points": len(self.replay_data)
        }
    
    def get_next_frame(self) -> dict:
        """Get next frame in replay"""
        if not self.is_replaying or self.current_index >= len(self.replay_data):
            self.is_replaying = False
            return {"status": "replay_finished"}
        
        frame = self.replay_data[self.current_index]
        self.current_index += 1
        
        return {
            "frame_number": self.current_index,
            "data": frame,
            "progress": (self.current_index / len(self.replay_data)) * 100
        }
    
    def pause_replay(self):
        """Pause replay"""
        if self.is_replaying:
            self.is_replaying = False
            return {"status": "replay_paused"}
        return {"error": "No replay running"}
    
    def resume_replay(self):
        """Resume paused replay"""
        if self.replay_data and self.current_index < len(self.replay_data):
            self.is_replaying = True
            return {"status": "replay_resumed"}
        return {"error": "Cannot resume replay"}
    
    def seek_to_time(self, fraction: float):
        """Seek to specific point in replay (0.0 to 1.0)"""
        if not self.replay_data:
            return {"error": "No mission loaded"}
        
        self.current_index = int(len(self.replay_data) * np.clip(fraction, 0, 1))
        return {"status": "seeked", "current_index": self.current_index}
    
    def get_replay_status(self):
        """Get current replay status"""
        if not self.replay_data:
            return {"status": "no_data_loaded"}
        
        progress = (self.current_index / len(self.replay_data)) * 100 if self.replay_data else 0
        
        return {
            "is_replaying": self.is_replaying,
            "current_frame": self.current_index,
            "total_frames": len(self.replay_data),
            "progress": progress,
            "speed": self.replay_speed
        }


import numpy as np
mission_replayer = MissionReplayer()
