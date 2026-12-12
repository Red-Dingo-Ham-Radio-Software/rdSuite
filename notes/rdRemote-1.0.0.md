**rdRemote 1.0.0 for Windows** (x64, Windows 10 or 11)

rdRemote (formerly Red Dingo Remote) is remote station software. A small gateway runs on the shack PC next to the radio, and operators open a web page on a desktop, tablet or phone to get a live panadapter and waterfall, low-latency audio and full control. Nothing is installed on their side. It works with FlexRadio (tested with the FLEX-8400) and TCI radios (SunSDR2 DX with ExpertSDR3, Thetis). It was made for the Red Dingo Radio Club and is part of rdSuite, ham radio software developed by Oliver OM0RX.

**Highlights**
- Receiver in the browser: up to four slices with split, every mode and filter, the radio's DSP, notch filters (the radio's and your own), browser noise reduction, CW decoder, replay and recording.
- Phone, Tablet and Full interfaces, installable as an app; fast to load on mobile data.
- Transmit with strict safety rules (off until an admin enables it): CW macros and free text, your own WinKeyer, voice/MOX, FT8/FT4, WSPR.
- Made for clubs: roles, control queue and handover, a second operator seat, bookings with push alerts, chat, memories.
- Operating tools: Op Desk window, a logbook for every member (or their own Wavelog), DX spots with call and DXCC status, DXpeditions, propagation, antenna rotor, shortwave listening.
- Two-step sign-in, Let's Encrypt certificates, CAT bridge for WSJT-X / N1MM / Log4OM / fldigi, admin dashboard.

**Licence:** rdRemote runs **14 days as a full trial**. After that the station needs a **yearly registration code**: in the browser, sign in as admin and open Settings → Registration, ask for a code there (it comes by e-mail from rdsuite.om0rx.com) and paste it in. Without a code, members cannot start new sessions; admins can always sign in, and nothing already running is stopped. The station is licensed, not each member.

**Install:** download `rdRemote-1.0.0-windows-x64-setup.exe` below and run it (it asks for administrator permission once). Choose whether to add a desktop shortcut, a Windows Firewall rule for the gateway, and to open the launcher when you sign in. The launcher starts the gateway and shows the first admin password; then choose **Open in browser**. Settings and data are kept in `C:\ProgramData\rdRemote` and survive updates and uninstalling.

The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

SHA-256: `f54f95b0a114a36103223a346604e6e33fd9b4401be1e8488dda4ff7ef17ce29`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
