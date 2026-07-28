# The `s = 0` slice is entirely finite — 19 cases decide it, unconditionally

**Send to GPT-Pro and to the Sol thread that killed profile 7. No rewrite of either
existing ask is needed; this is an addendum that sharpens both.**

Generalising the argument that eliminated `(1,3, Delta=15)`.

## The identity

For a covering simple path of length `L` on `n = 6`, with `R` arcs and `s = R - 120`, let `B`
be the number of maximal weight-2 blocks and `x` the total boundary excess over weight 3:

```
weight-1 edges = 720 - R      inter-arc edges = R - 1      B - 1 of them are boundaries
total weight   = (720 - R) + 2(R - B) + 3(B - 1) + x  =  717 + R + B + x  =  L - 6

                          B + x  =  (L - 843) - s
```

Unconditional and exact — no packet decomposition, no macro model, no `q`-reduction.
Verified on both `n = 6` objects in existence:

| | `L` | `R` | `s` | `v` | `B` | `x` | `B + x` | predicted |
|---|---|---|---|---|---|---|---|---|
| Houston 872 | 872 | 145 | 25 | 29 | 4 | 0 | 4 | **4** |
| our 873 | 873 | 120 | 0 | 24 | 24 | 6 | 30 | **30** |

(`x` also comes out equal to `eta_conn` on both.)

## Why `s = 0` closes

At `s = 0` there are 120 arcs, 120 rotation classes and 720 vertices, which forces every arc
to be a full six-vertex rotation run. The weight-2 successor is then forced, so a block is
confined to a single marked loop and holds at most 5 arcs. Hence **every entered loop occupies
at least one block**:

```
B >= v = 24 + l          x >= 0  =>  B <= L - 843 = 24 + delta          Delta = 5l
```

So each profile splits into exactly `delta - l + 1 = e + 1` disjoint exhaustive cases.

*(This step is `s = 0`-only. Houston has `s = 25`, `B = 4 < v = 29`, with blocks of 5, 10 and
125 arcs — at `s > 0` a block sweeps many loops. Bounding `B` there is the open question.)*

## The complete map, `delta <= 4`

`l = 0` rows are listed for completeness but are dead unconditionally by the reset theorem
(`l = 0 => eta >= 5`).

| `delta` | `L` | `(e,l)` | `Delta` | `v` | `B` range | cases | status |
|---|---|---|---|---|---|---|---|
| 2 | 869 | `(1,1)` | 5 | 25 | 25–26 | **2** | open |
| 2 | 869 | `(0,2)` | 10 | 26 | 26–26 | **1** | open |
| 3 | 870 | `(2,1)` | 5 | 25 | 25–27 | **3** | open |
| 3 | 870 | `(1,2)` | 10 | 26 | 26–27 | **2** | open |
| 3 | 870 | `(0,3)` | 15 | 27 | 27–27 | **1** | open |
| 4 | 871 | `(3,1)` | 5 | 25 | 25–28 | **4** | open |
| 4 | 871 | `(2,2)` | 10 | 26 | 26–28 | **3** | `B=26` done, `B=27,28` partial |
| 4 | 871 | `(1,3)` | 15 | 27 | 27–28 | **2** | **both done — profile 7 killed** |
| 4 | 871 | `(0,4)` | 20 | 28 | 28–28 | **1** | open |

**19 cases in total; 3 are exhausted; 16 remain.** Every one is a finite enumeration and every
verdict is unconditional.

The map reproduces the profile-7 and profile-8 case splits **exactly** as they were actually
run (`B = 27, x = 1` and `B = 28, x = 0` for #7; `B = 26, x = 2` and `B = 27, 28` for #8), which
is the check that it is the right generalisation and not a plausible-looking one.

## Why this matters more than the case count suggests

Two things follow that neither ask currently states.

**1. For GPT-Pro.** Everything in the macro programme is conditional — on the packet
decomposition (refuted for revisits, replaced by the weaker safe bound), and on the
clean-component `q`-reduction. The table above is conditional on nothing. So the question
already put to you —

> bound `B` for `s > 0`, equivalently bound how many marked loops one maximal weight-2 block
> can span

— is now not merely *a* route but **the only missing piece of a fully unconditional
treatment**. With any `B >= f(v, s)`, every profile at every `s` becomes a finite case split by
the same identity, and the entire macro apparatus becomes unnecessary rather than in need of
repair. That is a sharper statement of the ask than we sent earlier.

**2. `delta = 3` is the binding constraint, and its `s = 0` slice is 6 cases.** `a(6) >= 870`
is conditional and `a(6) >= 871` cannot be claimed at all, because the revisit audit reopened
`(2,1)` at `Delta = 0..5` and `(1,2)` at `Delta in {6,8,9,10}`. The `s = 0` members of exactly
those sectors — `(2,1, Delta=5)` and `(1,2, Delta=10)`, plus `(0,3, Delta=15)` — are 6 finite
cases in the table above. Closing them settles the `s = 0` slice of the rung that currently
blocks us, unconditionally, and does so *outside* the eight-profile list, which was itself
selected by the refuted bound.

`(0,4, Delta=20)` is a single case and is the cheapest cross-check available: it is already
dead by the `M(B)` table and by the counting bound `M(B) <= 24 + B/5`, but both of those are
conditional. An independent unconditional kill of it would be a direct calibration of the
block method against the macro method on an object where they must agree.
