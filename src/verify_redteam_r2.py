"""Run the round-2 adversarial audit's durable reproducers, with one inversion.

One ledger row depends on this file:

  finding:redteam-r2

Four of the audit's five reproducers still pass unchanged and are run as-is.

THE FIFTH IS DIFFERENT AND MUST NOT BE QUIETLY DROPPED.
`audits/redteam_2/check_canonical_ledger_semantics.py` demonstrated a defect in
OUR validator by showing it accepted four semantically destructive mutations.  Its
own success condition is therefore `all_semantically_destructive_mutations_accepted
== True` -- it passes when we are broken.

We have since fixed two of the four, so that script now exits nonzero.  Dropping it
from the checker chain would be exactly the campaign's characteristic failure: a
silently narrowed universe.  Instead we run it and assert the INVERTED, CURRENT
truth, per mutation, so that any regression is caught:

  mark_a_counted_cellclass_open            must now be REJECTED
  remove_scope_bridge_from_rung_871        must now be REJECTED
  redistribute_cell_counts_without_...     still accepted -- NOT catchable from the
                                           ledger alone; caught at delta=4 only, by
                                           src/verify_d4_priced.py's ownership map
  retag_every_canonical_kill_as_all_...    still accepted -- NOT structurally
                                           detectable at all

The last two are recorded as open, not as passing.  If someone later makes them
detectable, this file fails and should be tightened rather than relaxed.

The audit's own file is never modified.

Run:  python src/verify_redteam_r2.py
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
AUDIT = ROOT / "audits" / "redteam_2"

# reproducer -> the inputs it reads that live in the bulk data bundle rather
# than in a bare clone.  A reproducer whose inputs are absent is reported as
# SKIPPED, counted, and named -- never silently dropped and never counted as a
# pass.  With the bundle fetched (as in the campaign repo) all four run.
PASS_AS_IS = [
    ("check_t2_d5_counter", ["incoming/releases/s1_j2_x0_complete_release.zip"]),
    ("check_l3_s3_envelope", []),
    ("check_l3_s3_catalogue", ["pro/theorems/s1_j2_two_colour_release",
                               "src/l3_s3_independent.cpp"]),
    ("check_l3_s3_final_release", ["incoming/releases/l3_s3_final_release.zip"]),
]

SKIPPED: list[str] = []

# mutation -> must it still be accepted by `ledger validate`?
EXPECTED_ACCEPTED = {
    "mark_a_counted_cellclass_open": False,
    "remove_scope_bridge_from_rung_871": False,
    "redistribute_cell_counts_without_semantic_check": True,
    "retag_every_canonical_kill_as_all_objects": True,
}

FAIL: list[str] = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def main() -> int:
    print("the four reproducers that still pass unchanged")
    for name, needs in PASS_AS_IS:
        absent = [p for p in needs if not (ROOT / p).exists()]
        if absent:
            SKIPPED.append(f"{name}.py -- needs {', '.join(absent)}")
            print(f"  [bulk] {name}.py SKIPPED: input not in a bare clone: "
                  f"{', '.join(absent)}")
            continue
        r = subprocess.run([sys.executable, f"{name}.py"], cwd=AUDIT,
                           capture_output=True, text=True)
        check(r.returncode == 0, f"{name}.py exits 0")

    print("\nthe validator-semantics reproducer, inverted")
    r = subprocess.run([sys.executable, "check_canonical_ledger_semantics.py"],
                       cwd=AUDIT, capture_output=True, text=True)
    out = r.stdout
    i = out.find("{")
    if i < 0:
        check(False, "check_canonical_ledger_semantics.py produced no JSON")
        return report()
    data = json.loads(out[i:])
    experiments = data.get("experiments", {})

    check(set(experiments) == set(EXPECTED_ACCEPTED),
          f"all {len(EXPECTED_ACCEPTED)} mutations are still exercised")
    for name, want_accepted in EXPECTED_ACCEPTED.items():
        got = experiments.get(name, {}).get("accepted")
        verdict = "still ACCEPTED (open)" if want_accepted else "now REJECTED (fixed)"
        check(got == want_accepted, f"{name}: {verdict}")

    check(data.get("all_semantically_destructive_mutations_accepted") is False,
          "the blanket claim 'all four accepted' is no longer true -- which is why "
          "this file exists rather than the audit's own exit code")

    print("\nstill open, and recorded as such rather than passing")
    print("  [ -- ] redistribute_cell_counts: caught at delta=4 by "
          "src/verify_d4_priced.py's ownership map, nowhere else")
    print("  [ -- ] retag_every_canonical_kill_as_all_objects: not structurally "
          "detectable from the ledger; rests on per-row dead_for evidence")
    return report()


def report() -> int:
    print()
    if SKIPPED:
        print(f"{len(SKIPPED)} of {len(PASS_AS_IS)} reproducers SKIPPED -- their "
              "inputs are in the data bundle, not in a bare clone:")
        for s in SKIPPED:
            print(f"  [bulk] {s}")
        print("  fetch the bundle (archives/BULK_MANIFEST.json) and re-run to "
              "exercise them.")
        print()
    if FAIL:
        print(f"{len(FAIL)} FAILURES")
        for f in FAIL:
            print(f"  - {f}")
        return 1
    print("round-2 audit reproducers hold, and the two validator holes we closed "
          "are still closed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
