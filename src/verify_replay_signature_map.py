"""Map the independent replay's 16 signatures onto the ledger rows they cover.

Ledger rows depending on this file are the ones it promotes.  It exists because
the mapping was done once by hand and got it wrong in the safe direction: seven
cell classes sat at tier `L` -- "receipts from one thread, enumeration not
replayed" -- when an outside thread had in fact replayed and signed every cell
in them.

`finding:residual-replay-r1` records 16 signed cells as tuples `(e,l,s,Delta,j,x)`.
`src/verify_d4_priced.py`'s OWNERS map records which cells each row owns as
`(e,l,s,j)`.  Joining the two is the whole content of this file, and doing it in
code rather than by eye means it cannot drift when either side changes.

WHAT A SIGNATURE MEANS.  The replay thread regenerated the large generations from
source rather than re-running the shipped verifiers, and returned a per-cell
signature list.  That is an independent party replaying the enumeration, which is
the definition of tier `V-orch`.  It is NOT `V-2impl`: no clean-room second
implementation is claimed.

Run:  python src/verify_replay_signature_map.py
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from verify_d4_priced import OWNERS                               # noqa: E402

FAIL: list[str] = []
REPLACED_BY_REPAIR = {
    "cellclass:d4-l2j2-s5": "gap:s5-fullfull-outer-empty-repair",
    "cellclass:d4-l2j2-s6": "gap:s6-fullfull-outer-empty-repair",
}
SUPERSEDED_BY_RECUT = {
    "cellclass:d4-l2j2-s4": "finding:sol-recut-r1",
}


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def ledger(name):
    for cand in (ROOT.parent / "data" / "ledger" / f"{name}.json",
                 ROOT.parent / "ledger" / f"{name}.json"):
        if cand.exists():
            return json.loads(cand.read_text())
    raise SystemExit(f"{name}.json not found")


def main() -> int:
    lem = {r["id"]: r for r in ledger("lemmas")}
    cells = {r["id"]: r for r in ledger("cells")}

    note = lem["finding:residual-replay-r1"]["note"]
    head, _, tail = note.partition("NOT SIGNED")
    signed_raw = re.findall(r"\((\d),(\d),(\d+),(\d+),(\d),(\d)\)", head)
    withheld_raw = re.findall(r"\((\d),(\d),(\d+),(\d+),(\d),(\d)\)", tail)

    print("the signature list")
    check(len(signed_raw) == 16, f"{len(signed_raw)} signed tuples (the row says 16)")
    check(len(withheld_raw) == 4, f"{len(withheld_raw)} withheld tuples (the row says 4)")
    for e, l, s, D, j, x in signed_raw + withheld_raw:
        if int(D) != 5 * int(l) - int(s):
            check(False, f"tuple ({e},{l},{s},{D},{j},{x}) violates Delta = 5l - s")
            break
    else:
        check(True, "every tuple satisfies Delta = 5l - s, confirming the field order "
                    "is (e, l, s, Delta, j, x)")

    signed = {(int(e), int(l), int(s), int(j)) for e, l, s, _, j, _ in signed_raw}
    withheld = {(int(e), int(l), int(s), int(j)) for e, l, s, _, j, _ in withheld_raw}
    check(not (signed & withheld), "no cell is both signed and withheld")

    print("\ncoverage of each delta = 4 row")
    full, partial, none_ = [], [], []
    for rid, keys in sorted(OWNERS.items()):
        hit = [k for k in keys if k in signed]
        if not hit:
            none_.append(rid)
        elif len(hit) == len(keys):
            full.append((rid, len(keys)))
        else:
            partial.append((rid, len(hit), len(keys)))
    for rid, n in full:
        print(f"    FULL     {rid:36s} {n}/{n}")
    for rid, h, n in partial:
        miss = sorted(set(OWNERS[rid]) - signed)
        print(f"    PARTIAL  {rid:36s} {h}/{n}   unsigned: {miss}")
    check(sum(n for _, n in full) + sum(h for _, h, _ in partial) == 16,
          f"the 16 signatures are accounted for across "
          f"{len(full)} full and {len(partial)} partial rows")

    print("\nrows a signature entitles to V-orch")
    superseded = set(REPLACED_BY_REPAIR) | set(SUPERSEDED_BY_RECUT)
    promotable = [rid for rid, _ in full if rid not in superseded]
    for rid in promotable:
        row = cells[rid]
        n = (row.get("by_delta") or {}).get("4", 0)
        check(row["tier"] in ("V-orch", "V-2impl"),
              f"{rid} ({n} cells): every cell signed -> tier is "
              f"{row['tier']}" + ("" if row["tier"] in ("V-orch", "V-2impl")
                                  else "  <-- STILL UNDERSTATED"))

    print("\nhistorical signatures superseded by proved universe defects and replaced "
          "by source-regenerated repairs")
    for rid, gap in sorted(REPLACED_BY_REPAIR.items()):
        row = cells[rid]
        repair = lem[gap]
        check(row.get("dead") and row.get("dead_for") == "canonical-only"
              and row.get("tier") == "V-orch" and gap in row.get("deps", []),
              f"{rid}: closed at own tier V-orch through {gap}, with the old "
              "signature retained only as history")
        check(repair.get("status") == "resolved"
              and repair.get("tier") == "V-orch"
              and repair.get("checker")
              and repair.get("receipts"),
              f"{gap}: resolved V-orch repair carries receipts and a checker")
        check("finding:residual-replay-r1" not in row.get("deps", []),
              f"{rid}: the historical signature is not a closure dependency")

    print("\nhistorical signatures replaced by registered recuts")
    for rid, recut in sorted(SUPERSEDED_BY_RECUT.items()):
        row = cells[rid]
        check(row.get("dead") and recut in row.get("deps", [])
              and "finding:residual-replay-r1" not in row.get("deps", []),
              f"{rid}: the cell is closed through {recut}, never through the "
              "defective frozen artifact or its old signature")

    print("\nrows a signature does NOT entitle to promotion")
    for rid, h, n in partial:
        row = cells[rid]
        check(row["tier"] not in ("V-orch", "V-2impl"),
              f"{rid}: only {h}/{n} signed, so it must NOT sit at V-orch "
              f"(it is {row['tier']})")
    for rid in none_:
        if rid in cells and (cells[rid].get("by_delta") or {}).get("4"):
            print(f"    [ -- ] {rid}: no signature; its evidence is elsewhere")

    print()
    if FAIL:
        print(f"{len(FAIL)} FAILURES")
        for f in FAIL:
            print(f"  - {f}")
        return 1
    print("the signature map is consistent with the recorded tiers")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
