**rdSkimmer 2.1.9 for macOS** (macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple). The current versions for other systems are 2.2.1 for Windows and 2.1.1 for Linux.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**New and fixed on the Mac**
- **The waterfall is smooth when you zoom in.** Each measured point was drawn as a wide block, with every radio. This was a second cause of the blocky waterfall, besides the one corrected in 2.1.8.
- **POTA, SOTA and BOTA next to the role.** The signal list has a new column *Activity*. **POTA** means that rdSkimmer read it in the station's own CW, such as "CQ POTA DE ..." or "DE ... POTA". **POTA (cluster)** comes from the comment of a DX cluster spot for the same call within 1 kHz, and needs the remote cluster to be connected. A station that only sends "CQ" and has no such spot shows nothing.
- **Save diagnostics.** Settings → Diagnostics has a button that saves a small text file where you choose, without passwords. It helps when you write to us.
- **Show in Finder.** After *Save IQ*, this button shows the recording. Before, its place was only named for a few seconds.
- The keyer setting now says that it does not work with a Hermes-Lite 2: rdSkimmer only receives from it.

Decoding, callsigns and the spots that rdSkimmer sends are unchanged.

**What we checked, and what we did not**
- Our tests passed, with made-up signals, texts and cluster spots, and the finished program decoded made-up Morse signals from simulated radios.
- This version was **not tested with a real radio**. Please tell us how it works with yours, and whether the POTA, SOTA and BOTA marks are right.

This version has only these changes on top of 2.1.8. The new functions of 2.2 for Windows, such as RTTY and the colours in the waterfall, are not in it.

**Install:** close rdSkimmer, open `rdSkimmer-2.1.9-macOS-arm64.dmg` and drag rdSkimmer to Applications, replacing the older one. Your settings, log and registration stay.

**Without a window:** `rdskimmer-cli-2.1.9-macOS-arm64.tar.gz` is the command-line version (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
