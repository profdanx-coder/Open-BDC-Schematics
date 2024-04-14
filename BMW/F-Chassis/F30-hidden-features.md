# F30 / F-Chassis — Hidden Features & Coding Tricks

> **For off-road, track, show, and research use only. Not for use on public roads. Modify at your own risk.**  
> Community-reverse-engineered notes; not BMW documentation. Video-in-motion and warning suppression may violate local law or warranty terms.

```yaml
Vehicle:      F30 family (examples: N55 335i, B48 330i) — verify module part numbers
Tool:         BimmerCode, VCDS (limited), E-sys / ESYS for deep FRM/DME
Status:       PARTIAL — freemium layout
Last Updated: 2024-04-14
```

**Paid unlock ($89 BTC + form):** [`RESOURCES.md`](../../RESOURCES.md) — QR [`assets/payments/btc-pay.jpg`](../../assets/payments/btc-pay.jpg) → **[delivery form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform)**.

---

## One-touch indicator blink count

**Free (simple):** Many F30 builds expose **Komfortblinken** (one-touch flash count) in **BimmerCode** under body/FRM-related menus or via **E-sys FRM** long coding (byte varies by SW version). Typical pattern: **3 blinks** factory, community sets **4–7** for lane-change comfort.

**VCDS:** Search adaptation channels for “comfort turn signal” / blink count if label file lists FRM.

> **@f30_city · 2022-04-10 · F30 328i:** BimmerCode one-click on my 2014 — no tools drama.

*(No paywall — fully covered above.)*

---

## Video in motion (FRM / HU dependency)

**Free tease:** Video lock is **not** a single “HU checkbox” on many F-series cars — **FRM** (and on later setups, HU coordination) participates in **vehicle speed / terminal** status the head unit enforces. Community unlocked by **coding speed threshold** in the module that feeds the HU’s lock logic — exact byte **dealer-only** on some I-levels.

**Free steps (partial):**

1. Confirm HU generation (NBT vs EVO vs later) — wrong tree = no change.  
2. Read **FRM** coding baseline; snapshot FA if using E-sys.

> 💰 **Steps 3–5, full hex, NBT vs EVO branch table** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform) · [`RESOURCES.md`](../../RESOURCES.md).

> **@vim_f30 · 2023-01-15 · F30 NBT:** Speed byte found by CAN diff cruising vs standstill — not in ISTA consumer docs.

---

## Launch control unlock (N55)

**Free tease:** N55 “LC” availability is gated by **DME** calibration and **transmission** variant — community traces reference **DME** sport maps + **EGS** torque strategy. Module name to start in E-sys: **DME / MSD87.x** (exact alias varies by ROM).

> 💰 **Full procedure (DTC clear, preconditions, CAFD family)** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

> **@n55_lc · 2022-07-20 · F30 335i:** Dealer insisted “not available”; E-sys showed a greyed branch until FA edit rumor — details in pack only.

---

## Angel eye brightness beyond factory limit

**Free:** Angel eyes are **PWM-driven** from **FRM** outputs; “brighter” means higher duty within thermal and legal headlamp limits. Blind maxing can **brown connectors** or throw **FRM overload** DTCs — community uses **scoped** increases.

> 💰 **Exact FRM hex + duty ladder + thermal notes** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

---

## “Mechanic mode” — suppressing service warnings

**Free tease:** Dealers use **ISTA service functions** and **transport / service** modes on certain modules to **silence** consumer warnings during repair (e.g. airbag unplugged, door open). Equivalent **coding** paths exist in **ZGW/CAS/FRM** trees on some cars — **not** documented for owners.

> 💰 **Module list, which warnings each mode masks, exit checklist, ISTA correlation sheet** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

---

## Resources

- **Premium storefront:** [`community/PREMIUM_INDEX.md`](../../community/PREMIUM_INDEX.md)
- **All paid guides:** [`RESOURCES.md`](../../RESOURCES.md)
- **BimmerCode:** https://www.bimmercode.app/

---

## TODO / WANTED

- [ ] N55 vs N20 launch map differences (table)  
- [ ] FRM SWFL matrix for angel PWM cap  
