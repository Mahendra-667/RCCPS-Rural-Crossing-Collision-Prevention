# Assumptions, limitations and validation plan

## Simulation assumptions
- Vehicle speed is constant between observation point and conflict point.
- Distance is measured along the approach path to a defined conflict point.
- Crossing occupancy duration is supplied as an input, not detected by a live camera.
- Vehicle arrival interval includes a simple +/-0.5 s timing margin.
- Crossing occupancy uncertainty adds 1 s in the demonstrator.
- Illustrative defaults: reaction time 2.0 s and friction coefficient 0.55.

## Limitations
- Stopping distance is a simplified level-road model; it omits grade, brake build-up, load, tyre condition, road contamination and weather.
- No computer vision, radar signal processing, GPS positioning or V2X protocol is implemented.
- Risk thresholds are illustrative, uncalibrated and not validated for public roads.
- A real system needs sensor calibration, time synchronisation, occlusion handling, cybersecurity, privacy controls and human-factors evaluation.
- Sensor loss results in DEGRADED, not a clear-road state.

## Validation plan
1. Verify mathematical functions with unit tests and hand calculations.
2. Run controlled synthetic scenarios and record false positives / missed conflicts.
3. Integrate a sensor on a tabletop test track and compare speed/range against a reference.
4. Test crossing-user detection under lighting and occlusion variation.
5. Measure end-to-end warning latency and communication-loss behaviour.
6. Conduct any field pilot only with road-authority approval and a documented safety case.
