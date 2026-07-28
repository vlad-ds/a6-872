#!/usr/bin/env python3
"""Regression for the repaired components.Path maximal-block grouping defect.

The literal word below is a simple, first-occurrence-normal permutation-path
fragment.  It consists of two maximal weight-2 blocks in one incidence
component, joined by an exact weight-3 internal splice.

The independent calculation in this file groups arcs into blocks by transition
weight.  It then requires ``src/components.py`` to agree while preserving the
documented compatibility alias ``Path.blocks == Path.component_runs``.  No proof
or release implementation is imported.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path


N = 6
ALPHABET = frozenset("123456")
WORD = "345621345623145623415623456123456"
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

import components  # noqa: E402


def overlap_weight(left: str, right: str) -> int:
    """Shortest superpermutation append length from ``left`` to ``right``."""
    for overlap in range(N - 1, 0, -1):
        if left[-overlap:] == right[:overlap]:
            return N - overlap
    return N


def permutation_windows(word: str) -> list[str]:
    """All length-six permutation windows, in chronological order."""
    return [
        word[offset : offset + N]
        for offset in range(len(word) - N + 1)
        if frozenset(word[offset : offset + N]) == ALPHABET
        and len(set(word[offset : offset + N])) == N
    ]


def independent_block_ranges(
    vertices: list[str],
) -> tuple[list[tuple[int, int]], list[int]]:
    """Return maximal-W2 block ranges in arc coordinates and their boundaries."""
    edge_weights = [
        overlap_weight(left, right)
        for left, right in zip(vertices, vertices[1:])
    ]
    arc_starts = [0] + [
        index + 1
        for index, weight in enumerate(edge_weights)
        if weight != 1
    ]
    arc_ends = [start - 1 for start in arc_starts[1:]] + [
        len(vertices) - 1
    ]
    inter_arc_weights = [
        edge_weights[arc_ends[index]]
        for index in range(len(arc_ends) - 1)
    ]

    block_starts = [0] + [
        index + 1
        for index, weight in enumerate(inter_arc_weights)
        if weight != 2
    ]
    block_ends = [start - 1 for start in block_starts[1:]] + [
        len(arc_starts) - 1
    ]
    block_ranges = list(zip(block_starts, block_ends))
    boundaries = [
        inter_arc_weights[block_ends[index]]
        for index in range(len(block_ends) - 1)
    ]
    return block_ranges, boundaries


def main() -> None:
    vertices = permutation_windows(WORD)
    assert len(vertices) == len(set(vertices)) == 24

    route = components.Path(WORD, N, strict=True)
    block_ranges, boundaries = independent_block_ranges(vertices)

    # Assign each independently reconstructed maximal-W2 block its incidence
    # component.  A weight-2 join stays in one component.
    block_components: list[int] = []
    for first_arc, last_arc in block_ranges:
        component_ids = set(route.comp_of_arc[first_arc : last_arc + 1])
        assert len(component_ids) == 1
        block_components.append(component_ids.pop())

    true_b_h = Counter(block_components)
    true_r_h: Counter[int] = Counter()
    for index, component in enumerate(block_components):
        if index == 0 or block_components[index - 1] != component:
            true_r_h[component] += 1

    true_B = len(block_ranges)
    true_J_int = sum(
        true_b_h[component] - true_r_h[component]
        for component in true_b_h
    )
    true_eta_rev = sum(runs - 1 for runs in true_r_h.values())
    true_j = route.beta + true_J_int + true_eta_rev
    true_x = sum(weight - 3 for weight in boundaries)

    parser = {
        "B": len(route.weight2_blocks),
        "component_runs": len(route.component_runs),
        "blocks_aliases_component_runs": route.blocks is route.component_runs,
        "t_H": route.t_H,
        "b_H": route.b_H,
        "r_H": route.r_H,
        "J_int": route.J_int,
        "eta_rev": route.eta_rev,
        "j": route.j,
        "x_via_e_minus_j": route.e - route.j,
    }
    truth = {
        "B": true_B,
        "block_boundary_weights": boundaries,
        "block_components": block_components,
        "b_H": dict(true_b_h),
        "r_H": dict(true_r_h),
        "J_int": true_J_int,
        "eta_rev": true_eta_rev,
        "j": true_j,
        "x": true_x,
    }

    expected_truth = {
        "B": 2,
        "block_boundary_weights": [3],
        "block_components": [0, 0],
        "b_H": {0: 2},
        "r_H": {0: 1},
        "J_int": 1,
        "eta_rev": 0,
        "j": 1,
        "x": 0,
    }
    expected_parser = {
        "B": 2,
        "component_runs": 1,
        "blocks_aliases_component_runs": True,
        "t_H": {0: 2},
        "b_H": {0: 2},
        "r_H": {0: 1},
        "J_int": 1,
        "eta_rev": 0,
        "j": 1,
        "x_via_e_minus_j": 0,
    }
    assert truth == expected_truth
    assert parser == expected_parser
    assert true_j == route.beta + true_B - route.kappa
    assert parser["x_via_e_minus_j"] == true_x

    print(
        json.dumps(
            {
                "status": "FIX_CONFIRMED",
                "word": WORD,
                "vertices": len(vertices),
                "distinct_vertices": len(set(vertices)),
                "arcs": len(route.arcs),
                "component_ids_by_arc": route.comp_of_arc,
                "truth_by_maximal_W2_definition": truth,
                "components_Path_report": parser,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
