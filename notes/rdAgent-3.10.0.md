**rdAgent 3.10.0 for Windows** (x64, Windows 10 or 11)

rdAgent by OM0RX is the remote station agent for a FlexRadio FLEX-8400 with an Elecraft KPA500 amplifier and KAT500 tuner. It runs on the station PC and is the only program that talks to the radio, the amplifier and the tuner. rdCat, rdLog and other rdSuite clients reach it privately over Tailscale, and every transmit, amplifier and tuner command passes its safety checks first. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

![rdAgent station monitor](https://raw.githubusercontent.com/Red-Dingo-Ham-Radio-Software/rdSuite/main/screenshots/rdAgent/station-monitor.png)

**First Windows installer.** Earlier versions (formerly OM0RX-xAgent) were installed from source with Python. This one needs neither Python nor .NET.

**New in 3.10.0**
- The per-band drive tables are now the drive rdAgent applies by itself (on band change, OPERATE and restore). You can override them from the radio or a client: up to 100 W with the KPA500 in standby, and up to 50 W (the KPA500 drive limit) in OPERATE.
- When you key into OPERATE with a drive above the KPA500 limit (for example left over from barefoot), the key-up is no longer refused. rdAgent lowers the drive to the band's amplifier drive, verifies it, then keys. TUNE still refuses.

**Install:** download `rdAgent-3.10.0-windows-x64-setup.exe` below and run it. No administrator rights are needed. The installer:
- installs rdAgent for your Windows account in `%LOCALAPPDATA%\Programs\rdAgent`, and starts the agent and its tray icon at sign-in;
- on a new installation, creates a configuration with a random access token in `%APPDATA%\OM0RX Remote Station`;
- replaces a source-based rdAgent or OM0RX-xAgent and keeps its configuration. If the agent is running, setup asks first, then stops it safely (receive confirmed, KPA500 in standby) and starts the new version.

Then open **rdAgent** from the Start menu and choose **Agent → Settings…**: enter the FLEX address, choose your SmartSDR / Maestro / AetherSDR station, the KPA500 and KAT500 ports and the antennas and drive per band. Transmit stays locked until you enable **Commissioning**. The user guide is in the Start menu and in the tray's Help menu.

The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

SHA-256: `817e04b5c3371e6bbbc7421e655bfa3e2f9220be5a3b92b66bcd339dba305536`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
