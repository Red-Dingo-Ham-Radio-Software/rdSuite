**rdSkimmer 2.2.1 for Windows**: Windows 10 or later (x64). The current versions for other systems are 2.1.5 for macOS and 2.1.1 for Linux.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Colours**
- **The CW itself in colour.** Each identified station's trace in the waterfall takes the colour of what the station does: calling CQ, TEST, working split (UP), in a QSO, calling someone, beacon. The **Colour** button over the band map turns it on and off.
- **Your own station colours and four waterfall themes** (Night, Vivid, Classic, Greyscale): *Settings → Colours*.

**Spots**
- **Spots on the radio stay while the station is on the air**, follow it when it drifts, and go when it falls silent, moves away or its call is corrected.
- **Where a split DX listens**: optional SPLIT-LOW and SPLIT-HIGH marks on the radio's panorama (off by default).
- **Country filter** with named presets: the **Countries** button. It can also hold back the outgoing spots.
- **The RBN Aggregator port now answers like CW Skimmer Server**, so the RBN's own program can use it to feed the Reverse Beacon Network (off by default).

**Receiving**
- **RTTY** (45.45 baud, 170 Hz), off by default: *Settings → Spots → Decode RTTY too*.
- **SDRplay's SDRconnect** as a receiver, over its WebSocket server set to Full IQ.
- **Several copies at once**, for example one per receiver: *Help → Open another copy*. Only one copy can receive from a FlexRadio.
- **A warning when IQ is missing**, in percent, on the status bar.

**Language**
- **Italian** windows: *Settings → Display → Language*.

It also contains the changes of 2.1.5 (FlexRadio Aurora AU-510 and AU-520) and 2.1.6 (no more error when Scope was left on).

Not yet tried with real equipment: SDRconnect, a FlexRadio Aurora, RTTY on the air and the RBN Aggregator. Reports are welcome.

**Install on Windows:** download `rdSkimmer-2.2.1-setup.exe` below and run it. No administrator rights are needed. It updates rdSkimmer 2.0, 2.1 and 2.2 and keeps your settings, log and registration.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
