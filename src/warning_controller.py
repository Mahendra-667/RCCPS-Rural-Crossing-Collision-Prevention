from .models import Vehicle, CrossingUser, SensorStatus, RiskResult
from .risk_prediction import kmh_to_mps, time_to_conflict, stopping_distance, intervals_overlap

def assess_risk(vehicle: Vehicle, crossing_user: CrossingUser,
                sensors: SensorStatus | None = None,
                reaction_time_s: float = 2.0,
                friction_coefficient: float = 0.55,
                crossing_time_uncertainty_s: float = 1.0,
                response_margin_s: float = 1.0) -> RiskResult:
    sensors = sensors or SensorStatus()
    if not sensors.radar_available or not sensors.crossing_sensor_available:
        return RiskResult("DEGRADED", "Essential roadside sensor input unavailable.",
            None, None, None, None, None, "SYSTEM DEGRADED — USE CAUTION",
            "Use mapped crossing warning if GPS and map are available.")

    speed = kmh_to_mps(vehicle.speed_kmh)
    ttc = time_to_conflict(vehicle.distance_m, speed)
    stop_dist = stopping_distance(speed, reaction_time_s, friction_coefficient)
    if ttc is None:
        return RiskResult("NORMAL", "Vehicle is stationary; no arrival time estimated.",
            speed, None, stop_dist, None, None, "MONITOR", "No approach-time alert.")

    vehicle_interval = (max(0.0, ttc - 0.5), ttc + 0.5)
    user_interval = (0.0, max(0.0, crossing_user.occupancy_s)) if crossing_user.present else (0.0, 0.0)
    if not crossing_user.present:
        state = "CAUTION" if vehicle.distance_m <= stop_dist + 10 else "NORMAL"
        reason = "Crossing reported unoccupied; continue monitoring." if state == "NORMAL" else "Vehicle is within the illustrative approach-warning zone."
    else:
        uncertain_user_interval = (user_interval[0], user_interval[1] + crossing_time_uncertainty_s)
        overlap = intervals_overlap(vehicle_interval, uncertain_user_interval)
        response_time_estimate = stop_dist / max(speed, 0.1)
        if overlap and (ttc <= response_time_estimate + response_margin_s or ttc - crossing_user.occupancy_s <= response_margin_s):
            state, reason = "HIGH_RISK", "Estimated vehicle arrival overlaps crossing occupancy with limited response margin."
        elif overlap or ttc <= response_time_estimate + response_margin_s:
            state, reason = "CAUTION", "Potential conflict or limited response margin; driver warning recommended."
        else:
            state, reason = "CAUTION", "Crossing user detected; maintain heightened awareness."

    roadside = {"NORMAL":"MONITOR","CAUTION":"AMBER WARNING — SLOW DOWN",
        "HIGH_RISK":"FLASHING WARNING — CROSSING CONFLICT",
        "DEGRADED":"SYSTEM DEGRADED — USE CAUTION"}[state]
    onboard = "GPS/map warning available." if sensors.gps_available and sensors.map_available else "Onboard location warning unavailable."
    if not sensors.communication_available:
        onboard += " Roadside link unavailable; operate independently using map data where available."
    return RiskResult(state, reason, speed, ttc, stop_dist, vehicle_interval,
        user_interval, roadside, onboard)
