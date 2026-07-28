#!/usr/bin/env python3.12
"""Check the incidence-level proper-successor cycle on small real design trees.

This deliberately tests the i_H-incidence permutation used by Claim 2, not
only the 2*i_H-dart face permutation checked by verify_pro_reset.py.
"""

from __future__ import annotations

from collections import Counter
import importlib.util
import json
from pathlib import Path


SOURCE_LABEL = (
    "pro/r0r1/superperm_certificate_pipeline/"
    "solc_first_parent_multiplicity_audit.py"
)
SOURCE = (
    Path(__file__).resolve().parent
    / "production_snapshot"
    / "solc_first_parent_multiplicity_audit.py"
)


def load_source():
    spec = importlib.util.spec_from_file_location("first_parent_audit", SOURCE)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {SOURCE}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    source = load_source()
    kernel_counts: list[int] = []
    cycle_lengths: Counter[int] = Counter()
    failures: list[dict[str, object]] = []

    for loop_count, states in source.enumerate_anchored_trees(3):
        kernel_counts.append(len(states))
        for loop_mask, class_mask in states:
            proper, improper = source.exact_transition_maps(loop_mask)
            selected = set(proper)
            cycle_lengths[len(proper)] += 1
            checks = {
                "selected_incidence_count": len(proper) == 5 * loop_count,
                "proper_is_one_incidence_cycle": source.is_one_cycle(
                    proper, source.ROOT_EDGE
                ),
                "no_selected_improper_target": not any(
                    target in selected for target in improper.values()
                ),
                "tree_class_count": bin(class_mask).count("1") == 4 * loop_count + 1,
            }
            if not all(checks.values()):
                failures.append(
                    {
                        "loop_count": loop_count,
                        "loop_mask": loop_mask,
                        "class_mask": class_mask,
                        "checks": checks,
                    }
                )

    result = {
        "source_primitive": SOURCE_LABEL,
        "scope": "all anchored full incidence trees with 1, 2, or 3 loops",
        "kernel_counts": kernel_counts,
        "proper_cycle_length_histogram": {
            str(length): count for length, count in sorted(cycle_lengths.items())
        },
        "failures": failures,
        "verdict": "HOLDS" if not failures else "FAILS",
    }

    expected_path = Path(__file__).with_suffix(".expected.json")
    expected = json.loads(expected_path.read_text())
    normalized = json.loads(json.dumps(result, sort_keys=True))
    print(json.dumps(normalized, indent=2, sort_keys=True))
    if normalized != expected:
        return 2
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
