**rdRemote 1.6.0 for Windows** (x64, Windows 10 or 11)

rdRemote is remote station software: a small gateway runs on the shack PC next to the radio, and operators open a web page on a desktop, tablet or phone for a live panadapter and waterfall, low-latency audio and full control. It works with FlexRadio and TCI radios (SunSDR2 DX with ExpertSDR3, Thetis). Part of rdSuite by Oliver OM0RX.

This version follows 1.5.1; 1.5.2 was not published, and everything planned for it is included here.

**New: more room, especially on a tablet**
- Move the line between the panadapter and the waterfall: drag the small grip under the panadapter, or the frequency scale, up or down. A double tap resets it. Each device keeps its own position, separately for upright and sideways.
- Full interface with the eSDR controls: the filters, AGC and RF gain share the row with the zoom buttons, which frees two rows. The macro strip closes up to stay on one line.

**New: a less hollow tablet microphone**
- The transmit equaliser has a **Room echo** slider that turns down the sound of the room behind your voice, and a preset **Tablet, less hollow** that uses it. Both are off until you choose them. Record and compare in **Test my audio & EQ**, which does not transmit.

**Improved: a keyboard attached to a tablet**
- After the first key you type, rdRemote's on-screen keyboard stays away on that device, also after a reload. The ⌨ button in the corner brings it back.

**New: choose the sound output** (Chrome and Edge)
- **My audio → Sound output** plays the radio in your headset while everything else on the computer stays on the speakers. Sidetones, audio cues and your transmit monitor follow it. When the device is unplugged, the sound goes on at the computer's default output, and returns when it is back.

**New: Audio analyser**
- **My audio → 📊 Analyser** measures a received station, what you hear, or your own microphone as it is sent: spectrum, level, peaks, loudness, distance to the noise, width, lows and highs, and the distortion of a steady tone. Hold up to four measurements to compare two microphones or two stations, and copy the figures as text. It changes nothing, and opening the microphone in it does not transmit.

**New for SSTV**
- Six more modes to receive and send: PD 290, Wraase SC2-120 and SC2-180, Pasokon P3, P5 and P7. A mode can be sent when the picture fits the longest transmission your station allows (120 seconds unless an admin changed it).
- Templates for CQ, Reply and 73 with the calls, locator and report. A reply can show the last picture you received in the corner.

**New: write on the waterfall**
- In the SSTV tab: draws your call, or up to 12 characters, as letters that other stations read on their waterfall. In USB, LSB, DIGU and DIGL. It does not replace your station identification.

**New: compressed receive audio for SunSDR and other TCI radios**
- The installer now brings the Opus audio library, so the receive audio of these radios goes to your browser compressed, as with a FlexRadio: about an eighth of the data. Over the internet and on mobile data the sound is less likely to drop out.
- There is nothing to install or switch on. Browsers that cannot play Opus, and pages opened over plain http, get uncompressed audio as before.

If you come from 1.4.1 or older, read [what is new in 1.5.1](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdRemote-1.5.1) as well.

**Install or update:** download `rdRemote-1.6.0-windows-x64-setup.exe` below and run it; an installed older version is updated in place, and settings and data in `C:\ProgramData\rdRemote` are kept. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

**After updating:** check the admin dashboard, listen from a computer and a phone, and key once into a dummy load at low power.

SHA-256: `2930de38147e64e9a49897481a10cf70b9f4b0df52b54364c67ada83ea41f7a0`

User guide: https://rdsuite.om0rx.com/rdremote/guide · Support: oliver@om0rx.com · https://rdsuite.om0rx.com
