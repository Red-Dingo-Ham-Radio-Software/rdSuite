**rdSkimmer 2.1.12 for macOS** (macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple). The current versions for other systems are 2.2.1 for Windows and 2.1.1 for Linux.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Fixed on the Mac**
- **The panadapter goes on with a FlexRadio.** Over the FlexRadio network connection, one lost packet or one jump of the radio's time stamp stopped the waterfall and Listen for about a quarter of a second. They now go on. One jump of the time stamp alone no longer interrupts the decoder either. After lost packets the decoder still waits about a quarter of a second for a clean stream.
- **A long status text no longer runs over the buttons** on the right in a narrow window. It ends with "…"; rest the mouse on it to read all of it.

**Clearer text**
- rdSkimmer is free, and there is nothing to pay. After 7 days it asks for a free code, which never expires. The button in the header now says "Free code" instead of "Register". How it works is unchanged.

**What we checked, and what we did not**
- Our tests passed, also with the program files and the decoder of the finished app. A simulated radio with one fault a second was part of them.
- This version was **not tested with a real radio**. If your panadapter still stops with a FlexRadio, please tell us.

This version has only these changes on top of 2.1.11. The new functions of 2.2 for Windows, such as RTTY and the colours in the waterfall, are not in it.

**Install:** close rdSkimmer, open `rdSkimmer-2.1.12-macOS-arm64.dmg` and drag rdSkimmer to Applications, replacing the older one. Your settings, log and registration stay.

**Without a window:** `rdskimmer-cli-2.1.12-macOS-arm64.tar.gz` is the command-line version (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
