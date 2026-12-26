**rdRemote 1.5.1 for Windows** (x64, Windows 10 or 11)

rdRemote is remote station software: a small gateway runs on the shack PC next to the radio, and operators open a web page on a desktop, tablet or phone for a live panadapter and waterfall, low-latency audio and full control. It works with FlexRadio and TCI radios (SunSDR2 DX with ExpertSDR3, Thetis). Part of rdSuite by Oliver OM0RX.

This version follows 1.4.1; 1.5.0 was not published, and everything planned for it is included here. It also contains the result of a review of the whole program: more than a hundred fixes, and less work for the processor of the station PC and of your browser.

**New: Does it hear me?**
- In **Am I getting out? → Hear me there**: choose up to 5 KiwiSDR receivers, wait for "Transmit now" and transmit as usual. Each receiver then shows how much the level rose there: heard, not sure or not heard. The check never keys the radio by itself.

**New: Receive profiles**
- **Profiles**, next to M1–M6, saves AGC, noise reduction, noise blanker, notch, squelch and filter under a name and applies them with one click. They follow you to every device.

**New: Automatic squelch**
- In **My audio**, in every mode: silence while there is only noise. It follows the noise by itself and works only for you, not for the other listeners.

**New: Voice check, de-esser and microphone noise reduction**
- **Test my audio** now gives a short report about your voice with advice: loudness, room noise, sharp S sounds, lows and highs. It never transmits and changes nothing by itself. The de-esser and the noise reduction are off until you switch them on.

**New for FT8**
- A warning when the station PC's clock seems to be a second or more off.
- A map of locator squares.
- "Other bands" shows what the FT8 skimmer hears on another band while you decode.

**New: Rotor survey and beacon monitor**
- One turn of the beam draws noise and activity in every direction. This turns the antenna, so it is off until an admin sets the rotor's end stop and allows it; Stop is always on the screen.
- The beacon monitor measures the NCDXF beacons while the station is idle.

**New: rdRemote Connect**
- Settings → Network / TLS: the station on the internet with one button through Tailscale, without port forwarding or a domain of your own. The mode for everybody on the internet uses Tailscale Funnel, which Tailscale still calls beta, and we have not tested it over the real internet yet.

**Improved: transmitting**
- PTT off, STOP and CW stop no longer wait behind a slower command, and nothing that was still being prepared keys the radio after them.
- **Automatic antenna tuner:** when a KAT500 on rdAgent retunes by itself during a transmission, the transmission goes on. Before, it ended in an emergency stop.
- After an emergency stop, MOX works again at once. A footswitch or controller that is unplugged while pressed lets go of the transmitter.
- The time limit for a transmission now also covers an over that got stuck while starting or ending.
- CW: a STOP also stops text that was still on its way to the radio, and real-time CW asks the station again after a band change.

**Improved: SunSDR and other TCI radios**
- Steadier transmit audio, with the last words of an over played to the end.
- The panadapter runs at the frame rate you asked for, and a slow connection no longer collects seconds of old audio.

**Improved: speed**
- Noise reduction, notches and Clean CW run beside the page instead of in it, so the spectrum and the microphone are not held up.
- Logging a QSO, large logs, imports, uploads and downloads no longer interrupt the audio.
- The panadapter, the DX cluster and Op Desk need clearly less processor time.

**Fixed**
- A large ADIF import could be cut off and was still reported as complete. If you imported a large file with an older version, compare the number of QSOs and import it again if some are missing.
- Long voice recordings, camera pictures and sensor pages were cut off in the same way.
- A damaged or locked logbook file is never taken for an empty log.
- The uploads to LoTW, Club Log, eQSL, QRZ.com and Wavelog keep working after an unexpected error, and an edit during an upload is no longer lost.
- The DX spot table and the transmit log now have an upper size.

**Install or update:** download `rdRemote-1.5.1-windows-x64-setup.exe` below and run it; an installed older version is updated in place, and settings and data in `C:\ProgramData\rdRemote` are kept. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

**After updating:** check the admin dashboard, listen from a computer and a phone, and key once into a dummy load at low power.

SHA-256: `c0c12a2c3a0de47d6c9bde12bba48a535491f78faa7d6cb55c7fc9790aa6d15b`

User guide: https://rdsuite.om0rx.com/rdremote/guide · Support: oliver@om0rx.com · https://rdsuite.om0rx.com
