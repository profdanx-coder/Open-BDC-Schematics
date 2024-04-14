# BMW F30 — N55 Lighting Logic (FRM-Based)

> **Platform:** F30 3-Series · **Engine:** N55 · **Module:** FRM3 (Footwell Module 3)
> **Years:** 2012–2018 · **Tool:** E-sys / BimmerCode / Carly

---

## FRM vs BDC Key Difference

The F30 uses the **FRM3** (Footwell Module), not BDC. This is significantly easier to work with:
- No resistance monitoring per-pin
- Direct relay output switching possible
- Simpler CAFD structure
- NCS Expert partially compatible (early F30); E-sys for 2014+

---

## FRM3 CAFD — Lighting Entries

| Parameter | Default | Options |
|---|---|---|
| DRL_ENABLE | 01 | 00=off, 01=on |
| DRL_BRIGHTNESS | 3F | 00–63 |
| CORNERING_LIGHT | 01 | 00/01 |
| WELCOME_HOME | 1E | 0–78 (seconds) |
| FOLLOW_ME_HOME | 1E | 0–78 (seconds) |
| INDICATOR_TIP | 03 | 01/03/05 (blink count) |
| ANGEL_EYE_DIM | 28 | 00–63 |

---

## Blackout Build — F30 (Easier than G30)

Unlike G30, the F30 FRM does not monitor resistance. You can:
1. **Code DRL off** via CAFD (cleanest)
2. **Dim angel eyes** via CAFD  
3. **Wire modifications** are possible with fuse protection (no limp mode risk)

Recommended: Still use CAFD approach — cleaner and reversible.

---

## Community Notes

> **@f30_frm_lab:** FRM3 coding via BimmerCode works well for all lighting params.
> Tip: Disconnect battery for 30s if FRM gets into a bad state after failed coding.

## Resources

- F30Post coding thread: https://www.f30post.com/forums/showthread.php?t=892011
- FRM3 wiring diagram: BMW ETK, document 61_31_F30
