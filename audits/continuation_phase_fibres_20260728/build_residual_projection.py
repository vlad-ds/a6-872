#!/usr/bin/env python3
"""Build the small source-bound residual projection from full upstream inputs.

The full 79 MiB table is intentionally not part of the release package.  This
maintainer utility records exact upstream row positions for the 144 raw members
in the Phase-2 intersection.  The runtime checker independently reconstructs
those 144 signatures from the frozen source and checks this projection.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import struct

from audit_common import (
    ENRICHED_RECORD,
    canonical_bytes,
    danger_fibres,
    digest_file,
    enriched_chain_record,
    omissions_for_chain,
)


EXPECTED_RECORDS_SHA256 = (
    "6ace7adf70cfe8afd6620108252174e6bca6eda56cd90ae8cf615c9f87260bb7"
)
EXPECTED_CASES_SHA256 = (
    "1a3edbfd38613fa432582db02e6f76cdfff6d17e2032fe0de17622cd1a62be88"
)
EXPECTED_RECORDS_BYTES = 82_710_228
EXPECTED_CASES_BYTES = 4_942_048


def read_categories_and_rows(
    path: Path,
) -> tuple[list[dict[str, object]], dict[bytes, list[tuple[int, int]]]]:
    categories: list[dict[str, object]] = []
    positions: dict[bytes, list[tuple[int, int]]] = defaultdict(list)
    with path.open("rb") as handle:
        raw = handle.read(4)
        if len(raw) != 4:
            raise AssertionError("residual records: short header")
        category_count, = struct.unpack("<I", raw)
        for category_id in range(category_count):
            header = handle.read(16)
            if len(header) != 16:
                raise AssertionError(f"residual category {category_id}: short header")
            budget, length, mode_code, count = struct.unpack("<iiiI", header)
            categories.append(
                {
                    "category_id": category_id,
                    "budget": budget,
                    "length": length,
                    "mode": chr(mode_code),
                    "record_count": count,
                }
            )
            for row_index in range(count):
                row = handle.read(ENRICHED_RECORD.size)
                if len(row) != ENRICHED_RECORD.size:
                    raise AssertionError(
                        f"residual category {category_id}: truncated row"
                    )
                positions[row].append((category_id, row_index))
        if handle.read(1):
            raise AssertionError("residual records: trailing bytes")
    return categories, positions


def read_selected_case_projection(
    path: Path,
    categories: list[dict[str, object]],
) -> dict[str, object]:
    with path.open() as handle:
        header = handle.readline().split()
        if len(header) != 2:
            raise AssertionError("residual cases: malformed header")
        category_count, case_count = map(int, header)
        if category_count != len(categories):
            raise AssertionError("residual case/record category-count mismatch")
        for category_id, expected in enumerate(categories):
            fields = handle.readline().split()
            if len(fields) != 5 or fields[0] != "CAT":
                raise AssertionError(f"residual CAT {category_id}: malformed")
            actual = (
                int(fields[1]), int(fields[2]), int(fields[3]), fields[4]
            )
            wanted = (
                category_id,
                int(expected["budget"]),
                int(expected["length"]),
                str(expected["mode"]),
            )
            if actual != wanted:
                raise AssertionError(
                    f"residual CAT {category_id}: {actual} != {wanted}"
                )
        selected = 0
        empty_selected = 0
        slot_counts: Counter[int] = Counter()
        for case_index in range(case_count):
            fields = handle.readline().split()
            if len(fields) < 24 or fields[0] != "CASE":
                raise AssertionError(f"residual CASE {case_index}: malformed")
            dh, dk = int(fields[1]), int(fields[2])
            pattern = fields[3]
            offset = 4
            parsed_slots: list[int] = []
            for _ in range(5):
                count = int(fields[offset])
                offset += 1
                identifiers = tuple(
                    map(int, fields[offset:offset + count])
                )
                offset += count
                if count not in (0, 1):
                    raise AssertionError(
                        f"residual CASE {case_index}: category multiplicity"
                    )
                parsed_slots.append(identifiers[0] if identifiers else -1)
                offset += 3  # left, right, and direct seam weights
            if offset != len(fields):
                raise AssertionError(
                    f"residual CASE {case_index}: trailing fields"
                )
            slots = tuple(parsed_slots)
            if dh == 1 and dk == 0 and pattern == "HKKH":
                selected += 1
                if -1 in slots:
                    empty_selected += 1
                for category_id in slots:
                    if category_id >= 0:
                        slot_counts[category_id] += 1
        if handle.readline():
            raise AssertionError("residual cases: trailing rows")
    return {
        "all_cases": case_count,
        "selected_dh": 1,
        "selected_dk": 0,
        "selected_pattern": "HKKH",
        "selected_cases": selected,
        "selected_empty_cases": empty_selected,
        "selected_used_categories": len(slot_counts),
        "selected_nonempty_slot_occurrences": sum(slot_counts.values()),
        "selected_category_slot_counts": {
            str(key): value for key, value in sorted(slot_counts.items())
        },
    }


def build(records_path: Path, cases_path: Path) -> dict[str, object]:
    if digest_file(records_path) != EXPECTED_RECORDS_SHA256:
        raise AssertionError("upstream residual-record table hash drift")
    if digest_file(cases_path) != EXPECTED_CASES_SHA256:
        raise AssertionError("upstream residual-case table hash drift")
    if records_path.stat().st_size != EXPECTED_RECORDS_BYTES:
        raise AssertionError("upstream residual-record table size drift")
    if cases_path.stat().st_size != EXPECTED_CASES_BYTES:
        raise AssertionError("upstream residual-case table size drift")

    categories, positions = read_categories_and_rows(records_path)
    domain = {
        (
            int(row["budget"]),
            int(row["length"]),
            str(row["mode"]),
        ): int(row["category_id"])
        for row in categories
    }
    fibres = danger_fibres()
    in_domain = [fibre for fibre in fibres if fibre.key in domain]
    if (
        len(categories) != 104
        or len(in_domain) != 72
        or sum(len(fibre.members) for fibre in in_domain) != 144
        or len({fibre.category_id for fibre in in_domain}) != 33
    ):
        raise AssertionError("residual seed/domain census drift")

    projection_rows: list[dict[str, object]] = []
    for fibre in in_domain:
        category_id = domain[fibre.key]
        for member in fibre.members:
            enriched = enriched_chain_record(member.chain)
            all_found = positions.get(enriched, [])
            found = [
                position
                for position in all_found
                if position[0] == category_id
            ]
            if len(found) != 1:
                raise AssertionError(
                    "upstream category-keyed membership mismatch for "
                    f"{fibre.fibre_id}: expected_category={category_id} "
                    f"all_positions={all_found}"
                )
            upstream_category, upstream_row = found[0]
            omitted = omissions_for_chain(member.chain)
            projection_rows.append(
                {
                    "fibre_id": fibre.fibre_id,
                    "key": [fibre.budget, fibre.length, fibre.mode],
                    "raw_template_index": member.raw_index,
                    "trailing_phase": member.trailing_phase,
                    "chain_sha256": sha256(
                        struct.pack(
                            "<" + "H" * len(member.chain), *member.chain
                        )
                    ).hexdigest(),
                    "packed_hex": fibre.packed.hex(),
                    "omissions": list(omitted),
                    "enriched_hex": enriched.hex(),
                    "upstream_category_id": upstream_category,
                    "upstream_record_index": upstream_row,
                }
            )
    projection_rows.sort(
        key=lambda row: (
            str(row["fibre_id"]),
            int(row["raw_template_index"]),
        )
    )
    unique_enriched = len(
        {
            (tuple(row["key"]), row["enriched_hex"])
            for row in projection_rows
        }
    )
    unique_raw_rows = len(
        {row["enriched_hex"] for row in projection_rows}
    )
    if len(projection_rows) != 144 or unique_enriched != 144:
        raise AssertionError("residual projection is not 144 distinct rows")

    case_projection = read_selected_case_projection(cases_path, categories)
    danger_by_domain_category = Counter(
        domain[fibre.key] for fibre in in_domain
    )
    selected_slot_fibre_occurrences = sum(
        int(case_projection["selected_category_slot_counts"].get(
            str(category_id), 0
        ))
        * fibre_count
        for category_id, fibre_count in danger_by_domain_category.items()
    )
    case_projection["selected_slot_fibre_occurrences"] = (
        selected_slot_fibre_occurrences
    )
    if (
        case_projection["selected_cases"] != 9880
        or case_projection["selected_used_categories"] != 90
        or selected_slot_fibre_occurrences != 2215
    ):
        raise AssertionError("residual selected-case projection drift")

    return {
        "schema": "residual-phase-fibre-source-bound-projection-v1",
        "scope": (
            "Membership evidence for exactly the 72/2110 in-domain danger "
            "fibres. The 82,710,228-byte upstream table is hash-pinned but "
            "intentionally absent, so this is not an independent global-table check."
        ),
        "upstream": {
            "records_sha256": EXPECTED_RECORDS_SHA256,
            "records_bytes": EXPECTED_RECORDS_BYTES,
            "cases_sha256": EXPECTED_CASES_SHA256,
            "cases_bytes": EXPECTED_CASES_BYTES,
        },
        "domain_categories": categories,
        "case_projection": case_projection,
        "statistics": {
            "seed_fibres": len(fibres),
            "in_domain_fibres": len(in_domain),
            "in_domain_raw_members": sum(
                len(fibre.members) for fibre in in_domain
            ),
            "in_domain_seed_categories": len(
                {fibre.category_id for fibre in in_domain}
            ),
            "out_of_domain_fibres": len(fibres) - len(in_domain),
            "projection_rows": len(projection_rows),
            "unique_category_keyed_enriched_signatures": unique_enriched,
            "unique_59_byte_rows_without_category": unique_raw_rows,
        },
        "rows": projection_rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--records", type=Path, required=True)
    parser.add_argument("--cases", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parent / "vendor/residual_projection.json",
    )
    args = parser.parse_args()
    payload = build(args.records.resolve(), args.cases.resolve())
    args.output.write_bytes(canonical_bytes(payload))
    print(
        f"WROTE {args.output} rows={len(payload['rows'])} "
        f"sha256={digest_file(args.output)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
