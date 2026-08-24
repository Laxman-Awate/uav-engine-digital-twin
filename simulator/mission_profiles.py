"""Mission profiles - Pre-defined mission scenarios"""
from typing import List, Dict


class MissionProfile:
    """Defines a mission profile with throttle and altitude commands"""
    
    def __init__(self, name: str, duration: float):
        self.name = name
        self.duration = duration
        self.waypoints = []
    
    def add_waypoint(self, time: float, throttle: float, altitude: float, airspeed: float):
        """Add a waypoint to the mission"""
        self.waypoints.append({
            "time": time,
            "throttle": max(0, min(1, throttle)),
            "altitude": altitude,
            "airspeed": airspeed
        })
        self.waypoints.sort(key=lambda w: w["time"])
    
    def get_command_at_time(self, time: float) -> Dict:
        """Get control command at specified time"""
        if not self.waypoints:
            return {"throttle": 0, "altitude": 0, "airspeed": 0}
        
        # Find the two waypoints surrounding the current time
        for i in range(len(self.waypoints) - 1):
            if self.waypoints[i]["time"] <= time < self.waypoints[i + 1]["time"]:
                # Linear interpolation
                t0 = self.waypoints[i]
                t1 = self.waypoints[i + 1]
                alpha = (time - t0["time"]) / (t1["time"] - t0["time"])
                
                return {
                    "throttle": t0["throttle"] + alpha * (t1["throttle"] - t0["throttle"]),
                    "altitude": t0["altitude"] + alpha * (t1["altitude"] - t0["altitude"]),
                    "airspeed": t0["airspeed"] + alpha * (t1["airspeed"] - t0["airspeed"])
                }
        
        # After last waypoint
        if self.waypoints and time >= self.waypoints[-1]["time"]:
            return self.waypoints[-1].copy()
        
        return {"throttle": 0, "altitude": 0, "airspeed": 0}


# Pre-defined mission profiles
TAKEOFF_PROFILE = MissionProfile("takeoff", 120)
TAKEOFF_PROFILE.add_waypoint(0, 0, 0, 0)
TAKEOFF_PROFILE.add_waypoint(10, 0.8, 100, 30)
TAKEOFF_PROFILE.add_waypoint(20, 0.6, 500, 40)

CRUISE_PROFILE = MissionProfile("cruise", 600)
CRUISE_PROFILE.add_waypoint(0, 0.6, 500, 40)
CRUISE_PROFILE.add_waypoint(300, 0.5, 1000, 45)
CRUISE_PROFILE.add_waypoint(600, 0.4, 500, 30)

LANDING_PROFILE = MissionProfile("landing", 180)
LANDING_PROFILE.add_waypoint(0, 0.4, 500, 30)
LANDING_PROFILE.add_waypoint(60, 0.2, 200, 20)
LANDING_PROFILE.add_waypoint(120, 0.1, 50, 10)
LANDING_PROFILE.add_waypoint(180, 0, 0, 0)

# Mission profile catalog
PROFILES = {
    "takeoff": TAKEOFF_PROFILE,
    "cruise": CRUISE_PROFILE,
    "landing": LANDING_PROFILE
}


def get_profile(name: str) -> MissionProfile:
    """Get a mission profile by name"""
    return PROFILES.get(name)
