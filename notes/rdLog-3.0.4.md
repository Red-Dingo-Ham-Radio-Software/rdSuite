**rdLog 3.0.4 for macOS** (Apple Silicon, macOS 14 or later) **and Linux** (x86-64, Ubuntu 24.04 or compatible). The Windows installers follow; until then rdLog 3.0.2 remains the Windows version.

rdLog by OM0RX is a logbook for radio amateurs: logging, DX cluster, awards, contests, Wavelog sync, and radio, rotator and CW control. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Fixed since 3.0.2**
- Tools (POTA Sync, WAB and DOK checkers): a chosen Accept, Reject or Keep all parks button now shows as chosen. Before, a click showed no change and a second click undid it.
- Tools: Apply during a Wavelog synchronization writes as soon as the synchronization ends, even when the tool window is behind another app.

**Added since 3.0.2**
- Settings > Privacy & updates: a daily check for a new rdLog version (on by default; nothing is downloaded) and a switch for the anonymous install count.
- Registration: the link in the rdSuite registration e-mail opens rdLog with the code filled in, and a requested code is fetched online when it is ready.
- Windows: rdLog can be offered in the Microsoft Store. The Store version updates through the Store.

**Install on macOS:** download `rdLog-3.0.4-macOS-arm64.dmg` below, open it and drag rdLog to Applications, replacing the older version. Your logbook, settings and registration stay as they are.

**Install on Linux:** on Ubuntu 24.04 (or a compatible distribution) download `rdLog-3.0.4-Linux-x64.deb` and install it with `sudo apt install ./rdLog-3.0.4-Linux-x64.deb`; apt installs the system libraries it needs. Start **rdLog** from the applications menu or run `rdlog`. To run rdLog without installing it, unpack `rdLog-3.0.4-Linux-x64.tar.gz` anywhere and start `om0rx-xlog-prototype-linux-amd64/bin/xlog-prototype`.

SHA-256:
- `rdLog-3.0.4-macOS-arm64.dmg`: `b8173a8cfc0a0aa69e5dfd4007f39c9ab2bbc19e1596d1d026dff24a6996a9d9`
- `rdLog-3.0.4-Linux-x64.deb`: `10c464daf14fe8005b5c97319e4c760eea93d6e11b1dca866e4e6b20b5a0b651`
- `rdLog-3.0.4-Linux-x64.tar.gz`: `b5ccf06956f157d33e459bbfed17bddf033dd6ff037230535927558833e1910d`

The unchanged source archives of the bundled Hamlib helpers (`hamlib-4.7.2.tar.gz`, GPL/LGPL) and libusb (`libusb-1.0.30.tar.bz2`, LGPL) are attached to this release, as their licences require.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
