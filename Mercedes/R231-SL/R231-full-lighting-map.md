# R231 SL550 — Full Lighting Map (SAM Front / Rear + Convertible Interlock)

```yaml
Vehicle:      R231 SL550 (M278, US spec, 2015 MY) + notes from R231 SL63 logs
Tool:         Vediamo 4.02.01 / 4.03.x (community: avoid mixing 5.x datasets on 4.x cars)
Status:       PARTIAL — rear SAM subset incomplete; roof interlock logic corroborated on 2 cars
Last Updated: 2024-04-14
```

---

## Scope

This note ties **front SAM (SAM_F)**, **rear SAM (SAM_R)**, and **vario roof (VRM / roof control)** lighting permissions for the **R231** retractable hardtop. SL-specific: several exterior outputs are **gated while roof state ≠ fully closed/latched** to prevent pinched harness / glare scenarios.

> **@r231_vediamo · 2023-07-22 · R231 SL550:** Rear fog + third brake light logic references roof state in trace; not same as W205 coupe map — do not copy-paste addresses across chassis.

---

## Vediamo 4.x Compatibility

| Topic | Detail | Confidence |
|-------|--------|------------|
| Dataset | Use **R231-specific** CBF/SWFL matched to **HU engineering date** | HIGH — source: MB retrofit guides |
| 4.x vs 5.x | 5.x can *read* many 4.x ECUs; **coding dataset mismatch** → `conditionsNotCorrect` | MED — forum reports |
| Offline bench | Roof module absent → SAM may set **implausible roof state**; lighting tests invalid | HIGH — contributor log |

---

## SAM_F — Forward Lighting & DRL (selected parameters)

Community CAFD / variant-style keys (hex identifiers as logged). **These are research handles**, not OBD-II PIDs.

| Handle (log) | Hex ID | Function (interpretation) | Typical values | Conf | Source |
|--------------|--------|---------------------------|----------------|------|--------|
| `TAGFAHRLICHT_MODUS` | `0x2A0` | DRL mode | `00` off / `01` reduced / `02` full | MED | SL forum export |
| `DRL_HELLIGKEIT` | `0x2A4` | DRL brightness index | `00`–`64` | MED | Vediamo readout |
| `BI_XENON_SHUTTER` | `0x2B1` | Headlamp shutter / AHB assist enable | `00`/`01` | LOW | single R231 log |
| `KURVENLICHT` | `0x2B8` | Cornering / static bend | `00`/`01` | HIGH | matches W222 family behavior |
| `ADAPTIVE_FERNLICHT` | `0x2C0` | IHC / matrix prep (market) | `00`/`01` | MED | US vs EU divergence |
| `WASCHWASSER_SCHEINWERFER` | `0x2D2` | Headlamp washer enable | `00`/`01` | HIGH | option tied |

### Raw-style excerpt (anonymized session)

```
# SAM_F read fragment — IDs are parameter family indices from contributor notes
0x2A0 := 02
0x2A4 := 4B
0x2B8 := 01
0x2C0 := 01
```

---

## SAM_R — Tail / Stop / Rear Fog

| Handle | Hex ID | Function | Notes | Conf |
|--------|--------|----------|-------|------|
| `SCHLUSSELLEUCHTE_MODUS` | `0x320` | Tail light / standing light behavior with key | EU vs US | MED |
| `NEBELSCHLUSSLEUCHTE` | `0x328` | Rear fog availability | US cars often coded out | HIGH |
| `SL_BREMSLICHT_ROOF` | `0x331` | **Third brake / CHMSL coordination with roof** | see interlock | LOW — name community-assigned |
| `KOFFERRAUM_BELEUCHTUNG` | `0x340` | Trunk lamp logic | tied to rear SAM | MED |

> **@sl_roof_diag · 2022-11-08 · R231 SL400:** When VRM reports `transition`, SAM_R dims certain outputs; trace showed repeated `0x331` dependency — **LOW** confidence on bitfield.

---

## Convertible Interlock — Roof Motor vs Lighting

Observed **logical** dependencies (not full wiring). Exact bitmask **WANTED**.

| Roof state (conceptual) | Effect on exterior lighting (reported) | Conf |
|-------------------------|----------------------------------------|------|
| Fully closed + latched | Normal DRL / tail / welcome sequences | HIGH |
| Moving / intermediate | Welcome **may** abort; puddle **suppressed** in some logs | MED |
| Open / stowed | DRL policy unchanged; **rear fog** may be inhibited | LOW |
| Fault / implausible | SAM may force **parking light only** mode | MED |

**Vediamo 4.x path:** `VRM` / roof control module + `SAM_F`/`SAM_R` cross-conditions — contributor screenshots show **linked** personalization blocks; hex keys differ from W205.

```
# Illustrative pseudo-trace (NOT raw CAN)
# RoofState: 0x00=closed 0x01=moving 0x02=open
# SAM_R 0x331 bit7 asserted when RoofState != 0x00 → CHMSL deferred
```

---

## CAN / Body Bus (sparse — research gaps)

R231 shares family buses with **W222-era** components; IDs below are **placeholders for log correlation**, not Daimler-confirmed names.

| Bus (name in logs) | Example ID | Payload note | Conf |
|--------------------|------------|--------------|------|
| Interior / body | `0x3A1` | ambient level mirror to SAM | LOW |
| Exterior | `0x2F8` | tail status mirror | LOW |
| VRM link | `0x4C2` | roof position broadcast (guess) | LOW |

---

## Confidence Legend

- **HIGH:** Multiple independent logs or matches documented MB family behavior.
- **MED:** 2–3 vehicles or strong single trace + partial cross-chassis match.
- **LOW:** Single screenshot, incomplete paste, or inferred naming.

---

## Resources

- **MBWorld R231 forum:** https://mbworld.org/forums/r231-sl-class/
- **BenzWorld SL:** https://www.benzworld.org/forums/f12/
- **OpenDBC (reference only):** https://github.com/commaai/opendbc
- **DTS Monaco / Vediamo discussion (community):** search `mbworld` + `Vediamo 4` + `R231` (no stable single URL)

---

## TODO / WANTED

- [ ] Full SAM_R hex map for R231 vs R172 (shared part numbers?)
- [ ] Confirmed **raw CAN IDs** for roof→SAM lighting suppress (SavvyCAN captures)
- [ ] US vs EU rear fog + CHMSL table for SL550 vs SL63
- [ ] Vediamo 4.03 vs 4.02 dataset diff for SAM_F (`0x2B1` visibility)
- [ ] Photo/trace of **third brake light** behavior mid-roof-cycle (video + CAN)
