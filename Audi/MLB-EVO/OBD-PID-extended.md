# Audi MLB-EVO — Extended OBD PIDs

> These are manufacturer-specific PIDs beyond the SAE J1979 standard set.

| PID | Length | Description | Formula |
|---|---|---|---|
| 0x2101 | 8 | Battery voltage (detailed) | byte0 * 0.1 |
| 0x2105 | 4 | Ambient temp (raw) | (byte0 - 40) °C |
| 0x2180 | 12 | Torque demand vs actual | bytes 0–3 / 4–7 |
| 0x21A0 | 6 | DSG oil temp | byte0 - 40 °C |
| 0x21B0 | 8 | Haldex coupling engagement | byte0 * 0.4 % |

Access via OBD11 → Developer Mode → Custom PID entry.
