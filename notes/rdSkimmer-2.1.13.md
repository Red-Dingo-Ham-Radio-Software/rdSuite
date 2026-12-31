**rdSkimmer 2.1.13 for macOS** (macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple). The current versions for other systems are 2.2.1 for Windows and 2.1.1 for Linux.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Spots in AetherSDR**
- **Old spots go.** A spot now leaves AetherSDR about ten seconds after its call has left rdSkimmer's list. Before, it stayed for as long as rdSkimmer was receiving. After a broken connection the old spots are cleaned up when rdSkimmer connects again.
- **One station no longer piles up.** When AetherSDR was also connected to rdSkimmer's telnet port, the same call could stand there several times. These older spots now go. One telnet copy can still stand there until the Spot Lifetime set in AetherSDR ends. To avoid that, use only one way: TCI or telnet. A spot from another program for the same call within 100 Hz is removed too.

**FlexRadio**
- **The RX marker follows your click.** Clicking in rdSkimmer moved the radio, but the marker in rdSkimmer stayed where it was. What is sent to the radio is unchanged.
- **Decoding goes on after small data losses.** When a few packets from the radio get lost, the decoder reads on. Before, it started again after every loss, and with a loss every second it read nothing.

**Window and settings**
- The hint at the end of the receiver row is shortened with "…" in a narrow window. Rest the mouse on it to read all of it.
- An empty TCI port is refused. Before, it was saved as port 1.
- Saving a changed TCI port twice in a row no longer starts two connections.

**What we checked, and what we did not**
- Our tests passed with a simulated AetherSDR and a simulated FlexRadio.
- This version was **not tested with AetherSDR itself or with a real radio**. If a spot stays, or nothing is decoded, please tell us.

This version has only these changes on top of 2.1.12. The new functions of 2.2 for Windows, such as RTTY and the colours in the waterfall, are not in it.

**Install:** close rdSkimmer, open `rdSkimmer-2.1.13-macOS-arm64.dmg` and drag rdSkimmer to Applications, replacing the older one. Your settings, log and registration stay.

**Without a window:** `rdskimmer-cli-2.1.13-macOS-arm64.tar.gz` is the command-line version (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
