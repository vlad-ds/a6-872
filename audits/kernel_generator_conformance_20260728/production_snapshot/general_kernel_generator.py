#!/usr/bin/env python3
"""Complete finite generator for connected incidence kernels with arbitrary holes/rank.

The generator is a correctness reference, not a promise of optimal performance.  It
extends the one-hole rooted-tree generator in two directions:

* every loop carries an arbitrary nonempty selected incidence mask;
* adding a loop through r existing class vertices increments cycle rank by r-1.

With canonical_root=True each labelled kernel is rooted at its least loop ID and is
emitted exactly once after state-set deduplication.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import importlib.util
from pathlib import Path
from typing import Any, Iterable, Iterator, Mapping, Sequence

HERE = Path(__file__).resolve().parent


def _load_base():
    spec = importlib.util.spec_from_file_location("base", HERE / "six_clean_tie_certificates.py")
    if spec is None or spec.loader is None:
        raise ImportError("six_clean_tie_certificates.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


base = _load_base()

LOOP_CLASSES: list[tuple[int, ...]] = []
FLAG_ID: dict[tuple[int, int], int] = {}
FLAG_PAIR: list[tuple[int, int]] = []
for l, loop in enumerate(base.LOOPS):
    classes = tuple(sorted({base.CID[base.rot_class(g)] for g in base.LOOP_TO_GENS[loop]}))
    if len(classes) != 5:
        raise AssertionError("loop incidence degree must be five")
    LOOP_CLASSES.append(classes)
    for c in classes:
        FLAG_ID[(c, l)] = len(FLAG_PAIR)
        FLAG_PAIR.append((c, l))
assert len(FLAG_PAIR) == 720

LOOP_CLASS_MASK = [sum(1 << c for c in cs) for cs in LOOP_CLASSES]
LOOP_FLAG_MASK = [sum(1 << FLAG_ID[(c, l)] for c in LOOP_CLASSES[l]) for l in range(144)]


@dataclass(frozen=True)
class KernelRecord:
    root_loop: int
    loop_mask: int
    class_mask: int
    edge_mask: int
    loop_count: int
    edge_count: int
    beta: int
    delta: int

    @property
    def sigma(self) -> int:
        return self.edge_count - self.class_mask.bit_count()

    def selected_pairs(self) -> tuple[tuple[int, int], ...]:
        out = []
        m = self.edge_mask
        while m:
            b = m & -m
            out.append(FLAG_PAIR[b.bit_length() - 1])
            m -= b
        return tuple(out)


@dataclass(frozen=True)
class GeneratorSpec:
    target_loops: int
    target_beta: int
    target_delta: int
    required_loop_ids: tuple[int, ...] = ()
    required_incidences: tuple[tuple[int, int], ...] = ()
    forbidden_class_mask: int = 0
    forbidden_loop_mask: int = 0
    allowed_loop_mask: int = (1 << 144) - 1
    full_loop_ids: tuple[int, ...] = ()
    # Optional per-loop deficiency interval [lo,hi].  Missing loops use [0,4].
    loop_deficiency_bounds: Mapping[int, tuple[int, int]] | None = None
    canonical_root: bool = True
    fixed_root_loop: int | None = None

    def validate(self) -> None:
        if not (1 <= self.target_loops <= 144):
            raise ValueError("target_loops out of range")
        if self.target_beta < 0 or self.target_delta < 0:
            raise ValueError("negative target resource")
        if self.target_delta > 4 * self.target_loops:
            raise ValueError("a selected loop has at least one incidence")
        for c, l in self.required_incidences:
            if (c, l) not in FLAG_ID:
                raise ValueError(f"non-incidence {(c,l)}")


@dataclass(frozen=True)
class _State:
    root: int
    loop_mask: int
    class_mask: int
    edge_mask: int
    beta: int
    delta: int

    @property
    def loop_count(self) -> int:
        return self.loop_mask.bit_count()


@lru_cache(None)
def _subsets_for_loop(loop_id: int, lo_def: int, hi_def: int) -> tuple[tuple[int, int, int], ...]:
    """(class_mask, edge_mask, deficiency) for every admissible nonempty mask."""
    classes = LOOP_CLASSES[loop_id]
    out = []
    for bits in range(1, 1 << 5):
        degree = bits.bit_count()
        deficiency = 5 - degree
        if not (lo_def <= deficiency <= hi_def):
            continue
        cm = em = 0
        for i, c in enumerate(classes):
            if bits >> i & 1:
                cm |= 1 << c
                em |= 1 << FLAG_ID[(c, loop_id)]
        out.append((cm, em, deficiency))
    return tuple(out)


def _bounds(spec: GeneratorSpec, loop_id: int) -> tuple[int, int]:
    if loop_id in set(spec.full_loop_ids):
        return 0, 0
    if spec.loop_deficiency_bounds and loop_id in spec.loop_deficiency_bounds:
        return tuple(spec.loop_deficiency_bounds[loop_id])  # type: ignore[return-value]
    return 0, 4


def _required_masks(spec: GeneratorSpec) -> tuple[int, int]:
    lm = 0
    em = 0
    for l in spec.required_loop_ids:
        lm |= 1 << l
    for c, l in spec.required_incidences:
        lm |= 1 << l
        em |= 1 << FLAG_ID[(c, l)]
    return lm, em


def _candidate_roots(spec: GeneratorSpec) -> Iterable[int]:
    if spec.fixed_root_loop is not None:
        return (spec.fixed_root_loop,)
    allowed = spec.allowed_loop_mask & ~spec.forbidden_loop_mask
    return tuple(i for i in range(144) if allowed >> i & 1)


def _root_subsets(spec: GeneratorSpec, root: int):
    lo, hi = _bounds(spec, root)
    req_edge = 0
    for c, l in spec.required_incidences:
        if l == root:
            req_edge |= 1 << FLAG_ID[(c, l)]
    for cm, em, d in _subsets_for_loop(root, lo, hi):
        if cm & spec.forbidden_class_mask:
            continue
        if em & req_edge != req_edge:
            continue
        yield cm, em, d


def _resource_feasible(spec: GeneratorSpec, state: _State) -> bool:
    remaining = spec.target_loops - state.loop_count
    if remaining < 0:
        return False
    if state.beta > spec.target_beta or state.delta > spec.target_delta:
        return False
    # Every future selected loop contributes deficiency in [0,4].
    if not (state.delta <= spec.target_delta <= state.delta + 4 * remaining):
        return False
    # Each added loop can increase beta by at most four (five old classes).
    if not (state.beta <= spec.target_beta <= state.beta + 4 * remaining):
        return False
    return True


def enumerate_kernels(spec: GeneratorSpec) -> Iterator[KernelRecord]:
    """Enumerate every labelled connected kernel satisfying ``spec`` exactly once.

    Exact-once is with respect to the selected edge set when canonical_root=True.  With
    a fixed noncanonical root, the same unrooted kernel may intentionally appear under
    more than one external root choice in separate calls.
    """
    spec.validate()
    required_loops, required_edges = _required_masks(spec)
    allowed = spec.allowed_loop_mask & ~spec.forbidden_loop_mask

    final_seen: set[int] = set()
    for root in _candidate_roots(spec):
        if not (allowed >> root & 1):
            continue
        if spec.canonical_root:
            # The least loop ID is the canonical root.  Required loops below it make
            # this root impossible.
            if any(l < root for l in spec.required_loop_ids):
                continue
            if any(l < root for _, l in spec.required_incidences):
                continue
        for cm, em, d in _root_subsets(spec, root):
            state = _State(root, 1 << root, cm, em, 0, d)
            if not _resource_feasible(spec, state):
                continue
            levels: set[_State] = {state}
            for depth in range(1, spec.target_loops + 1):
                next_levels: set[_State] = set()
                for st in levels:
                    if st.loop_count != depth:
                        raise AssertionError("depth invariant")
                    if depth == spec.target_loops:
                        if st.beta != spec.target_beta or st.delta != spec.target_delta:
                            continue
                        if st.loop_mask & required_loops != required_loops:
                            continue
                        if st.edge_mask & required_edges != required_edges:
                            continue
                        if spec.canonical_root and st.root != min(i for i in range(144) if st.loop_mask >> i & 1):
                            continue
                        if st.edge_mask in final_seen:
                            continue
                        final_seen.add(st.edge_mask)
                        rec = KernelRecord(
                            root_loop=st.root,
                            loop_mask=st.loop_mask,
                            class_mask=st.class_mask,
                            edge_mask=st.edge_mask,
                            loop_count=depth,
                            edge_count=st.edge_mask.bit_count(),
                            beta=st.beta,
                            delta=st.delta,
                        )
                        verify_kernel(rec)
                        yield rec
                        continue

                    for l in range(144):
                        if st.loop_mask >> l & 1:
                            continue
                        if not (allowed >> l & 1):
                            continue
                        if spec.canonical_root and l < st.root:
                            continue
                        lo, hi = _bounds(spec, l)
                        req_edge = 0
                        for c, ll in spec.required_incidences:
                            if ll == l:
                                req_edge |= 1 << FLAG_ID[(c, ll)]
                        for lcm, lem, ld in _subsets_for_loop(l, lo, hi):
                            if lcm & spec.forbidden_class_mask:
                                continue
                            if lem & req_edge != req_edge:
                                continue
                            r = (lcm & st.class_mask).bit_count()
                            if r < 1:
                                continue  # disconnected attachment
                            ns = _State(
                                root=st.root,
                                loop_mask=st.loop_mask | (1 << l),
                                class_mask=st.class_mask | lcm,
                                edge_mask=st.edge_mask | lem,
                                beta=st.beta + r - 1,
                                delta=st.delta + ld,
                            )
                            if _resource_feasible(spec, ns):
                                next_levels.add(ns)
                levels = next_levels
                if depth < spec.target_loops and not levels:
                    break


def verify_kernel(record: KernelRecord) -> None:
    pairs = record.selected_pairs()
    loops = {l for _, l in pairs}
    classes = {c for c, _ in pairs}
    if len(loops) != record.loop_count:
        raise AssertionError("loop count mismatch")
    if len(classes) != record.class_mask.bit_count():
        raise AssertionError("class count mismatch")
    if len(pairs) != record.edge_count:
        raise AssertionError("edge count mismatch")
    delta = sum(5 - sum(1 for _, ll in pairs if ll == l) for l in loops)
    if delta != record.delta:
        raise AssertionError("deficiency mismatch")

    # Connectivity in the bipartite incidence graph.
    adj: dict[tuple[int, int], list[tuple[int, int]]] = {}
    for c, l in pairs:
        a = (0, c); b = (1, l)
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    start = next(iter(adj))
    seen = {start}; stack = [start]
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w); stack.append(w)
    if len(seen) != len(adj):
        raise AssertionError("kernel disconnected")
    beta = len(pairs) - len(adj) + 1
    if beta != record.beta:
        raise AssertionError(("cycle-rank mismatch", beta, record.beta))
    sigma = len(pairs) - len(classes)
    if sigma != record.loop_count - 1 + record.beta:
        raise AssertionError("local-surplus identity")


def _tiny_self_test() -> None:
    # Every one-loop full component is a tree with delta=0.
    rows = list(enumerate_kernels(GeneratorSpec(target_loops=1, target_beta=0, target_delta=0)))
    assert len(rows) == 144
    # One-loop components with one omitted incidence: 144*5 labelled objects.
    rows = list(enumerate_kernels(GeneratorSpec(target_loops=1, target_beta=0, target_delta=1)))
    assert len(rows) == 720
    # Full two-loop components calibrate both tree and unicyclic attachment:
    # marked-loop pair intersections are 1080 of size one and 360 of size two.
    rows = list(enumerate_kernels(GeneratorSpec(target_loops=2, target_beta=0, target_delta=0)))
    assert len(rows) == 1080
    rows = list(enumerate_kernels(GeneratorSpec(target_loops=2, target_beta=1, target_delta=0)))
    assert len(rows) == 360


if __name__ == "__main__":
    _tiny_self_test()
    print("general kernel generator self-test passed")
