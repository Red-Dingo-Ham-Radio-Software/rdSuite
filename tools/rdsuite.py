#!/usr/bin/env python3
"""Stage, publish and record rdSuite releases (based on xSuite's tools/xsuite.py).

Standard library only (Python 3.9+), plus `git` and the GitHub CLI `gh`, so the
same tool runs on the Windows, macOS and Linux build machines.

  rdsuite.py stage    --app ID --version V --commit SHA [--commit-for PLATFORM=SHA ...]
                      [--repo PATH] [--notes FILE] [--date ISO] ASSET ...
  rdsuite.py publish  --tag TAG [--draft]
  rdsuite.py backfill --tag TAG --commit SHA [--commit-for PLATFORM=SHA ...] [--upload]
  rdsuite.py verify
  rdsuite.py site     PATH-TO-om0rx-rdSuite-server

Every release carries SHA256SUMS (one line per file, `sha256  name`, LF endings,
checkable with `sha256sum -c` or `shasum -a 256 -c`) and PROVENANCE.json (the
exact source commit of each platform's build and every file's hash and size).
`suite.json` lists every app and release; the website serves a copy at
https://rdsuite.om0rx.com/suite.json for the programs' update checks and the
rdSuite Manager. See docs/RELEASING.md and docs/MANIFEST.md.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import platform as host_platform
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "suite.json"
STAGING = Path(os.environ.get("RDSUITE_STAGING", ROOT / "staging"))
SUITE_REPO = "Red-Dingo-Ham-Radio-Software/rdSuite"
DOWNLOAD_BASE = f"https://github.com/{SUITE_REPO}/releases/download"
RELEASE_PAGE = f"https://github.com/{SUITE_REPO}/releases/tag"
PLATFORMS = ("windows", "macos", "linux")
GENERATED = ("SHA256SUMS", "PROVENANCE.json", "release-notes.md")


# --------------------------------------------------------------------------- helpers

def die(msg: str) -> None:
    sys.exit(f"rdsuite: {msg}")


def gh_exe() -> str:
    for candidate in (os.environ.get("RDSUITE_GH"), shutil.which("gh"),
                      os.path.expandvars(r"%LOCALAPPDATA%\Programs\gh\bin\gh.exe")):
        if candidate and Path(candidate).exists():
            return candidate
    die("GitHub CLI 'gh' not found (set RDSUITE_GH)")
    return ""


def run(cmd: list[str], **kw) -> str:
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", **kw)
    if res.returncode != 0:
        die(f"command failed: {' '.join(cmd)}\n{res.stderr.strip()}")
    return res.stdout


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def write_lf(path: Path, text: str) -> None:
    """UTF-8 with LF line endings on every OS, so SHA256SUMS checks on Linux and macOS."""
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def load_manifest() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def save_manifest(data: dict) -> None:
    data["updated"] = now_iso()
    write_lf(MANIFEST, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def find_app(data: dict, app_id: str) -> dict:
    for app in data["apps"]:
        if app["id"] == app_id.lower():
            return app
    die(f"unknown app '{app_id}' (known: {', '.join(a['id'] for a in data['apps'])})")
    return {}


def app_for_tag(data: dict, tag: str) -> tuple[dict, str]:
    name, _, version = tag.rpartition("-")
    for app in data["apps"]:
        if app["name"] == name:
            return app, version
    die(f"no app named '{name}' for tag {tag}")
    return {}, ""


def version_key(v: str):
    num, _, suffix = v.partition("-")
    nums = [int(x) if x.isdigit() else 0 for x in num.split(".")]
    tail = [int(x) if x.isdigit() else x for x in re.split(r"[.\-]", suffix)] if suffix else []
    return (nums, 0 if suffix else 1, [str(t).zfill(8) if isinstance(t, int) else t for t in tail])


def full_sha(text: str) -> str:
    if not re.fullmatch(r"[0-9a-f]{40}", text or ""):
        die(f"'{text}' is not a full 40-character commit")
    return text


def parse_commits(default: str, overrides: list[str]) -> dict:
    """--commit SHA plus --commit-for macos=SHA … → {"windows": sha, "macos": sha, "linux": sha}."""
    commits = {p: full_sha(default) for p in PLATFORMS}
    for item in overrides:
        platform, _, sha = item.partition("=")
        if platform not in PLATFORMS:
            die(f"--commit-for: unknown platform '{platform}'")
        commits[platform] = full_sha(sha)
    return commits


def parse_evidence(items: list[str], platforms: list[str]) -> dict:
    """--evidence "recorded: docs/releases/v3.0.2.md" or --evidence "macos=inferred: …" → {platform: text}."""
    result = {}
    for item in items:
        platform, sep, text = item.partition("=")
        if sep and platform in PLATFORMS:
            result[platform] = text
        else:
            for p in platforms:
                result.setdefault(p, item)
    return {p: result.get(p, "recorded") for p in platforms}


# Files on a release page that are not downloads of the program itself.
EXTRA_PATTERNS = (r"^SHA256SUMS$", r"^PROVENANCE\.json$", r"^LICENSE", r"^NOTICE", r"RELEASE-NOTES\.md$",
                  r"\.sha256$", r"-source\.(zip|tar\.gz)$", r"^hamlib-", r"^libusb-")


def classify(name: str, app: dict) -> dict | None:
    """Describe a release file as a download, or None for checksums, notes and bundled-library source."""
    low = name.lower()
    if any(re.search(p, name, re.I) for p in EXTRA_PATTERNS):
        return None
    if low.endswith((".exe", ".msi")) or "windows" in low:
        platform = "windows"
    elif low.endswith(".dmg") or "macos" in low or "darwin" in low:
        platform = "macos"
    elif low.endswith((".deb", ".rpm", ".appimage")) or "linux" in low:
        platform = "linux"
    else:
        return None
    if "arm64" in low or "aarch64" in low:
        arch = "arm64"
    elif "universal" in low:
        arch = "universal"
    elif platform == "macos" and not re.search(r"x86_64|x64|intel", low):
        arch = "arm64"  # the Mac builds are Apple Silicon
    else:
        arch = "x86_64"
    if low.endswith(".tar.gz"):
        fmt = "tar.gz"
    elif low.endswith(".exe"):
        fmt = app.get("installer_format", "exe")
    else:
        fmt = low.rsplit(".", 1)[-1]
    item = {"platform": platform, "arch": arch, "format": fmt}
    if "all-users" in low:
        item["variant"] = "all-users"
    elif "current-user" in low:
        item["variant"] = "current-user"
    elif "-cli-" in low:
        item["variant"] = "cli"
    return item


def describe(folder: Path, app: dict, tag: str, version: str, commits: dict, notes_date: str | None,
             evidence: list[str] | None = None) -> dict:
    """Writes SHA256SUMS and PROVENANCE.json into `folder` and returns the suite.json release entry."""
    files = sorted(p for p in folder.iterdir() if p.is_file() and p.name not in GENERATED and not p.name.startswith("."))
    if not files:
        die(f"no files in {folder}")
    sums = {p.name: sha256(p) for p in files}
    write_lf(folder / "SHA256SUMS", "".join(f"{h}  {n}\n" for n, h in sums.items()))
    downloads = []
    for p in files:
        item = classify(p.name, app)
        if not item:
            continue
        item.update(file=p.name, url=f"{DOWNLOAD_BASE}/{tag}/{p.name}", sha256=sums[p.name], size=p.stat().st_size)
        downloads.append(item)
    if not downloads:
        die(f"no installable downloads found in {folder}")
    built = sorted({d["platform"] for d in downloads}, key=PLATFORMS.index)
    used = {p: commits[p] for p in built}
    write_lf(folder / "PROVENANCE.json", json.dumps({
        "product": app["name"], "version": version, "tag": tag,
        "source_repository": app.get("source_repository", ""),
        "source_commits": used,
        # How each commit is known: "recorded" in the build record, or "inferred: <why>" when no record exists.
        "source_evidence": parse_evidence(evidence or [], built),
        "recorded": now_iso(), "recorded_on": host_platform.node(),
        "files": {n: {"sha256": h, "bytes": (folder / n).stat().st_size} for n, h in sums.items()},
    }, indent=2) + "\n")
    single = len(set(used.values())) == 1
    return {
        "version": version, "tag": tag, "date": notes_date or now_iso(),
        "notes": f"{RELEASE_PAGE}/{tag}",
        **({"source_commit": next(iter(used.values()))} if single else {}),
        "source_commits": used,
        "checksums": f"{DOWNLOAD_BASE}/{tag}/SHA256SUMS",
        "provenance": f"{DOWNLOAD_BASE}/{tag}/PROVENANCE.json",
        "downloads": sorted(downloads, key=lambda d: (PLATFORMS.index(d["platform"]), d.get("variant", ""), d["arch"], d["format"])),
    }


def record(data: dict, app: dict, release: dict) -> None:
    app["releases"] = [r for r in app.get("releases", []) if r["tag"] != release["tag"]] + [release]
    app["releases"].sort(key=lambda r: version_key(r["version"]), reverse=True)
    save_manifest(data)


# --------------------------------------------------------------------------- stage / publish

def cmd_stage(args) -> None:
    data = load_manifest()
    app = find_app(data, args.app)
    tag = f"{app['name']}-{args.version}"
    commits = parse_commits(args.commit, args.commit_for)
    if args.repo:
        for sha in set(commits.values()):
            run(["git", "-C", args.repo, "cat-file", "-e", f"{sha}^{{commit}}"])
        if run(["git", "-C", args.repo, "status", "--porcelain"]).strip():
            print("warning: the source checkout is not clean; make sure the binaries came from the commit given")
    out = STAGING / tag
    out.mkdir(parents=True, exist_ok=True)
    for asset in args.assets:
        shutil.copy2(asset, out / Path(asset).name)
    release = describe(out, app, tag, args.version, commits, args.date, args.evidence)
    notes = Path(args.notes).read_text(encoding="utf-8") if args.notes else ""
    write_lf(out / "release-notes.md", notes.rstrip() + "\n\n---\nVerify downloads with `SHA256SUMS`. "
             "`PROVENANCE.json` names the source commit of each build.\n")
    record(data, app, release)
    print(f"staged {tag}: {len(release['downloads'])} downloads in {out}; suite.json updated")


def cmd_publish(args) -> None:
    out = STAGING / args.tag
    if not out.is_dir():
        die(f"nothing staged for {args.tag} ({out})")
    data = load_manifest()
    app, version = app_for_tag(data, args.tag)
    files = [str(p) for p in sorted(out.iterdir()) if p.is_file() and p.name != "release-notes.md"]
    exists = subprocess.run([gh_exe(), "release", "view", args.tag, "-R", SUITE_REPO], capture_output=True).returncode == 0
    if exists:
        # Adding a platform to a published tag: never replace a published file, except the two lists.
        assets = json.loads(run([gh_exe(), "release", "view", args.tag, "-R", SUITE_REPO, "--json", "assets"]))["assets"]
        present = {a["name"] for a in assets}
        clash = [Path(f).name for f in files if Path(f).name in present and Path(f).name not in GENERATED]
        for name in clash:
            print(f"already on the release, kept: {name}")
        new = [f for f in files if Path(f).name not in clash]
        run([gh_exe(), "release", "upload", args.tag, "-R", SUITE_REPO, "--clobber"] + new)
        print(f"uploaded {len(new)} files to {args.tag}")
        return
    cmd = [gh_exe(), "release", "create", args.tag, "-R", SUITE_REPO, "--title", f"{app['name']} {version}",
           "--notes-file", str(out / "release-notes.md")]
    if args.draft:
        cmd.append("--draft")
    run(cmd + files)
    print(f"published {args.tag} ({len(files)} files){' as draft' if args.draft else ''}")


# --------------------------------------------------------------------------- backfill

def cmd_backfill(args) -> None:
    """Adds SHA256SUMS and PROVENANCE.json to a release that was published without them."""
    data = load_manifest()
    app, version = app_for_tag(data, args.tag)
    commits = parse_commits(args.commit, args.commit_for)
    info = json.loads(run([gh_exe(), "release", "view", args.tag, "-R", SUITE_REPO, "--json", "assets,publishedAt"]))
    names = [a["name"] for a in info["assets"] if a["name"] not in GENERATED]
    folder = STAGING / args.tag
    folder.mkdir(parents=True, exist_ok=True)
    for name in names:
        if not (folder / name).exists():
            run([gh_exe(), "release", "download", args.tag, "-R", SUITE_REPO, "-p", name, "-D", str(folder)])
    for extra in [p for p in folder.iterdir() if p.is_file() and p.name not in names and p.name not in GENERATED]:
        die(f"{extra} is not on the release; remove it from {folder}")
    release = describe(folder, app, args.tag, version, commits, info.get("publishedAt"), args.evidence)
    # A checksum list pasted into the notes must agree with the files.
    notes = run([gh_exe(), "release", "view", args.tag, "-R", SUITE_REPO, "--json", "body", "-q", ".body"])
    sums = dict(line.split("  ", 1)[::-1] for line in (folder / "SHA256SUMS").read_text().splitlines())
    for name, digest in re.findall(r"`([^`\s]+)`[^`\n]*`([0-9a-f]{64})`", notes):
        if name in sums and sums[name] != digest:
            die(f"{name}: the notes say {digest}, the file is {sums[name]}")
    record(data, app, release)
    if args.upload:
        run([gh_exe(), "release", "upload", args.tag, "-R", SUITE_REPO, "--clobber",
             str(folder / "SHA256SUMS"), str(folder / "PROVENANCE.json")])
        print(f"{args.tag}: SHA256SUMS and PROVENANCE.json uploaded")
    else:
        print(f"{args.tag}: written to {folder} (add --upload to put them on the release)")


# --------------------------------------------------------------------------- verify / site

def cmd_verify(_args) -> None:
    data = load_manifest()
    problems = []
    if data.get("schema") != 1:
        problems.append("schema must be 1")
    seen = set()
    for app in data["apps"]:
        if app["id"] in seen:
            problems.append(f"duplicate app id {app['id']}")
        seen.add(app["id"])
        for key in ("name", "summary", "role", "platforms", "page"):
            if not app.get(key):
                problems.append(f"{app['id']}: missing {key}")
        versions = [r["version"] for r in app.get("releases", [])]
        if versions != sorted(versions, key=version_key, reverse=True):
            problems.append(f"{app['id']}: releases not newest-first")
        for rel in app.get("releases", []):
            for platform, sha in rel.get("source_commits", {}).items():
                if not re.fullmatch(r"[0-9a-f]{40}", sha):
                    problems.append(f"{rel['tag']}: source commit for {platform} must be a full SHA")
            if not rel.get("source_commits"):
                problems.append(f"{rel['tag']}: no source commits")
            for d in rel["downloads"]:
                if not re.fullmatch(r"[0-9a-f]{64}", d.get("sha256", "")):
                    problems.append(f"{rel['tag']}: bad sha256 for {d.get('file')}")
                if not d["url"].startswith(f"{DOWNLOAD_BASE}/{rel['tag']}/"):
                    problems.append(f"{rel['tag']}: url outside its release: {d['url']}")
                if d["platform"] not in app["platforms"]:
                    problems.append(f"{rel['tag']}: {d['file']} is for {d['platform']}, not listed for the app")
    if problems:
        die("verify failed:\n  " + "\n  ".join(problems))
    total = sum(len(a.get("releases", [])) for a in data["apps"])
    print(f"suite.json OK: {len(data['apps'])} apps, {total} releases")


def cmd_site(args) -> None:
    """Copies suite.json to the website repository (public/suite.json), which serves it at /suite.json."""
    target = Path(args.server) / "public" / "suite.json"
    if not target.parent.is_dir():
        die(f"{target.parent} does not exist")
    cmd_verify(args)
    shutil.copy2(MANIFEST, target)
    print(f"copied to {target}; commit and deploy the website to publish it")


# --------------------------------------------------------------------------- main

def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("stage", help="collect a release, write SHA256SUMS and PROVENANCE.json, record it in suite.json")
    s.add_argument("--app", required=True)
    s.add_argument("--version", required=True)
    s.add_argument("--commit", required=True, help="full source commit the binaries were built from")
    s.add_argument("--commit-for", action="append", default=[], metavar="PLATFORM=SHA",
                   help="a different commit for one platform's build")
    s.add_argument("--evidence", action="append", default=[], metavar="[PLATFORM=]TEXT",
                   help='how the commit is known, e.g. "recorded: docs/releases/v3.0.2.md" (default: recorded)')
    s.add_argument("--repo", help="local checkout of the app, to check the commits exist")
    s.add_argument("--notes", help="release notes (Markdown file)")
    s.add_argument("--date", help="release date (ISO 8601); default: now")
    s.add_argument("assets", nargs="+")
    s.set_defaults(func=cmd_stage)
    pb = sub.add_parser("publish", help="create the GitHub release, or add files to it")
    pb.add_argument("--tag", required=True)
    pb.add_argument("--draft", action="store_true")
    pb.set_defaults(func=cmd_publish)
    b = sub.add_parser("backfill", help="add SHA256SUMS and PROVENANCE.json to a published release")
    b.add_argument("--tag", required=True)
    b.add_argument("--commit", required=True)
    b.add_argument("--commit-for", action="append", default=[], metavar="PLATFORM=SHA")
    b.add_argument("--evidence", action="append", default=[], metavar="[PLATFORM=]TEXT")
    b.add_argument("--upload", action="store_true")
    b.set_defaults(func=cmd_backfill)
    sub.add_parser("verify", help="check suite.json").set_defaults(func=cmd_verify)
    st = sub.add_parser("site", help="copy suite.json into the website repository")
    st.add_argument("server")
    st.set_defaults(func=cmd_site)
    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
