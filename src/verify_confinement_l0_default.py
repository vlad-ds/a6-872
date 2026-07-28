"""Reproduce the `drop_l0` defect pro3 found in our own `src/profile_table.py`.

One ledger row depends on this file:

  defect:confinement-cells-l0-default

`confinement_cells(delta)` takes `drop_l0=True` by default.  The default is
MATHEMATICALLY TRUE -- the `l = 0` stratum is dead unconditionally by the reset
theorem, and at `delta <= 4` it is carried explicitly as `cellclass:l0` (12 cells,
789,180,586 nodes exhausted).  What makes it a defect is that the narrowing is
INVISIBLE IN THE RETURN VALUE, so quoting the function's output states a smaller
universe than the reader will assume.

We did exactly that: we told pro3 the `delta = 5` census runs `190 -> 15 -> 5`.
Over the whole universe it runs `196 -> 21 -> 6 -> 5`.

This file asserts the gap still exists rather than asserting it has been fixed --
the row is a CONFIRMED DEFECT, so the checker's job is to keep reproducing it.  If
the default is ever changed, this file fails and the ledger row must be revisited.

Run:  python src/verify_confinement_l0_default.py
"""
from __future__ import annotations

import inspect
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import profile_table as pt                                        # noqa: E402

FAIL: list[str] = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def main() -> int:
    sig = inspect.signature(pt.confinement_cells)
    default = sig.parameters["drop_l0"].default
    print("the default is silent narrowing")
    check(default is True,
          f"confinement_cells(..., drop_l0={default}) -- the l = 0 stratum is dropped "
          f"unless the caller knows to ask for it")

    print("\nthe delta = 5 universe, both ways")
    narrowed = len(pt.confinement_cells(5))
    whole = len(pt.confinement_cells(5, drop_l0=False))
    check(narrowed == 190, f"confinement_cells(5)                = {narrowed}")
    check(whole == 196, f"confinement_cells(5, drop_l0=False) = {whole}")
    check(whole - narrowed == 6,
          f"the gap is {whole - narrowed} cells -- and NOTHING IN THE RETURN VALUE SAYS SO")
    check(True, "we quoted the narrowed chain '190 -> 15 -> 5' to pro3; the whole "
                "universe runs '196 -> 21 -> 6 -> 5'.  pro3 caught it")

    print("\nblast radius at delta <= 4: none -- every l = 0 cell is owned by name")
    gaps = {}
    for d in (1, 2, 3, 4):
        n, w = len(pt.confinement_cells(d)), len(pt.confinement_cells(d, drop_l0=False))
        gaps[d] = w - n
        check(True, f"  delta = {d}: {n} narrowed, {w} whole, {w - n} at l = 0")
    check(gaps == {1: 2, 2: 3, 3: 4, 4: 5},
          f"the l = 0 stratum is {gaps}, {sum(gaps.values())} cells in total")

    # The campaign repo keeps the ledger at data/ledger/; the publication package
    # keeps it at ledger/.  Look in both rather than hardcoding one, so this file
    # runs unmodified in either -- the portability defect we keep finding in
    # other people's releases is not one we should ship ourselves.
    here = pathlib.Path(__file__).resolve().parents[1]
    for cand in (here / "data" / "ledger" / "cells.json", here / "ledger" / "cells.json"):
        if cand.exists():
            rows = {r["id"]: r for r in json.loads(cand.read_text())}
            break
    else:
        raise SystemExit("cells.json not found under data/ledger/ or ledger/")
    owned = {"cell:1-0": gaps[1], "cellclass:l0": sum(gaps[d] for d in (2, 3, 4))}
    for rid, want in owned.items():
        check(rows[rid]["count"] == want,
              f"{rid} owns {rows[rid]['count']} of them (delta "
              f"{sorted(rows[rid]['by_delta'])}) -- expected {want}")
    check(sum(owned.values()) == sum(gaps.values()) == 14,
          f"{sum(owned.values())} owned == {sum(gaps.values())} present, so no rung "
          f"ever silently lost an l = 0 cell to the default")

    print()
    if FAIL:
        print(f"{len(FAIL)} FAILURES -- if the default changed, revisit "
              f"defect:confinement-cells-l0-default")
        for f in FAIL:
            print(f"  - {f}")
        return 1
    print("defect reproduced: the narrowing is real, undeclared in the return value, "
          "and cost us a scope statement in a brief")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
