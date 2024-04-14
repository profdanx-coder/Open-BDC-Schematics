# F10 NBT Coding — Research Notes

> **Platform:** F-Chassis · **Module:** NBT (Next Big Thing — iDrive 4/5) · **Years:** 2011–2017

## Overview

The F10 uses the NBT head unit with CIC or NBT retrofit options. Coding the NBT unlocks hidden menus, video in motion, carplay retrofits, and display customization.

## Key Coding Entries (via E-sys)

| Feature | Module | CAFD Entry | Value |
|---|---|---|---|
| Video in motion | HU_NBT | `VIM_ENABLE` | `01` |
| Speed limit display | KOMBI | `SLI_DISPLAY` | `01` |
| Enhanced Bluetooth | HU_NBT | `BT_AUDIO_CODEC` | `02` (aptX) |
| AMI (audio input) | HU_NBT | `AMI_ACTIVE` | `01` |
| Navigation map update | HU_NBT | FSC code required | — |

## NBT vs NBT EVO

F10 (pre-LCI and LCI) shipped with both NBT and NBT EVO variants. CAFD structure differs between them. Check `HWEL` (hardware element) in E-sys Vehicle info before coding.

## Resources

- F10 coding database: https://www.f30post.com/forums/
- NBT retrofit guide: https://www.bimmertech.com/pages/nbtnav
