# Community Findings Log

## 📌 Pinned Resources

- **BimmerCode Expert (G30):** https://www.bimmercode.app/expert
- **E-sys Tutorial:** https://www.esys.us
- **Psdzdata (G-series):** https://www.psdzdata.com
- **Comprehensive G30 BDC Paid Guide:** Search "G30 BDC coding guide" on BimmerPost — community-vetted paid resource covering full CAFD map, ZGW proxy, and ENET setup.

---

## ✅ Confirmed

**[2022-03] G30 LCI — Ambient Zone RGB confirmed**
Contributor: @ambient_g30 · 3 cars tested
`AMBIENT_ZONE1` accepts 3-byte packed RGB. `0x1A2B3C` verified working. Zones 3–6 still unmapped.

**[2022-01] G30 — DRL off via CAFD, zero DTCs**
Contributor: @g30_can_research
`DRL_BRIGHTNESS=00` + `DRL_MODE=00` = clean DRL-off. BDC resistance check passes (circuit intact, output coded off).

**[2023-11] W213 — Coming Home duration editable offline**
Contributor: @w213_vediamo
`HOMELEUCHTEN_ZEIT` in SAM_F editable via Vediamo offline, 0–120s. SCN re-validation not required.

**[2023-08] Audi Q5 MLB-EVO — Mirror fold bit confirmed**
Contributor: @vcds_audi_lab
BCM module 09, Byte 2, Bit 0. Verified 2019–2022 FY Q5.
