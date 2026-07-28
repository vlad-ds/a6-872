#!/usr/bin/env python3
"""Independent structural audit of the landed final-cell release.

This does not trust ``verify_release.py``.  It parses the ZIP, binary
catalogues, checksum manifest, and both shard ledgers directly.  It also
checks semantic invariants of every physical-port record and guards against
the empty-loader / incomplete-range failure mode seen in earlier releases.
"""

from __future__ import annotations

import csv
import hashlib
import io
import itertools
import json
import pathlib
import re
import stat
import struct
import zipfile
from collections import defaultdict


ROOT = pathlib.Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "incoming" / "releases" / "l3_s3_final_release.zip"
PREFIX = "l3_s3_final_release/"
EXPECTED_ARCHIVE_SHA256 = (
    "cd6123aec6c97bbe4734c6fbecdbd749e7c0d5c35836ea1731d35dea5c8a551d"
)
EXPECTED_COUNTS = {
    "T2": [135, 224, 242, 212, 155],
    "U2": [3640, 6202, 6842, 6130, 4732],
    "L4": [85500, 148376, 167494, 153688, 122372],
}
LOOPS = {"T2": 2, "U2": 3, "L4": 4}
LAYOUTS = [1164, 585, 240, 75, 18]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def rotations(value: tuple[int, ...]):
    for offset in range(len(value)):
        yield value[offset:] + value[:offset]


PERMS = tuple(itertools.permutations(range(1, 7)))
CLASS_KEYS = tuple(sorted({min(rotations(p)) for p in PERMS}))
LOOP_KEYS = tuple(
    sorted({(p[-1], min(rotations(p[:-1]))) for p in PERMS})
)
CLASS_ID = {value: index for index, value in enumerate(CLASS_KEYS)}
LOOP_ID = {value: index for index, value in enumerate(LOOP_KEYS)}
CLASS_OF = tuple(CLASS_ID[min(rotations(p))] for p in PERMS)
LOOP_OF = tuple(
    LOOP_ID[(p[-1], min(rotations(p[:-1])))] for p in PERMS
)


def read_member(archive: zipfile.ZipFile, relative: str) -> bytes:
    return archive.read(PREFIX + relative)


def parse_catalogue(
    data: bytes, kind: str, deficiency: int
) -> dict[str, object]:
    assert len(data) >= 8
    count, paths = struct.unpack_from("<II", data, 0)
    assert paths == 2
    assert count == EXPECTED_COUNTS[kind][deficiency]
    assert count > 0
    assert len(data) == 8 + 48 * count
    loops = LOOPS[kind]
    expected_classes = 4 * loops + 1 - deficiency
    seen: set[bytes] = set()
    for index in range(count):
        raw = data[8 + 48 * index : 8 + 48 * (index + 1)]
        p0, p1, p2, p3, cm0, cm1, lm0, lm1, lm2 = struct.unpack(
            "<4H5Q", raw
        )
        assert p0 == 0
        assert max(p0, p1, p2, p3) < 720
        assert cm1 >> 56 == 0
        assert lm2 >> 16 == 0
        class_mask = cm0 | (cm1 << 64)
        loop_mask = lm0 | (lm1 << 64) | (lm2 << 128)
        assert class_mask.bit_count() == expected_classes
        assert loop_mask.bit_count() == loops
        for port in (p0, p2):
            assert class_mask >> CLASS_OF[port] & 1
            assert loop_mask >> LOOP_OF[port] & 1
        assert raw not in seen
        seen.add(raw)
    return {
        "records": count,
        "unique": len(seen),
        "classes_per_record": expected_classes,
        "loops_per_record": loops,
    }


def parse_csv(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


def aggregate_search_rows(
    rows: list[dict[str, str]],
    *,
    require_receipt_hash: bool,
) -> tuple[list[dict[str, int | str]], int]:
    grouped: dict[tuple[str, int], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        kind = row["kind"]
        deficiency = int(row["deficiency"])
        assert kind in EXPECTED_COUNTS
        assert deficiency in range(5)
        grouped[(kind, deficiency)].append(row)
        if require_receipt_hash:
            line = (
                f"{kind} d={deficiency} lo={row['lo']} hi={row['hi']} "
                f"res={row['residuals']} cfg={row['configurations']} "
                f"pairs={row['side_pairs']}\n"
            )
            assert sha256_bytes(line.encode()) == row["receipt_sha256"]

    expected_keys = {
        (kind, deficiency)
        for kind in ("T2", "U2", "L4")
        for deficiency in range(5)
    }
    assert set(grouped) == expected_keys
    aggregates: list[dict[str, int | str]] = []
    load_bearing = 0
    for kind in ("T2", "U2", "L4"):
        for deficiency in range(5):
            branch = sorted(
                grouped[(kind, deficiency)], key=lambda row: int(row["lo"])
            )
            cursor = 0
            configurations = 0
            side_pairs = 0
            for row in branch:
                lo = int(row["lo"])
                hi = int(row["hi"])
                residuals = int(row["residuals"])
                assert lo == cursor
                assert hi > lo
                assert residuals == 0
                cursor = hi
                configurations += int(row["configurations"])
                side_pairs += int(row["side_pairs"])
                load_bearing += int(row["side_pairs"]) > 0
            records = EXPECTED_COUNTS[kind][deficiency]
            assert cursor == records
            assert configurations == records * LAYOUTS[deficiency]
            aggregates.append(
                {
                    "kind": kind,
                    "deficiency": deficiency,
                    "records": records,
                    "configurations": configurations,
                    "side_pairs": side_pairs,
                    "residuals": 0,
                }
            )
    return aggregates, load_bearing


def main() -> None:
    assert sha256_file(ARCHIVE) == EXPECTED_ARCHIVE_SHA256
    with zipfile.ZipFile(ARCHIVE) as archive:
        infos = archive.infolist()
        names = [info.filename for info in infos]
        assert len(names) == len(set(names))
        for info in infos:
            path = pathlib.PurePosixPath(info.filename)
            assert not path.is_absolute()
            assert ".." not in path.parts
            mode = info.external_attr >> 16
            assert not stat.S_ISLNK(mode)

        checksums = read_member(archive, "CHECKSUMS.sha256").decode()
        checksum_entries = 0
        for line in checksums.splitlines():
            digest, relative = line.split(maxsplit=1)
            relative = relative.removeprefix("./")
            assert sha256_bytes(read_member(archive, relative)) == digest
            checksum_entries += 1
        assert checksum_entries == 422

        expected = json.loads(read_member(archive, "expected_output.json"))
        assert expected["cell"] == {
            "B": 25,
            "Delta": 12,
            "beta": 0,
            "e": 1,
            "j": 1,
            "kappa": 24,
            "l": 3,
            "s": 3,
            "v": 27,
            "x": 0,
        }
        assert expected["layout_counts_by_anomaly_deficiency"] == LAYOUTS
        branches = {
            (branch["kind"], branch["deficiency"]): branch
            for branch in expected["branches"]
        }
        assert len(branches) == 15
        assert set(branches) == {
            (kind, deficiency)
            for kind in ("T2", "U2", "L4")
            for deficiency in range(5)
        }

        catalogues: dict[str, list[dict[str, object]]] = defaultdict(list)
        for kind in ("T2", "U2", "L4"):
            for deficiency in range(5):
                result = parse_catalogue(
                    read_member(archive, f"data/{kind}_d{deficiency}.bin"),
                    kind,
                    deficiency,
                )
                catalogues[kind].append(result)

        original_rows = parse_csv(
            read_member(archive, "receipts/search_shards.csv")
        )
        replay_rows = parse_csv(
            read_member(
                archive, "receipts/independent_replay/search_shards.csv"
            )
        )
        original_aggregates, load_bearing = aggregate_search_rows(
            original_rows, require_receipt_hash=True
        )
        replay_aggregates, _ = aggregate_search_rows(
            replay_rows, require_receipt_hash=False
        )
        assert original_aggregates == replay_aggregates
        assert len(original_rows) == 1658
        assert len(replay_rows) == 1419
        assert load_bearing == 154
        assert sum(
            int(row["side_pairs"]) for row in original_rows
        ) == 2795

        source = read_member(archive, "src/l3_s3_probe.cpp").decode()
        assert "#include <bits/stdc++.h>" in source
        assert len(re.findall(r"weightp\([^)]*\)\s*==\s*3", source)) >= 2
        assert not re.search(r"weightp\([^)]*\)\s*==\s*4", source)
        assert 'bool exact=pre=="L4"' in source

        totals = {
            "catalogue_records": sum(
                count for values in EXPECTED_COUNTS.values() for count in values
            ),
            "configurations": sum(
                int(branch["configurations"]) for branch in branches.values()
            ),
            "side_pairs": sum(
                int(branch["side_pairs"]) for branch in branches.values()
            ),
            "residuals": sum(
                int(branch["residuals"]) for branch in branches.values()
            ),
        }
        assert totals == {
            "catalogue_records": 705944,
            "configurations": 250666902,
            "side_pairs": 2795,
            "residuals": 0,
        }

        output = {
            "schema": "redteam-l3-s3-final-release-audit-v1",
            "passed": True,
            "archive": {
                "path": str(ARCHIVE),
                "sha256": EXPECTED_ARCHIVE_SHA256,
                "members": len(infos),
                "files": sum(not info.is_dir() for info in infos),
                "checksum_entries": checksum_entries,
                "safe_names": True,
                "no_duplicates": True,
                "no_symlinks": True,
            },
            "envelope": {
                "loop_counts": [2, 3, 4],
                "deficiencies": [0, 1, 2, 3, 4],
                "branches": 15,
            },
            "catalogues": catalogues,
            "search_ledgers": {
                "original_rows": len(original_rows),
                "independent_replay_rows": len(replay_rows),
                "contiguous_full_coverage": True,
                "load_bearing_rows": load_bearing,
                "side_pairs": 2795,
                "residuals": 0,
            },
            "totals": totals,
            "source_guards": {
                "exact_weight3_joins": True,
                "no_weight4_join": True,
                "exact_complement_only_when_no_hidden_surplus": True,
                "macos_portability_defect_bits_stdcpp": True,
            },
        }
        print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
