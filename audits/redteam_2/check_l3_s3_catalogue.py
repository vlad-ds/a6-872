#!/usr/bin/env python3
"""Reproduce the adjacent-cut undercount caught in the L3/S3 catalogue.

This is an adversarial checker.  It does not repair campaign code.

The established proper-transition generator is enough for the comparison:
proper two-path covers are a subset of the metric covers required by the
last-cell certificate.  The first incoming clean-room C++ revision rejected
every selected incidence set having an arc of one permutation via

    if (len < 2) return;

That is a restriction.  A maximal run of weight-one *edges* may consist of a
single permutation when both neighbouring route transitions have weight at
least two.  The campaign source was corrected while this audit was running,
before it was used in a final certificate; this checker records both the
historical defect and whether the current source contains the corrected guard.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from collections import defaultdict
from itertools import combinations, permutations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GENERATOR_DIR = ROOT / "pro/theorems/s1_j2_two_colour_release"
INCOMING_SOURCE = ROOT / "src/l3_s3_independent.cpp"


def load_generator():
    sys.path.insert(0, str(GENERATOR_DIR))
    path = GENERATOR_DIR / "s1_family_search.py"
    spec = importlib.util.spec_from_file_location("redteam_s1_family", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def arc_lengths(module, selected_edges):
    """Return selected-edge arc lengths in their rotation classes."""

    by_class = defaultdict(list)
    generator = {}
    for class_id, loop_id in selected_edges:
        permutation = next(
            p
            for candidate_loop, p in module.tc.class_incid[class_id]
            if candidate_loop == loop_id
        )
        generator[(class_id, loop_id)] = permutation
        by_class[class_id].append(permutation)

    result = {}
    for class_id, selected in by_class.items():
        cycle = [
            module.base.shift(module.base.CLASSES[class_id], offset)
            for offset in range(6)
        ]
        position = {permutation: index for index, permutation in enumerate(cycle)}
        selected.sort(key=position.__getitem__)
        for index, permutation in enumerate(selected):
            successor = selected[(index + 1) % len(selected)]
            length = (position[successor] - position[permutation]) % 6
            if length == 0:
                length = 6
            edge = next(
                edge for edge, value in generator.items() if value == permutation
            )
            result[edge] = length
    return result


def record(module, paths, selected_edges, order):
    return module.normalized_record(paths, selected_edges, order)


def audit_two_loop_counts(module):
    complete_by_d = {}
    no_singleton_arc_by_d = {}
    first_missing = None

    for deficiency in range(5):
        complete = set()
        restricted = set()
        for intersection, loop_pairs in module.tc.pairs_by_int.items():
            if intersection not in (1, 2):
                continue
            for first_loop, second_loop in loop_pairs:
                all_edges = [
                    (class_id, first_loop)
                    for class_id in module.tc.loop_classes[first_loop]
                ] + [
                    (class_id, second_loop)
                    for class_id in module.tc.loop_classes[second_loop]
                ]
                for chosen in combinations(all_edges, 10 - deficiency):
                    selected_edges = set(chosen)
                    if not module.is_tree(selected_edges):
                        continue
                    lengths = arc_lengths(module, selected_edges)
                    covers = module.k_path_covers(selected_edges, 2)
                    for paths in covers:
                        for order in permutations(range(2)):
                            normalized = record(
                                module, paths, selected_edges, order
                            )
                            complete.add(normalized)
                            if min(lengths.values()) >= 2:
                                restricted.add(normalized)
                            elif first_missing is None:
                                ordered_paths = [paths[index] for index in order]
                                first_missing = {
                                    "deficiency": deficiency,
                                    "loops": [first_loop, second_loop],
                                    "selected_edges": [
                                        list(edge)
                                        for edge in sorted(selected_edges)
                                    ],
                                    "selected_generators": [
                                        module.component_data_proper(selected_edges)[0][
                                            edge
                                        ]
                                        for edge in sorted(selected_edges)
                                    ],
                                    "arc_lengths": {
                                        f"{edge[0]},{edge[1]}": lengths[edge]
                                        for edge in sorted(lengths)
                                    },
                                    "blocks": [
                                        {
                                            "entry": path[0],
                                            "exit": path[1],
                                            "edges": [
                                                list(edge) for edge in path[2]
                                            ],
                                        }
                                        for path in ordered_paths
                                    ],
                                }
        complete_by_d[deficiency] = len(complete)
        no_singleton_arc_by_d[deficiency] = len(restricted)

    return complete_by_d, no_singleton_arc_by_d, first_missing


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--incoming-source",
        type=Path,
        default=INCOMING_SOURCE,
    )
    args = parser.parse_args()

    module = load_generator()
    complete, restricted, witness = audit_two_loop_counts(module)
    source = args.incoming_source.read_text(encoding="utf-8")
    bad_guard_present = "if (len < 2) return;" in source
    fixed_guard_present = (
        'if (len < 1) throw std::runtime_error("missing next selected cut");'
        in source
    )

    expected_complete = {0: 135, 1: 224, 2: 242, 3: 212, 4: 155}
    expected_restricted = {0: 135, 1: 192, 2: 192, 3: 156, 4: 105}
    passed = (
        complete == expected_complete
        and restricted == expected_restricted
        and witness is not None
        and min(witness["arc_lengths"].values()) == 1
        and bad_guard_present != fixed_guard_present
    )
    if bad_guard_present:
        current_source_status = "RESTRICTIVE_CURRENT_SOURCE"
        impact = (
            "The restricted counts exactly reproduce the current incoming "
            "C++ counts. Because proper covers are a subset of the required "
            "metric catalogue, the current catalogue cannot be complete."
        )
    elif fixed_guard_present:
        current_source_status = "HISTORICAL_DEFECT_CORRECTED"
        impact = (
            "The restricted counts exactly reproduce the first incoming C++ "
            "revision. The current source accepts one-permutation maximal "
            "arcs, so this specific undercount was corrected before final "
            "certification."
        )
    else:
        current_source_status = "UNRECOGNIZED_SOURCE_GUARD"
        impact = (
            "The historical undercount is reproduced, but the current source "
            "guard is not recognized; review the source manually."
        )
    output = {
        "schema": "redteam-l3-s3-adjacent-cut-undercount-v2",
        "passed": passed,
        "incoming_source": str(args.incoming_source.resolve()),
        "incoming_source_sha256": hashlib.sha256(
            args.incoming_source.read_bytes()
        ).hexdigest(),
        "historical_restrictive_source_sha256": (
            "419f7496adac1d0f8024fa8ddb35efc6208b8fdbc25bfa887b7f6ea8ab336c16"
        ),
        "current_source_status": current_source_status,
        "incoming_restrictive_guard_present": bad_guard_present,
        "incoming_corrected_guard_present": fixed_guard_present,
        "complete_proper_two_path_records": complete,
        "after_rejecting_single_permutation_arcs": restricted,
        "omitted_record_counts": {
            deficiency: complete[deficiency] - restricted[deficiency]
            for deficiency in complete
        },
        "first_valid_omitted_record": witness,
        "impact": impact,
    }
    print(json.dumps(output, indent=2, sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
