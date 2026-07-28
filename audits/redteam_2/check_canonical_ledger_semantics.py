#!/usr/bin/env python3
"""Demonstrate what ``ledger validate`` does not prove about canonical scope.

This is a non-mutating adversarial test: it changes only deep-copied in-memory
rows, runs the campaign validator, and records semantically destructive
mutations that the validator still accepts.  It does not challenge the
mathematical induction behind ``scope:canonical-suffices``; it challenges the
claim that the ledger checker mechanically enforces that induction's premises.
"""

from __future__ import annotations

import contextlib
import copy
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from src import ledger


def validate(rows: dict[str, dict[str, object]]) -> dict[str, object]:
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        returncode = ledger.cmd_validate(rows)
    return {
        "accepted": returncode == 0,
        "returncode": returncode,
        "stdout": output.getvalue().strip(),
    }


def main() -> int:
    baseline = ledger.load()
    experiments: dict[str, dict[str, object]] = {}

    rows = copy.deepcopy(baseline)
    before = list(rows["rung:871"]["deps"])
    rows["rung:871"]["deps"] = [
        dep for dep in before if dep != "scope:canonical-suffices"
    ]
    experiments["remove_scope_bridge_from_rung_871"] = {
        "mutation": {
            "removed_dependency": "scope:canonical-suffices",
            "dependency_was_present": len(before)
            != len(rows["rung:871"]["deps"]),
        },
        **validate(rows),
    }

    rows = copy.deepcopy(baseline)
    retagged = []
    for row_id, row in rows.items():
        if (
            row.get("kind") == "cellclass"
            and row.get("dead_for") == "canonical-only"
        ):
            row["dead_for"] = "all-objects"
            retagged.append(row_id)
    experiments["retag_every_canonical_kill_as_all_objects"] = {
        "mutation": {
            "retagged_count": len(retagged),
            "retagged_rows": sorted(retagged),
        },
        **validate(rows),
    }

    rows = copy.deepcopy(baseline)
    closure_871 = ledger.dep_closure(rows, "rung:871")
    flipped_id = next(
        row_id
        for row_id in sorted(closure_871)
        if rows[row_id].get("kind") == "cellclass"
        and rows[row_id].get("dead") is True
        and rows[row_id].get("by_delta", {}).get("3", 0)
    )
    rows[flipped_id]["dead"] = False
    experiments["mark_a_counted_cellclass_open"] = {
        "mutation": {
            "row": flipped_id,
            "dead_after": rows[flipped_id]["dead"],
            "count_still_consumed_by_validator": rows[flipped_id][
                "by_delta"
            ]["3"],
        },
        **validate(rows),
    }

    rows = copy.deepcopy(baseline)
    closure_871 = ledger.dep_closure(rows, "rung:871")
    counted = [
        row_id
        for row_id in sorted(closure_871)
        if rows[row_id].get("kind") == "cellclass"
        and rows[row_id].get("by_delta", {}).get("3", 0)
    ]
    donor = next(
        row_id
        for row_id in counted
        if rows[row_id]["by_delta"]["3"] >= 1
    )
    receiver = next(row_id for row_id in counted if row_id != donor)
    rows[donor]["by_delta"]["3"] -= 1
    rows[receiver]["by_delta"]["3"] += 1
    experiments["redistribute_cell_counts_without_semantic_check"] = {
        "mutation": {
            "delta": 3,
            "donor": donor,
            "receiver": receiver,
            "total_preserved": True,
        },
        **validate(rows),
    }

    all_accepted = all(
        experiment["accepted"] for experiment in experiments.values()
    )
    output = {
        "schema": "redteam-canonical-ledger-semantics-v1",
        "baseline": validate(baseline),
        "all_semantically_destructive_mutations_accepted": all_accepted,
        "experiments": experiments,
        "conclusion": (
            "The validator checks dependency existence, tags, and scalar "
            "closure totals. It does not establish that canonical cells form "
            "the claimed semantic partition, that counted classes are dead, "
            "or that scope:canonical-suffices is actually connected to the "
            "rung. The induction therefore needs a mathematical proof and a "
            "separate semantic partition audit."
        ),
    }
    print(json.dumps(output, indent=2, sort_keys=True))
    return 0 if output["baseline"]["accepted"] and all_accepted else 1


if __name__ == "__main__":
    raise SystemExit(main())
