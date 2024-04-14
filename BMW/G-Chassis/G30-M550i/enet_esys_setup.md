# ENET + E-sys Setup Guide — G30 M550i

> Complete setup from scratch for Windows. Mac users: run E-sys in a VM.

---

## Hardware

**ENET Cable** — OBD II to RJ45 Ethernet  
- Buy: Search "BMW ENET cable E-sys" on Amazon/AliExpress (~$10–15)
- Avoid: USB OBD adapters — they do NOT work with E-sys
- Confirm: Cable should have OBD male → RJ45 female

**Laptop Requirements**
- Windows 10/11 (64-bit)
- Ethernet port (use USB-to-Ethernet adapter if needed — NOT WiFi)
- Java 8 (32-bit) installed
- 50GB free for psdzdata

---

## Software Stack

| Software | Version | Source |
|---|---|---|
| E-sys | 3.34.1 | esys.us (community) |
| E-sys Launcher / Token | Latest | esys.us |
| Java 8 JRE 32-bit | 8u351 | adoptium.net |
| psdzdata | 4.33.1x | psdzdata.com |

---

## Network Configuration

1. Connect ENET cable: laptop ethernet → OBD port
2. Windows → Network Adapter Settings → ENET adapter
3. Set static IP:
   - IP: `169.254.1.10`
   - Subnet: `255.255.0.0`
   - Gateway: (leave blank)
4. Ignition ON (engine off)
5. Ping test: `ping 169.254.x.x` — car responds if connected correctly
   - Car's IP is typically `169.254.1.1` or auto-assigned in `169.254.x.x` range

---

## E-sys First Launch

```
1. Install Java 8 (32-bit) FIRST
2. Extract E-sys to C:\ESys\
3. Run E-sys Launcher → patch → launch
4. File → Settings:
   - PSDZDATA path: C:\psdzdata\
   - Interface: ENET
5. Connect → Vehicle → Read VIN
6. Confirm: G30 detected, all modules listed
```

---

## psdzdata Installation

psdzdata is the BMW ECU database. G-series requires version 4.33+.

```
1. Download from psdzdata.com (account required)
2. Extract to C:\psdzdata\
3. Folder structure must be:
   C:\psdzdata\
     ├── psdzdata\
     │   ├── swdaten\
     │   ├── cafdaten\
     │   └── ...
4. E-sys → Settings → psdzdata path → browse to C:\psdzdata\
5. Restart E-sys
```

---

## Troubleshooting

| Issue | Fix |
|---|---|
| "No vehicle found" | Check IP config, ignition ON, cable seated |
| "psdzdata not found" | Verify path in settings, check folder structure |
| "Token invalid" | Re-run E-sys Launcher, refresh token |
| Coding write fails | Battery voltage too low — connect charger |
| Module not in list | psdzdata version too old for your build week |

---

## BimmerCode Alternative (No Laptop)

For common G30 M550i mods, BimmerCode on iOS/Android is easier:
- App: https://www.bimmercode.app
- Adapter: BimmerCode-certified OBD adapter (see their site)
- Expert mode: unlock in app settings for raw CAFD access
- Covers ~80% of what E-sys does for body coding

> E-sys is required for: ZGW proxy coding, full BODY1 matrix LED map, psdzdata-level CAFD access
