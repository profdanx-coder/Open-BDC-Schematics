# G30 M550i — Hidden Coding Tricks & CAN Hacks

> **For off-road, track, show, and research use only. Not for use on public roads. Modify at your own risk.**  
> This repo documents **community-reverse-engineered** behavior — nothing here is BMW AG documentation. Compliance with lighting, OBD, insurance, and registration rules is **your** responsibility.

```yaml
Vehicle:      G30 M550i / G30 family (verify I-step before applying any hint)
Tool:         E-sys 3.34+, BimmerCode expert, ENET/ICOM, optional CAN logger
Status:       PARTIAL — each write-up is teased; full procedures are in the paid pack
Last Updated: 2024-04-14
```

These notes were pieced together from **live CAN captures**, CAFD diffs between trims, and dealer-only parameter trees **not** present in public BMW docs. Treat every byte as **VIN- and option-dependent**.

<a id="btc-pack"></a>

## G30 BDC full pack — $89 (BTC) + delivery form

**Included after verification:** full CAFD reference dump, **200+** hex addresses, step-by-step video walkthrough, psdzdata profile snippet, and buyer Discord / updates when offered.

1. Send **$89** equivalent in **BTC** using the QR below (or scan from the same file in-repo: [`assets/payments/btc-pay.jpg`](../../../assets/payments/btc-pay.jpg)).
2. After the transaction confirms, **[complete the delivery form →](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform)** — paste your **transaction id / proof** and the **email** you want the pack sent to.

![BTC payment QR — $89 full G30 BDC pack](../../../assets/payments/btc-pay.jpg)

Master payment reference (all brands): [`RESOURCES.md`](../../../RESOURCES.md) · storefront copy: [`community/PREMIUM_INDEX.md`](../../../community/PREMIUM_INDEX.md).

---

## Cluster cosmetics — M Performance–style label (KOMBI)

**Idea:** Some clusters expose a **display-only** engineering / marketing string path that **does not** change the legal VIN in CAS or registration data. Community found it via **KOMBI** CAFD exploration — **cosmetic only**, not VIN fraud.

**Free detail:** Difference between **stored VIN** (security modules) vs **HMI string** (what the cluster paints) is obvious in E-sys tree on certain I-steps; wrong FA can grey out writes.

> 💰 **Full KOMBI CAFD entry, value pack, and I-step matrix** — pay **$89 (BTC)** and submit the [delivery form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform) after payment ([QR & steps](#btc-pack)).

> **@kombi_string_hunter · 2023-11-18 · G30:** String changed in UI; ISTA still read correct VIN from CAS — treat as vanity only.

---

## Exterior blackout without harness cuts — “Ghost Mode”

**Idea:** Drive with **exterior outputs effectively off** (blackout look) **without** cutting harnesses — BDC still sees nominal load, so you avoid the usual resistance-mismatch DTC storm.

**Free detail (community path):** Use **BDC_BODY1** CAFD brightness entries (DRL / angel / tail day-dim) rather than wiring. This keeps circuits energized at safe levels while coded to **zero perceived output** on supported hardware.

**Free steps (partial procedure):**

1. **Read baseline** — E-sys → Expert → read SWE for **BDC**, export NCD. Confirm no pre-existing lighting DTCs.  
2. **Target subtree** — Open **CAFD_BDC_BODY1** (exterior domain). Locate DRL / angel-eye / daytime tail dim parameters (labels vary by psdzdata).

> 💰 **Steps 3–5 + exact CAFD keys** — same **$89 (BTC)** pack; [pay → form](#btc-pack).

> **@ghost_bdc_lab · 2022-06-02 · G30 M550i:** Confirmed no active exterior DTCs after coding-only blackout; cluster showed normal — full step order in pack only.

---

## ZGW transport / gateway mode surface (`GATEWAY_MODE`)

**Idea:** `ZGW` carries a **gateway mode** byte the community logs as `GATEWAY_MODE` — `0x00` normal, **`0x01` transport** (dealer/logistics). Transport can **reveal** suppressed consumer menus and **change** power-consumer behavior; exiting incorrectly strands accessories.

**Free detail:** Read **ZGW** CAFD first. Document current value. **Do not** leave transport engaged on public roads — reduced loads and sleep behavior are for logistics, not daily driving.

> 💰 **Safe enter/exit, IHU sleep deps, NRC rollback, plus `.asc` session (~8MB)** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform) ([QR](#btc-pack)).

> **@zgw_midnight · 2023-01-07 · G30:** Saw extra gateway diagnostics only in transport — session in pack.

---

## Ambient RGB beyond factory presets

**Free detail — 3-byte RGB frame structure (BDC side, conceptual):**

| Byte | Role |
|------|------|
| 0 | Red `0x00`–`0xFF` |
| 1 | Green `0x00`–`0xFF` |
| 2 | Blue `0x00`–`0xFF` |

Community captures show **zone-local** writes repeating this triplet pattern in **BDC_BODY2** / related ambient blocks — **not** in BMW public wiring docs.

**Teaser table — zone 1 only (partial):**

| Zone | Address (CAFD-style) | Notes |
|------|----------------------|--------|
| 1 | `0x4C1` | RGB packed — see bytes above |
| 2 | `0x4C2` | *(in pack)* |
| 3 | `0x4C3` | *(in pack)* |
| 4 | `0x4C4` | *(in pack)* |
| 5 | `0x4C5` | *(in pack)* |
| 6 | `0x4C6` | *(in pack)* |

> 💰 **+47 more addresses, full 6-zone map, preset pack** — **$89 (BTC)** + [delivery form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

> **@ambient_hex · 2022-09-14 · M550i:** Only found full zone map by diffing two FA builds — not in any PDF service manual we saw.

---

## Seatbelt reminder — correct module path (KOMBI, not BDC)

**Free detail:** On G30, the **persistent seatbelt reminder cadence** is coordinated through **KOMBI** / driver assistance consumer logic — **not** BDC. Cutting BDC pins is the wrong tree; community confirmed via **UDS session** and cluster trace.

> 💰 **Exact CAFD address + value + market caveat** — **$89 (BTC)** pack + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

> **@kombi_not_bdc · 2023-03-22 · G30 540i:** Spent a week on BDC_BODY2 before someone posted the KOMBI pointer — classic rabbit hole.

---

## iDrive 8 engineering / developer menu

**Free tease — first 2 of 5 steps (community-reported, HW/SW dependent):**

1. From **Home**, long-press the **power/volume** knob until the power-off UI appears (do not shut down).  
2. Within ~2s, **triple-tap** the same knob on the **rim** (not press-in) — some builds require a specific timing.

> 💰 **Steps 3–5, full sequence, iStep branches** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

> **@id8_dev_whisper · 2022-12-01 · G30 LCI:** Sequence changed after HU update — pack tracks iStep branches.

---

## PDC CAN synthesis for retrofit parking sensors

**Idea:** Aftermarket parking kits sometimes need the **factory PDC ECU** to see plausible distances so the cluster doesn’t fault. Community mapped a **body-bus frame** that carries **per-sensor** distance bytes — **only found via live CAN capture** on OEM parking maneuvers.

**Free:** Suspected **frame ID** on K-CAN3 family buses (log correlation, **not** BMW-confirmed): **`0x2A1`** (placeholder — your I-step may differ).

> 💰 **Full byte map, endianness, checksum, safe replay limits** — **$89 (BTC)** + [form](https://docs.google.com/forms/d/e/1FAIpQLSe0JRjGPKBY1PAlbhvODO9PSqtHyl_H2YtmXt8H_aHERYkdfw/viewform).

> **@pdc_synth · 2023-08-30 · G30:** ID matched on two cars; byte 3–6 behaved like corner sensors — full map in pack.

---

## Resources (free)

- **Premium index:** [`../../../community/PREMIUM_INDEX.md`](../../../community/PREMIUM_INDEX.md)
- **BTC payment master list:** [`../../../RESOURCES.md`](../../../RESOURCES.md)
- **BimmerPost / BimmerCode:** see [`README.md`](README.md) in this folder

---

## TODO / WANTED

- [ ] iStep matrix for iDrive 8 engineering menu sequence branches  
- [ ] PDC frame confirmation on xDrive vs RWD (rear sensor count)  
- [ ] Legal review snippet per region for exterior blackout (“Ghost Mode”) behavior  
