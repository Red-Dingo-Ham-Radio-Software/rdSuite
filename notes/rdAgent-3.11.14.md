**rdAgent 3.11.14 for Windows** (x64, Windows 10 or 11)

rdAgent by OM0RX is the remote station agent for a FlexRadio FLEX-8400 with an Elecraft KPA500 amplifier and KAT500 tuner. It is part of rdSuite, ham radio software developed by Oliver OM0RX. This release changes registration only: the station, transmit, amplifier and tuner code is the same as in 3.11.13.

**New in 3.11.14**

- **One-click activation.** The link in the rdSuite registration e-mail now opens rdAgent's Help → Registration with the code already filled in. Anything that is not a well-formed rdSuite code is refused.
- **Approved codes arrive by themselves.** After *Request code*, rdAgent asks the rdSuite server from time to time whether your request has been approved, and fills in the code when it has. The Registration window shows the server's news.
- **Settings → rdSuite.** *Send the daily install count* (on by default; your registration keeps working when it is off) and *Check for updates daily*. The update check only reads https://rdsuite.om0rx.com/suite.json, at most once a day, and when a newer rdAgent exists the tray menu says so, with a link to its release page. Nothing is downloaded or installed by itself.

Everything from 3.11.13 is included. See the [3.11.13 notes](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdAgent-3.11.13).

**Install:** download `rdAgent-3.11.14-windows-x64-setup.exe` below and run it. No administrator rights, Python or .NET are needed. It updates an earlier rdAgent and keeps the configuration; if the agent is running, setup asks first, then stops it safely (receive confirmed, KPA500 in standby) and starts the new version.

The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

SHA-256: `<SHA-256 of the setup file>`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
