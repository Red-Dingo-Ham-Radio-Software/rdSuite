**rdRemote 1.2.0 for Windows** (x64, Windows 10 or 11)

rdRemote is remote station software: a small gateway runs on the shack PC next to the radio, and operators open a web page on a desktop, tablet or phone for a live panadapter and waterfall, low-latency audio and full control. It works with FlexRadio and TCI radios (SunSDR2 DX with ExpertSDR3, Thetis). Part of rdSuite by Oliver OM0RX.

This is a large release. The full list, in plain words for club members, is at https://rdsuite.om0rx.com/rdremote/whats-new, and the user guide at https://rdsuite.om0rx.com/rdremote/guide. Many new features are **off until an admin turns them on**.

**CW**
- **Real-time CW**: paddle keying reaches the radio element by element with your own timing (SmartSDR network CW on the FLEX, TCI `KEYER` on ExpertSDR3 2.0 and later). About 0.1 s behind you from the new **on-screen key pad** or a **MIDI paddle** (HaliKey, Vail adapter), about one character behind from a WinKeyer or Morserino-32. Word-buffered keying stays a choice per member.

**Digital modes**
- FT8 / FT4: **a-priori decoding** (marked a1–a6) for weaker signals.
- **Automatic FT8 / FT4 operation** where the admin allows it: answer callers, Auto CQ, hunt by priority on a band and time schedule, follow DXpeditions. Nothing runs until the member presses Start.
- New **RTTY** and **PSK31** tabs with receive and transmit (AFSK); **SSTV transmit**; WSPR decodes compound calls and 6-character locators, and the WSPR beacon sends them.
- **CAT bridge with audio**: wr-cat carries receive and transmit audio through virtual cables or a local TCI server (WSJT-X 3.0, JTDX, MSHV, N1MM+, Log4OM, fldigi), and sends WSJT-X UDP for JTAlert and GridTracker. A digital-modes **set-up page** with a live checklist and an optional dummy-load PTT test.
- **Hear me there**: open a distant web receiver at your frequency, or play a KiwiSDR inside the app (admin option), muted while you transmit.

**Listening and the interface**
- **Audio over UDP** (WebTransport) when UDP 8443 is forwarded; a live audio-quality meter; a **connection test** with plain advice; **Data saver**; Tap to resume audio on iPhone.
- Modes from the radio's own list; **FreeDV / RADE** receive through SmartSDR's FreeDV waveform (transmit after an admin checks it; tested against the simulator only so far).
- New receive-EQ presets and editor; the compact **eSDR** controls layout.
- **Touch PTT** on phones and tablets (hold or tap, slide to lock, ON AIR bar with the time left); the microphone stays open between overs on a computer; keying delay and **Why no RF?**
- An **auto-ranging power / SWR meter** with peak hold.

**Safety and rules**
- **Licence classes** per member (band segments, modes, power), checked on every transmit path and watched while on air.
- **Regulation profiles** (SK, DE, AT, CZ) with the remote suffix, the **station identification** reminder with Send ID, and **trainee mode** under a live instructor with VETO and TAKE OVER.

**Logging, QSL and contests**
- Direct **LoTW, Club Log, eQSL and QRZ Logbook** uploads for every member, with confirmations; a **station log** for the club call with a QSL manager (OQRS, bureau labels), or a Wavelog club station.
- **Stats**, award progress and club challenges; **spot alerts**; spotting back to POTA (and SOTA where enabled).
- Op Desk: Super Check Partial, call history, voice banks, real-time score reporting; **station contests** (multi-op) and **Multi-op Distributed**; a **contest planner** with shifts.

**Club**
- **Net control**; **Who changed that?** with Undo; an Apply for access page, setup links and Forgot password (admin options); station rules and a first-run tour; the admin-written **Station guide** inside the app; partner-club guest operators; booking no-show release.
- A **public listen page** (`/live`) with revocable links, an embeddable status card, a **club-room wall display**, Discord / Matrix / webhook notifications and MQTT publish.

**The station**
- **Station devices**: antenna switches (4O3A Antenna Genius, RemoteQTH, band decoders), amplifiers (Power Genius XL, SPE Expert, ACOM, KPA1500) and the Tuner Genius XL. Several drivers are beta and not yet tried on real hardware: test on a dummy load first.
- **Station power** (switched outlets, Station ON / OFF, watchdogs) and **lightning protection**; shack **cameras** and **telemetry** with limits that can block transmitting.
- **Station health** and a remote **SWR sweep** of the antennas (admins only, low power, off by default).
- Station **CW skimmer** with rdSkimmer and an **FT8 / FT4 skimmer** at the gateway; a band-activity heatmap.
- With a SunSDR2 DX and rdAgent, Tune uses the station's KAT500.
- The admin dashboard shows the **radio's firmware** and the rdAgent version against the latest known versions (online check off by default).

**Accessibility, controllers and sign-in**
- Screen readers (NVDA, JAWS, VoiceOver, TalkBack) and the keyboard alone, FT8 / RTTY / PSK31 and Op Desk contest logging included; high contrast and text up to 200 %.
- Hardware controllers: MIDI, FlexControl, PowerMate, ShuttleXpress, Stream Deck, gamepads and foot pedals.
- **Passkeys** and **Continue on phone**.

**After updating:** check the admin dashboard, listen from a computer and a phone, key once into a dummy load at low power (voice and CW), and make a backup. Note that the QSL vault key is not in the backup: after a restore on a new PC, members enter their LoTW and Club Log secrets again.

**Licence:** a **14-day full trial**, then a **yearly registration code** (Settings → Registration). An existing registration carries over.

**Install or update:** download `rdRemote-1.2.0-windows-x64-setup.exe` below and run it; an installed 1.0 or 1.1 is updated in place, and settings and data in `C:\ProgramData\rdRemote` are kept. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

SHA-256: `9a1673f714c00ce2ae0383e569d7259b47d54bd18b6ab76e576f334cd69abe8a`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
