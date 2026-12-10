**rdSkimmer 2.1.0 for Windows, macOS and Linux**: Windows 10 or later (x64); macOS 14 or later on Apple Silicon; Linux x64 or arm64 with glibc 2.35 or later (Ubuntu 22.04 or newer, Raspberry Pi 5).

rdSkimmer by OM0RX is a CW skimmer. It works with FlexRadio, with TCI radios (SunSDR / ExpertSDR, ANAN / Thetis, AetherSDR), with receive-only SDRs, and now with Icom, Yaesu, Kenwood and Elecraft radios over USB. It decodes every CW signal it hears, finds who is calling CQ, and sends spots to your logger, a DX cluster or the radio. You can also log contacts and send CW from it. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**New in 2.1**
- **Icom, Yaesu, Kenwood and Elecraft on USB** (*Settings → Radio → Radio on USB*). One USB cable is enough: rdSkimmer controls the radio over CAT and skims the receive audio from the radio's USB sound card.
  - Icom: IC-7300, IC-7610, IC-7760, IC-705, IC-9700, IC-7851, IC-905, IC-7100, IC-7600.
  - Yaesu: FTDX10, FTDX101D/MP, FT-710, FT-991A, FT-891, FTDX3000, FTDX1200.
  - Kenwood: TS-590S/SG, TS-890S, TS-990S, TS-480, TS-2000.
  - Elecraft: K3/K3S, K4, KX3, KX2.
  - It skims what the radio's filter passes, about 3.5 kHz with the widest filter, and follows your VFO. A click on a signal tunes the radio onto it. Messages are sent by the radio's own keyer, and Split is supported.
- **Operating panel: log and keyer.** A call box, an exchange and Log. There are 16 messages (F1–F8 and Shift+F1–F8), with a contest set and an everyday set. It has N1MM-style Enter Sends Message, cut numbers, and speed changes with `>` and `<` inside a message.
  - Messages are sent by the radio's own keyer: TCI, FlexRadio CWX (echoing each character as it goes out), or a radio on USB.
  - Contacts go to rdSkimmer's own ADIF log. They are also sent over WSJT-X UDP to rdLog and other loggers that accept it (Log4OM, or DXKeeper through JTAlert).
- **Pile-ups:**
  - A pile-up line shows where a split DX station listens and where it is likely to listen next. **Split** puts your transmit frequency there.
  - The red and orange arrows mark the last two 599s.
- **DX alert:** calls or prefixes on your watch list blink, beep and are announced once per band.
- **Single-signal scope:** a horizontal waterfall of one station with the classic decoder's letters under its marks. It shows speed, dot/dash ratio, weight and S/N. Automatic fine tuning (AFC) is included.
- **Amplifier CAT:** rdSkimmer can act as a Kenwood on a serial port, so an amplifier such as the SPE Expert follows the band.
- **Display:**
  - Text size (Ctrl + / − / 0), and the font and colour of the decoded text.
  - Country search.
  - Cluster spots on the band map, which you can turn off.
- **TCI** is more reliable with every TCI server, and puts the radio in CW when receiving starts if you want.
- Several features come from ideas in **CWKey by IZ0JNY** (GPL-3.0), written anew for rdSkimmer.

**Install on Windows:** download `rdSkimmer-2.1.0-setup.exe` below and run it. No administrator rights are needed. It updates rdSkimmer 2.0 and keeps your settings, log and registration.

**Install on macOS:** open `rdSkimmer-2.1.0-macOS-arm64.dmg` and drag rdSkimmer to Applications. The app is not notarised, so the first time choose **System Settings → Privacy & Security → Open Anyway**, or right-click rdSkimmer and choose Open. Listen and radios on USB need microphone access for the radio's sound card: allow it when asked.

**Install on Linux:** `tar -xzf rdSkimmer-2.1.0-linux-x64.tar.gz`, then `cd rdSkimmer-linux-x64 && ./install.sh`, which adds rdSkimmer to the applications menu (`linux-arm64` for a Raspberry Pi 5 or an ARM PC). Add your user to the `audio` and `dialout` groups for sound and serial (CAT) ports. `rdSkimmer-2.1.0-x86_64.AppImage` and `rdSkimmer-2.1.0-aarch64.AppImage` run without installing.

**Without a window:** `rdskimmer-cli-2.1.0-<platform>.tar.gz` is the command-line version for macOS and Linux (`rdskimmer --info`).

SHA-256:
- `rdSkimmer-2.1.0-setup.exe`: `e20db4a32a3aa102864377b210f8d980c8b3c8636dcabb596e786b17d3cc2a05`
- `rdSkimmer-2.1.0-macOS-arm64.dmg`: `3a202dc7986b5fe0de501738769c22022ba530ec036fd8a0cfbf829c1577e36f`
- `rdSkimmer-2.1.0-linux-x64.tar.gz`: `72ed9b01023b14909906a3d2e30b55b94b9d0abbbe6af13190e79355cea0ee48`
- `rdSkimmer-2.1.0-linux-arm64.tar.gz`: `790bdbc87dc6d762b0054c19e0180666ac9abd90446a791a8bd444298b676942`
- `rdSkimmer-2.1.0-x86_64.AppImage`: `b22b09d0f762f853cd041560e8f93a0b2cf128a54cff7d6a6a3db3e0073fefd6`
- `rdSkimmer-2.1.0-aarch64.AppImage`: `b68100c6aa3ad74e4b689e9c309218476946483406f0fbfa78e993104f2a1fe9`
- `rdskimmer-cli-2.1.0-macOS-arm64.tar.gz`: `d367f50f7c0ef933feb236aef565b86b07aea77ffd0ade1164c8af7a70a89d3e`
- `rdskimmer-cli-2.1.0-linux-x64.tar.gz`: `5ec84b07e64a5e97178da672bbb43c156e34fb232a23d4e68a46e6de57794f5f`
- `rdskimmer-cli-2.1.0-linux-arm64.tar.gz`: `b526c8f3dbef352ee2862f036d995a9463c39fd727bc79fec266c118287336ef`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
