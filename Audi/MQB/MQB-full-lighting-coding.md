# MQB (A3 8Y / Golf 8 / family) — Full Lighting Long Coding (BCM)

```yaml
Vehicle:      MQB evo — A3 8Y, Golf 8 (Mk8), Skoda Octavia IV (cross-check); matrix where equipped
Tool:         VCDS (Ross-Tech) / ODIS + GEKO / OBDeleven (feature dependent)
Status:       PARTIAL — byte/bit map from community long-coding screenshots + logs
Last Updated: 2024-04-14
```

---

## Byte / Bit Map Convention

VCDS **long coding** is presented as **Byte 0, Byte 1, …** with **bit 0–7** (Ross-Tech typically labels **Bit 0** as LSB of the byte). Values in **hex**.

**Confidence legend:** HIGH / MED / LOW with implied source = forum screenshot count + vehicle match.

> **@vcds_mqb_evo · 2023-04-01 · A3 8Y:** Bit labels **shifted** between **BCM** software versions — always compare **label text** in VCDS, not just byte offset from a Golf 8 paste.

---

## BCM — Exterior / DRL / Low Beam Helpers

| Byte | Bit | Function | Values / notes | Conf |
|------|-----|----------|----------------|------|
| 0 | 0 | DRL enable | `0` off / `1` on | MED |
| 0 | 1 | DRL as "standing light" variant | market | LOW |
| 0 | 2–3 | DRL brightness band | `00`–`11` | LOW |
| 1 | 0–2 | Coming home duration encoding | see table below | MED |
| 1 | 3 | Leaving home tied to rain sensor | region | LOW |
| 2 | 0 | Cornering light via fog | **requires hardware** | MED |
| 2 | 1 | Static cornering | | MED |
| 2 | 4 | Headlamp washer linked to wipes | | LOW |

### Coming / leaving home (example encoding — **verify label**)

| Byte1 bits 0–2 | Time (community) | Conf |
|----------------|------------------|------|
| `000` | disabled | MED |
| `001` | ~30 s | LOW |
| `010` | ~60 s | LOW |
| `011` | ~90 s | LOW |

---

## Ambient / Interior Lighting (where BCM owns)

| Byte | Bit | Function | Conf |
|------|-----|----------|------|
| 4 | 0–7 | Ambient **profile** index | LOW |
| 5 | 0 | Footwell linked to door | MED |
| 5 | 1 | Door pocket RGB enable | LOW |
| 6 | 0–3 | Ambient brightness cap | LOW |

> **@mk8_light · 2022-09-19 · Golf 8 GTI:** Ambient bytes **did nothing** until **infotainment** personalization unlocked — suggests **dual ownership**. **MED** hypothesis.

---

## Matrix LED (High-end headlights, platform option)

Matrix / pixel headlights push logic to **AFS/module**; BCM long coding often only **permits** features.

| Byte | Bit | Function | Conf |
|------|-----|----------|------|
| 8 | 0 | Matrix highway assist | LOW |
| 8 | 1 | Glare-free high beam | MED |
| 8 | 2 | City light mode | LOW |
| 9 | 0–7 | **Segment policy** bitmask (community guess) | LOW |

```
# Example long coding excerpt (illustrative hex string)
# Byte0 Byte1 Byte2 ...
#  0x03  0x24  0x10 ...
# DO NOT paste onto your car without VCDS label match
```

> **@a3_8y_matrix · 2023-02-28 · A3 8Y Vorsprung:** After toggling matrix bits, **no DTC** but AFS showed **basic** beam until **basic setting / travel mode** cycled — **LOW** n, could be coincidence.

---

## Cross-Brand Skew (VW vs Audi labels)

| Brand | BCM label quirks | Conf |
|-------|------------------|------|
| Audi 8Y | Often more **explicit** German→English labels | MED |
| VW Mk8 | Byte **offsets** differ for same *concept* | MED |
| Skoda | Fewer owner screenshots | LOW |

---

## Tools & Access

| Tool | Lighting coding depth | Notes |
|------|------------------------|-------|
| VCDS | Deep **if** BCM supported in label file | HIGH utility |
| OBDeleven | One-click **depends** on credits / database | MED |
| ODIS | Full if **online** + permissions | HIGH (dealer) |

---

## Resources

- **Ross-Tech Wiki (long coding):** https://wiki.ross-tech.com/
- **Audizine MQB:** https://www.audizine.com/forums/forumdisplay.php?f=3
- **VW Vortex MK8:** https://www.vwvortex.com/forums/mk8-golf.657/
- **OpenDBC VW:** https://github.com/commaai/opendbc

---

## TODO / WANTED

- [ ] Label file version matrix: **VCDS** vs **BCM** part number for 8Y vs Mk8
- [ ] Confirmed byte map for **matrix** segment enable (with **AFS** part no.)
- [ ] RHD vs LHD cornering bit differences
- [ ] Photometric / legal: which toggles affect **TÜV-relevant** behavior (jurisdiction note)
- [ ] CAN IDs for BCM↔headlamp module on MQB evo (SavvyCAN)
