from dataclasses import dataclass
from typing import Optional

@dataclass
class Vehicle:
    speed_kmh: float
    distance_m: float
    vehicle_type: str = "car"
    direction: str = "towards_crossing"

@dataclass
class CrossingUser:
    user_type: str
    occupancy_s: float
    present: bool = True

@dataclass
class SensorStatus:
    radar_available: bool = True
    crossing_sensor_available: bool = True
    communication_available: bool = True
    gps_available: bool = True
    map_available: bool = True

@dataclass
class RiskResult:
    state: str
    reason: str
    vehicle_speed_mps: Optional[float]
    time_to_conflict_s: Optional[float]
    stopping_distance_m: Optional[float]
    vehicle_arrival_interval_s: Optional[tuple]
    crossing_occupancy_interval_s: Optional[tuple]
    roadside_warning: str
    onboard_warning: str
