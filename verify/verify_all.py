"""One command, one verdict line.

    python verify/verify_all.py --tier 1     seconds   arithmetic only, no data needed
    python verify/verify_all.py --tier 2     minutes   every ledger checker
    python verify/verify_all.py --tier 3     ~1 hour   replay all shipped archive verifiers

Tiers are cumulative: tier 2 runs tier 1 first.

WHAT EACH TIER ACTUALLY ESTABLISHES, stated so that a passing run is not read as
more than it is:

  tier 1  The arithmetic backbone: the verified M(B) table, the partition maxima
          F_r, the two unconditional filters, the confinement identities, and that
          the 209 cells sum correctly per level.  This is the part of the proof
          that needs no data and no trust -- it is recomputed from scratch here.

  tier 2  Every claim in the ledger that carries a checker re-runs and passes, and
          the ledger validates structurally: no dangling dependency, no rung
          resting on an open cell class, no canonical-only kill reaching an
          all-object bound without the scope bridge.

  tier 3  Each release archive's OWN verifier runs against the hash-bound zip.
          NOTE WHAT THIS IS NOT: those verifiers are the producing thread's code
          checking the producing thread's frozen logs.  A pass means the archive
          is internally consistent and matches its published hash.  It is not an
          independent replay of the enumeration.  See AUDIT.md for which cells
          have been independently replayed and which have not.

Exit code is 0 only if every check in the requested tier passes.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
PY = sys.executable

TIER1 = [
    ("M(B) table, F_r partition maxima, filters, the cell partition",
     [PY, "src/verify_d4_priced.py"]),
    ("the last cell: (1,3) s=3 j=1 x=0", [PY, "src/verify_l3_s3.py"]),
    ("(1,3) s=4 j=1 x=0", [PY, "src/verify_l3_s4.py"]),
    ("(1,3) s=3 reduction, incl. the WITHDRAWN inference", [PY, "src/verify_l3_s3_reduction.py"]),
    ("delta=3 priced column", [PY, "src/verify_d3_priced.py"]),
    ("the l=0 default defect, reproduced", [PY, "src/verify_confinement_l0_default.py"]),
    ("beta <= s-1, and the incidence graph is simple", [PY, "src/verify_beta_le_s_minus_1.py"]),
    ("the defect-transfer identities, universe-wide", [PY, "src/verify_defect_transfer.py"]),
    ("ledger structure", [PY, "src/ledger.py", "validate"]),
]

TIER2 = [
    ("every OFFLINE ledger checker", [PY, "src/ledger.py", "check", "--needs", "core"]),
    ("round-2 adversarial audit reproducers", [PY, "src/verify_redteam_r2.py"]),
]

TIER3 = [
    ("every ledger checker incl. bulk", [PY, "src/ledger.py", "check"]),
    ("all 21 release archives, hash-bound, own verifiers", [PY, "src/verify_release_archives.py"]),
    # needs the 872 corpus (45 MB) from the data bundle, so it cannot be tier 1
    ("thm:872-saturated is refuted, over the whole corpus", [PY, "src/verify_872_saturation_refuted.py"]),
]


def coverage() -> dict:
    """How many ledger rows this machine can actually exercise, by layer.

    Printed with every verdict.  A run that says "all checks pass" without
    saying how much of the ledger it touched is exactly the reading error this
    package exists to prevent: tier 2 is green on a bare clone while the
    bundle-bound rows are SKIPPED, and the reader is entitled to that number
    without having to go and count it.  Read from the shipped ledger, which is
    the same source `src/ledger.py check` uses to decide what to run.
    """
    n = {"core": 0, "bulk": 0, "none": 0}
    for name in ("cells", "lemmas", "rungs"):
        for r in json.loads((ROOT / "ledger" / f"{name}.json").read_text()):
            n["none" if not r.get("checker")
              else r.get("checker_needs", "bulk")] += 1
    return n


def run(label, argv) -> tuple[bool, float, str]:
    t0 = time.time()
    try:
        r = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True)
    except FileNotFoundError as exc:
        return False, time.time() - t0, str(exc)
    dt = time.time() - t0
    if r.returncode == 0:
        return True, dt, ""
    tail = (r.stdout + r.stderr).strip().splitlines()
    return False, dt, tail[-1][:200] if tail else f"exit {r.returncode}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tier", type=int, default=1, choices=(1, 2, 3))
    args = ap.parse_args()

    plan = list(TIER1)
    if args.tier >= 2:
        plan += TIER2
    if args.tier >= 3:
        plan += TIER3

    print(f"a(6) = 872 -- verification tier {args.tier}, {len(plan)} checks\n")
    failures = []
    for label, argv in plan:
        ok, dt, why = run(label, argv)
        print(f"  [{'ok  ' if ok else 'FAIL'}] {label:<58} {dt:6.1f}s")
        if not ok:
            failures.append((label, why))
            print(f"         {why}")

    c = coverage()
    total = c["core"] + c["bulk"] + c["none"]
    print(f"\nLEDGER COVERAGE: {total} rows -- {c['core']} carry a checker that runs "
          f"from a bare clone, {c['bulk']} need the")
    print(f"                 data bundle, {c['none']} carry no checker at all.")
    if args.tier < 2:
        print(f"                 Tier 1 runs NONE of the ledger's own checkers; "
              f"tier 2 runs all {c['core']} offline ones.")
    elif args.tier < 3:
        print(f"                 Tier 2 ran the {c['core']} offline ones.  The "
              f"{c['bulk']} bundle-bound rows were SKIPPED,")
        print("                 not passed -- they are named one per line by "
              "`src/ledger.py check --needs core`,")
        print("                 hash-bound in archives/BULK_MANIFEST.json, and run at "
              "tier 3 once fetched.")
    else:
        print(f"                 Tier 3 attempted all {c['core'] + c['bulk']} of them; "
              "the bundle must be present.")

    print()
    if failures:
        print(f"VERDICT: FAILED -- {len(failures)} of {len(plan)} checks did not pass.")
        return 1
    print(f"VERDICT: all {len(plan)} checks pass at tier {args.tier}.")
    if args.tier < 3:
        print(f"         (tier {args.tier + 1} is available and checks more; see the module docstring)")
    else:
        print("         Archive verifiers are the producing thread's own code checking its own")
        print("         frozen logs -- consistency and hash-binding, not independent replay.")
        print("         AUDIT.md records which cells an independent party has replayed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
