#!/usr/bin/env python3
"""Run the sealed S5/S6 repair checker after a package relocation.

The canonical audit is immutable and remains sealed by its original
``SHA256SUMS``.  One frozen receipt embeds the author's absolute paths for the
64 implementation-B shard receipts and handoffs.  The canonical checker
already requires every such path to be inside its own audit tree, but
``Path.relative_to`` rejects the old prefix after the tree is fetched into a
proof-package checkout.

This adapter executes the sealed checker source with only those two path
lookups rebound to same-basename files below the current audit root.  All
record hashes, set comparisons, negative controls, source-contract hashes, and
the byte comparison to the sealed expected JSON remain the canonical checks.
"""
from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CHECKER = (
    ROOT
    / "audits"
    / "sol_s5s6_repair_20260728"
    / "receipts"
    / "check_repair_bundle.py"
)

OLD = """        receipt_path = Path(entry["receipt"])
        handoff_path = Path(entry["candidate_handoff"])
"""
NEW = """        receipt_path = AUDIT / "receipts" / Path(entry["receipt"]).name
        handoff_path = AUDIT / "impl_b" / Path(entry["candidate_handoff"]).name
"""


def main() -> None:
    source = CHECKER.read_text()
    if source.count(OLD) != 1:
        raise RuntimeError(
            "sealed repair checker no longer has the single expected absolute-path "
            "lookup; refusing an unreviewed rewrite"
        )
    portable = source.replace(OLD, NEW)
    namespace = {"__file__": str(CHECKER), "__name__": "__main__"}
    exec(compile(portable, str(CHECKER), "exec"), namespace)


if __name__ == "__main__":
    main()
