# W213 E-Class — Hidden Features & Vediamo Tricks

> **For off-road, track, show, and research use only. Not for use on public roads. Modify at your own risk.**  
> Not Daimler documentation. SCN and offline tokens are **VIN- and certificate-bound**; wrong procedure can brick modules.

```yaml
Vehicle:      W213 (E300, E43, E63 family) — option codes decide what’s writable
Tool:         XENTRY / Vediamo, DTS Monaco (where used), legitimate SCN workflow
Status:       PARTIAL — freemium
Last Updated: 2024-04-14
```

**Paid unlock ($89 BTC + form):** Pay via QR in [`assets/payments/btc-pay.jpg`](../../assets/payments/btc-pay.jpg), then **[submit the delivery form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform)**. Full details: [`RESOURCES.md`](../../RESOURCES.md).

---

## AMG menu on non-AMG cluster (concept)

**Free:** The **AMG menu** in the cluster is usually **FA-gated** (vehicle order + cluster firmware). “Unlock” discussions are really **(a)** retrofit hardware, **(b)** FA adaptation, or **(c)** **SCN / variant** alignment so the cluster **believes** the AMG software package is present. This is **not** a single checkbox — wrong SCN **rejects** or **reverts**.

> 💰 **Offline SCN outline, token notes, SAM/IC pairing** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform) (see [`RESOURCES.md`](../../RESOURCES.md)).

> **@w213_fakerisk · 2022-03-03 · E300:** Menu appeared once IC variant matched AMG line — then TPMS layout broke; full postmortem in paid guide.

---

## Ambient colour beyond 64 presets

**Free — zone structure:** W213 ambient is **multi-zone**; each zone typically carries **RGB** (3 bytes) or **indexed** color with **separate** brightness curves in **SAM / ambient controller** (varies by MY). The “64 presets” limit is **UI-side**; underlying tables are often **wider** if Vediamo exposes raw personalization.

**Teaser table (partial zones):**

| Zone (log name) | Role |
|-----------------|------|
| Zone A | footwell / door pocket |
| Zone B | dash sweep |
| Zone C | door trim |
| Zone D | *(in pack)* |
| Zone E | *(in pack)* |
| Zone F | *(in pack)* |

> 📋 *+12 zone bindings and RGB packing rules in the full W213 map — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).*

---

## Seatbelt chime (module + responsibility)

**Free:** Primary **acoustic reminder** chain on W213 is handled through **IC (instrument cluster)** and **ASSYST / interior safety** consumers — **not** the seat motors. Vediamo sessions show **IC** personalization for **gong** profiles; body SAM may only mirror **belt latch** state on CAN.

> 💰 **Exact parameter name + value + market lockouts** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

> **@vediamo_belt · 2023-02-11 · W213:** Found gong mute in IC tree — SAM had nothing useful for chime cadence.

---

## Burmester hidden equalizer

**Free — menu path (HU-dependent):** Engineering / **hidden audio** menus on NTG generations are often reached via **key combos** or **hidden green / engineering** pages **not** in owner manuals. Community reports: **Audio → settings long-press** variants and **engineering PIN** pages — **highly firmware-specific**.

> 💰 **Hidden param addresses, band gains, NTG5.5 vs NTG6 map, HU tap-through notes** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

---

## Resources

- [`community/PREMIUM_INDEX.md`](../../community/PREMIUM_INDEX.md)
- [`RESOURCES.md`](../../RESOURCES.md)
- https://mbworld.org/forums/w213-e-class/

---

## TODO / WANTED

- [ ] NTG6 vs NTG6.5 hidden menu matrix  
- [ ] EU vs US gong legality footnote  
