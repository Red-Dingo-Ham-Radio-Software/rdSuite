**rdAgent 3.15.0 for Windows** (x64, Windows 10 or 11). The macOS and Linux packages stay at [3.14.2](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdAgent-3.14.2) for now.

rdAgent by OM0RX is the station agent for an Elecraft KPA500 amplifier and KAT500 tuner. It is part of rdSuite, ham radio software developed by Oliver OM0RX. It runs on the computer beside the radio, keeps the amplifier and tuner on the radio's band, and lets rdCat, rdLog, rdRemote and other rdSuite clients work with the station.

**New in 3.15.0**

- **Real-time CW from rdRemote with a FLEX.** CW keyed with a paddle or the key pad in the browser now goes through rdAgent's checks: before each over it confirms receive, the antenna route, the KPA500 and the KAT500, and lowers the drive to the amplifier's limit, as it already did for typed CW. rdRemote then keys the radio itself, so rdAgent adds no delay to your keying.
- **A key left down is released.** An over that is not closed within the station's transmit time limit is ended by rdAgent, which repeats "transmit off" until the FLEX accepts it. It never cuts an over that started later.

**New since 3.14.3** (3.14.4 was not published)

- **OPERATE stays on** when you change mode, split, receive VFO or XIT and the transmit band stays the same. After a band change the return to OPERATE is no longer lost when a second band change or an over comes in between. A standby pressed at the KPA500 itself is left alone.
- **Standby goes first.** It no longer waits behind a band change, an OPERATE or other commands, and it ends a running tune.
- **OPERATE while another station is on a different band** is no longer refused. The amplifier is still cut when that station keys.
- **Transmit off is repeated** until the FLEX accepts it.
- **A crashed agent is started again** by the tray, at most five times an hour. An agent you stopped stays stopped.
- **Setup and uninstalling stop the agent safely**, so the KPA500 is not left in Operate. An agent that hangs is ended after a minute, and the KPA500 is then put in standby.
- The window no longer shows old readings as live, and Settings keeps changes made elsewhere.
- Settings, registration and the log file survive a crash or a locked file, and rdAgent uses less processor time.
- Setup keeps the desktop shortcut it creates.

What changed before that is in the [3.14.3 notes](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdAgent-3.14.3).

**Good to know**

- **Real-time CW through rdAgent has been tested with simulated radios only so far.** Make the first over at low power or into a dummy load, with the KPA500 in standby.
- With rdRemote 1.4.1 or older, wait three seconds after a band change before you key real-time CW. Those versions do not ask rdAgent again when you key sooner than that.
- While a real-time CW over is open, the amplifier and tuner relays (band change, Operate, Tune, Align) wait until one second after the last transmission. After other fast CW they also wait up to one second.
- Tested radios: FLEX-8400, SunSDR2 DX and RGO One (as Kenwood TS-480). Other models can be added but are not tested.
- After an update the KPA500 is in standby: press **Operate** when you want it back.

**Install:** download `rdAgent-3.15.0-windows-x64-setup.exe` below and run it. No administrator rights, Python or .NET are needed. It updates an earlier rdAgent and keeps the configuration; if the agent is running, setup asks first, then stops it safely (receive confirmed, KPA500 in standby) and starts the new version. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

Run only one rdAgent per station.

SHA-256:
- `rdAgent-3.15.0-windows-x64-setup.exe`: `6597b20720b629b6ae0f0842b9dbc6e331f6a2f5382fb61fd699ae4dd6a5a382`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
