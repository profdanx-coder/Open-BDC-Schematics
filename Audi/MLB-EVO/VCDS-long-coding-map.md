# Audi MLB-EVO — VCDS Long Coding Map

> **Tool:** VCDS 23.x / HEX-NET  
> **Platform:** MLB EVO (A4 B9, A5 F5, Q5 FY series)

## Long Coding Format

VCDS uses a hex-string long coding format per module. Each byte (2 hex digits) represents a bitmask of features. Changes are made per-bit.

Example module: `09 — Central Electronics (BCM)`

```
Byte 0: [0x07] = 0000 0111
  Bit 0: Cornering lights present    → 1 (enabled)
  Bit 1: Ambient light present       → 1 (enabled)
  Bit 2: Adaptive lighting present   → 1 (enabled)
  Bit 3–7: Reserved

Byte 1: [0x3F] = 0011 1111
  Bit 0: DRL enabled                 → 1
  Bit 1: DRL follows ignition        → 1
  Bit 2: Welcome lighting            → 1
  Bit 3: Goodbye lighting            → 1
  Bit 4: Coming home (extended)      → 1
  Bit 5: Interior delay              → 1
  Bit 6–7: Reserved

Byte 2: [0x00] Mirror behavior
  Bit 0: Fold on lock                → 0 (disabled)
  Bit 1: Tilt on reverse             → 0 (disabled)
```

## Quick Reference — Common Tweaks

| Feature | Module | Byte | Bit | Enable |
|---|---|---|---|---|
| DRL enable | 09-BCM | 1 | 0 | 1 |
| Cornering lights | 09-BCM | 0 | 0 | 1 |
| Mirror fold on lock | 09-BCM | 2 | 0 | 1 |
| Video in motion | 5F-HU | 0 | 3 | 1 |
| Speed warning display | 17-KOMBI | 3 | 1 | 1 |
| Launch control | 01-Engine | 5 | 2 | 1 * |

> * Launch control also requires matching option code in ECU and may need dealer seed-key

## Resources

- VCDS Wiki coding tables: https://wiki.ross-tech.com
- AudiWorld VCDS thread: https://www.audiworld.com/forums/
