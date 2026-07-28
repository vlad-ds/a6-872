# A computer-assisted lower bound for seven-symbol superpermutations

## Result

> **Theorem candidate.** Assume the `n`-uniform first-occurrence/defect/confinement reduction and the canonical clean-component/master-capacity theorems established in the accompanying six-symbol work. Then
>
> \[
> \boxed{a(7)\ge 5896}.
> \]

Together with the known 5906-symbol construction, this gives the conditional interval

\[
\boxed{5896\le a(7)\le5906}.
\]

This supersedes the earlier `5893` and `5895` bundles. The new finite work does **not** use the six-symbol cell-specific kernel generators, exceptional-component catalogues, catalogue compression, or the open conformance obligations attached to those catalogues. It uses only the abstract component theorems, a new exact relaxed-chain capacity computation at `n=7`, and two short blockwise structural lemmas.

The label **theorem candidate** is deliberate. The imported six-symbol project itself records its end-to-end certification as conditional. The new seven-symbol computations have independent implementations and terminate cleanly, but the inherited abstract layer should be independently audited before this is advertised as a referee-grade unconditional theorem. The claim remains quarantined as conditional until an independent reviewer reruns this package, preferably on separate hardware.

---

## 1. Coordinates at `n=7`

Let

\[
L_0(7)=7!+6!+5!+7-3=5884.
\]

A shortest counterexample can be trimmed and ordered by first occurrence to give a first-occurrence-canonical covering simple path with

\[
\operatorname{length}=5884+\delta,
\qquad \delta=e+l.
\]

At `n=7`, write

\[
v=120+l,
\qquad R=720+s,
\qquad \Delta=6l-s.
\]

For the loop/class incidence graph,

\[
\kappa=v-s+\beta=120+l-s+\beta.
\]

If `B` is the number of maximal weight-two blocks, put

\[
j=B-(v-s),\qquad x=e-j,\qquad q=j-\beta=B-\kappa.
\]

Thus

\[
0\le j\le e,
\qquad 0\le\beta\le j,
\qquad q\ge0.
\]

Let `h` be the number of exceptional components, meaning components with positive cycle rank or more than one chronological block. The imported master-capacity theorem gives

\[
h\le \beta+q=j,
\]

and places the clean complement in at most

\[
c=1+x+h+q
\]

exact chains. If `F_c` is the `c`-fold max-plus convolution of a safe one-chain upper bound, an actual branch must satisfy, for its actual `h`,

\[
\boxed{\kappa-h\le F_{1+x+h+q}(\Delta).}
\tag{1}
\]

The verifier deliberately allows every `0 <= beta <= j`. It does not use the stronger cycle-rank restriction, `F1`, or `F2`. The universe checked is therefore a strict superset of the genuine confinement universe.

---

## 2. The relaxed exact macro system

For a break state

\[
z=z_1z_2z_3z_4z_5z_6z_7,
\]

define

\[
P(z)=z_1z_7z_2z_3z_4z_5z_6.
\]

The boundary marked loop `Lambda(z)` has marker `z_1` and cyclic order `z_2...z_7`. For exposed gap `g in {0,...,5}`, let

\[
A_g(z)=\operatorname{Inc}(\Lambda(z))
\setminus
\{\operatorname{rotClass}(P^i z):0\le i<g\}.
\]

Then

\[
|A_g(z)|=6-g.
\]

At an exact weight-three boundary the overlap has length four. Put

\[
I(z)=(z_3,z_4,z_5,z_6),
\qquad
O(z)=(z_4,z_5,z_6,z_7).
\]

After macro `(z,g)`, a successor `z'` satisfies

\[
I(z')=O(P^g z).
\]

Exactly three symbols remain free, so each `(z,g)` has exactly `3! = 6` physical successors.

Define `M_7(G)` as the maximum length of a chain of such macros with total gap at most `G`, exact port equations at every boundary, and pairwise-disjoint selected class supports. This is intentionally a relaxation: it does not separately forbid two disjoint support pieces from carrying the same marked-loop name. Consequently every upper bound for this system is safe for the original clean-component chains, and it remains safe after a split singleton component is intervalized block by block.

The literal DFS state is

```text
(current break state, used 720-class mask, spent gap, length)
```

and symbol relabelling normalizes the initial break state to `0123456`.

---

## 3. Exact capacities through budget 21

### 3.1 Direct base computation

A no-pruning C++ DFS and an independently written Python big-integer DFS reconstruct the interface algebra separately and agree through budget 10:

\[
M_7(0..10)=5,5,9,9,13,13,16,16,20,20,24.
\]

They also agree exactly on every recursive node count:

```text
31, 85, 349, 1231, 4573, 17143,
62875, 227113, 827785, 2945461, 10465987.
```

### 3.2 Seam-normalized meet in the middle

Suppose a chain is split after `L_1` macros, with next break state `z`. Relabel symbols so that `z` becomes `0123456`. The prefix support is transported by the same relabelling, and the suffix becomes an ordinary root-normalized chain. Therefore the original chain can exist only if one normalized prefix mask is disjoint from one suffix mask.

For each required segment length and exact segment budget, the verifier enumerates every chain, deduplicates support masks, and checks the complete Cartesian join. No state compression beyond exact mask equality is used.

For budgets 11 through 20 the C++ verifier checks **48 unique joins and 794,286 unique-join mask pairs**, with zero disjoint pairs. The execution log retains one repeated 72-pair diagnostic run; including that diagnostic gives the historical execution total 794,358, but it is not a 49th mathematical join. An independent Python implementation reproduces every tight case through budget 19; budget 20 is also independently reached by a coarser seam bound followed by an exhaustive continuation refinement.

### 3.3 Exact budget 21

To exclude a length-42 chain of budget 21, split it `21 + 21`. Since `M_7(9)=20`, each half needs budget at least 10. The only allocations are

```text
(10,10), (10,11), (11,10).
```

The C++ seam verifier checks all three:

```text
293,568 deduplicated mask pairs
0 disjoint pairs
```

A separately written Python continuation search explores 173,905 nodes and independently excludes length 42. It constructs and validates a length-41 witness in 21,818 nodes. This search is not literally unpruned: it uses a remaining-length upper-bound cut derived only from capacities already established through budget 20 (with the budget-21 entry supplied by their conservative partition closure). The cut is therefore non-circular with respect to the `M_7(21)` conclusion.

Hence

\[
\boxed{M_7(21)=41}.
\]

### 3.4 Final exact table

\[
\begin{array}{c|rrrrrrrrrrrr}
G&0&1&2&3&4&5&6&7&8&9&10&11\\\hline
M_7(G)&5&5&9&9&13&13&16&16&20&20&24&24
\end{array}
\]

\[
\begin{array}{c|rrrrrrrrrr}
G&12&13&14&15&16&17&18&19&20&21\\\hline
M_7(G)&27&27&31&31&34&34&36&38&40&41.
\end{array}
\]

Explicit witnesses are validated at every strict increase. Their gap sequences, class counts, and SHA-256 hashes are printed by `a7_capacity_refine.py` and `a7_m21_refine.py`. The former hardcodes the displayed table and checks it against the seam receipts while validating lower-bound witnesses; it is **not** a standalone derivation of the table.

---

## 4. The partition-closure one-chain bound

The exact table through 21 yields a much stronger large-budget bound than the previous chunk and support estimates.

For `1 <= k <= 41`, define `r(k)` to be the certified minimum gap required by a consecutive `k`-macro subchain:

\[
r(k)=\min\{g:M_7(g)\ge k\}
\]

for `k <= 41`. For length 42 we use only the sufficient certified statement

\[
r(42)\ge 22,
\]

because `M_7(21)=41`. No equality claim about the true minimum gap for length 42 is needed or made.

Now define recursively

\[
D(0)=0,
\qquad
D(L)=\max_{1\le k\le\min(42,L)}\bigl(r(k)+D(L-k)\bigr).
\tag{2}
\]

Every term in the maximum is valid: partition a chain after its first `k` macros. The first piece costs at least `r(k)`, and induction gives cost at least `D(L-k)` for the remainder. Thus every length-`L` chain costs at least `D(L)`.

Define the **conservative partition-closure cap**

\[
W(g)=\max\{L:D(L)\le g\}.
\]

Then `M_7(g) <= W(g)` for every `g`. Values of `W` are exact values of this derived cap, not claims that the underlying large-budget capacity equals them. The decisive cap values are

\[
\begin{array}{c|rrrrrrrrrrrrr}
g&21&30&36&38&42&48&54&60&62&63&64&65&66\\\hline
W(g)&41&61&71&75&82&95&106&117&120&122&124&125&130.
\end{array}
\]

The final cap value `W(66)=130` has a four-piece human-readable certificate. Any 131-macro chain may be partitioned into pieces of lengths

\[
42+42+41+6=131.
\]

Those pieces require respectively

\[
22+22+21+2=67
\]

gap units. Therefore

\[
\boxed{M_7(66)\le130}.
\]

No linear-programming or black-box optimizer is used; equation (2) is a few-line integer dynamic program, independently reimplemented in the bundle.

Let `F_c` henceforth denote max-plus convolution of this conservative cap `W`, so it remains a safe upper bound for `c` exact chains.

---

## 5. First reduction of the entire `delta=11` level

The verifier enumerates the deliberately enlarged universe

\[
0\le l\le11,
\quad e=11-l,
\quad 0\le s\le6l,
\quad 0\le j\le e,
\quad 0\le\beta\le j.
\]

For each branch and every possible exceptional-portfolio size `h`, it tests (1). Only **62** over-generated branches survive. Their surplus distribution is

```text
s=0:25, s=1:8, s=2:8, s=3:7, s=4:7, s=6:7.
```

No `F1`, `F2`, or `beta <= s-1` filter is used. In particular, the computation itself eventually eliminates every positive-beta branch.

---

## 6. Blockwise intervalization outside the genuinely hard portfolio

The ordinary master theorem removes every fragmented component, even a split singleton loop whose individual blocks are perfectly valid interval macros. At `delta=11` that loses too much. The following refinement restores exactly that discarded relation.

### 6.1 Hard components

Call a component **hard** when it is cyclic, or when it is both multi-loop and multi-block. Every block outside the hard portfolio is intervalizable:

- a one-block incidence tree is an interval macro by the imported clean-component theorem;
- a multi-block singleton component has no improper transition, and each proper block is a contiguous interval on its six-generator loop cycle.

Let

```text
q_A = sum of q_H over hard components
h_A = number of hard components
K   = q_A + h_A = number of hard block occurrences.
```

The global intervalized budget is

\[
\Gamma=\Delta+6q=6(\delta-\beta-x)-s.
\]

Removing the hard block occurrences leaves

\[
N=B-K
\]

interval macros in at most

\[
1+x+K
\]

exact chains, with budget at most

\[
G=\Gamma-6q_A.
\]

Hard deficiency is set to zero here; this enlarges the remaining budget and is therefore the safe direction. Hence every actual branch must admit integers `q_A,h_A` satisfying

\[
0\le q_A\le q,
\]

\[
\mathbf 1_{\beta+q_A>0}\le h_A\le\min(s-\beta,\beta+q_A),
\]

and

\[
\boxed{B-(q_A+h_A)
\le
F_{1+x+q_A+h_A}(\Gamma-6q_A).}
\tag{3}
\]

The upper bound on `h_A` is elementary. Every hard component has at least two loops, so it consumes at least one `m_H-1` surplus unit; cyclic rank contributes another total `beta`; and every hard component must carry at least one unit of `beta` or `q_A`.

### 6.2 Only fourteen equality branches remain

Applying (3) to the 62 master survivors leaves exactly **14** branches, seven copies of each of two base fibers.

For `s=4` the only possible hard summary is

```text
q_A=4, h_A=4, K=8, G=38, N=119,
F_9(38)=120.
```

For `s=6` the only possibilities are

```text
q_A=4, h_A=4, K= 8, G=36, N=117, F_9 (36)=117
q_A=5, h_A=5, K=10, G=30, N=115, F_11(30)=115
q_A=6, h_A=6, K=12, G=24, N=113, F_13(24)=113.
```

The seven copies differ only in the exchange between physical extra loops and split singleton components; the block count and intervalized budget are identical within each base fiber.

Every hard component is forced to be **full**. Spending even one deficiency unit lowers the four capacities to

```text
F_9 (37)=117 <119
F_9 (35)=113 <117
F_11(29)=111 <115
F_13(23)=109 <113.
```

This fact licenses the final endpoint argument.

---

## 7. The full-endpoint tax

Consider one of the interval-macro runs immediately before a full hard block. Suppose the run has length `L` and gap budget `g`, and the hard block has virtual input state `z`.

Because the hard component is full, its boundary loop `Lambda(z)` contains all six of its incidences. It is class-disjoint from every component in the preceding run. The actual block boundary is exact weight three, so appending the relaxed full macro `(z,0)` to the run preserves both the port equation and class disjointness.

Therefore

\[
L+1\le M_7(g)\le W(g),
\]

and every nonempty pre-hard run obeys

\[
\boxed{L\le W(g)-1.}
\tag{4}
\]

An empty run contributes zero. We therefore use the safe upper envelope

\[
E(g):=\max(0,W(g)-1).
\]

This is a convenient envelope for both empty and nonempty regions, not an equality asserting that every region attains that value.

If there are `K` hard block occurrences, there are `K` possibly empty pre-hard regions and one final untaxed suffix. Let

\[
T_K(G)
=
\max\left\{
W(g_0)+\sum_{i=1}^K E(g_i):
\sum_{i=0}^K g_i\le G
\right\}.
\tag{5}
\]

This is another tiny max-plus dynamic program. For the four surviving hard summaries,

\[
\begin{array}{c|c|c|c}
K&G&N&T_K(G)\\\hline
8&38&119&112\\
8&36&117&109\\
10&30&115&105\\
12&24&113&101
\end{array}
\]

In every row `N > T_K(G)`. Thus all fourteen branches are impossible.

The endpoint tax does not inspect hard-component ports, loop counts, or internal kernels. It uses only a necessary boundary fact: a full hard component contributes an appendable full boundary macro. This is why no exceptional-component catalogue or continuation abstraction enters the proof.

---

## 8. Conclusion

Every over-generated branch at `delta=11` is eliminated:

```text
full confinement over-generation
    -> 62 master-capacity survivors
    -> 14 blockwise-intervalized equality branches
    -> 0 after the full-endpoint tax.
```

The bundle now ships a definition-only receipt for the ordinary master-capacity eliminations at `delta=8,9,10`. It checks the deliberately enlarged `0 <= beta <= j` universe and obtains minimum kill margins 27, 16, and 5 respectively. In particular, the formerly cited `delta=8` branch `(e,l,s,j,beta)=(0,8,0,0,0)` has `kappa=128` against the conservative cap `W(48)=95`, so it fails by 33 rather than by one. Together with the preceding lower rungs, no path has `delta <= 11`. Since

\[
\operatorname{length}=5884+\delta,
\]

we obtain

\[
\boxed{a(7)\ge5884+12=5896}.
\]

---

## 9. Evidence and reproduction

The replay bundle contains:

- `a7_macro_chain.cpp`: literal no-pruning C++ DFS through budget 10;
- `crosscheck_macro_chain.py`: independent Python reconstruction through budget 10;
- `a7_mitm_verify.cpp`: exact seam-normalized mask join verifier;
- `run_a7_mitm_tight.py`: all 48 unique budget-11-to-20 joins, plus one separately labelled repeated diagnostic;
- `a7_mitm_independent_grouped.py`: independent Python seam implementation;
- `a7_capacity_refine.py`: receipt cross-check for the frozen table and explicit witnesses through budget 20, not a standalone table derivation;
- `run_a7_m21_mitm.py`: the three exact budget-21 C++ joins;
- `a7_m21_refine.py`: independent Python exclusion of length 42 and a length-41 witness, using a non-circular remaining-length cut derived from established budget-20 capacities;
- `verify_a7_lower_levels.py`: independent ordinary-master receipt for `delta=8,9,10`;
- `verify_a7_5896.py`: primary global arithmetic/structural verifier for `delta=11`;
- `crosscheck_a7_5896.py`: independent implementation of the partition closure, branch enumeration, hard-portfolio reduction, and endpoint tax;
- `A7_DELTA12_FRONTIER.csv`: the 332 scalar/portfolio branches left by the same machinery at the next level;
- successful logs, an audit script, and a SHA-256 manifest.

The frozen audit verifies:

```text
base table and node counts agree across C++ and Python
48 unique C++ seam joins / 794,286 unique-join pairs through budget 20, with the repeated 72-pair diagnostic identified separately
42 tight joins reproduced case-by-case by independent Python
3 additional C++ seam joins at budget 21
independent Python proof and witness for M_7(21)=41
exact M_7(0..21)
independent receipts for the ordinary master-capacity kills at delta=8,9,10
two independent global arithmetic implementations at delta=11
0 branches at delta=11
332 branches in the next delta=12 frontier
```

The decisive gain over the `5895` bundle is not merely one more table entry. `M_7(21)=41` yields the conservative partition-closure cap `W(66)=130`, and the full-endpoint tax turns the remaining capacity equalities into strict contradictions.

### Status and release quarantine

The `a(7) >= 5896` statement remains conditional on the inherited `n`-uniform first-occurrence/defect/confinement, clean-component, and master-capacity mathematics. The accompanying six-symbol work explicitly records its own end-to-end certification as conditional, including unresolved conformance and continuation-soundness obligations and a contested dependency question. Bundle v2 does not remove that inherited conditionality.

Accordingly, this package is a corrected, replayable theorem-candidate artifact, not a referee-grade unconditional release. Keep the claim quarantined until an independent reviewer reruns the package, preferably on separate hardware, and reviews the inherited abstract layer.
