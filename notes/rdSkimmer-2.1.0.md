**rdSkimmer 2.1.0 for Windows** (64-bit, Windows 10 or later)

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

**Install:** download `rdSkimmer-2.1.0-setup.exe` below and run it. No administrator rights are needed. It updates rdSkimmer 2.0 and keeps your settings, log and registration.

SHA-256: `e20db4a32a3aa102864377b210f8d980c8b3c8636dcabb596e786b17d3cc2a05`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
