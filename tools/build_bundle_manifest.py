"""Build BUNDLE_MANIFEST.json -- a bit-exact inventory of the payload.

Every file under a6_872_proof_package/ is listed with its size, mode and SHA-256,
plus a role tag so a reader can see what each file is for.  The manifest covers
itself by exclusion: it is the one file not listed in it.

    python tools/build_bundle_manifest.py            # write
    python tools/build_bundle_manifest.py --check    # verify, exit 1 on drift

The `--check` form is what proves a published package has not been altered since
release, and what a reviewer runs before trusting anything else.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parents[1]
# In this repository the package IS the repository root (flattened layout).
PKG = HERE
MANIFEST = PKG / "BUNDLE_MANIFEST.json"

SKIP_DIRS = {"__pycache__", ".git", ".ipynb_checkpoints"}

ROLES = [
    ("AUDIT.md", "audit-matrix"),
    ("GAPS.md", "known-gaps"),
    ("ERRATA.md", "retractions"),
    ("CLAIM.md", "theorem-statement"),
    ("REVIEWER_HANDOFF.md", "entry-point"),
    ("LITERATURE.md", "priority-analysis"),
    ("ledger/", "evidence-ledger"),
    # Small inputs the shipped checkers READ.  Tagged, because an untagged
    # "other" is where a load-bearing file hides: without data/n5_minimal_census.txt
    # components.load_cases() returns a one-case universe and the core checkers
    # pass while checking almost nothing.
    ("data/", "checker-input"),
    ("audit/", "audit-matrix-builder"),
    ("src/verify_", "checker"),
    ("src/", "primitive"),
    ("verify/", "verification-driver"),
    ("audits/", "adversarial-audit"),
    ("math/", "derivation-record"),
    ("archives/", "bulk-binding"),
    ("witnesses/", "witness"),
    ("paper/", "manuscript"),
    ("regenerate/", "regeneration-recipe"),
]


def role_of(rel: str) -> str:
    for prefix, role in ROLES:
        if rel == prefix or rel.startswith(prefix):
            return role
    return "other"


def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def collect() -> list[dict]:
    out = []
    for p in sorted(PKG.rglob("*")):
        if not p.is_file():
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p == MANIFEST:
            continue
        rel = p.relative_to(PKG).as_posix()
        out.append({
            "path": rel,
            "bytes": p.stat().st_size,
            "mode": oct(p.stat().st_mode & 0o777)[2:].rjust(4, "0"),
            "sha256": sha256(p),
            "role": role_of(rel),
        })
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    files = collect()
    doc = {
        "schema": "a6-872-bundle-manifest-v1",
        "claim": "a(6) = 872",
        "note": ("Bit-exact inventory of the payload. The manifest is the one file "
                 "not listed in itself. Bulk artifacts that do not ship in git are "
                 "in archives/BULK_MANIFEST.json instead."),
        "builder_sha256": sha256(pathlib.Path(__file__)),
        "file_count": len(files),
        "total_bytes": sum(f["bytes"] for f in files),
        "files": files,
    }
    blob = json.dumps(doc, indent=1, sort_keys=True) + "\n"

    if args.check:
        if not MANIFEST.exists():
            print("BUNDLE_MANIFEST.json is missing")
            return 1
        old = json.loads(MANIFEST.read_text())
        was = {f["path"]: f["sha256"] for f in old["files"]}
        now = {f["path"]: f["sha256"] for f in files}
        added = sorted(set(now) - set(was))
        gone = sorted(set(was) - set(now))
        changed = sorted(p for p in set(was) & set(now) if was[p] != now[p])
        for p in added:
            print(f"  ADDED    {p}")
        for p in gone:
            print(f"  REMOVED  {p}")
        for p in changed:
            print(f"  CHANGED  {p}")
        if added or gone or changed:
            print(f"\nmanifest is STALE: {len(added)} added, {len(gone)} removed, "
                  f"{len(changed)} changed")
            return 1
        print(f"manifest matches: {len(files)} files, "
              f"{doc['total_bytes'] / 1e6:.1f} MB")
        return 0

    MANIFEST.write_text(blob)
    by_role: dict = {}
    for f in files:
        by_role[f["role"]] = by_role.get(f["role"], 0) + 1
    print(f"BUNDLE_MANIFEST.json: {len(files)} files, "
          f"{doc['total_bytes'] / 1e6:.1f} MB")
    for r, n in sorted(by_role.items(), key=lambda kv: -kv[1]):
        print(f"    {n:4d}  {r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
