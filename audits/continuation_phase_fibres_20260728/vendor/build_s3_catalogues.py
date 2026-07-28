#!/usr/bin/env python3
"""Conservatively reconstruct the catalogues omitted from the S3 release.

The script treats the release's two mathematical source modules as the
definition of the clean-chain universe.  It writes only to an explicitly
provided disposable output directory.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import struct
import sys
import time


M_S3 = (4, 4, 7, 7, 10, 10, 11, 13)
EXPECTED_PAIR_COUNTS = {
    (0, 0): 103605,
    (0, 1): 29640,
    (0, 2): 5415,
    (0, 3): 1603,
    (0, 4): 69,
    (0, 5): 3,
    (1, 0): 29640,
    (1, 1): 5415,
    (1, 2): 615,
    (1, 3): 69,
    (1, 4): 3,
    (2, 0): 5415,
    (2, 1): 615,
    (2, 3): 3,
    (3, 0): 1931,
    (3, 1): 102,
    (3, 2): 6,
    (4, 0): 102,
    (4, 1): 6,
    (5, 0): 6,
}
SHARED_PAIRS = (
    (1, 1),
    (1, 2),
    (2, 1),
    (1, 3),
    (3, 1),
    (1, 4),
    (4, 1),
    (2, 3),
    (3, 2),
)
AXIS_PAIRS = (
    (0, 1),
    (1, 0),
    (0, 2),
    (2, 0),
    (0, 3),
    (3, 0),
    (0, 4),
    (4, 0),
    (0, 5),
    (5, 0),
)
EXPECTED_HARDCODED_CATEGORIES = {
    12: ((0, 4), "u"),
    51: ((2, 7), "u"),
    85: ((4, 10), "u"),
}
MASK64 = (1 << 64) - 1


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def key_json(key):
    (b, length), mode = key
    return {"B": b, "L": length, "mode": mode}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    source_dir = args.source_dir.resolve()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    if any(output_dir.iterdir()):
        raise SystemExit(f"refusing nonempty output directory: {output_dir}")

    required_sources = (
        source_dir / "five_hole_j1_obstruction.py",
        source_dir / "s7_j2_geometry.py",
    )
    for path in required_sources:
        if not path.is_file():
            raise SystemExit(f"missing source: {path}")

    fh = load_module("s3_replay_fh", required_sources[0])
    # s7_j2_geometry imports a module named fh by design.
    sys.modules["fh"] = fh
    g = load_module("s3_replay_geometry", required_sources[1])
    g.M = M_S3
    g.specs.cache_clear()
    g.layouts.cache_clear()

    pairs = []
    all_rows = {}
    for dh in range(8):
        for dk in range(8 - dh):
            rows = g.viable(dh, dk, Dtot=7, N=21)
            if rows:
                pairs.append((dh, dk))
                all_rows[(dh, dk)] = rows
    pair_counts = {
        pair: sum(len(row[-1]) for row in all_rows[pair]) for pair in pairs
    }
    if pair_counts != EXPECTED_PAIR_COUNTS:
        raise AssertionError((pair_counts, EXPECTED_PAIR_COUNTS))

    hkkh_counts = {
        pair: sum(
            len(row[-1])
            for row in all_rows[pair]
            if "".join(row[0]) == "HKKH"
        )
        for pair in pairs
    }

    def keys_for(row_groups):
        return sorted(
            {
                item
                for rows in row_groups
                for _pat, _counts, _tokens, modes, layouts in rows
                for layout in layouts
                for item in zip(layout, modes)
            },
            key=lambda x: (x[0][0], x[0][1], x[1]),
        )

    # The filenames encode separate producer domains.  s7_all is the
    # full/full table only; s3_all_fd is the non-shared axis table.  Treating
    # them as aliases shifts category 85 and fails the archived d=3 receipt.
    fullfull_keys = keys_for((all_rows[(0, 0)],))
    fullfull_cat_id = {key: idx for idx, key in enumerate(fullfull_keys)}
    axis_keys = keys_for(all_rows[pair] for pair in AXIS_PAIRS)
    axis_key_set = set(axis_keys)
    axis_cat_id = {key: idx for idx, key in enumerate(axis_keys)}
    actual_hardcoded = {
        idx: axis_keys[idx] for idx in EXPECTED_HARDCODED_CATEGORIES
    }
    if actual_hardcoded != EXPECTED_HARDCODED_CATEGORIES:
        raise AssertionError((actual_hardcoded, EXPECTED_HARDCODED_CATEGORIES))

    shared_rows = {
        pair: [
            row
            for row in all_rows[pair]
            if row[1] == (1, 1, 1, 1, 1)
        ]
        for pair in SHARED_PAIRS
    }
    shared_keys = keys_for(shared_rows.values())
    shared_key_set = set(shared_keys)
    shared_cat_id = {key: idx for idx, key in enumerate(shared_keys)}
    fullfull_key_set = set(fullfull_keys)
    union_keys = sorted(
        fullfull_key_set | axis_key_set | shared_key_set,
        key=lambda x: (x[0][0], x[0][1], x[1]),
    )

    incidence_pos = {
        (loop, cls): loop * 5 + offset
        for loop, classes in enumerate(fh.LOOP_CLASSES)
        for offset, cls in enumerate(classes)
    }

    def omissions(record):
        out = []
        for macro_idx in record["chain"]:
            macro = fh.MACROS[macro_idx]
            loop = macro["loop"]
            selected = macro["mask"]
            for cls in fh.LOOP_CLASSES[loop]:
                if not (selected >> cls) & 1:
                    out.append(incidence_pos[(loop, cls)])
        expected = sum(fh.MACROS[idx]["q"] for idx in record["chain"])
        if len(out) != expected:
            raise AssertionError((len(out), expected))
        out.sort()
        if len(out) > 7 or any(not 0 <= item < 720 for item in out):
            raise AssertionError(out)
        return out

    axis_base_path = output_dir / "s3_all_fd_records.bin"
    axis_enriched_path = output_dir / "s3_all_fd_enriched_records.bin"
    fullfull_base_path = output_dir / "s7_all_records.bin"
    shared_enriched_path = output_dir / "s3_enriched_records.bin"
    record_counts = {}
    started = time.time()
    with (
        axis_base_path.open("wb") as axis_base_file,
        axis_enriched_path.open("wb") as axis_enriched_file,
        fullfull_base_path.open("wb") as fullfull_base_file,
        shared_enriched_path.open("wb") as shared_enriched_file,
    ):
        axis_base_file.write(struct.pack("<I", len(axis_keys)))
        axis_enriched_file.write(struct.pack("<I", len(axis_keys)))
        fullfull_base_file.write(struct.pack("<I", len(fullfull_keys)))
        shared_enriched_file.write(struct.pack("<I", len(shared_keys)))

        for index, key in enumerate(union_keys):
            (b, length), mode = key
            records = fh.all_records((b, length), mode)
            record_counts[key] = len(records)
            header = struct.pack("<iiiI", b, length, ord(mode), len(records))
            if key in axis_key_set:
                axis_base_file.write(header)
                axis_enriched_file.write(header)
            if key in fullfull_key_set:
                fullfull_base_file.write(header)
            if key in shared_key_set:
                shared_enriched_file.write(header)

            for record in records:
                class_mask = record["union"]
                loop_mask = record["loopset"]
                common = (
                    fh.PID[record["start"]],
                    fh.PID[record["exit"]],
                    class_mask & MASK64,
                    (class_mask >> 64) & MASK64,
                    loop_mask & MASK64,
                    (loop_mask >> 64) & MASK64,
                    (loop_mask >> 128) & MASK64,
                )
                base_record = struct.pack("<HHQQQQQ", *common)
                if key in axis_key_set:
                    axis_base_file.write(base_record)
                if key in fullfull_key_set:
                    fullfull_base_file.write(base_record)
                omitted = omissions(record)
                enriched = struct.pack(
                    "<HHQQQQQB7H",
                    *common,
                    len(omitted),
                    *(omitted + [65535] * (7 - len(omitted))),
                )
                if key in axis_key_set:
                    axis_enriched_file.write(enriched)
                if key in shared_key_set:
                    shared_enriched_file.write(enriched)

            # all_records is lru-cached; retain only one potentially large
            # category at a time.
            fh.all_records.cache_clear()
            elapsed = time.time() - started
            print(
                f"category {index + 1}/{len(union_keys)} {key} "
                f"records={record_counts[key]} elapsed={elapsed:.3f}",
                flush=True,
            )

    def build_case_table(selected_pairs, keys, category_ids, path):
        lines = [f"{len(keys)} PLACEHOLDER"]
        for idx, ((b, length), mode) in enumerate(keys):
            lines.append(f"CAT {idx} {b} {length} {mode}")
        case_count = 0
        counts_by_pair = {}
        for pair in selected_pairs:
            dh, dk = pair
            local_count = 0
            for pat, counts, _tokens, modes, layouts in all_rows[pair]:
                for layout in layouts:
                    regions = []
                    cursor = 0
                    for position, present in enumerate(counts):
                        if not present:
                            regions.append(((), 0, 0, 3))
                        else:
                            key = (layout[cursor], modes[cursor])
                            cursor += 1
                            regions.append(
                                (
                                    (category_ids[key],),
                                    3 if position > 0 else 0,
                                    3 if position < 4 else 0,
                                    0,
                                )
                            )
                    if cursor != len(layout):
                        raise AssertionError((cursor, len(layout)))
                    fields = [f"CASE {dh} {dk} {''.join(pat)}"]
                    for ids, left_weight, right_weight, direct in regions:
                        fields.append(str(len(ids)))
                        fields.extend(map(str, ids))
                        fields.extend(
                            map(str, (left_weight, right_weight, direct))
                        )
                    lines.append(" ".join(fields))
                    case_count += 1
                    local_count += 1
            counts_by_pair[pair] = local_count
        lines[0] = f"{len(keys)} {case_count}"
        path.write_text("\n".join(lines) + "\n")
        return case_count, counts_by_pair

    axis_cases_path = output_dir / "s3_all_fd_cases.txt"
    axis_case_count, axis_case_counts = build_case_table(
        AXIS_PAIRS, axis_keys, axis_cat_id, axis_cases_path
    )
    fullfull_cases_path = output_dir / "s7_all_cases.txt"
    fullfull_case_count, fullfull_case_counts = build_case_table(
        ((0, 0),), fullfull_keys, fullfull_cat_id, fullfull_cases_path
    )

    shared_lines = [f"{len(shared_keys)} PLACEHOLDER"]
    for idx, ((b, length), mode) in enumerate(shared_keys):
        shared_lines.append(f"CAT {idx} {b} {length} {mode}")
    shared_case_count = 0
    shared_counts = {}
    for pair in SHARED_PAIRS:
        dh, dk = pair
        count = 0
        for pat, counts, _tokens, modes, layouts in shared_rows[pair]:
            if counts != (1, 1, 1, 1, 1):
                raise AssertionError(counts)
            for layout in layouts:
                ids = [shared_cat_id[item] for item in zip(layout, modes)]
                if len(ids) != 5 or any(not 0 <= idx < len(shared_keys) for idx in ids):
                    raise AssertionError(ids)
                shared_lines.append(
                    f"CASE {dh} {dk} {''.join(pat)} " + " ".join(map(str, ids))
                )
                shared_case_count += 1
                count += 1
        shared_counts[pair] = count
    shared_lines[0] = f"{len(shared_keys)} {shared_case_count}"
    shared_cases_path = output_dir / "s3_enriched_cases.txt"
    shared_cases_path.write_text("\n".join(shared_lines) + "\n")

    empty_lines = []
    empty_position_counts = [0] * 5
    empty_pattern_counts = {}
    for pat, counts, _tokens, modes, layouts in all_rows[(1, 1)]:
        if counts == (1, 1, 1, 1, 1):
            continue
        if sum(counts) != 4:
            raise AssertionError(counts)
        for layout in layouts:
            ids = []
            cursor = 0
            for position, present in enumerate(counts):
                if present:
                    key = (layout[cursor], modes[cursor])
                    cursor += 1
                    ids.append(shared_cat_id[key])
                else:
                    ids.append(-1)
                    empty_position_counts[position] += 1
            pattern = "".join(pat)
            empty_pattern_counts[pattern] = empty_pattern_counts.get(pattern, 0) + 1
            empty_lines.append(
                f"CASE {pattern} "
                + " ".join(map(str, counts))
                + " "
                + " ".join(map(str, ids))
            )
    empty_cases_path = output_dir / "s3_empty_cases.txt"
    empty_cases_path.write_text(
        str(len(empty_lines)) + "\n" + "\n".join(empty_lines) + "\n"
    )

    loop_path = output_dir / "loop_data.bin"
    with loop_path.open("wb") as handle:
        for perm in fh.PERMS:
            handle.write(
                struct.pack(
                    "<HH",
                    fh.LID[fh.gen_loop(perm)],
                    fh.CID[fh.rot_class(perm)],
                )
            )
        for loop in range(144):
            mask = fh.LOOP_MASK[loop]
            handle.write(struct.pack("<QQ", mask & MASK64, (mask >> 64) & MASK64))

    generated = (
        axis_base_path,
        axis_enriched_path,
        fullfull_base_path,
        shared_enriched_path,
        axis_cases_path,
        fullfull_cases_path,
        shared_cases_path,
        empty_cases_path,
        loop_path,
    )
    manifest = {
        "builder": "independent conservative reconstruction",
        "source_dir": str(source_dir),
        "source_hashes": {
            path.name: sha256(path) for path in required_sources
        },
        "M": list(M_S3),
        "pairs_in_order": [list(pair) for pair in pairs],
        "pair_counts": {
            f"{dh},{dk}": pair_counts[(dh, dk)] for dh, dk in pairs
        },
        "hkkh_case_counts": {
            f"{dh},{dk}": hkkh_counts[(dh, dk)] for dh, dk in pairs
        },
        "axis_pairs_in_order": [list(pair) for pair in AXIS_PAIRS],
        "axis_categories": [key_json(key) for key in axis_keys],
        "axis_category_count": len(axis_keys),
        "axis_case_count": axis_case_count,
        "axis_pair_case_counts": {
            f"{dh},{dk}": axis_case_counts[(dh, dk)]
            for dh, dk in AXIS_PAIRS
        },
        "fullfull_categories": [key_json(key) for key in fullfull_keys],
        "fullfull_category_count": len(fullfull_keys),
        "fullfull_case_count": fullfull_case_count,
        "fullfull_pair_case_counts": {
            f"{dh},{dk}": fullfull_case_counts[(dh, dk)]
            for dh, dk in ((0, 0),)
        },
        "hardcoded_category_contract": {
            str(idx): key_json(key)
            for idx, key in actual_hardcoded.items()
        },
        "record_counts": {
            f"{key[0][0]},{key[0][1]},{key[1]}": record_counts[key]
            for key in union_keys
        },
        "record_count_total": sum(record_counts.values()),
        "shared_pairs_in_order": [list(pair) for pair in SHARED_PAIRS],
        "shared_pair_case_counts": {
            f"{dh},{dk}": shared_counts[(dh, dk)] for dh, dk in SHARED_PAIRS
        },
        "shared_category_count": len(shared_keys),
        "shared_categories": [key_json(key) for key in shared_keys],
        "shared_case_count": shared_case_count,
        "empty_11_case_count": len(empty_lines),
        "empty_11_pattern_counts": empty_pattern_counts,
        "empty_11_position_counts": empty_position_counts,
        "files": {
            path.name: {
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
            }
            for path in generated
        },
        "elapsed_seconds": time.time() - started,
    }
    manifest_path = output_dir / "catalogue_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(json.dumps(manifest, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
