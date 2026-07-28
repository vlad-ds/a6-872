#!/usr/bin/env python3
"""Re-derive the exact 15-sector envelope for the final L3/S3 cell."""

from __future__ import annotations

import json
from itertools import product


# Exact one-chain capacity table M(D), D=0..20.
M = (
    4,
    4,
    7,
    7,
    10,
    10,
    11,
    13,
    14,
    15,
    16,
    17,
    19,
    19,
    22,
    22,
    22,
    24,
    24,
    25,
    25,
)


def capacity(slots: int, budget: int) -> int:
    """Return F_slots(budget) from the exact one-chain table."""

    best = 0
    for split in product(range(budget + 1), repeat=slots):
        if sum(split) == budget:
            best = max(best, sum(M[value] for value in split))
    return best


def partitions(total: int, minimum: int = 1) -> list[list[int]]:
    """Integer partitions in decreasing order, used for clean surplus shapes."""

    if total == 0:
        return [[]]
    out: list[list[int]] = []

    def visit(remaining: int, maximum: int, values: list[int]) -> None:
        if remaining == 0:
            out.append(values.copy())
            return
        for value in range(min(maximum, remaining), minimum - 1, -1):
            values.append(value)
            visit(remaining - value, value, values)
            values.pop()

    visit(total, total, [])
    return out


def main() -> int:
    e, l, s, j, beta = 1, 3, 3, 1, 0
    v = 24 + l
    delta = 5 * l - s
    kappa = v - s + beta
    blocks = v - s + j
    repeated_block_excess = blocks - kappa
    component_loop_surplus = s - beta

    # If the repeated component were a singleton, canonical H2' makes every
    # block an interval macro. The extra occurrence exposes five more units.
    all_macro_budget = delta + 5 * repeated_block_excess
    singleton_split_impossible = M[all_macro_budget] < blocks

    minimum_split_loops = 2 if singleton_split_impossible else 1
    maximum_split_loops = component_loop_surplus + 1

    clean_components = kappa - 1
    clean_slots = repeated_block_excess + 2
    first_dead_split_deficiency = next(
        deficiency
        for deficiency in range(delta + 1)
        if capacity(clean_slots, delta - deficiency) < clean_components
    )
    maximum_split_deficiency = first_dead_split_deficiency - 1

    envelope = [
        [loop_count, deficiency]
        for loop_count in range(
            minimum_split_loops, maximum_split_loops + 1
        )
        for deficiency in range(maximum_split_deficiency + 1)
    ]
    shapes = {}
    for loop_count in range(
        minimum_split_loops, maximum_split_loops + 1
    ):
        clean_surplus = component_loop_surplus - (loop_count - 1)
        shape_rows = []
        for partition in partitions(clean_surplus):
            non_singletons = [value + 1 for value in partition]
            singleton_count = clean_components - len(non_singletons)
            shape_rows.append(
                {
                    "split_component_loops": loop_count,
                    "other_non_singleton_loop_counts": non_singletons,
                    "singleton_components": singleton_count,
                }
            )
        shapes[str(loop_count)] = shape_rows

    checks = {
        "v_is_27": v == 27,
        "delta_is_12": delta == 12,
        "kappa_is_24": kappa == 24,
        "blocks_is_25": blocks == 25,
        "exactly_one_extra_block": repeated_block_excess == 1,
        "loop_surplus_is_3": component_loop_surplus == 3,
        "singleton_split_killed_canonically": (
            all_macro_budget == 17
            and M[17] == 24
            and singleton_split_impossible
        ),
        "split_loop_range_is_2_through_4": (
            minimum_split_loops,
            maximum_split_loops,
        )
        == (2, 4),
        "three_clean_slots": clean_slots == 3,
        "d_ge_5_killed_by_capacity": (
            capacity(3, 7) == 21
            and capacity(3, 8) >= 23
            and first_dead_split_deficiency == 5
        ),
        "exactly_15_sectors": len(envelope) == 15,
    }
    passed = all(checks.values())
    output = {
        "schema": "redteam-l3-s3-envelope-v1",
        "passed": passed,
        "scope": (
            "canonical: the singleton-split exclusion uses H2-prime; all "
            "remaining range arithmetic is metric"
        ),
        "cell": {
            "e": e,
            "l": l,
            "s": s,
            "Delta": delta,
            "j": j,
            "x": 0,
            "beta": beta,
            "v": v,
            "kappa": kappa,
            "B": blocks,
        },
        "derivation": {
            "block_excess": repeated_block_excess,
            "component_loop_surplus": component_loop_surplus,
            "all_macro_budget_if_singleton_split": all_macro_budget,
            "M17": M[17],
            "clean_components": clean_components,
            "clean_slots": clean_slots,
            "F3_7": capacity(3, 7),
            "F3_8": capacity(3, 8),
        },
        "envelope": {
            "split_loop_counts": [
                minimum_split_loops,
                minimum_split_loops + 1,
                maximum_split_loops,
            ],
            "split_deficiencies": list(
                range(maximum_split_deficiency + 1)
            ),
            "sector_count": len(envelope),
            "sectors": envelope,
        },
        "forest_shapes_by_split_loop_count": shapes,
        "checks": checks,
    }
    print(json.dumps(output, indent=2, sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
