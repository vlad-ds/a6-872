#!/usr/bin/env python3
"""Independent audit of the first live s=4 separator parent's child count.

This checker is deliberately self-contained (stdlib only).  It does not import the
production kernel generator, branch adapter, or either refinement provider.

For the normalized first parent, beta=Delta=0 and t=3.  Thus every selected loop is
full and every connected incidence kernel is a tree.  The checker:

* builds the n=6 permutation/class/marked-loop design from definitions;
* enumerates anchored full incidence trees by loop subsets, independently of the
  general kernel generator;
* audits the L1 two-shared-class premise for all 720 physical permutations;
* for every anchored tree through six loops, constructs the exact proper successor
  permutation and verifies that it is one cycle;
* verifies that no exact improper W2 target is a selected incidence;
* directly enumerates all ordered three-path covers for every tree through three
  loops and compares them with 2*C(5n-1, 2);
* prints the exact per-size and total multiplicities.

The mathematical reason for the closed form is recorded in ``proof_notes`` in the
output and in the comments below.  The exhaustive checks are corroboration, not a
replacement for that argument.
"""
from __future__ import annotations

from collections import defaultdict
from itertools import permutations
from math import comb


Permutation = tuple[int, ...]


def shift(p: Permutation, k: int = 1) -> Permutation:
    k %= len(p)
    return p[k:] + p[:k]


def unshift(p: Permutation) -> Permutation:
    return shift(p, -1)


def tau2(p: Permutation) -> Permutation:
    return p[2:] + (p[1], p[0])


def h(p: Permutation) -> Permutation:
    # Algebraically, h(a,b,c,d,e,f)=(b,c,d,e,a,f): it is the five-cycle
    # on the generators of one marked loop.
    return tau2(unshift(p))


def rot_class(p: Permutation) -> Permutation:
    return min(shift(p, k) for k in range(len(p)))


def gen_loop(p: Permutation) -> tuple[int, Permutation]:
    return p[-1], rot_class(p[:-1])


def weight(u: Permutation, v: Permutation) -> int:
    for k in range(5, 0, -1):
        if u[-k:] == v[:k]:
            return 6 - k
    return 6


PERMS = tuple(permutations(range(1, 7)))
CLASSES = tuple(sorted({rot_class(p) for p in PERMS}))
CID = {c: i for i, c in enumerate(CLASSES)}
LOOPS = tuple(sorted({gen_loop(p) for p in PERMS}))
LID = {loop: i for i, loop in enumerate(LOOPS)}

EDGE_GENERATOR: dict[tuple[int, int], Permutation] = {}
GENERATOR_EDGE: dict[Permutation, tuple[int, int]] = {}
CLASS_POSITION: list[dict[Permutation, int]] = [
    {shift(c, k): k for k in range(6)} for c in CLASSES
]
LOOP_CLASSES: list[tuple[int, ...]] = [[] for _ in LOOPS]  # type: ignore[list-item]
for p in PERMS:
    edge = (CID[rot_class(p)], LID[gen_loop(p)])
    if edge in EDGE_GENERATOR:
        raise AssertionError(("duplicate incidence", edge))
    EDGE_GENERATOR[edge] = p
    GENERATOR_EDGE[p] = edge
for loop_id in range(len(LOOPS)):
    LOOP_CLASSES[loop_id] = tuple(
        sorted(c for c, l in EDGE_GENERATOR if l == loop_id)
    )
if len(EDGE_GENERATOR) != 720:
    raise AssertionError("permutation/incidence correspondence is not bijective")
if any(len(classes) != 5 for classes in LOOP_CLASSES):
    raise AssertionError("marked loops must have five incidences")

LOOP_CLASS_MASK = tuple(
    sum(1 << c for c in classes) for classes in LOOP_CLASSES
)
ROOT_PERMUTATION = tuple(range(1, 7))
ROOT_EDGE = GENERATOR_EDGE[ROOT_PERMUTATION]
ROOT_LOOP = ROOT_EDGE[1]


def enumerate_anchored_trees(max_loops: int = 6):
    """Yield (loop count, complete set of unique tree loop masks).

    Starting at the normalized root loop, adding a full loop that meets the
    current class union in exactly one class attaches one loop vertex and four
    new class vertices.  It therefore preserves connectedness and beta=0.

    Conversely, root any full incidence tree at ROOT_LOOP and add loop vertices
    in rooted-tree order.  Every added loop has exactly its parent class in the
    earlier subtree.  Hence this recursion reaches every anchored full tree.
    The set at each level removes alternate construction orders.
    """

    states: set[tuple[int, int]] = {
        (1 << ROOT_LOOP, LOOP_CLASS_MASK[ROOT_LOOP])
    }
    yield 1, states
    all_loop_bits = (1 << len(LOOPS)) - 1
    for loop_count in range(2, max_loops + 1):
        next_states: set[tuple[int, int]] = set()
        for loop_mask, class_mask in states:
            available = all_loop_bits ^ loop_mask
            while available:
                bit = available & -available
                available -= bit
                loop_id = bit.bit_length() - 1
                new_classes = LOOP_CLASS_MASK[loop_id]
                # Python 3.9 compatibility for the release package.  This is
                # exactly int.bit_count() on a non-negative bit mask.
                if bin(new_classes & class_mask).count("1") == 1:
                    next_states.add(
                        (loop_mask | bit, class_mask | new_classes)
                    )
        states = next_states
        yield loop_count, states


def selected_edges(loop_mask: int) -> tuple[tuple[int, int], ...]:
    loops = tuple(
        loop_id
        for loop_id in range(len(LOOPS))
        if loop_mask >> loop_id & 1
    )
    return tuple(
        (class_id, loop_id)
        for loop_id in loops
        for class_id in LOOP_CLASSES[loop_id]
    )


def exact_transition_maps(
    loop_mask: int,
) -> tuple[
    dict[tuple[int, int], tuple[int, int]],
    dict[tuple[int, int], tuple[int, int]],
]:
    """Return exact proper and improper W2 targets for every selected arc.

    If S(e) is the next selected incidence in e's class, its generator y is
    the target used to define e's rotation arc and its physical exit is
    unshift(y).  The exact W2 targets are therefore

      proper:   tau2(unshift(y)) = h(y)
      improper: shift^2(unshift(y)) = shift(y).
    """

    edges = selected_edges(loop_mask)
    by_class: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for edge in edges:
        by_class[edge[0]].append(edge)
    class_successor: dict[tuple[int, int], tuple[int, int]] = {}
    for class_id, fibre in by_class.items():
        fibre.sort(
            key=lambda edge: CLASS_POSITION[class_id][EDGE_GENERATOR[edge]]
        )
        for index, edge in enumerate(fibre):
            class_successor[edge] = fibre[(index + 1) % len(fibre)]

    proper: dict[tuple[int, int], tuple[int, int]] = {}
    improper: dict[tuple[int, int], tuple[int, int]] = {}
    for edge in edges:
        y = EDGE_GENERATOR[class_successor[edge]]
        u = unshift(y)
        proper_target = tau2(u)
        improper_target = shift(u, 2)
        if weight(u, proper_target) != 2 or weight(u, improper_target) != 2:
            raise AssertionError("transition is not exact W2")
        proper[edge] = GENERATOR_EDGE[proper_target]
        improper[edge] = GENERATOR_EDGE[improper_target]
    return proper, improper


def is_one_cycle(
    mapping: dict[tuple[int, int], tuple[int, int]],
    start: tuple[int, int],
) -> bool:
    current = start
    seen: set[tuple[int, int]] = set()
    while current not in seen:
        if current not in mapping:
            return False
        seen.add(current)
        current = mapping[current]
    return current == start and len(seen) == len(mapping)


def direct_three_path_cover_count(
    proper: dict[tuple[int, int], tuple[int, int]],
) -> int:
    """Brute-force the ordered covers without using the cut formula.

    This intentionally separate small-n check chooses block 0's positive
    length, then every possible positive proper path for block 1, and accepts
    exactly when the remaining edges form one positive proper path.
    """

    universe = set(proper)
    size = len(universe)
    total = 0

    first_path: list[tuple[int, int]] = []
    current = ROOT_EDGE
    for first_length in range(1, size - 1):
        first_path.append(current)
        current = proper[current]
        remainder = universe - set(first_path)

        for second_start in remainder:
            second_path: list[tuple[int, int]] = []
            second_current = second_start
            for _ in range(1, len(remainder)):
                if second_current not in remainder:
                    break
                second_path.append(second_current)
                third = remainder - set(second_path)
                if third:
                    # A nonempty subset of a directed cycle is a single proper
                    # path iff it has one start and following successors visits
                    # all its vertices without leaving early.
                    starts = [
                        edge
                        for edge in third
                        if not any(
                            proper[pred] == edge for pred in third
                        )
                    ]
                    if len(starts) == 1:
                        walk: set[tuple[int, int]] = set()
                        x = starts[0]
                        while x in third and x not in walk:
                            walk.add(x)
                            x = proper[x]
                        if walk == third:
                            total += 1
                second_current = proper[second_current]
    return total


def audit_l1() -> None:
    shared_counts: dict[int, int] = defaultdict(int)
    for y in PERMS:
        left = LOOP_CLASS_MASK[LID[gen_loop(y)]]
        right = LOOP_CLASS_MASK[LID[gen_loop(shift(y))]]
        shared_counts[(left & right).bit_count()] += 1
    if dict(shared_counts) != {2: 720}:
        raise AssertionError(("L1 shared-class audit failed", shared_counts))


def main() -> None:
    audit_l1()
    kernel_counts: list[int] = []
    path_factors: list[int] = []
    child_counts: list[int] = []
    audited_kernels = 0
    direct_small_counts: dict[int, set[int]] = defaultdict(set)

    for loop_count, states in enumerate_anchored_trees(6):
        kernel_count = len(states)
        kernel_counts.append(kernel_count)
        factor = 2 * comb(5 * loop_count - 1, 2)
        path_factors.append(factor)
        child_counts.append(kernel_count * factor)

        for loop_mask, class_mask in states:
            # A full tree with k loop vertices has 5k edges and 4k+1 class
            # vertices.  This catches any error in the independent recursion.
            if class_mask.bit_count() != 4 * loop_count + 1:
                raise AssertionError("tree resource identity failed")
            proper, improper = exact_transition_maps(loop_mask)
            selected = set(proper)
            if len(selected) != 5 * loop_count:
                raise AssertionError("wrong full-kernel edge count")
            if not is_one_cycle(proper, ROOT_EDGE):
                raise AssertionError("proper successor is not one cycle")
            if any(target in selected for target in improper.values()):
                raise AssertionError("selected improper W2 transition exists")
            audited_kernels += 1

            if loop_count <= 3:
                direct_small_counts[loop_count].add(
                    direct_three_path_cover_count(proper)
                )

        if loop_count <= 3 and direct_small_counts[loop_count] != {factor}:
            raise AssertionError(
                (
                    "direct cover count disagrees with closed form",
                    loop_count,
                    direct_small_counts[loop_count],
                    factor,
                )
            )

    expected_counts = [1, 15, 260, 4_500, 76_625, 1_238_678]
    if kernel_counts != expected_counts:
        raise AssertionError(("anchored kernel counts changed", kernel_counts))

    print(
        {
            "root_permutation": "123456",
            "root_edge": ROOT_EDGE,
            "l1_shared_class_histogram": {2: 720},
            "kernel_counts_n1_to_n6": kernel_counts,
            "proper_cycle_and_no_improper_kernels_audited": audited_kernels,
            "direct_cover_counts_n1_to_n3": {
                n: next(iter(values))
                for n, values in sorted(direct_small_counts.items())
            },
            "path_factors_n1_to_n6": path_factors,
            "child_counts_n1_to_n6": child_counts,
            "total_children": sum(child_counts),
            "proof_notes": [
                "h(a,b,c,d,e,f)=(b,c,d,e,a,f), so h is the five-cycle "
                "on every full marked loop.",
                "The proper transition is H after the selected class successor. "
                "A root full loop gives one boundary cycle; attaching a full "
                "tree loop at one old class splices its five incidences into "
                "that cycle, so every connected beta=0 full kernel has one "
                "proper cycle of length 5n.",
                "For an improper target based at y, genLoop(y) and "
                "genLoop(shift(y)) share exactly two classes (audited 720/720). "
                "If both full loops were selected, those two classes would make "
                "an incidence 4-cycle, contradicting beta=0.  Hence no legal "
                "improper W2 transition can occur.",
                "Cut the 5n-cycle at the fixed 123456 edge and at two of the "
                "other 5n-1 edges; order the remaining two blocks in either "
                "order.  This gives exactly 2*C(5n-1,2) ordered covers.",
            ],
        }
    )


if __name__ == "__main__":
    main()
