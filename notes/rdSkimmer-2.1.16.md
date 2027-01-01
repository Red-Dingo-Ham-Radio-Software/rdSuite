**rdSkimmer 2.1.16 for macOS** (macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple). The current versions for other systems are 2.2.1 for Windows and 2.1.1 for Linux.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Keeps decoding on a busy Mac**
- When other programs kept the Mac busy, the decoder could stop and start again, sometimes several times in a minute. rdSkimmer now waits up to two seconds for it; 2.1.15 gave up after 0.2 seconds. A pause can still cost a few letters.

**AetherSDR: spots come back after a restart**
- When the decoder restarted or the connection broke, rdSkimmer's spots went from AetherSDR and came back only when each station was spotted again, often minutes later. Stations still in rdSkimmer's list now come back within seconds.
- If the connection broke just as a station moved, its old spot could stay in AetherSDR. It is now removed at the next connection.

**What we checked, and what we did not**
- Our tests passed with a simulated AetherSDR and with short pauses of the decoder. The same tests show the restarts and the missing spots with 2.1.15.
- **Not tested:** AetherSDR itself, and any real radio with this version.
- **Known limits:** a station can still stand in AetherSDR twice for a few seconds when AetherSDR gets the spots both over TCI and through SpotHub, Cluster. It can stay there twice when a second rdSkimmer sends spots to the same AetherSDR, or when rdSkimmer also passes on the spots of a remote cluster (off by default) and another spotter reports it more than 100 Hz away.

This version has only these changes on top of 2.1.15. The new functions of 2.2 for Windows, such as RTTY and the colours in the waterfall, are not in it.

**Install:** close rdSkimmer, open `rdSkimmer-2.1.16-macOS-arm64.dmg` and drag rdSkimmer to Applications, replacing the older one. Your settings, log and registration stay.

**Without a window:** `rdskimmer-cli-2.1.16-macOS-arm64.tar.gz` is the command-line version (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
