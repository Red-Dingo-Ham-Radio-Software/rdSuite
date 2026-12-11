#!/usr/bin/env bash
# One-off (2026-12-11): SHA256SUMS and PROVENANCE.json for the releases published without them.
# Commits from each program's build records; where none exists the evidence says how it was inferred.
set -euo pipefail
cd "$(dirname "$0")/.."
UP="${UPLOAD:-}"
b() { python3 tools/rdsuite.py backfill "$@" ${UP:+--upload}; }
b --tag rdLog-3.0.2 --commit 1a58b6e778cdb33d7d1625028894653452f6bd17 --evidence "recorded: om0rx-rdLog docs/releases/v3.0.2.md"
b --tag rdLog-3.0.1 --commit cd10381271925fd3c7ce48c43ed6d739438c43a9 --evidence "recorded: om0rx-rdLog docs/releases/v3.0.1.md"
b --tag rdLog-3.0.0 --commit a6881a570f769bbf1de0b30ba2d7330fb1257a42 --evidence "recorded: om0rx-rdLog docs/releases/v3.0.0.md"
b --tag rdBridge-2.0.1 --commit bd76e888b5b3389a3bc3904778f8142b95c0ebf0 --evidence "recorded: om0rx-rdBridge CHANGELOG.md and the zip's build record"
b --tag rdBridge-2.0.0 --commit 3cedd6dacf6592e760c86d9aa2c6f1b7816d419a --evidence "recorded: om0rx-rdBridge CHANGELOG.md and the zip's build record"
b --tag rdCluster-2.0.0 --commit d74b5f455a726631df7b95c8a72d1b548c8cb4cf --evidence "recorded: the zip's build record (source=)"
b --tag rdCat-2.0.0 --commit 6c7ad0e076755d4f36615791cd53bfe9d606417c --evidence "recorded: the zip's build record (source=)"
b --tag rdNexus-2.0.0 --commit 84d9c1c1ce07ec8e9e9b42c0ae6e8cb86b6e1181 \
  --evidence "windows=recorded: om0rx-rdNexus docs/xlog/CANDIDATE_2.0.0.md and the release notes" \
  --evidence "inferred: no per-platform build record; the release notes name this commit for the release and main held no later app code when these files were built"
b --tag rdAgent-3.11.13 --commit fff913b57cbd0c154f149e0a4a2874fc2b750fc6 --evidence "inferred: the 'Release rdAgent 3.11.13' commit; no later commit before the upload"
b --tag rdAgent-3.11.12 --commit 10eabbc5aaa85f7579027c5f1ae0e552d598557a --evidence "inferred: the 'Release rdAgent 3.11.12' commit; no later commit before the upload"
b --tag rdAgent-3.10.0 --commit 6f3e6e7def06d54f525a09b258c357193e7089fe --evidence "inferred: the 'Release rdAgent 3.10.0' commit; no later commit before the upload"
b --tag rdSkimmer-2.1.0 --commit 75498cd4ad16e5c696d87ecd813d8b2fe42bbf0d \
  --commit-for macos=e63a72b4cc0b15c012cda4ea0d4ae9917b2856b5 --commit-for linux=e63a72b4cc0b15c012cda4ea0d4ae9917b2856b5 \
  --evidence "windows=inferred: the only commit before the upload (tag build-inputs)" \
  --evidence "macos=inferred: the binaries embed 2.1.0+e63a72b4; built with uncommitted build fixes that were committed afterwards as 3d0dab800a9e58f8c34eb087c37988e50c8b7af1" \
  --evidence "linux=inferred: same working tree as macOS (e63a72b4 plus the fixes later committed as 3d0dab800a9e58f8c34eb087c37988e50c8b7af1); the binaries carry no commit"
b --tag rdSkimmer-2.0.0 --commit 27f9ea59756c662e8e21ea117cd5463357b9620d --evidence "inferred: the only commit before the upload"
python3 tools/rdsuite.py verify
