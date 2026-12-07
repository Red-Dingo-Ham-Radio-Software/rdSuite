**rdAgent 3.11.13 for Windows** (x64, Windows 10 or 11)

rdAgent by OM0RX is the remote station agent for a FlexRadio FLEX-8400 with an Elecraft KPA500 amplifier and KAT500 tuner. It is part of rdSuite, ham radio software developed by Oliver OM0RX. This release makes the SmartSDR / Maestro amplifier and tuner panels from 3.11.12 easier to set up.

![Settings: SmartSDR panels](https://raw.githubusercontent.com/Red-Dingo-Ham-Radio-Software/rdSuite/main/screenshots/rdAgent/settings-smartsdr-panels.png)

**New in 3.11.13**

- **Settings → SmartSDR panels.** A new settings page for the Power Genius XL / Tuner Genius XL panels: turn them on or off (KPA500 and KAT500 separately), set the power scale (3 shows a KPA500's 500 W as 1.5 kW on SmartSDR's fixed 2 kW scale; display only), this PC's address, and networks allowed to connect directly (for AetherSDR). Saved changes apply at once, without restarting the agent; changing the scale does not make the panels blink.
- **Windows Firewall rule.** The FlexRadio connects back to the PC on TCP 9008 and 9010 for the panels. Setup now ends with an optional, ticked box *Allow the FlexRadio to connect for the SmartSDR amp/tuner panels*, which asks for administrator rights once and adds one inbound rule: TCP 9008 and 9010, local subnet only. The same is in **Settings → SmartSDR panels → Allow in Windows Firewall…**. rdAgent itself still accepts these connections only from the radio, this PC and the networks you list.
- **No more silent failure.** If the radio has not connected back within 8 seconds, the bridge status (tooltip on **Panels on** in the station monitor) says to allow rdAgent in Windows Firewall.

Everything from 3.11.12 is included: KPA500 and KAT500 as Power Genius XL / Tuner Genius XL in SmartSDR, Maestro (also over SmartLink), SmartSDR for iOS and AetherSDR; OPERATE in about 1 s and TUNE carrier in about 1.5 s; KAT500 auto-tunes left to finish as Elecraft describes. See the [3.11.12 notes](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdAgent-3.11.12).

**Install:** download `rdAgent-3.11.13-windows-x64-setup.exe` below and run it. No administrator rights, Python or .NET are needed for rdAgent itself (only the optional firewall rule asks). It updates an earlier rdAgent and keeps the configuration; if the agent is running, setup asks first, then stops it safely (receive confirmed, KPA500 in standby) and starts the new version.

The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

SHA-256: `1da674c72b47869892a57119339777260629ff64cb7a9c78f04a93449feff02f`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
