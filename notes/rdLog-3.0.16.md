**rdLog 3.0.16 for Windows** (x64, Windows 10 or 11). The macOS and Linux packages stay at [3.0.6](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.6) for now.

rdLog by OM0RX is a logbook for radio amateurs: logging, DX cluster, awards, contests, Wavelog sync, and radio, rotator and CW control. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

This release brings together everything since 3.0.6. rdLog starts faster, uses far less processor time while idle, and radios are simpler to set up.

**Speed**

- **Faster start.** A large log could take 30 seconds or more to open. Our 351 MB test log now opens in about 10 seconds.
- **Much less work while idle.** rdLog kept the processor busy when nobody touched it. On our PC, 3.0.16 uses about 14% of one processor core while idle; 3.0.12 used about 41%, with a different radio connected.
- **Lighter Wavelog sync.** An automatic sync asks only for new contacts and sends only yours, instead of comparing the whole log every time. Everything is still compared once a day, when a contact was deleted in Wavelog, and when you start a sync yourself. Edits made in Wavelog arrive with that comparison.

**Radios**

- **Any radio on Radio 1 or Radio 2.** Both can be connected at the same time, and R1/R2 changes the operating radio with one click.
- **Baud rate filled in.** Choose the model of a USB or serial CAT radio and rdLog fills in the highest speed it supports. If the radio does not answer, choose the speed set in the radio's menu.
- **All manufacturers listed.** The list no longer has to be cleared first to change to another make.
- **No more check step.** If a radio does not answer, rdLog says so and you connect again; the buttons are no longer locked.
- **Clicked spots tune the radio.** Spots now tune USB and serial CAT radios reliably, act at once, and set the right mode on a SunSDR.
- **SunSDR (ExpertSDR3).** Connect works after ExpertSDR was restarted, the radio stays connected while idle, and CW macros support TCI 2.1 and later 2.x and radios with two receivers, such as the SunSDR2 DX. PTT over TCI needs TCI 2.1.

**Logging and spots**

- The QSO entry no longer locks and unlocks by itself.
- After a clicked spot, frequency, band and mode follow the radio until you log or clear the QSO.
- Cluster filters, radio spot settings and Spots History no longer fail while the cluster is busy, and "connect on startup" is no longer skipped.
- Automatic Wavelog sync stays on after a restart. If it was switched off, switch it on once in this version.

**Good to know**

- Transmitting from rdLog over TCI is now allowed unless you switch it off in Settings, Radio, "CW / PTT / audio routing". A radio where you switched it off stays off. Only the operating radio can transmit.
- After a quiet spell, the first turn of the dial can take up to half a second to show.
- Used here with a SunSDR2 DX and an RGO One (as Kenwood TS-480). Other models can be chosen but were not tried.

**Install:** quit rdLog, then download one of the two installers below and run it. Your logbook, settings and registration stay as they are.
- `rdLog-3.0.16-windows-x86_64-current-user-setup.exe` installs for your Windows account only, in `%LOCALAPPDATA%\rdLog`. No administrator rights are needed. Choose this one if you are unsure.
- `rdLog-3.0.16-windows-x86_64-all-users-setup.exe` installs for everyone on the PC, in `%ProgramFiles%\rdLog`, and asks for administrator rights.

The installers are not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**. Microsoft Edge WebView2 is installed automatically if it is missing.

SHA-256:
- `rdLog-3.0.16-windows-x86_64-current-user-setup.exe`: `f7c66f1ecc1e96e6ae7fcbd9939edb9574136a13ccb51e150c434212ba39df54`
- `rdLog-3.0.16-windows-x86_64-all-users-setup.exe`: `49af6ca2407410d60b0cf4e3f480a08017fe2a95179dfaddaec1df9e35c0561e`

The unchanged source archives of the bundled Hamlib helpers (`hamlib-4.7.2.tar.gz`, GPL/LGPL) and libusb (`libusb-1.0.30.tar.bz2`, LGPL) are attached to this release, as their licences require.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
