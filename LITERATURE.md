# Literature review for a certificate-backed proof that \(a(6)=872\)

**Checked:** 28 July 2026

**Scope:** priority, attribution, novelty, computational-proof precedent, artifact design, venues, and OEIS procedure

## Executive finding

The proposed result would be the first **complete and reproducible proof** that
\[
a(6)=872,
\]
but it would not be the first public assertion of that equality, nor the first lower bound above 867.

Three earlier items must be distinguished.

| Date | Claim | Status on 28 July 2026 | Independent checking | Priority consequence |
|---|---|---|---|---|
| Late 2018 / 9 May 2019 | The Anonymous–Houston–Pantone–Vatter lower bound can be increased by 1 for every \(n\ge5\), hence \(a(6)\ge868\) | Web-only proof by Robin Houston and, independently, Erik Tadewaldt; recorded in the peer-reviewed Engen–Vatter survey | Houston expressly checked Tadewaldt's argument and wrote “This absolutely works”; no separately published full proof was located | Cite Houston and Tadewaldt. Do not claim that 867 remained the strongest known lower bound until the present work |
| February–March 2021 | \(a(6)=872\) | Cole Fritsch announced the exact conclusion, but gaps were found and Fritsch later wrote that the proof was “not entirely complete yet” | Public scrutiny found a structural gap; no completed replacement or successful independent verification was located | Cite as the first located exact claim, explicitly incomplete. A complete present proof is still novel |
| 18 July 2026 | \(a(6)\ge868\), as part of a stronger general lower bound | Live Lean 4 repository and Superpermutators announcement; no journal or arXiv publication | Miles Gould independently rebuilt the formalization and confirmed its stated axiom footprint, but did not audit whether the formal definitions and lemmas capture the intended mathematics; the community discussion remains provisional | Cite as a current, machine-checked claim. It does not claim \(a(6)>868\), but it claims stronger bounds for \(n\ge7\) |

The exact-claim source is Cole Fritsch's thread, [“872 is Minimal for Superpermutations on n=6”](https://groups.google.com/g/superpermutators/c/0k_z5srgXbg). The \(+1\) argument appears in [“Pushing up the lower bound”](https://groups.google.com/g/superpermutators/c/RQCZI4OALdM), where Tadewaldt gives the argument and Houston confirms it. The 2026 formal claim is [Uku Raudvere's `superperm-coeff2` repository](https://github.com/urdvr/superperm-coeff2), announced in the [Superpermutators group](https://groups.google.com/g/superpermutators/c/9fCyufH4jdo).

No other exact \(a(6)=872\) claim was located in arXiv, OEIS A180632 and its references, MathOverflow, Reddit, the indexed Superpermutators archive, the principal personal sites, GitHub, or the publicly indexed Lean/Coq/Isabelle material. That is a negative web-search result, not proof that no private or unindexed manuscript exists.

### Recommended priority statement

The paper should say, in substance:

> Houston exhibited a six-symbol superpermutation of length 872 in 2014. In 2021, Fritsch announced a computational argument claiming that no length-871 superpermutation exists. Gaps were identified during discussion of that argument, and Fritsch subsequently described the proof as incomplete. We are not aware of a completed or independently verified version. The present work gives the first complete, certificate-backed proof of the claimed lower bound.

It should separately credit Houston and Tadewaldt for the earlier \(+1\) improvement over the Anonymous–Houston–Pantone–Vatter bound.

## 1. Priority in detail

### 1.1 The pre-existing \(a(6)\ge868\) argument

The baseline lower bound is
\[
B(n)=n!+(n-1)!+(n-2)!+n-3.
\]
It gives \(B(6)=867\). On 9 May 2019, Erik Tadewaldt posted a short argument that the bound increases by at least one for all \(n\ge5\). Robin Houston replied that the argument worked and that he had posted essentially the same observation in late 2018. The complete exchange is preserved in [“Pushing up the lower bound”](https://groups.google.com/g/superpermutators/c/RQCZI4OALdM).

This was not merely forgotten chat. Michael Engen and Vincent Vatter's peer-reviewed survey states that “Houston has shown (in the Superpermutators group) that the bound in Theorem 2.5 can be increased by 1.” The canonical reference is Michael Engen and Vincent Vatter, [*Containing all permutations*](https://doi.org/10.1080/00029890.2021.1835384), *American Mathematical Monthly* 128 (2021), 4–24; the [arXiv version](https://arxiv.org/abs/1810.08252) is openly accessible.

The best description is therefore: **an informally published proof, accepted by the active expert community and cited in a peer-reviewed survey, but not printed there in full**. It supports \(a(6)\ge868\) and \(a(7)\ge5885\).

### 1.2 Fritsch's exact 2021 claim

Fritsch's announcement was a direct claim of \(a(6)=872\), not a speculative suggestion. The thread records the following sequence:

1. Fritsch announced a Python search excluding length 871 and linked a working proof.
2. He reported that Lemma 5.9 was incorrectly proved, that Proposition 5.2 needed revision, and that a Boolean `or` in the code should have been `and`.
3. Tom S. challenged the handling of exitless paths, cycles, and self-intersections. The objection was that the transformation only covered additional “good behaviour” that had not been proved for all candidate superpermutations.
4. Fritsch acknowledged untreated cases, said he needed to reconsider the multi-exit situation, and stated that the proof was “not entirely complete yet” and that almost all of Section 5 would have to be rewritten.
5. The public record ends without a completed rewrite.

The correct status is **unfinished/dormant**, not “refuted” and not “withdrawn.” A later secondary account also describes it as unupdated and unverified: Logan Seaburg, [“So You Want to Find a New Superpermutation?”](https://www.loganseaburg.com/blog/superpermutations).

The authors should contact Fritsch before submission and ask whether a private or later version exists. Unless one appears, the new paper may fairly claim the first complete proof while crediting Fritsch with the first located exact announcement.

### 1.3 The July 2026 Lean claim

Uku Raudvere's repository claims, for every \(n\ge5\),
\[
S(n)\ge B(n)+\left\lceil\frac{(n-3)!-1}{2n-1}\right\rceil .
\]
The repository gives \(S(6)\ge868\), \(S(7)\ge5886\), \(S(8)\ge46093\), and larger improvements thereafter. It also claims a weaker uniform form
\[
S(n)\ge B(n)+\left\lceil\frac{(n-4)!}{3}\right\rceil.
\]
These statements, the file map, the 93 formalized results, and the claimed axiom audit are in the [`superperm-coeff2` README](https://github.com/urdvr/superperm-coeff2).

As checked, the repository has one main commit, one open pull request, no issue-based audit, and no arXiv or journal record. The author describes the proof as AI-derived and has publicly said that he is not personally able to validate the mathematics and is not presently planning a formal publication. [Miles Gould's pull request](https://github.com/urdvr/superperm-coeff2/pull/1) adds a Docker build; Gould reported in the announcement thread that the code compiled and that the axiom footprint was the advertised standard trio, while expressly not claiming a mathematical audit. Robin Houston described the method as plausible and promising but not thoroughly digested.

Thus:

- **Still standing:** yes; no retraction or counterexample was found.
- **Announced:** yes, in the central Superpermutators forum.
- **Machine checked:** syntactically and kernel-level, apparently yes, including an independent clean build.
- **Semantically audited:** not yet by the community. Kernel acceptance proves the formal theorem from its definitions; it does not by itself prove that every definition and reduction matches the informal superpermutation problem.
- **Stronger than 868:** yes as a general theorem, beginning with 5886 at \(n=7\); no at \(n=6\), where its claimed lower bound remains 868.

The project's own partial audit—definitions and main statement correct, no `sorry`, with remaining concern concentrated in two lemmas—should be reported as **the present authors' audit**, not as community verification.

## 2. The citation graph

### 2.1 The original recursive construction and conjecture

Daniel Ashlock and Jenett Tillotson introduced the standard recursive construction in “Construction of small superpermutations and minimal injective superstrings,” *Congressus Numerantium* 93 (1993), 91–98. It produces length
\[
\sum_{k=1}^{n}k!.
\]
They conjectured this length was minimal. Nathaniel Johnston later showed that uniqueness at that length fails spectacularly for \(n\ge5\) in [“Non-uniqueness of minimal superpermutations”](https://arxiv.org/abs/1303.4150), *Discrete Mathematics* 313 (2013), 1553–1557. Johnston's result is peer reviewed.

Houston's 872-symbol word falsified the Ashlock–Tillotson length conjecture at \(n=6\). This happened in 2014, regardless of whether 872 was later proved minimal.

### 2.2 The Egan–Williams upper-bound construction

The formula
\[
U(n)=n!+(n-1)!+(n-2)!+(n-3)!+n-3,\qquad n\ge4,
\]
should not be attributed to Ashlock and Tillotson. Greg Egan obtained the superpermutation construction by adapting Aaron Williams's Hamiltonian-path construction in a directed Cayley graph. Williams's source is [“Hamiltonicity of the Cayley Digraph on the Symmetric Group Generated by \(\sigma=(1\,2\,\ldots\,n)\) and \(\tau=(1\,2)\)”](https://arxiv.org/abs/1307.2549), submitted in 2013 and last revised in 2017. Egan's explicit superpermutation adaptation, proof outline, program, and examples appeared on his web page [“Superpermutations”](https://www.gregegan.net/SCIENCE/Superpermutations/Superpermutations.html), created in October 2018.

The attribution to Egan, with Williams as the underlying construction, is recorded in the peer-reviewed Engen–Vatter survey. The original adaptation is web-only; the survey is the canonical published secondary source.

At \(n=6\), \(U(6)=873\). At \(n=7\), it gives 5908.

### 2.3 Houston's 872-symbol construction

Robin Houston's [“Tackling the Minimal Superpermutation Problem”](https://arxiv.org/abs/1408.5108) was submitted on 21 August 2014. He encoded the problem as an asymmetric traveling-salesman instance, used the LKH heuristic solver, and found a Hamiltonian path of weight 866, hence a superpermutation of length \(866+6=872\). The arXiv record includes the ATSP instances, solver parameters, tour, construction scripts, and the 872 witness as ancillary files.

The result is an explicit **upper bound**, not a minimality proof. It is an arXiv preprint rather than a peer-reviewed article. Its mathematical acceptance has never been in serious doubt because the witness can be checked cheaply: count 872 symbols and verify that all 720 permutations occur.

### 2.4 The 42,288 enumeration: exact scope

In November 2018, Houston exhaustively enumerated 42,288 normalized length-872 words in one structural family. The precise claim, preserved in [the announcement thread](https://groups.google.com/g/superpermutators/c/rsbCE0wI49Q/m/abUOefjlBgAJ), is:

- one 3-cycle;
- all remaining 2-cycles attached as a tree;
- the tree rooted at the 3-cycle beginning `123456`;
- exact-cover sets intersecting that root excluded.

Houston encoded a superset as an exact-cover problem, enumerated it with Dancing Links, and discarded solutions whose partial 2-cycles formed loops. This makes the list complete **within that rooted treelike family**, not among all length-872 superpermutations. The [42,288-word compressed file](https://github.com/superpermutators/superperm/blob/master/superpermutations/6/872-treelike.txt.gz) and generator are public.

Tahg checked that every word found by an independent brute-force search—about 20% of Houston's list—occurred in the enumeration. That is valuable cross-checking, but not an independent full enumeration. Houston himself cautioned that other structures had to be understood before the work could yield a global lower bound.

Accordingly, never write “Houston enumerated all 42,288 length-872 superpermutations.” Write “Houston enumerated all 42,288 normalized members of the rooted treelike structural family.”

### 2.5 The Anonymous–Houston–Pantone–Vatter lower bound

The source usually abbreviated HPV is [*A lower bound on the length of the shortest superpattern*](https://oeis.org/A180632/a180632.pdf), dated 25 October 2018. Its author list is exactly:

- Anonymous 4chan Poster,
- Robin Houston,
- Jay Pantone,
- Vince Vatter.

Greg Egan is not an author. “Superpattern” is the title's terminology even though the object is the ordinary contiguous superpermutation.

The paper turns an argument posted anonymously to 4chan's `/sci/` board in 2011 into the bound
\[
a(n)\ge n!+(n-1)!+(n-2)!+n-3.
\]
The original PDF is web/OEIS-hosted rather than journal-published. The proof and attribution were later presented in peer-reviewed form in Engen–Vatter's *Containing all permutations*.

A Coq development in [`ccd0/superpermutations`](https://github.com/ccd0/superpermutations) claims to formalize the original lower bound. Its provenance and the possibility that its author was the anonymous poster were discussed in [“Formal proof (in Coq) of the lower bound”](https://groups.google.com/g/superpermutators/c/0WiHJxmB4nk). This formalization concerns the 867 bound, not a higher one.

### 2.6 Chaffin's method and \(W(n,w)\)

Benjamin Chaffin's exhaustive search established in August 2014 that \(a(5)=153\) and that there are exactly eight minimal words up to relabeling. Nathaniel Johnston's contemporary account, [“All Minimal Superpermutations on Five Symbols Have Been Found”](https://njohnston.ca/2014/08/all-minimal-superpermutations-on-five-symbols-have-been-found/), explains both the result and the search.

If a string contains \(p\) distinct \(n\)-permutations and has \(w\) wasted characters beyond the unavoidable initial \(n-1\), its length is
\[
p+w+n-1.
\]
In the convention used by the distributed search, \(W(n,w)\) is the maximum attainable \(p\) for that waste budget. Chaffin computed the complete \(n=5\) table through \(w=29\), finding \(W(5,28)=118<120\) and \(W(5,29)=120\). This proves no length-152 word exists and enumerates the eight length-153 words.

The original result and code were web-only; Houston's preprint and Engen–Vatter's peer-reviewed survey cite it. OEIS A180632 also records that Chaffin computed \(a(5)\) and Johnston verified it.

For \(n=6\), Greg Egan and Jay Pantone developed the distributed Chaffin search. Pantone describes it as involving more than one million machines and more than 100 million CPU-hours on his [software page](https://jaypantone.com/software/). The code and result files are in the [`superperm` repository](https://github.com/jaypantone/superperm).

The last exact frontier located is:
\[
W(6,121)=643.
\]
The distributed computation finished \(w=121\) in August 2021 and then started \(w=122\), as recorded in [“Reached w=122”](https://groups.google.com/g/superpermutators/c/AeN0ECaprI8). No evidence that the \(w=122\) computation finished was found. The server was shut down in March 2023. Some repository tables stop earlier; the exact \(w=121\) value is attested by the forum announcement and Pantone's timing database.

No independent full reproduction of the hundred-million-CPU-hour frontier was located. Open clients and many participating computers provide distributed execution, but they do not constitute an independent algorithm or independent coordinator. Pantone said the completed-task database exceeded 100 GB and had partly been archived. This is a preservation gap worth stating plainly.

### 2.7 The \(n=7\) upper bound and interval

Egan's adaptation of Williams gives 5908. Bogdan Coanda found a 5907-symbol example in February 2019. Later that month, Houston refined the structural ideas and, with his help, Egan found examples of length 5906. Egan describes the collaboration and supplies witnesses on [his superpermutation page](https://www.gregegan.net/SCIENCE/Superpermutations/Superpermutations.html). [OEIS A180632](https://oeis.org/A180632) records the 5907 and 5906 improvements.

The upper-bound witnesses are web-only primary results, subsequently recorded in the peer-reviewed Engen–Vatter survey.

The numerical situation is:

| Evidentiary standard | Current interval for \(a(7)\) |
|---|---|
| Printed HPV theorem plus explicit 5906 witness | \(5884\le a(7)\le5906\) |
| Including the Houston–Tadewaldt \(+1\) argument, which Engen–Vatter records | \(5885\le a(7)\le5906\) |
| Including the current, not-yet-semantically-audited Lean claim | \(5886\le a(7)\le5906\) |

It is misleading to present 5886 as an established community bound before the Lean definitions and key lemmas receive a substantive audit.

## 3. What \(a(6)=872\) would settle

### 3.1 “The truth lies strictly between the two formulas”

Numerically, the framing is correct:
\[
867=B(6)<a(6)=872<U(6)=873.
\]
Historically, however, “falsifies both natural guesses” overstates what is new.

- The conjecture that the recursive/sum-of-factorials length 873 was minimal was already falsified by Houston's explicit 872 witness in 2014.
- The HPV lower bound's tightness at \(n=6\) was already disproved if one accepts the Houston–Tadewaldt \(+1\) argument, and is also contradicted by the current Lean claim.
- What the new result uniquely supplies is exclusion of **all four remaining candidate lengths 868, 869, 870, and 871**, establishing the exact defect 5.

The Ashlock–Tillotson upper construction was explicitly conjectured to be tight, including at \(n=6\). No source was found that formulated tightness of the later HPV lower bound at \(n=6\) as a named conjecture. Nor was a pre-existing source found that presents the strict \(867<872<873\) sandwich as an established theorem; Fritsch's incomplete exact claim would, if completed, have implied it.

Recommended framing:

> The value \(a(6)=872\) is strictly between the best classical general lower and upper constructions, 867 and 873. Houston's 2014 witness already showed that 873 was not minimal, and a 2018–2019 argument of Houston and Tadewaldt improved the lower bound to 868. The present proof closes the remaining four-unit interval.

### 3.2 The defect sequence

Define
\[
d(n)=a(n)-B(n).
\]
Then exactness at \(n=6\) gives
\[
d(4),d(5),d(6)=0,1,5.
\]

No occurrence of this named defect sequence, no OEIS entry for \(0,1,5\), and no conjecture for its growth was found in the searched literature or community archive. The literature studies the gap between upper and lower formulas, but not this three-term sequence as an independent object.

For \(n=7\), the 5906 upper bound gives \(d(7)\le22\). The printed HPV theorem gives \(d(7)\ge0\), the Houston–Tadewaldt improvement gives \(d(7)\ge1\), and the current Lean claim gives \(d(7)\ge2\). No stronger established defect bound was located.

### 3.3 Immediate consequences

An exact result would:

- change [OEIS A180632](https://oeis.org/A180632) from six known terms \(0,1,3,9,33,153\) plus the comment \(a(6)\le872\), to a sequence with the exact next term 872;
- imply \(W(6,w)<720\) for every \(w\le146\), and \(W(6,147)=720\), because a full six-symbol word of length 872 has \(872-720-5=147\) wasted characters in the Chaffin convention;
- close the terminal point of the \(W(6,\cdot)\) table without determining the missing exact values \(W(6,122),\ldots,W(6,146)\);
- provide a hard benchmark and structural information for \(n=7\), but no automatic improvement to the numerical \(n=7\) interval. Recursively lifting a length-872 word gives 5912 at \(n=7\), worse than 5906. Any improved \(n=7\) bound must use additional ideas.

## 4. Precedent for large computational proofs

### 4.1 Four-colour theorem

Appel and Haken split the proof between ordinary mathematical reductions and computer checking of roughly 1,936 reducible configurations. The 1977 publication occupied two long *Illinois Journal of Mathematics* papers; the detailed class checklists appeared as a 210-page microfiche supplement. See Appel and Haken, “Every planar map is four colorable. Part I: Discharging,” and Appel, Haken, and Koch, “Part II: Reducibility”; bibliographic details and the microfiche record are collected in [Haken's bibliography](https://celebratio.org/Haken_W/article/740/).

This was a custom computation, not a modern certificate with a small shipped checker. It provoked sustained controversy over whether code and an infeasible case list constituted a proof, although the theorem became accepted.

Robertson, Sanders, Seymour, and Thomas later gave a cleaner 44-page proof with 633 configurations in [“A new proof of the four-colour theorem”](https://doi.org/10.1006/jctb.1997.1750), *Journal of Combinatorial Theory, Series B* 70 (1997), 2–44. Two lemmas remained computer checked. Their project page, [“The Four Color Theorem”](https://thomas.math.gatech.edu/FC/fourcolor.html), supplies programs and data, explains what must be trusted, and reports an independently written set of programs by Gasper Fijavž. In 2014 the authors added details and the original programs as arXiv ancillary files in [“Reducibility in the Four-Color Theorem”](https://arxiv.org/abs/1401.6481).

Gonthier's later Coq formalization reduced trust to the proof-assistant kernel; see Georges Gonthier, [“Formal Proof—The Four-Color Theorem”](https://www.ams.org/journals/notices/200811/200811-full-issue.pdf), *Notices of the AMS* 55 (2008), 1382–1393.

**Lesson:** the first custom-code proof can be accepted yet remain epistemically uncomfortable for decades. A simpler second implementation, published source/data, and ultimately formal checking materially changed its reception.

### 4.2 Kepler conjecture and Flyspeck

Hales announced the Kepler proof in 1998 with hundreds of pages and gigabytes of programs, data, and results. The Annals assigned a team of about twelve referees. After roughly four years they reported themselves 99% confident but unable to certify all computer calculations. The journal nevertheless published Hales's 121-page top-level paper, [“A proof of the Kepler conjecture”](https://annals.math.princeton.edu/2005/162-3/p01), *Annals of Mathematics* 162 (2005), 1065–1185, with computer resources deposited separately. The paper explicitly calls itself an abridged proof and points to the full proof and online calculations.

Flyspeck was the response. The project formalized both prose mathematics and computational subclaims in HOL Light and Isabelle. Its official account, Thomas Hales et al., [“A Formal Proof of the Kepler Conjecture”](https://doi.org/10.1017/fmp.2017.1), *Forum of Mathematics, Pi* 5 (2017), e2, is only 29 pages because the actual proof lives in formal scripts and maintained proof archives. The paper identifies the software stack and invites readers to rerun the main theorem; portions are preserved in the refereed, continuously tested [Archive of Formal Proofs](https://isa-afp.org/about/).

**Lesson:** conventional peer review did not scale to a proof whose computational layer lacked a sufficiently small trust boundary. Publication occurred, but full confidence and a clean archival story arrived only with machine-checkable formal artifacts.

### 4.3 Boolean Pythagorean triples

Heule, Kullmann, and Marek encoded the problem as SAT, used Cube-and-Conquer, and generated an almost 200-terabyte DRAT refutation. Their peer-reviewed SAT 2016 paper, [“Solving and Verifying the Boolean Pythagorean Triples Problem via Cube-and-Conquer”](https://arxiv.org/abs/1605.00723), won the conference's best-paper award.

The paper contains the encoding, decomposition, solver method, theorem, and validation architecture. A [project repository/page](https://www.cs.utexas.edu/~marijn/ptn/) contains CNF files, the extremal positive witness, transformation proof, cube list, tautology proof, tools, logs, and reconstruction instructions. A 68 GB compressed certificate reconstructs the 200 TB DRAT proof. The authors expressly distinguished the one-second-checkable positive witness at 7824 from the much heavier burden of proving unsatisfiability at 7825.

The result was subsequently checked with a certified checker extracted from Coq; see Cruz-Filipe, Marques-Silva, and Schneider-Kamp, [“Efficient Certified Resolution Proof Checking”](https://arxiv.org/abs/1610.06984).

**Lesson:** the enormous search transcript need not be readable or even stored uncompressed if a durable, reconstructible certificate and an independently justified checker are provided.

### 4.4 Schur number five

Marijn Heule proved \(S(5)=160\) with a two-petabyte SAT proof. The peer-reviewed account is [“Schur Number Five”](https://doi.org/10.1609/aaai.v32i1.12209), *Proceedings of AAAI* 32 (2018). The public [Schur project page](https://www.cs.utexas.edu/~marijn/Schur/) provides the original and symmetry-broken CNF formulas, encoders, backdoors, cube partitions, logs, re-encoding proof, implication clauses, tautology proof, and reconstruction commands.

The proof is partitioned because no monolithic file is practical. DRAT records the formula transformations and leaf refutations; LRAT-style material enables checking with a formally verified checker. The AAAI paper emphasizes that the two-petabyte proof was certified by a formally verified proof checker.

**Lesson:** partitioned certificates are normal at this scale, provided the partition itself has a completeness certificate and the root formula, transformations, and combination step are all checked.

### 4.5 DRAT, LRAT, and the actual modern norm

DRAT is the de facto general proof-trace format for SAT unsatisfiability, but checking it efficiently is itself nontrivial. LRAT augments DRAT with hints so that a much simpler checker can validate each inference. Cruz-Filipe, Heule, Hunt, Kaufmann, and Schneider-Kamp's [“Efficient Certified RAT Verification”](https://arxiv.org/abs/1612.02353) introduced LRAT and supplied certified checkers in Coq and ACL2.

A DRAT/LRAT artifact is expected **when the decisive computation is a SAT/SMT unsatisfiability claim**. It is not a universal requirement for every exhaustive combinatorial search. For a bespoke enumerator, the real norm is:

1. a precisely specified finite statement;
2. a proof-producing search rather than an unexplained zero count;
3. a compact, independent checker with a much smaller trusted code base than the generator;
4. a proof that the case split is exhaustive;
5. immutable, citable artifacts and exact build/run instructions;
6. independent replay or a second implementation for the highest-risk reductions.

If the 209 cells can be encoded faithfully into SAT at acceptable cost, LRAT is an excellent trust-reduction layer. If not, forcing the proof into SAT merely to obtain DRAT can increase the semantic risk in the encoding. A domain-specific certificate checked by a small program—and ideally a formal proof of that checker's soundness—is equally legitimate.

The [ACM artifact policy](https://www.acm.org/publications/policies/artifact-review-and-badging-current) is a useful current baseline: “Artifacts Available” requires a public archival repository with a DOI or comparable persistent identifier; a personal page is not enough. “Artifacts Evaluated” means documented, consistent, complete, exercisable artifacts have passed an independent audit. “Results Reproduced” requires another team to obtain the main results.

## 5. Concrete artifact recommendation for the 209-cell proof

### 5.1 Do not make the paper a 200-certificate transcript

The paper should contain:

- the exact definition of \(a(n)\) and the theorem \(a(6)=872\);
- the 872 witness and a one-paragraph verifier for the upper bound;
- the human mathematical reduction from arbitrary length-\(\le871\) words to the finite model;
- the invariants and the proof that the 209 cells are exhaustive and disjoint;
- each certificate schema and a proof of the checker's soundness;
- a compact table of all 209 cells: identifier, method, certificate hash, resource scale, producer status, independent-replay status;
- a description of the largest computations and the total resource use;
- the trust statement: precisely which executable(s), library versions, and hardware assumptions remain.

An appendix may contain the cell taxonomy, derivations for exceptional cells, pseudocode, certificate grammar, and the full audit matrix. It should not contain billions of rows.

### 5.2 Ship two computational layers

**Verification layer:** a small, deterministic verifier that consumes the committed certificates and finishes on ordinary hardware in a reasonable time. It should not call the search heuristic, a network service, or an opaque solver. If separate certificate types are unavoidable, keep their checking interfaces uniform.

**Regeneration layer:** the producer programs, sharding scripts, scheduler manifests, checkpoints, and commands needed to recompute every certificate. Full regeneration may take months; verification must not.

For every cell, record at least:

- canonical cell identifier and mathematical assumptions;
- generator and verifier version identifiers;
- input and output SHA-256 hashes;
- search-space/candidate counts at each certified partition;
- termination/result;
- certificate type and byte size;
- wall time, CPU time, peak memory, and hardware;
- original runner and independent replayer;
- date and signed audit status.

The root manifest should itself be checked: it must establish that the listed cells are exactly the 209 cells in the theorem's partition and that every required certificate is present.

### 5.3 Archive design

Make one immutable release in Zenodo, figshare, or an institutional repository, with a DOI. Mirror the source on GitHub, but cite the DOI release in the paper. The deposit should contain:

- paper source and rendered PDF;
- a machine-readable `index.json` for all 209 cells;
- certificate files, or reconstructible compressed commitments where raw files are too large;
- verifier source and binaries only as conveniences, never as the sole form;
- producer source;
- a locked dependency manifest and container recipe;
- `SHA256SUMS` covering every artifact;
- a license for code and a license for data;
- small test vectors, including \(n\le5\), Houston's 872 witness, deliberately corrupted certificates, and representative cells of every certificate type;
- a one-command quick verification path and a documented full-regeneration path;
- raw logs and receipts sufficient to diagnose discrepancies;
- an `AUDIT.md` naming which results were independently replayed and which were not.

If tens of terabytes cannot be deposited, publish the proof certificates and the deterministic recipes that regenerate raw enumerations. A statement that raw data once existed on an author's disk is not archival evidence.

### 5.4 Independent checking target

Before claiming the theorem, require:

- all 209 cells to pass the standalone verifier;
- all previously closed but unaudited cells to receive independent replay;
- the single-implementation lemma either to receive a second implementation or to be reduced to a formally checked/SAT-certified statement;
- the global 209-cell coverage proof to be checked independently of the cell generators;
- a clean-room run from the DOI archive on a fresh machine.

The cleanest result would be a formal theorem whose computational premises are imported from LRAT or a similarly verified domain certificate checker. A second-best but publishable result is a very small, transparent checker plus full independent replay and a formally argued exhaustive partition.

## 6. Venue and format

### 6.1 arXiv first

Post to **arXiv math.CO**, cross-listing cs.DS if the algorithmic contribution is substantial. ArXiv establishes a public timestamp and makes source available, but it is not peer review or artifact evaluation. The large artifact should have its own DOI; the arXiv paper should link to that immutable release.

Do not post an abstract that says “we prove \(a(6)=872\)” while four cells lack independent replay and a key lemma has one implementation unless the manuscript conspicuously labels the result provisional. Better: finish those checks, mint the artifact DOI, and submit the complete package together.

### 6.2 Candidate journals

| Venue | Stated fit and format | Computer-proof/artifact policy located | Assessment |
|---|---|---|---|
| **Electronic Journal of Combinatorics** | Fully refereed; all branches of discrete mathematics and algorithms; [no page limit](https://www.combinatorics.org/ojs/index.php/eljc/about/submissions); separate appendices and supplementary files allowed | No formal artifact-review or reproducibility-badge process was located | Best primary mathematical fit if the human reduction and checker-soundness proof are self-contained. Ask in the cover letter for a computational referee and artifact audit |
| **Experimental Mathematics** | Explicitly accepts new theorems proved with experimental help; requires enough detail for experiments to be repeated and says programs should ideally be freely available, per its [aims and scope](https://www.tandfonline.com/journals/uexm20) | Strong repeatability statement, but no separate artifact committee or badge was located. No current numerical article-length limit was found on the public instructions | Strong alternative, and possibly the most sympathetic venue if the certificate architecture is the main contribution |
| **Discrete Mathematics** | General combinatorics journal. A Contribution is over seven journal pages; a Note is at most seven, according to the [Guide for Authors](https://www.sciencedirect.com/journal/discrete-mathematics/publish/guide-for-authors) | Standard supplementary-media support, but no computer-assisted-proof or artifact-review policy located. Its scope says papers principally focused on experimental results fall outside scope | Viable only if the theoretical reduction dominates. Less suitable for a proof whose credibility depends on a large bespoke artifact |
| **Journal of Integer Sequences** | Sequence-centered, fully refereed, [no page limit](https://cs.uwaterloo.ca/journals/JIS/), and explicitly publishes accompanying programs, tables, and worksheets | Supplementary programs are welcomed, but no formal artifact evaluation was found | Topically possible through A180632 and the defect sequence, but weaker fit than E-JC. Current policy forbids LLM-written prose and requires detailed disclosure of allowed LLM assistance, which is material here |
| **ALENEX** | Algorithm engineering and experimental evaluation. Initial papers are ten pages plus appendix; final papers twelve pages, per [ALENEX27 submissions](https://www.siam.org/conferences-events/siam-conferences/alenex27/submissions/) | A separate committee can award availability and reproducibility badges; immutable archives and detailed run instructions are required by the [artifact track](https://www.siam.org/conferences-events/siam-conferences/alenex27/submissions/artifact-evaluation/) | Best assessed-artifact option, but not the natural sole home for the mathematical theorem. Suitable for a distinct paper on the certificate/search architecture; avoid duplicate-publication conflicts |

### 6.3 Recommended route

1. Complete the independent audit.
2. Mint an immutable artifact release with DOI.
3. Post the paper to arXiv math.CO.
4. Submit to **Electronic Journal of Combinatorics**, with the artifact and a proposed reproducibility protocol in the cover letter.
5. If E-JC will not engage with the computational review, submit to **Experimental Mathematics**.
6. Consider a separate ALENEX paper only if there is a genuinely independent algorithm-engineering contribution; do not split the proof merely to obtain a badge.

There is no stated special computer-proof policy at E-JC, Discrete Mathematics, or JIS. Ordinary mathematical refereeing at those journals must therefore be supplemented by an author-provided audit protocol. Experimental Mathematics has the clearest stated repeatability expectation; ALENEX has the clearest actual artifact evaluation.

## 7. Updating OEIS A180632

[A180632](https://oeis.org/A180632) currently lists exact values only through \(n=5\), gives the HPV lower bound, records the 5906 upper bound at \(n=7\), and states \(a(6)\le872\). Its last displayed modification date is 27 July 2026, but it does not yet mention the July 2026 Lean claim or the Houston–Tadewaldt \(+1\) bound.

The official procedure is:

1. Register and log in at OEIS.
2. Open A180632 and click **Edit**.
3. Add 872 as the next exact term; replace the upper-bound-only comment with an exact-value comment.
4. Add the arXiv paper and artifact DOI under Links/References, including authors, title, year, and enough information to locate the proof.
5. Add a signed Extension line crediting the computation/proof and date.
6. Save the proposed edit. An associate editor reviews it, and an editor-in-chief approves it.

The [OEIS help page](https://oeis.org/wiki/OEIS_Help_Page) describes editing existing sequences and the review/approval stages. The [OEIS FAQ](https://oeis.org/wiki/OEIS_FAQ) stresses careful, conservative editing and preserving historical comments and references. OEIS has no published checklist saying that only journal articles count; it routinely links preprints, code, and web proofs. For a change of this significance, the persuasive package is a stable preprint, an explicit theorem, the 872 witness, the complete lower-bound artifact, and an independent-audit statement.

No individual editor needs to be emailed in the first instance. Use the draft discussion attached to the edit. If the submission system fails or a major disagreement persists, contact the managing editor or an editor-in-chief through the official OEIS channels.

Do not request the exact-term change on the strength of an early announcement with pending cells. Houston's witness already supports the upper bound; only the completed lower-bound proof justifies adding 872 to the term list.

## 8. The honest question: announce now or wait?

The precedents give a consistent answer.

| Case | Verification available at announcement | What happened |
|---|---|---|
| Houston 872; Coanda/Houston/Egan 5907/5906 | Explicit witnesses, checkable in seconds | Accepted rapidly despite web/preprint status |
| Anonymous 2011 lower bound | Informal argument, initially anonymous | Became standard only after mathematicians rewrote it, discussed it, and later formalized/cited it |
| Fritsch 2021 exact claim | Large bespoke search and incomplete structural proof | Scrutinized, gaps exposed, then left out of the accepted record |
| Raudvere 2026 Lean claim | Kernel-checking and a reproduced build, but no semantic audit | Treated as promising and provisional, not yet as a settled bound |
| Appel–Haken four-colour proof | Custom programs and massive case list | Accepted but controversial; later independent and formal proofs were needed to remove doubt |
| Hales's Kepler proof | Huge computation, partial referee confidence | Published after extraordinary review with residual uncertainty; Flyspeck supplied the durable proof years later |
| Modern SAT results | Standard proof trace, independent/certified checker, archived reconstruction data | Accepted as theorems despite enormous raw proof size |

In this specific field, a short positive witness is accepted immediately because verification is trivial. A global lower bound has the opposite burden: one missed structural family invalidates the result. Fritsch's history makes that burden unusually visible.

The current state—four of twenty previously closed cells without independent replay and one key lemma with only one implementation—is enough for a **progress report**, not for an unqualified theorem announcement. The likely cost of announcing early is not formal “rejection” by the community; it is provisional attention followed by quiet non-citation, exactly the fate of earlier incomplete lower-bound claims. A later corrected proof then has to spend its introduction explaining why this version is different.

Recommended policy:

- Do not publicly announce “\(a(6)=872\) is proved” until all 209 cells verify, the four replay gaps close, and the single-implementation lemma has a genuinely independent check.
- It is reasonable to timestamp code and private artifacts now, or to circulate a clearly labeled audit draft to named reviewers.
- If priority pressure requires a public preprint before the audit finishes, title and abstract it as a **preliminary computational claim**, publish the exact verification matrix, and state the missing checks in the first page—not only in repository notes.
- The preferred announcement is one package: arXiv paper, immutable DOI artifact, quick checker, full audit matrix, and at least one clean-room verification statement.

The community standard is not “every CPU cycle must be repeated independently.” It is that every mathematical reduction and every high-risk computational trust boundary must be inspectable, and that the final negative claim must be produced by a checker or independent path sufficiently different from the search that generated it.

## 9. Gaps and qualifications

- No later public completion of Fritsch's 2021 proof was found. The authors should ask him directly.
- No independent full reproduction of the distributed \(W(6,w)\) table through \(w=121\) was found. The archived task database may contain more detail than is publicly indexed.
- The July 2026 Lean repository was inspected through its public code, metadata, pull request, and forum discussion. A semantic audit of its two central lemmas remains open.
- No venue-specific promise to validate a 200-certificate artifact was found for E-JC, Experimental Mathematics, Discrete Mathematics, or JIS. Only ALENEX among the assessed venues has a formal artifact committee.
- Negative searches of Reddit, MathOverflow, GitHub, personal sites, and preprint indexes cannot exclude private manuscripts, deleted posts, or poorly indexed material.
- “Assume the final cell closes” was used only to assess novelty and presentation. This review does not check the mathematics or certify that the repository currently proves \(a(6)=872\).

## 10. Canonical references

1. D. Ashlock and J. Tillotson, “Construction of small superpermutations and minimal injective superstrings,” *Congressus Numerantium* 93 (1993), 91–98.
2. N. Johnston, [“Non-uniqueness of minimal superpermutations”](https://arxiv.org/abs/1303.4150), *Discrete Mathematics* 313 (2013), 1553–1557.
3. N. Johnston, [“All Minimal Superpermutations on Five Symbols Have Been Found”](https://njohnston.ca/2014/08/all-minimal-superpermutations-on-five-symbols-have-been-found/), 13 August 2014.
4. R. Houston, [“Tackling the Minimal Superpermutation Problem”](https://arxiv.org/abs/1408.5108), arXiv:1408.5108, 2014.
5. A. Williams, [“Hamiltonicity of the Cayley Digraph on the Symmetric Group Generated by \(\sigma=(1\,2\,\ldots\,n)\) and \(\tau=(1\,2)\)”](https://arxiv.org/abs/1307.2549), arXiv:1307.2549.
6. G. Egan, [“Superpermutations”](https://www.gregegan.net/SCIENCE/Superpermutations/Superpermutations.html), 2018–2019.
7. Anonymous 4chan Poster, R. Houston, J. Pantone, and V. Vatter, [*A lower bound on the length of the shortest superpattern*](https://oeis.org/A180632/a180632.pdf), 25 October 2018.
8. M. Engen and V. Vatter, [“Containing all permutations”](https://doi.org/10.1080/00029890.2021.1835384), *American Mathematical Monthly* 128 (2021), 4–24; [arXiv:1810.08252](https://arxiv.org/abs/1810.08252).
9. R. Houston, [“The 42,288 superpermutations for \(n=6\) that have the known structure”](https://groups.google.com/g/superpermutators/c/rsbCE0wI49Q/m/abUOefjlBgAJ), 17 November 2018.
10. R. Houston, E. Tadewaldt et al., [“Pushing up the lower bound”](https://groups.google.com/g/superpermutators/c/RQCZI4OALdM), 2019.
11. C. Fritsch, [“872 is Minimal for Superpermutations on n=6”](https://groups.google.com/g/superpermutators/c/0k_z5srgXbg), 2021.
12. U. Raudvere, [*A Coefficient-Two Additive Improvement to the HPV Lower Bound for Superpermutations*](https://github.com/urdvr/superperm-coeff2), Lean 4 repository and manuscript, July 2026.
