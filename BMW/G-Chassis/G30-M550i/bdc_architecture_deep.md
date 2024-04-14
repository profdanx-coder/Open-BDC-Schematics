# G30 BDC Deep Architecture — 2018+ M550i

> **Specific to:** G30 M550i (B58TU / S63 xDrive), Production 2018–2023
> **BDC Hardware:** Continental MPC5748G-based, BDC_v2 (pre-LCI) / BDC_v3 (LCI 07/2020+)

---

## Why the M550i is Different from 530i/540i

The M550i shares the G30 body but has unique BDC CAFD entries tied to its SA (Sonderausstattung) option codes:

| Option | Description | BDC Impact |
|---|---|---|
| P0337A | M Sport Package | Unlocks M_LIGHT_LOGIC_EN |
| S0552A | Adaptive LED headlights | Enables MATRIX_LED_LOGIC block |
| S0563A | Laserlight (markets) | Separate CAFD_LASER block |
| S0688A | Active steering | Additional BDC↔EPS sync frame |
| P0760A | M Sport brakes | Brake cooling DTC sensitivity change |
| S0508A | Ambient light (ext.) | Full 6-zone ambient available |

**Key rule:** If your M550i FA (vehicle order) doesn't contain the option code, the CAFD entry exists but writes are rejected silently or revert on next coding cycle.

---

## BDC Internal Module Split

```
BDC (Continental MPC5748G)
├── BDC_BODY1        ← Exterior lighting ECU logic
│   ├── Headlights (adaptive LED / matrix / laser)
│   ├── DRL
│   ├── Angel eyes / icon lights
│   ├── Front indicators
│   └── Cornering lights
│
├── BDC_BODY2        ← Interior + chassis logic
│   ├── Door lock / unlock logic
│   ├── Mirror fold
│   ├── Soft close
│   ├── Ambient interior lighting
│   ├── Welcome / goodbye lighting
│   └── Speed-dependent auto-lock
│
├── BDC_KOMFORT      ← Comfort access + keyless
│   ├── Comfort Access (CA) antenna zones
│   ├── Fingerprint sensor (LCI)
│   └── Remote engine start (where equipped)
│
└── BDC_DIAG         ← Diagnostic + resistance monitoring
    ├── Pin resistance table (calibrated per VIN)
    ├── DTC generation logic
    └── Chassis Stabilization trigger interface
```

---

## Resistance Monitoring — Technical Detail

The BDC_DIAG submodule stores a **calibrated resistance baseline** for every monitored output pin, set during end-of-line production testing. Values are stored in non-volatile memory.

**Monitoring cycle:** ~180–220ms per pin scan  
**Fault threshold:** ±15% deviation from baseline  
**Fault response:**
1. Set DTC in BDC
2. Send fault frame on K-CAN3 to ZGW
3. ZGW propagates to KOMBI → CC-ID 195 displayed
4. If safety-relevant pin: DSC limp mode engaged

**Confirmed resistance-monitored pins on G30 M550i:**

| Circuit | Connector | Pin | Baseline Ω (approx) |
|---|---|---|---|
| DRL Left | X10001 | 4 | 8.2 Ω |
| DRL Right | X10001 | 5 | 8.2 Ω |
| Headlight Left PWM | X10001 | 6 | 12.0 Ω |
| Headlight Right PWM | X10001 | 7 | 12.0 Ω |
| Angel Eye Left | X10001 | 8 | 6.8 Ω |
| Angel Eye Right | X10001 | 9 | 6.8 Ω |
| Rear Left Tail | X10003 | 2 | 8.2 Ω |
| Rear Right Tail | X10003 | 3 | 8.2 Ω |

> ⚠️ Values above are community-estimated from CAN log resistance frames. Not OEM spec. Do not use for calibration.

---

## CAN Frame Deep Dive — K-CAN3 Body Bus

### Frame: 0x2B3 — DRL Mode (BDC_BODY2)
```
Byte: [0x01]
  0x00 = DRL fully disabled
  0x01 = DRL active (normal)
  0x02 = DRL dimmed (follow-me-home mode)
  0x03 = DRL animation only (LCI icon lights)
```

### Frame: 0x31A — Welcome Light Duration (BDC_BODY2)
```
Byte: [0x1E]  = 30 seconds (0x1E = 30 decimal)
Range: 0x00 (off) to 0x78 (120 seconds)
Increment: 1 second per hex unit
```

### Frame: 0x4D1 — Matrix LED Mode (BDC_BODY1, M550i Adaptive LED only)
```
Byte 0: Mode
  0x00 = Basic LED (no matrix)
  0x01 = Full matrix adaptive
  0x02 = Motorway beam (highway mode)
  0x03 = City beam (reduced glare)

Byte 1: Segment override (bitmask, 8 segments)
  0xFF = all segments active
  0x00 = all segments off (blackout — no DTC if matrix mode enabled)
```

### Frame: 0x4C1 — Ambient Zone 1 RGB (BDC_BODY1)
```
Byte 0: Red   (0x00–0xFF)
Byte 1: Green (0x00–0xFF)
Byte 2: Blue  (0x00–0xFF)

Example: Ice Blue = 0x1A 0x4A 0xFF
Example: Red      = 0xFF 0x00 0x00
Example: Off      = 0x00 0x00 0x00
```

---

## E-sys Step-by-Step — G30 M550i BDC Coding

### Prerequisites Checklist
- [ ] ENET cable (OBD → RJ45 Ethernet) — NOT USB OBD
- [ ] E-sys 3.34.1 (required for G-series psdzdata)
- [ ] Psdzdata 4.33.1x or newer (G30 LCI support)
- [ ] Battery charger connected (maintain >12.8V during coding)
- [ ] All doors closed, ignition ON (not engine)
- [ ] Baseline NCD export saved before any changes

### Connection
```
E-sys → File → Settings → Connection
  Interface: ENET
  IP: 169.254.x.x (auto-assign from car)
  Port: 6801
→ Connect
→ Vehicle → Read VIN → Confirm G30
```

### Read BDC Coding
```
E-sys → Expert Mode
→ Vehicle → ECU List → BDC
→ Read SWE → Export NCD
→ Save: G30_M550i_BDC_BASELINE_YYYYMMDD.ncd
```

### Modify CAFD
```
→ BDC → CAFD_BDC_BODY2
→ Locate parameter (use Ctrl+F)
→ Change value
→ Code (NOT Flash — coding only)
→ Read back to verify persistence
```

### Post-Coding
```
→ DTC → Read All → Clear
→ Test function manually
→ Re-read NCD → Compare to baseline using scripts/hex_diff.py
```

---

## M550i-Specific Known Working Coding Changes

All verified on 2018–2022 G30 M550i xDrive via E-sys or BimmerCode Expert:

| Change | Module | Parameter | Value | Notes |
|---|---|---|---|---|
| Disable DRL | BDC_BODY1 | DRL_MODE | 00 | No DTC — circuit intact |
| DRL full brightness | BDC_BODY1 | DRL_BRIGHTNESS | 63 | 100% |
| Matrix LED enable | BDC_BODY1 | MATRIX_LED_LOGIC | 01 | Requires S0552A option |
| Angel eye off (coded) | BDC_BODY1 | ANGEL_EYE_BRIGHTNESS | 00 | No DTC |
| Welcome light 60s | BDC_BODY2 | WELCOME_LIGHT | 3C | 60 seconds |
| Mirror fold on lock | BDC_BODY2 | MIRROR_FOLD_LOCK | 01 | |
| Auto lock at 30kmh | BDC_BODY2 | AUTO_LOCK_SPEED | 1E | |
| Ambient Zone 1 custom | BDC_BODY1 | AMBIENT_ZONE1 | 1A4AFF | Ice blue |
| M Sport lighting on | BDC_BODY1 | M_LIGHT_LOGIC_EN | 01 | Requires P0337A |
| LCI icon animation | BDC_BODY1 | ICON_LIGHT_ANIM | 01 | LCI only (2020+) |

---

## Community Session Logs — M550i Specific

> **@m550_lab · 2023-11 · 2021 M550i xDrive (LCI)**
> Full blackout build — DRL, angel eyes, tail dim all set to 0x00 via BimmerCode Expert.
> Zero DTCs. Car passed annual inspection. Ambient light unaffected.
> Took 3 attempts with BimmerCode — app timed out twice. E-sys more reliable for BODY1.

> **@g30_esys_eu · 2022-01 · 2018 M550i (Pre-LCI)**
> Pre-LCI CAFD_BDC_BODY1 version is v2.x — DO NOT apply LCI CAFD export.
> Attempting LCI CAFD on pre-LCI hardware gives silent fail on some params,
> and active DTC 9C81 on others. Always match psdzdata version to build week.

> **@xdrive_coder · 2023-09 · 2020 M550i xDrive**
> Tried ICON_LIGHT_ANIM on pre-LCI hardware (build week 03/2020 — just before LCI cutoff).
> Wrote successfully, no DTC, but animation didn't trigger — hardware not present.
> Confirmed: LCI animation requires build week 07/2020 or later.
