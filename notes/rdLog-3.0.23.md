**rdLog 3.0.23** for **Windows** (x64, Windows 10 or 11), **macOS** (Apple Silicon, macOS 14 or later) and **Linux** (x86-64, Ubuntu 24.04 or compatible).

rdLog by OM0RX is a logbook for radio amateurs: logging, DX cluster, awards, contests, Wavelog sync, and radio, rotator and CW control. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

This release corrects Auto CQ and the repeated serial number in contests, and the Shortcuts box. It follows 3.0.22.

**Auto CQ with Shift+F1**

- Shift+F1 in the contest entry window starts Auto CQ again: your F1 message is sent and repeated after the pause you set in Contest Setup → Options → "Auto CQ Delay (Seconds)".
- It stops when you press Esc, type a callsign or change to S&P. F1 without Shift sends CQ once, as before.
- If your F keys control brightness and volume, hold the fn key too.
- If rdLog refuses a function key, it now says why every time.

**Repeating your serial number**

- After you log a contact, the callsign field is empty. If the station asks again, press your exchange key: rdLog now repeats the number you gave that station. Before, it sent the next number.
- As soon as you type a callsign, the key sends the number of the new contact. So type the call of the new station first, then send the exchange.
- Repeating does not change the numbers in your log or use up a new one.
- As before, the number of a contact you delete is not given again, because it may already have been sent. For a trial, make a separate contest: every new contest starts with 001.

**Shortcuts box**

- "Shortcuts" at the top right opens the whole list again. Before, the list was cut off below the top bar.
- The button stays visible when the window is narrow.

**Logbook search on Linux**

- The quick search now finds names, places, comments and references (SOTA, IOTA, POTA, WWFF), not only callsigns. Windows and macOS were not affected.
- Type accented letters exactly as they are in your log, small or capital too: "Žilina" is found by "Žilina", not by "žilina" or "Zilina".

**Good to know**

- **Shift+F1 transmits at once and repeats.** Try it on a dummy load first and check that Esc stops it on your station.
- Auto CQ and the repeated number were tested on a real radio by one user, with a test version on the Mac: a FlexRadio with its internal keyer, with the power at 0 watts. They were not tested with output power, or with any other radio or keyer.
- On Windows, Auto CQ was tested only with a simulated keyer. Not tested on Windows: running the installers, installing over 3.0.22, a sync started from the finished app, and a real radio.
- Nothing was changed in how your contacts are stored, or in Wavelog sync, the cluster and awards.
- Before your first Wavelog sync, make a backup in both programs. The notes of [3.0.22](https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.22) explain the question rdLog asks.

**On Linux**

- The Shortcuts box opens whole here too; in a small window its list scrolls to the last line.
- Auto CQ with Shift+F1 and the repeated serial number are in the Linux version as well. rdLog on Linux sends CW through a WinKeyer only, so Auto CQ needs a connected WinKeyer.
- rdLog on Linux controls a radio and a rotator through Hamlib. It has no direct FlexRadio, TCI or rdAgent connection, no WSJT-X, rdNexus or fldigi connection, no FTP backup, no desk PTT or voice memories in normal logging, and no receive or contest audio recording. That was the same in 3.0.22.
- Tested on Ubuntu 24.04 (x86-64): installing, starting, updating from 3.0.6 and from 3.0.22 with 7,060 made-up contacts, all unchanged afterwards, the quick search, a sync with two station locations in a test Wavelog, and uninstalling. The repeated serial number was tested with the contest engine's automatic tests.
- **Not tested on Linux:** Auto CQ and the repeated number with a real WinKeyer, a real radio or rotator, and other distributions.

**Install on Windows:** quit rdLog, then download one of the two installers below and run it. Your logbook, settings and registration stay as they are.
- `rdLog-3.0.23-windows-x86_64-current-user-setup.exe` installs for your Windows account only, in `%LOCALAPPDATA%\rdLog`. No administrator rights are needed. Choose this one if you are unsure.
- `rdLog-3.0.23-windows-x86_64-all-users-setup.exe` installs for everyone on the PC, in `%ProgramFiles%\rdLog`, and asks for administrator rights.

The installers are not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**. Microsoft Edge WebView2 is installed automatically if it is missing.

**Install on macOS:** quit rdLog, download `rdLog-3.0.23-macOS-arm64.dmg` below, open it and drag rdLog to Applications, replacing the older version. Your logbook, settings and registration stay as they are. The app is signed and notarized by Apple.

**Install on Linux:** quit rdLog, download `rdLog-3.0.23-Linux-x64.deb` and install it with `sudo apt install ./rdLog-3.0.23-Linux-x64.deb`; apt installs the system libraries it needs. Your logbook, settings and registration stay as they are. Start **rdLog** from the applications menu or run `rdlog`. To run rdLog without installing it, unpack `rdLog-3.0.23-Linux-x64.tar.gz` anywhere and start `om0rx-xlog-prototype-linux-amd64/bin/xlog-prototype`. The Linux files are not signed: compare their SHA-256 with the list below.

SHA-256:
- `rdLog-3.0.23-windows-x86_64-current-user-setup.exe`: `9eb032e98a99be37d6dbccbaa744fa37d17ff264a6b1887b1fdfdd4595b72ad5`
- `rdLog-3.0.23-windows-x86_64-all-users-setup.exe`: `32c6f111fe09327aab6d5ed670a43fdba7e9c50a48a3d6902936dffff262c167`
- `rdLog-3.0.23-macOS-arm64.dmg`: `7aabab779b7b2145e53ac7863f6267d712b87dd54b974a92468da88c40f08064`
- `rdLog-3.0.23-Linux-x64.deb`: `bbb55b85a8944b7f48bb24ae64e0ea64d329d6128991d2f955284848ce791fa6`
- `rdLog-3.0.23-Linux-x64.tar.gz`: `a274e1df07efb08ba9db84c0ffd2aad18153ea13df62d2001f87cb568f83f01c`

The unchanged source archives of the bundled Hamlib helpers (`hamlib-4.7.2.tar.gz`, GPL/LGPL) and libusb (`libusb-1.0.30.tar.bz2`, LGPL) are attached to this release, as their licences require.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
