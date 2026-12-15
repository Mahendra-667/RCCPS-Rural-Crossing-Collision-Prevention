# Proposed hardware components (not yet physically validated)

| Component | Proposed role | Notes |
|---|---|---|
| ESP32 development board | Local controller / communication demonstrator | Not safety-certified |
| Doppler radar module | Vehicle speed / approach sensing | Select documented range and outdoor-rated module |
| Camera | Crossing-user detection | Edge computer required for vision processing |
| Raspberry Pi / laptop | Edge processing | Runs vision and conflict logic in a future integrated prototype |
| Amber LED beacon | Visual roadside warning | Demonstration load only |
| OLED / LCD | Status and warning text | Optional tabletop display |
| Power supply and enclosure | Power and environmental protection | Needs outdoor engineering before field use |

A low-cost ultrasonic sensor can support a tabletop model but does not measure highway vehicle speed like Doppler radar. Do not claim equivalence.
