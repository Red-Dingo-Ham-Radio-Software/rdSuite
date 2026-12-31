<p align="center">
  <a href="https://rdsuite.om0rx.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/rdsuite-logo-dark-theme.png">
      <img src="assets/rdsuite-logo-light-theme.png" alt="rdSuite: Red Dingo Ham Radio Software" width="560">
    </picture>
  </a>
</p>

<p align="center">
  <b>Ham radio software by Oliver, OM0RX</b><br>
  <a href="https://rdsuite.om0rx.com">Website</a> ·
  <a href="https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases">Downloads</a> ·
  <a href="https://rdsuite.om0rx.com/register">Free registration</a>
</p>

Ham radio software developed by Oliver Bross, OM0RX. Downloads are on the [Releases](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases) page; this repository holds no source code.

**Serious contest logging on your Mac or Linux PC:** rdLog runs N1MM-style contesting with Cabrillo export on Windows, macOS and Linux, with Wavelog sync and a local-first logbook.

### Which programs do I need?

| If you want to… | Install |
|---|---|
| Keep your log, chase DX and run contests | **rdLog**: the centre of the suite; it works fine on its own |
| Work FT8, FT4 and other digital modes | add **rdNexus**: every QSO lands in your rdLog log |
| See every CW signal on the band, decoded | add **rdSkimmer**: its spots and decoded text show up in rdLog |
| Operate your own FLEX-8400 station remotely | add **rdAgent** on the computer beside the radio (Windows, Mac or Linux) |
| Keep using RUMlogNG on the Mac | **rdCat**, **rdCluster** and **rdBridge**, the Mac companions below |

| Program | What it does | Windows | macOS | Linux |
|---|---|---|---|---|
| **rdLog** | Logbook: contesting with Cabrillo, DX cluster, awards, Wavelog sync, station control | [3.0.23](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.23) | [3.0.23](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.23) | [3.0.23](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.23) |
| **rdNexus** | All-mode operations centre (free, GPL, [source](https://github.com/Red-Dingo-Ham-Radio-Software/om0rx-rdNexus)) | [2.0.3](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdNexus-2.0.3) | [2.0.0](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdNexus-2.0.0) | [2.0.0](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdNexus-2.0.0) |
| **rdSkimmer** | Neural CW skimmer for FlexRadio, TCI radios, receive-only SDRs and radios on USB | [2.2.1](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdSkimmer-2.2.1) | [2.1.13](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdSkimmer-2.1.13) | [2.1.1](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdSkimmer-2.1.1) |
| **rdAgent** | Station agent for an Elecraft KPA500 and KAT500 with FLEX, SunSDR or COM-port radios | [3.15.0](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdAgent-3.15.0) | [3.14.2](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdAgent-3.14.2) | [3.14.2](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdAgent-3.14.2) |
| **rdRemote** | Remote station software: a FlexRadio or TCI radio in the browser, for a club or your own station (30-day free trial, then a licence you buy once) | [1.7.0](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdRemote-1.7.0) | – | – |

**Mac companions for RUMlog users.** rdCat, rdCluster and rdBridge grew up around RUMlogNG on the Mac. They stay available and receive fixes; new features go into rdLog.

| Program | What it does | macOS |
|---|---|---|
| **rdCat** | CAT and rigctld bridge for FlexRadio and SmartLink | [2.0.1](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdCat-2.0.1) |
| **rdCluster** | DX cluster client with logbook status for every spot | [2.0.1](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdCluster-2.0.1) |
| **rdBridge** | Two-way sync between RUMlog and Wavelog | [2.0.2](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdBridge-2.0.2) |

### Verifying a download

Every release carries `SHA256SUMS` and `PROVENANCE.json` (the source commit of each build). Check a file with `sha256sum -c SHA256SUMS --ignore-missing` (Linux), `shasum -a 256 -c SHA256SUMS --ignore-missing` (macOS) or `certutil -hashfile <file> SHA256` (Windows). All releases are also listed in [suite.json](suite.json), served at https://rdsuite.om0rx.com/suite.json. Releasing: [docs/RELEASING.md](docs/RELEASING.md).

## rdSkimmer (Windows, macOS, Linux)

**rdSkimmer by OM0RX** is a CW skimmer. It takes the wideband IQ of your radio, finds every CW signal in the panadapter, decodes each one with a neural decoder, and works out who is calling CQ. Everything shows on a band map, a signal list and a spot list.

- **Radios:**
  - FlexRadio (SmartSDR / Maestro, DAX IQ).
  - TCI radios (SunSDR / ExpertSDR, ANAN / Thetis, AetherSDR).
  - Receive-only SDRs: RTL-SDR, Airspy HF+, Hermes-Lite 2, MSi2500 boards and SDRplay RSPs. USB drivers come with the installer.
  - Icom (IC-7300, IC-7610, IC-7760 and more), Yaesu (FTDX10, FTDX101, FT-710, FT-991A and more), Kenwood and Elecraft radios over one USB cable: CAT and the radio's sound card.
- **Spots** go to a local telnet cluster for your logger (N1MM+, rdLog and others), optionally to a DX cluster, and optionally onto the radio's own panadapter. Spots are placed on the carrier and checked against the Reverse Beacon Network.
- **Your log:** with rdLog, new-one, new-band and confirmation status show next to each call. The QRZ.com details of the selected station are shown as well.
- **Listen** with two receivers (RX1 / RX2): CW, SSB, AM and FM, with filters, noise blanker and left/centre/right audio.
- **Operating panel:** log contacts and send CW through the radio's own keyer. It has 16 messages, Enter Sends Message and Split for pile-ups. Contacts go to rdSkimmer's own ADIF log and over WSJT-X UDP to rdLog and other loggers.
- **Single-signal scope** with a classic decoder and AFC, DX alerts for a watch list, and Kenwood CAT so an amplifier can follow the band.
- **N1MM+ spectrum**, IQ recording and playback of recordings.

Download `rdSkimmer-<version>-setup.exe` from the [2.2.1 release](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdSkimmer-2.2.1) and run it. No administrator rights are needed. It replaces an earlier OM0RX-xSkimmer and keeps its settings. On a Mac (Apple Silicon), download the dmg from the [2.1.13 release](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdSkimmer-2.1.13). On a Linux PC (x64 or arm64), download the tarball or AppImage from the [2.1.1 release](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdSkimmer-2.1.1). The notes of each explain how to install it.

## rdAgent (Windows, macOS, Linux)

**rdAgent by OM0RX** is the station agent for an Elecraft KPA500 amplifier and KAT500 tuner. It keeps both on the band of your radio: a FlexRadio, a SunSDR (KAT500 only) or, from 3.14, any mix of these and other radios on a COM port. It runs on the computer beside the radio (Windows, macOS or Linux). With a FlexRadio, rdCat, rdLog and other rdSuite clients reach the station privately over Tailscale, wherever you are. Tested with a FLEX-8400, a SunSDR2 DX and an RGO One.

![rdAgent station monitor](screenshots/rdAgent/station-monitor.png)

- **Any mix of radios (Windows, 3.14):** add your radios in **Settings → Radio**, each with its own connection, band and power table and commissioning, and change radio with one click on the main screen. The KPA500 and KAT500 follow one radio at a time. Radios on a COM port are only read, never keyed, through the `rigctld` of an installed rdLog, WSJT-X or Hamlib.
- **One owner for the station:** rdAgent holds the FLEX TCP connection and the KPA500 and KAT500 serial ports. Clients send commands to rdAgent and never talk to the hardware directly.
- **Safety first:** before keying, rdAgent confirms receive, aligns the KPA500 and KAT500 with the band, checks the antenna route and drive, and verifies every readback. Any mismatch keeps the amplifier in standby. A remote PTT is released automatically after a time limit. On start-up and shutdown the radio is set to receive and the KPA500 to standby. Transmit stays locked until you commission the station.
- **Band follow:** when you change band on the radio, the KPA500 band, the KAT500 antenna and the FLEX antenna follow. Drive levels come from a per-band table for amplifier, barefoot and digital operation.
- **Real-time CW from rdRemote (Windows, 3.15, with a FlexRadio):** each over keyed with a paddle or the key pad in the browser gets the same checks as typed CW, without added keying delay, and a key left down is released at the station's time limit. New and so far tested with simulated radios only: make the first over at low power or into a dummy load.
- **Keeps running (Windows, 3.15):** a crashed agent is started again by the tray, and setup and uninstalling stop it safely first.
- **Several stations:** SmartSDR, Maestro, AetherSDR and WebRemoteSDR stations are listed with a default station, and a guard mode decides how rdAgent reacts when another station keys.
- **Private remote access:** the agent listens only on the PC itself (bearer token required) and is published to your own devices with Tailscale Serve.
- **KPA500 and KAT500 in SmartSDR and Maestro:** rdAgent can register the KPA500 and KAT500 with the radio as a Power Genius XL amplifier and Tuner Genius XL tuner, so SmartSDR, Maestro (locally or over SmartLink), SmartSDR for iOS and AetherSDR show their amplifier and tuner panels with power, SWR, temperature and the tuner relays. OPERATE, STANDBY and TUNE in those panels run through the same safety checks. One click (**Panels on / off**) turns it on or off; **Settings → SmartSDR panels** sets the power scale and network options, and setup offers the Windows Firewall rule the radio needs.
- **Fast:** OPERATE takes about one second and TUNE starts its carrier in about 1.5 s (both were about 5–6 s before 3.11), with every check still made.
- **Elecraft-correct tuning:** a tune the KAT500 starts on its own (AUTO mode) is left to finish, as Elecraft describes, instead of being cancelled into bypass.
- **Station monitor and tray:** live frequency, route, output, SWR, amplifier temperature and supply, alarms, Standby / Operate / Tune / Align now. The monitor can dock as a bar at the top of the screen.

![rdAgent docked as a bar](screenshots/rdAgent/docked-bar.png)

| KPA500 and KAT500 as Power Genius XL / Tuner Genius XL in SmartSDR | |
|---|---|
| ![SmartSDR amplifier and tuner panels](screenshots/rdAgent/smartsdr-genius-panels.png) | ![SmartSDR AMP and TUN indicators](screenshots/rdAgent/smartsdr-amp-tun-status.png) |

![Settings: SmartSDR panels](screenshots/rdAgent/settings-smartsdr-panels.png)

| Settings: radios | Settings: antennas and drive per band |
|---|---|
| ![Radio settings](screenshots/rdAgent/settings-radio.png) | ![Band settings](screenshots/rdAgent/settings-bands.png) |
| **Settings: local API and token** | **Every keying action is confirmed** |
| ![Connection settings](screenshots/rdAgent/settings-connection.png) | ![Operate confirmation](screenshots/rdAgent/operate-confirm.png) |

Download `rdAgent-<version>-windows-x64-setup.exe` from the [3.15.0 release](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdAgent-3.15.0) and run it. No administrator rights, Python or .NET are needed. Then open **rdAgent** from the Start menu, choose **Agent → Settings…** and enter your radio (for a FLEX its address and GUI station), the KPA500 and KAT500 ports and the antennas and drive per band. The installer replaces an earlier source-based rdAgent or OM0RX-xAgent and keeps its configuration.

**macOS and Linux:** download the package for your computer from the [3.14.2 release](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdAgent-3.14.2): `macos-arm64` (Apple silicon) or `macos-x86_64` (Intel) for macOS 11 or later, `linux-x86_64` or `linux-arm64` (Raspberry Pi 4/5) for Linux with systemd. Unpack it and run `./install.sh` as the user who will run rdAgent; no administrator rights or Python are needed. rdAgent runs as a background service and its station monitor is a web page, the console, at http://127.0.0.1:8840/console. Set the radio and the KPA500 and KAT500 ports as described in `docs/USER_GUIDE.md` in the package. The list of radios and the one-click buttons are in the Windows tray only; on macOS and Linux the radio is set in `agent.json` (see *Other radios* in that guide). SunSDR and serial-port radios have been tested only on Windows. The macOS packages are signed and notarized. Run only one rdAgent per station.

## rdNexus (Windows, macOS, Linux)

**rdNexus by OM0RX** (formerly OM0RX-xNexus) is an all-mode amateur radio operations centre in one window: digital, CW and phone cockpits that share one radio, one CAT layer and one logbook.

- **FT8 and FT4 with WSJT-X behaviour:** the same QSO sequencer, split handling, Hound mode, Tx1–Tx6 panel and the full WSJT-X UDP protocol, so JTAlert, GridTracker and loggers see it as WSJT-X. Q65, FST4, FST4W, MSK144, JT65 and WSPR transmit as well as receive.
- **More modes:** RTTY, SSTV, APRS with a live map and iGate, CW keying with an AI decoder, and an SSB cockpit with a panadapter.
- **Chasing and operating:** propagation map, a "work this now" board, POTA/SOTA hunting, Field Day mode, and satellites with rotor tracking.
- **Logbook:** DXCC-first, with LoTW, QRZ, Club Log and eQSL, and awards computed offline. The Call Roster and Band Activity add CS and DS columns (call and DXCC status) in rdLog's codes and colours.
- **Works beside rdLog:** contacts logged in rdNexus go to rdLog over the WSJT-X UDP API, and new rdLog contacts are fed back to rdNexus.

rdNexus is based on [Nexus by KD9TAW](https://github.com/kd9taw/Nexus) and, like Nexus, is free software under the GNU GPL version 3. Its complete source code is public in [om0rx-rdNexus](https://github.com/Red-Dingo-Ham-Radio-Software/om0rx-rdNexus); it needs no registration.

Download `rdNexus_<version>_x64-setup.exe` from the [2.0.3 release](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdNexus-2.0.3) and run it. No administrator rights are needed; WebView2 and Hamlib come with the installer. Close OM0RX-xNexus first. rdNexus installs in its own folder and opens your existing OM0RX-xNexus profiles and settings; afterwards remove OM0RX-xNexus in Settings → Apps (its uninstaller keeps your profiles).

For macOS and Linux use the [2.0.0 release](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdNexus-2.0.0). On macOS (Apple Silicon, macOS 12 or later) open `rdNexus_<version>_aarch64.dmg` and drag rdNexus to Applications; it is signed and notarized. On Linux (x86-64, Ubuntu 24.04 or compatible) install `rdNexus_<version>_amd64.deb` with `sudo apt install ./rdNexus_<version>_amd64.deb`, or make the `.AppImage` executable and run it. Hamlib is included on every platform.

## Registration

The programs are free. Each runs without limits for **seven days**. After that it asks for a free registration with your callsign, so the author knows how many people use it.

1. In the program choose **Help → Registration** (or use [rdsuite.om0rx.com/register](https://rdsuite.om0rx.com/register)) and enter your callsign, name and e-mail.
2. When your callsign is on QRZ.com and your name or e-mail matches, the code comes by e-mail within minutes. Anything unusual is checked by hand, usually within a day; the page and an e-mail tell you which, and there is no need to ask twice.
3. Open the link in the e-mail to fill in the code, or paste the code (it starts with `RD1-`) into the program once. It does not expire.

No ads, no third-party trackers, no cookies on the public pages; the programs send an anonymous install count. Details: [privacy notice](https://rdsuite.om0rx.com/privacy).

## Support

E-mail [oliver@om0rx.com](mailto:oliver@om0rx.com). Website: [rdsuite.om0rx.com](https://rdsuite.om0rx.com).

These programs are part of rdSuite, ham radio software developed by Oliver OM0RX.
