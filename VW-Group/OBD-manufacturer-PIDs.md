# VW Group — Manufacturer OBD PIDs

Shared across MQB, MLB, PPE platforms unless noted.

| PID | Bytes | Parameter | Notes |
|---|---|---|---|
| 0x2101 | 2 | Battery voltage | *0.001 = V |
| 0x2103 | 2 | Coolant temp raw | -40 offset |
| 0x2110 | 4 | Engine load detailed | Audi/VW specific |
| 0x2120 | 8 | Fuel trim banks 1+2 | |
| 0x21F0 | 4 | Boost pressure target vs actual | |

Access: VCDS → Measuring Blocks, or OBD11 custom PID mode.
