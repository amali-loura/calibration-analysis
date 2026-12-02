# PGv3 Calibration Analysis
Compares acoustic calibration recordings of PGv3 sensor nodes.
## Calibration test setup
- Distance from speaker: 70 cm
- Microphone height: 18.5 cm

## First findings (25 Nov 2026 calibration)
- 12 PGv3 nodes measured with white noise from an ultrasonic speaker
- Data stored as int16; true full scale is 32768, not 4096 as in meta.json
- Node 9961: RMS level -24.0 dBFS, node B4C7: -18.5 dBFS