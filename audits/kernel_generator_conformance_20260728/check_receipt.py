#!/usr/bin/env python3
"""Recompute the receipt, compare it byte-for-byte, and check expected stdout."""
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path

import build_receipt

HERE = Path(__file__).resolve().parent


def main() -> int:
    actual = build_receipt.canonical_bytes(build_receipt.build())
    expected = (HERE / "receipt.json").read_bytes()
    if actual != expected:
        raise AssertionError(
            "recomputed receipt differs: "
            f"actual={sha256(actual).hexdigest()} "
            f"expected={sha256(expected).hexdigest()}"
        )
    receipt = json.loads(actual)
    summary = {
        "broken_r_ge_2_total_missed": receipt["totals"][
            "broken_r_ge_2_total_missed"
        ],
        "independent_only_count": receipt["totals"][
            "independent_only_count"
        ],
        "production_only_count": receipt["totals"][
            "production_only_count"
        ],
        "receipt_sha256": sha256(actual).hexdigest(),
        "status": "PASS",
        "strata": receipt["totals"]["strata"],
        "symmetric_difference_count": receipt["totals"][
            "symmetric_difference_count"
        ],
        "work_assignments": receipt["totals"]["work_assignments"],
    }
    output = build_receipt.canonical_bytes(summary)
    if output != (HERE / "expected_output.json").read_bytes():
        raise AssertionError("checker summary differs from expected_output.json")
    print(output.decode(), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
