#!/usr/bin/env python3
"""Independent regression for the s1 dA=1 empty-third-region gate."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path

ENGINE = Path(
    "/Volumes/TOSHIBA/superperm_a6_872_handoff_20260728/"
    "superperm_n6/replay_1/evidence/l2_j1/independent_engine.py"
)


def load_engine():
    spec = importlib.util.spec_from_file_location("l2j1_independent", ENGINE)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def count_for_kernel(m, kernel) -> tuple[int, int]:
    ports, anomalous_classes, anomalous_loops = kernel
    (first_start, first_exit), (second_start, second_exit) = ports
    types = m.slot_types(8, 24)
    configurations = 0
    preterminal = 0

    # Match the live source's redundant outer `for specs in T` exactly, while
    # constructing the carriers with the independent replay implementation.
    for _unused_specs in types:
        empty_region = 2
        for split_region in (0, 1):
            for ordered_specs in types:
                configurations += 1
                first_spec, second_spec, single_spec = ordered_specs
                if split_region == 0:
                    first_region = m.split_before(
                        first_spec, second_spec, first_start
                    )
                    second_region = m.between(
                        single_spec,
                        "u",
                        first_exit,
                        second_start,
                        3,
                        3,
                    )
                else:
                    first_region = m.before(
                        single_spec, "u", first_start, 3
                    )
                    second_region = m.split_middle(
                        first_spec,
                        second_spec,
                        first_exit,
                        second_start,
                    )
                if not first_region or not second_region:
                    continue
                for first in first_region:
                    if not m.disjoint_from_masks(
                        anomalous_classes, anomalous_loops, first
                    ):
                        continue
                    for second in second_region:
                        if not m.disjoint_from_masks(
                            anomalous_classes | first[0],
                            anomalous_loops | first[1],
                            second,
                        ):
                            continue
                        preterminal += 1
    return configurations, preterminal


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    m = load_engine()
    kernels = m.singleton_kernels(1) + m.two_loop_kernels(1)
    configs = preterminal = 0
    nonzero_kernels = 0
    for kernel in kernels:
        c, p = count_for_kernel(m, kernel)
        configs += c
        preterminal += p
        nonzero_kernels += bool(p)
    payload = {
        "schema": "l2j1-empty-tail-independent-regression-v1",
        "engine_sha256": (
            "02fa0da2790320245c7cb83924f4326b7cbc64a54ced0ef42ffab5a738f5c230"
        ),
        "kernel_count": len(kernels),
        "type_count": len(m.slot_types(8, 24)),
        "empty_region": 2,
        "split_regions": [0, 1],
        "configurations_with_live_redundancy": configs,
        "preterminal_carriers": preterminal,
        "kernels_with_preterminal_carrier": nonzero_kernels,
        "status": "PASS" if preterminal == 0 else "FAIL",
    }
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
