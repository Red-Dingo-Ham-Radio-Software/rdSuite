**rdRemote 1.4.1 for Windows** (x64, Windows 10 or 11)

rdRemote is remote station software: a small gateway runs on the shack PC next to the radio, and operators open a web page on a desktop, tablet or phone for a live panadapter and waterfall, low-latency audio and full control. It works with FlexRadio and TCI radios (SunSDR2 DX with ExpertSDR3, Thetis). Part of rdSuite by Oliver OM0RX.

This version follows 1.3.1; 1.4.0 was not published, and everything planned for it is included here.

**New: several radios, one click to switch**
- Save every radio of the station once in Settings → Radio → **Radios** (FlexRadio or TCI). Then switch with one button per radio in the rdRemote window on the station PC, or from the radio's green dot in the top bar of the page (admins).
- Each radio keeps its own address and, for TCI, its own power limits and calibration. One radio is in use at a time; everyone is disconnected for a few seconds during a switch, and it is refused while transmitting.
- **With rdAgent:** rdAgent has its own choice of radio. If rdAgent is on another radio, rdRemote now refuses to transmit on the FlexRadio and says why.
- Switching has been tested with simulated radios only so far. After the first switch, check the frequency and the power before you transmit.

**New: Waterfall rewind**
- The clock button above the spectrum (or Alt+Shift+G) looks back at the last 20 minutes of the panadapter, also from before you signed in. Audio, tuning and transmitting work as usual meanwhile; a click on an old signal tunes to it, and a red mark shows where the station transmitted.
- For signed-in members. It is on by default and uses about 8 MB of memory per panadapter; admins set the length (up to 60 minutes) or switch it off in Settings. The history is kept only in the gateway's memory.

**New: Special stations**
- One list of the POTA, SOTA, IOTA, WWFF, bunker, castle, lighthouse, contest and special-event stations on the air now, from the DX cluster and the official POTA, SOTA, WWFF and WWBOTA feeds.
- Filter by kind, band, mode and age, or show only what is not in your log. A click tunes the radio and hands the reference to the log. The list sits in its own card or floats on the spectrum.

**New: Support package**
- Settings → Diagnostics → **Create support package…** makes one zip for support. Passwords, tokens, IP addresses and e-mail addresses are taken out, and you can read every file before saving it. The gateway never sends it: you send it yourself to oliver@om0rx.com.

**Improved**
- **CW**: the text you send shows in the decoder's strip and no longer pushes the macros aside.
- The power window opens under its button in every layout.
- The installer now includes numpy, which TCI radios need for the fine panadapter and for split CW in stereo.

**Fixed**
- TCI radios: a second mode change within 2 seconds, for example after clicking a spot, no longer jumps back to the first.
- **Privacy:** the diagnostics download and the log contained the full address of the station's ntfy alerts. Without an access token, anyone who has that address can read the alerts. It is now hidden. Entries written by older versions are not cleaned, so if you use ntfy without a token and have shared a diagnostics file or log, choose a new ntfy topic.

Clean CW, rewritten in 1.3.1, is unchanged and still experimental.

**Install or update:** download `rdRemote-1.4.1-windows-x64-setup.exe` below and run it; an installed older version is updated in place, and settings and data in `C:\ProgramData\rdRemote` are kept. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

**After updating:** check the admin dashboard, listen from a computer and a phone, and key once into a dummy load at low power.

SHA-256: `4bd24b15111e1766fa00274df994bb5802bcdd92a14c4d72595997519c5507de`

User guide: https://rdsuite.om0rx.com/rdremote/guide · Support: oliver@om0rx.com · https://rdsuite.om0rx.com
