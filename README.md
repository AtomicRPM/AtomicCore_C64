# AtomicCore C64

## Stable 13 · v2.09 · OTA build 27

[Release and installation notes](https://github.com/AtomicRPM/AtomicCore_C64/releases/tag/v2.09-stable13-ota27)

Back up the SD card. In **Core Update**, select **Download Stable**, then **Install** and restart the Next. This build includes the wider small-font browser, 1541 and VIC changes, and FTP and OTA improvements.

### SID jukebox

Random Jukebox and Play Favorites start with Neon Grid and the compact purple dot display. Falling peaks start off. Press **C** once to try Neon Rails.

| Key | During playback |
| --- | --- |
| H | Open help or advance to the next page |
| V / Space | Toggle the visualizer / return to the song details |
| Up / Down | Full screen / compact |
| C | Cycle classic, blocks, warp, mirror, dots and Neon Rails |
| B | Cycle backgrounds in the jukebox or compact view |
| T / P | Toggle the spectrum title / falling peaks |
| R | Switch between 32 and 64 bands in full-screen bar modes |
| Left / Right | Previous / next tune |
| F | Toggle favorite |
| Enter | Stop playback |
| Break | Return from help or hide the player |

Backgrounds include Matrix, rain, stars, particles, plasma, checkerboard, Neon Grid and the original C64 display.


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
