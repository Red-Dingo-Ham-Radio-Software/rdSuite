**rdNexus 2.0.0 for Windows** (x64, Windows 10 or 11)

rdNexus by OM0RX (formerly OM0RX-xNexus) is an all-mode amateur radio operations centre: FT8/FT4 with WSJT-X behaviour, the other WSJT-X modes, RTTY, SSTV, APRS, CW with an AI decoder, an SSB cockpit, propagation, POTA/SOTA, satellites and a DXCC-first logbook. It adds CS and DS columns (call and DXCC status) to the Call Roster and Band Activity, and works beside rdLog. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

rdNexus is based on [Nexus by KD9TAW](https://github.com/kd9taw/Nexus). It is free software under the GNU General Public License, version 3. Its complete source code is public at [Red-Dingo-Ham-Radio-Software/om0rx-rdNexus](https://github.com/Red-Dingo-Ham-Radio-Software/om0rx-rdNexus) (this release: commit `84d9c1c1c`).

**New in 2.0.0**
- New name: **rdNexus** (window, top bar, program and installer).
- Help menu: **About rdNexus**, **Support** (e-mail), **User guide** and **rdSuite website**.
- Settings, profiles, logbook queue and keys are unchanged: rdNexus uses the same data folders as OM0RX-xNexus.

**Install:** download `rdNexus_2.0.0_x64-setup.exe` below and run it. No administrator rights are needed. WebView2 and Hamlib come with the installer.
- Close OM0RX-xNexus first; setup refuses to run while it (or rdNexus) is open.
- rdNexus installs in its own folder (`%LOCALAPPDATA%\rdNexus`) and opens your existing OM0RX-xNexus profiles and settings. Afterwards, remove the old **OM0RX-xNexus** in Settings → Apps. Its uninstaller keeps all profiles and logbook data.

The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

SHA-256: `55a15bd75b79a69960dd271e2ae2d30f0229b4504f53c4c8670ab321dcea8206`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
