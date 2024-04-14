# Mercedes W213 E-Class — Lighting Control Research

> **Platform:** W213 · **Module:** SAM (Signal Acquisition Module) + CGW  
> **Years:** 2016–2023 · **Tool:** Vediamo / DAS-Xentry / MBST

---

## Architecture

Mercedes uses a fundamentally different approach from BMW. Instead of a unified BDC, the W213 splits body electronics across:

- **Front SAM** — front lighting, wiper control, horn
- **Rear SAM** — rear lighting, fuel pump, trunk
- **CGW** (Central Gateway) — CAN routing, access control
- **SCN Coding** — Mercedes' variant-specific coding system (server-side)

## SCN Coding vs BMW Coding

| Aspect | BMW (E-sys) | Mercedes (SCN) |
|---|---|---|
| Process | Offline CAFD editing | Online server validation |
| Offline capable | Yes | Partially (Vediamo offline) |
| VIN binding | FA-based | SCN token (VIN + date + module) |
| Risk | Module mismatch | SCN token expiry |

---

## W213 Lighting CAFD Entries (Front SAM)

| Function | Parameter | Values |
|---|---|---|
| DRL brightness | `DRL_HELLIGKEIT` | 0–100 |
| Ambient color zone A | `AMBIENTLICHT_ZONE_A` | RGB (Vediamo display) |
| Welcome animation | `WILLKOMMENSLICHT_DAUER` | seconds |
| Coming home duration | `HOMELEUCHTEN_ZEIT` | 0–120s |
| Active LED segments | `LED_SEGMENT_ENABLE` | bitmask, 8 bits |

---

## Community Notes

> **`@w213_amg_coder` (2022-01):** SCN coding for the W213 AMG Line headlights requires a valid Xentry Pass Thru license OR Vediamo with the correct EPC offline database. The public Vediamo builds floating around are hit-or-miss — get the StarMobile setup if you're serious.

> **`@benz_dev_eu` (2023-09):** W213 facelift (2020+) introduced a new CGW firmware that blocks some Vediamo commands. Need the updated EPC + developer login. Working on a workaround via direct SAM addressing, TBD.

---

## Resources

- Vediamo setup guide: https://www.mbworld.org/forums/ *(search "Vediamo W213")*
- SCN coding service: https://www.obdeleven.com *(limited MB support)*
- W213 wiring diagrams (WIS): Via official Mercedes WIS/ASRA subscription
