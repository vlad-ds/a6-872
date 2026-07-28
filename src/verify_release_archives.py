"""Extract the five late Pro release archives and run their SHIPPED verifiers.

Five ledger rows depend on this file:

  cellclass:d4-l3s1-metric    (1,3) s=1 j=1 x=0
  cellclass:d4-l3s2           (1,3) s=2 j=1 x=0
  cellclass:d4-l3s4           (1,3) s=4 j=1 x=0
  cellclass:d4-l2s1j2-metric  (2,2) s=1 j=2 x=0   (the recut manifest)
  cellclass:d4-l3s3           (1,3) s=3 j=1 x=0   THE LAST CELL

The first four were the archives an outside replay refused to sign purely because they
had never been downloaded (`finding:residual-replay-r1`).  They are now staged in
`incoming/releases/` and their outer hashes match what their author published.

WHAT THIS BUYS, AND WHAT IT DOES NOT.  Each release's `verify_release.py` is the
AUTHOR'S OWN code checking the AUTHOR'S OWN frozen logs and binaries.  A passing
run means the archive is internally consistent, its checksum manifest holds, and
its advertised scalars are the ones in its files.  It is NOT an independent replay
of the enumeration -- nothing here regenerates a catalogue with our primitives.
That is why the dependent rows sit at `receipts` and not at `V-orch`.

What we DO check independently is every scalar, in `src/verify_l3_s4.py`,
`src/verify_l3_s3_reduction.py` and the ledger notes, off our own `table:M`.

ONE PORTABILITY DEFECT, in the same family as the ones Sol-B reported (a hardcoded
`/mnt/data` path, an absolute-path CHECKSUMS manifest): `l3_s1`'s C++ source
includes `<bits/stdc++.h>`, which is libstdc++-only and absent under Apple libc++,
so its verifier cannot compile out of the box on this machine.  We do NOT patch the
release -- we put a shim header on `CPLUS_INCLUDE_PATH` so the UNMODIFIED verifier
runs.  Recorded rather than silently worked around.

Run:  python src/verify_release_archives.py
"""
from __future__ import annotations

import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
RELEASES = ROOT / "incoming" / "releases"

# name -> (published sha256, the scalars the ledger records, so a silent drift in
# the archive shows up here rather than in a note nobody re-reads)
ARCHIVES = {
    "l3_s1_complete_release": (
        "49a603a487f58099f64bd5acccaf85196d62d9772c919e89b4139f1d8930b3ad",
        {"kernels": 968, "kernel_layouts": 609987, "chain_specs": 84,
         "raw_templates": 112922, "unique_external_records": 63782,
         "class_complement_matches": 0, "whole_cell_empty": True,
         "cell": {"e": 1, "l": 3, "s": 1, "v": 27, "kappa": 26, "B": 27,
                  "Delta": 14, "j": 1, "x": 0, "beta": 0}},
    ),
    "l3_s2_complete_release_v2": (
        "bcd08f010c36982536d306a6e238e1dcb48743e62abfcd3a2dd7f026d4bacd73",
        {"T2_records": 1060, "U2_records": 30462, "whole_cell_empty": True},
    ),
    "s1_j2_x0_complete_release_v2": (
        "68161b1770f21e51d1a7303a629fac485061ab9828fd641b98cad6a93ef48037",
        {"whole_cell_empty": True, "one_component_zero": True,
         "compact_records": 58047, "matrix_jobs": 60, "viable_pairs": 20,
         "cell": {"e": 2, "l": 2, "s": 1, "kappa": 25, "B": 27, "Delta": 9,
                  "j": 2, "x": 0, "beta": 0}},
    ),
    "l3_s4_complete_release": (
        "281ecff6b749afabb8387b91135e2fbe6bb0474c8a0909fdd09ca63e836bf394",
        {"branches": 16, "layout_counts": [909, 438, 171, 45],
         "beta0_whole_branch_empty": True,
         "whole_cell_empty_with_external_beta1": True,
         "catalogue_records": {"L4_d0": 85500, "L4_d1": 148376,
                               "L4_d2": 167494, "L4_d3": 153688,
                               "L5_d0": 1839000, "L5_d1": 3245404,
                               "L5_d2": 3728348, "L5_d3": 3487814},
         "five_loop_kernels": {"d0": 76625, "d1": 1670256,
                               "d2": 16861783, "d3": 104683172},
         "cell": {"e": 1, "l": 3, "s": 4, "v": 27, "kappa": 23, "B": 24,
                  "Delta": 11, "j": 1, "x": 0, "beta": 0}},
    ),
    "l3_s3_final_release": (
        "cd6123aec6c97bbe4734c6fbecdbd749e7c0d5c35836ea1731d35dea5c8a551d",
        {"branches": 15, "catalogue_records": 705944,
         "configurations": 250666902, "side_pairs": 2795, "residuals": 0,
         "l4_d4_records": 122372, "original_shards": 1658,
         "independent_replay_shards": 1419, "load_bearing_shards": 154,
         "beta0_whole_branch_empty": True,
         "whole_cell_empty_with_external_beta1": True,
         "cell": {"e": 1, "l": 3, "s": 3, "v": 27, "kappa": 24, "B": 25,
                  "Delta": 12, "j": 1, "x": 0, "beta": 0}},
    ),
}

SHIM = """// libstdc++ convenience header, absent from libc++.  Replay shim only --
// the release source is NOT modified.
#pragma once
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <deque>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <queue>
#include <set>
#include <sstream>
#include <string>
#include <tuple>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>
"""

FAIL: list[str] = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def subset(want, got) -> bool:
    """Every key of `want` present in `got` with an equal value, recursively."""
    if isinstance(want, dict):
        return isinstance(got, dict) and all(
            k in got and subset(v, got[k]) for k, v in want.items())
    return want == got


def main() -> int:
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="release_replay_"))
    shim = tmp / "shim" / "bits"
    shim.mkdir(parents=True)
    (shim / "stdc++.h").write_text(SHIM)
    env = dict(os.environ)
    env["CPLUS_INCLUDE_PATH"] = str(tmp / "shim")

    try:
        for name, (want_sha, want_out) in ARCHIVES.items():
            print(f"\n{name}")
            zp = RELEASES / f"{name}.zip"
            if not zp.exists():
                check(False, f"{zp.relative_to(ROOT)} is not staged")
                continue
            check(sha256(zp) == want_sha,
                  f"outer sha256 matches the published {want_sha[:8]}...")

            # One archive at a time, into its own directory, removed before the
            # next.  Extracting all five at once peaked near 200 MB of scratch and
            # exhausted a tight /var/folders on 2026-07-28; peak is now one archive.
            work = tmp / f"x_{name}"
            try:
                with zipfile.ZipFile(zp) as z:
                    bad = [n for n in z.namelist()
                           if n.startswith("/")
                           or ".." in pathlib.PurePosixPath(n).parts]
                    check(not bad, f"all {len(z.namelist())} member names traversal-safe")
                    z.extractall(work)

                home = work / name
                if not home.is_dir():                   # some cut without a top dir
                    home = work
                verifier = home / "verify_release.py"
                if not verifier.exists():
                    check(False, f"{name} ships no verify_release.py")
                    continue

                r = subprocess.run([sys.executable, "verify_release.py"], cwd=home,
                                   capture_output=True, text=True, env=env)
            finally:
                shutil.rmtree(work, ignore_errors=True)
            check(r.returncode == 0,
                  f"its own verify_release.py exits 0"
                  + ("" if r.returncode == 0 else
                     f" -- got {r.returncode}: {r.stderr.strip().splitlines()[-1:]}"))
            if r.returncode != 0:
                continue

            try:
                got = json.loads(r.stdout.strip().splitlines()[-1])
            except (ValueError, IndexError):
                check(False, f"its output is JSON ({r.stdout.strip()[:80]!r})")
                continue
            check(got.get("all_passed", True) is True, "it reports all_passed")
            for k, v in want_out.items():
                check(k in got and subset(v, got[k]),
                      f"{k} = {json.dumps(v)}" if not isinstance(v, dict)
                      else f"{k} matches the ledger on {len(v)} fields")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print()
    if FAIL:
        print(f"{len(FAIL)} FAILURES")
        for f in FAIL:
            print(f"  - {f}")
        return 1
    print("all five archives staged, hash-bound, and their own verifiers pass, "
          "reproducing every scalar the ledger records")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
