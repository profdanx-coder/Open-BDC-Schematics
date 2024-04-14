# Contributing

## What We Accept
- Raw CAN log files (.asc, .blf, .csv) with vehicle context noted
- CAFD exports from E-sys / Vediamo / VCDS (anonymize VIN first)
- Confirmed coding findings with vehicle details and test results
- Corrections to existing data

## What We Don't Accept
- Unverified single-observation claims without context
- Proprietary OEM software or encrypted firmware blobs
- Content that violates manufacturer IP

## How to Submit
1. Fork the repo
2. Add your content to the appropriate chassis folder
3. Note your tool, vehicle build date, and test result in the file header
4. Open a PR — reference `community/FINDINGS_LOG.md` format

## Anonymizing VINs
Replace characters 4–8 of the VIN with `*****` before sharing any coding exports.
