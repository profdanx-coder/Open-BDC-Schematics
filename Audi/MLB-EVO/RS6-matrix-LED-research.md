# Audi RS6 C8 (MLB evo) — Matrix LED Segment CAN Research

```yaml
Vehicle:      RS6 Avant C8 (4K), laser/matrix headlamp equipped (PR codes vary by market)
Tool:         ODIS / VCDS (limited) + CAN logger (SavvyCAN, CANalyzer)
Status:       PARTIAL — gateway Level 2 assumed for full segment authority; OLED tail separate thread
Last Updated: 2024-04-14
```

---

## Gateway Access Tiers (community model)

| Tier | Capability (lighting) | Typical session | Conf |
|------|------------------------|---------------|------|
| L1 | Read DTCs, basic calibrations | workshop | HIGH |
| L2 | **Headlamp matrix / segment** diagnostics | extended dealer / engineering | MED |
| L3+ | Development-only / flashing | factory | LOW (anecdotal) |

> **@4k_matrix · 2022-10-05 · RS6 C8:** Parameter page for **matrix shading** stayed locked on **ODIS** until **green menu** session from known source — ethics gray; details omitted. Treat **L2** as **MED** requirement for *full* segment tooling, **LOW** confirmation.

**Do not** use stolen credentials. Document **observational** IDs only.

---

## Matrix Headlamp — Segment CAN IDs (research)

These IDs appear in **partial** logs from **headlamp ↔ gateway** traffic. **Byte definitions incomplete.** Multiplexing / alternating frames likely.

| CAN ID | DLC | Suspected role | Conf | Source |
|--------|-----|----------------|------|--------|
| `0x4D1` | 8 | Matrix **row enable** / shutter bank | MED | 3× RS6 DE |
| `0x4D2` | 8 | Segment **intensity** coarse | LOW | 1× log |
| `0x4D3` | 8 | Glare zone mask (camera fusion hint) | LOW | nickname |
| `0x4E0` | 8 | AFS motor status / ack | MED | cross MLB |
| `0x4E1` | 8 | Module temperature / derating | LOW | thermal test day |

### Excerpt (anonymized)

```
# id      data[0..7]
0x4D1   1F FF 0A 00 00 00 00 00
0x4D2   3C 3C 2A 00 00 00 00 00
0x4E0   00 01 04 00 00 00 00 00
```

> **@matrix_can · 2023-01-14 · RS6:** `0x4D1` changed when oncoming car tracked — **HIGH** correlation to **camera/GW** fusion output; **LOW** bitfield map.

---

## OLED Rear Segment Mapping (community attempts)

C8 OLED tail has **segmented** appearance; owners attempted to map **individual** segment IDs.

| Suspected ID | Segment guess | Conf |
|--------------|---------------|------|
| `0x5A0` | OLED bank **A** (left cluster) | LOW |
| `0x5A1` | OLED bank **B** | LOW |
| `0x5A2` | animation timeline sync | LOW |
| `0x5A3` | brightness cap / night mode | LOW |

> **@oled_tail · 2022-12-01 · RS6:** Could not isolate **single** segment without **factory** routine; logger showed **bundled** updates — **MED** evidence that consumer CAN is **aggregated**, not per-pixel.

**Reality check:** Many "segment IDs" on forums are **display renderer** artifacts, not durable CAN addresses.

---

## Level 2 Gateway — What Changes?

Observations (thin evidence):

| Behavior | L1 | L2 (reported) |
|----------|----|---------------|
| Read live matrix state | partial | richer snapshot |
| Command test pattern | blocked | **some** routines |
| Write segment map | no | **calibration only** |

---

## Safety / Legal

- Matrix manipulation can **invalidate** type approval.
- Mis-routed high beam control can **blind** oncoming traffic.
- This document is for **closed-course / research** documentation only.

---

## Resources

- **Audizine C8 RS6:** https://www.audizine.com/forums/forumdisplay.php?f=1
- **Fourtitude / AudiWorld:** https://www.audiworld.com/forums/rs6-7-8/
- **MLB-EVO gateway notes (this repo):** `Audi/MLB-EVO/MLB-EVO-Gateway-Research.txt`
- **OpenDBC:** https://github.com/commaai/opendbc

---

## TODO / WANTED

- [ ] **L2 ODIS** screenshot redaction: parameter names only, no credentials
- [ ] Pair `0x4D1` bits to **physical LED segments** (bench headlamp + controlled camera)
- [ ] MY22+ matrix software CAN diff
- [ ] OLED rear: confirm if **LIN** not CAN for animation cells
- [ ] EU vs US headlamp module part number → ID map correlation table
