# Task A audit: the `pro-reset` exact-W3 port premise

This audit checks the precise local claim used by `lemma:pro-reset`; it does not
claim the broader §8.12 port theorem.

## Definitions taken from the proof

`PRO_RESET_PHASE_PACKET.md` defines a reset-good incidence component `H` by

```text
beta_H = 0
and every marked-loop vertex of H has degree 5.
```

L2 and L3 make the proper-successor dynamics of such a component one boundary
cycle. Cutting that cycle into blocks gives cut states. A block with input cut
state `z_in` and output cut state `z_out` starts at `tau2(z_in)` and physically
exits at `z_out`.

The load-bearing L4 case is narrower than the phrase “good-to-good boundary”
can sound in isolation. It is a direct boundary between adjacent blocks of
**different reset-good component colours**:

```text
source physical exit = z
target physical start = tau2(z')
boundary weight = weight(z, tau2(z'))
boundary loops = Lambda(z), Lambda(z')
Lambda(u) = genLoop(shift(u))
```

Same-colour boundaries are case 1 of the connectivity induction and are joined
inside `Omega_H` by an E1 edge. L4 is not invoked for them.

## Why the pair check includes every multi-loop case

For every cut state `z`,

```text
genLoop(tau2(z)) = Lambda(z).
```

Thus `Lambda(z)` is the marked loop immediately after the removed proper
transition on its component's boundary cycle. In a reset-good component it is
full, so all five of its incidence-class neighbours belong to that component.

Two different incidence components share no graph vertex. Therefore the two
full boundary loops at an L4 boundary have disjoint five-class incidence sets.
Every actual L4 boundary—whether either component has 1 loop or 29 loops—lies
in this finite superset:

```text
(z,z') in S_6 x S_6
weight(z, tau2(z')) = 3
Inc(Lambda(z)) intersect Inc(Lambda(z')) = empty.
```

The script enumerates all `720^2 = 518,400` ordered pairs in that superset's
ambient universe. This is a necessary-condition reduction, not a filtered
component catalogue, so multi-loop components cannot be omitted by a component
generator.

## Result

The exhaustive check returns `HOLDS`.

```text
ordered cut-state pairs                        518,400
exact-weight-3 pairs                             4,320  = 6 per source state
  by shared boundary-loop classes:
    0 / 1 / 2 / 5                  720 / 1,440 / 1,440 / 720
exact-W3 plus disjoint boundary-loop classes       720  = 1 per source state
same Q-orbit                                         720 / 720
exactly z' = Q(z)                                    720 / 720
counterexamples                                              0
```

So the finite statement needed by `pro-reset` holds in the entire reduced
universe, in the stronger form `z' = Q(z)`. There were no mismatches to
characterise or filters to reconcile.

The release checker `pro/theorems/pro_reset_release/verify_pro_reset.py`
already contains the same 720-by-720 local uniqueness sweep. What was not
made explicit there was the scope argument above: every boundary between
arbitrary multi-loop reset-good components lands in its disjoint-full-loop
pair universe. The independent audit records that reduction and reproduces
the stronger local result without importing the release checker.

## Reproduce

From the repository root:

```bash
python3 audits/sol_gaps_task_a_20260728/check_pro_reset_ports.py
```

The first command emits the complete pair histograms and any exact
counterexamples as JSON and fails unless they match the checked-in
`expected_output.json` exactly. The
checker is intentionally independent of
`src/components.py`: it parses no witness and no block sequence, so the known
`components.py` block-parser defect is irrelevant to this result.
