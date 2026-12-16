**rdSkimmer 2.1.1 for Windows, macOS and Linux**: Windows 10 or later (x64); macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple; Linux x64 or arm64 with glibc 2.35 or later (Ubuntu 22.04 or newer, Raspberry Pi 5).

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**New in 2.1.1**
- **One-click registration.** The button in the code e-mail opens rdSkimmer with the code filled in under **Help → Registration**; choose **Register**. Only a complete rdSkimmer code is accepted.
- **The code arrives in rdSkimmer.** After **Ask for my free code**, rdSkimmer shows the server's answer and fills in the code as soon as it has been sent, while the computer is online.
- **Settings → Display:** a switch for the daily install count (on by default; a registered code keeps working with it off) and the update check, which now reads https://rdsuite.om0rx.com/suite.json once a day and shows *rdSkimmer X is available* with a link.
- **macOS: notarised.** No more *Open Anyway*.

**Install on Windows:** download `rdSkimmer-2.1.1-setup.exe` below and run it. No administrator rights are needed. It updates rdSkimmer 2.0 and 2.1.0 and keeps your settings, log and registration.

**Install on macOS:** open `rdSkimmer-2.1.1-macOS-arm64.dmg` and drag rdSkimmer to Applications. Listen and radios on USB need microphone access for the radio's sound card: allow it when asked.

**Install on Linux:** `tar -xzf rdSkimmer-2.1.1-linux-x64.tar.gz`, then `cd rdSkimmer-linux-x64 && ./install.sh`, which adds rdSkimmer to the applications menu and lets the code e-mail's button open it (`linux-arm64` for a Raspberry Pi 5 or an ARM PC). Add your user to the `audio` and `dialout` groups for sound and serial (CAT) ports. `rdSkimmer-2.1.1-x86_64.AppImage` and `rdSkimmer-2.1.1-aarch64.AppImage` run without installing.

**Without a window:** `rdskimmer-cli-2.1.1-<platform>.tar.gz` is the command-line version for macOS and Linux (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
