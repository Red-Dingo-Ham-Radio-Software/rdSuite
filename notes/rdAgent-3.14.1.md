**rdAgent 3.14.1 for Windows** (x64, Windows 10 or 11). The macOS and Linux packages stay at [3.12.0](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdAgent-3.12.0) for now.

rdAgent by OM0RX is the station agent for an Elecraft KPA500 amplifier and KAT500 tuner. It is part of rdSuite, ham radio software developed by Oliver OM0RX. It runs on the computer beside the radio, keeps the amplifier and tuner on the radio's band, and lets rdCat, rdLog and other rdSuite clients reach a FLEX station privately over Tailscale.

**New since 3.12.0**

- **Any mix of radios.** Besides the FLEX, rdAgent now works with a SunSDR (through ExpertSDR3's TCI server) and with other radios on a COM port (through Hamlib). Add as many as you have in **Settings → Radio**, for example two FLEX and a SunSDR. Each has its own name, connection, band and power table and commissioning.
- **Change radio with one click.** The main screen has a button for each radio. The KPA500 and KAT500 follow one radio at a time; changing it asks first and restarts the agent, which takes about half a minute.
- **Radios on a COM port.** The KPA500 band and the KAT500 band, frequency and antenna follow the radio's transmit frequency, also after A/B on the radio. rdAgent only reads the radio and never keys it, so set its power for the KPA500 at the radio. It uses the `rigctld` program that rdLog, WSJT-X or Hamlib installs; one of them must be installed. Loggers can share the radio as Hamlib *NET rigctl* at 127.0.0.1:4534.
- **SunSDR.** The KAT500 follows ExpertSDR3 and can be tuned from rdAgent, one band at a time or all bands (**Agent → Tune all bands**). The KPA500 is not used with a SunSDR.
- **Choose the station to follow in the main window.** The connected SmartSDR, Maestro and web stations are listed there, to follow now or at every start. When the usual station is away, rdAgent says so and offers the ones that are connected.
- **Steadier alarms.** Slow replies from the KPA500 no longer show as short false alarms, and the window lists alarms that cleared in the last 15 minutes.
- **SmartSDR panels** show only a fresh SWR, and no amplifier SWR while the KPA500 is in standby.

**Good to know**

- Tested radios: FLEX-8400, SunSDR2 DX and RGO One (as Kenwood TS-480). Other models can be added but are not tested. Make the first test in receive, with the KPA500 in standby.
- A radio you add starts not commissioned: Operate, Tune and remote PTT stay locked until you have checked its routes and band table and enabled commissioning for it.
- Do not transmit through the KPA500 or KAT500 with a radio that is not the one in use in rdAgent.

**Install:** download `rdAgent-3.14.1-windows-x64-setup.exe` below and run it. No administrator rights, Python or .NET are needed. It updates an earlier rdAgent and keeps the configuration; if the agent is running, setup asks first, then stops it safely (receive confirmed, KPA500 in standby) and starts the new version. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

SHA-256:
- `rdAgent-3.14.1-windows-x64-setup.exe`: `28be9baf286eada3fec941ecaf5c4c0c846d16a3083b46af87a7b6cf1d486437`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
