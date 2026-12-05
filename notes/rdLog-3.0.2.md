**rdLog 3.0.2 for Windows** (x64, Windows 10 or 11) **and macOS** (Apple Silicon, macOS 14 or later)

rdLog by OM0RX is a logbook for radio amateurs: logging, DX cluster, awards, contests, Wavelog sync, and radio, rotator and CW control. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Fixed in 3.0.2**
- FLEX split: opening or clicking the split TX slice in SmartSDR no longer moves the log to the TX frequency. The call field is no longer cleared, and the contact is logged on the receive (DX) frequency. A newly opened slice waits 1.5 seconds before it can become the receive slice.

**Install on Windows:** download one of the two installers below and run it.
- `rdLog-3.0.2-windows-x86_64-current-user-setup.exe` installs for your Windows account only, in `%LOCALAPPDATA%\rdLog`. No administrator rights are needed. Choose this one if you are unsure.
- `rdLog-3.0.2-windows-x86_64-all-users-setup.exe` installs for everyone on the PC, in `%ProgramFiles%\rdLog`, and asks for administrator rights.

The installer replaces an installed OM0RX-xLog: quit OM0RX-xLog first; the installer removes the old program and keeps your logbook, settings and passwords, which rdLog opens as they are. If OM0RX-xLog was installed for all users and you use the current-user installer, the old program cannot be removed automatically; the installer tells you, and you can remove OM0RX-xLog in Settings → Apps (your logbook is not affected). The installers are not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**. Microsoft Edge WebView2 is installed automatically if it is missing.

**Install on macOS:** download `rdLog-3.0.2-macOS-arm64.dmg` below, open it and drag rdLog to Applications, replacing the older version (or OM0RX-xLog.app, which you can then delete). Your logbook, settings and registration stay as they are.

SHA-256:
- `rdLog-3.0.2-windows-x86_64-current-user-setup.exe`: `132eb8a40816fc8cc485a9ec2ebdeb6cb3f732f19f8974420e40310af95fcfbf`
- `rdLog-3.0.2-windows-x86_64-all-users-setup.exe`: `adcabb900bf5e329ea01e88ffbd22dfbc5ed91aba85f802048332881889cbaff`
- `rdLog-3.0.2-macOS-arm64.dmg`: `e5d097c4075aab6cf01d3c8e59249f51a9e11b4ca0b92902ae95741fbf1dc127`

The unchanged source archives of the bundled Hamlib helpers (`hamlib-4.7.2.tar.gz`, GPL/LGPL) and libusb (`libusb-1.0.30.tar.bz2`, LGPL) are attached to this release, as their licences require.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com

