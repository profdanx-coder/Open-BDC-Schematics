# 🔧 open-body-network-research

> **Community-sourced CAN bus research, body-module coding data, and ECU logic mappings for modern European chassis.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Contributors](https://img.shields.io/github/contributors/chassis-logic/open-body-network-research)]()
[![Status](https://img.shields.io/badge/status-active%20research-blue)]()

---

## ⚠️ Disclaimer

This repository contains **research and educational material** on automotive CAN bus systems, ECU architecture, and body domain controller logic. All information is shared for **diagnostic, research, and engineering purposes only**.

- Do not use any coding changes on public roads without understanding full system implications
- Always have a backup of original coding before any modifications
- Some procedures may void manufacturer warranty
- The maintainers are not responsible for damage, injury, or data loss

---

## 📁 Repository Structure

```
open-body-network-research/
├── assets/
│   └── payments/          ← BTC QR (`btc-pay.jpg`) — premium unlock flow
├── BMW/
│   ├── G-Chassis/         ← G30, G80, G29 — BDC-based architecture
│   ├── F-Chassis/         ← F30, F80, F10 — FRM/ZGW era
│   └── E-Chassis/         ← E92 — ZKE/EWS legacy
├── Mercedes/              ← W213, W205, R231 — SCN coding, Vediamo
├── Audi/                  ← MLB-EVO, MQB — VCDS, OdysseyCoding
├── Porsche/               ← 992, Taycan — PIWIS, PCM
├── VW-Group/              ← Shared platform logic
├── scripts/               ← CAN log parsers, hex diff tools
└── community/             ← Field findings, myths, wanted modules
```

---

## 🚀 Quick Start

| Goal | Where to look |
|------|--------------|
| BMW G30 BDC coding | `BMW/G-Chassis/G30-M550i/` |
| CAN bus hex mapping | `scripts/can_log_filter.sh` + `logic_mapping.txt` |
| Mercedes SCN coding | `Mercedes/W213-E-Class/` |
| Audi VCDS long coding | `Audi/MLB-EVO/VCDS-long-coding-map.md` |
| Shared OBD PIDs | `VW-Group/OBD-manufacturer-PIDs.md` |
| Community discoveries | `community/FINDINGS_LOG.md` |
| Premium guides (paid) | [`community/PREMIUM_INDEX.md`](community/PREMIUM_INDEX.md) · [`RESOURCES.md`](RESOURCES.md) |

---

## 🛠️ Required Tools

See [`TOOLS.md`](TOOLS.md) for full setup guide.

**BMW:** E-sys · BimmerCode · BimmerLink · ENET Cable / ICOM  
**Mercedes:** Vediamo · DAS/Xentry · SCN Online Coding  
**Audi/VW:** VCDS · OBD Eleven · Carista  
**Universal:** SavvyCAN · SocketCAN · Wireshark (with automotive dissectors)

---

## 🤝 Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before submitting. PRs with raw CAN logs, `.ncd` dumps, or verified hex addresses are especially welcome.

---

## 📜 License

MIT — See [`LICENSE`](LICENSE)
