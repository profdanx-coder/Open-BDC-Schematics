# Porsche 992 GT3 (992.1 / launch era) — PCM / PIWIS III Coding Map

```yaml
Vehicle:      992 GT3 (9YA), MY 2020–2022 logs (incl. Touring where noted)
Tool:         PIWIS III (PT3G VCI), Porsche PIWIS license levels as applicable
Status:       COMMUNITY PARTIAL — dealer-only parameters; access level gates not fully mapped
Last Updated: 2024-04-14
```

---

## PIWIS Access Levels (992 context)

| Level / mode | Typical capability | Notes | Conf |
|--------------|-------------------|-------|------|
| Workshop / standard | Read fault, calibrate consumer items | Sport Chrono layout often here | MED — forum consensus |
| Engineering / extended | Drivetrain thresholds, PASM/PDK maps | **Not available** to independent workshops | LOW — anecdotal |
| Factory / logistics | Full variant coding | VIN-locked; misuse → brick | HIGH — PIWIS docs leak pattern |

> **@piwis_or_bust · 2023-02-19 · 992 GT3:** Parameter set for **rear axle steering** showed **greyed** until session logged in with **dealer+** certificate — could be token; could be car line. Treat as **MED**: environment-dependent.

**Do not assume** independent PIWIS clones expose the same tree as a current dealer PT3G session.

---

## PCM — Sport Chrono & Display

| Function | PIWIS path (approximate) | Values / range | Conf | Source |
|----------|-------------------------|----------------|------|--------|
| Chrono stopwatch layout | PCM → Personalization → Sport Chrono | factory / alternate | MED | Rennlist threads |
| Lap trigger behavior | PCM → Sport / Track | market bundles | LOW | single screenshot |
| Rev match display | PCM → PDK display options | on/off | MED | GT3 owner log |
| Track Precision availability | PCM / connectivity bundle | tied to hardware + region | HIGH | Porsche option docs |

---

## PDK — Launch / Threshold Parameters

Community-reported **coding-class** handles (hex = internal parameter family index from traces, **not** CAN frame ID).

| Handle (log) | Hex key | Interpretation | Example | Conf |
|--------------|---------|----------------|---------|------|
| `PDK_LAUNCH_RPM_MAX` | `0x4A2` | Upper RPM hold for launch | `0x2EE0` (? 12000 — **verify**) | LOW |
| `PDK_LAUNCH_RPM_TARGET` | `0x4A3` | Target band | `0x0FA0`–`0x1388` band seen | LOW |
| `PDK_LAUNCH_CLUTCH_FILL` | `0x4B0` | clutch fill strategy | opaque | LOW |
| `LAUNCH_ENABLE_MARKET` | `0x4C1` | regional gate | `00`/`01` | MED |

> **@pdk_trace_992 · 2022-08-01 · 992 GT3:** Saw `0x4A3` change correlate with **higher** launch rpm allowed after PIWIS session — no before/after dragy posted. **LOW** confidence: could be coincidence with trans adapt reset.

```
# Pseudo readout fragment
PDK_LAUNCH_RPM_TARGET = 0x1194   # 4500 decimal — illustrative only
LAUNCH_ENABLE_MARKET   = 01
```

---

## Active Rear Steering — Sensitivity / Maps

992 GT3 uses rear axle steering tied to PCM/PASM coordination. **Full map addresses not public.**

| Topic | Hex / token | Notes | Conf |
|-------|-------------|-------|------|
| Base sensitivity curve | `0x5E0` (placeholder) | community guess from one VCI dump | LOW |
| Track mode bias | `0x5E1` | may duplicate PASM "Track" | LOW |
| Failure / dephase | DTC in **rear axle steering** module | PCM may only *display* | MED |

> **@rennlist_nick · 2023-12-12 · 992 GT3 Touring:** Dealer refused to adjust rear steer "feel"; PIWIS showed **read-only** on that subtree — suggests **FA / calibration** lock, not PCM-only.

---

## Exhaust Mode / Sound Symposer

Exhaust strategy spans **DME**, **PSE valve** (if equipped), and PCM UI enablement.

| Layer | Research note | Conf |
|-------|---------------|------|
| PCM button availability | Often **FA / country** | HIGH |
| Valve duty | ME-side; not PCM CAFD | MED | 
| Track exhaust in cold | composite condition DME+PCM | LOW |

Hex tokens from mixed logs (treat as **illustrative**):

| Token | Hex | Meaning (community) | Conf |
|-------|-----|---------------------|------|
| `EXH_UI_SPORT_PLUS` | `0x3D2` | UI shows sport+ exhaust | LOW |
| `PSE_PRESENT` | `0x3D0` | hardware flag | MED |

---

## Security & Ethics

- Many PIWIS parameters are **protected** for emissions / noise regulations.
- Documenting **thresholds** for competition use on **closed course** only — contributors must comply with local law.
- Wrong writes to PDK calibration have caused **limp** until reflash (anecdotal, **LOW** n).

---

## Resources

- **Rennlist 992 GT3:** https://rennlist.com/forums/992-gt3/
- **6SpeedOnline Porsche:** https://www.6speedonline.com/forums/forumdisplay.php?f=1
- **PIWIS general discussion:** search `PT3G` + `PIWIS III` on above forums (threads move frequently)
- **OpenDBC Porsche (generic):** https://github.com/commaai/opendbc

---

## TODO / WANTED

- [ ] Screen recording of PIWIS tree with **access level** visible for PDK launch params
- [ ] Before/after **launch RPM** with verified hex write + dragy
- [ ] Rear steer: confirm which ECU owns map (PCM vs dedicated RAS ECU)
- [ ] EU vs US OPF exhaust token diff for 992 GT3
- [ ] PCM firmware version matrix (MY20 vs MY22) vs parameter availability
