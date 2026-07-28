"""Verify the two fail-closed L2/J1 S1 rescue surfaces and their exact hashes."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "replay_1" / "evidence" / "l2_j1"
EXPECTED = {
    "comparison.json": "44ec7ea2139f9ff1a7ebb3922e2f43b651852084a94f1e8c186f14ea1f71084a",
    "s1_dA0_singletons.json": "c6f3f73056b5e174dd149039a45c3c5496839b03a984052ef9f6261d5530a358",
    "s1_dA0_two_loop_hash.json": "2fd01c10fac720e863f23d9abdb4ca9a11ef296d034ace7d184a5a27d542aed2",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    for name, expected in EXPECTED.items():
        actual = sha256(EVIDENCE / name)
        assert actual == expected, (name, actual, expected)

    comparison = json.loads((EVIDENCE / "comparison.json").read_text())
    assert comparison["all_pass"] is True
    assert comparison["checks_passed"] == comparison["checks_total"] == 120
    defect = next(item for item in comparison["defects"]
                  if item["file"] == "s1_full_hash.py")
    assert "default [0,139)" in defect["finding"]
    assert "--start 4" in defect["finding"]

    singleton = json.loads((EVIDENCE / "s1_dA0_singletons.json").read_text())
    assert singleton["kind"] == "s1-singletons"
    assert singleton["kernel_count"] == 4
    assert singleton["cover"] == {
        "disjoint": True,
        "domain": [0, 4],
        "full": True,
        "intervals": [[0, 1], [1, 2], [2, 3], [3, 4]],
    }
    assert singleton["aggregate_stats"]["configs"] == 27264
    assert singleton["residual_count"] == 0

    two_loop = json.loads((EVIDENCE / "s1_dA0_two_loop_hash.json").read_text())
    assert two_loop["kind"] == "s1-two-loop-hash"
    assert two_loop["kernel_count"] == 135
    assert two_loop["cover"]["domain"] == [0, 135]
    assert two_loop["cover"]["disjoint"] is True
    assert two_loop["cover"]["full"] is True
    assert two_loop["complement_join_precondition"] == {
        "all_kernels_have_9_classes": True,
        "anomalous_classes": 9,
        "clean_selected_classes": 111,
        "total_classes": 120,
    }
    assert two_loop["aggregate_stats"]["layouts"] == 920160
    assert two_loop["residual_count"] == 0
    assert two_loop["nonzero_kernels"] == 0

    print("L2/J1 rescue bound: four direct singleton kernels plus the 135-kernel "
          "clean-room hash stratum corresponding to driver range [4,139); "
          "the failed default [0,139) receives no credit")


if __name__ == "__main__":
    main()
