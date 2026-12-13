**rdLog 3.0.5 for macOS** (Apple Silicon, macOS 14 or later) **and Linux** (x86-64, Ubuntu 24.04 or compatible). The Windows installers follow; until then rdLog 3.0.2 remains the Windows version.

rdLog by OM0RX is a logbook for radio amateurs: logging, DX cluster, awards, contests, Wavelog sync, and radio, rotator and CW control. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Added since 3.0.4**
- CQ Heard: an optional panel that lists the stations rdSkimmer hears calling CQ on your own receiver. Each shows its signal, speed and age, and what your log says: ATNO, New band, New mode, New call, Worked today or In log. The most needed come first, then the strongest. Add it to the Operator Desk in Settings > Workspace, or open it in its own window from the Window menu. Click a call to put it in the call field. It never tunes, keys or logs.
- CQ Heard options: how long a station stays listed, CQ only, this band only, needed only, minimum signal, number of rows, whether "worked today" starts at 00:00 UTC or local midnight, and an optional beep for the statuses you choose.
- Contesting: a CQ heard tab in the productivity desk. It marks multipliers and hides dupes; you can choose to show the dupes.

**Fixed since 3.0.2**
- Tools (POTA Sync, WAB and DOK checkers): a chosen Accept, Reject or Keep all parks button now shows as chosen. Before, a click showed no change and a second click undid it.
- Tools: Apply during a Wavelog synchronization writes as soon as the synchronization ends, even when the tool window is behind another app.

**Added since 3.0.2**
- Settings > Privacy & updates: a daily check for a new rdLog version (on by default; nothing is downloaded) and a switch for the anonymous install count.
- Registration: the link in the rdSuite registration e-mail opens rdLog with the code filled in, and a requested code is fetched online when it is ready.
- Windows: rdLog can be offered in the Microsoft Store. The Store version updates through the Store.

**Install on macOS:** download `rdLog-3.0.5-macOS-arm64.dmg` below, open it and drag rdLog to Applications, replacing the older version. Your logbook, settings and registration stay as they are.

**Install on Linux:** on Ubuntu 24.04 (or a compatible distribution) download `rdLog-3.0.5-Linux-x64.deb` and install it with `sudo apt install ./rdLog-3.0.5-Linux-x64.deb`; apt installs the system libraries it needs. Start **rdLog** from the applications menu or run `rdlog`. To run rdLog without installing it, unpack `rdLog-3.0.5-Linux-x64.tar.gz` anywhere and start `om0rx-xlog-prototype-linux-amd64/bin/xlog-prototype`.

SHA-256:
- `rdLog-3.0.5-macOS-arm64.dmg`: `2350c9b42311db2d7ebb48a7aab1908a113fd6c4f662e7ca231a3bae31d90642`
- `rdLog-3.0.5-Linux-x64.deb`: `08c81b50eb5070a9ed00c98d492b04cbbba4129bf7c09f9c54da6eeae03e86ee`
- `rdLog-3.0.5-Linux-x64.tar.gz`: `7c534cc1e282a592b6da043151624690d822c0304ea6b94147d3d38e51402584`

The unchanged source archives of the bundled Hamlib helpers (`hamlib-4.7.2.tar.gz`, GPL/LGPL) and libusb (`libusb-1.0.30.tar.bz2`, LGPL) are attached to this release, as their licences require.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
