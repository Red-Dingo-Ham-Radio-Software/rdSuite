**rdSkimmer 2.1.8 for macOS** (macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple). The current versions for other systems are 2.2.1 for Windows and 2.1.1 for Linux.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**New and fixed on the Mac**
- **rdSkimmer's spots in AetherSDR.** When rdSkimmer receives through AetherSDR's TCI server, a station that is spotted again no longer appears twice, the spots have rdSkimmer's colour, and they go when you stop receiving. To switch spots on: Settings → Operating → *Show spots on the radio's panadapter*.
- **The waterfall no longer stays zoomed in.** With a TCI radio it could become coarse and blocky after a band or frequency change and stay like that.
- **A Hermes-Lite 2 is found more reliably.** *Find radios* and connecting now ask repeatedly, for up to three seconds. Before, one lost answer was enough for "not found".
- **The app has its icon.** macOS also says why rdSkimmer asks for access to your local network: allow it, otherwise a radio on the network cannot be found.

**What we checked, and what we did not**
- The finished program, exactly as you download it, decoded two made-up Morse signals from a simulated RTL-SDR, a simulated Hermes-Lite 2 and a simulated TCI server that handles spots as AetherSDR does.
- It was tested with simulated radios and a simulated AetherSDR only, **not yet with a real radio or with AetherSDR itself**. Please tell us how it works with yours: your radio model and the text of the status line help most.

This version has only these changes on top of 2.1.7. The new functions of 2.2 for Windows, such as RTTY and the colours in the waterfall, are not in it.

**Install:** close rdSkimmer, open `rdSkimmer-2.1.8-macOS-arm64.dmg` and drag rdSkimmer to Applications, replacing the older one. Your settings, log and registration stay.

**Without a window:** `rdskimmer-cli-2.1.8-macOS-arm64.tar.gz` is the command-line version (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
