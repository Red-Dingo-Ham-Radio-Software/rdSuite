**rdSkimmer 2.1.5 for Windows** (Windows 10 or later, x64) **and macOS** (macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple). The current version for Linux is 2.1.1.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**New in 2.1.5**
- **FlexRadio Aurora (AU-510, AU-520):** *Find radios* lists these radios and rdSkimmer connects to them. Before, only models whose name starts with "FLEX-" were accepted. We checked this with a stand-in radio, not yet with a real Aurora. If you have one, please tell us how it works.
- **Mac: Start works again.** Receiving stopped at every start with *Another skimmer is already receiving*, also when no other skimmer was running. A second rdSkimmer on the same Mac is still refused. We checked this with the finished program, but without a radio. Please tell us how it works with yours, also when all is well: your radio model and the text of the status line help most.

On Windows nothing else changes. If you have another radio, 2.1.4 works the same.

**Also new on the Mac since 2.1.1**
- **RBN stations on the band map and in their own list.** Turn on the **RBN** button over the band map: every CW station the Reverse Beacon Network hears on the band appears with its call and continent. *Heard here* shows only those your own receiver can hear too.
- **SunSDR and ExpertSDR over TCI decode.** Their signals reached the decoder far too weak, so rdSkimmer showed them but gave no text.
- **The CW part of the band is skimmed wherever you listen** with a TCI radio, for example while you are on SSB in the same band. When the radio cannot send that part of the band, the status line says so.
- **A changed radio is used as soon as you save the settings.** No Stop and Start, and no restart of rdSkimmer.
- **Clearer TCI receiver number:** 0 is the first receiver. If you set one the radio does not have, rdSkimmer tells you which ones it has.
- **Less CPU for the decoder:** about a quarter less in our test on a noisy 80 m band.
- For rdLog's CQ panel, the decoded text also says when each call was first heard and how often it was copied.

**Install on Windows:** download `rdSkimmer-2.1.5-setup.exe` below and run it. No administrator rights are needed. It updates rdSkimmer 2.0 and 2.1 and keeps your settings, log and registration.

**Install on macOS:** close rdSkimmer, open `rdSkimmer-2.1.5-macOS-arm64.dmg` and drag rdSkimmer to Applications, replacing the older one. Your settings, log and registration stay. Listen and radios on USB need microphone access for the radio's sound card: allow it when asked.

**Without a window on the Mac:** `rdskimmer-cli-2.1.5-macOS-arm64.tar.gz` is the command-line version (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
