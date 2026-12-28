**rdLog 3.0.20 for Windows** (x64, Windows 10 or 11) and **macOS** (Apple Silicon, macOS 14 or later). Linux stays at [3.0.6](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.6) until its packages are ready.

rdLog by OM0RX is a logbook for radio amateurs: logging, DX cluster, awards, contests, Wavelog sync, and radio, rotator and CW control. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

This release corrects Wavelog sync and ADIF import. It follows 3.0.18; 3.0.19 was not released.

> **Before your first Wavelog sync:** if you imported an ADIF file into rdLog, do not sync that logbook with this version, and leave automatic sync off. On the Mac, use [3.0.22](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.22), which asks first. On Windows, please wait for the next version. In one report the first sync added several hundred extra contacts to Wavelog. In our tests this happens when the file also holds contacts of another Wavelog station location, or when times or modes differ from those in Wavelog. Syncing into a new, empty rdLog logbook added and deleted nothing in Wavelog in our tests. Make a backup in both programs first.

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

- Checked on the Mac against a test Wavelog 3.2.6 with made-up contacts: first sync, second sync without duplicates, a new contact in each direction, and an edited comment. On Windows the sync was checked against a simulated Wavelog, and the import with the finished program's own import component.
- 3.0.20 passed our automatic tests on Windows and macOS.
- Nothing was changed in radio control, transmitting, CW or contests since 3.0.18. This version was not tested with a real radio, amplifier or rotator, so please check PTT and Stop on your station first.

**Install on Windows:** quit rdLog, then download one of the two installers below and run it. Your logbook, settings and registration stay as they are.
- `rdLog-3.0.20-windows-x86_64-current-user-setup.exe` installs for your Windows account only, in `%LOCALAPPDATA%\rdLog`. No administrator rights are needed. Choose this one if you are unsure.
- `rdLog-3.0.20-windows-x86_64-all-users-setup.exe` installs for everyone on the PC, in `%ProgramFiles%\rdLog`, and asks for administrator rights.

The installers are not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**. Microsoft Edge WebView2 is installed automatically if it is missing.

**Install on macOS:** quit rdLog, download `rdLog-3.0.20-macOS-arm64.dmg` below, open it and drag rdLog to Applications, replacing the older version. Your logbook, settings and registration stay as they are. The app is signed and notarized by Apple.

SHA-256:
- `rdLog-3.0.20-windows-x86_64-current-user-setup.exe`: `782d8ac46bf490e351054c61b5b360d6adf26e161b7abccd50c494f653eb20bd`
- `rdLog-3.0.20-windows-x86_64-all-users-setup.exe`: `00e8400feed71b2340a0c989fe855a75b891cd6f94f9398369eb725427bab708`
- `rdLog-3.0.20-macOS-arm64.dmg`: `033f338ee59037c908edb35512b07acf10e884754b38e82a69ee80ef6c4e924a`

The unchanged source archives of the bundled Hamlib helpers (`hamlib-4.7.2.tar.gz`, GPL/LGPL) and libusb (`libusb-1.0.30.tar.bz2`, LGPL) are attached to this release, as their licences require.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
