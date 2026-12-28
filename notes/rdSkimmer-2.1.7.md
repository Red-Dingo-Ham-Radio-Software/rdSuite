**rdSkimmer 2.1.7 for macOS** (macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple). The current versions for other systems are 2.2.1 for Windows and 2.1.1 for Linux.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Fixed on the Mac**
- **Signals are decoded again.** In 2.1.5 receiving started and then stopped at once with *Owned write requires synchronous redirected stdin*, with every kind of radio and also when playing a recording. The program refused to pass the radio's signal to its own decoder.
- **Hermes-Lite 2 connected straight to the Mac with a network cable.** *Find radios* asked on one network connection only, normally the WiFi, so it missed a radio on the Ethernet port. It now asks on every active connection.

**What we checked, and what we did not**
- The finished program, exactly as you download it, decoded two made-up Morse signals from a simulated RTL-SDR and a simulated Hermes-Lite 2, and sent out the spots.
- We have not tried it with a real radio. This includes a real Hermes-Lite 2 on a cable, FlexRadio, TCI radios and radios on USB. Please tell us how it works with yours, also when all is well: your radio model and the text of the status line help most.

This version has only these two fixes on top of 2.1.5. The new functions of 2.2 for Windows, such as RTTY and the colours in the waterfall, are not in it.

**Install:** close rdSkimmer, open `rdSkimmer-2.1.7-macOS-arm64.dmg` and drag rdSkimmer to Applications, replacing the older one. Your settings, log and registration stay. Listen and radios on USB need microphone access for the radio's sound card: allow it when asked.

**Without a window:** `rdskimmer-cli-2.1.7-macOS-arm64.tar.gz` is the command-line version (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
