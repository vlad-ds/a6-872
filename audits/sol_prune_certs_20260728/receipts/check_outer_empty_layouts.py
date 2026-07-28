#!/usr/bin/env python3
"""Independent finite universe for the S5/S6 outer-empty defect.

This receipt does not import either release or its case generator.  It encodes
the declarative clean-chain capacity table, the four-full endpoint wall, the
three colour words modulo colour exchange, and the exact resource equations.
The production predicates under test are the C++ ``pre``/``post`` functions.
"""

from __future__ import annotations

from itertools import product
import json


PATTERNS = ("HHKK", "HKHK", "HKKH")
MAX_COMPONENTS = (4, 4, 7, 7, 10, 10)


def capacity(deficiency: int, mode: str) -> int:
    """Maximum chain length for a (deficiency, endpoint-mode) stratum."""
    ordinary = MAX_COMPONENTS[deficiency]
    if deficiency == 0 and mode in {"i", "t", "b"}:
        return 3
    return ordinary


def slot_modes(pattern: str, occupied: tuple[int, ...]) -> tuple[str, ...]:
    timeline: list[tuple[str, object]] = []
    for index in range(5):
        if occupied[index]:
            timeline.append(("C", index))
        if index < 4:
            timeline.append(("A", pattern[index]))

    modes: list[str] = []
    for index, token in enumerate(timeline):
        if token[0] != "C":
            continue
        initial = index > 0 and timeline[index - 1][0] == "A"
        terminal = index + 1 < len(timeline) and timeline[index + 1][0] == "A"
        modes.append(
            "b" if initial and terminal else "i" if initial else "t" if terminal else "u"
        )
    return tuple(modes)


def layout_count(modes: tuple[str, ...], deficiency: int, components: int) -> int:
    count = 0

    def visit(index: int, remaining_deficiency: int, remaining_components: int) -> None:
        nonlocal count
        if index == len(modes):
            count += int(remaining_deficiency == 0 and remaining_components == 0)
            return
        for local_deficiency in range(remaining_deficiency + 1):
            for length in range(1, capacity(local_deficiency, modes[index]) + 1):
                if length <= remaining_components:
                    visit(
                        index + 1,
                        remaining_deficiency - local_deficiency,
                        remaining_components - length,
                    )

    visit(0, deficiency, components)
    return count


def audit_cell(deficiency: int, components: int) -> dict[str, object]:
    total = 0
    one_empty: dict[str, int] = {}
    for pattern in PATTERNS:
        for occupied in product((0, 1), repeat=5):
            ways = layout_count(slot_modes(pattern, occupied), deficiency, components)
            total += ways
            if sum(occupied) == 4:
                empty_index = occupied.index(0)
                one_empty[f"{pattern}:r{empty_index}"] = ways

    initial_losses = sum(one_empty[f"{pattern}:r0"] for pattern in PATTERNS)
    terminal_hkkh_loss = one_empty["HKKH:r4"]
    lost_rows = initial_losses + terminal_hkkh_loss
    return {
        "all_layouts": total,
        "configurations_per_row": 720,
        "lost_configurations": 720 * lost_rows,
        "lost_rows": lost_rows,
        "one_empty_counts": one_empty,
        "pre_r0_lost_rows": initial_losses,
        "post_r4_hkkh_lost_rows": terminal_hkkh_loss,
    }


def main() -> None:
    result = {
        "method": "independent declarative capacity enumeration",
        "s5": audit_cell(5, 19),
        "s6": audit_cell(4, 18),
        "status": "DEFECT_UNIVERSE_CONFIRMED",
    }
    expected = {
        "method": "independent declarative capacity enumeration",
        "s5": {
            "all_layouts": 21960,
            "configurations_per_row": 720,
            "lost_configurations": 645120,
            "lost_rows": 896,
            "one_empty_counts": {
                f"{pattern}:r{region}": 224
                for pattern in PATTERNS
                for region in range(5)
            },
            "pre_r0_lost_rows": 672,
            "post_r4_hkkh_lost_rows": 224,
        },
        "s6": {
            "all_layouts": 8445,
            "configurations_per_row": 720,
            "lost_configurations": 253440,
            "lost_rows": 352,
            "one_empty_counts": {
                f"{pattern}:r{region}": 88
                for pattern in PATTERNS
                for region in range(5)
            },
            "pre_r0_lost_rows": 264,
            "post_r4_hkkh_lost_rows": 88,
        },
        "status": "DEFECT_UNIVERSE_CONFIRMED",
    }
    if result != expected:
        raise AssertionError((result, expected))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
