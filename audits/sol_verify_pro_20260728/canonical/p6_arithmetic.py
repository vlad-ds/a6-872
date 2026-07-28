#!/usr/bin/env python3
"""Exact integer audit of Pro's Claims 1, 4.5, 6, and equations (18)-(20)."""

from __future__ import annotations

from itertools import product


EIGHT_CELLS = [
    (2, 1, 4, 2),
    (2, 1, 5, 2),
    (3, 1, 5, 1),
    (3, 1, 5, 2),
    (3, 1, 5, 3),
    (2, 2, 10, 1),
    (2, 2, 10, 2),
    (1, 3, 15, 1),
]


def audit_symbolic_point(
    e: int, l: int, delta_cap: int, beta: int, h: int
) -> None:
    Delta = delta_cap
    eta = e - beta
    kappa = 24 - 4 * l + Delta + beta
    delta = e + l
    assert h <= Delta + beta

    # (18), from kappa <= 5h + 4(eta+1).
    reset_rhs = 5 * h + 4 * (eta + 1)
    coarse_rhs = 5 * Delta + beta + 4 * e + 4
    assert reset_rhs <= coarse_rhs

    # (19) substitution and F1 are exactly equivalent.
    assert (kappa <= coarse_rhs) == (Delta + delta >= 5)

    # (20): BP gives kappa + J_good <= the same reset RHS.
    bp_j_bound = coarse_rhs - kappa
    assert bp_j_bound == 4 * (Delta + delta - 5)


def main() -> int:
    # Exhaust every nonnegative small integer branch compatible with eta and h.
    for e in range(8):
        for l in range(8):
            for Delta in range(16):
                for beta in range(e + 1):
                    for h in range(Delta + beta + 1):
                        audit_symbolic_point(e, l, Delta, beta, h)

    # Exhaust the purely combinatorial fragmentation/corridor accounting.
    # Symbols are D(P)-components in the chronological maximal-block word.
    word_checks = 0
    for kappa in range(1, 5):
        alphabet = range(kappa)
        for length in range(kappa, 8):
            for word in product(alphabet, repeat=length):
                if set(word) != set(alphabet):
                    continue
                r_h = {
                    c: sum(
                        word[i] == c and (i == 0 or word[i - 1] != c)
                        for i in range(length)
                    )
                    for c in alphabet
                }
                changes = sum(a != b for a, b in zip(word, word[1:]))
                eta_rev = sum(r - 1 for r in r_h.values())
                assert eta_rev == changes - kappa + 1

                for bad_bits in product((False, True), repeat=kappa):
                    bad = {c for c in alphabet if bad_bits[c]}
                    corridors = 0
                    internal_corridors = 0
                    i = 0
                    while i < length:
                        if word[i] not in bad:
                            i += 1
                            continue
                        start = i
                        while i + 1 < length and word[i + 1] in bad:
                            i += 1
                        end = i
                        corridors += 1
                        internal_corridors += start > 0 and end + 1 < length
                        i += 1
                    eta_rev_bad = sum(r_h[c] - 1 for c in bad)
                    assert sum(r_h[c] for c in bad) == len(bad) + eta_rev_bad
                    assert internal_corridors <= corridors <= sum(
                        r_h[c] for c in bad
                    )

                # For every choice of boundary weights >=3, Pro's cases are
                # disjoint/exhaustive when "touches bad" is taken first.
                for bad_bits in product((False, True), repeat=kappa):
                    bad = {c for c in alphabet if bad_bits[c]}
                    for a, b in zip(word, word[1:]):
                        for w in range(3, 7):
                            cases = (
                                a in bad or b in bad,
                                a not in bad and b not in bad and a == b,
                                a not in bad and b not in bad and a != b and w == 3,
                                a not in bad and b not in bad and a != b and w >= 4,
                            )
                            assert sum(cases) == 1
                            if a == b:
                                assert w - 2 >= 1
                word_checks += 1

    for e, l, s, j in EIGHT_CELLS:
        Delta = 5 * l - s
        delta = e + l
        assert Delta + delta <= 4
        admissible_beta = range(j + 1)
        # F1 contains no beta; all beta branches therefore have the same kill.
        assert all(Delta + delta < 5 for _beta in admissible_beta)
        print((e, l, s, j), "Delta", Delta, "delta", delta, "F1-kill")

    print(
        "PASS: algebra, fragmentation/corridors, and all eight cells; "
        f"{word_checks} weighted block words; F1/BP refinement beta-independent"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
