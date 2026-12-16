**rdLog 3.0.6 for Windows** (x64, Windows 10 or 11), **macOS** (Apple Silicon, macOS 14 or later) **and Linux** (x86-64, Ubuntu 24.04 or compatible).

rdLog by OM0RX is a logbook for radio amateurs: logging, DX cluster, awards, contests, Wavelog sync, and radio, rotator and CW control. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Fixed since 3.0.5**
- Station Monitor: Cancels that were not confirmed no longer fill the window with one row each. They are now one line, for example "31 Cancels were not confirmed. Check the radio, then dismiss.", with one Check cancel and one Dismiss for all of them. Neither sends anything to the radio.
- Wavelog sync: on a slow or busy internet line, one page of the log that timed out made the whole sync fail. A read that stalls is now asked again up to three times (after 2, 5 and 15 seconds). Changes sent to Wavelog are never repeated.

**Added since 3.0.4**
- CQ Heard: an optional panel that lists the stations rdSkimmer hears calling CQ on your own receiver. Each shows its signal, speed and age, and what your log says: ATNO, New band, New mode, New call, Worked today or In log. Add it to the Operator Desk in Settings > Workspace, or open it in its own window from the Window menu. It never tunes, keys or logs.
- Contesting: a CQ heard tab in the productivity desk. It marks multipliers and hides dupes; you can choose to show the dupes.

**Since 3.0.2** (the last Windows version): POTA Sync, WAB and DOK checker fixes, a daily check for a new rdLog version (Settings > Privacy & updates), registration links that open rdLog with the code filled in, and Microsoft Store support on Windows. See the rdLog 3.0.5 release for details.

**Install on Windows:** download one of the two installers below and run it.
- `rdLog-3.0.6-windows-x86_64-current-user-setup.exe` installs for your Windows account only, in `%LOCALAPPDATA%\rdLog`. No administrator rights are needed. Choose this one if you are unsure.
- `rdLog-3.0.6-windows-x86_64-all-users-setup.exe` installs for everyone on the PC, in `%ProgramFiles%\rdLog`, and asks for administrator rights.

The installer replaces an installed OM0RX-xLog: quit OM0RX-xLog first; the installer removes the old program and keeps your logbook, settings and passwords, which rdLog opens as they are. If OM0RX-xLog was installed for all users and you use the current-user installer, the old program cannot be removed automatically; the installer tells you, and you can remove OM0RX-xLog in Settings → Apps (your logbook is not affected). The installers are not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**. Microsoft Edge WebView2 is installed automatically if it is missing.

**Install on macOS:** download `rdLog-3.0.6-macOS-arm64.dmg` below, open it and drag rdLog to Applications, replacing the older version. Your logbook, settings and registration stay as they are.

**Install on Linux:** on Ubuntu 24.04 (or a compatible distribution) download `rdLog-3.0.6-Linux-x64.deb` and install it with `sudo apt install ./rdLog-3.0.6-Linux-x64.deb`; apt installs the system libraries it needs. Start **rdLog** from the applications menu or run `rdlog`. To run rdLog without installing it, unpack `rdLog-3.0.6-Linux-x64.tar.gz` anywhere and start `om0rx-xlog-prototype-linux-amd64/bin/xlog-prototype`.

SHA-256:
- `rdLog-3.0.6-windows-x86_64-current-user-setup.exe`: `9912f2d59173f091a4d11d63fdeab6e46bbc2c65a2cab5361db7b15b6c74daac`
- `rdLog-3.0.6-windows-x86_64-all-users-setup.exe`: `abce629970b24d0bb2550dde025787c81d9a840e055fdc65c838d80bfc27ccf8`
- `rdLog-3.0.6-macOS-arm64.dmg`: `65354c1df3293a3d103946b69cd1a63cfb8bd0e48afd3cfe76dec2d3d4c1d1be`
- `rdLog-3.0.6-Linux-x64.deb`: `dcb0d9538492ea2bf228978d69b9d394efffbadf0157270774b80c1f78db7e84`
- `rdLog-3.0.6-Linux-x64.tar.gz`: `4c41e665b9cdb2de285974647aef6a6139e251a0748e2ddf571c787b56729c0d`

The unchanged source archives of the bundled Hamlib helpers (`hamlib-4.7.2.tar.gz`, GPL/LGPL) and libusb (`libusb-1.0.30.tar.bz2`, LGPL) are attached to this release, as their licences require.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
