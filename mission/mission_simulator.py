"""Mission simulator - Simulate mission execution"""
from simulator.engine_model import engine_model
from simulator.telemetry_generator import telemetry_generator
from simulator.mission_profiles import get_profile
from mission.mission_engine import mission_engine


class MissionSimulator:
    """Simulates mission execution with engine simulation"""
    
    def __init__(self):
        self.is_running = False
        self.current_time = 0
        self.simulation_speed = 1.0
    
    def start_mission_simulation(self, profile_name: str, duration: float = None):
        """Start mission simulation"""
        profile = get_profile(profile_name)
        if not profile:
            return {"error": f"Profile {profile_name} not found"}
        
        mission_engine.start_mission(profile)
        self.is_running = True
        self.current_time = 0
        
        return {
            "status": "simulation_started",
            "profile": profile_name,
            "duration": duration or profile.duration
        }
    
    def step_simulation(self, dt: float = 1.0) -> dict:
        """Step simulation forward"""
        if not self.is_running:
            return {"error": "Simulation not running"}
        
        # Get command for current time
        profile = mission_engine.current_mission["profile"]
        command = profile.get_command_at_time(self.current_time)
        
        # Update engine model
        engine_state = engine_model.update(
            command["throttle"],
            command["altitude"],
            command["airspeed"]
        )
        
        # Generate telemetry
        telemetry = telemetry_generator.generate(engine_state)
        
        self.current_time += dt * self.simulation_speed
        
        return {
            "time": self.current_time,
            "command": command,
            "telemetry": telemetry
        }
    
    def stop_mission_simulation(self):
        """Stop mission simulation"""
        if self.is_running:
            mission_engine.end_mission()
            self.is_running = False
            return {"status": "simulation_stopped"}
        return {"error": "No simulation running"}
    
    def get_simulation_status(self):
        """Get simulation status"""
        return {
            "is_running": self.is_running,
            "current_time": self.current_time,
            "simulation_speed": self.simulation_speed
        }


mission_simulator = MissionSimulator()
