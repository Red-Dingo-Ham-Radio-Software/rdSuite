**rdNexus 2.0.3 for Windows** (x64, Windows 10 or 11)

rdNexus by OM0RX (formerly OM0RX-xNexus) is an all-mode amateur radio operations centre: FT8/FT4 with WSJT-X behaviour, the other WSJT-X modes, RTTY, SSTV, APRS, CW with an AI decoder, an SSB cockpit, propagation, POTA/SOTA, satellites and a DXCC-first logbook. It adds CS and DS columns (call and DXCC status) to the Call Roster and Band Activity, and works beside rdLog. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

rdNexus is based on [Nexus by KD9TAW](https://github.com/kd9taw/Nexus). It is free software under the GNU General Public License, version 3. Its complete source code is public at [Red-Dingo-Ham-Radio-Software/om0rx-rdNexus](https://github.com/Red-Dingo-Ham-Radio-Software/om0rx-rdNexus) (this release: commit `6b931017b`).

**New in 2.0.3**
- **A sound when a contact is logged.** It is off until you switch it on, in Settings ▸ Digital ▸ Digital (FT8/FT4) ▸ Logging Behavior. Use the built-in tone or choose your own WAV file, and press Test to hear it. It plays once for each contact you log, in any mode, but not for imports or syncs.
- **See where the sound plays.** "Plays on now" names the sound output that will really be used. rdNexus never plays the sound on an output that is set as a radio's TX audio. If it says "Nothing would play now", set your radio's TX audio to its own device, press Save, and choose your speakers or headphones for the sound.
- **Your grid squares on the band you are using.** Map layers ▸ My coverage (worked) has a new choice, "Grids, this band". Worked squares are blue; confirmed squares are green with an outline. Confirmed means by LoTW or a paper card; eQSL alone does not count. The map follows your band and each new contact, on the Globe, Flat and Beam maps. All bands together stays the first choice.
- **Fixed: My coverage tinted the whole map** instead of only the squares you worked. If you have this layer on, your map will look different after the update.

Your settings, profiles and logbook are kept.

**Good to know**
- Now and then rdNexus may stop at the start with "Nexus could not start", mostly when the PC is very busy. Start it again; you don't need to repair WebView2. Earlier versions have this fault too, and the next version is planned to correct it.
- Tested on Windows with a made-up log and without a radio. If your radio has its own sound card, please check "Plays on now" before you rely on the sound.
- This release is for Windows only for now; macOS and Linux stay on 2.0.0.

**Install:** download `rdNexus_2.0.3_x64-setup.exe` below and run it; it updates an installed 2.0.0, 2.0.1 or 2.0.2 in place: setup says it will replace the program files and keep all profiles and queued QSOs; choose **OK**. No administrator rights are needed. Close rdNexus first; setup refuses to run while it is open.

The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

SHA-256: `b37282b273836efd99b2254d8d39751b381c13c5ffc69fb2f6fc8f48e4b293d3`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
