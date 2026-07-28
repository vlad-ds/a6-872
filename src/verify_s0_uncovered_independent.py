#!/usr/bin/env python3
"""Verify the independent s=0 receipt bundle; optionally replay it."""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "runs/s0_uncovered_independent/manifest.json"


def digest(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical_json_digest(obj) -> str:
    blob = json.dumps(
        obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True
    ).encode("ascii")
    return hashlib.sha256(blob).hexdigest()


def run(argv: list[str], *, cwd: pathlib.Path = ROOT) -> None:
    subprocess.run(argv, cwd=cwd, check=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", type=pathlib.Path, default=DEFAULT_MANIFEST)
    ap.add_argument("--replay", action="store_true")
    args = ap.parse_args()

    manifest = json.loads(args.manifest.read_text())
    assert manifest["schema"] == "s0-uncovered-independent-manifest-v1"
    assert manifest["complete"] is True
    assert manifest["stopped_reason"] is None

    for group in ("artifacts", "inputs"):
        for name, rec in manifest[group].items():
            path = ROOT / rec["path"]
            assert path.is_file(), (name, path)
            assert path.stat().st_size == rec["bytes"], (name, "bytes")
            assert digest(path) == rec["sha256"], (name, "sha256")

    bundle = ROOT / "runs/s0_uncovered_independent"
    assert (bundle / "n5.json").read_bytes() == (bundle / "n5.replay.json").read_bytes()
    assert (bundle / "n6.json").read_bytes() == (bundle / "n6.replay.json").read_bytes()
    assert (bundle / "audit.json").read_bytes() == (bundle / "audit.replay.json").read_bytes()

    n5 = json.loads((bundle / "n5.json").read_text())
    n6 = json.loads((bundle / "n6.json").read_text())
    audit = json.loads((bundle / "audit.json").read_text())
    assert n5["complete"] and n5["verdict"] == "calibration-pass"
    assert n5["n5_calibration"]["actual_normalized_solutions"] == 2
    assert n5["unpruned_calibration"]["agrees_with_pruned"]
    assert n6["complete"] and n6["verdict"] == "all-ten-zero-in-structural-relaxation"
    assert n6["cheapest_gate"]["passed"]
    assert n6["cheapest_gate"]["evaluated_before_other_cells"]
    assert n6["unpruned_calibration"]["agrees_with_pruned"]
    assert n6["support_packings"]["Q15_x1"]["candidate_pairs"] == 10_080
    assert n6["support_packings"]["Q15_x1"]["disjoint_pairs"] == 0
    assert n6["support_packings"]["Q10_x2"]["third_candidates"] == 648_000
    assert n6["support_packings"]["Q10_x2"]["disjoint_triples"] == 0
    coordinate_hashes = {
        "classes": "6f5c944a667b7817771b2fd38dd28794a37405c18ee6a92a9eca81df2b7d0cbf",
        "loops": "84a94d2e6ed37a4b9c59ab8c3fd3f95243a0abc52449ac47d8a95f345eb921d6",
        "direct_incidences": (
            "025b1cbf63f849560f60fc6456d18200045ef8ae499008a81ad3f544c347e4b2"
        ),
    }
    for name, expected in coordinate_hashes.items():
        actual = hashlib.sha256(
            n6["coordinate_tables"][name].encode("ascii")
        ).hexdigest()
        assert actual == expected, (name, "C++ coordinate table")
    for name in (
        "Q4_max", "Q7_max", "Q8_max", "Q11_max",
        "Q2_depth_ge_6", "Q4_depth_ge_9",
    ):
        catalogue = n6["catalogues"][name]
        enumeration = catalogue["enumeration"]
        assert enumeration["visited_prefixes"] > 0
        assert enumeration["compatible_children"] > 0
        assert enumeration["raw_routes"] >= catalogue["unique_supports"] > 0
    assert audit["complete"]
    assert audit["bookkeeping"]["Q_reconciliation"] == "PASS"
    assert audit["coordinates"]["cxx_tables_byte_identical"]
    assert audit["n5_gate"]["gate"] == "PASS"
    assert (
        audit["pre_existing_evidence"]["original"]["sol1_direct"]
        ["source_files_verified_at_freeze"]
    )
    assert audit["new_engine"]["target_zeroes"] == 10
    assert audit["new_engine"]["third_opinion_zeroes"] == 9
    assert not audit["conclusion"]["disagreement_with_existing_verdict"]
    cells = (
        audit["new_engine"]["target_cells"]
        + audit["new_engine"]["third_opinion_cells"]
    )
    assert len(cells) == 19
    for cell in cells:
        result = dict(cell["new_result"])
        expected = result.pop("receipt_sha256")
        result.pop("receipt_hash_serialization")
        actual = canonical_json_digest(
            {"tuple": cell["tuple"], "new_result": result}
        )
        assert actual == expected, (cell["tuple"], "receipt_sha256")

    if args.replay:
        with tempfile.TemporaryDirectory(prefix="s0-uncovered-replay-") as td:
            temp = pathlib.Path(td)
            exe = temp / "s0_uncovered_independent"
            n5_out = temp / "n5.json"
            n6_out = temp / "n6.json"
            audit_out = temp / "audit.json"
            run([
                "c++", "-O3", "-std=c++20", "-Wall", "-Wextra", "-pedantic",
                "-o", str(exe), "src/s0_uncovered_independent.cpp",
            ])
            run([str(exe), "5", str(n5_out)])
            run([str(exe), "6", str(n6_out)])
            assert n5_out.read_bytes() == (bundle / "n5.json").read_bytes()
            assert n6_out.read_bytes() == (bundle / "n6.json").read_bytes()
            # Once the freshly generated engine outputs are byte-identical, the
            # post-run audit is deterministic on the frozen relative paths.
            run([
                str(ROOT / ".venv/bin/python"),
                "src/s0_uncovered_audit.py",
                "--n5", "runs/s0_uncovered_independent/n5.json",
                "--n6", "runs/s0_uncovered_independent/n6.json",
                "--output", str(audit_out),
            ])
            assert audit_out.read_bytes() == (bundle / "audit.json").read_bytes()

    print(
        "PASS s0-uncovered-independent: checksums, deterministic pairs, "
        "19 per-cell digests, n5 gate, 10 target zeroes, "
        "9 third-opinion zeroes"
        + ("; clean replay complete" if args.replay else "")
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
