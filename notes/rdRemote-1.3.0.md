**rdRemote 1.3.0 for Windows** (x64, Windows 10 or 11)

rdRemote is remote station software: a small gateway runs on the shack PC next to the radio, and operators open a web page on a desktop, tablet or phone for a live panadapter and waterfall, low-latency audio and full control. It works with FlexRadio and TCI radios (SunSDR2 DX with ExpertSDR3, Thetis). Part of rdSuite by Oliver OM0RX.

**New: Clean CW (experimental)**
- Plays received Morse as a clean tone without the noise, keyed with the other station's own timing. Each listener switches it on for themselves: Audio card → **Clean CW**, or Alt+Shift+B. It is off until you turn it on.
- **Auto** (the default once it is on) plays the clean tone while the signal is good enough and sounds like Morse, and the live audio otherwise. **Always** plays only the clean tone. Pitch, threshold and a live-audio mix are adjustable.
- It works best on one clear signal. On very weak signals Auto stays on live audio; when two equally strong stations are close together, switch it off. Decoders, replay and the station's recordings keep the original audio.
- **Experimental in this version:** on real signals it can miss or add dots and dashes, above all when a weaker station answers a strong one, and Auto can switch often between the clean tone and the live audio. Do not rely on it for copying; an improved version is in work. It is off unless you turn it on.

**New: Skim**
- **◎ Skim** on the CW strip decodes the CW part of the panadapter for 2 or 5 minutes, or until stopped, and shows the callsigns in pink on the panadapter and in the spot list. It needs no DX cluster and no running rdSkimmer; the decoder comes with the installer.
- One run serves the whole station. Signed-in members can start and stop it, guests cannot. Tried on a SunSDR2 DX; on a FlexRadio it has been tested against the simulator only so far.

**Improved**
- **DX spots**: filter by band and mode, with one click for HF only.
- **CW free text**: the window now also shows what the other station sends, the CW speed and, on TCI radios, the monitor.

**Fixed**
- TCI radios: an old transmit frequency reported by ExpertSDR3 no longer blocks transmitting as "out of band". The band limits themselves are unchanged.

**Licence: buy once instead of a yearly subscription**
- A licence is for the station's callsign and never expires. It includes a year of **updates**; every version released until then keeps working for ever. A newer version asks for an update renewal.
- The full trial is now **30 days** (it was 14). A trial that is already running gets the longer time.
- One licence runs on up to **3 computers**; Settings → Registration → *Release this computer* frees a place.
- Existing yearly codes keep working in 1.3.0: their end date becomes the date until which updates are included.

**Install or update:** download `rdRemote-1.3.0-windows-x64-setup.exe` below and run it; an installed older version is updated in place, and settings and data in `C:\ProgramData\rdRemote` are kept. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

**After updating:** check the admin dashboard, listen from a computer and a phone, and key once into a dummy load at low power.

SHA-256: `919a804e301139463bb22d5f06c6d462461ef4462c59b79c9f248a1e03366148`

User guide: https://rdsuite.om0rx.com/rdremote/guide · Support: oliver@om0rx.com · https://rdsuite.om0rx.com
