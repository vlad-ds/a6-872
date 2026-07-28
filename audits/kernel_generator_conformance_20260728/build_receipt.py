#!/usr/bin/env python3
"""Build the deterministic kernel-generator conformance receipt."""
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path

import independent_kernel_enumerator as independent
import production_adapter

HERE = Path(__file__).resolve().parent
ORIGINAL_10 = (0, 1, 2, 3, 4, 5, 24, 33, 40, 42)
WIDENED_12 = (0, 24, 33, 40, 42, 48, 57, 64, 66, 72, 81, 88)
FOUR_LOOP_8 = (0, 24, 33, 40, 42, 48, 57, 64)


def file_sha(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def span_sha(path: Path, first: int, last: int) -> str:
    lines = path.read_bytes().splitlines(keepends=True)
    return sha256(b"".join(lines[first - 1:last])).hexdigest()


def design_sha(payload: dict) -> str:
    return sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def run_case(name: str, config: dict) -> dict:
    oracle = independent.enumerate_oracle(
        config["loop_universe"],
        config["target_loops"],
        max_deficiency=config.get("max_deficiency", 4),
        required_loop_ids=config.get("required_loop_ids", ()),
        required_incidences=config.get("required_incidences", ()),
        forbidden_class_ids=config.get("forbidden_class_ids", ()),
        forbidden_loop_ids=config.get("forbidden_loop_ids", ()),
        broken_control_root=config.get("broken_control_root"),
    )
    rows = []
    total_diff = 0
    total_independent_only = 0
    total_production_only = 0
    beta_bound = 4 * config["target_loops"]
    delta_bound = config.get("max_deficiency", 4) * config["target_loops"]
    for beta in range(beta_bound + 1):
        for delta in range(delta_bound + 1):
            want = oracle["strata"].get((beta, delta), set())
            got = production_adapter.enumerate_stratum(
                loop_universe=config["loop_universe"],
                target_loops=config["target_loops"],
                beta=beta,
                delta=delta,
                max_deficiency=config.get("max_deficiency", 4),
                required_loop_ids=config.get("required_loop_ids", ()),
                required_incidences=config.get("required_incidences", ()),
                forbidden_class_ids=config.get("forbidden_class_ids", ()),
                forbidden_loop_ids=config.get("forbidden_loop_ids", ()),
                canonical_root=config.get("canonical_root", True),
                fixed_root_loop=config.get("fixed_root_loop"),
            )
            independent_only = want - got
            production_only = got - want
            diff = independent_only | production_only
            total_diff += len(diff)
            total_independent_only += len(independent_only)
            total_production_only += len(production_only)
            row = {
                "beta": beta,
                "delta": delta,
                "independent_count": len(want),
                "production_count": len(got),
                "independent_digest": independent.masks_digest(want),
                "production_digest": independent.masks_digest(got),
                "independent_only_count": len(independent_only),
                "production_only_count": len(production_only),
                "symmetric_difference_count": len(diff),
            }
            if config.get("broken_control_root") is not None and beta > 0:
                broken = oracle["broken_reachable"].get((beta, delta), set())
                missed = want - broken
                row["broken_r_ge_2_reachable_count"] = len(broken)
                row["broken_r_ge_2_missed_count"] = len(missed)
                row["broken_r_ge_2_missed_digest"] = (
                    independent.masks_digest(missed)
                )
            rows.append(row)
    return {
        "name": name,
        "config": {
            key: list(value) if isinstance(value, tuple) else value
            for key, value in config.items()
        },
        "queried_grid": {
            "beta_inclusive": [0, beta_bound],
            "delta_inclusive": [0, delta_bound],
            "includes_zero_count_strata": True,
        },
        "negative_control": (
            {
                "rule": "reject every non-root addition with r < 2 when final beta > 0",
                "fixed_root_loop": config["broken_control_root"],
            }
            if config.get("broken_control_root") is not None
            else None
        ),
        "work_assignments": oracle["work_assignments"],
        "accepted_assignments": oracle["accepted_assignments"],
        "strata": rows,
        "strata_count": len(rows),
        "total_independent_only_count": total_independent_only,
        "total_production_only_count": total_production_only,
        "total_symmetric_difference_count": total_diff,
        "broken_r_ge_2_total_missed": sum(
            row.get("broken_r_ge_2_missed_count", 0) for row in rows
        ),
    }


def build() -> dict:
    snapshot = HERE / "production_snapshot"
    generator = snapshot / "general_kernel_generator.py"
    base = snapshot / "six_clean_tie_certificates.py"
    independent_design = independent.design()
    production_design = production_adapter.design_payload()
    independent_projection = {
        "loop_classes": independent_design["loop_classes"],
        "flag_pairs": independent_design["flag_pairs"],
    }
    if independent_projection != production_design:
        raise AssertionError("independent and production incidence designs differ")
    cases = [
        run_case(
            "original_review_10_loop_three_loop_regression",
            {
                "loop_universe": ORIGINAL_10,
                "target_loops": 3,
                "canonical_root": True,
            },
        ),
        run_case(
            "widened_12_loop_three_loop_production_configuration",
            {
                "loop_universe": WIDENED_12,
                "target_loops": 3,
                "required_loop_ids": (0, 24),
                "required_incidences": ((0, 0), (0, 24)),
                "forbidden_class_ids": (90,),
                "forbidden_loop_ids": (88,),
                "canonical_root": False,
                "fixed_root_loop": 0,
                "broken_control_root": 0,
            },
        ),
        run_case(
            "eight_loop_four_loop_deficiency_at_most_one_spot",
            {
                "loop_universe": FOUR_LOOP_8,
                "target_loops": 4,
                "max_deficiency": 1,
                "canonical_root": True,
            },
        ),
    ]
    if any(case["total_symmetric_difference_count"] for case in cases):
        raise AssertionError("production/independent mismatch")
    widened = cases[1]
    if widened["broken_r_ge_2_total_missed"] <= 0:
        raise AssertionError("negative control did not detect under-generation")
    return {
        "schema": "kernel-generator-conformance-receipt-v1",
        "date": "2026-07-28",
        "verdict": "PASS",
        "source_audit": {
            "production_generator": {
                "path": "production_snapshot/general_kernel_generator.py",
                "sha256": file_sha(generator),
                "r_ge_1_update_lines": [268, 276],
                "r_ge_1_update_span_sha256": span_sha(generator, 268, 276),
                "frozen_state_fields_lines": [105, 112],
                "frozen_state_fields_span_sha256": span_sha(generator, 105, 112),
                "state_set_lines": [215, 221],
                "state_set_span_sha256": span_sha(generator, 215, 221),
            },
            "production_base": {
                "path": "production_snapshot/six_clean_tie_certificates.py",
                "sha256": file_sha(base),
            },
            "consumer_cache_key": {
                "campaign_path": "solb/solb5_l3_residual_engine.py",
                "whole_file_sha256": "03ccde208322f466239365713edd544dccf918181bbfd65739196ffce6c1dcd8",
                "lines": [173, 182],
                "span_sha256": "41d1a936bc1ae6f7b698908be0da22346873c56cd5ff3d45270de3d024c34049",
                "fields": [
                    "d_a",
                    "class_mask",
                    "loop_mask",
                    "required_incidences",
                    "required_loops",
                    "full_loops",
                    "max_loops",
                ],
            },
        },
        "design": {
            "classes": 120,
            "loops": 144,
            "flags": 720,
            "independent_full_design_sha256": independent_design["sha256"],
            "independent_projection_sha256": design_sha(
                independent_projection
            ),
            "production_projection_sha256": design_sha(production_design),
            "projection_equal": True,
        },
        "cases": cases,
        "totals": {
            "work_assignments": sum(x["work_assignments"] for x in cases),
            "accepted_assignments": sum(
                x["accepted_assignments"] for x in cases
            ),
            "strata": sum(x["strata_count"] for x in cases),
            "independent_only_count": sum(
                x["total_independent_only_count"] for x in cases
            ),
            "production_only_count": sum(
                x["total_production_only_count"] for x in cases
            ),
            "symmetric_difference_count": 0,
            "broken_r_ge_2_total_missed": widened[
                "broken_r_ge_2_total_missed"
            ],
        },
    }


def canonical_bytes(value: dict) -> bytes:
    return (
        json.dumps(value, indent=2, sort_keys=True).encode() + b"\n"
    )


if __name__ == "__main__":
    print(canonical_bytes(build()).decode(), end="")
