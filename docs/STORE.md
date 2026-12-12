# Microsoft Store (Windows)

rdLog, rdSkimmer and rdNexus are also published in the Microsoft Store as MSIX packages.
The Store signs each package with Microsoft's certificate when it is submitted, so Windows shows
no "Windows protected your PC" warning and no code-signing certificate has to be bought.
The GitHub installers stay as they are, unsigned, for people who don't use the Store.
rdAgent, rdCat, rdCluster and rdBridge are not in the Store.

## One-time setup (Oliver)

1. Open a free individual developer account in Partner Center (identity check by Microsoft).
2. Reserve the names rdLog, rdSkimmer and rdNexus (Apps and games → New product → MSIX or PWA app).
3. Done on 2026-12-11: rdLog, rdSkimmer and rdNexus are reserved (publisher "Red Dingo") and their identities are in `tools/msix/apps.json`. Each must be submitted by 2027-03-11 or the name reservation lapses.
4. When submitting, declare the restricted capabilities `runFullTrust` (a normal desktop program)
   and `unvirtualizedResources`. Reason to give for the second one: the program keeps its logbook and
   settings in the user's real AppData folder, shared with the installer version of the same program.

## Each release

On the Windows build PC, after the normal installer build, with the Windows SDK installed:

```powershell
tools\msix\build-msix.ps1 -App rdlog -Version 3.0.4 -Payload <folder the program runs from> -Icon <square PNG, 512 px or more> -Out <folder outside staging\<tag>>
```

The payload is the same set of files the installer puts into Program Files (the exe, the worker,
the contest engine and its definitions, DLLs). Keep the `.msix` out of the GitHub release folder:
an unsigned package cannot be installed outside the Store, so it would only confuse people.
Upload it in Partner Center as a new submission for that program.

Package versions are four numbers with a last 0 (`3.0.4` becomes `3.0.4.0`); each submission needs a
higher version than the last.

## What the programs must do in the Store build

- **Activation link:** the manifest registers `rdlog://` and `rdskimmer://`, so the button in the
  registration e-mail opens the program; the program reads the code from its command-line argument,
  as it does for the installer version.
- **Updates:** the Store updates the program. When it runs with a package identity
  (`GetCurrentPackageFullName` succeeds), the "version X is available" notice from suite.json should
  say "update it from the Microsoft Store" and must not offer a download.
- **Start at sign-in:** a packaged program must not write the `Run` key: its path names the
  version's folder under `WindowsApps`, which the Store replaces at every update, and the entry
  outlives an uninstall. A program with that setting declares a startup task (`startupTask` in
  `apps.json`, declared off; rdNexus: `rdNexusStartup`) and switches it with WinRT's `StartupTask`
  when it has a package identity. rdNexus does so from 2.0.1; the operator can also switch it in
  Task Manager ▸ Startup apps.
- **No self-updater:** a Store package must not download or run an installer. rdLog and rdNexus
  have none; rdNexus's "Check for updates" names the Store in the Store build (from 2.0.1).
- **Data:** file and registry virtualization is off, so the Store and installer builds use the same
  AppData folders. Uninstalling the Store version leaves that data in place, as the installers do.
