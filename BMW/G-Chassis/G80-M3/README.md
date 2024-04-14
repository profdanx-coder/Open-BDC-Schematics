# BMW G80 M3 — Research Notes

> **Architecture:** BDC (same gen as G30) + MTRACK module  
> **Gateway:** ZGW v7.x  
> **Coding tools:** E-sys 3.34.1+ / BimmerCode 4.3+

## Key Differences vs G30

- Additional `CAFD_MTRACK` block controls M-specific chassis logic
- iDrive 8 routes some ambient light settings through HU, not BDC
- Launch control coding is in MTRACK, not DSC module
- Competition model has separate CAFD entry for active exhaust

## Coding Highlights

| Feature | Module | Notes |
|---|---|---|
| Launch control unlock | CAFD_MTRACK | Requires M Sport+ FA option |
| M Traction threshold | CAFD_MTRACK | Adjustable in 5% steps |
| Active exhaust mode | CAFD_EXHAUST | Competition only |
| M Display gauges | KOMBI + HU | Dual write required |

## Files

- `ZGW_gateway_trace.txt` — Partial CAN trace, ZGW domain, DRL + lock cycle

## Resources

- G80 BimmerPost coding thread: https://www.bimmerpost.com/forums/ *(search "G80 M3 coding")*
- MTRACK CAFD breakdown: *Contributor needed*
