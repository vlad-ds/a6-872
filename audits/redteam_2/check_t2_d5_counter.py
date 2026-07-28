#!/usr/bin/env python3
"""Audit the published ``T2_d5 = 96`` counter in the S1/J2 release.

The binary header reports 96 two-path records, but the taxonomy label ``T2``
also claims that each record uses two loops.  This checker parses the masks
directly from the release ZIP and compares any one-loop contamination with
the separately published ``S2_d0`` catalogue.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import struct
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RELEASE = ROOT / "incoming/releases/s1_j2_x0_complete_release.zip"
HEADER = struct.Struct("<II")
PORTS = struct.Struct("<4H")
MASKS = struct.Struct("<5Q")


def artifact(path: Path) -> dict[str, object]:
    data = path.read_bytes()
    return {
        "path": str(path.resolve()),
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
    }


def parse_records(data: bytes) -> tuple[int, list[bytes], list[int]]:
    count, paths = HEADER.unpack_from(data, 0)
    if paths != 2:
        raise AssertionError(f"expected two paths, got {paths}")
    record_size = PORTS.size + MASKS.size
    expected_size = HEADER.size + count * record_size
    if len(data) != expected_size:
        raise AssertionError(
            f"size mismatch: {len(data)} != {expected_size}"
        )

    records: list[bytes] = []
    loop_counts: list[int] = []
    for index in range(count):
        start = HEADER.size + index * record_size
        record = data[start : start + record_size]
        _c0, _c1, l0, l1, l2 = MASKS.unpack_from(record, PORTS.size)
        records.append(record)
        loop_counts.append(l0.bit_count() + l1.bit_count() + l2.bit_count())
    return count, records, loop_counts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", type=Path, default=DEFAULT_RELEASE)
    args = parser.parse_args()

    with zipfile.ZipFile(args.release) as archive:
        t2_names = [
            name for name in archive.namelist() if name.endswith("/T2_d5.bin")
        ]
        s2_names = [
            name for name in archive.namelist() if name.endswith("/S2_d0.bin")
        ]
        if len(t2_names) != 1 or len(s2_names) != 1:
            raise AssertionError(
                f"expected one T2_d5 and S2_d0 member, got "
                f"{t2_names!r}, {s2_names!r}"
            )
        t2_data = archive.read(t2_names[0])
        s2_data = archive.read(s2_names[0])

    t2_count, t2_records, t2_loop_counts = parse_records(t2_data)
    s2_count, s2_records, s2_loop_counts = parse_records(s2_data)
    contaminated_indices = [
        index for index, loops in enumerate(t2_loop_counts) if loops != 2
    ]
    one_loop_records = [
        record
        for record, loops in zip(t2_records, t2_loop_counts)
        if loops == 1
    ]
    actual_two_loop_records = sum(loops == 2 for loops in t2_loop_counts)

    checks = {
        "t2_header_count_is_published_96": t2_count == 96,
        "s2_header_count_is_4": s2_count == 4,
        "t2_has_exactly_92_two_loop_records": actual_two_loop_records == 92,
        "t2_has_exactly_4_one_loop_records": len(one_loop_records) == 4,
        "t2_one_loop_records_are_exactly_s2_d0": (
            set(one_loop_records) == set(s2_records)
            and len(set(one_loop_records)) == len(one_loop_records)
        ),
        "s2_records_are_all_one_loop": set(s2_loop_counts) == {1},
        "no_other_loop_cardinality_in_t2": set(t2_loop_counts) == {1, 2},
    }
    passed = all(checks.values())
    output = {
        "schema": "redteam-s1-j2-t2-d5-counter-audit-v1",
        "passed": passed,
        "release": artifact(args.release),
        "published_counter": {"family": "T2_d5", "records": t2_count},
        "parsed_counter": {
            "two_loop_records": actual_two_loop_records,
            "one_loop_records": len(one_loop_records),
            "one_loop_record_indices": contaminated_indices,
            "loop_cardinality_histogram": {
                str(loops): t2_loop_counts.count(loops)
                for loops in sorted(set(t2_loop_counts))
            },
        },
        "comparison_family": {"family": "S2_d0", "records": s2_count},
        "checks": checks,
        "impact": (
            "The published T2_d5=96 taxonomy counter is false: four records "
            "are the S2_d0 one-loop family. The downstream zero search used "
            "the 96-record superset, so this miscount is a safe relaxation "
            "for the cell's negative result, not an omitted case."
        ),
    }
    print(json.dumps(output, indent=2, sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
