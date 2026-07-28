#!/usr/bin/env python3
"""Finite Risk-D containment check for the S1 case/layout interface."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from io import TextIOWrapper
import re

from audit_common import (
    EXPECTED_MEMBER_SHA256,
    S1_PREFIX,
    archive,
    canonical_bytes,
    category_keys,
    compare_receipt,
    danger_fibres,
    exact_mask,
    pack_chain,
    packed_fields,
    parse_compact_records,
    require_file_hash,
    require_snippets,
    seed_summary,
    source_text,
    HERE,
    VENDOR,
)


RECEIPT = "case_layout_receipt.json"
ROLE_BY_PATTERN = {
    "HHKK": ("before", "between", "after", "between", "after"),
    "HKHK": ("before", "after", "between", "between", "after"),
    "HKKH": ("before", "after", "between", "between", "after"),
}


def raw_case_observation(role: str, packed: bytes) -> tuple[object, ...]:
    start, exit_id, mask = packed_fields(packed)
    if role == "before":
        ports = ("anchor_exit", exit_id, "returned_start", start)
    elif role == "after":
        ports = ("anchor_start", start, "returned_exit", exit_id)
    elif role == "between":
        ports = (
            "anchor_start", start, "anchor_exit", exit_id,
            "returned_start", start, "returned_exit", exit_id,
        )
    else:
        raise AssertionError(f"unknown chronological role {role}")
    # Every production role transforms and returns the whole packed record.
    # The role-specific anchor differs, but both endpoints and all masks remain
    # observable downstream.
    return role, ports, start, exit_id, mask, exact_mask(mask)


def parse_s4_case_table(path_name: str) -> dict[str, object]:
    path = VENDOR / path_name
    with path.open() as handle:
        header = handle.readline().split()
        if len(header) != 2:
            raise AssertionError(f"{path_name}: malformed header")
        category_count, case_count = map(int, header)
        keys: list[tuple[int, int, str]] = []
        for category_id in range(category_count):
            fields = handle.readline().split()
            if (
                len(fields) != 5
                or fields[0] != "CAT"
                or int(fields[1]) != category_id
            ):
                raise AssertionError(f"{path_name}: malformed CAT row")
            keys.append((int(fields[2]), int(fields[3]), fields[4]))
        widths: Counter[int] = Counter()
        empty_positions: Counter[int] = Counter()
        for case_index in range(case_count):
            fields = handle.readline().split()
            if not fields or fields[0] != "CASE":
                raise AssertionError(f"{path_name}: malformed CASE {case_index}")
            slots = tuple(map(int, fields[1:]))
            widths[len(slots)] += 1
            for position, category_id in enumerate(slots):
                if category_id == -1:
                    empty_positions[position] += 1
        if handle.readline():
            raise AssertionError(f"{path_name}: trailing rows")
    return {
        "categories": category_count,
        "cases": case_count,
        "keys": keys,
        "case_widths": {
            str(key): value for key, value in sorted(widths.items())
        },
        "empty_positions": {
            str(key): value for key, value in sorted(empty_positions.items())
        },
    }


def build_receipt() -> dict[str, object]:
    consumer = source_text("compact_two_all.cpp")
    producer = source_text("build_cases.py")
    require_snippets(
        producer,
        "build_cases.py",
        (
            "rec(i+1,rb,rn,a+(None,))",
            "def ids(modes,lay):return [-1 if sp is None else kid[(sp,mo)]",
            "for dh,dk,pat,modes,lay in two:f.write('CASE '",
        ),
    )
    require_snippets(
        consumer,
        "compact_two_all.cpp",
        (
            "struct Rec { uint16_t s=65535,e=65535; Mask m; };",
            "struct Case { int dh=0,dk=0; string pat; array<int,5> cat{}; };",
            "for(int&x:z.cat)q>>x;",
            "const vector<Rec>& after(int cat,int source)",
            "const vector<Rec>& before(int cat,int target)",
            "const vector<Rec>& between(int cat,int source,int target)",
            "bool solveHHKK(const Ker&H,const Case&cs)",
            "bool solveHKHK(const Ker&H,const Case&cs)",
            "bool solveHKKH(const Ker&H,const Case&cs)",
        ),
    )
    lost_identifiers = (
        "raw_chain", "macro_id", "q_sequence", "trailing_phase"
    )
    lost_identifier_hits = {
        identifier: bool(re.search(rf"\b{identifier}\b", consumer))
        for identifier in lost_identifiers
    }
    if any(lost_identifier_hits.values()):
        raise AssertionError(
            f"case/layout consumer reads a lost field: {lost_identifier_hits}"
        )

    compact_keys, compact_rows = parse_compact_records()
    fibres = danger_fibres()
    fibres_by_category: dict[int, list[object]] = defaultdict(list)
    for fibre in fibres:
        fibres_by_category[fibre.category_id].append(fibre)
    missing_compact_rows = 0
    multiplicity_mismatches = 0
    for fibre in fibres:
        multiplicity = compact_rows[fibre.category_id][fibre.packed]
        if multiplicity == 0:
            missing_compact_rows += 1
        if multiplicity != len(fibre.members):
            multiplicity_mismatches += 1
    if missing_compact_rows or multiplicity_mismatches:
        raise AssertionError(
            "compact danger-row membership/multiplicity failure: "
            f"missing={missing_compact_rows} "
            f"mismatched={multiplicity_mismatches}"
        )

    category_slot_counts: Counter[int] = Counter()
    pattern_counts: Counter[str] = Counter()
    empty_cases = 0
    empty_positions: Counter[int] = Counter()
    slot_fibre_occurrences = 0
    raw_member_slot_contexts = 0
    within_fibre_splits = 0
    observation_hash = sha256()
    with archive().open(S1_PREFIX + "two_cases.txt") as binary:
        with TextIOWrapper(binary, encoding="utf-8") as handle:
            header = handle.readline().split()
            if len(header) != 2:
                raise AssertionError("two_cases.txt: malformed header")
            category_count, case_count = map(int, header)
            if category_count != 209 or case_count != 749_745:
                raise AssertionError(
                    f"two_cases census: {category_count}, {case_count}"
                )
            case_keys: list[tuple[int, int, str]] = []
            for category_id in range(category_count):
                fields = handle.readline().split()
                if (
                    len(fields) != 5
                    or fields[0] != "CAT"
                    or int(fields[1]) != category_id
                ):
                    raise AssertionError(
                        f"two_cases CAT {category_id}: malformed"
                    )
                case_keys.append(
                    (int(fields[2]), int(fields[3]), fields[4])
                )
            if tuple(case_keys) != compact_keys or tuple(case_keys) != category_keys():
                raise AssertionError("case/compact/key category tables differ")

            for case_index in range(case_count):
                fields = handle.readline().split()
                if len(fields) != 9 or fields[0] != "CASE":
                    raise AssertionError(
                        f"two_cases CASE {case_index}: malformed"
                    )
                pattern = fields[3]
                if pattern not in ROLE_BY_PATTERN:
                    raise AssertionError(f"unknown case pattern {pattern}")
                slots = tuple(map(int, fields[4:]))
                pattern_counts[pattern] += 1
                if -1 in slots:
                    empty_cases += 1
                for position, category_id in enumerate(slots):
                    if category_id == -1:
                        empty_positions[position] += 1
                        continue
                    if not 0 <= category_id < category_count:
                        raise AssertionError("case category out of range")
                    category_slot_counts[category_id] += 1
                    role = ROLE_BY_PATTERN[pattern][position]
                    for fibre in fibres_by_category.get(category_id, ()):
                        observations = tuple(
                            raw_case_observation(
                                role, pack_chain(member.chain)
                            )
                            for member in fibre.members
                        )
                        slot_fibre_occurrences += 1
                        raw_member_slot_contexts += len(observations)
                        if len(set(observations)) != 1:
                            within_fibre_splits += 1
                            raise AssertionError(
                                "STOP: case/layout consumer split phase fibre "
                                f"{fibre.fibre_id} at CASE {case_index} "
                                f"position {position}"
                            )
                        observation_hash.update(
                            case_index.to_bytes(4, "little")
                        )
                        observation_hash.update(bytes((position,)))
                        observation_hash.update(bytes.fromhex(fibre.fibre_id))
                        observation_hash.update(repr(observations[0]).encode())
            if handle.readline():
                raise AssertionError("two_cases.txt: trailing rows")

    expected_empty_positions = {
        0: 20_670,
        1: 20_724,
        2: 20_730,
        3: 20_724,
        4: 20_670,
    }
    unseen_seed_categories = sorted(
        category_id
        for category_id in fibres_by_category
        if category_slot_counts[category_id] == 0
    )
    if (
        set(pattern_counts) != set(ROLE_BY_PATTERN)
        or empty_cases != 101_358
        or dict(empty_positions) != expected_empty_positions
        or slot_fibre_occurrences != 866_997
        or unseen_seed_categories
        or within_fibre_splits
    ):
        raise AssertionError("case/layout containment census drift")

    historical_hashes = {
        relative: require_file_hash(relative)
        for relative in (
            "vendor/historical_build_s4_one_data.py",
            "vendor/historical_one_colour_full_s5.cpp",
            "vendor/historical_s4_one_d0_cases.txt",
            "vendor/corrected_s4_one_d0_cases.txt",
        )
    }
    historical_builder = (
        VENDOR / "historical_build_s4_one_data.py"
    ).read_text()
    historical_consumer = (
        VENDOR / "historical_one_colour_full_s5.cpp"
    ).read_text()
    require_snippets(
        historical_builder,
        "historical_build_s4_one_data.py",
        (
            "for lay in layouts:fl.append(tuple(kid[x] for x in zip(lay,modes)))",
            "for x in fl:f.write('CASE '+' '.join(map(str,x))+'\\n')",
        ),
    )
    require_snippets(
        historical_consumer,
        "historical_one_colour_full_s5.cpp",
        (
            "array<int,4>x;t>>tag>>x[0]>>x[1]>>x[2]>>x[3];CS.push_back(x);",
            "auto r0=pre(cs[0],A),r1=bet(cs[1],z2,a2),r2=bet(cs[2],z3,a3),r3=post(cs[3],z1);",
        ),
    )
    historical_cases = parse_s4_case_table(
        "historical_s4_one_d0_cases.txt"
    )
    corrected_cases = parse_s4_case_table(
        "corrected_s4_one_d0_cases.txt"
    )
    if historical_cases["keys"] != corrected_cases["keys"]:
        raise AssertionError("historical/corrected S4 category tables differ")
    if historical_cases["case_widths"] != {"3": 4, "4": 256}:
        raise AssertionError("historical S4 short-row census drift")
    if corrected_cases["case_widths"] != {"4": 260}:
        raise AssertionError("corrected S4 positional width drift")
    if corrected_cases["empty_positions"] != {
        "0": 1, "1": 1, "2": 1, "3": 1
    }:
        raise AssertionError("corrected S4 empty-position census drift")
    s4_keys = set(historical_cases["keys"])
    seed_key_intersection = {
        fibre.key for fibre in fibres if fibre.key in s4_keys
    }
    seed_fibre_intersection = sum(
        fibre.key in s4_keys for fibre in fibres
    )
    if seed_key_intersection or seed_fibre_intersection:
        raise AssertionError(
            "STOP: historical S4 lost-field domain intersects Phase-2 seed"
        )

    return {
        "schema": "continuation-phase-case-layout-v1",
        "status": "PASS",
        "scope": (
            "finite containment for the shipped s1_j2 two-colour "
            "HHKK/HKHK/HKKH fixed-five-slot case interface only"
        ),
        "seed": seed_summary(),
        "production_sources": {
            "archive_member:build_cases.py": {
                "sha256": EXPECTED_MEMBER_SHA256["build_cases.py"],
                "citations": ["lines 16", "43", "51-54"],
            },
            "archive_member:compact_two_all.cpp": {
                "sha256": EXPECTED_MEMBER_SHA256["compact_two_all.cpp"],
                "citations": ["lines 7-10", "19", "23-26", "30-58"],
            },
        },
        "mechanical_dead_field_check": {
            "consumer_record_fields": ["start", "exit", "class_mask", "loop_mask"],
            "fixed_chronological_slots": 5,
            "slot_roles": {
                pattern: list(roles)
                for pattern, roles in sorted(ROLE_BY_PATTERN.items())
            },
            "lost_identifiers_checked_absent": lost_identifier_hits,
            "source_hashes_pinned": True,
        },
        "compact_membership": {
            "categories": len(compact_keys),
            "seed_fibres_present": len(fibres),
            "seed_raw_members_represented": sum(
                len(fibre.members) for fibre in fibres
            ),
            "missing_rows": missing_compact_rows,
            "multiplicity_mismatches": multiplicity_mismatches,
        },
        "case_census": {
            "categories": 209,
            "cases": 749_745,
            "patterns": dict(sorted(pattern_counts.items())),
            "explicit_empty_slot_cases": empty_cases,
            "explicit_empty_slot_position_occurrences": {
                str(key): value
                for key, value in sorted(empty_positions.items())
            },
            "seed_categories_unseen": unseen_seed_categories,
        },
        "containment": {
            "slot_fibre_occurrences": slot_fibre_occurrences,
            "raw_member_slot_contexts": raw_member_slot_contexts,
            "within_fibre_observation_splits": within_fibre_splits,
            "observation_sha256": observation_hash.hexdigest(),
        },
        "historical_s4_remaining_scope": {
            "status": "REAL_POSITIONAL_LOSS_OUTSIDE_THIS_SEED",
            "builder_sha256": historical_hashes[
                "vendor/historical_build_s4_one_data.py"
            ],
            "consumer_sha256": historical_hashes[
                "vendor/historical_one_colour_full_s5.cpp"
            ],
            "historical_cases_sha256": historical_hashes[
                "vendor/historical_s4_one_d0_cases.txt"
            ],
            "corrected_cases_sha256": historical_hashes[
                "vendor/corrected_s4_one_d0_cases.txt"
            ],
            "citations": {
                "builder": "lines 19-25",
                "consumer": "lines 6, 8, 10",
            },
            "categories": historical_cases["categories"],
            "historical_short_rows": historical_cases["case_widths"]["3"],
            "corrected_empty_positions": corrected_cases["empty_positions"],
            "seed_category_key_intersection": len(seed_key_intersection),
            "seed_fibre_intersection": seed_fibre_intersection,
            "interpretation": (
                "The lost empty-slot position remains a historical/global "
                "unexamined scope; intersection 0/2110 means it is not an "
                "in-seed STOP for this checker."
            ),
        },
        "result": (
            "No in-scope lost-field read and no behaviour split. "
            "Historical S4 remains open outside the exact seed domain."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-receipt", action="store_true")
    args = parser.parse_args()
    receipt = build_receipt()
    if args.write_receipt:
        (HERE / RECEIPT).write_bytes(canonical_bytes(receipt))
    data = compare_receipt(receipt, RECEIPT)
    print(data.decode(), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
