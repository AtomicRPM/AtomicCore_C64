<!-- ATOMICCORE-V209-HOTFIX1 -->

## v2.09 Hotfix 1

- Timing adjustments and bug fixes.
- ACS004 save-state format; older saves require their matching core.

<!-- ATOMICCORE-V209 -->

# AtomicCore C64 v2.09 — Bug fixes and enhancements

**PAL core only. AtomicCore C64 is permanently PAL-only; NTSC support will not be implemented.**
For ZX Spectrum Next KS3 Issue 5.

## Disk and fastloader compatibility
- Independent 1541 CPU timing, drive ROM shadow and atomic drive checkpoint.
- Corrected CIA2 host IEC output phase for Transwarp's timing-sensitive transfers.
- Transwarp BIGTEST: 206 blocks loaded; CRC passed. All 32 simulated IEC phase offsets passed.
- Hardware regression: ordinary IEC data and all speed zones, Bitfire, ELoad,
  and three Dreamload fixtures passed.
- D71 and D81 save, eject, remount and readback passed.
- Requires the exact verified 16 KiB 1541 DOS ROM for accurate D64 operation.
  SHA256 d1d45afb46fd4e2b48d93ca367b889d75654a3b7acf73044e51f6d880c09369e.
  Other revisions are not approved by this build. Supply your own ROM.
- ACS003 replaces ACS002 for the enhanced drive checkpoint. Older ACS001/002
  states are intentionally rejected; preserve the old core and snapshots.

## Retained fixes
- TAP fastloader fixes for CIA1 FLAG and CIA2 timer/ICR timing; Frosty and SEUCK
  verified on hardware. Expanded TAP capacity retained.
- FTP listener recovery, 7200-second timeout and send/receive progress.
  Three unrestricted D64 round trips and three abrupt reconnect tests passed
  on COMPAT31. 2 MiB byte-exact FTP round trips passed on the ESPFW01 predecessor.
- ESP8266 AT 1.3.0.0 recommended for the tested module. AT 1.6.2.0
  reproduced TCP upload truncation and false transfer success. SYSTEM INFO
  identifies compatibility. ESP firmware is never flashed by core OTA.
- Stable/beta release notes, signed OTA staging, explicit install/rollback
  and warm restart UI retained.
- REU 2048 KiB, SID player/jukebox, OSD, controller and PRG smoke tests passed.

## Scope and known limitations
- PAL only; a demo that requires NTSC is not a PAL core regression.
- The tested fixtures establish compatibility with those loaders, not every
  historical loader or copy-protection scheme.
- A matching DOS ROM is required before changing from older stable versions.
  Back up the full SD card and keep the previous core for older snapshots.

