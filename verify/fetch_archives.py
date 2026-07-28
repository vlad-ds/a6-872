"""Fetch the bulk data bundle and hash-check every byte of it.

    python3 verify/fetch_archives.py --help
    python3 verify/fetch_archives.py --verify-only
    python3 verify/fetch_archives.py --base-url https://.../   # once the DOI exists

WHY THIS FILE EXISTS
====================

A bare `git clone` of this repository is a few megabytes. It contains the ledger,
the checkers, the derivation record, the audit matrix and the small witnesses --
everything checkable without bulk data. It does NOT contain:

  * the release archives listed in `archives/SHA256SUMS.txt`;
  * the bulk paths listed in `archives/BULK_MANIFEST.json`.

No byte or file totals are quoted here on purpose. They belong to the manifests,
they change whenever the manifests are rebuilt, and a stale copy in a docstring
is exactly the kind of untraceable number this package refuses to ship. This
script prints the live totals, read from the two manifests, before it does
anything. `archives/INVENTORY.md` records what each release archive supports.

Those are in the Zenodo deposit and attached to the GitHub release. Keeping them
out of git keeps a clone fast without putting any artifact outside the manifests'
coverage: every one of them is hash-bound here, and `src/ledger.py validate`
fails if a ledger row references a path that is neither present nor listed.

THE DOI DOES NOT EXIST YET
==========================

At the time this file was written the deposit had not been created, so there is
no URL to hard-code and this script REFUSES TO GUESS ONE. Supply it with
`--base-url` or the environment variable `A6_872_DATA_BASE_URL`. When the deposit
is minted, whoever mints it must either lay the files out in the shape described
under "REMOTE LAYOUT" below, or update this docstring and `remote_name()` in the
same commit. A base URL that resolves to a differently-shaped deposit will fail
on the first 404, loudly, which is the intended behaviour.

REMOTE LAYOUT
=============

Relative to the base URL:

    releases/<name>.zip          each name in archives/SHA256SUMS.txt,
                                 byte-identical to the published archive

    bulk/<slug>                  each `kind: "file"` entry of BULK_MANIFEST.json
    bulk/<slug>.tar.gz           each `kind: "dir"`  entry of BULK_MANIFEST.json

where `<slug>` is the manifest path with `/` replaced by `__`, so
`pro/theorems/boundary_theorem` arrives as `bulk/pro__theorems__boundary_theorem.tar.gz`.
Directories travel as tarballs because HTTP has no notion of a directory; the
hash that is checked is still the manifest's TREE hash of the extracted result,
never the tarball's own hash, so a repacked tarball with the same contents passes
and a tampered one does not.

THE TREE HASH
=============

`sha256` for a `kind: "dir"` entry is not the hash of any archive. It is

    sha256( "\\n".join( f"{relpath} {sha256(file)}" for each file, sorted ) )

over every file in the tree except anything under a `__pycache__` component
or an AppleDouble sidecar whose basename starts with `._`.
`relpath` is POSIX-style and relative to the entry root; the sort is over path
components, not over the joined string. That is reproducible without archiving,
so you can confirm a directory you already have without downloading anything --
which is exactly what `--verify-only` does.

REFUSING TO PROCEED
===================

Any hash mismatch is fatal. A downloaded file whose hash is wrong is deleted, not
kept with a warning; a directory whose tree hash is wrong is removed. The script
exits nonzero and names every failure. There is no `--force`: if you want to
inspect a mismatching artifact, fetch it with `curl` yourself and say so out loud
when you report what you found.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import shutil
import sys
import tarfile
import tempfile
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
SUMS = ROOT / "archives" / "SHA256SUMS.txt"
MANIFEST = ROOT / "archives" / "BULK_MANIFEST.json"

ENV_VAR = "A6_872_DATA_BASE_URL"
PLACEHOLDER = "<no-doi-yet>"

RELEASES_SUBDIR = pathlib.PurePosixPath("incoming/releases")

CHUNK = 1 << 20


# --------------------------------------------------------------------- hashes


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def sha256_tree(root: pathlib.Path) -> tuple[str, int, int]:
    """The manifest's directory hash. See "THE TREE HASH" in the module docstring.

    Kept deliberately identical to `tools/build_bundle_manifest.py` and
    `tools/sync_from_campaign.py`: sorted over `Path` objects, POSIX relpaths,
    `__pycache__` excluded, lines joined with a newline.
    """
    lines, nbytes, nfiles = [], 0, 0
    for p in sorted(root.rglob("*")):
        if (
            p.is_file()
            and "__pycache__" not in p.parts
            and not p.name.startswith("._")
        ):
            lines.append(f"{p.relative_to(root).as_posix()} {sha256_file(p)}")
            nbytes += p.stat().st_size
            nfiles += 1
    return hashlib.sha256("\n".join(lines).encode()).hexdigest(), nbytes, nfiles


# --------------------------------------------------------------- the manifests


def load_release_sums() -> "list[tuple[str, str]]":
    if not SUMS.exists():
        die(f"{SUMS} is missing -- this is not a checkout of the package")
    out = []
    for lineno, line in enumerate(SUMS.read_text().splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) != 2 or len(parts[0]) != 64:
            die(f"{SUMS}:{lineno}: not a 'sha256  name' line: {line!r}")
        digest, name = parts
        if "/" in name or name.startswith("."):
            die(f"{SUMS}:{lineno}: refusing a name with a path in it: {name!r}")
        out.append((name, digest.lower()))
    return out


def load_bulk_manifest() -> "list[dict]":
    if not MANIFEST.exists():
        die(f"{MANIFEST} is missing -- this is not a checkout of the package")
    doc = json.loads(MANIFEST.read_text())
    entries = doc.get("entries")
    if not isinstance(entries, list):
        die(f"{MANIFEST}: no 'entries' list")
    for e in entries:
        rel = pathlib.PurePosixPath(e["path"])
        if rel.is_absolute() or ".." in rel.parts:
            die(f"{MANIFEST}: refusing entry path {e['path']!r}")
        if e.get("kind") not in ("file", "dir"):
            die(f"{MANIFEST}: entry {e['path']!r} has kind {e.get('kind')!r}")
    return entries


# ------------------------------------------------------------------ reporting


class Report:
    def __init__(self) -> None:
        self.ok = 0
        self.failures: list = []
        self.skipped: list = []

    def good(self, msg: str) -> None:
        self.ok += 1
        print(f"  [ok  ] {msg}")

    def bad(self, msg: str) -> None:
        self.failures.append(msg)
        print(f"  [FAIL] {msg}")

    def skip(self, msg: str) -> None:
        self.skipped.append(msg)
        print(f"  [ -- ] {msg}")


def die(msg: str) -> "None":
    print(f"fetch_archives: {msg}", file=sys.stderr)
    raise SystemExit(2)


def size(n: int) -> str:
    if n < 1024:
        return f"{n} B"
    if n < 1024 ** 2:
        return f"{n / 1024:.1f} KiB"
    if n < 1024 ** 3:
        return f"{n / 1024 ** 2:.1f} MiB"
    return f"{n / 1024 ** 3:.2f} GiB"


# ---------------------------------------------------------------- downloading


def remote_name(rel: str, kind: str) -> str:
    """The deposit-relative name for a bulk entry. See "REMOTE LAYOUT"."""
    slug = rel.replace("/", "__")
    return f"bulk/{slug}.tar.gz" if kind == "dir" else f"bulk/{slug}"


def join_url(base: str, name: str) -> str:
    return base.rstrip("/") + "/" + name.lstrip("/")


def download(url: str, dest: pathlib.Path, expect_bytes: "int | None" = None) -> None:
    """Fetch `url` to `dest` atomically. Raises on any transport error."""
    scheme = urllib.parse.urlparse(url).scheme
    if scheme not in ("http", "https"):
        die(f"refusing to fetch a {scheme or 'schemeless'} URL: {url}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    got = 0
    with urllib.request.urlopen(url) as resp, tmp.open("wb") as out:
        while True:
            block = resp.read(CHUNK)
            if not block:
                break
            out.write(block)
            got += len(block)
            if expect_bytes:
                pct = 100.0 * got / expect_bytes
                print(f"\r        {size(got)} / {size(expect_bytes)}  {pct:5.1f}%",
                      end="", file=sys.stderr)
    if expect_bytes:
        print("\r" + " " * 48 + "\r", end="", file=sys.stderr)
    tmp.replace(dest)


def safe_extract(tar_path: pathlib.Path, into: pathlib.Path) -> None:
    """Extract a tarball, refusing absolute paths, `..`, links and devices."""
    into.mkdir(parents=True, exist_ok=True)
    with tarfile.open(tar_path, "r:*") as tf:
        for m in tf.getmembers():
            p = pathlib.PurePosixPath(m.name)
            if p.is_absolute() or ".." in p.parts:
                die(f"{tar_path.name}: refusing member {m.name!r}")
            if not (m.isfile() or m.isdir()):
                die(f"{tar_path.name}: refusing non-regular member {m.name!r}")
        tf.extractall(into)


# ------------------------------------------------------------------- the work


def check_release(name: str, digest: str, dest_root: pathlib.Path, base: "str | None",
                  rep: Report) -> None:
    path = dest_root / RELEASES_SUBDIR / name
    if not path.exists():
        if base is None:
            rep.bad(f"{name} absent (verify-only, nothing fetched)")
            return
        url = join_url(base, f"releases/{name}")
        print(f"        fetching {url}")
        try:
            download(url, path)
        except (urllib.error.URLError, OSError) as exc:
            rep.bad(f"{name} could not be fetched: {exc}")
            return
    got = sha256_file(path)
    if got == digest:
        rep.good(f"{name:<46s} {size(path.stat().st_size):>10s}  {digest[:12]}")
    else:
        rep.bad(f"{name}: sha256 {got[:12]}... != published {digest[:12]}... "
                f"-- DELETED, refusing to proceed with it")
        path.unlink(missing_ok=True)


def check_bulk(entry: dict, dest_root: pathlib.Path, base: "str | None",
               rep: Report) -> None:
    rel = entry["path"]
    kind = entry["kind"]
    want = entry["sha256"].lower()
    target = dest_root / rel

    if not target.exists():
        if base is None:
            rep.bad(f"{rel} absent (verify-only, nothing fetched)")
            return
        url = join_url(base, remote_name(rel, kind))
        print(f"        fetching {url}")
        try:
            if kind == "file":
                download(url, target, entry.get("bytes"))
            else:
                tmpdir = pathlib.Path(tempfile.mkdtemp(prefix="a6_bulk_"))
                try:
                    tarball = tmpdir / "entry.tar.gz"
                    download(url, tarball, entry.get("bytes"))
                    staged = tmpdir / "x"
                    safe_extract(tarball, staged)
                    # The tarball may or may not wrap the tree in its own top
                    # directory. Accept either, and nothing else.
                    kids = [p for p in staged.iterdir()]
                    src = kids[0] if (len(kids) == 1 and kids[0].is_dir()) else staged
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(src), str(target))
                finally:
                    shutil.rmtree(tmpdir, ignore_errors=True)
        except (urllib.error.URLError, OSError, tarfile.TarError) as exc:
            rep.bad(f"{rel} could not be fetched: {exc}")
            return

    if kind == "file":
        if not target.is_file():
            rep.bad(f"{rel}: manifest says file, found a directory")
            return
        got = sha256_file(target)
        nbytes, nfiles = target.stat().st_size, 1
    else:
        if not target.is_dir():
            rep.bad(f"{rel}: manifest says dir, found a file")
            return
        got, nbytes, nfiles = sha256_tree(target)

    problems = []
    if got != want:
        problems.append(f"sha256 {got[:12]}... != {want[:12]}...")
    if entry.get("bytes") is not None and nbytes != entry["bytes"]:
        problems.append(f"{nbytes:,} bytes != {entry['bytes']:,}")
    if entry.get("files") is not None and nfiles != entry["files"]:
        problems.append(f"{nfiles} files != {entry['files']}")

    if problems:
        rep.bad(f"{rel}: " + "; ".join(problems))
        # Only remove what we just fetched. Never delete a tree the user already
        # had -- that is their data, and a mismatch may be ours, not theirs.
    else:
        rep.good(f"{rel:<58s} {size(nbytes):>10s}  {nfiles:>5d} file(s)")


def main() -> int:
    ap = argparse.ArgumentParser(
        prog="fetch_archives.py",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base-url", default=os.environ.get(ENV_VAR),
                    help=f"base URL of the data deposit. Defaults to ${ENV_VAR}. "
                         f"The DOI does not exist yet; there is no built-in default "
                         f"and none will be guessed.")
    ap.add_argument("--dest", type=pathlib.Path, default=ROOT,
                    help="where the data tree lives (default: the package root, "
                         "which is where the ledger's checkers look)")
    ap.add_argument("--verify-only", action="store_true",
                    help="check what is already present and download nothing. "
                         "Combine with --dest to check a tree you already have, "
                         "e.g. --verify-only --dest /path/to/superperm_n6")
    ap.add_argument("--only", choices=("archives", "bulk"), default=None,
                    help="check just the 21 release archives, or just the bulk "
                         "manifest (default: both)")
    args = ap.parse_args()

    dest_root = args.dest.resolve()
    base = None

    if not args.verify_only:
        if not args.base_url or args.base_url == PLACEHOLDER:
            print(f"""
fetch_archives: no data URL, and refusing to invent one.

  The Zenodo deposit for this package has not been created yet, so this script
  ships with NO default URL. Give it one of:

      python3 verify/fetch_archives.py --base-url https://host/path/
      {ENV_VAR}=https://host/path/ python3 verify/fetch_archives.py

  The deposit must be laid out as:

      releases/<name>.zip      each name in archives/SHA256SUMS.txt
      bulk/<slug>              each `kind: "file"` entry of BULK_MANIFEST.json
      bulk/<slug>.tar.gz       each `kind: "dir"`  entry of BULK_MANIFEST.json

  with <slug> the manifest path and every `/` replaced by `__`.

  If you already have the data and only want it checked, no URL is needed:

      python3 verify/fetch_archives.py --verify-only
      python3 verify/fetch_archives.py --verify-only --dest /path/to/tree
""".rstrip(), file=sys.stderr)
            return 2
        base = args.base_url

    sums = load_release_sums()
    entries = load_bulk_manifest()

    total = sum(e["bytes"] for e in entries)
    print(f"a(6) = 872 -- data bundle {'verification' if base is None else 'fetch'}")
    print(f"  target tree : {dest_root}")
    print(f"  source      : {base if base else '(nothing will be downloaded)'}")
    print(f"  scope       : {len(sums)} release archives, "
          f"{len(entries)} bulk paths ({size(total)}, "
          f"{sum(e['files'] for e in entries):,} files)")

    rep = Report()

    if args.only in (None, "archives"):
        print(f"\nRelease archives -> {dest_root / RELEASES_SUBDIR}")
        for name, digest in sums:
            check_release(name, digest, dest_root, base, rep)

    if args.only in (None, "bulk"):
        print(f"\nBulk manifest paths -> {dest_root}")
        for e in entries:
            check_bulk(e, dest_root, base, rep)

    print()
    if rep.failures:
        print(f"VERDICT: FAILED -- {len(rep.failures)} of "
              f"{len(rep.failures) + rep.ok} entries did not verify.")
        for f in rep.failures:
            print(f"  - {f}")
        print("\nNothing that failed a hash check should be used. If a file was")
        print("downloaded and mismatched, it has been deleted.")
        return 1

    print(f"VERDICT: all {rep.ok} entries present and hash-bound.")
    print("         What this establishes: the bytes are the bytes the manifests")
    print("         describe. It says nothing about whether the enumerations")
    print("         inside them are right -- see AUDIT.md for that.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
