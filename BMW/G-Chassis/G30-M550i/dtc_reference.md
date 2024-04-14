# G30 M550i — BDC DTC Reference

> Common DTCs thrown during coding experiments. Sourced from community sessions.

| DTC Code | Description | Trigger | Fix |
|---|---|---|---|
| 9C80 | BDC: Lighting control coding invalid | CAFD version mismatch (LCI code on pre-LCI) | Match psdzdata to build week |
| 9C81 | BDC: Configuration data error | Partial write / timeout during coding | Re-read and re-code; clear DTC |
| 9C85 | BDC: Output circuit resistance fault | Hardware change on monitored pin | Revert hardware, clear DTC |
| 9C86 | BDC: Open circuit — exterior lighting | Broken wire or connector | Check connector X10001 |
| CC195 | Chassis Stabilization (KOMBI) | BDC fault propagated to ZGW | Resolve BDC DTC first |
| A0B4 | ZGW: Proxy configuration mismatch | Coding done without ZGW proxy update | Re-code ZGW proxy after BDC |
| 480A | BDC: Comfort Access antenna fault | CA antenna unplugged during coding | Reconnect, clear |
| 9C90 | BDC: M Sport lighting option mismatch | M_LIGHT_LOGIC_EN set without P0337A FA | Remove coding or add FA option |

## Clearing DTCs

**BimmerCode:** Diagnostics → Clear All  
**E-sys:** DTC → Read All → Clear All  
**OBD reader:** Standard Mode 04 clear (only clears Mode 03 standard codes — won't clear BMW-proprietary BDC codes)

> ⚠️ Always read DTCs BEFORE clearing. Screenshot or log them for reference.
