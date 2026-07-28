#!/usr/bin/env python3
"""Finite Risk-D containment check for the current residual-forest interface."""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import json
import re
import struct

from audit_common import (
    EXPECTED_FILE_SHA256,
    canonical_bytes,
    compare_receipt,
    danger_fibres,
    enriched_chain_record,
    omissions_for_chain,
    pack_chain,
    require_file_hash,
    require_snippets,
    seed_summary,
    HERE,
    VENDOR,
)


RECEIPT = "residual_forest_receipt.json"


def load_projection() -> dict[str, object]:
    require_file_hash("vendor/residual_projection.json")
    payload = json.loads((VENDOR / "residual_projection.json").read_text())
    if payload.get("schema") != "residual-phase-fibre-source-bound-projection-v1":
        raise AssertionError("residual projection schema drift")
    return payload


def chain_digest(chain: tuple[int, ...]) -> str:
    return sha256(
        struct.pack("<" + "H" * len(chain), *chain)
    ).hexdigest()


def build_receipt() -> dict[str, object]:
    source_hashes = {
        relative: require_file_hash(relative)
        for relative in (
            "vendor/build_s3_catalogues.py",
            "vendor/reverse_10_hkkh_emit.cpp",
            "vendor/exact_forest_generic.cpp",
            "vendor/forest_total1_rev.cpp",
            "vendor/PRODUCER_IDENTITIES.md",
        )
    }
    builder = (VENDOR / "build_s3_catalogues.py").read_text()
    emitter = (VENDOR / "reverse_10_hkkh_emit.cpp").read_text()
    forest = (VENDOR / "exact_forest_generic.cpp").read_text()
    producer_identities = (VENDOR / "PRODUCER_IDENTITIES.md").read_text()
    require_snippets(
        builder,
        "build_s3_catalogues.py",
        (
            "def omissions(record):",
            'for macro_idx in record["chain"]:',
            "out.append(incidence_pos[(loop, cls)])",
            "expected = sum(fh.MACROS[idx][\"q\"] for idx in record[\"chain\"])",
            '"<HHQQQQQB7H"',
            "*(omitted + [65535] * (7 - len(omitted)))",
        ),
    )
    require_snippets(
        emitter,
        "reverse_10_hkkh_emit.cpp",
        (
            "uint8_t omission_count = 0;",
            "array<uint16_t, 7> omissions{};",
            "records.read(reinterpret_cast<char *>(&record.omission_count), 1);",
            "records.read(reinterpret_cast<char *>(&record.omissions[index]), 2);",
            "state.omission_count = record.omission_count;",
            "copy_n(record.omissions.begin(), record.omission_count,",
            "bool append_record(State &state, const Record &record)",
            "output.omissions[index] = omissions[index];",
            "static_assert(sizeof(Output) == 65);",
        ),
    )
    require_snippets(
        forest,
        "exact_forest_generic.cpp",
        (
            "struct Input{uint64_t c0,c1,l0,l1,l2;uint16_t om[7],h0,h1,k0,k1;uint8_t on,dh,dk;};",
            "bool solve(Input const& ii)",
            "for(int q=0;q<ii.on;q++){int iid=ii.om[q];",
            "if(cid!=21 || recon.a!=cleanClasses.a || recon.b!=cleanClasses.b)return false;",
            "f.read((char*)rows.data(),N*sizeof(Input));",
        ),
    )
    require_snippets(
        producer_identities,
        "PRODUCER_IDENTITIES.md",
        (
            "./inputs/s3_all_fd_enriched_records.bin",
            "src/reverse_10_hkkh_emit.cpp",
            "src/forest_total1_rev.cpp",
        ),
    )
    lost_identifier_hits = {
        identifier: bool(re.search(rf"\b{identifier}\b", forest))
        for identifier in (
            "raw_chain", "macro_id", "q_sequence", "trailing_phase"
        )
    }
    if any(lost_identifier_hits.values()):
        raise AssertionError(
            f"forest consumer reads raw lost field: {lost_identifier_hits}"
        )

    projection = load_projection()
    domain_rows = projection["domain_categories"]
    domain = {
        (
            int(row["budget"]),
            int(row["length"]),
            str(row["mode"]),
        ): int(row["category_id"])
        for row in domain_rows
    }
    if len(domain) != 104:
        raise AssertionError(f"residual domain categories: {len(domain)}")
    projection_by_member = {
        (str(row["fibre_id"]), int(row["raw_template_index"])): row
        for row in projection["rows"]
    }
    if len(projection_by_member) != len(projection["rows"]):
        raise AssertionError("duplicate projection member key")

    fibres = danger_fibres()
    in_domain = [fibre for fibre in fibres if fibre.key in domain]
    out_of_domain = [fibre for fibre in fibres if fibre.key not in domain]
    missing_rows = 0
    mismatched_rows = 0
    remaining_enriched_collisions = 0
    expected_keys: set[tuple[str, int]] = set()
    category_keyed_signatures: set[tuple[tuple[int, int, str], bytes]] = set()
    raw_signatures: set[bytes] = set()
    per_fibre_signature_digest = sha256()
    for fibre in in_domain:
        fibre_records: list[bytes] = []
        for member in fibre.members:
            key = (fibre.fibre_id, member.raw_index)
            expected_keys.add(key)
            row = projection_by_member.get(key)
            if row is None:
                missing_rows += 1
                continue
            enriched = enriched_chain_record(member.chain)
            omitted = omissions_for_chain(member.chain)
            expected_category = domain[fibre.key]
            expected = {
                "key": [fibre.budget, fibre.length, fibre.mode],
                "chain_sha256": chain_digest(member.chain),
                "packed_hex": pack_chain(member.chain).hex(),
                "omissions": list(omitted),
                "enriched_hex": enriched.hex(),
                "trailing_phase": member.trailing_phase,
                "upstream_category_id": expected_category,
            }
            if any(row[field] != value for field, value in expected.items()):
                mismatched_rows += 1
                raise AssertionError(
                    f"projection mismatch for {fibre.fibre_id}:{member.raw_index}"
                )
            if int(row["upstream_record_index"]) < 0:
                raise AssertionError("negative upstream record index")
            fibre_records.append(enriched)
            category_keyed_signatures.add((fibre.key, enriched))
            raw_signatures.add(enriched)
        if len(fibre_records) != len(set(fibre_records)):
            remaining_enriched_collisions += 1
            raise AssertionError(
                "STOP: omission enrichment failed to split fibre "
                f"{fibre.fibre_id}"
            )
        per_fibre_signature_digest.update(bytes.fromhex(fibre.fibre_id))
        for enriched in sorted(fibre_records):
            per_fibre_signature_digest.update(enriched)

    extra_projection_rows = set(projection_by_member) - expected_keys
    if extra_projection_rows:
        raise AssertionError(
            f"unexpected residual projection rows: {len(extra_projection_rows)}"
        )
    raw_members = sum(len(fibre.members) for fibre in in_domain)
    in_domain_categories = len({fibre.category_id for fibre in in_domain})
    if (
        len(in_domain) != 72
        or raw_members != 144
        or in_domain_categories != 33
        or len(out_of_domain) != 2038
        or len(category_keyed_signatures) != 144
        or missing_rows != 0
        or mismatched_rows != 0
        or remaining_enriched_collisions != 0
    ):
        raise AssertionError("residual containment census drift")

    case_projection = projection["case_projection"]
    if (
        int(case_projection["selected_cases"]) != 9880
        or int(case_projection["selected_used_categories"]) != 90
        or int(case_projection["selected_slot_fibre_occurrences"]) != 2215
    ):
        raise AssertionError("residual case projection drift")
    danger_by_domain_category = Counter(
        domain[fibre.key] for fibre in in_domain
    )
    projected_slot_occurrences = sum(
        int(case_projection["selected_category_slot_counts"].get(
            str(category_id), 0
        ))
        * fibre_count
        for category_id, fibre_count in danger_by_domain_category.items()
    )
    if projected_slot_occurrences != 2215:
        raise AssertionError("residual slot/fibre projection mismatch")

    return {
        "schema": "continuation-phase-residual-forest-v1",
        "status": "PASS",
        "scope": (
            "current S3 recut residual-forest interface; source-bound membership "
            "projection for its exact 72-fibre intersection"
        ),
        "seed": seed_summary(),
        "production_sources": {
            "build_s3_catalogues.py": {
                "sha256": source_hashes["vendor/build_s3_catalogues.py"],
                "citations": ["lines 198-213", "245-272"],
            },
            "reverse_10_hkkh_emit.cpp": {
                "sha256": source_hashes["vendor/reverse_10_hkkh_emit.cpp"],
                "citations": [
                    "lines 30-35", "67-74", "158-196",
                    "260-311", "351-383", "479-486",
                ],
            },
            "exact_forest_generic.cpp": {
                "sha256": source_hashes["vendor/exact_forest_generic.cpp"],
                "citations": ["lines 3-5", "15-19", "21-113", "115-121"],
            },
            "forest_total1_rev.cpp": {
                "sha256": source_hashes["vendor/forest_total1_rev.cpp"],
            },
            "PRODUCER_IDENTITIES.md": {
                "sha256": source_hashes["vendor/PRODUCER_IDENTITIES.md"],
                "citations": ["lines 7-18", "43-50"],
            },
        },
        "mechanical_reexpansion_check": {
            "raw_phase_derived_field": "sorted omitted incidence identifiers",
            "serialized_clean_record_bytes": 59,
            "forest_input_bytes": 65,
            "builder_reads_raw_chain_to_compute_omissions": True,
            "emitter_reads_and_preserves_omissions": True,
            "forest_reconstructs_clean_roots_from_omissions": True,
            "forest_lost_identifiers_checked_absent": lost_identifier_hits,
        },
        "projection_provenance": {
            "kind": "source-bound, not independent global-table verification",
            "projection_sha256": EXPECTED_FILE_SHA256[
                "vendor/residual_projection.json"
            ],
            "upstream_records_sha256": projection["upstream"][
                "records_sha256"
            ],
            "upstream_records_bytes": projection["upstream"][
                "records_bytes"
            ],
            "upstream_cases_sha256": projection["upstream"]["cases_sha256"],
            "upstream_cases_bytes": projection["upstream"]["cases_bytes"],
            "upstream_table_vendored": False,
            "projection_rows": len(projection["rows"]),
        },
        "domain": {
            "record_categories": len(domain),
            "in_domain_fibres": len(in_domain),
            "in_domain_raw_members": raw_members,
            "in_domain_seed_categories": in_domain_categories,
            "out_of_domain_fibres": len(out_of_domain),
        },
        "selected_case_projection": {
            "dh": 1,
            "dk": 0,
            "pattern": "HKKH",
            "cases": case_projection["selected_cases"],
            "used_categories": case_projection["selected_used_categories"],
            "slot_fibre_occurrences": projected_slot_occurrences,
        },
        "containment": {
            "expected_projection_rows": raw_members,
            "category_keyed_unique_enriched_signatures":
                len(category_keyed_signatures),
            "unique_59_byte_rows_without_category": len(raw_signatures),
            "missing_rows": missing_rows,
            "mismatched_rows": mismatched_rows,
            "remaining_within_fibre_enriched_collisions":
                remaining_enriched_collisions,
            "per_fibre_signature_sha256":
                per_fibre_signature_digest.hexdigest(),
        },
        "result": (
            "No in-scope lost field: omission data derived from raw chains is "
            "retained before the forest consumer. The 2,038 out-of-domain "
            "fibres and global forward simulation remain open."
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
