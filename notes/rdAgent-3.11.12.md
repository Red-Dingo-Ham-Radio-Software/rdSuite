**rdAgent 3.11.12 for Windows** (x64, Windows 10 or 11)

rdAgent by OM0RX is the remote station agent for a FlexRadio FLEX-8400 with an Elecraft KPA500 amplifier and KAT500 tuner. It runs on the station PC and is the only program that talks to the radio, the amplifier and the tuner. rdCat, rdLog and other rdSuite clients reach it privately over Tailscale, and every transmit, amplifier and tuner command passes its safety checks first. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

![rdAgent station monitor](https://raw.githubusercontent.com/Red-Dingo-Ham-Radio-Software/rdSuite/main/screenshots/rdAgent/station-monitor.png)

**New since 3.10.0**

### Your KPA500 and KAT500 in SmartSDR, Maestro and AetherSDR

FLEX clients have built-in panels for the 4O3A Power Genius XL amplifier and Tuner Genius XL tuner, but nothing for Elecraft. rdAgent now registers the KPA500 as a Power Genius XL and the KAT500 as a Tuner Genius XL with the radio itself. Because the panels come from the radio, every client sees them: SmartSDR on the station PC, Maestro on the LAN or over SmartLink, SmartSDR for iOS and AetherSDR.

![KPA500 and KAT500 as Power Genius XL and Tuner Genius XL in SmartSDR](https://raw.githubusercontent.com/Red-Dingo-Ham-Radio-Software/rdSuite/main/screenshots/rdAgent/smartsdr-genius-panels.png) ![AMP and TUN indicators](https://raw.githubusercontent.com/Red-Dingo-Ham-Radio-Software/rdSuite/main/screenshots/rdAgent/smartsdr-amp-tun-status.png)

- **What you see:** forward power, SWR and amplifier temperature from the KPA500; the KAT500's SWR and its capacitor and inductor relays (C1 / L / C2); the **AMP** and **TUN** indicators in the status bar. The meters key and unkey with the radio's own forward power, so they follow CW.
- **What you can press:** **AMP** (OPERATE / STANDBY) and **TUNE**. They run exactly the same guarded actions as the rdAgent station monitor: receive confirmed, route and drive verified, readbacks checked. While OPERATE is being checked the amplifier shows PWRUP; if it is refused (for example the KAT500 is still tuning) it goes back to STANDBY. Tuner bypass and tuner standby are not switched from the panels, because the KAT500 mode is part of the verified route.
- **How to turn it on:** click **Panels on / off** next to Operate, Tune and Align now in the station monitor, or choose **Show KPA500/KAT500 in SmartSDR (PGXL/TGXL)** in the tray menu. It takes effect at once and is remembered. The radio connects back to the PC on TCP 9008 and 9010; allow rdAgent on private networks if Windows asks.
- **Full scale for a 500 W amplifier:** SmartSDR's amplifier scale is fixed at 2 kW. Set `"power_display_scale": 3` in `genius_bridge.json` (in `%APPDATA%\OM0RX Remote Station`) and restart the agent to show 500 W as 1.5 kW. This only changes the panels; rdAgent, rdCat and all protections use real watts.
- Leave the radio's "Key amplifier via Network" off: the KPA500 is keyed by the FLEX TX output as before.

### OPERATE in about 1 s, TUNE carrier in about 1.5 s

Both took 5–6 s before. Every fresh radio check now uses a fast ordered read of the radio state instead of a fixed 0.8 s wait, radio commands no longer queue behind the status poll, and work that is already done is skipped (drive or tune power already set, a KAT500 that is awake, no fault to clear). Every safety check before keying is still made: receive confirmed, route and antenna verified, drive checked, KAT500 fault and key line read, every readback compared.

### KAT500 auto-tune follows Elecraft

In AUTO mode the KAT500 starts its own tune when the SWR is above its threshold (1.8:1 by default), and the tune runs while RF is present. Earlier rdAgent versions cancelled such a tune during a pause between CW elements, which could leave the tuner in bypass. Now it is left to finish on your next transmission, with the KAT500 holding the KPA500 key line off meanwhile. A tune still pending after 30 s without RF, or one in the way of a band or antenna change, is still cancelled. Pressing OPERATE during such a tune gives a clear message instead of cancelling it.

### Smaller improvements

- **Meters during CW:** the KPA500 and KAT500 are read every 0.2 s while transmitting, and fast reading starts as soon as the radio keys, not only on the next status poll. Readings drop to 0 after unkey instead of freezing.
- **KAT500 settings:** the station commands `kat_settings` (read-only: mode, key-line switching power AKIP, and per band the auto-tune, bypass and amplifier-key-interrupt SWR thresholds) and `kat_set_key_interrupt_swr` (sets the key-interrupt threshold on all bands, Elecraft default 2.0:1, and reads it back).
- **Timing in the log:** one `Station action timing …` line per OPERATE, TUNE or STANDBY shows where the time went.

**Install:** download `rdAgent-3.11.12-windows-x64-setup.exe` below and run it. No administrator rights, Python or .NET are needed. It updates rdAgent 3.10.0 (or a source-based rdAgent / OM0RX-xAgent) and keeps the configuration; if the agent is running, setup asks first, then stops it safely (receive confirmed, KPA500 in standby) and starts the new version.

The installer is not code-signed, so Windows SmartScreen may warn on first run: choose **More info → Run anyway**.

SHA-256: `14af1b46f0b6761e63eca07f60499734510fe47efd858e8148f1f0e3f232debf`

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
