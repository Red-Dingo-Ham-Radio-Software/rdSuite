**rdSkimmer 2.1.4 for Windows**: Windows 10 or later (x64). The current version for macOS and Linux is 2.1.1.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**New in 2.1.4**
- **Less CPU for the decoder**, on every radio: about a quarter less in our test on a noisy 80 m band. A signal that has given no character yet is decoded every 2 seconds instead of every second.

**Also new since 2.1.2** (2.1.3 was not released)
- **SunSDR and ExpertSDR over TCI now decode.** Their signals reached the decoder far too weak, so rdSkimmer showed them but gave no text.
- **The CW part of the band is skimmed wherever you listen**, for example while you are on SSB in the same band. When the radio cannot send that part of the band, the status line says so.
- **A changed radio is used as soon as you save the settings.** No Stop and Start, and no restart of rdSkimmer.
- **Clearer TCI receiver number:** 0 is the first receiver. If you set one the radio does not have, rdSkimmer tells you which ones it has.
- The FlexRadio address is contacted only while FlexRadio is the selected radio.

rdSkimmer needs the radio program to deliver its signal without gaps. If the PC runs at 100% CPU, decoding gets worse: close what you do not need.

**Install on Windows:** download `rdSkimmer-2.1.4-setup.exe` below and run it. No administrator rights are needed. It updates rdSkimmer 2.0 and 2.1 and keeps your settings, log and registration.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
