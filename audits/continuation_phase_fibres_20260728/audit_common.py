#!/usr/bin/env python3
"""Shared deterministic machinery for the Risk-D phase-fibre audits."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import struct
from typing import Any, Iterable
from zipfile import ZipFile


HERE = Path(__file__).resolve().parent
VENDOR = HERE / "vendor"
S1_ARCHIVE = VENDOR / "s1_j2_x0_complete_release.zip"
S1_PREFIX = "s1_j2_x0_complete_release/"

EXPECTED_FILE_SHA256 = {
    "vendor/s1_j2_x0_complete_release.zip":
        "d60e93782109240d2042b131ae368d285ee4f36ab666e9e616cc2a5db76cf564",
    "vendor/build_s3_catalogues.py":
        "8a9a50626c8d86831611304575135b745b48296b529bafbdbf7994f23be6d24b",
    "vendor/reverse_10_hkkh_emit.cpp":
        "2e862272c97783a3ae9827400a40378cd624fd6eb352e68b9f8ba80647fb24b9",
    "vendor/exact_forest_generic.cpp":
        "a16cd5d4ae5f09888715c7325e02060c296fd888b142217bb158e23572200f31",
    "vendor/forest_total1_rev.cpp":
        "4981aae1c8ee454ec27b2dea5c5882133c4e5408c2231b0ee12a66bb2bfe15ea",
    "vendor/PRODUCER_IDENTITIES.md":
        "d0a49d81b4cbc1ae3dec490a1845be8d9ca203d137432f1743ed6d51aca835d5",
    "vendor/historical_build_s4_one_data.py":
        "87c9ed9391bc35609c147eb309a2400b76eea02f813c3e99b024018faad24aea",
    "vendor/historical_one_colour_full_s5.cpp":
        "df3dab342f201000719c52e11efcfa7b0f057d35bf29a165c28b4e4a9e17efe8",
    "vendor/historical_s4_one_d0_cases.txt":
        "40aa17fdb4a4eadd1b335f199276cde7d31591c476a160409306590be5a7382f",
    "vendor/corrected_s4_one_d0_cases.txt":
        "89e857846377007464f10156f512387655c09851ac9ecfa9c33bbb9671a7ee99",
    "vendor/residual_projection.json":
        "774cc8df39902463d0e0731233f3db1208573f306c37d59457cd4dbfc4731811",
}

EXPECTED_MEMBER_SHA256 = {
    "five_hole_j1_obstruction.py":
        "19348c796e9904c42bb6858d88fd2dcdffc96dcddf9ae88acadbc850027ed616",
    "keys.txt":
        "156e954754c1f82e7520b1351d80b04b365fa0065bdcd8a1858c3ae9a150d9ba",
    "compact_records.bin":
        "e84ed7b16ac549f018c6359de7837c491c905265a867524193628a5bd9a8e599",
    "compact_two_all.cpp":
        "00dd578bd14f3d6181cf1f78299565b1dce197af405a8e2ff928aca3faae6256",
    "build_cases.py":
        "16407cf50c2129d2d316709da9c0cc6cb4440742fca488e61c0037ddf9e678e5",
    "build_component_kernels.cpp":
        "292a158012602e71e50578963efc050eb441242f3025a365294e80d49005c212",
    "two_cases.txt":
        "8f4ab4b04999b6fde1ca1c765d2d98b5c9a845a1a5f14042f961724a3e7fa674",
    "loop_data.bin":
        "0d14d52a8e97b614709fb3aad704774b727159abb5ee4e7f062b58d86874bbda",
    "run_matrix.py":
        "90cb4a90da295912a01554e4b7398266152456dc9e919ffdc634e3c8c595c2af",
}

KERNEL_MEMBERS = (
    "S2_d0.bin", "S2_d1.bin", "S2_d2.bin", "S2_d3.bin",
    "T2_d0.bin", "T2_d1.bin", "T2_d2.bin", "T2_d3.bin",
    "T2_d4.bin", "T2_d5.bin",
)

BASE_RECORD = struct.Struct("<HHQQQQQ")
ENRICHED_RECORD = struct.Struct("<HHQQQQQB7H")
KERNEL_RECORD = struct.Struct("<4H5Q")

EXPECTED_SEED = {
    "fibres": 2110,
    "raw_members": 5279,
    "categories": 112,
    "fibre_sizes": {"2": 1603, "3": 27, "4": 468, "10": 12},
    "modes": {"b": 700, "i": 700, "t": 700, "u": 10},
    "budgets": {
        "2": 4, "3": 27, "4": 70, "5": 178,
        "6": 322, "7": 660, "8": 333, "9": 516,
    },
    "distinct_q_sequences": {"2": 1603, "3": 27, "4": 468, "8": 12},
}


@dataclass(frozen=True)
class RawMember:
    raw_index: int
    chain: tuple[int, ...]
    trailing_phase: int


@dataclass(frozen=True)
class Fibre:
    category_id: int
    budget: int
    length: int
    mode: str
    packed: bytes
    members: tuple[RawMember, ...]

    @property
    def key(self) -> tuple[int, int, str]:
        return self.budget, self.length, self.mode

    @property
    def fibre_id(self) -> str:
        prefix = f"{self.budget},{self.length},{self.mode}:".encode()
        return sha256(prefix + self.packed).hexdigest()


def canonical_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, indent=2, sort_keys=True, separators=(",", ": "))
        + "\n"
    ).encode()


def digest_bytes(data: bytes) -> str:
    return sha256(data).hexdigest()


def digest_file(path: Path) -> str:
    with path.open("rb") as handle:
        h = sha256()
        for block in iter(lambda: handle.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def require_file_hash(relative: str) -> str:
    expected = EXPECTED_FILE_SHA256[relative]
    actual = digest_file(HERE / relative)
    if actual != expected:
        raise AssertionError(
            f"source/data hash drift for {relative}: {actual} != {expected}"
        )
    return actual


@lru_cache(maxsize=1)
def archive() -> ZipFile:
    require_file_hash("vendor/s1_j2_x0_complete_release.zip")
    return ZipFile(S1_ARCHIVE)


def member_bytes(name: str) -> bytes:
    data = archive().read(S1_PREFIX + name)
    expected = EXPECTED_MEMBER_SHA256.get(name)
    if expected is not None and digest_bytes(data) != expected:
        raise AssertionError(f"archive member hash drift: {name}")
    return data


def source_text(name: str) -> str:
    return member_bytes(name).decode("utf-8")


def require_snippets(text: str, label: str, snippets: Iterable[str]) -> None:
    for snippet in snippets:
        if snippet not in text:
            raise AssertionError(f"{label}: required source snippet absent: {snippet!r}")


@lru_cache(maxsize=1)
def producer_namespace() -> dict[str, Any]:
    source = member_bytes("five_hole_j1_obstruction.py")
    namespace: dict[str, Any] = {
        "__name__": "phase_fibre_frozen_s1_source",
        "__file__": (
            "vendor/s1_j2_x0_complete_release.zip!/"
            + S1_PREFIX
            + "five_hole_j1_obstruction.py"
        ),
    }
    exec(compile(source, namespace["__file__"], "exec"), namespace)
    for name in ("templ_mode", "endfull", "MACROS", "PID", "LOOP_CLASSES"):
        if name not in namespace:
            raise AssertionError(f"frozen producer API missing {name}")
    return namespace


@lru_cache(maxsize=1)
def category_keys() -> tuple[tuple[int, int, str], ...]:
    lines = member_bytes("keys.txt").decode().splitlines()
    expected = int(lines[0])
    keys: list[tuple[int, int, str]] = []
    for number, line in enumerate(lines[1:], 2):
        fields = line.split()
        if len(fields) != 4:
            raise AssertionError(f"keys.txt:{number}: malformed row")
        index, budget, length, mode = fields
        if int(index) != len(keys) or len(mode) != 1:
            raise AssertionError(f"keys.txt:{number}: noncanonical row")
        keys.append((int(budget), int(length), mode))
    if len(keys) != expected:
        raise AssertionError(f"keys.txt: {len(keys)} != {expected}")
    return tuple(keys)


def pack_chain(chain: tuple[int, ...]) -> bytes:
    ns = producer_namespace()
    macros = ns["MACROS"]
    pid = ns["PID"]
    class_mask = 0
    loop_mask = 0
    for macro_id in chain:
        macro = macros[macro_id]
        class_mask |= int(macro["mask"])
        loop_mask |= 1 << int(macro["loop"])
    return BASE_RECORD.pack(
        int(pid[macros[chain[0]]["start"]]),
        int(pid[macros[chain[-1]]["exit"]]),
        class_mask & ((1 << 64) - 1),
        (class_mask >> 64) & ((1 << 64) - 1),
        loop_mask & ((1 << 64) - 1),
        (loop_mask >> 64) & ((1 << 64) - 1),
        (loop_mask >> 128) & ((1 << 64) - 1),
    )


@lru_cache(maxsize=1)
def danger_fibres() -> tuple[Fibre, ...]:
    ns = producer_namespace()
    templ_mode = ns["templ_mode"]
    endfull = ns["endfull"]
    output: list[Fibre] = []
    for category_id, (budget, length, mode) in enumerate(category_keys()):
        groups: dict[bytes, list[RawMember]] = defaultdict(list)
        for raw_index, raw_chain in enumerate(
            templ_mode((budget, length), mode)
        ):
            chain = tuple(int(value) for value in raw_chain)
            groups[pack_chain(chain)].append(
                RawMember(
                    raw_index=raw_index,
                    chain=chain,
                    trailing_phase=int(endfull(chain, False)),
                )
            )
        for packed, members in sorted(groups.items()):
            if len(members) < 2:
                continue
            if len({member.trailing_phase for member in members}) < 2:
                continue
            output.append(
                Fibre(
                    category_id=category_id,
                    budget=budget,
                    length=length,
                    mode=mode,
                    packed=packed,
                    members=tuple(members),
                )
            )
    return tuple(output)


def seed_summary() -> dict[str, Any]:
    fibres = danger_fibres()
    ns = producer_namespace()
    macros = ns["MACROS"]
    summary: dict[str, Any] = {
        "fibres": len(fibres),
        "raw_members": sum(len(fibre.members) for fibre in fibres),
        "categories": len({fibre.category_id for fibre in fibres}),
        "fibre_sizes": dict(
            sorted(
                (str(key), value)
                for key, value in Counter(
                    len(fibre.members) for fibre in fibres
                ).items()
            )
        ),
        "modes": dict(sorted(Counter(fibre.mode for fibre in fibres).items())),
        "budgets": dict(
            sorted(
                (str(key), value)
                for key, value in Counter(
                    fibre.budget for fibre in fibres
                ).items()
            )
        ),
        "distinct_q_sequences": dict(
            sorted(
                (str(key), value)
                for key, value in Counter(
                    len(
                        {
                            tuple(
                                int(macros[macro_id]["q"])
                                for macro_id in member.chain
                            )
                            for member in fibre.members
                        }
                    )
                    for fibre in fibres
                ).items()
            )
        ),
    }
    if summary != EXPECTED_SEED:
        raise AssertionError(
            "danger-set census drift:\n"
            + canonical_bytes({"actual": summary, "expected": EXPECTED_SEED}).decode()
        )
    projection = [
        {
            "category_id": fibre.category_id,
            "key": [fibre.budget, fibre.length, fibre.mode],
            "packed": fibre.packed.hex(),
            "members": [
                {
                    "raw_index": member.raw_index,
                    "chain": list(member.chain),
                    "trailing_phase": member.trailing_phase,
                }
                for member in fibre.members
            ],
        }
        for fibre in fibres
    ]
    summary["canonical_seed_sha256"] = digest_bytes(canonical_bytes(projection))
    return summary


def packed_fields(packed: bytes) -> tuple[int, int, tuple[int, ...]]:
    start, exit_id, *mask = BASE_RECORD.unpack(packed)
    return start, exit_id, tuple(mask)


def disjoint_masks(left: tuple[int, ...], right: tuple[int, ...]) -> bool:
    return not any(a & b for a, b in zip(left, right))


def union_masks(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a | b for a, b in zip(left, right))


def exact_mask(mask: tuple[int, ...]) -> bool:
    # The package's system Python is 3.9, before int.bit_count().  The frozen
    # source bytes remain untouched; its bit_count calls live only in proof
    # branches that these catalogue-regeneration checks never invoke.
    popcount = lambda value: bin(value).count("1")
    return (
        mask[0] == (1 << 64) - 1
        and mask[1] == (1 << 56) - 1
        and sum(popcount(value) for value in mask[2:]) == 26
    )


@lru_cache(maxsize=None)
def weight_ids(left: int, right: int) -> int:
    perms = producer_namespace()["PERMS"]
    u = perms[left]
    v = perms[right]
    for overlap in range(5, 0, -1):
        if u[-overlap:] == v[:overlap]:
            return 6 - overlap
    return 6


def parse_kernels() -> tuple[dict[str, int], tuple[tuple[Any, ...], ...]]:
    counts: dict[str, int] = {}
    rows: list[tuple[Any, ...]] = []
    for name in KERNEL_MEMBERS:
        data = member_bytes(name)
        if len(data) < 8:
            raise AssertionError(f"{name}: short header")
        count, paths = struct.unpack_from("<II", data)
        if paths != 2 or len(data) != 8 + count * KERNEL_RECORD.size:
            raise AssertionError(f"{name}: malformed two-path kernel file")
        counts[name] = count
        for index in range(count):
            values = KERNEL_RECORD.unpack_from(data, 8 + index * KERNEL_RECORD.size)
            rows.append((name, index, tuple(values[:4]), tuple(values[4:])))
    return counts, tuple(rows)


def parse_compact_records() -> tuple[
    tuple[tuple[int, int, str], ...], tuple[Counter[bytes], ...]
]:
    handle = BytesIO(member_bytes("compact_records.bin"))
    raw = handle.read(4)
    if len(raw) != 4:
        raise AssertionError("compact_records.bin: short header")
    category_count, = struct.unpack("<I", raw)
    keys: list[tuple[int, int, str]] = []
    rows: list[Counter[bytes]] = []
    for category_id in range(category_count):
        header = handle.read(16)
        if len(header) != 16:
            raise AssertionError(f"compact category {category_id}: short header")
        budget, length, mode_code, count = struct.unpack("<iiiI", header)
        keys.append((budget, length, chr(mode_code)))
        category_rows = Counter()
        for _ in range(count):
            row = handle.read(BASE_RECORD.size)
            if len(row) != BASE_RECORD.size:
                raise AssertionError(
                    f"compact category {category_id}: truncated record"
                )
            category_rows[row] += 1
        rows.append(category_rows)
    if handle.read(1):
        raise AssertionError("compact_records.bin: trailing bytes")
    if tuple(keys) != category_keys():
        raise AssertionError("compact_records.bin category table differs from keys.txt")
    return tuple(keys), tuple(rows)


def omissions_for_chain(chain: tuple[int, ...]) -> tuple[int, ...]:
    ns = producer_namespace()
    macros = ns["MACROS"]
    loop_classes = ns["LOOP_CLASSES"]
    incidence_pos = {
        (loop, cls): loop * 5 + offset
        for loop, classes in enumerate(loop_classes)
        for offset, cls in enumerate(classes)
    }
    output: list[int] = []
    for macro_id in chain:
        macro = macros[macro_id]
        loop = int(macro["loop"])
        selected = int(macro["mask"])
        for cls in loop_classes[loop]:
            if not (selected >> cls) & 1:
                output.append(incidence_pos[(loop, cls)])
    expected = sum(int(macros[macro_id]["q"]) for macro_id in chain)
    if len(output) != expected:
        raise AssertionError("omission-count/q mismatch")
    output.sort()
    if len(output) > 7 or any(not 0 <= value < 720 for value in output):
        raise AssertionError("omission range")
    return tuple(output)


def enriched_chain_record(chain: tuple[int, ...]) -> bytes:
    packed = pack_chain(chain)
    omitted = omissions_for_chain(chain)
    return packed + struct.pack(
        "<B7H",
        len(omitted),
        *(omitted + (65535,) * (7 - len(omitted))),
    )


def compare_receipt(actual: dict[str, Any], filename: str) -> bytes:
    data = canonical_bytes(actual)
    expected = (HERE / filename).read_bytes()
    if data != expected:
        raise AssertionError(
            f"{filename} drift: actual={digest_bytes(data)} "
            f"expected={digest_bytes(expected)}"
        )
    return data
