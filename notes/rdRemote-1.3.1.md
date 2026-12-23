**rdRemote 1.3.1 for Windows** (x64, Windows 10 or 11)

rdRemote is remote station software: a small gateway runs on the shack PC next to the radio, and operators open a web page on a desktop, tablet or phone for a live panadapter and waterfall, low-latency audio and full control. It works with FlexRadio and TCI radios (SunSDR2 DX with ExpertSDR3, Thetis). Part of rdSuite by Oliver OM0RX.

**Improved: Clean CW**

The first version, in 1.3.0, was not reliable on real signals. The part that recognises the Morse has been rewritten and checked against recordings of a busy 20 m band.
- **Contacts:** a weak station answering a strong one on the same frequency is keyed from its first dot. When the two are apart (up to about 90 Hz), Clean CW follows from one to the other; the first few dots can still be lost.
- **Neighbours:** it stays with the station tuned to your CW pitch, even with a louder one 200 Hz away.
- **Auto** switches much less between the clean tone and the live audio. After a station stops, the live audio returns after about 6 seconds.
- **Noise** that the receiver's AGC brings up in the pauses is less often taken for Morse, and *Always* copies weaker signals.
- The audio is about 0.12 s late while Clean CW is on (0.03 s in 1.3.0).

Clean CW is still **experimental**: very weak signals and several stations close together remain unreliable. Press M+B to compare it with the live audio at any time. It is off unless you turn it on (Audio card → **Clean CW**, or Alt+Shift+B). Reports with a frequency and time are welcome.

Nothing else has changed since 1.3.0; what was new there (Skim, DX spot filters, buy-once licence): https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdRemote-1.3.0

**Install or update:** download `rdRemote-1.3.1-windows-x64-setup.exe` below and run it; an installed older version is updated in place, and settings and data in `C:\ProgramData\rdRemote` are kept. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

**After updating:** check the admin dashboard, listen from a computer and a phone, and key once into a dummy load at low power.

SHA-256: `709501887a9f6fd681a7fecc4e8fa0d4eed0892bf08d636b9e3bd7db4ec50ec1`

User guide: https://rdsuite.om0rx.com/rdremote/guide · Support: oliver@om0rx.com · https://rdsuite.om0rx.com
