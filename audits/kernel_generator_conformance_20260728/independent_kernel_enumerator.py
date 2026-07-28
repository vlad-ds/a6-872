#!/usr/bin/env python3
"""Independent incidence-design construction and bounded brute-force oracle.

This module deliberately imports no campaign or production code.  The design is
rebuilt from the 720 permutations of six symbols; the brute-force side then
chooses every nonempty incidence subset on each selected loop.
"""
from __future__ import annotations

from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
import json


def _popcount(value: int) -> int:
    """Portable population count; stock package Python may be 3.9."""
    return bin(value).count("1")


def _shift(p: tuple[int, ...], k: int = 1) -> tuple[int, ...]:
    k %= len(p)
    return p[k:] + p[:k]


def _rot_class(p: tuple[int, ...]) -> tuple[int, ...]:
    return min(_shift(p, k) for k in range(len(p)))


def _gen_loop(p: tuple[int, ...]) -> tuple[int, tuple[int, ...]]:
    return p[-1], _rot_class(p[:-1])


@lru_cache(maxsize=1)
def design() -> dict:
    perms = tuple(permutations(range(1, 7)))
    classes = tuple(sorted({_rot_class(p) for p in perms}))
    class_id = {c: i for i, c in enumerate(classes)}
    loop_to_gens: dict[tuple[int, tuple[int, ...]], list[tuple[int, ...]]] = {}
    for p in perms:
        loop_to_gens.setdefault(_gen_loop(p), []).append(p)
    loops = tuple(sorted(loop_to_gens))
    loop_classes = []
    flag_pairs = []
    flag_id = {}
    for loop_id, loop in enumerate(loops):
        cs = tuple(
            sorted({class_id[_rot_class(p)] for p in loop_to_gens[loop]})
        )
        if len(cs) != 5:
            raise AssertionError(("loop incidence degree", loop_id, cs))
        loop_classes.append(cs)
        for class_id_value in cs:
            flag_id[(class_id_value, loop_id)] = len(flag_pairs)
            flag_pairs.append((class_id_value, loop_id))
    if (len(classes), len(loops), len(flag_pairs)) != (120, 144, 720):
        raise AssertionError("unexpected incidence-design dimensions")
    payload = {
        "class_representatives": [list(x) for x in classes],
        "loop_keys": [[x[0], list(x[1])] for x in loops],
        "loop_classes": [list(x) for x in loop_classes],
        "flag_pairs": [list(x) for x in flag_pairs],
    }
    canonical = json.dumps(
        payload, sort_keys=True, separators=(",", ":")
    ).encode()
    return {
        **payload,
        "flag_id": flag_id,
        "sha256": sha256(canonical).hexdigest(),
    }


@lru_cache(maxsize=None)
def incidence_subsets(loop_id: int, max_deficiency: int = 4):
    d = design()
    out = []
    for bits in range(1, 32):
        deficiency = 5 - _popcount(bits)
        if deficiency > max_deficiency:
            continue
        class_mask = edge_mask = 0
        for i, class_id_value in enumerate(d["loop_classes"][loop_id]):
            if bits >> i & 1:
                class_mask |= 1 << class_id_value
                edge_mask |= 1 << d["flag_id"][(class_id_value, loop_id)]
        out.append((class_mask, edge_mask, deficiency))
    return tuple(out)


def _connected(class_masks: tuple[int, ...]) -> bool:
    seen = {0}
    stack = [0]
    while stack:
        i = stack.pop()
        for j in range(len(class_masks)):
            if j not in seen and class_masks[i] & class_masks[j]:
                seen.add(j)
                stack.append(j)
    return len(seen) == len(class_masks)


def _broken_r_ge_2_reachable(
    loops: tuple[int, ...],
    class_masks: tuple[int, ...],
    fixed_root_loop: int,
) -> bool:
    """Whether the final kernel survives the feared r>=2-at-every-addition bug."""
    try:
        root_index = loops.index(fixed_root_loop)
    except ValueError:
        return False
    rest = tuple(i for i in range(len(loops)) if i != root_index)
    for order in permutations(rest):
        union = class_masks[root_index]
        for i in order:
            if _popcount(class_masks[i] & union) < 2:
                break
            union |= class_masks[i]
        else:
            return True
    return False


def enumerate_oracle(
    loop_universe: tuple[int, ...],
    target_loops: int,
    *,
    max_deficiency: int = 4,
    required_loop_ids: tuple[int, ...] = (),
    required_incidences: tuple[tuple[int, int], ...] = (),
    forbidden_class_ids: tuple[int, ...] = (),
    forbidden_loop_ids: tuple[int, ...] = (),
    broken_control_root: int | None = None,
) -> dict:
    """Enumerate final edge masks, grouped by exact ``(beta, delta)``."""
    d = design()
    required_edges = 0
    for class_id_value, loop_id in required_incidences:
        required_edges |= 1 << d["flag_id"][(class_id_value, loop_id)]
    forbidden_class_mask = sum(1 << c for c in forbidden_class_ids)
    forbidden_loop_set = set(forbidden_loop_ids)
    required_loop_set = set(required_loop_ids)
    strata: dict[tuple[int, int], set[int]] = {}
    broken_reachable: dict[tuple[int, int], set[int]] = {}
    work = 0
    accepted = 0
    for loops in combinations(loop_universe, target_loops):
        subset_lists = tuple(
            incidence_subsets(loop_id, max_deficiency) for loop_id in loops
        )
        for choices in product(*subset_lists):
            work += 1
            if required_loop_set - set(loops):
                continue
            if set(loops) & forbidden_loop_set:
                continue
            class_masks = tuple(x[0] for x in choices)
            if any(cm & forbidden_class_mask for cm in class_masks):
                continue
            edge_mask = 0
            delta = 0
            for _, em, deficiency in choices:
                edge_mask |= em
                delta += deficiency
            if edge_mask & required_edges != required_edges:
                continue
            if not _connected(class_masks):
                continue
            class_mask = 0
            for cm in class_masks:
                class_mask |= cm
            edge_count = sum(_popcount(cm) for cm in class_masks)
            beta = edge_count - (_popcount(class_mask) + target_loops) + 1
            key = (beta, delta)
            strata.setdefault(key, set()).add(edge_mask)
            accepted += 1
            if (
                broken_control_root is not None
                and beta > 0
                and _broken_r_ge_2_reachable(
                    loops, class_masks, broken_control_root
                )
            ):
                broken_reachable.setdefault(key, set()).add(edge_mask)
    return {
        "strata": strata,
        "broken_reachable": broken_reachable,
        "work_assignments": work,
        "accepted_assignments": accepted,
    }


def masks_digest(masks: set[int]) -> str:
    h = sha256()
    for mask in sorted(masks):
        h.update(mask.to_bytes(90, "big"))
    return h.hexdigest()
