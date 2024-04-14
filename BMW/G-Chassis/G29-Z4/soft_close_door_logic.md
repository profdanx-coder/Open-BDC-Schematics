# G29 Z4 — Soft Close Door Logic

> **Module:** BDC_BODY2 → CAFD entry `SOFT_CLOSE_SPEED`  
> **Status:** Verified on 2021 Z4 M40i

## Overview

The G29 Z4 shares its BDC architecture with the G30 platform. Soft close (automatic door cinching) is controlled via BDC_BODY2 and can be adjusted through coding.

## Default Behavior

- Soft close activates when door is pushed to ~70% closed
- Speed threshold: Active only when car is stationary (default)
- Can be enabled at low speed via CAFD modification

## CAFD Entries

| Entry | Default | Notes |
|---|---|---|
| `SOFT_CLOSE_ENABLE` | `01` | `00` to disable entirely |
| `SOFT_CLOSE_SPEED` | `00` | `00`=stationary only, `05`=up to 5kmh |
| `SOFT_CLOSE_SENSITIVITY` | `02` | `01`–`03` (1=low, 3=high trigger) |

## Coding Procedure

```
E-sys → BDC → CAFD_BDC_BODY2
→ SOFT_CLOSE_SPEED: 05  (enable up to 5kmh)
→ Code
→ Test: Open door partially, push to ~70% — should cinch
```

## Community Note

> **`@z4_g29_eu` (2022-01):** Soft close sensitivity `03` caused false triggers on rough roads — door would try to close from vibration. Recommend `02` as default. Speed unlock to `05` works fine.

## Resources

- G29 Z4 BimmerPost: https://www.bimmerpost.com/forums/forumdisplay.php?f=100
