**rdSkimmer 2.1.15 for macOS** (macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple). The current versions for other systems are 2.2.1 for Windows and 2.1.1 for Linux.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**AetherSDR: fewer double spots**
- **The second copy of our own spot goes.** AetherSDR can get rdSkimmer's spots by two ways: over TCI ("Show spots on the radio's panadapter") and through its SpotHub, Cluster. With both on, every new spot stood there twice until AetherSDR's Spot Lifetime ended. rdSkimmer now removes the second copy two to four seconds after the spot.
- **Another program's spot goes too** if it has the same call within 100 Hz.
- **A station can still stand there twice** when both ways are on, rdSkimmer passes the spots of a remote cluster on to local programs (off by default), and another spotter reports the same call more than 100 Hz away.
- **After a crash:** spots that rdSkimmer left in AetherSDR go when it spots the same station again within 100 Hz. You can also clear them in AetherSDR.

**AetherSDR: 96 kHz where 192 kHz is not possible**
- With some radios, for example a FLEX-8400, AetherSDR refuses IQ at 192 kHz. rdSkimmer then got 48 kHz and decoded about 43 kHz of the band. It now asks for 96 kHz next, which gives about 86 kHz.

**What we checked, and what we did not**
- Our tests passed with a simulated AetherSDR. The same tests show the double spots and the 48 kHz with the code of 2.1.14.
- **Not tested:** AetherSDR itself, and any real radio with this version.

This version has only these changes on top of 2.1.14. The new functions of 2.2 for Windows, such as RTTY and the colours in the waterfall, are not in it.

**Install:** close rdSkimmer, open `rdSkimmer-2.1.15-macOS-arm64.dmg` and drag rdSkimmer to Applications, replacing the older one. Your settings, log and registration stay.

**Without a window:** `rdskimmer-cli-2.1.15-macOS-arm64.tar.gz` is the command-line version (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
