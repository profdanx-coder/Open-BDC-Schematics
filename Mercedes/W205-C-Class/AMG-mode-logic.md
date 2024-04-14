# W205 C-Class — AMG Mode Logic

> **Platform:** W205 · **Variant:** C63 / C43 AMG  
> **Module:** COMAND / CGW / ESP  

## AMG Dynamic Mode — Coding Access

The W205 AMG models include an "AMG Dynamic+" mode hidden behind a dealer-only coding flag.

### Mode Unlock (C63 S)

Via Vediamo → CGW → parameter `AMG_PLUS_MODE_ENABLE`:
- `0` = standard (Race/Sport/Comfort only)
- `1` = AMG Dynamic+ unlocked (adds individual submode config)

### Race Start / Launch Control

Launch control on C63 is linked to both the ESP module AND the COMAND system.
Requires simultaneous coding change in both modules — single-module write will be overwritten.

| Module | Parameter | Value |
|---|---|---|
| ESP | `LAUNCH_CTRL_ENABLE` | `1` |
| COMAND | `RACE_START_DISPLAY` | `1` |

## Resources

- W205 AMG coding: https://www.mbworld.org/forums/c-class-w205/
- Vediamo for W205: Community build maintained at mbvediamo.com *(external, verify source)*
