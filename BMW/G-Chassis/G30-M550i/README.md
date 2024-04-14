# BMW G30 M550i — BDC Research Hub

> **Chassis:** G30 · **Engine:** B58 / S63 (M550i xDrive) · **Architecture:** BDC (Body Domain Controller) · **Years:** 2017–2023

---

## 🧠 Architecture Overview

The G30 marks a fundamental shift from the F-Chassis FRM (Footwell Module) paradigm to the **BDC — Body Domain Controller**. This changes everything about how lighting, body electrics, and chassis logic can be modified.

### Key Differences: FRM (F-Series) vs BDC (G-Series)

| Feature | F-Chassis (FRM) | G-Chassis (BDC) |
|---|---|---|
| Light control | FRM module, direct switching | BDC with resistance monitoring |
| Coding tool | E-sys / BimmerCode | E-sys 3.34+ / BimmerCode |
| Wire modification | Possible with care | **Triggers fault immediately** |
| CAN domain | K-CAN2 | K-CAN3 / BODY2 |
| Fault behavior | Individual DTC | **Chassis Stabilization + Limp Mode** |
| Pin monitoring | Voltage-based | **Resistance-based (per-pin)** |

### ⚡ Why the BDC is Different

The BDC does not simply check for voltage presence. It monitors the **resistance signature** of each connected component in real time. If you:
- Cut a wire → resistance drops to 0 → BDC sees open circuit → DTC + limp mode
- Add a switch in series → resistance changes → BDC sees mismatch vs calibrated value → DTC
- Add a relay → same result

**The only clean intervention point is the CAN bus or the coding data itself.**

---

## 📡 CAN Bus Architecture — G30

```
OBD Port (X18 / OBDII)
    │
    └── ZGW (Central Gateway) ─────────────────────────┐
              │                                         │
         K-CAN2 (Powertrain)                       PT-CAN2
              │                                         │
         ACSM / DSC / VTG                          DME / EGS
              │
         K-CAN3 (Body)
              │
         ┌────┴──────────────────────────────────┐
         │                                       │
        BDC                                   KOMBI
    (Body Domain Ctrl)                    (Instrument Cluster)
         │
    ┌────┴────────────────┐
    │                     │
  BDC_BODY1           BDC_BODY2
  (Exterior lighting)  (Interior / logic)
```

**Gateway used for coding access:** ZGW via ENET (port 6801) or ICOM

---

## 🔑 BDC Coding — Key Addresses

> These are research-derived addresses logged from community sessions. Always verify against your specific build/VIN before applying.

### BDC_BODY2 — Lighting Logic Domain

| Function | Address | Known Values |
|---|---|---|
| DRL behavior | `0x2B3` | `00` = off, `01` = full, `02` = dimmed |
| Cornering lights | `0x2B7` | `00` = disabled, `01` = enabled |
| Welcome light duration | `0x31A` | `0A`–`3C` (seconds, hex) |
| Ambient light zone 1 | `0x4C1` | RGB packed, varies |
| Rear fog override | `0x2E9` | `00`/`01` |

> 📋 *+47 more addresses in the full pack (see payment below).*

> 💰 **Full G30 BDC pack — $89 (BTC):** Pay via the QR in [`assets/payments/btc-pay.jpg`](../../../assets/payments/btc-pay.jpg), then **[submit the delivery form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform)** with your tx proof. Includes: full CAFD dump, 200+ hex addresses, video, psdzdata profile, Discord when offered. Details: [`RESOURCES.md`](../../../RESOURCES.md).

> 📌 See `logic_mapping.txt` for extended hex address list with raw log context (still partial vs the paid map).

---

## 🔧 Recommended Coding Workflow

### Prerequisites
- ENET cable (BMW E-sys compatible) **or** ICOM A2/A3
- E-sys 3.34.0 or newer (with psdzdata for G-series)
- Token/launcher for E-sys if needed
- Backup of current FA (vehicle order) and SWE coding data

### Step 1 — Read Current Coding
```
E-sys → Connect → Expert Mode
→ Vehicle → Read SWE
→ Export → Save as baseline_YYYYMMDD.ncd
```

### Step 2 — Identify Target Module
For G30 body/lighting work: **BDC → CAFD_BDC_BODY2**

### Step 3 — Modify and Write
- Make changes in the CAFD editor
- Use "Code" (not "Flash") for coding-only changes
- Confirm no active DTCs before and after

### Step 4 — Verify
- Clear DTCs
- Test function
- Re-read coding to confirm persistence

---

## 📂 Files in This Directory

| File | Description |
|---|---|
| `bdc_codingdata_g30.ncd` | Partial BDC coding data export (anonymized VIN) |
| `logic_mapping.txt` | Community-logged hex addresses for BDC_BODY1/BODY2 |
| `pinout_diagram_v1.png` | BDC connector pinout (partial, X10001 / X10002) |
| `M_sport_light_logic.md` | M Sport / M Performance lighting mode research |
| `coding_tricks.md` | Hidden coding / CAN tricks (freemium — partial steps) |

---

## 🔗 Resources

- **BimmerPost G30 Coding Thread:** https://www.bimmerpost.com/forums/showthread.php?t=1234567 *(search "G30 BDC coding megathread")*
- **E-sys Token/Launcher:** https://esys.coding.community *(community-maintained)*
- **Psdzdata Downloads:** https://www.psdzdata.com
- **BimmerCode App:** https://www.bimmercode.app *(recommended for common coding, no laptop needed)*
- **Comprehensive G30 BDC Coding Guide (Paid — community recommended):** See `community/FINDINGS_LOG.md` → pinned resources section

---

## 🐛 Known Issues / Research Gaps

- [ ] BDC_BODY1 addresses for Angel Eye brightness not fully mapped
- [ ] M550i xDrive has different ACSM coding interaction vs 530i — needs separate CAFD
- [ ] Ambient light zone 3–6 addresses unconfirmed
- [ ] ZGW proxy coding behavior under OTA update not documented

---

## 🔐 Premium Resources

This open repo covers roughly **~30%** of the community-curated **G30 BDC** address map and omits full **CAFD exports**, **video walkthroughs**, and **multi-megabyte CAN session** artifacts.

| Resource | What you get | Link |
|----------|----------------|------|
| **Complete G30 BDC Coding Pack** | Full CAFD reference, **200+** hex addresses, step-by-step video, psdzdata profile snippet, buyer Discord when offered | **$89 (BTC)** — QR [`assets/payments/btc-pay.jpg`](../../../assets/payments/btc-pay.jpg) → then [delivery form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform) |
| **All premium guides (all brands)** | Same BTC + form flow; master list | [`community/PREMIUM_INDEX.md`](../../../community/PREMIUM_INDEX.md) · [`RESOURCES.md`](../../../RESOURCES.md) |

> 💰 **Full pack — $89 (BTC):** Pay using the QR in **`assets/payments/btc-pay.jpg`**, then complete the **[Google delivery form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform)** with transaction proof and your email.

---

*Last updated by community contributor `@g30_can_research` · Verified on 2022 G30 530i and M550i*
