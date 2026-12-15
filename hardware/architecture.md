# Proposed hardware integration architecture

1. Radar supplies vehicle range, speed and direction estimates to an edge processor.
2. Camera supplies image frames for crossing-user detection and tracking.
3. Edge processor timestamps and fuses observations, then calls the risk engine.
4. Warning outputs drive an amber beacon and display through an appropriately rated driver circuit.
5. A communication module may broadcast a compact risk message to compatible onboard units.
6. Onboard unit uses GPS and a surveyed crossing map for independent location-based alerts.

## Demonstrator wiring concept
- ESP32 GPIO -> transistor/MOSFET driver -> low-voltage LED beacon with suitable current limiting.
- ESP32 I2C SDA/SCL -> OLED display (verify voltage compatibility).
- Sensor interfaces -> controller / edge computer according to module datasheets.
- Camera -> Raspberry Pi / laptop USB or CSI interface.

This is a block-level proposal, not a fabrication-ready schematic. Verify pinouts, voltage levels, current requirements and protection before wiring.
