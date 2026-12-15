**rdAgent 3.12.0 for Windows** (x64, Windows 10 or 11), **macOS** (Apple silicon and Intel, macOS 11 or later) **and Linux** (x86-64 and arm64, glibc 2.28 or later with systemd, for example Ubuntu 20.04+, Debian 10+ or Raspberry Pi OS 64-bit).

rdAgent by OM0RX is the remote station agent for a FlexRadio FLEX-8400 with an Elecraft KPA500 amplifier and KAT500 tuner. It is part of rdSuite, ham radio software developed by Oliver OM0RX. It runs on the computer beside the radio and is the only program that talks to the radio, the amplifier and the tuner; rdCat, rdLog and other rdSuite clients reach it privately over Tailscale.

**New in 3.12.0**

- **macOS and Linux.** The same agent as on Windows, with the same safety checks: before keying it confirms receive, aligns the KPA500 and KAT500 with the band and checks every readback, and on start-up and shutdown it sets the radio to receive and the KPA500 to standby. It runs as a background service (a LaunchAgent on macOS, a systemd user service on Linux) and needs no administrator rights and no Python. Only one rdAgent can run per user; a second one refuses to start.
- **The console.** rdAgent now serves its own station monitor at http://127.0.0.1:8840/console: frequency, mode, KPA500 and KAT500 status, alerts, Operate / Standby / Tune / Align now / Cancel / Clear fault, the SmartSDR panels and VFO-link switches, settings, registration and Stop agent. You enter the agent's access token; Operate, Tune and Clear fault ask for confirmation, and enabling transmit (commissioning) requires typing COMMISSION. On macOS and Linux it takes the place of the Windows tray; on Windows it is there as well, beside the tray.
- **Registration.** After you request a code, rdAgent fetches it by itself once it is approved; you can also paste the code from the e-mail into the console. The console's Registration section has the switches *Send the daily install count* and *Check for updates daily* (both on by default). The update check only reads https://rdsuite.om0rx.com/suite.json, at most once a day, and only reports a newer version made for your computer. Nothing is downloaded or installed by itself.
- **Windows: one-click activation and Settings → rdSuite** (first built for 3.11.14, which was not released separately). The link in the rdSuite registration e-mail opens rdAgent's Help → Registration with the code already filled in; anything that is not a well-formed rdSuite code is refused. Settings → rdSuite has the *Send the daily install count* and *Check for updates daily* switches, and the tray menu says when a newer rdAgent is available, with a link to its release page.

Everything from 3.11.13 is included. See the [3.11.13 notes](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdAgent-3.11.13).

**Install on Windows:** download `rdAgent-3.12.0-windows-x64-setup.exe` below and run it. No administrator rights, Python or .NET are needed. It updates an earlier rdAgent and keeps the configuration; if the agent is running, setup asks first, then stops it safely (receive confirmed, KPA500 in standby) and starts the new version. The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

**Install on macOS and Linux:** download the package for your computer below:
- Mac with Apple silicon: `rdAgent-3.12.0-macos-arm64.tar.gz`
- Intel Mac: `rdAgent-3.12.0-macos-x86_64.tar.gz`
- Linux PC: `rdAgent-3.12.0-linux-x86_64.tar.gz`
- Raspberry Pi 4/5 or other 64-bit ARM Linux: `rdAgent-3.12.0-linux-arm64.tar.gz`

Unpack it and run the install script as the user who will run rdAgent (not as root), for example:

```sh
tar -xzf rdAgent-3.12.0-macos-arm64.tar.gz
cd rdAgent-3.12.0-macos-arm64
./install.sh
```

The first installation creates the configuration with a new random access token. Then enter the FLEX address and the KPA500 and KAT500 serial ports as described in `docs/USER_GUIDE.md` in the package, and start the agent. Running a newer package's `install.sh` updates rdAgent and keeps the configuration. The macOS packages are signed with the OM0RX Developer ID and notarized by Apple; be online the first time rdAgent starts so macOS can check that.

Run only one rdAgent per station: never run it on a second computer against the same radio, amplifier and tuner while another rdAgent (for example the Windows one) is running.

SHA-256:
- `rdAgent-3.12.0-windows-x64-setup.exe`: `b2dab6f1ec3dd6b110694786acc438978003a6f0293dbc189e733ddbeb9d0ec9`
- `rdAgent-3.12.0-macos-arm64.tar.gz`: `f26e40b4dfc456910260124f5a0a95664389a9bab487b617cf6681fc81eaa6dd`
- `rdAgent-3.12.0-macos-x86_64.tar.gz`: `e65883ca4f0d132a994d116e70ea4c7445a13fcaac9cdfe9ee22cbd0341558be`
- `rdAgent-3.12.0-linux-x86_64.tar.gz`: `30b493368010fe2782c01577144c3678ab772b138b1df0fa8d266fbce9c3be97`
- `rdAgent-3.12.0-linux-arm64.tar.gz`: `67dff25220212ba65e90b7794a279004a79847648ce5ce55124c2f3c08041203`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
