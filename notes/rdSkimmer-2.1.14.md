**rdSkimmer 2.1.14 for macOS** (macOS 14 or later on Apple Silicon, signed with a Developer ID and notarised by Apple). The current versions for other systems are 2.2.1 for Windows and 2.1.1 for Linux.

rdSkimmer by OM0RX is a CW skimmer for FlexRadio, TCI radios, receive-only SDRs and Icom, Yaesu, Kenwood and Elecraft radios on USB. It is part of rdSuite, ham radio software developed by Oliver OM0RX.

**FlexRadio: decoding when the network loses data**
- **rdSkimmer reads on through short gaps.** On some networks a short piece of the radio's data gets lost again and again, for example over Wi-Fi. We measured about 44 ms missing every half second, 8 to 9 % of the data. With such losses 2.1.13 decoded nothing. 2.1.14 bridges gaps of up to about 55 ms.
- **This bridges the loss, it does not cure it.** Expect more wrong letters than with a clean connection. After a longer gap the decoder starts again. A network cable is better than Wi-Fi.
- **You see when data is missing.** From 1 % on, the status line at the bottom says, for example: "Losing 8% of the radio's data. Try a network cable instead of Wi-Fi." Settings, Diagnostics shows the share too. The command-line version does not show it.
- **Spots are more careful meanwhile.** While data is missing, a call must be read two more times before it is spotted, so spots come a little later.
- **Wrong time stamps no longer stop the decoding.** If the data arrives complete but the radio's time stamps are wrong, the decoder now goes on. In our simulation one wrong time stamp a second was enough to leave no text at all.
- **After a change of frequency** rdSkimmer now always waits for the radio before it reads on. On a busy computer it could miss that now and then.

**Crash in text fields**
- On macOS with Writing Tools, rdSkimmer could crash shortly after you typed in a text field and closed its window, for example in Settings. This is corrected.

**AetherSDR over TCI**
- **When AetherSDR refuses the IQ data, rdSkimmer now says so and what to check:** a slice is open in AetherSDR, and IQ 1 is off in its DAX IQ panel. Then start again. If it still refuses, restart AetherSDR. AetherSDR does not tell rdSkimmer the reason, but its log can. We can't promise that these steps cure every refusal.
- **While rdSkimmer receives, AetherSDR shows IQ 1 as On.** That is the stream for rdSkimmer, so leave it on. If it is switched off, rdSkimmer now asks for the data once more. Until now it disconnected. In our simulation, AetherSDR could then send nothing until it was restarted; we have not confirmed this in AetherSDR itself.

**Diagnostics**
- Settings, Diagnostics now also shows what arrives from the radio, what was wrong with it, how much of it reached the decoder and when it last read text. Press "Save diagnostics…" while receiving and send us the file if nothing is decoded.

**Narrow window**
- At the smallest width the Settings button stays whole, and the clock is hidden.

**First start**
- **No radio address until you choose one.** A new installation no longer connects to a FlexRadio before you have chosen yours. Until now it tried a built-in address. Your saved settings stay as they are.

**What we checked, and what we did not**
- Our tests passed with a simulated FlexRadio and a simulated AetherSDR. We made the crash happen in a small test program, and it is gone there with the corrected library.
- We also received with a real FLEX-8400 over Wi-Fi, without transmitting. On 80 m the new version read callsigns and text, and 2.1.13 read nothing right before. On 40 m there were only weak signals, and the text was partly readable.
- **Not tested:** other FlexRadio models, a network cable, AetherSDR itself, and runs of more than a few minutes. There can be other reasons why nothing is decoded, so we can't promise that it works with every FlexRadio.

This version has only these changes on top of 2.1.13. The new functions of 2.2 for Windows, such as RTTY and the colours in the waterfall, are not in it.

**Install:** close rdSkimmer, open `rdSkimmer-2.1.14-macOS-arm64.dmg` and drag rdSkimmer to Applications, replacing the older one. Your settings, log and registration stay.

**Without a window:** `rdskimmer-cli-2.1.14-macOS-arm64.tar.gz` is the command-line version (`rdskimmer --info`).

Support: oliver@om0rx.com · https://rdsuite.om0rx.com
