# Audi MLB evo — Hidden MMI / Body Features (A4/A5/A6/A7/A8/Q7/Q8 family)

> **For off-road, track, show, and research use only. Not for use on public roads. Modify at your own risk.**  
> Community-reverse-engineered; not Audi AG documentation. RS branding and performance UI changes may affect warranty or resale disclosure.

```yaml
Vehicle:      MLB evo (examples: B9.5 A4, C8 A6, 4K RS6 — verify MMI generation)
Tool:         VCDS, OBDeleven, ODIS + access level as available
Status:       PARTIAL — freemium
Last Updated: 2024-04-14
```

**Paid unlock ($89 BTC + form):** [`RESOURCES.md`](../../RESOURCES.md) — QR [`assets/payments/btc-pay.jpg`](../../assets/payments/btc-pay.jpg) → **[delivery form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform)**.

---

## Battery meter in MMI

**Free (simple adaptation):** Multiple MLB evo cars expose a **battery voltage / charge** display in MMI after enabling the correct **body control / energy management** adaptation channel (label varies: “Battery display”, “Energy management display”). **VCDS** → **Control module** (often **17 — Instruments** or **BCM** depending on generation) → **Adaptation** → search “battery”.

> **@vcds_a6 · 2023-06-01 · C8 A6:** One channel, instant win — documented in Ross-Tech forums.

*(No paywall — community considers this fully public.)*

---

## Lap timer unlock

**Free tease:** Virtual cockpit **lap timer** is **FA / cluster firmware** gated. Some builds only need an **adaptation** bit; others require **green menu** + **engineering** login (dealer-only on ODIS). First step: confirm **cluster part number** supports **Sport layout** with lap field.

> 💰 **Full channel list, cluster PN compatibility, MIB2 vs MIB3** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

---

## “RS mode” UI on non-RS (CAFD gate)

**Free:** **RS** layouts are protected by **FA**, **gateway**, and **cluster ROM**. Non-RS cars may show **greyed** RS themes until **coding + matching firmware** align — this is **not** “free horsepower”; it’s **HMI**. Wrong flash is **brick risk**.

> 💰 **CAFD gate list, safe order, rollback** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

> **@rs_skin · 2022-11-20 · A6:** Got RS dial skin; no extra torque — obviously — but dealer ODIS saw mismatch until reverted.

---

## Disable speed warning beep

**Free — VCDS location (starting point):** Search **instruments / cluster** adaptations for **speed warning** / **over-speed gong** (wording varies). Often a **boolean** or **threshold km/h** channel. **MIB** side sometimes mirrors EU **ISA** nags separately — you may need **two** changes.

> **@beep_kill · 2022-09-09 · B9 A4:** Cluster adaptation killed chime; MMI ISA popup still nagged until second channel found — full list in pack.

> 💰 **Second-channel location + EU legal note** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

---

## “Offroad” display mode on Q models

**Free tease:** Q7/Q8 virtual cockpit **off-road** pages (inclination, steering angle widgets) are **cluster + air suspension + drive select** dependent. Community enables by **adaptation** in **cluster** and **drive select** modules — **not** one byte.

> 💰 **Full module hop order, byte examples (C8 vs 4M Q7), sample `.csv` dump** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

---

## Resources

- [`community/PREMIUM_INDEX.md`](../../community/PREMIUM_INDEX.md)
- [`RESOURCES.md`](../../RESOURCES.md)
- https://www.audizine.com/

---

## TODO / WANTED

- [ ] MIB3-only channel diff sheet  
- [ ] US vs EU ISA coupling table  
