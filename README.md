# AtomicCore C64

Commodore 64 FPGA core for the ZX Spectrum Next KS3 Issue 5. PAL and HDMI only. Commodore ROMs are not included. The enhanced 1541 requires the verified DOS ROM.

<!-- ATOMICCORE-STABLE-BEGIN -->
## [AtomicCore C64 v2.09 Stable 11 - OTA Build 25](https://github.com/AtomicRPM/AtomicCore_C64/releases/tag/v2.09-stable11-ota25)

AtomicCore C64 v2.09 Stable 11 for ZX Spectrum Next KS3 Issue 5. PAL and HDMI only.

The loading screen shows the media type and VFAT long name when available. Settings groups Small Font with the other toggles. The updater identifies manifest version conflicts, active file hash failures and staging errors. The clock appears when the main menu first opens.

New cartridge snapshots embed the cartridge data. Restoring a supported 1 MiB EasyFlash snapshot directs automatic flash saves to that snapshot while preserving the captured machine state. Direct CRT loads still save to the CRT. Back up your SD card, snapshots and CRT files first. Keep older snapshots and their matching core. Create new snapshots with this release. Leave space for a replacement copy and keep power on while saving.

### Install the stable update

Back up your SD card first. Open **Core Update**, select **Download Stable**, then select **Install** when the download finishes. Follow the on-screen restart instructions.
<!-- ATOMICCORE-STABLE-END -->

## Releases and documentation

[Latest stable release](https://github.com/AtomicRPM/AtomicCore_C64/releases/latest) · [All releases](https://github.com/AtomicRPM/AtomicCore_C64/releases) · [Bug fixes and enhancements](BUG_FIXES_AND_ENHANCEMENTS.md) · [Update server](http://updates.echto.net)

## Previous releases

Keep older snapshots with the core that created them.

- [v2.09 Hotfix 1 ZIP](http://updates.echto.net/downloads/AtomicCore-C64-v2.09-Hotfix1-Stable.zip) · [SHA256](http://updates.echto.net/downloads/AtomicCore-C64-v2.09-Hotfix1-Stable.zip.sha256) (ACS004)
- [v2.09 original ZIP](http://updates.echto.net/downloads/AtomicCore-C64-v2.09-Stable.zip) · [SHA256](http://updates.echto.net/downloads/AtomicCore-C64-v2.09-Stable.zip.sha256) (ACS003)

![Close-up of a yellow and black wasp](images/atomiccore-wasp.jpg)
