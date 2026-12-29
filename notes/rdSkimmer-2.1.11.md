**rdSkimmer 2.1.11 for macOS** (macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple). The current versions for other systems are 2.2.1 for Windows and 2.1.1 for Linux.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Fixed on the Mac**
- **Settings opens in front of the main window.** With "always on top" switched on, Settings, Registration, About, questions and photos opened behind the main window. In full screen you could not reach them. They now open in front and stay there, in a normal window and in full screen.

**New**
- **More in the column Activity.** Besides POTA, SOTA and BOTA it now shows WWFF, QRP, FISTS and PARC when a station sends them in its CQ, for example "CQ QRP DE ...". These four come only from what the station sends, not from DX cluster comments. If a station also sends POTA, SOTA or BOTA, that is shown instead.

**Clearer text**
- Settings, RBN / N1MM+: the text at RBN Reference now says that a call missing from MASTER.SCP still needs a second copy before it is spotted. It worked that way before.

Decoding, callsigns and the spots that rdSkimmer sends are unchanged.

**What we checked, and what we did not**
- Our tests passed. The two checks that failed with 2.1.10 were wrong themselves and are corrected; the program did not have to change for them.
- The finished program starts, but we did not try it by hand.
- We checked the order of the windows on a Mac, in a normal window and in full screen, with "always on top" on and off.
- We did not test Split View, or switching between two programs that are both in full screen.
- This version was **not tested with a real radio**. Please tell us how it works with yours.

This version has only these changes on top of 2.1.10. The new functions of 2.2 for Windows, such as RTTY and the colours in the waterfall, are not in it.

**Install:** close rdSkimmer, open `rdSkimmer-2.1.11-macOS-arm64.dmg` and drag rdSkimmer to Applications, replacing the older one. Your settings, log and registration stay.

**Without a window:** `rdskimmer-cli-2.1.11-macOS-arm64.tar.gz` is the command-line version (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
