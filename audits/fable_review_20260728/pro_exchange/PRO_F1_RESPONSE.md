# Verdict
**Task 1 lands in outcome 1 for both lemmas.**
1. `lemma:pro-reset`, g <= 4(1+h+eta), and hence F1: Delta+delta >= 5, follows from **P1, P2, P4, P5, P6 and elementary ribbon-graph bookkeeping**.
2. `lemma:block-packet`, sum_{H good} t_H <= 4(1+h+eta), follows from the same premises.
3. **Neither derivation consumes G1.** The only place where the old prose seemed to need a multi-loop Q-chain is a direct exact-weight-3 boundary between distinct reset-good components. That boundary is covered literally by **P4**, with **P5** supplying the loop-level uniqueness explanation.
4. The warning witness causes no problem. The proof never claims that different cuts of the same split component lie in one P-orbit, one Q-orbit, or one linearized phase chain. Its different cut-state orbits are joined by deliberately artificial spanning-tree edges and paid for by (t_H - 1).
5. All eight stated F1-only cells remain closed, over their entire beta-fibres.

This replaces the compressed argument currently in Appendix C and resolves the ambiguity recorded in §9.4. The paper presently distinguishes the verified finite facts from an allegedly unproved general chain relation; the reconstruction below shows that the surviving reductions require only the boundary-local fact supplied by P4/P5.

---
# Task 1 — independent derivation of BP and F1

## Claim 1. Routing bookkeeping
For each component H, let:
* t_H be the number of maximal weight-2 blocks belonging to H;
* r_H be the number of chronological runs of those blocks;
* H be **reset-good** when beta_H = 0 and every loop vertex of H has degree 5;
* h be the number of reset-bad components;
* g = kappa - h be the number of reset-good components.

Use the exact decomposition
    eta = e - beta = eta_conn + eta_int + eta_rev.        (1)
Here:
* eta_conn is the sum of (w-3) over component-crossing jumps;
* eta_int is the sum of (w-2) over jumps staying in one component;
* eta_rev is the fragmentation/revisit term. **[P6]**

Let X be the number of component changes in the chronological block word. That word has exactly sum_H r_H component runs, hence
    X + 1 = sum_H r_H.        (2)
By the coordinate identity eta_rev = X - kappa + 1,
    eta_rev = sum_H r_H - kappa = sum_H (r_H - 1).        (3)
This uses the fact that there are kappa components. **[P6; elementary counting]**

Within H, the quantity t_H - r_H counts block boundaries at which the same component occurs on both sides. Because the blocks are maximal weight-2 blocks, every such boundary has weight at least 3, and so contributes at least 1 to eta_int. Therefore
    sum_H (t_H - r_H) <= eta_int.        (4)
**[P6; definition of a maximal block]**

No port or orbit assertion has entered yet.

---
## Claim 2. A reset-good component has one proper ribbon cycle
Fix a reset-good component H.

### 2.1 Improper weight-2 transitions are impossible
Suppose an improper skip occurs inside H. For the appropriate generator y, its two loop vertices are genLoop(y), genLoop(shift y). By P2, those two loops share exactly two rotation classes. Since H is reset-good, both loop vertices are full, so all four incidences between the two loops and the two common classes occur in D(P). They form an alternating 4-cycle.
That contradicts beta_H = 0. Hence every weight-2 transition inside H is proper. **[P2; P6]**

### 2.2 The proper transitions form one boundary cycle
Because H is connected and beta_H = 0, its incidence graph is a tree. **[P6]**
Equip the class and loop vertices with their natural cyclic orders from the proper-successor system. A ribbon tree has exactly one boundary component:
* the one-edge ribbon tree has one boundary cycle;
* attaching a leaf edge inserts the two new darts into the existing boundary cycle;
* it cannot create a second boundary component;
* deleting leaves inductively reduces any tree to the one-edge case.
Thus the proper-successor permutation on H's incidences is one cycle. **[Elementary ribbon-graph theory]**
By §2.1, every within-block weight-2 traversal follows that proper boundary cycle. Therefore the t_H chronological blocks of H are t_H nonempty intervals obtained by cutting a single cyclic tour.

### 2.3 Cut states
Choose the physical exit state of each block as its cut state, and let Z_H be the resulting set. A cyclic tour divided into t_H nonempty intervals has exactly t_H cuts, so
    |Z_H| = t_H.        (5)
The covering path is simple, so two distinct block exits cannot be the same permutation. Hence all states in Z := union over good H of Z_H are pairwise distinct, even when the blocks belong to different components. **[P6: simple-path setting]**
Crucially, nothing here says that the states in Z_H lie in one P-orbit or one Q-orbit.

---
## Claim 3. A direct exact-weight-3 good-to-good boundary preserves the Q-orbit
Consider two chronologically adjacent blocks belonging to **distinct** reset-good components. Let z be the source block's exit cut state and z' the virtual input cut state of the target block.
Suppose their boundary has exact weight 3.
1. Since the components are distinct, their full boundary loops share no rotation class: a shared selected class vertex would connect the two components in D(P). **[P6]**
2. The port equation places both boundary loops among the six loops incident with the same oriented triple. P5 says that the unique class-disjoint candidate is the same-marker mate; every cross-marker candidate shares at least one class. **[P5]**
3. P4 checks the complete cut-state universe: every exact-weight-3 good-to-good pair having class-disjoint boundary-loop incidence satisfies z' = Q(z), with zero exceptions, including arbitrary multi-loop reset-good components. **[P4]**
Consequently,
    [z']_Q = [z]_Q.        (6)
This is the only multi-loop port assertion needed below.
There is no assertion about a weight-3 boundary whose two blocks belong to the **same** component. Such a boundary is charged to eta_int, rather than declared to preserve phase.

---
## Claim 4. The auxiliary phase graph is connected with at most h + eta edges
For each reset-good H, let Omega_H := { [z]_Q : z in Z_H }, Omega := union over good H, m := |Omega|.
Construct an undirected multigraph G_ph on vertex set Omega.

### 4.1 Type E1: within-good-component edges
For each reset-good H, add an arbitrary spanning tree on Omega_H. It uses at most |Omega_H| - 1 <= t_H - 1 edges. **[Elementary graph theory]**
These are bookkeeping edges. They are **not** claims that the cuts are related by physical Q-transitions.

### 4.2 Type E2: bad-corridor edges
A bad corridor is a maximal nonempty chronological interval made entirely of reset-bad blocks. Whenever such a corridor is flanked by good blocks, add one edge between the phase orbit immediately before the corridor and the phase orbit immediately after it.
Endpoint corridors need no edge.

### 4.3 Type E3: long direct good-to-good edges
For every direct boundary between distinct good components of weight at least 4, add one edge between its endpoint Q-orbits, unless they are already equal.
A direct exact-weight-3 boundary needs no edge by Claim 3. **[P4; P5]**

### 4.4 Connectivity
Delete all bad blocks from the chronological block word and scan the remaining good blocks from left to right.
For two consecutive retained good blocks:
1. If they belong to the same component, their phases are connected by that component's E1 tree.
2. If they belong to distinct components and are directly adjacent at weight 3, their phase vertices are equal by Claim 3. **[P4; P5]**
3. If they belong to distinct components and are directly adjacent at weight at least 4, E3 connects them.
4. If bad blocks intervene, they form one bad corridor and E2 connects the flanking phases.
These cases are exhaustive. Every Omega_H is internally connected by E1, so every vertex of Omega is reached. Therefore G_ph is connected.        (7)
**[P4; P5; elementary induction over the block word]**

### 4.5 Edge accounting
The E1 edges satisfy
    |E1| <= sum_{H good} (t_H - 1) = sum_{H good} (t_H - r_H) + sum_{H good} (r_H - 1) <= eta_int + eta_rev^good.        (8)
The final inequality is Claim 1. **[P6]**
The number of bad corridors is at most the total number of bad-component runs:
    |E2| <= sum_{H bad} r_H = h + sum_{H bad} (r_H - 1) = h + eta_rev^bad.        (9)
**[P6; elementary counting]**
Every E3 edge comes from a component-crossing boundary of weight at least 4, and that boundary contributes at least 1 to eta_conn. Hence
    |E3| <= eta_conn.        (10)
**[P6]**
Combining (8)-(10),
    |E(G_ph)| <= h + eta_rev + eta_int + eta_conn = h + eta.        (11)
**[P6]**
A connected graph on m vertices has at least m - 1 edges, so
    m - 1 <= h + eta,  or  m <= 1 + h + eta.        (12)
**[Elementary graph theory]**
If there are no good components, m = 0 and all subsequent inequalities are vacuous.

---
## Claim 5. Block-packet inequality BP
By Claim 2, all good-block cut states are pairwise distinct and
    |Z| = sum_{H good} t_H.        (13)
Every Q-orbit contains exactly four permutations. **[P1]**
Since Z occupies m such orbits,
    |Z| <= 4m.        (14)
Using Claim 4,
    sum_{H good} t_H <= 4m <= 4(1 + h + eta).        (BP)
This proves lemma:block-packet using P1, P2, P4, P5 and P6.

### Scope audit
* Arbitrary numbers of loops in a good component: covered by P4.
* Arbitrary numbers of blocks t_H: covered by the E1 spanning tree.
* Interleaving of a good component's blocks: allowed.
* Cut states in different P-orbits or Q-orbits: allowed.
* Canonical-only lemma H2': **not used**.
* pro-L3: **not used**.
* G1: **not used**.

---
## Claim 6. General reset inequality and F1
Every good component has at least one block, so
    g <= sum_{H good} t_H.        (15)
Combining with BP gives
    g <= 4(1 + h + eta).        (R1)
Therefore
    kappa = h + g <= h + 4(1 + h + eta) = 5h + 4(eta + 1).        (R2)
**[BP; elementary algebra]**
A reset-bad component is deficient, cyclic, or both. Let h_D count components with positive local deficiency and h_C count components with positive cycle rank. Then
    h <= h_D + h_C.        (16)
The exact component grading gives sum_H d_H = Delta, sum_H beta_H = beta. Hence h_D <= Delta and h_C <= beta, so
    h <= Delta + beta.        (17)
**[P6]**
The component gradings and the exact partition of deficiency are part of the paper's current component-transfer system.
Using eta = e - beta,
    kappa <= 5(Delta + beta) + 4(e - beta + 1) = 5 Delta + beta + 4e + 4.        (18)
**[P6]**
The coordinate identities give
    kappa = v - s + beta = (24 + l) - (5l - Delta) + beta = 24 - 4l + Delta + beta.        (19)
**[P6]**
Comparing (18) and (19),
    24 - 4l + Delta + beta <= 5 Delta + beta + 4e + 4,
so
    20 <= 4(Delta + e + l).
Since delta = e + l,
    Delta + delta >= 5.        (F1)
No canonical normal form or canonical-only lemma occurs anywhere in this derivation.

### The stronger BP refinement
Let J_good := sum_{H good} (t_H - 1) = sum_{H good} t_H - g.
Using BP, g = kappa - h, h <= Delta + beta, and the identities above,
    J_good <= 4(1 + h + eta) - (kappa - h) = 4 + 5h + 4 eta - kappa <= 4(Delta + delta - 5).        (20)
Thus ordinary F1 is the consequence J_good >= 0.

---
## Claim 7. Premise dependency audit
| Premise | Role |
| ------- | ---- |
| **P1**  | Four states per Q-orbit; converts occupied orbit count into block/component capacity. |
| **P2**  | Excludes improper weight-2 transitions inside reset-good components. |
| **P3**  | **Not used in BP or F1.** It belongs to the subsequent four-full wall. |
| **P4**  | Carries the arbitrary multi-loop case at direct exact-weight-3 boundaries. This is the formerly contested step. |
| **P5**  | Identifies the unique class-disjoint same-marker boundary-loop candidate and rules out cross-marker candidates. |
| **P6**  | Simple path, component definitions, exact eta-decomposition, exact component gradings, confinement and coordinate identities. |
| **H2'** | **Not used.** |
| **G1**  | **Not used. No [CONSUMES G1] step exists.** |
P4 is logically strong enough to give Claim 3 directly. P5 remains valuable because it supplies a human-checkable explanation of why the finite universe has a unique legal target rather than merely reporting the target table.

---
# The eight F1-only cells
For each cell, delta = e + l and Delta = 5l - s. F1 eliminates the whole cell whenever Delta + delta < 5, independently of j, beta, q, ports, or canonicality.
| Cell (e,l,s,j) | delta | Delta | Delta+delta | Covered? |
| -------------- | ----: | ----: | ----------: | -------- |
| (2,1,4,2)      |     3 |     1 |           4 | **Yes — contradiction to F1** |
| (2,1,5,2)      |     3 |     0 |           3 | **Yes** |
| (3,1,5,1)      |     4 |     0 |           4 | **Yes** |
| (3,1,5,2)      |     4 |     0 |           4 | **Yes** |
| (3,1,5,3)      |     4 |     0 |           4 | **Yes** |
| (2,2,10,1)     |     4 |     0 |           4 | **Yes** |
| (2,2,10,2)     |     4 |     0 |           4 | **Yes** |
| (1,3,15,1)     |     4 |     0 |           4 | **Yes** |
All eight are closed by the reconstructed proof, over every allowed beta-branch.

---
# Task 2 — prune-monotonicity schema
Theorem 8.1 says that initialization completeness, forward simulation and acceptance completeness turn an empty abstract language into a proof that U(C) is empty.
The paper's present O6 wording says that every dropped record must have empty continuation. That is sufficient for dead-state prunes, but it is **too narrow as a general schema**: a sound subsumption prune may drop a record with nonempty continuation because a retained record carries all of those continuations.
The correct invariant is:
> A prune may remove carriers, but it may not remove **every carrier of any live concrete continuation**.

## Claim 8. Carrier-monotonicity theorem
Fix a cell C, a prune site s, and the record space A_s.
For a raw partial object u, let:
* Cont(u) be its concrete completions to members of U(C);
* Cont#_s(a) be the abstract accepting continuations represented from record a;
* u <|_s a mean that a **carries** u: the concrete continuations of u are mapped into Cont#_s(a), in the sense of Definition 5.14.
The current paper already uses this continuation-carrying semantics rather than exact abstraction congruence.
Call u **live** when Cont(u) is nonempty.
Let a prune be a frontier operator Pi_s : P(A_s) -> P(A_s), Pi_s(F) subset of F.
This allows deduplication and subsumption, which cannot in general be represented by a unary predicate on individual records.

### Exact prune obligation PM
The prune is **carrier-monotone** when, for every frontier F that can reach the site and every live raw partial object u,
    (exists a in F : u <|_s a)  ==>  (exists b in Pi_s(F) : u <|_s b).        (PM)
A stronger, convenient local form is:
    a in F \ Pi_s(F), u <|_s a, Cont(u) nonempty  ==>  exists b in Pi_s(F) : u <|_s b.        (PM')

### Theorem
Suppose:
1. the unpruned engine satisfies S1-S3 of Theorem 8.1;
2. every non-prune expansion exhaustively realizes the corresponding Step relation;
3. every production prune satisfies PM at its site;
4. the final emptiness calculation exhausts every retained record.
Then U(C) nonempty ==> L_pruned(C) nonempty. Consequently, L_pruned(C) empty ==> U(C) empty.

### Proof
Assume u* in U(C). By S1, the initial raw segment of u* has a carrier in Init. Induct over expansion and prune sites.
* At an expansion site, S2 ensures that a carrier of the current raw prefix has a reachable carrier of the next raw prefix.
* At a prune site, PM ensures that if the incoming frontier carries the live prefix, the retained frontier still contains some carrier of it.
Thus after every stage, the current prefix of u* has at least one retained carrier. At completion, S3 says the complete object is carried into an accepting abstract continuation. Hence an accepting retained record exists. Therefore the pruned language is nonempty. Contraposition proves the zero verdict. QED

### Composition condition
It is not enough to prove a prune safe only on the frontier produced by an earlier, obsolete implementation. PM must hold:
* for every possible incoming frontier; or
* for a precisely characterized invariant class containing every frontier produced by the preceding production stages.
This is what makes arbitrary compositions of certified prunes safe.

---
## Claim 9. Sufficient condition I — subsumption or dominance
A subsumption prune is safe if, for every dropped a in F, there is a record b in the **final retained frontier** such that
    Cont#_s(a) subset of Cont#_s(b).        (SUB)
Then any raw partial carried by a is also carried by b, so PM' holds.

### What must be proved
The inclusion must be against the **full state consumed downstream**, not merely the convenient projection used as a deduplication key. The proof must account for every field read by any later: transition; port or mask compatibility test; unused-loop or unused-class test; resource calculation; chronology or block-role constraint; canonical-order obligation; acceptance predicate; subsequent prune.
Equality of selected-edge masks, for example, is not sufficient if later behavior also depends on ports, chronology, unused targets, or skip obligations.

### Standard simulation proof
A relation a <= b proves SUB when:
1. a and b occur at the same semantic site;
2. if a is accepting, b is accepting;
3. every downstream transition a -> a' has a matching transition or transition sequence b ->* b' with a' <= b';
4. all terminal constraints and emitted completion labels are preserved.
Induction on remaining search depth then proves continuation-language inclusion.

### Antichain implementation obligation
When the code repeatedly deletes dominated records, it must prove that every dominance chain terminates at a record retained after the **whole pass**. A dropped a dominated by another record that is itself later dropped does not suffice unless transitivity reaches a final kept dominator.

---
## Claim 10. Sufficient condition II — proved invariant
Let I_s(a) be a predicate on the full record. An invariant prune Pi_s(F) = { a in F : I_s(a) } is safe if
    Cont(u) nonempty AND u <|_s a  ==>  I_s(a)        (INV)
for every raw partial u in the scope of U(C). Then a record violating I_s cannot carry a surviving witness, so removing it satisfies PM.

### Important interaction qualification
Proving only I_s(alpha(u)) for the original abstraction is not enough after an earlier subsumption or quotient step: the replacement carrier might not literally equal alpha(u).
One must prove either: INV for **every carrier**, as written; or that every earlier replacement preserves I_s; or that this invariant prune occurs before any such replacement.
This is the prune-level form of the projection-before-composition failure.

---
## Claim 11. Sufficient condition III — monotone resource bound
Let records carry a resource lower bound LB(a) in an ordered resource space, and let every member of U(C) satisfy the cap K. Suppose
    u <|_s a  ==>  every completion of u has final resource at least LB(a).        (LB1)
Then LB(a) > K ==> a carries no live u, so dropping a is safe.
For the common used + unavoidable_remaining form, prove: LB(a) = used(a) + need(a), where:
1. used does not overstate resource already consumed;
2. need is a lower bound for **every** completion, not merely the best completion found by a heuristic;
3. no later operation can refund a unit omitted from the accounting;
4. the cap K applies to every object in the exact cell scope;
5. the code comparison, including strict versus non-strict inequality, matches the theorem.
The dual capacity form is equally valid: achieved(a) + UB_remaining(a) < target, provided the upper bound applies to every downstream continuation.
Semantically, a bound prune is an invariant prune with invariant "the remaining resource constraints are feasible," but its proof obligations are specialized enough to audit separately.

---
# Per-prune proof checklist
Each production prune needs the following completed record.
1. **Identity and scope**: prune ID; source file, function and line range; cells, beta-branches and canonical/metric scope; exact stage before and after the prune.
2. **Full state**: every field of an incoming record; every field read by later transitions, joins, prunes and acceptance; omitted or recomputed fields and the theorem justifying omission.
3. **Exact implementation predicate**: code-level keep/drop condition; tie-breaking and iteration order; whether it acts on individual records, groups, hash buckets or whole frontiers.
4. **Category**: SUB / INV / BND / or a separate direct proof of PM.
5. **Mathematical claim**: SUB: Cont#(a) subset Cont#(b); INV: every live carrier satisfies I; BND: every completion violates the proved cap; direct: the exact PM statement.
6. **Proof**: all hypotheses and scope conditions; same-site condition for dominance; final-kept dominator, not a temporary record; no circular reliance on the prune being justified.
7. **Composition**: incoming-frontier invariant; earlier normalizations or quotients; later prunes whose predicates might distinguish the supposedly dominated records; proof that changing prune order cannot invalidate the argument, or a declaration that the proof is tied to the production order.
8. **Finite checker, where used**: exact independently specified universe; expected universe size; generator does not itself apply the prune under test; full-record comparison rather than projected-key comparison; all dominance pairs or all dropped records checked; expected counts, hashes and boundary cases.
9. **Implementation conformance**: theorem predicate and code predicate compared mechanically where possible; strict/non-strict inequalities; integer overflow, sentinel values and None/unknown behavior; cache keys include all future-relevant state.
10. **Conclusion**: a displayed PM or PM' implication; evidence tier and artifact hash; reviewer identity or independent implementation, where available.

---
# Fill-in instantiation template
[verbatim template block — see original; PRUNE CERTIFICATE form with Identity/Scope/Schema/Behavior/Category/Carrier semantics/Claim/Proof/Finite verification/Verdict sections]

---
# Task 3 — G1 proper

## Claim 12. The well-typed full/full boundary theorem is already proved
There are two different statements that have been called "the Q-chain theorem."
The correct boundary-local statement is:
> Let z be the exit cut state of a block in a full component, and z' the virtual input cut state of the next block. If the blocks belong to distinct full incidence components and their boundary has exact weight 3, then z' = Q(z).
This statement is valid for arbitrary component size and does not require the components to be stars, trees, one-block, or canonical.

### Direct derivation from P5
Write z = abcdef. Then O(z) = def, Lambda(z) = a:[bcdef] = a:[defbc]. **[P6]**
The exact weight-3 port equation gives I(z') = def. **[P6]**
The two boundary loops are full and belong to distinct components. Therefore they are class-disjoint: any common class would connect their components. **[P6]**
Among the six marked loops through the oriented triple def, P5 says that the unique class-disjoint candidate is the same-marker mate of a:[defbc], namely a:[defcb]. **[P5]**
Write z' = x1 x2 d e f x6. The condition Lambda(z') = a:[defcb] forces x1 = a, x2 = b, x6 = c. Hence
    z' = abdefc = Q(abcdef) = Q(z).
**[P5; P6; direct coordinate calculation]**
P4 independently verifies exactly this conclusion over the complete arbitrary-multi-loop reset-good cut-pair universe, with zero exceptions. **[P4]**
Thus the old "star-only" limitation came from the way the checker was originally described, not from the mathematics of the boundary. Component topology never enters the local argument.

---
## Claim 13. What is not true
For a full component occupying multiple chronological blocks, there is generally no single component-level input/output transfer state.
The frozen witness in the brief demonstrates why: one full multi-loop incidence tree; one proper ribbon cycle; two chronological intervals of lengths 6 and 4; cut states in different P-orbits.
Therefore the following stronger linearization must not be restored:
> "All cuts of a split full component belong to one phase orbit," or "a split full component can be contracted to one global T_0 = id macro."
The boundary-local theorem says nothing of that kind. At a same-component weight-3 splice, the two boundary loops need not be class-disjoint, P5 does not force the same-marker mate, and no Q-transition is asserted. The splice is instead charged to eta_int and represented by an E1 bookkeeping edge.
So the correct resolution is not to prove a global linearized G1. It is to replace it with the boundary-local theorem above.

---
## Claim 14. One-block full multi-loop components do have identity transfer
Suppose a full component H occupies one block.
1. If beta_H = 0, P2 excludes improper skips. **[P2]**
2. pro-L3 says that a one-block skip-free component with local deficiency d_H is an interval macro with exit P^{d_H}(z), without requiring locality or an additional beta_H = 0 hypothesis. **[P6]**
3. Since H is full, d_H = 0, so its exit is P^0(z) = z.
Thus an arbitrary multi-loop full tree occupying one block has identity transfer, and an exact-weight-3 boundary to the next full component gives Q(z) by Claim 12.
This proves the one-block multi-loop Q-chain used by the clean-chain/F2 route without H2' and without G1.

---
## Claim 15. The full port theorem is now complete in the needed scope
For a chronological run of distinct full components joined by exact weight-3 boundaries: z_{i+1} = Q(z_i) by Claim 12. **[P5; P4]**
Therefore z_{i+r} = Q^r(z_i). Since Q^4 = id, a fifth cut state would repeat the first. **[P1; simple path]**
P3 supplies the independently verified support version: after four full components, the six candidate incoming loops overlap the used classes in profile (3,3,5,5,5,5), so a fresh full, class-disjoint continuation is impossible. **[P3]**
This applies to arbitrary multi-loop full components at the actual boundaries. It is sufficient for the search-free a(6) >= 869 route and for the full-run arguments downstream.

---
# Recommended package edits
## §9.4
Replace the contested paragraph with two separate statements:
1. **Boundary-local full/full port lemma — proved.** At every exact-weight-3 boundary between distinct full components, z' = Q(z). Proof: P5 plus the coordinate calculation; P4 is the exhaustive arbitrary-multi-loop audit.
2. **No split-component phase linearization.** Different blocks of one split full component need not have orbit-aligned cut states. No such statement is used by F1 or BP.
## Dependency rows
* lemma:pro-reset depends on P1, P2, P4/P5 and the routing identities.
* lemma:block-packet depends on the same rows.
* gap:port-theorem-sketch should be retired or split: boundary-local relation **proved**; global split-component contraction **false in its natural linearized form and non-load-bearing**.
## O6
Replace the general wording "every dropped record has empty continuation" with:
> Every prune preserves at least one continuation-sound carrier of every live concrete partial object.
Then record dead-state, invariant, bound and subsumption prunes as instances of the carrier-monotonicity theorem.

---
# Final status
* **§9.4 contested mathematical status: discharged.**
* **F1-only eight-cell closure: preserved in full.**
* **BP: proved independently from P1-P6.**
* **G1 consumption: none.**
* **Boundary-local multi-loop Q-theorem: proved; P4 independently verifies it.**
* **Prune schema O6: proved at the theorem level.**
* **O6 production instances: still require the engineering prune inventory and one completed certificate per prune.**
* **O4 and O5 are untouched by this argument and remain separate conformance obligations.**
