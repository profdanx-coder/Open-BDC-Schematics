# G29 Z4 M40i — Full Coding Map (BDC Generation, G30 Family)

```yaml
Vehicle:      G29 Z4 M40i (B58B30O1), LCI + pre-LCI notes separated where known
Tool:         E-sys 3.34.1+ / BimmerCode expert / ICOM NEXT or ENET
Status:       PARTIAL — soft-top interlock confirmed; G29-unique CAFD deltas vs G30 incomplete
Last Updated: 2024-04-14
```

---

## Architecture Note (G29 vs G30)

G29 shares the **G30-generation BDC** split (**BDC_BODY1 / BDC_BODY2 / BDC_KOMFORT**). Z4-specific: **convertible top (HTM)** and **wind deflector** logic create **additional CAFD dependencies** not present on G30 sedan.

> **@z4_bdc · 2022-05-02 · G29 M40i:** Folding mirror on lock **delayed** when roof mid-cycle — BDC_BODY2 trace showed repeated status frame; treat as **MED** correlation.

---

## BDC_BODY1 — Exterior Lighting (G29 + M40i)

| CAFD-style handle | Hex address | Function | G30 same? | Conf | Source |
|-------------------|-------------|----------|-----------|------|--------|
| `DRL_Mode` | `0x2B3` | DRL policy | Yes | HIGH | G30 cross-log |
| `DRL_Brightness` | `0x2B4` | DRL level | Yes | HIGH | esys export |
| `Cornering_Enable` | `0x2B7` | Static cornering | Yes | HIGH | bimmercode |
| `Z4_TOP_AMBIENT_LINK` | `0x2C8` | **Z4:** ambient tied to roof state (name community) | **Z4 only** | LOW | single NCD |
| `Welcome_Duration` | `0x31A` | Welcome light seconds | Yes | HIGH | multi-car |
| `Adaptive_LED_Enable` | `0x4D0` | LED module feature gate | Yes | MED | option tied |
| `Headlight_Wash` | `0x4E0` | Washer enable | Yes | MED | SA |

---

## BDC_BODY2 — Soft-Top Interlock + Mirrors

| CAFD-style handle | Hex address | Function | Notes | Conf |
|-------------------|-------------|----------|-------|------|
| `Mirror_Fold_On_Lock` | `0x3B2` | Fold mirrors with lock | May defer if roof moving | MED |
| `Softtop_Mirror_Block` | `0x3B8` | **Z4:** inhibit fold during roof transit | inferred | LOW |
| `Welcome_Mirror_Unfold` | `0x3C0` | CA welcome unfold | conflicts if roof fault | LOW |
| `Interior_Ambient_Zone1` | `0x4C1` | Zone RGB / index | pack format like G30 | MED |
| `Auto_Lock_Speed` | `0x3A0` | KMH threshold | G30 shared | HIGH |

### Interlock narrative (community model)

```
RoofState != CLOSED_LATCHED
  → BDC_BODY2 sets MIRROR_CMD_HOLD = 1   (placeholder flag)
  → exterior welcome sweep may truncate (0x31A early exit — unconfirmed)
```

> **@g29_htm · 2023-08-14 · G29 Z4:** After HTM DTC, puddle lamps stuck off until cleared — **HIGH** confidence DTC affects lighting subtree; hex path unknown.

---

## G29-Unique CAFD Entries vs G30

Documented deltas are **sparse**. Suspected unique blocks relate to **HTM**, **Aero package**, and **wind deflector**.

| Topic | Hex / key | Note | Conf |
|-------|-----------|------|------|
| Wind deflector auto | `0x3D4` | community index | LOW |
| Top speed roof limiter UI | `0x3E0` | may be KOMBI | LOW |
| Rear spoiler (if equipped) | `0x4F2` | aero ECU bridge | LOW |

**Research gap:** Full diff of `CAFD_BDC_BODY2` **G29 vs G30** NCD not in-repo.

---

## B58-Specific Entries (M40i)

Engine domain is **DME/EGS**; BDC still carries **consumer flags** (cold start lighting, exhaust flap UI coordination on some markets).

| Handle | Hex | Function | Conf |
|--------|-----|----------|------|
| `COLD_START_LIGHTING` | `0x2E1` | longer welcome on cold | LOW |
| `SPORT_EXH_UI` | `0x2F8` | UI tie-in — may be dummy on US spec | LOW |

> **@b58_g29 · 2023-11-30 · G29 M40i US:** No valve trickery in BDC like S58 cars; most "exhaust" is **DME** — **MED** confidence.

---

## E-sys Session Requirements

| Requirement | Detail |
|-------------|--------|
| E-sys | **3.34.1+** for stable G29 CAFD write (community) |
| psdzdata | Match **I-step** / HU production date |
| FA | Z4 **model code** must match; retrofit SA may need VO edit first |

---

## Resources

- **BimmerPost G29:** https://www.bimmerpost.com/forums/forumdisplay.php?f=20
- **BimmerCode:** https://www.bimmercode.app/
- **SP-dat / wiring references:** community `psdzdata` mirrors — verify checksum locally
- **OpenDBC BMW:** https://github.com/commaai/opendbc

---

## TODO / WANTED

- [ ] Redacted NCD: G29 M40i **BDC_BODY2** full export with HTM present vs absent
- [ ] CAN capture: roof cycle vs **0x3B2** mirror commands
- [ ] LCI G29 icon light CAFD delta (2020+)
- [ ] EU vs US rear fog / tail policy on Z4 (BDC_BODY1)
- [ ] Confirm `0x2C8` existence on cars **without** ambient package (falsification test)
