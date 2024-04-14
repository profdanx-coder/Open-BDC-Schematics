# Taycan Turbo S — VCS / Comfort CAN Research (HV-aware)

```yaml
Vehicle:      Taycan Turbo S (J1), pre-2022 logs + 2022 gateway refresh notes
Tool:         CANalyzer / SavvyCAN / PIWIS traces (mixed); **no HV work without training**
Status:       PARTIAL — comfort bus mapped in spots; VCS internal routing speculative
Last Updated: 2024-04-14
```

---

## VCS Gateway Role

The **Vehicle Connectivity Services / gateway stack** on J1 Taycan aggregates **multiple logical buses**. Community logs distinguish roughly:

| Domain | Content (high level) | Safety class | Conf |
|--------|----------------------|--------------|------|
| Powertrain / e-drive | inverter, e-motor temps, torque arbitration | **HV / safety** | HIGH — service manual pattern |
| Chassis | brakes, steering, suspension | high integrity | MED |
| Body / comfort | doors, ambient, welcome, HVAC UI | QM / mixed | MED |
| OBD / legislated | ISO-TP, UDS on gateway | regulated | HIGH |

> **@taycan_vcs · 2023-03-30 · Taycan Turbo S:** After 2021.x gateway software, some **previously idle** IDs on body bus changed periodicity — regression testing needed for dataloggers.

---

## HV Bus Architecture (simplified, non-service)

```
[HV battery] <──> [Battery management] <──> [eAxle / inverter]
                        │
                        ├── isolation monitor / IMD (conceptual)
                        └── gateway / VCS (logical separation in software)
```

**HV safety requirements (community reminder, not legal advice):**

- No probing of orange harness without **HV-qualified** PPE and de-energize procedure.
- OBD port is **not** a safe place to assume "low voltage only" — gateway bridges domains.
- Logging comfort CAN **does not** imply access to torque or isolation data.

---

## OBD Access — J1939 + Proprietary Extensions

Taycan exposes **legislated OBD** through the gateway. Contributors report:

| Aspect | Observation | Conf |
|--------|-------------|------|
| J1939-style frames | Present on some **fleet / commercial** configurations; passenger logs mixed | LOW |
| Manufacturer extensions | Proprietary PGNs / UDS services on gateway | MED |
| UDS on OBD | Standard 0x7E0/0x7E8 style sessions in logs | HIGH |

```
# Illustrative OBD-II CAN arbitration (gateway, not comfort payload)
# TX 0x7E0  03 22 F1 90 ...   # example UDS ReadDataByIdentifier pattern
# RX 0x7E8  ...
```

> **@obd_j1 · 2022-07-07 · Taycan 4S:** Generic ELM327 saw **only** minimal PID support; full data needed **UDS** + known DIDs — list not stable across SW.

---

## Comfort Bus — Known / Suspected CAN IDs

**Warning:** IDs below are **community-correlated** from partial logs. Byte semantics **incomplete**. Multiplexing likely.

| CAN ID | DLC | Direction (typ.) | Suspected function | Conf | Source |
|--------|-----|------------------|--------------------|------|--------|
| `0x2B3` | 8 | BCM → interior | Ambient zone 0 brightness / color index | LOW | 2-car log |
| `0x2C1` | 8 | door module | FL door status + puddle request | MED | door open A/B test |
| `0x2C2` | 8 | door module | FR mirror / puddle | LOW | inferred symmetry |
| `0x31A` | 8 | BCM | Welcome light phase / duration | MED | matches Porsche body patterns |
| `0x340` | 8 | cluster / BCM | Ambient scene select | LOW | single capture |
| `0x3F1` | 8 | VCS → body | **Welcome choreography** coordinator (guess) | LOW | nickname only |

### Welcome / ambient excerpt (anonymized)

```
# Timestamp ms | ID    | Data
     102.4      | 0x31A | 01 0E 00 00 00 00 00 00   # welcome phase?
     102.8      | 0x2B3 | 3C 1A 2F 00 00 00 00 00   # RGB-ish — unverified
     103.2      | 0x3F1 | 00 01 FF 00 00 00 00 00
```

> **@ambient_j1 · 2023-01-21 · Taycan Turbo S:** Door open event always preceded burst on **`0x2C1`**; **HIGH** confidence on correlation, **LOW** on bitfield.

---

## Doors — Handle / Latch Correlation

| ID | Note | Conf |
|----|------|------|
| `0x2C1` | FL cluster | MED |
| `0x2C2` | FR cluster | LOW |
| `0x2C3` | RL | LOW |
| `0x2C4` | RR | LOW |

**Gap:** Rear IDs unconfirmed on LHD vs RHD.

---

## VCS — Research Gaps

- Internal **Ethernet** backplane (SOME/IP vs proprietary) not captured in-repo.
- Which functions **tunnel** over CAN vs IP after MY2022 update: **OPEN**.
- Full matrix of **gateway firmware** vs ID map: **WANTED**.

---

## Resources

- **TaycanForum EV / coding:** https://taycanforum.com/
- **Rennlist Taycan:** https://rennlist.com/forums/taycan/
- **OpenDBC:** https://github.com/commaai/opendbc (verify against your MY)
- **SAE J1939 overview:** https://www.sae.org/standards/content/j1939/ (spec is paid; link is hub)

---

## TODO / WANTED

- [ ] MY2022+ gateway flash: side-by-side CAN ID diff (same VIN pre/post)
- [ ] Confirmed byte map for `0x2B3` ambient (RGB vs indexed)
- [ ] RHD door ID confirmation
- [ ] Legitimate UDS DID list for **body** personalization (dealer PIWIS export)
- [ ] **HV-free** tap points recommended for comfort-only logging (connector IDs)
