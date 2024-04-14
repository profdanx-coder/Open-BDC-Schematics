# BDC Pinout Diagram — G30 (X10001 / X10002)

> Actual PNG diagram to be added — contribute via PR if you have a clean scan.
> Reference: BMW ETK wiring diagram, G30 body electrical, document 61_12_0_001

## X10001 — BDC Connector A (Exterior Lighting)

| Pin | Signal | Description |
|-----|--------|-------------|
| 1 | LIN_BODY1 | LIN bus to front lighting module |
| 2 | KL30 | Battery positive (permanent) |
| 3 | KL31 | Ground |
| 4 | FL_L_OUT | Front left DRL/position output |
| 5 | FL_R_OUT | Front right DRL/position output |
| 6 | HL_L_OUT | Headlight left PWM |
| 7 | HL_R_OUT | Headlight right PWM |
| 8 | ANGEL_L | Angel eye left PWM |
| 9 | ANGEL_R | Angel eye right PWM |
| 10–30 | ... | See ETK full diagram |

## X10002 — BDC Connector B (Interior / Logic)

| Pin | Signal | Description |
|-----|--------|-------------|
| 1 | K-CAN3_H | K-CAN3 High |
| 2 | K-CAN3_L | K-CAN3 Low |
| 3 | KL_15 | Ignition switched positive |
| 4 | KL_30 | Battery positive |
| 5 | KL_31 | Ground |
| 6 | COMFORT_L | Door lock comfort signal L |
| 7 | COMFORT_R | Door lock comfort signal R |
| 8–20 | ... | See ETK full diagram |

## ⚠️ Resistance Monitoring Pins

BDC actively measures resistance on ALL output pins. The following are confirmed resistance-monitored:
- FL_L_OUT, FL_R_OUT (DRL)
- HL_L_OUT, HL_R_OUT (headlights)
- ANGEL_L, ANGEL_R (angel eyes)
- RL_L_OUT, RL_R_OUT (rear lights)

Any hardware modification on these pins will trigger: **DTC 9C80 + Chassis Stabilization**
