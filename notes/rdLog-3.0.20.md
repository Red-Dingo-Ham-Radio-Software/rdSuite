**rdLog 3.0.20 for macOS** (Apple Silicon, macOS 14 or later). For now this version is for the Mac only. Windows stays at [3.0.18](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.18) and Linux at [3.0.6](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.6) until their packages are ready.

rdLog by OM0RX is a logbook for radio amateurs: logging, DX cluster, awards, contests, Wavelog sync, and radio, rotator and CW control. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

This release corrects Wavelog sync and ADIF import. It follows 3.0.18; 3.0.19 was not released.

**Wavelog sync**

- The sync could stop with "could not be safely reconciled" when a name, place or comment in Wavelog had an accented letter followed by a space or a line break. Such contacts are now read correctly.
- Contacts without a mode in Wavelog no longer stop the sync. The mode stays empty and is not sent back as SSB.
- If the sync still finds a difference it cannot resolve, the message now says which check failed, with counts and field names only.

**ADIF import**

- Contacts with such names or places are now imported instead of skipped, also when the text ends in a line break and a stray `<`, as some Wavelog exports have.
- "Save skipped records as ADIF" now keeps accented letters. Before, `é` could be saved as `Ã©`.
- Where the lengths in a file can really be read in two ways, rdLog still does not guess: it lists those contacts as skipped.

**If contacts were skipped before:** import your original ADIF file again, not the saved file of skipped records. Contacts you already have are not added twice. Then start a sync.

**Good to know**

- Checked against a test Wavelog 3.2.6 with made-up contacts: first sync, second sync without duplicates, a new contact in each direction, and an edited comment.
- Nothing was changed in radio control, transmitting, CW or contests since 3.0.18. This version was not tested with a real radio, amplifier or rotator, so please check PTT and Stop on your station first.

**Install on macOS:** quit rdLog, download `rdLog-3.0.20-macOS-arm64.dmg` below, open it and drag rdLog to Applications, replacing the older version. Your logbook, settings and registration stay as they are. The app is signed and notarized by Apple.

SHA-256:
- `rdLog-3.0.20-macOS-arm64.dmg`: `033f338ee59037c908edb35512b07acf10e884754b38e82a69ee80ef6c4e924a`

The unchanged source archives of the bundled Hamlib helpers (`hamlib-4.7.2.tar.gz`, GPL/LGPL) and libusb (`libusb-1.0.30.tar.bz2`, LGPL) are attached to this release, as their licences require.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
