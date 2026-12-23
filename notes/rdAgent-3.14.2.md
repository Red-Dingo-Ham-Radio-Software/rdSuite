**rdAgent 3.14.2 for Windows** (x64, Windows 10 or 11), **macOS** (Apple silicon and Intel, macOS 11 or later) **and Linux** (x86-64 and arm64, glibc 2.28 or later with systemd, for example Ubuntu 20.04+, Debian 10+ or Raspberry Pi OS 64-bit).

rdAgent by OM0RX is the station agent for an Elecraft KPA500 amplifier and KAT500 tuner. It is part of rdSuite, ham radio software developed by Oliver OM0RX. It runs on the computer beside the radio, keeps the amplifier and tuner on the radio's band, and lets rdCat, rdLog and other rdSuite clients reach a FLEX station privately over Tailscale.

**New in 3.14.2**

- **Quicker band change with a FLEX.** The KPA500 and KAT500 switch about half a second sooner after you change band: rdAgent waits 0.3 s for the VFO to stop instead of 0.8 s. Tuning quickly through a band still switches nothing, and every band change is still read back and confirmed.
- **The window shows a new frequency sooner.**

**New since 3.12.0**

- **Any mix of radios.** Besides the FLEX, rdAgent now works with a SunSDR (through ExpertSDR3's TCI server) and with other radios on a COM port (through Hamlib). Add as many as you have in **Settings → Radio**, for example two FLEX and a SunSDR. Each has its own name, connection, band and power table and commissioning.
- **Change radio with one click.** The main screen has a button for each radio. The KPA500 and KAT500 follow one radio at a time; changing it asks first and restarts the agent, which takes about half a minute.
- **Radios on a COM port.** The KPA500 band and the KAT500 band, frequency and antenna follow the radio's transmit frequency, also after A/B on the radio. rdAgent only reads the radio and never keys it, so set its power for the KPA500 at the radio. It uses the `rigctld` program that rdLog, WSJT-X or Hamlib installs; one of them must be installed. Loggers can share the radio as Hamlib *NET rigctl* at 127.0.0.1:4534.
- **SunSDR.** The KAT500 follows ExpertSDR3 and can be tuned from rdAgent, one band at a time or all bands (**Agent → Tune all bands**). The KPA500 is not used with a SunSDR.
- **Choose the station to follow in the main window.** The connected SmartSDR, Maestro and web stations are listed there, to follow now or at every start. When the usual station is away, rdAgent says so and offers the ones that are connected.
- **Steadier alarms.** Slow replies from the KPA500 no longer show as short false alarms, and the window lists alarms that cleared in the last 15 minutes.
- **SmartSDR panels** show only a fresh SWR, and no amplifier SWR while the KPA500 is in standby.

**On macOS and Linux**

- The list of radios and the one-click radio buttons are in the Windows tray only. On macOS and Linux the radio is set in `agent.json`: see *Other radios* in `docs/USER_GUIDE.md` in the package.
- SunSDR and serial-port radios have been tested only on Windows.

**Good to know**

- Tested radios: FLEX-8400, SunSDR2 DX and RGO One (as Kenwood TS-480). Other models can be added but are not tested. Make the first test in receive, with the KPA500 in standby.
- A radio you add starts not commissioned: Operate, Tune and remote PTT stay locked until you have checked its routes and band table and enabled commissioning for it.
- Do not transmit through the KPA500 or KAT500 with a radio that is not the one in use in rdAgent.

**Install on Windows:** download `rdAgent-3.14.2-windows-x64-setup.exe` below and run it. No administrator rights, Python or .NET are needed. It updates an earlier rdAgent and keeps the configuration; if the agent is running, setup asks first, then stops it safely (receive confirmed, KPA500 in standby) and starts the new version. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

**Install on macOS and Linux:** download the package for your computer below:
- Mac with Apple silicon: `rdAgent-3.14.2-macos-arm64.tar.gz`
- Intel Mac: `rdAgent-3.14.2-macos-x86_64.tar.gz`
- Linux PC: `rdAgent-3.14.2-linux-x86_64.tar.gz`
- Raspberry Pi 4/5 or other 64-bit ARM Linux: `rdAgent-3.14.2-linux-arm64.tar.gz`

Unpack it and run the install script as the user who will run rdAgent (not as root), for example:

```sh
tar -xzf rdAgent-3.14.2-macos-arm64.tar.gz
cd rdAgent-3.14.2-macos-arm64
./install.sh
```

It updates an earlier rdAgent and keeps the configuration. A first installation creates the configuration with a new random access token; then set the radio and the KPA500 and KAT500 serial ports as described in `docs/USER_GUIDE.md` in the package, and start the agent. The macOS packages are signed with the OM0RX Developer ID and notarized by Apple; be online the first time rdAgent starts so macOS can check that.

Run only one rdAgent per station.

SHA-256:
- `rdAgent-3.14.2-windows-x64-setup.exe`: `dda1bf844489ed089f5a9a2e82a1e0f2d5e97850345488f8b27289331b37d6aa`
- `rdAgent-3.14.2-macos-arm64.tar.gz`: `f268adc15deab2d7d5292a0b52b971e4661bc7a7a69c60456ad62adec0c14ada`
- `rdAgent-3.14.2-macos-x86_64.tar.gz`: `5dd6216a5adb0429b23e9ec3120d271af458aa641720f8dd7b1e47adf497cf9f`
- `rdAgent-3.14.2-linux-x86_64.tar.gz`: `f2c38aa4183953016ed26db2ae67bfe8b5c24a4ef3616b81664e50861fc667cc`
- `rdAgent-3.14.2-linux-arm64.tar.gz`: `575748dfbcdaab05b8a8f60033feed338350a2083a73de105432fe0f09dcfff4`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
