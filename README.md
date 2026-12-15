# RCCPS — Rural Crossing Collision Prevention System

**Challenge theme:** Safer Speeds on Rural Roads and Highways  
**PoC type:** Software-first simulation with proposed hardware integration  
**Status:** Initial software PoC source code; no field deployment or physical hardware validation is claimed.

RCCPS explores combining vehicle approach information, crossing-user occupancy, conflict prediction and layered warnings. This repository provides a deterministic Python simulation. Radar, camera, GPS and V2X inputs are represented by scenario data; they are not live sensor integrations.

## Problem
Rural highways can pass through villages and meet local roads. Fast-moving traffic interacts with pedestrians, cyclists, animals, motorcycles, tractors and vehicles entering from village roads. Static signs cannot assess whether a crossing is occupied or whether a vehicle may reach the conflict area while a road user is still there.

## Proposed solution
1. **Roadside detection and warning (proposed):** radar estimates vehicle range and speed; a camera detects crossing users; an edge computer estimates risk and drives amber beacons / a display.
2. **Onboard assistance (proposed):** GPS and a surveyed crossing map provide location-based warnings; a forward camera can support sign and road-context recognition.
3. **Communication and fallback (partly simulated):** a roadside unit may send risk messages to compatible vehicles. A vehicle-side map warning can operate independently when roadside communication is unavailable. Missing sensor data leads to DEGRADED, never an assumed-clear crossing.

## How this PoC works
The simulation accepts vehicle speed, distance to a conflict point and crossing-user occupancy duration. It calculates:
- Vehicle time to conflict: T_vehicle = D_v / V_v
- Simplified stopping distance: D_stop = V * t_r + V^2 / (2 * mu * g)
- Possible conflict when vehicle arrival and crossing-user occupancy intervals overlap within configured uncertainty / safety margins.

The rule-based engine emits NORMAL, CAUTION, HIGH_RISK or DEGRADED. These are demonstrator states, not certified safety thresholds.

## Repository layout
- src/: calculations, risk engine and warning state logic
- simulation/: repeatable scenarios and CSV result generation
- dashboard/: optional Streamlit interactive demonstration
- data/: clearly labelled synthetic example scenarios
- tests/: unit tests
- hardware/: proposed components and integration architecture
- docs/: assumptions, limitations and validation plan
- results/: generated simulation output

## Setup
Python 3.10 or later is recommended.
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run simulation
```bash
python -m simulation.run_simulation
```
This reads bundled synthetic scenarios and writes results/simulation_results.csv.

## Run dashboard
```bash
streamlit run dashboard/app.py
```
This is a software visualisation, not a live roadside device.

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Hardware concept
The hardware directory describes a possible ESP32-based demonstrator with sensor input, warning LEDs and display. It is a proposal only. A low-cost ultrasonic sensor may support a tabletop demonstration, but it is not equivalent to field-grade Doppler radar.

## Future validation metrics
Vehicle speed/range error; crossing-user detection precision/recall; conflict prediction sensitivity and false-warning rate; warning latency and distance; communication-loss and sensor-failure response.

## Safety and limitations
This is an educational engineering PoC, not a certified road-safety product. Do not install it on public roads or use it to control traffic without road-authority approval, safety engineering, calibration, cybersecurity review and controlled validation. The stopping-distance model assumes a level road and constant friction; real braking depends on grade, tyres, brakes, load, weather, road surface and driver response. No crash reduction, detection accuracy or field performance is claimed.

## Demo and pitch
Add evaluator-accessible demo video and pitch deck links after those files are final.

## Team
Add team member names, roles and institutional details before submission.
