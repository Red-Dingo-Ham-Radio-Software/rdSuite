**rdSuite Manager 1.0.0** — the first version. A small program that shows which rdSuite programs are installed on this computer, which versions are current, and helps you update them. Free, with no registration, no install count and no tracking.

**What it does**
- Lists every rdSuite program with the newest version for your computer: rdLog, rdNexus, rdSkimmer and rdAgent, then the Mac companions for RUMlog users (rdCat, rdCluster, rdBridge).
- Finds what is installed: apps in /Applications and ~/Applications on macOS (also under their former OM0RX-x names), installed programs and Microsoft Store packages on Windows, Debian packages and AppImages in ~/Applications on Linux.
- Says *Up to date*, *Update X available* or *Not installed* for each one, with links to the release notes and the program's web page.
- **Update / Download** fetches the file from the rdSuite release page on GitHub and checks it against the release's `SHA256SUMS`; a file that does not match is deleted and never opened. It then opens the disk image, installer or package for you to install. rdSuite Manager never installs anything by itself and never asks for administrator rights.
- Programs installed from the Microsoft Store say *Updates come from the Microsoft Store* and open their Store page.

**Network:** it reads https://rdsuite.om0rx.com/suite.json when it opens and at most once a day while it stays open (you can turn this off), and downloads only the files you choose. Nothing else is sent.

**Install on macOS** (macOS 12 or later on Apple Silicon; signed and notarised): open `rdSuite-Manager-1.0.0-macOS-arm64.dmg` and drag rdSuite Manager to Applications.

**Install on Linux** (x86-64, Ubuntu 22.04 or newer): `sudo apt install ./rdSuite-Manager-1.0.0-linux-amd64.deb`, or make `rdSuite-Manager-1.0.0-x86_64.AppImage` executable and run it.

**Windows:** the installer (Windows 10/11 x64, per user, no administrator rights) follows on this release page.

Support: oliver@om0rx.com · https://rdsuite.om0rx.com/rdsuite-manager
