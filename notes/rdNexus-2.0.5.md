**rdNexus 2.0.5 for Windows** (x64, Windows 10 or 11)

rdNexus by OM0RX (formerly OM0RX-xNexus) is an all-mode amateur radio operations centre: FT8/FT4 with WSJT-X behaviour, the other WSJT-X modes, RTTY, SSTV, APRS, CW with an AI decoder, an SSB cockpit, propagation, POTA/SOTA, satellites and a DXCC-first logbook. It adds CS and DS columns (call and DXCC status) to the Call Roster and Band Activity, and works beside rdLog. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

rdNexus is based on [Nexus by KD9TAW](https://github.com/kd9taw/Nexus). It is free software under the GNU General Public License, version 3. Its complete source code is public at [Red-Dingo-Ham-Radio-Software/om0rx-rdNexus](https://github.com/Red-Dingo-Ham-Radio-Software/om0rx-rdNexus) (this release: commit `f1467429c`).

**New in 2.0.5**
- **Fixed: a busy PC could stop the start with "Nexus could not start".** Sometimes Windows can't open rdNexus's window. rdNexus now starts itself again, once, when that happens. If the window opens slowly, rdNexus waits for it up to a minute.
- **The reason is in the diagnostic log.** When Windows can't open the window, the log now has the reason Windows gave. The error message no longer sends you straight to a WebView2 repair.

Your settings, profiles and logbook are kept.

**Good to know**
- On a PC that stays completely overloaded the start can still fail, and it can take several minutes until rdNexus says so. Close other programs, then start it again.
- Tested on Windows with a made-up log and without a radio.
- 2.0.4 was never released; 2.0.5 follows 2.0.3.
- This release is for Windows only for now; macOS and Linux stay on 2.0.0.

**Install:** download `rdNexus_2.0.5_x64-setup.exe` below and run it; it updates an installed 2.0.0 to 2.0.3 in place: setup says it will replace the program files and keep all profiles and queued QSOs; choose **OK**. No administrator rights are needed. Close rdNexus first; setup refuses to run while it is open.

The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

SHA-256: `963e0ed09acc861ac7fe2f84b86ec00a797e124714d04742dc12bd5fa62bb469`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
