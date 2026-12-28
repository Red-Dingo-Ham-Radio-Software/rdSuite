**rdSkimmer 2.1.10 for macOS** (macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple). The current versions for other systems are 2.2.1 for Windows and 2.1.1 for Linux.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Fixed on the Mac**
- **Open data folder opens the folder.** In Settings → Data and in the Help menu nothing happened. The folder's path has a space in it ("Library/Application Support"), and rdSkimmer passed it on in two pieces.
- **rdSkimmer says when it cannot open something.** If a file, folder or link cannot be opened, you now see its path and the error instead of nothing.

Decoding, callsigns and the spots that rdSkimmer sends are unchanged.

**What we checked, and what we did not**
- Our tests passed, with two exceptions that were known before this version: one check of the decoder's internal planning, and one check of how a call confirmed by the RBN is spotted. This version does not change that code. In the finished program we pressed the button, and the program decoded made-up Morse signals from a simulated radio.
- This version was **tested with simulated radios, not with a real one**. Please tell us how it works with yours.

This version has only these changes on top of 2.1.9. The new functions of 2.2 for Windows, such as RTTY and the colours in the waterfall, are not in it.

**Install:** close rdSkimmer, open `rdSkimmer-2.1.10-macOS-arm64.dmg` and drag rdSkimmer to Applications, replacing the older one. Your settings, log and registration stay.

**Without a window:** `rdskimmer-cli-2.1.10-macOS-arm64.tar.gz` is the command-line version (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
