import csv
from pathlib import Path
from src.models import Vehicle, CrossingUser, SensorStatus
from src.warning_controller import assess_risk
from simulation.scenario_generator import SCENARIOS

def run():
    output = Path("results")
    output.mkdir(exist_ok=True)
    rows = []
    for s in SCENARIOS:
        r = assess_risk(Vehicle(s["speed_kmh"], s["distance_m"]),
            CrossingUser(s["user_type"], s["occupancy_s"], s["present"]),
            SensorStatus(s["radar"], s["crossing_sensor"], s["communication"], True, True))
        rows.append({"scenario":s["name"],"speed_kmh":s["speed_kmh"],"distance_m":s["distance_m"],
            "crossing_user":s["user_type"],"time_to_conflict_s":r.time_to_conflict_s,
            "stopping_distance_m":r.stopping_distance_m,"risk_state":r.state,"reason":r.reason,
            "roadside_warning":r.roadside_warning,"onboard_warning":r.onboard_warning})
    with (output / "simulation_results.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)
    print(f"Wrote {len(rows)} synthetic scenario results to results/simulation_results.csv")
    for row in rows: print(f'{row["scenario"]:24s} -> {row["risk_state"]}')

if __name__ == "__main__": run()
