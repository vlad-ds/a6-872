#!/usr/bin/env python3
"""Independent bounded checks for the low-s Risk-D l3 catalogue consumers.

The layout universe is the Cartesian set of all ordered nonnegative budget
triples and all admissible component-count triples; it is not obtained from a
production layout generator.  The deficiency-feasibility oracle is a fresh
dynamic program over per-loop increments {0,1,2,3,4}.

Catalogue scans are implementation-conformance checks, not independent
catalogue generation.  They verify the complete serialized carrier schema,
normalization sentinel, support cardinalities, uniqueness, and the shared
T2/U2 byte identity across the independently packaged s3 and s4 releases.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import struct
import zipfile
from pathlib import Path


CAMP = Path(__file__).resolve().parents[3]
RELEASES = CAMP / "incoming" / "releases"
M = (4, 4, 7, 7, 10, 10, 11, 13, 14, 15, 16, 17, 19, 19, 22, 22, 22, 24, 24, 25, 25)


def popcount(value: int) -> int:
    """Portable to the campaign host's stock Python 3.9."""
    return bin(value).count("1")


def layout_census(total_budget: int, total_components: int) -> dict[str, int]:
    total = 0
    empty = [0, 0, 0]
    for b0 in range(total_budget + 1):
        for b1 in range(total_budget - b0 + 1):
            b2 = total_budget - b0 - b1
            budgets = (b0, b1, b2)
            choices = [
                tuple(range(0 if b == 0 else 1, M[b] + 1))
                for b in budgets
            ]
            for lengths in itertools.product(*choices):
                if sum(lengths) != total_components:
                    continue
                total += 1
                for i, length in enumerate(lengths):
                    empty[i] += length == 0
    return {
        "layouts": total,
        "empty_r0": empty[0],
        "empty_r1": empty[1],
        "empty_r2": empty[2],
    }


def independent_resource_feasible(current: int, remaining: int, target: int) -> bool:
    reachable = {current}
    for _ in range(remaining):
        reachable = {x + d for x in reachable for d in range(5)}
    return target in reachable


def scan_records(data: bytes, loops: int, deficiency: int) -> dict[str, object]:
    n, kpaths = struct.unpack_from("<II", data)
    assert kpaths == 2
    assert len(data) == 8 + 48 * n
    expected_classes = 4 * loops + 1 - deficiency
    records = []
    for i in range(n):
        record = data[8 + 48 * i : 8 + 48 * (i + 1)]
        p0, p1, p2, p3, c0, c1, l0, l1, l2 = struct.unpack("<HHHHQQQQQ", record)
        assert p0 == 0
        assert max(p1, p2, p3) < 720
        assert c1 >> 56 == 0
        assert l2 >> 16 == 0
        assert popcount(c0) + popcount(c1) == expected_classes
        assert popcount(l0) + popcount(l1) + popcount(l2) == loops
        records.append(record)
    assert len(set(records)) == n
    return {
        "records": n,
        "sha256": hashlib.sha256(data).hexdigest(),
        "all_normalized": True,
        "all_unique": True,
    }


def member(zip_name: str, member_name: str) -> bytes:
    with zipfile.ZipFile(RELEASES / zip_name) as zf:
        return zf.read(member_name)


def main() -> None:
    layouts = {}
    specs = {
        "s1": (14, 25, range(5)),
        "s2": (13, 24, range(6)),
        "s3": (12, 23, range(5)),
        "s4": (11, 22, range(4)),
    }
    for label, (delta, components, ds) in specs.items():
        layouts[label] = {
            str(d): layout_census(delta - d, components)
            for d in ds
        }

    resource_cases = 0
    resource_mismatches = 0
    for target in range(7):
        for current in range(11):
            for remaining in range(6):
                oracle = independent_resource_feasible(current, remaining, target)
                production_bound = current <= target <= current + 4 * remaining
                resource_cases += 1
                resource_mismatches += oracle != production_bound
    assert resource_mismatches == 0

    catalogues = {}
    for d in range(5):
        key = f"s1_T2_d{d}"
        data = member(
            "l3_s1_complete_release.zip",
            f"l3_s1_complete_release/T2_d{d}.bin",
        )
        catalogues[key] = scan_records(data, 2, d)

    for kind, loops, max_d in (("T2", 2, 5), ("U2", 3, 5)):
        for d in range(max_d + 1):
            key = f"s2_{kind}_d{d}"
            data = member(
                "l3_s2_complete_release_v2.zip",
                f"l3_s2_complete_release_v2/data/{kind}_d{d}.bin",
            )
            catalogues[key] = scan_records(data, loops, d)

    s3_bytes = {}
    for kind, loops in (("T2", 2), ("U2", 3), ("L4", 4)):
        for d in range(5):
            key = f"s3_{kind}_d{d}"
            data = member(
                "l3_s3_final_release.zip",
                f"l3_s3_final_release/data/{kind}_d{d}.bin",
            )
            s3_bytes[(kind, d)] = data
            catalogues[key] = scan_records(data, loops, d)

    cross_package_equal = {}
    for kind, loops in (("T2", 2), ("U2", 3)):
        for d in range(4):
            data = member(
                "l3_s4_complete_release.zip",
                f"l3_s4_complete_release/data/{kind}_d{d}.bin",
            )
            catalogues[f"s4_{kind}_d{d}"] = scan_records(data, loops, d)
            cross_package_equal[f"{kind}_d{d}"] = data == s3_bytes[(kind, d)]
    assert all(cross_package_equal.values())

    result = {
        "catalogues": catalogues,
        "cross_package_equal": cross_package_equal,
        "layouts": layouts,
        "resource_bound": {
            "cases": resource_cases,
            "mismatches": resource_mismatches,
        },
    }
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
