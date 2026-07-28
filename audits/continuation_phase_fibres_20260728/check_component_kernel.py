#!/usr/bin/env python3
"""Finite Risk-D containment check for the component-kernel interface."""
from __future__ import annotations

import argparse
from hashlib import sha256
import re

from audit_common import (
    EXPECTED_MEMBER_SHA256,
    canonical_bytes,
    compare_receipt,
    danger_fibres,
    disjoint_masks,
    exact_mask,
    member_bytes,
    pack_chain,
    packed_fields,
    parse_kernels,
    require_snippets,
    seed_summary,
    source_text,
    union_masks,
    weight_ids,
    HERE,
)


RECEIPT = "component_kernel_receipt.json"


def consumer_observation(
    packed: bytes,
    endpoints: tuple[int, ...],
    kernel_mask: tuple[int, ...],
) -> tuple[object, ...]:
    start, exit_id, clean_mask = packed_fields(packed)
    seam_pairs = (
        (exit_id, endpoints[0]),
        (endpoints[1], start),
        (exit_id, endpoints[2]),
        (endpoints[3], start),
        (endpoints[0], start),
        (exit_id, endpoints[1]),
        (endpoints[2], start),
        (exit_id, endpoints[3]),
    )
    joined = union_masks(clean_mask, kernel_mask)
    return (
        disjoint_masks(clean_mask, kernel_mask),
        exact_mask(joined),
        tuple(weight_ids(left, right) == 3 for left, right in seam_pairs),
        joined,
    )


def build_receipt() -> dict[str, object]:
    consumer = source_text("compact_two_all.cpp")
    builder = source_text("build_component_kernels.cpp")
    require_snippets(
        consumer,
        "compact_two_all.cpp",
        (
            "struct Rec { uint16_t s=65535,e=65535; Mask m; };",
            "struct Ker { array<pair<uint16_t,uint16_t>,2> p; Mask m; };",
            "Rec tr(const Rec&r,int a){return Rec{REL[a][r.s],REL[a][r.e],transMask(r.m,a)};}",
            "f.read((char*)&r.s,2);f.read((char*)&r.e,2);",
            "f.read((char*)&z.m.c0,8);",
            "static inline bool exact(const Mask&m)",
            "bool solveHHKK(const Ker&H,const Case&cs)",
            "bool solveHKHK(const Ker&H,const Case&cs)",
            "bool solveHKKH(const Ker&H,const Case&cs)",
        ),
    )
    require_snippets(
        builder,
        "build_component_kernels.cpp",
        (
            "tie(p,m.c0,m.c1,m.l0,m.l1,m.l2)",
            "vector<pair<int,int>>E;",
            "vector<pair<int,int>>paths;",
            "r.p.resize(2*kpaths);",
            "f.write((char*)r.p.data(),2*r.p.size());",
            "f.write((char*)&r.m.c0,8);",
        ),
    )
    lost_identifiers = (
        "raw_chain", "macro_id", "q_sequence", "trailing_phase",
        "selected_edge", "path_cover",
    )
    identifier_hits = {
        identifier: bool(re.search(rf"\b{re.escape(identifier)}\b", consumer))
        for identifier in lost_identifiers
    }
    if any(identifier_hits.values()):
        raise AssertionError(
            f"component consumer reads a lost identifier: {identifier_hits}"
        )

    kernel_counts, kernels = parse_kernels()
    if len(kernels) != 1084:
        raise AssertionError(f"kernel census drift: {len(kernels)} != 1084")

    fibres = danger_fibres()
    observation_hash = sha256()
    fibre_contexts = 0
    raw_member_contexts = 0
    within_fibre_splits = 0
    for fibre in fibres:
        member_packed = tuple(pack_chain(member.chain) for member in fibre.members)
        if any(packed != fibre.packed for packed in member_packed):
            raise AssertionError(f"{fibre.fibre_id}: raw member left its fibre")
        for kernel_file, kernel_index, endpoints, kernel_mask in kernels:
            observations = tuple(
                consumer_observation(packed, endpoints, kernel_mask)
                for packed in member_packed
            )
            fibre_contexts += 1
            raw_member_contexts += len(observations)
            if len(set(observations)) != 1:
                within_fibre_splits += 1
                raise AssertionError(
                    "STOP: component-kernel consumer split phase fibre "
                    f"{fibre.fibre_id} at {kernel_file}:{kernel_index}"
                )
            observation_hash.update(bytes.fromhex(fibre.fibre_id))
            observation_hash.update(kernel_file.encode())
            observation_hash.update(kernel_index.to_bytes(4, "little"))
            observation_hash.update(repr(observations[0]).encode())

    if fibre_contexts != 2_287_240:
        raise AssertionError(f"fibre/kernel contexts: {fibre_contexts}")
    if raw_member_contexts != 5_722_436:
        raise AssertionError(f"raw-member/kernel contexts: {raw_member_contexts}")

    return {
        "schema": "continuation-phase-component-kernel-v1",
        "status": "PASS",
        "scope": (
            "finite containment for the shipped s1_j2 compact_two_all "
            "two-path S2/T2 component-kernel interface only"
        ),
        "seed": seed_summary(),
        "production_sources": {
            "archive_member:compact_two_all.cpp": {
                "sha256": EXPECTED_MEMBER_SHA256["compact_two_all.cpp"],
                "citations": ["lines 7-10", "18-20", "23-26", "30-58"],
            },
            "archive_member:build_component_kernels.cpp": {
                "sha256": EXPECTED_MEMBER_SHA256["build_component_kernels.cpp"],
                "citations": ["lines 2", "6", "8"],
            },
        },
        "mechanical_dead_field_check": {
            "consumer_record_fields": ["start", "exit", "class_mask", "loop_mask"],
            "kernel_fields": ["ordered_path_endpoints", "class_mask", "loop_mask"],
            "lost_identifiers_checked_absent": identifier_hits,
            "builder_history_not_serialized": [
                "selected incidence edges",
                "path-cover successor links",
                "construction traversal history",
            ],
            "source_hashes_pinned": True,
        },
        "kernel_files": {
            "counts": kernel_counts,
            "files": len(kernel_counts),
            "records": len(kernels),
        },
        "containment": {
            "fibre_kernel_contexts": fibre_contexts,
            "raw_member_kernel_contexts": raw_member_contexts,
            "within_fibre_observation_splits": within_fibre_splits,
            "observation_sha256": observation_hash.hexdigest(),
        },
        "result": (
            "No in-scope lost-field read and no behaviour split. "
            "This does not establish global forward simulation."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--write-receipt",
        action="store_true",
        help="maintainer mode: write the deterministic receipt",
    )
    args = parser.parse_args()
    receipt = build_receipt()
    if args.write_receipt:
        (HERE / RECEIPT).write_bytes(canonical_bytes(receipt))
    data = compare_receipt(receipt, RECEIPT)
    print(data.decode(), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
