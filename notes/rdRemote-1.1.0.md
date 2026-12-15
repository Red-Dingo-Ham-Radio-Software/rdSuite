**rdRemote 1.1.0 for Windows** (x64, Windows 10 or 11)

rdRemote is remote station software: a small gateway runs on the shack PC next to the radio, and operators open a web page on a desktop, tablet or phone for a live panadapter and waterfall, low-latency audio and full control. It works with FlexRadio and TCI radios (SunSDR2 DX with ExpertSDR3, Thetis). Part of rdSuite by Oliver OM0RX.

**New: SuperFox**
- The FT8 decoder now also receives **SuperFox**, the DXpedition waveform of WSJT-X 2.7 (for example 5H1LM). In **Hound** mode its answers are worked like a classic Fox's: your R-report goes out, and the QSO is logged on its RR73. In plain FT8 a SuperFox is shown too (marked SF), and a click on its line switches Hound mode on.
- rdRemote only receives SuperFox; it never transmits it. The Fox's digital signature is not checked.
- SuperFox was designed by **Nico Palermo IV3NWV**, with **Joe Taylor K1JT** and **Steve Franke K9AN**. Its polar code tables are used with the kind written permission of Nico Palermo IV3NWV, for decoding only. Thank you, Nico!

**Improvements**
- Band buttons show the **whole band** on the panadapter. Display → Band buttons can show instead the part of the band for your mode (CW / SSB / digital), or keep the last position.
- A click on the waterfall near a band edge no longer re-centres the panadapter outside the band; tuning near the edge stops the view at the band edge.
- Op Desk's **SDR Radio** strip works on its own, without the remote-station window open: its own Take control, microphone, PTT, macros and audio. If the remote-station window is in a background tab (for example on a tablet), the strip takes over, so PTT is no longer refused.
- Control moves at once between two windows of the same member.

**Fixes**
- Op Desk: the QSO time stays automatic when typing crosses a click on a spot (a QSO could be logged with an old start time).
- Settings → Registration: buttons and the code box in the drawer's style.

**Licence:** a **14-day full trial**, then a **yearly registration code** (Settings → Registration). An existing registration carries over.

**Install or update:** download `rdRemote-1.1.0-windows-x64-setup.exe` below and run it; an installed 1.0.0 is updated in place, and settings and data in `C:\ProgramData\rdRemote` are kept. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

SHA-256: `e1e14f7034d4b98579d1c7d2b51fce6b787de7ea1efd4cef8b7b8a04d74fc4d9`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
