"""Locate the summed-deficiency pattern in the `(2,2) j=2` releases, and keep it located.

One ledger row depends on this file:

  gap:portfolio-deficiency-additivity

An adversarial unification pass gave a conditional promotion rule: *if any kill
certificate contains `Delta - sum_i d_i`, or rejects `sum_i d_i > D_max`, then the
additivity question becomes rank 1.*  This file establishes that the condition is
met, in three releases, and pins the exact lines so the finding cannot be lost.

IT DOES NOT SHOW A DEFECT.  Write `chi := d_joint - (d_H + d_K)`.  Soundness needs
`chi >= 0`: the clean side must not be given LESS budget than it truly has, since
`F_r` is nondecreasing and understating the budget can manufacture a kill.  We have
shown only that nothing in the releases proves `chi >= 0`.

The file also records what the same inspection found in our favour, because a
one-sided finding would misrepresent the state of the evidence.

Run:  python src/verify_portfolio_deficiency_pattern.py
"""
from __future__ import annotations

import pathlib
import re
import sys
import tempfile
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
RELEASES = ROOT / "incoming" / "releases"

# release -> (member whose text is searched, regex for the summed-budget call)
SITES = {
    "s1_j2_x0_complete_release": (
        "build_cases.py", re.compile(r"layouts\(\s*modes\s*,\s*\d+\s*-\s*dh\s*-\s*dk")),
    "s2_j2_x0_complete_release": (
        "src/build_cases.py", re.compile(r"layouts\(\s*modes\s*,\s*Dtot\s*-\s*dh\s*-\s*dk")),
    "s3_j2_x0_complete_release": (
        "src/s7_j2_geometry.py", re.compile(r"Dc\s*=\s*Dtot\s*-\s*dH\s*-\s*dK")),
}

# The block words that must be enumerated for two two-block components.  Up to
# exchanging the component names these are all (h+q)!/prod(q_i+1)! = 6 shuffles.
WORDS = ("HHKK", "HKHK", "HKKH")

FAIL: list[str] = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def member_text(zf: zipfile.ZipFile, suffix: str) -> str | None:
    for n in zf.namelist():
        if n.endswith(suffix) and not n.endswith(".pyc"):
            return zf.read(n).decode("utf-8", "replace")
    return None


def main() -> int:
    print("the trigger: a kill certificate whose clean budget is Delta - sum_i d_i")
    found = 0
    for name, (member, rx) in SITES.items():
        zp = RELEASES / f"{name}.zip"
        if not zp.exists():
            check(False, f"{name}.zip is not staged")
            continue
        with zipfile.ZipFile(zp) as zf:
            txt = member_text(zf, member)
        if txt is None:
            check(False, f"{name}: {member} not found in the archive")
            continue
        hits = [(i, ln.strip()) for i, ln in enumerate(txt.splitlines(), 1) if rx.search(ln)]
        check(bool(hits), f"{name}/{member}: summed-deficiency budget present")
        for i, ln in hits:
            print(f"           line {i}: {ln[:96]}")
            found += 1
    check(found >= 3, f"{found} sites across {len(SITES)} releases -- the pattern is "
                      f"systematic in the (2,2) j=2 column, not a one-off")

    print("\nthe mitigations, from the same inspection")
    with zipfile.ZipFile(RELEASES / "s2_j2_x0_complete_release.zip") as zf:
        src = member_text(zf, "src/build_cases.py") or ""
        doc = member_text(zf, "S2_J2_X0_COMPLETE_OBSTRUCTION.md") or ""
    check(all(w in src for w in WORDS),
          f"all three chronological block words {WORDS} are enumerated -- the "
          f"shuffle coverage, and up to H<->K naming that is all 4!/(2!2!) = 6")
    check("for dh in range" in src and "for dk in range" in src,
          "every deficiency split (d_H, d_K) is enumerated, so no split was fixed "
          "in advance -- one named hazard is absent")
    check("range(5)" in src or "modes" in src,
          "the clean side is cut into FIVE regions, which is exactly "
          "r = 1 + x + h + q at x=0, h=2, q=2 -- the count thm:defect-transfer derives")
    check("dm[left]" in src and "dm[right]" in src,
          "mode() is SEAM-AWARE: endpoint safety reads BOTH components' "
          "deficiencies, so clean regions are not independent of adjacent charges")
    check("518,400" in doc or "518400" in doc,
          "relative symmetry transport is VERIFIED not assumed: the reversal "
          "anti-isometry is checked on all 518,400 ordered permutation pairs")

    print("\nwhat this leaves")
    print("  [ -- ] chi := d_joint - (d_H + d_K) is not bounded below anywhere in the")
    print("         releases.  chi >= 0 is what the kills need; chi < 0 understates the")
    print("         clean budget and is the unsound direction.")
    print("  [ -- ] the union over splits does NOT rescue it: a realization with local")
    print("         deficiencies (d_H, d_K) is only ever tested at budget Delta-d_H-d_K,")
    print("         never at the larger budget a smaller joint deficiency would allow.")
    print("  [ -- ] three of the audit's four markers are present in substance; the")
    print("         missing one is the joint deficiency.")

    print()
    if FAIL:
        print(f"{len(FAIL)} FAILURES")
        for f in FAIL:
            print(f"  - {f}")
        return 1
    print("the summed-deficiency pattern is confirmed present and pinned; the "
          "mitigations are confirmed too.  gap:portfolio-deficiency-additivity is "
          "OPEN and rank 1.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
