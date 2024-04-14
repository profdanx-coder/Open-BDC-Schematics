# G80 M3 Competition — CAFD_MTRACK Research

```yaml
Vehicle:      G80 M3 Competition (S58), xDrive + RWD logs mixed; note drivetrain when applying
Tool:         E-sys 3.34.1+ (required for stable M-track / DSC-related CAFD on G8x)
Status:       PARTIAL — traction thresholds partially logged; MDM map incomplete
Last Updated: 2024-04-14
```

---

## Module: CAFD_MTRACK (naming varies by psdzdata)

Community sessions show **M traction**, **MDM (M Dynamic Mode)**, and **launch** related fields under a cluster often labeled **MTRACK** or **M_TRACTION** in CAFD exports. Exact menu string depends on **I-step**.

> **@m3_comp_log · 2022-02-02 · G80 M3 Comp xDrive:** Write to M traction block without **DSC** in passive state caused **no immediate DTC** but MDM felt "wrong" until ignition cycle — anecdotal, **LOW** n.

---

## E-sys Version Gate

| Tool version | Observation | Conf |
|--------------|---------------|------|
| **< 3.34.1** | Partial CAFD visibility; some writes silently reverted | MED — forum |
| **≥ 3.34.1** | MTRACK subtree stable on 2022+ I-level | HIGH — contributor consensus |
| ICOM / ENET | ENET acceptable for coding-only | HIGH |

---

## Launch Control Parameters (partial)

Hex keys below are **CAFD parameter indices** from anonymized exports — **not** CAN arbitration IDs.

| Handle (export) | Hex ID | Interpretation | Example | Conf |
|-----------------|--------|----------------|---------|------|
| `M_LAUNCH_ENABLE` | `0x5A0` | Master enable / market | `00`/`01` | MED |
| `M_LAUNCH_RPM1` | `0x5A1` | Primary target band | `0x0FA0`–`0x1388` seen | LOW |
| `M_LAUNCH_MAX_SLIP` | `0x5A2` | allowed slip window | opaque | LOW |
| `M_LAUNCH_BRAKE_REQ` | `0x5A3` | brake pressure threshold class | `01` typical | LOW |

```
# Fragment — values illustrative
M_LAUNCH_ENABLE   = 01
M_LAUNCH_RPM1     = 0x1194    # 4500 decimal — VERIFY
M_LAUNCH_MAX_SLIP = 0x14
```

> **@s58_shark · 2023-06-18 · G80 M3:** Dealer insisted launch RPM **not customer adjustable**; E-sys still showed **readable** fields — may be **read-only** on some I-steps. **MED** confusion between UI vs CAFD access mode.

---

## M Traction Threshold (5% Steps)

Community reports: traction assist reduction is quantized in **~5%** steps in one subtree (possibly UI mapping).

| Step index (log) | Hex | Approx meaning | Conf |
|------------------|-----|----------------|------|
| `M_TRAC_STEP_00` | `0x5B0` | baseline MDM | LOW |
| `M_TRAC_STEP_01` | `0x5B1` | +5% | LOW |
| ... | ... | ... | ... |
| `M_TRAC_STEP_0C` | `0x5BC` | +60% (?) | LOW |

**HIGH confidence** that **discrete steps exist** in UI; **LOW confidence** that `0x5B0` block is 1:1 with those steps on all cars.

> **@mdm_trace · 2022-11-09 · G80 M3 Comp:** Changing **one** byte shifted MDM allow **noticeably** in wet lot test — no controlled telemetry. **LOW** evidence strength.

---

## Active Exhaust Mode (S58 coordination)

Exhaust flaps and **M Sound** interact with **DME**; MTRACK/PCM-like flags may only **gate** behavior.

| Token | Hex | Note | Conf |
|-------|-----|------|------|
| `M_EXH_MODE_UI` | `0x4D2` | UI persistence | LOW |
| `M_EXH_TRACK_BIAS` | `0x4D3` | louder in M modes | LOW |
| `OPF_COMPLIANCE` | `0x4CF` | EU market lockouts | MED |

---

## MDM Calibration

MDM is **composite** (DSC + M diff + steering map). CAFD_MTRACK may expose **bias** not full slip control law.

| Area | Research status |
|------|-----------------|
| Yaw allow | single-byte hints in logs — **unverified** |
| Rear-bias xDrive | separate CAFD in VTG — **out of scope** |
| Steering weight link | rumored coupling to `0x5C0` block | LOW |

```
# Speculative grouping from one export (DO NOT APPLY BLINDLY)
0x5C0 — MDM_YAW_BIAS ?
0x5C1 — MDM_LAT_ACCEL_CAP ?
```

---

## xDrive vs RWD Caveat

Competition **xDrive** exports include **additional keys** (VTG). Blind copy from RWD NCD → **risk**.

| Drivetrain | Note |
|------------|------|
| RWD | Cleaner MTRACK-only experiments |
| xDrive | Verify VTG + DSC harmonization before launch tweaks |

---

## Resources

- **BimmerPost G80:** https://www.bimmerpost.com/forums/forumdisplay.php?f=30
- **BimmerForums M3/M4:** https://www.bimmerforums.com/forums/forumdisplay.php?f=141
- **E-sys / psdzdata:** community mirrors — match your **I-step**
- **OpenDBC:** https://github.com/commaai/opendbc

---

## TODO / WANTED

- [ ] Side-by-side NCD: **G80 Comp RWD vs xDrive** MTRACK block only
- [ ] Verify **5% step** mapping to actual DSC torque intervention (logger)
- [ ] I-step matrix: which versions make launch fields **read-only**
- [ ] MDM: identify exact **DSC submodule** vs MTRACK ownership
- [ ] EU OPF: exhaust token interaction with `M_EXH_*` block
