**rdRemote 1.7.0 for Windows** (x64, Windows 10 or 11)

rdRemote is remote station software: a small gateway runs on the shack PC next to the radio, and operators open a web page on a desktop, tablet or phone for a live panadapter and waterfall, low-latency audio and full control. It works with FlexRadio and TCI radios (SunSDR2 DX with ExpertSDR3, Thetis). Part of rdSuite by Oliver OM0RX.

**Please test, and check your transmit frequency first.** Slice B in the Console was tried on a FLEX-8400, with transmit and sound. Split and slice B on SunSDR and other TCI radios, and the rotor changes, were tested with simulators only. Key once into a dummy load at low power before you use them on the air, and tell us what you find: oliver@om0rx.com.

**New: the Console, a front panel with knobs**
- A fourth interface with two tuning dials, one per slice, and both VFOs, S-meters and panadapters on the display in between. Choose it on the start screen or in the top bar. It needs a window of at least 960 × 600.
- One small knob for each value: volume, AGC-T, both filter edges, microphone (in CW the speed) and RF power. They turn like the tuning dials: to the right for more, to the left for less, straight or round in a circle. The mouse wheel and the arrow keys work too; a tap on the label opens or switches what belongs to it.
- F1 to F6: hold a key to choose its function.
- Each slice shows whether it receives or transmits, and the transmitting slice's S-meter becomes a power meter.
- Touch anywhere on a slice's side to pick it: a frame and the letter A or B show which one the band and mode keys work on.
- The transmit field shows whether the amplifier is on, in standby, off or has a fault. **TUNE** takes control by itself, as MOX does, when nobody else is using the station.

**New: slices A and B for one operator, in the Console**
- **RX B** opens the second slice. Hear A and B together, each with its own volume, or put A in the left ear and B in the right. Both affect only your browser.
- **TX A / TX B** choose the transmitting slice, **SPLIT** listens on A and transmits on B, **A › B** copies.
- Each slice has its own CW decoder line and a **SPOT** key that tunes exactly onto the CW or SSB signal you hear.
- FlexRadio with rdAgent: you can transmit on slice A or B, also when they are on different bands; amplifier, tuner and antenna follow the slice you transmit on.
- FlexRadio: slice B needs a second client connection and a slice free on the radio. SunSDR and other TCI radios: B is receiver 2 and has to be within one receiver's span of A; only receiver 1 transmits, and split uses A's mode.

**Fixed: frequency and split**
- SunSDR and other TCI radios: tuning VFO A just after a jump could shift VFO B, which in split is your transmit frequency.
- All radios: a typed frequency, a spot or a band key right after turning the dial could be undone by the last step of the dial.
- TCI: before keying, an older frequency report is no longer taken for the radio's current one.

**Improved: rotor**
- **End stop** (Settings → Rotor): with the direction your rotor cannot pass, turns go round the other side. Leave it empty when the controller knows its own limits.
- A STOP that has not reached the controller is shown as such and sent again. A STOP pressed just before a turn begins now wins.
- The noise survey ends when somebody turns the antenna by hand. A rotor with more than 360° of travel cannot finish a survey that starts in its overlap; it says so.

**Fixed: other**
- The waterfall, audio and meters of a FlexRadio come back by themselves after a network error on the station PC.
- rdRemote Connect: switching off while Tailscale is paused really closes the address, and a change of the gateway's port keeps it. Connect for everybody on the internet has now been tried over the public address with a simulated radio.
- Does it hear me: only your own transmission counts, and closing the window ends the check.
- The automatic squelch looks only at the slices you hear, and no longer silences the replay.
- FT8 Hound: a DXpedition is called and logged by its whole call, for example S79/OL1T instead of OL1T.
- FT8: worked squares stay for 30 minutes and the open map follows new decodes.
- Support package: this PC's name, the station's address and former members are replaced as well.
- The CW macro buttons come back by themselves when they were hidden during a band change.
- On a phone, long messages and the Digital panel's Close button are no longer cut off.

**Install or update:** download `rdRemote-1.7.0-windows-x64-setup.exe` below and run it; an installed older version is updated in place, and settings and data in `C:\ProgramData\rdRemote` are kept. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

**After updating:** check the admin dashboard, listen from a computer and a phone, and key once into a dummy load at low power. If you use slice B or split, check there that the radio transmits on the frequency you expect.

**With rdAgent and an amplifier:** if the amplifier went to standby only because your other slice was on another band, rdRemote now puts it back in OPERATE by itself, in receive. It does not do so after a fault or another alarm, after you pressed Standby, or when another program caused it.

SHA-256: `1c405c1fa3aafaf5b442e61ae6be1511e69b39f51bcad2937aa8e0e7fcbb371b`

User guide: https://rdsuite.om0rx.com/rdremote/guide · Support: oliver@om0rx.com · https://rdsuite.om0rx.com
