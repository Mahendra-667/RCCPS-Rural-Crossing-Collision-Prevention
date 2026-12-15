from typing import Optional, Tuple
G = 9.80665

def kmh_to_mps(speed_kmh: float) -> float:
    if speed_kmh < 0: raise ValueError("Speed cannot be negative")
    return speed_kmh / 3.6

def time_to_conflict(distance_m: float, speed_mps: float) -> Optional[float]:
    if distance_m < 0 or speed_mps < 0: raise ValueError("Distance and speed must be non-negative")
    if speed_mps == 0: return None
    return distance_m / speed_mps

def stopping_distance(speed_mps: float, reaction_time_s: float = 2.0,
                      friction_coefficient: float = 0.55) -> float:
    if speed_mps < 0 or reaction_time_s < 0: raise ValueError("Speed and reaction time must be non-negative")
    if not 0 < friction_coefficient <= 1.5: raise ValueError("Friction coefficient must be in (0, 1.5]")
    if speed_mps == 0: return 0.0
    return speed_mps * reaction_time_s + speed_mps ** 2 / (2 * friction_coefficient * G)

def intervals_overlap(a: Tuple[float, float], b: Tuple[float, float]) -> bool:
    return a[0] <= b[1] and b[0] <= a[1]
