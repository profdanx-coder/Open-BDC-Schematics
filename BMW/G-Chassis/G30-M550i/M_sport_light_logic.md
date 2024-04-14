# G30 M Sport / M Performance — Lighting Logic Research

> **Applies to:** G30 with M Sport Package, M550i, and M Performance parts  
> **Module:** BDC_BODY1 + KOMBI interaction  
> **Status:** Partially verified — community contributions welcome

---

## M Sport Lighting Differences vs Standard G30

The M Sport trim introduces additional CAFD entries that are **absent or locked** on non-M Sport cars. Attempting to write M Sport CAFD blocks to a standard trim car will result in a coding rejection or silent fail.

### Unique M Sport CAFD Entries

| Entry | Function | Notes |
|---|---|---|
| `M_LIGHT_LOGIC_EN` | Enables M-specific DRL signature | Must match FA option `337` |
| `ICON_LIGHT_ANIM`  | LED animation on unlock | Available LCI (2020+) only |
| `M_SPORT_TAIL_SIG` | M-sequential tail animation | Requires LCI rear lights |
| `AMBIENT_M_PROFILE`| Locks ambient to M color scheme | Overrides user setting |

---

## LCI vs Pre-LCI Lighting

The G30 received a Life Cycle Impulse (LCI) update in **2020 (production week 07/2020)**. This is critical for coding compatibility.

| Feature | Pre-LCI (2017–07/2020) | LCI (07/2020+) |
|---|---|---|
| Front lights | Static LED DRL | Animated "split" DRL |
| Rear lights | Static LED | Full LED, sequential option |
| CAFD version | BDC_BODY1 v2.x | BDC_BODY1 v3.x |
| BimmerCode support | Full | Full (requires app v4.2+) |

> ⚠️ Applying LCI CAFD coding to a Pre-LCI hardware will produce: `9C80 — Lighting control coding invalid`

---

## Blackout Build — CAN-Based Approach

The community-verified approach for exterior blackout work (disabling/modifying light outputs without triggering BDC fault) is **CAFD modification via E-sys**, not wire intervention.

### Why Wire Cuts Fail on G30

The BDC samples each output pin's resistance every ~200ms. The calibrated resistance range for each connected light is stored internally. Any deviation outside ±15% of expected resistance:

1. Sets DTC in BDC
2. Triggers `CC-ID 195` — Chassis Stabilization
3. May pull car into **Comfort mode lock** or restrict DSC

### Correct Method: CAFD Brightness Reduction

To achieve a "blacked out" appearance while maintaining electrical continuity:

```
E-sys → BDC → CAFD_BDC_BODY1
→ DRL_Brightness: 0x00  (full off via coding, not wire)
→ Taillight_Day_Dim_PCT: 0x00
→ AngelEye_Brightness: 0x00
→ Code module
→ Verify: No DTCs
```

This keeps the circuit intact (BDC sees correct resistance) while output is set to zero brightness. **The hardware is powered but coded off.**

---

## Community Notes

> **`@m550_lab` (2023-11):** Confirmed blackout coding on 2021 M550i — DRL and angel eyes both set to `0x00` via BimmerCode expert. Car passed inspection with no active DTCs. Ambient stayed functional. Side marker is separate circuit — needs to be addressed in BDC_BODY1 separately.

> **`@g30_tech_eu` (2022-02):** LCI sequential rear indicator requires `M_SPORT_TAIL_SIG` AND valid M Sport FA option `P0337A`. If FA doesn't have the option, CAFD write will revert on next coding cycle.

> **`@enet_only` (2023-06):** Do NOT use ICOM emulators for BDC coding on 2021+ G30. Saw 3 cases of partial write corruption. Use genuine ICOM A2 or original ENET with E-sys 3.34.1+.

---

## Resources

- **E-sys G-Series CAFD Guide:** https://www.esys.us/cafd-guide-g-chassis *(community wiki)*
- **BimmerCode Expert Mode Reference:** https://www.bimmercode.app/expert
- **G30 FA Option Codes List:** https://www.bimmerpost.com/forums/ *(search "G30 production options list")*
