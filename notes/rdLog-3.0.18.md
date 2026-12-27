**rdLog 3.0.18 for Windows** (x64, Windows 10 or 11) and **macOS** (Apple Silicon, macOS 14 or later). The Linux packages follow; until then Linux stays at [3.0.6](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.6).

rdLog by OM0RX is a logbook for radio amateurs: logging, DX cluster, awards, contests, Wavelog sync, and radio, rotator and CW control. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Please update if you transmit from rdLog.** In earlier versions, PTT off, Cancel, Standby and Stop could be refused while rdLog was busy, and a CAT program that sent `RX0;` or `RX1;` could leave the radio keyed. This is corrected.

On Windows this release follows 3.0.16. On macOS it follows 3.0.6, so everything in the [3.0.16 notes](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.16) is new there too. The speed figures in those notes were measured on Windows, and the radios named there were used with the Windows version.

**Transmitting and radios**

- PTT off, Radio Cancel, amplifier Standby and Stop are always sent, whatever rdLog is doing. If the radio does not confirm PTT off, rdLog repeats it and shows that.
- CW in normal logging: one press sends. There is no arming and no 60-second limit any more, and any window can send. Escape also stops a CW message that keeps playing after you left its window.
- SunSDR (TCI): PTT and CW work with every ExpertSDR3 version from TCI 2.1 on.
- Hamlib radios: a tune no longer always ends in "Not confirmed", and CW can be used.
- Frequencies above 1 GHz can be tuned, spotted and logged in a contest.
- One failed rotator Stop no longer blocks later tunes and spots.

**Logbook**

- Contacts you deleted stay deleted after a sync, a restart with a watched ADIF file, or another import.
- Correcting a call no longer clears the name, grid, references and other fields you entered. "Undo edit" puts the last updated contact back.
- ADIF import: one bad record no longer stops the import. The good contacts are imported; the others are listed with the reason and can be saved to correct. Files up to 256 MB are read, and files with accented names or LoTW comments are no longer refused.
- Online logs: contacts wait when a service is busy or the login is wrong, instead of being given up. There is "Send again" and "Send all again", and the reason in words when a service refuses.

**Cluster and contests**

- A click on a spot always tunes. A dead cluster connection no longer stays "Connected", and the time of the last line received is shown.
- Radio spots: one label per station, band and kind of mode, which goes when you have worked it.
- Contest contacts corrected or deleted after they were copied to the logbook are listed, and "Update in logbook" carries the correction over.
- Fixed: a wrong received exchange copied to the logbook in several contests, the first serial number of a per-band contest given out twice, WAE QTC series that did not move on, and a recording that ended at the first audio glitch.
- Log Review and the Contest Globe react faster in large contests.

**Good to know**

- CW no longer has to be armed in normal logging: a CW key or button transmits at once if transmitting is allowed for that radio.
- Transmitting over TCI is allowed unless you switch it off in Settings, Radio, "CW / PTT / audio routing". Only the operating radio can transmit.
- 3.0.18 passed our automatic tests on Windows and macOS. The changes since 3.0.16 were not tried with a real radio, amplifier or rotator before this release, so please check PTT and Stop on your station first.

**Install on Windows:** quit rdLog, then download one of the two installers below and run it. Your logbook, settings and registration stay as they are.
- `rdLog-3.0.18-windows-x86_64-current-user-setup.exe` installs for your Windows account only, in `%LOCALAPPDATA%\rdLog`. No administrator rights are needed. Choose this one if you are unsure.
- `rdLog-3.0.18-windows-x86_64-all-users-setup.exe` installs for everyone on the PC, in `%ProgramFiles%\rdLog`, and asks for administrator rights.

The installers are not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**. Microsoft Edge WebView2 is installed automatically if it is missing.

**Install on macOS:** download `rdLog-3.0.18-macOS-arm64.dmg` below, open it and drag rdLog to Applications, replacing the older version. Your logbook, settings and registration stay as they are.

SHA-256:
- `rdLog-3.0.18-windows-x86_64-current-user-setup.exe`: `080f58439a0bba31b2c536816042855374edb11336b18845338fad5652e5e1ba`
- `rdLog-3.0.18-windows-x86_64-all-users-setup.exe`: `241aa9caa9f758377f3d98146e26912df9eb3681ccf9975a60a8176377409533`
- `rdLog-3.0.18-macOS-arm64.dmg`: `d1a1f6ef704237a10e0335b5711cbfbe8892a82f03f06326bcadc7a5ed52c489`

The unchanged source archives of the bundled Hamlib helpers (`hamlib-4.7.2.tar.gz`, GPL/LGPL) and libusb (`libusb-1.0.30.tar.bz2`, LGPL) are attached to this release, as their licences require.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
