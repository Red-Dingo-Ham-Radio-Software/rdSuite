**rdLog 3.0.1 for Windows** (x64, Windows 10 or 11) **and macOS** (Apple Silicon, macOS 14 or later)

rdLog by OM0RX is a logbook for radio amateurs: logging, DX cluster, awards, contests, Wavelog sync, and radio, rotator and CW control. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Changed in 3.0.1**
- N1MM UDP messages (contacts, radio and score) now name the program **rdLog** instead of xLog / OM0RX-xLog. If no N1MM station name is set, the default station name is now RDLOG instead of XLOG.

**Install on Windows:** download one of the two installers below and run it.
- `rdLog-3.0.1-windows-x86_64-current-user-setup.exe` installs for your Windows account only, in `%LOCALAPPDATA%\rdLog`. No administrator rights are needed. Choose this one if you are unsure.
- `rdLog-3.0.1-windows-x86_64-all-users-setup.exe` installs for everyone on the PC, in `%ProgramFiles%\rdLog`, and asks for administrator rights.

The installer replaces an installed OM0RX-xLog: quit OM0RX-xLog first; the installer removes the old program and keeps your logbook, settings and passwords, which rdLog opens as they are. If OM0RX-xLog was installed for all users and you use the current-user installer, the old program cannot be removed automatically; the installer tells you, and you can remove OM0RX-xLog in Settings → Apps (your logbook is not affected). The installers are not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**. Microsoft Edge WebView2 is installed automatically if it is missing.

**Install on macOS:** download `rdLog-3.0.1-macOS-arm64.dmg` below, open it and drag rdLog to Applications, replacing the older version (or OM0RX-xLog.app, which you can then delete). Your logbook, settings and registration stay as they are.

SHA-256:
- `rdLog-3.0.1-windows-x86_64-current-user-setup.exe`: `3979e01526b1c3bf85fa587a5599738540e965028bd130e1f4b1a6327e4dfdcf`
- `rdLog-3.0.1-windows-x86_64-all-users-setup.exe`: `a4c01bf451bc31d266fdaab1a46eb8c6719d9f3ed816fb6e7cfeaba2fbe6cf9a`
- `rdLog-3.0.1-macOS-arm64.dmg`: `330f7dd3d05e03001c5424edd64e122d2d60aeaad696ef48e1093ccaae452dd8`

The unchanged source archives of the bundled Hamlib helpers (`hamlib-4.7.2.tar.gz`, GPL/LGPL) and libusb (`libusb-1.0.30.tar.bz2`, LGPL) are attached to this release, as their licences require.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
