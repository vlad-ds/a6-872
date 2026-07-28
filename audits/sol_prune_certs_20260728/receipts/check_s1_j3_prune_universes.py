#!/usr/bin/env python3
"""Independent finite universes used by the s1_j3 prune certificates.

This checker does not import or execute any producer/search source from the
release.  Its universes are:

* all unordered pairs of the 144 immutable marked-loop support masks;
* the declarative clean-category specification independently repeated by the
  release verifier; and
* literal word/deficiency products.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import struct
import sys
import zipfile
from collections import Counter
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
RELEASE = ROOT / "incoming/releases/s1_j3_x0_complete_release.zip"
PREFIX = "s1_j3_x0_complete_release/"
EXPECTED = Path(__file__).with_name("s1_j3_prune_universes.expected.json")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def expected_keys() -> list[tuple[int, int, str]]:
    rows: list[tuple[int, int, str]] = []
    for budget, max_length in [(0, 4), (1, 4), (2, 7), (3, 7), (4, 10)]:
        for length in range(1, max_length + 1):
            for mode in "bitu":
                if budget == 0 and length == 4 and mode != "u":
                    continue
                rows.append((budget, length, mode))
    return rows


def parse_keys(data: bytes) -> list[tuple[int, int, str]]:
    lines = data.decode().splitlines()
    count = int(lines[0])
    rows: list[tuple[int, int, str]] = []
    for index, line in enumerate(lines[1:]):
        row_id, budget, length, mode = line.split()
        assert int(row_id) == index
        rows.append((int(budget), int(length), mode))
    assert len(rows) == count
    return rows


def loop_intersections(loop_data: bytes) -> dict[str, int]:
    offset = 720 * 4
    masks = [
        struct.unpack_from("<QQ", loop_data, offset + 16 * index)
        for index in range(144)
    ]
    counts: Counter[int] = Counter()
    for left, right in itertools.combinations(masks, 2):
        counts[
            bin(left[0] & right[0]).count("1")
            + bin(left[1] & right[1]).count("1")
        ] += 1
    assert sum(counts.values()) == 144 * 143 // 2
    return {str(key): counts[key] for key in sorted(counts)}


def mode(left: str | None, right: str | None, deficiency: dict[str, int]) -> str:
    initial = left is not None and deficiency[left] <= 2
    terminal = right is not None and deficiency[right] <= 2
    if initial and terminal:
        return "b"
    if initial:
        return "i"
    if terminal:
        return "t"
    return "u"


def layout_counter(
    keys: list[tuple[int, int, str]],
    modes: tuple[str, ...],
    deficiency: int,
    components: int,
) -> int:
    specs = {
        (budget, endpoint_mode): tuple(
            (length, index)
            for index, (row_budget, length, row_mode) in enumerate(keys)
            if row_budget == budget and row_mode == endpoint_mode
        )
        for budget in range(5)
        for endpoint_mode in "bitu"
    }

    @lru_cache(None)
    def count(slot: int, remaining_d: int, remaining_n: int) -> int:
        if slot == len(modes):
            return int(remaining_d == 0 and remaining_n == 0)
        total = count(slot + 1, remaining_d, remaining_n)  # explicit empty slot
        for budget in range(remaining_d + 1):
            for length, _ in specs[(budget, modes[slot])]:
                if length <= remaining_n:
                    total += count(
                        slot + 1,
                        remaining_d - budget,
                        remaining_n - length,
                    )
        return total

    return count(0, deficiency, components)


def t4_layouts(keys: list[tuple[int, int, str]]) -> list[list[int]]:
    modes = ("t", "b", "b", "b", "i")
    specs = [
        [
            (index, budget, length)
            for index, (budget, length, row_mode) in enumerate(keys)
            if row_mode == endpoint_mode
        ]
        for endpoint_mode in modes
    ]
    layouts: list[list[int]] = []

    def visit(
        slot: int,
        remaining_d: int,
        remaining_n: int,
        chosen: list[int],
    ) -> None:
        if slot == 5:
            if remaining_d == 0 and remaining_n == 0:
                layouts.append(chosen.copy())
            return
        for category, budget, length in specs[slot]:
            if budget <= remaining_d and length <= remaining_n:
                chosen.append(category)
                visit(
                    slot + 1,
                    remaining_d - budget,
                    remaining_n - length,
                    chosen,
                )
                chosen.pop()

    visit(0, 4, 23, [])
    return layouts


def two_shape_pairs(
    keys: list[tuple[int, int, str]],
    t_count: int,
    s_count: int,
) -> dict[str, int]:
    totals: Counter[tuple[int, int]] = Counter()
    words = sorted(set(itertools.permutations("T" * t_count + "S" * s_count)))
    for d_t in range(5):
        for d_s in range(4):
            if d_t + d_s > 4:
                continue
            deficiency = {"T": d_t, "S": d_s}
            for word in words:
                modes = tuple(
                    mode(
                        word[index - 1] if index else None,
                        word[index] if index < len(word) else None,
                        deficiency,
                    )
                    for index in range(len(word) + 1)
                )
                totals[(d_t, d_s)] += layout_counter(
                    keys, modes, 4 - d_t - d_s, 22
                )
    return {
        f"{d_t},{d_s}": value
        for (d_t, d_s), value in sorted(totals.items())
        if value
    }


def main() -> None:
    with zipfile.ZipFile(RELEASE) as archive:
        keys_data = archive.read(PREFIX + "data/keys_full.txt")
        loop_data = archive.read(PREFIX + "data/loop_data.bin")

    declared_keys = expected_keys()
    frozen_keys = parse_keys(keys_data)
    assert frozen_keys == declared_keys

    intersections = loop_intersections(loop_data)
    assert intersections == {"0": 8856, "1": 1080, "2": 360}

    layouts = t4_layouts(declared_keys)
    assert len(layouts) == 10
    assert set(map(tuple, layouts)) == {
        tuple(
            55 if index == 0 and index in selected
            else 10 if index == 0
            else 54 if index == 4 and index in selected
            else 9 if index == 4
            else 53 if index in selected
            else 8
            for index in range(5)
        )
        for selected in itertools.combinations(range(5), 2)
    }

    t3s2 = two_shape_pairs(declared_keys, 3, 2)
    t2s3 = two_shape_pairs(declared_keys, 2, 3)

    patterns = [
        word
        for word in sorted(
            set("".join(chars) for chars in itertools.permutations("TTSSKK"))
        )
        if word.index("S") < word.index("K")
    ]
    deficiency_triples = [
        (d_t, d_s, d_k)
        for d_t in range(5)
        for d_s in range(4)
        for d_k in range(4)
        if d_t + d_s + d_k <= 4
    ]

    result = {
        "all_passed": True,
        "independence": {
            "imports_production_source": False,
            "loop_pair_universe": "all unordered pairs of immutable loop masks",
            "layout_universe": "declarative category specification, not producer output",
        },
        "inputs": {
            "archive_sha256": sha256(RELEASE.read_bytes()),
            "keys_sha256": sha256(keys_data),
            "loop_data_sha256": sha256(loop_data),
        },
        "loop_pairs": {
            "pairs": 10296,
            "intersection_distribution": intersections,
            "maximum_intersection": 2,
        },
        "clean_categories": len(declared_keys),
        "t4": {
            "layouts": len(layouts),
            "category_id_layouts": sorted(layouts),
        },
        "two_shape_layout_rows": {
            "T3S2": t3s2,
            "T2S3": t2s3,
        },
        "three_colour": {
            "exchange_quotient_patterns": len(patterns),
            "deficiency_triples": len(deficiency_triples),
            "jobs": len(patterns) * len(deficiency_triples),
        },
        "singleton_d3_three_path_bound": {
            "selected_incidences": 5 - 3,
            "required_nonempty_paths": 3,
            "strict_failure": 5 - 3 < 3,
        },
    }

    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if "--check" in sys.argv:
        assert EXPECTED.read_text() == rendered
    print(rendered, end="")


if __name__ == "__main__":
    main()
