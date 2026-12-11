# suite.json, the rdSuite update manifest

`suite.json` is the one machine-readable list of every rdSuite program and
every published release. Programs read it to say "version X is available"; the
rdSuite Manager will install and update from it. It is written only by
`tools/rdsuite.py`.

Clients fetch it from **https://rdsuite.om0rx.com/suite.json** (a copy of the
file in this repository; `Cache-Control: max-age=900`). Fetch it at most once a
day, send nothing but a plain GET (no installation number, callsign or code),
and let the user turn the check off.

## Shape

```jsonc
{
  "schema": 1,
  "updated": "2026-12-11T12:00:00Z",
  "site": "https://rdsuite.om0rx.com",
  "apps": [{
    "id": "rdlog",                      // stable key, as in the registration server
    "name": "rdLog",                    // also the tag prefix: rdLog-3.0.2
    "summary": "...",
    "role": "core",                     // core | station | companion
    "platforms": ["windows", "macos", "linux"],
    "page": "https://rdsuite.om0rx.com/rdlog",
    "installer_format": "nsis",         // nsis | inno (Windows .exe)
    "releases": [{                      // newest first
      "version": "3.0.2",
      "tag": "rdLog-3.0.2",
      "date": "2026-12-04T23:54:37Z",
      "notes": "https://github.com/Red-Dingo-Ham-Radio-Software/rdSuite/releases/tag/rdLog-3.0.2",
      "source_commit": "…",             // present when every platform came from one commit
      "source_commits": { "windows": "…", "macos": "…", "linux": "…" },
      "checksums": ".../SHA256SUMS",
      "provenance": ".../PROVENANCE.json",
      "downloads": [{
        "platform": "windows",          // windows | macos | linux
        "arch": "x86_64",               // x86_64 | arm64 | universal
        "format": "nsis",               // nsis | inno | dmg | zip | deb | tar.gz | appimage
        "variant": "current-user",      // optional: current-user | all-users | cli
        "file": "rdLog-3.0.2-windows-x86_64-current-user-setup.exe",
        "url": "https://github.com/.../releases/download/rdLog-3.0.2/...",
        "sha256": "…",
        "size": 61462638
      }]
    }]
  }]
}
```

## Rules for clients

- **Latest for my machine** = the first entry in `releases` with a `downloads`
  item for the client's `platform` (and `arch`). Platforms can lag behind.
- Compare versions as dotted numbers; a suffix (`-beta.1`) sorts before the
  plain version. Never offer a downgrade.
- Verify a downloaded file's `sha256` before running it.
- Silent installs: `nsis` → `/S`, `inno` → `/VERYSILENT /SUPPRESSMSGBOXES /NORESTART`,
  `dmg` → mount and copy, `zip` (macOS) → replace the app in /Applications,
  `deb` → `apt install ./file.deb`.
- Ignore unknown fields; `schema` changes only for breaking changes.
