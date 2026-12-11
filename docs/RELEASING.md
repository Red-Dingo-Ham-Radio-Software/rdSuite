# Publishing an rdSuite release

Every program is built from its own repository. A finished build is published
here with `tools/rdsuite.py` (Python 3.9+, `git`, an authenticated `gh`). It
works the same on Windows, macOS and Linux.

Every release carries **SHA256SUMS** and **PROVENANCE.json**, and is listed in
**suite.json**, which the website serves at https://rdsuite.om0rx.com/suite.json
for the programs' update checks.

## 1. Stage

After building and recording provenance in the program's own repository:

```sh
python tools/rdsuite.py stage --app rdlog --version 3.0.3 \
    --commit <full build commit> --repo ../OM0RX-xLog \
    --notes notes/rdLog-3.0.3.md \
    path/to/rdLog-3.0.3-windows-x86_64-current-user-setup.exe \
    path/to/rdLog-3.0.3-macOS-arm64.dmg ...
```

- `--commit` is the exact commit the binaries were built from. When one
  platform was built from another commit, add `--commit-for macos=<sha>`.
- Files go to `staging/<Name>-<version>/` (git-ignored) with `SHA256SUMS`,
  `PROVENANCE.json` and `release-notes.md`; `suite.json` gets the release.
- Staging the same tag again with more files (for example macOS a day after
  Windows) rewrites both lists over everything in the folder.

## 2. Publish

```sh
python tools/rdsuite.py publish --tag rdLog-3.0.3        # --draft to check first
python tools/rdsuite.py site ../om0rx-rdSuite-server     # copies suite.json
git add suite.json && git commit -m "rdLog 3.0.3" && git push
```

Then commit and deploy the website (`bash deploy/deploy.sh` there). Publish
the GitHub release **before** suite.json reaches the website: the manifest must
never point at files that do not exist yet.

## Releases published without the lists

```sh
python tools/rdsuite.py backfill --tag rdLog-3.0.2 --commit <sha> [--commit-for linux=<sha>] --upload
```

downloads the release's files, writes both lists, checks any checksums pasted
in the notes against the files, uploads the lists and records the release in
suite.json.

## Rules

- Never reuse a version for different binaries; never replace a published file
  (only SHA256SUMS and PROVENANCE.json are rewritten when a platform is added).
- Screenshots and notes are public: no tokens, private paths, server addresses
  or personal logbook contents.
