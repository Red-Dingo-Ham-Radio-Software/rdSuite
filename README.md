# rdSuite: Red Dingo Ham Radio Software

Ham radio software developed by Oliver Bross, OM0RX. Downloads are on the [Releases](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases) page; this repository holds no source code.

| Program | What it does | Windows | macOS | Linux |
|---|---|---|---|---|
| **rdSkimmer** | CW skimmer for FlexRadio, TCI radios and receive-only SDRs | [2.0.0](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdSkimmer-2.0.0) | | |
| **rdLog** | Logbook: logging, DX cluster, awards, contests, station control | [3.0.1](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.1) | [3.0.1](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.1) | soon |
| **rdCluster** | DX cluster client with logbook status for every spot | soon | [2.0.0](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdCluster-2.0.0) | |
| **rdCat** | CAT and rigctld bridge for FlexRadio and SmartLink | | [2.0.0](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdCat-2.0.0) | |
| **rdBridge** | Two-way sync between RUMlog and Wavelog | | [2.0.1](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdBridge-2.0.1) | |
| **rdAgent** | Remote station agent for transceiver, amplifier and tuner | soon | | |
| **rdNexus** | All-mode operations centre (free, GPL, [source](https://github.com/Red-Dingo-Ham-Radio-Software/om0rx-rdNexus)) | soon | soon | soon |

## rdSkimmer (Windows)

**rdSkimmer by OM0RX** is a CW skimmer. It takes the wideband IQ of your radio, finds every CW signal in the panadapter, decodes each one with a neural decoder, and works out who is calling CQ. Everything shows on a band map, a signal list and a spot list.

- **Radios:** FlexRadio (SmartSDR / Maestro, DAX IQ), TCI radios (SunSDR / ExpertSDR, ANAN / Thetis, AetherSDR), and receive-only SDRs: RTL-SDR, Airspy HF+, Hermes-Lite 2, MSi2500 boards and SDRplay RSPs. USB drivers come with the installer.
- **Spots** go to a local telnet cluster for your logger (N1MM+, xLog and others), optionally to a DX cluster, and optionally onto the radio's own panadapter. Spots are placed on the carrier and checked against the Reverse Beacon Network.
- **Your log:** with xLog, new-one, new-band and confirmation status show next to each call. The QRZ.com details of the selected station are shown as well.
- **Listen** with two receivers (RX1 / RX2): CW, SSB, AM and FM, with filters, noise blanker and left/centre/right audio.
- **N1MM+ spectrum**, IQ recording and playback of recordings.

Download `rdSkimmer-<version>-setup.exe` from the [latest release](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/latest) and run it. No administrator rights are needed. It replaces an earlier OM0RX-xSkimmer and keeps its settings.

## Registration

The programs are free. Each runs without limits for **seven days**. After that it asks for a free registration with your callsign, so the author knows how many people use it.

1. In the program choose **Help → Registration** (or use [rdsuite.om0rx.com/register](https://rdsuite.om0rx.com/register)) and enter your callsign, name and e-mail.
2. When your callsign and name match QRZ.com, the code comes by e-mail within minutes. Otherwise it is checked by hand, usually within a day or two.
3. Paste the code (it starts with `RD1-`) into the program once. It does not expire.

## Support

E-mail [oliver@om0rx.com](mailto:oliver@om0rx.com). Website: [rdsuite.om0rx.com](https://rdsuite.om0rx.com).

rdSkimmer is part of rdSuite, ham radio software developed by Oliver OM0RX.
