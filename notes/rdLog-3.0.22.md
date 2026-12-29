**rdLog 3.0.22 for Windows** (x64, Windows 10 or 11), **macOS** (Apple Silicon, macOS 14 or later) and **Linux** (x86-64, Ubuntu 24.04 or compatible).

rdLog by OM0RX is a logbook for radio amateurs: logging, DX cluster, awards, contests, Wavelog sync, and radio, rotator and CW control. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

This release makes the first Wavelog sync safe for a logbook filled from an ADIF file. It follows 3.0.20; 3.0.21 was not released.

> **Before your first Wavelog sync:** make a backup in both programs, and read the question in Settings → Sync before you choose Send or Delete.

**What went wrong before**

rdLog syncs with one Wavelog station location. If the ADIF file also held contacts of your other locations, rdLog 3.0.20 and earlier added those to that one location a second time, up to 500 in each sync.

**Wavelog sync now asks first**

- Before the first sync of a logbook sends anything, and whenever more than 20 new contacts would be sent, rdLog shows how many, with a few examples, and waits for your answer. Automatic sync waits too.
- rdLog looks for each new contact in all your station locations (same call and band, within 90 seconds). What Wavelog seems to have already is listed separately and never sent without your answer.
- It also asks before it deletes more than 20 contacts, in Wavelog or in rdLog. Before, it could delete up to 2% of the logbook in rdLog without asking.
- **Keep only here** leaves contacts in rdLog and does not send them. You can ask for the question again later.
- ADIF files whose times have no seconds: the first sync recognises the contacts Wavelog already has instead of adding them again.

The question is in **Settings → Sync**, under **Waiting for your answer**. There is no message outside Settings yet: if a sync sends nothing, look there.

**If an earlier version added contacts twice**

1. Make a backup in both programs. In Wavelog, delete the second copies from the station location that rdLog syncs with.
2. Install 3.0.22, open Settings → Sync and start a sync. Nothing is sent or deleted yet.
3. At "Wavelog no longer has … contacts that are here", choose **Keep only here**. Do not choose Delete: rdLog has each contact only once, so that would remove its only copy.
4. At "… contacts seem to be in Wavelog already", choose **Keep only here** too.
5. Sync again: nothing is sent, and every contact is still in rdLog.

rdLog does not remove second copies in Wavelog by itself. It syncs with one station location; contacts of the others stay in rdLog and are not kept in step with Wavelog.

**Good to know**

- Checked with the sync code of this version against a test Wavelog 3.2.6 with made-up contacts, among them 7,060 contacts in two station locations: 3.0.20 added 500, 3.0.22 none. The steps above were checked in the same way. Both checks were made on macOS and on Windows; for Linux see below.
- **Not tested yet:** a sync started from the finished app itself with a real Wavelog. The finished app was checked on Windows and the Mac for starting, importing and opening a logbook of 3.0.20. On Windows the installers themselves were not run.
- Nothing was changed in radio control, transmitting, CW, the cluster or contests. This version was not tested with a real radio, amplifier or rotator, so please check PTT and Stop on your station first.

**On Linux**

- This is the first Linux version since 3.0.6, so it also has what came with 3.0.18 and 3.0.20 for the logbook, sync, ADIF import, cluster and contests.
- rdLog on Linux controls a radio and a rotator through Hamlib and sends CW through a WinKeyer. It has no direct FlexRadio, TCI or rdAgent connection, no WSJT-X, rdNexus or fldigi connection, no FTP backup, no desk PTT or voice memories in normal logging, and no receive or contest audio recording. That was the same in 3.0.6.
- The Linux packages are built from commit `ff999eab1953a5756660555f23f76004471b1870`. It is the source of the Windows and Mac version (`f3d2d874`) with corrected import lines in two files, without which it does not compile on Linux. Nothing else differs.
- Tested on Ubuntu 24.04 (x86-64): installing, starting on X11 and Wayland, the archive without installing, and uninstalling, which keeps the logbook. A logbook of 3.0.6 with 7,060 made-up contacts opened with every contact and field the same, after an automatic backup. With two station locations in a test Wavelog 3.2.6, 3.0.6 sent 500 copies; 3.0.22 sent and deleted nothing, asked first, and after **Keep only here** three more syncs sent and deleted nothing.
- **Known problem on Linux, also in 3.0.6:** the quick search finds callsigns only, not names, comments or references. It is corrected in [3.0.23](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.23).
- Not tested on Linux: answering the sync question with the mouse, a real radio, rotator or keyer (the bundled Hamlib was tried only with its simulated radio, outside rdLog), Wavelog Online, and other distributions.

**Install on Windows:** quit rdLog, then download one of the two installers below and run it. Your logbook, settings and registration stay as they are.
- `rdLog-3.0.22-windows-x86_64-current-user-setup.exe` installs for your Windows account only, in `%LOCALAPPDATA%\rdLog`. No administrator rights are needed. Choose this one if you are unsure.
- `rdLog-3.0.22-windows-x86_64-all-users-setup.exe` installs for everyone on the PC, in `%ProgramFiles%\rdLog`, and asks for administrator rights.

The installers are not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**. Microsoft Edge WebView2 is installed automatically if it is missing.

**Install on macOS:** quit rdLog, download `rdLog-3.0.22-macOS-arm64.dmg` below, open it and drag rdLog to Applications, replacing the older version. Your logbook, settings and registration stay as they are. The app is signed and notarized by Apple.

**Install on Linux:** quit rdLog, download `rdLog-3.0.22-Linux-x64.deb` and install it with `sudo apt install ./rdLog-3.0.22-Linux-x64.deb`; apt installs the system libraries it needs. Your logbook, settings and registration stay as they are. Start **rdLog** from the applications menu or run `rdlog`. To run rdLog without installing it, unpack `rdLog-3.0.22-Linux-x64.tar.gz` anywhere and start `om0rx-xlog-prototype-linux-amd64/bin/xlog-prototype`. The Linux files are not signed: compare their SHA-256 with the list below.

SHA-256:
- `rdLog-3.0.22-windows-x86_64-current-user-setup.exe`: `e7122387ebff272c59fa09008964ad6276f05e6c4f5c69b5f7fe5f2348900e09`
- `rdLog-3.0.22-windows-x86_64-all-users-setup.exe`: `251d0b8aa7ffd6967f74ab50c727fe6ad3aceacacc52c523936db6e6327a7f74`
- `rdLog-3.0.22-macOS-arm64.dmg`: `4289a893774d5bf95341dd553f92bde6291d83317301aa57cb182f68690ca86e`
- `rdLog-3.0.22-Linux-x64.deb`: `2945780b73430c49a240268d53efa51c5cff2b5bbd7517c4a9acfaaffc19bcec`
- `rdLog-3.0.22-Linux-x64.tar.gz`: `3e1095be709678a11f0c3afc620c5c66a43d5802d4d6efb8270ae2ab2f37cb7a`

The unchanged source archives of the bundled Hamlib helpers (`hamlib-4.7.2.tar.gz`, GPL/LGPL) and libusb (`libusb-1.0.30.tar.bz2`, LGPL) are attached to this release, as their licences require.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
