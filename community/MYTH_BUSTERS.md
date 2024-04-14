# Myth Busters — Tested & Debunked

**❌ "Add a relay to G30 lighting without a DTC"**
FALSE. BDC resistance-monitors every pin ~200ms. Relay changes resistance signature → DTC + Chassis Stabilization. Tested on 3 cars.

**❌ "BimmerCode covers all G30 CAFD entries"**
PARTIAL. ~80% of common mods work. Deep CAFD (ZGW proxy, full matrix LED) requires E-sys + psdzdata.

**❌ "VCDS works on BMW"**
FALSE. VCDS is VAG-only. Use E-sys or BimmerCode for BMW.

**❌ "NCS Expert works on G-series"**
FALSE. NCS Expert is E/F-series only. G-series needs E-sys 3.34+ with G-series psdzdata.

**❌ "W213 SCN coding is fully offline"**
PARTIAL. Ambient/duration params work offline via Vediamo. Others require live SCN server token.
