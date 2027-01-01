# AtomicCore C64

**A feature-rich Commodore 64 FPGA core for the ZX Spectrum Next.**

AtomicCore brings the Commodore 64 to the ZX Spectrum Next with enhanced storage, networking, memory expansion, save states, music playback and an integrated on-screen display.

## Project origins and credits

**Jeri Ellsworth** pioneered FPGA-based Commodore 64 development. In 2000, she began the [C-One project](https://www.m-e-g-a.org/c-one/) to build a new C64 using programmable hardware. We thank her for helping open the way for projects like AtomicCore.

AtomicCore C64 is a fork of the [EISENSEIL C64 Core](https://gitlab.com/thesnable/eisenseil-c64-core) for the ZX Spectrum Next. Thank you to **Marco Kühnel**, who created the original EISENSEIL core and made its source available.

We also thank the following developers for their work on C64 video and music.

- **Randy Rossi** for [VIC-II Kawari](https://github.com/randyrossi/vicii-kawari), the FPGA-based VIC-II replacement used in earlier AtomicCore builds.
- **Roland Hermans** and the [PSID64 contributors](https://github.com/hermansr/psid64) for their work on playing SID music on the Commodore 64.
- **Simon White** and **Dag Lem** for [PSIDv2NG](https://hvsc.c64.org/faq), an extension of the PlaySID file format.

## Features

### 🖥️ Commodore 64 Hardware

- PAL video output.
- HDMI video and audio.
- Configurable scanlines.
- Dual joystick support.
- Joystick port swapping.
- Sega Mega Drive controller support.

### 📂 File Browser and Storage

- Integrated FAT32 SD card file browser.
- Long filenames and nested directory support.
- Color-coded files and directories.
- Configurable program autostart.
- Real-time clock support for file timestamps.
- Support for PRG, D64, D71, D81, CRT, TAP, SID, REU, ROM and BIN files.

### 💾 Disk Drive Emulation

- Hardware-based Commodore 1541 emulation.
- Selectable accurate and fast drive modes.
- D64 read and write support.
- D71 and D81 virtual drives support reading and writing to writable disk images.
- Integrated disk directory browser.
- Multi-disk management and automatic playlist discovery.
- On-the-fly disk swapping.
- SD2IEC functionality.

### 🕹️ Cartridge Support

- Direct CRT cartridge loading.
- Bank-switched cartridge support.
- EasyFlash support with persistent flash saves.
- GMod2 support with persistent EEPROM saves.
- Cartridge management through the OSD.
- Self-contained cartridge snapshots.

### 📼 Cassette Tape Emulation

- TAP tape image support.
- Datasette emulation.
- Standard and fast tape loader support.
- Tape images up to 1 MiB.

*Tape emulation requires 4 MB of SRAM.*

### 🧠 Memory Expansion

- Commodore REU emulation from 128 KB to 2 MB.
- NeoRAM emulation with 512 KB and 2 MB configurations.
- Hardware-accelerated DMA transfers.
- Load, save and manage expansion memory images.
- Persistent memory expansion settings.
- Snapshot support for expansion memory.

### 📸 Save States and Snapshots

Save your progress at any time and resume exactly where you left off.

- Save and restore complete Commodore 64 sessions.
- User-defined snapshot filenames with multiple saves.
- Support for disk, cartridge and program-based software.
- REU and NeoRAM memory preservation.
- Self-contained cartridge snapshots.
- Accelerated saving and loading.
- Integrated snapshot browser and management.
- Automatic media validation.

### 🔊 SID Audio

- MOS 6581 and 8580 SID emulation.
- Dual SID and stereo audio support.
- Independent and automatic SID model selection.
- Configurable secondary SID address.
- High-quality audio mode.
- HDMI audio output.

### 🎵 SID Player and Jukebox

Enjoy your favorite Commodore 64 music with an integrated music player and jukebox.

- PSID and supported RSID playback.
- Individual, continuous and random playback.
- Multiple subtune support.
- Favorites management and editing.
- Automatic SID catalog generation.
- High Voltage SID Collection (HVSC) support.
- Song-length database integration.
- Track information, playback time and duration.
- Integrated keyboard controls and help.

### 🌈 SID Music Visualizations

- Real-time audio spectrum analyzers.
- Compact and full-screen visualization modes.
- Six spectrum analyzer styles, including Neon Rails.
- Eight background options, including Matrix, Starfield and Neon Grid.
- Selectable 32-band and 64-band displays.
- Configurable peak indicators and title visibility.
- Live visualization and background switching.

### 🌐 Wi-Fi Networking

- Integrated Wi-Fi setup and network scanning.
- Automatic connection at startup.
- Persistent network configuration.
- Wi-Fi configuration file support.
- Accelerated communication with compatible ESP firmware.
- Connection diagnostics and IP address display.

### 📡 Integrated FTP Server

Transfer files between your computer and the ZX Spectrum Next without removing the SD card.

- Automatic FTP server startup.
- Background operation.
- File uploads and downloads.
- Remote directory management.
- Accelerated file transfers.
- FileZilla compatibility.

### 🌎 Assembly64 Integration

- Search the online Assembly64 software archive.
- Browse search results directly from the OSD.
- Download supported software to the SD card.
- Launch downloaded software directly from the core.

### ☎️ Wi-Fi Modem

Connect to Commodore 64 bulletin board systems over Wi-Fi.

- TCP/IP modem emulation.
- AT command support.
- User port RS-232, UP9600 and Turbo232 support.
- Configurable communication speeds.
- Persistent modem settings.

### ⚙️ ROM Management

- Integrated system ROM selector.
- Custom KERNAL, BASIC and character ROM support.
- Custom Commodore 1541 drive ROM support.
- Persistent ROM selections.
- Automatic ROM size validation.

### 🎛️ On-Screen Display

- Integrated color-coded menu system.
- Selectable standard and small fonts.
- Expanded small-font file browser.
- Real-time clock and date display.
- Mounted media and network information.
- Persistent configuration settings.
- System information and build identification.
- Context-sensitive controls and error messages.

### 🔄 Over-the-Air Core Updates

Keep AtomicCore up to date directly from your ZX Spectrum Next.

- Integrated Wi-Fi update manager.
- STABLE and BETA release channels.
- Online release notes.
- Accelerated update downloads.
- Digitally signed updates and integrity verification.
- Installation progress indicators.
- Built-in rollback functionality.
- Integrated restart following installation.

---

## Stable · v2.09 · SIDPRE4

[Release and installation notes](https://github.com/AtomicRPM/AtomicCore_C64/releases/tag/v2.09-sidpre4-stable)

**Major feature update.**

- **Dual SD card support** with automatic detection and configurable system, content, REU and snapshot storage.
- SID preloading for random and favorite playlists.
- Improved favorite notifications.
- Enhanced OSD layouts, collection statistics and RTC displays.

**Important:** OTA installation is unavailable for this release due to system-file format changes. Download the complete SD package from GitHub.

## Stable 15 · v2.09 · OTA build 29

[Release and installation notes](https://github.com/AtomicRPM/AtomicCore_C64/releases/tag/v2.09-stable15-ota29)

**Minor bug fix.** SID Player and Jukebox now respect **Small Font** when the compact visualizer opens. The OSD frame stays the same size. Full-screen scaling is unchanged.

## Stable 14 · v2.09 · OTA build 28

[Release and installation notes](https://github.com/AtomicRPM/AtomicCore_C64/releases/tag/v2.09-stable14-ota28)

Back up the SD card. In **Core Update**, select **Download Stable**, then **Install** and restart the Next.

- **SID Player** starts with your default favorites, then tries random catalog playback, then opens the browser.
- Choose from ten favorites lists. Your original favorites remain in list 0. Use **L** in Edit Favorites to switch lists and **S** to set the default.
- Use **Caps Shift + F** to toggle a favorite in the browser. Press **Space** during individual playback to return to the same folder and selection.
- Visualizations work during individual playback. The jukebox opens with Starfield and Neon Rails, with the title and peaks hidden. Press **H** for help.
- The jukebox prepares the next track lookup and checksum in advance.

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
