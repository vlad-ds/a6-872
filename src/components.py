"""Per-component instrumentation of a covering path — the report GPT-Pro asked for.

Pro's 2026-07-25 answer (docs/FOLLOWUP3_FOR_GPT.md) needs, per chronological
component run:

    Delta_H  component deficiency          beta_H   component cycle rank
    t_H      maximal weight-2 block count   r_H      component-run count
    T_H      transfer permutation
    input / output break state             phase-cell ids in and out
    number of improper skips               fresh-reset flag per crossing jump
    eta_conn, eta_int, eta_rev  separately

and calls the split of our 873's `eta = 6` "the single most useful witness
calculation" — the question being whether 6 is the predicted minimum of five
forced resets plus one unavoidable closure cost.

DEFINITIONS USED HERE, all from the campaign's own conventions:

  arc            maximal run of weight-1 edges
  i(L)           number of arcs whose first vertex generates loop L
  Delta_H        sum over loops of H of ((n-1) - i(L));  sums to Delta = 5l - s
  D              bipartite incidence graph, left = rotation classes,
                 right = entered marked loops, one edge per used incidence
  beta_H         |E_H| - |V_H| + 1
  block          maximal run of arcs joined by weight-2 edges
  component run  maximal consecutive run of blocks of one D-component
  per-edge defect  w - (dp + dc + dv), with c under the dropLast convention.
                 These sum to e exactly (MATH.md 8.9), so attributing them to
                 crossing vs internal edges is a genuine decomposition of e.

``Path.blocks`` is retained as a compatibility alias for ``component_runs``.
It is not the paper's maximal-weight-2 block list; use ``weight2_blocks`` and
``t_H`` for that accounting.

The transfer convention is not guessed: `calibrate()` tests candidate relations
against Houston's 872, whose four components are all full with e = 0 and are
therefore known to form a pure Q-run.  Whichever relation holds there is the one
Pro's `z_{i+1} = Q(T_i z_i)` refers to.

Run:  python src/components.py            # report on every witness we hold
      python src/components.py --calibrate
"""

from __future__ import annotations

import pathlib
import sys
from itertools import permutations

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from superperm import string_to_path


# --------------------------------------------------------------------------- #
# primitives
# --------------------------------------------------------------------------- #

def rotclass(t):
    return min(t[i:] + t[:i] for i in range(len(t))) if t else ()


def genloop(s):
    return (s[-1], rotclass(s[:-1]))


def shift(x):
    return x[1:] + x[:1]


def unshift(x):
    return x[-1:] + x[:-1]


def tau2(x):
    """a1 a2 .. an  ->  a3 a4 .. an a2 a1"""
    return x[2:] + (x[1], x[0])


def Q(z):
    """fixes the first two symbols, cyclically rotates the last n-2"""
    return z[:2] + z[3:] + z[2:3]


def Qinv(z):
    return z[:2] + z[-1:] + z[2:-1]


def A(z):
    """Pro's A(abcdef) = acdefb"""
    return (z[0],) + z[2:] + (z[1],)


def P(z):
    """Pro's P = A^{-1}:  P(abcdef) = afbcde"""
    return (z[0], z[-1]) + z[1:-1]


def wt(n, a, b):
    for k in range(n - 1, 0, -1):
        if a[n - k:] == b[:k]:
            return n - k
    return n


# --------------------------------------------------------------------------- #
# the analysis
# --------------------------------------------------------------------------- #

class Path:
    """A covering path recovered from a string.

    IMPORTANT -- the parse matters.  We recover the vertex sequence by taking every
    length-n window that is a permutation, in order.  For a near-optimal string
    every such window is a first occurrence, so the sequence is a covering SIMPLE
    path and the framework applies.  For a wasteful string it is not: GPT-Pro's
    length-2867 unsaturated vector recovers as 858 vertices with only 720 distinct.

    On such a walk `p`, `c`, `v` -- and hence `e`, since the total edge weight is
    `len(s) - n` however the string is parsed -- are still correct, because
    subdividing an edge preserves the weight sum.  But `R`, `s`, `Delta` and `beta`
    are **parse-dependent**: Pro's own accounting of that vector gives `R = 533` from
    the 720-vertex path it constructed, while the string parses to `R = 550`.  Both
    are right about their own object.

    So `self.simple` is not decoration.  If it is False, the (`Delta`, `beta`)
    profile reported here is *a* profile of *a* walk, not the framework's profile of
    a covering simple path, and R1 (short-cut to a simple path) must be applied
    first.  Pass strict=True to refuse rather than report.
    """

    def __init__(self, s: str, n: int, strict: bool = False):
        self.n = n
        self.verts = [tuple(int(ch) for ch in w) for w in string_to_path(s, n)]
        self.length = len(s)
        self.simple = len(self.verts) == len(set(self.verts))
        if strict and not self.simple:
            raise ValueError(
                f"recovered path is not simple ({len(self.verts)} vertices, "
                f"{len(set(self.verts))} distinct): R/s/Delta/beta would be "
                f"parse-dependent, see the class docstring")
        self._arcs()
        self._defects()
        self._components()
        self._blocks()

    # ---- arcs ------------------------------------------------------------ #
    def _arcs(self):
        n, verts = self.n, self.verts
        self.arcs = [[verts[0]]]
        self.arc_of_vertex = [0]
        for a, b in zip(verts, verts[1:]):
            if wt(n, a, b) == 1:
                self.arcs[-1].append(b)
            else:
                self.arcs.append([b])
            self.arc_of_vertex.append(len(self.arcs) - 1)
        self.R = len(self.arcs)

    # ---- per-edge defects (sum to e) ------------------------------------- #
    def _defects(self):
        n, verts = self.n, self.verts
        allcls: dict = {}
        for p in permutations(range(1, n + 1)):
            allcls.setdefault(rotclass(tuple(p)), set()).add(tuple(p))
        self.allcls = allcls

        # incremental p, c, v.  c uses dropLast: a class counts once every member
        # appears in verts[:i]  (note: the PREFIX, one short of the current end).
        # seen_p MUST be seeded with verts[0].  It was not, so if the first vertex
        # ever recurred it was counted twice and p came out one too large.  Invisible
        # on every simple witness -- it surfaced only on a non-simple parse, which is
        # precisely what the `simple` guard exists to force into the open.
        seen_p, seen_drop = {verts[0]}, set()
        remaining = {cl: set(mem) for cl, mem in allcls.items()}
        c, done = 0, set()
        active = genloop(verts[0])
        loops = {active}
        p = 1
        self.defect, self.dpcv = [], []
        for i in range(len(verts) - 1):
            # state before edge i: prefixes verts[:i+1]
            def advance(idx):
                nonlocal c, p
                x = verts[idx]
                if x not in seen_p:
                    seen_p.add(x)
                    p += 1
                # dropLast: verts[:idx] contributes to c at prefix length idx+1
                if idx >= 1:
                    y = verts[idx - 1]
                    if y not in seen_drop:
                        seen_drop.add(y)
                        cl = rotclass(y)
                        remaining[cl].discard(y)
                        if not remaining[cl] and cl not in done:
                            done.add(cl)
                            c += 1

            p0, c0 = p, c
            v0 = len(loops)
            advance(i + 1)
            b = verts[i + 1]
            if wt(self.n, verts[i], b) >= 2:
                loops.add(genloop(b))
            w = wt(self.n, verts[i], b)
            dp, dc, dv = p - p0, c - c0, len(loops) - v0
            self.defect.append(w - (dp + dc + dv))
            self.dpcv.append((w, dp, dc, dv))

        self.p, self.c, self.v = p, c, len(loops)
        self.wtW = sum(d[0] for d in self.dpcv)
        self.e = self.wtW + 2 - (self.p + self.c + self.v)
        from math import factorial
        self.r = self.c - (factorial(n - 1) - 1)
        self.l = self.v - factorial(n - 2)
        self.s = self.R - factorial(n - 1)
        self.Delta = (n - 1) * self.v - self.R

    # ---- incidence graph and components ---------------------------------- #
    def _components(self):
        edges = {(rotclass(a[0]), genloop(a[0])) for a in self.arcs}
        self.edges = edges
        parent = {}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for cl, lp in edges:
            parent.setdefault(("C", cl), ("C", cl))
            parent.setdefault(("L", lp), ("L", lp))
        for cl, lp in edges:
            ra, rb = find(("C", cl)), find(("L", lp))
            if ra != rb:
                parent[ra] = rb

        self.comp = {x: find(x) for x in parent}
        roots = sorted({self.comp[x] for x in parent}, key=str)
        self.cid = {r: i for i, r in enumerate(roots)}
        self.kappa = len(roots)
        self.beta = len(edges) - len(parent) + self.kappa
        self.eta = self.e - self.beta

        # per-component: arcs, loops, classes, deficiency, cycle rank
        self.iL: dict = {}
        for a in self.arcs:
            self.iL[genloop(a[0])] = self.iL.get(genloop(a[0]), 0) + 1
        self.cinfo = {}
        for i in range(self.kappa):
            self.cinfo[i] = dict(loops=set(), classes=set(), edges=0)
        for cl, lp in edges:
            i = self.cid[self.comp[("L", lp)]]
            self.cinfo[i]["loops"].add(lp)
            self.cinfo[i]["classes"].add(cl)
            self.cinfo[i]["edges"] += 1
        for i, d in self.cinfo.items():
            d["Delta"] = sum((self.n - 1) - self.iL[L] for L in d["loops"])
            nv = len(d["loops"]) + len(d["classes"])
            d["beta"] = d["edges"] - nv + 1

    # ---- maximal weight-2 blocks and chronological component runs -------- #
    def _blocks(self):
        comp_of_arc = [self.cid[self.comp[("L", genloop(a[0]))]] for a in self.arcs]
        self.comp_of_arc = comp_of_arc

        # Locate the metric edge between each consecutive pair of arcs.
        # Arc j starts immediately after exactly one non-weight-1 edge.
        boundary_by_right_arc = {}
        for i, (w, _dp, _dc, _dv) in enumerate(self.dpcv):
            left = self.arc_of_vertex[i]
            right = self.arc_of_vertex[i + 1]
            if left == right:
                continue
            if right != left + 1:
                raise AssertionError(("nonconsecutive arc boundary", i, left, right))
            boundary_by_right_arc[right] = (i, w)
        if len(boundary_by_right_arc) != len(self.arcs) - 1:
            raise AssertionError("failed to recover every inter-arc boundary")

        # These are the paper's blocks: maximal runs of arcs joined by weight 2.
        weight2_blocks = []
        for j, c in enumerate(comp_of_arc):
            if j and boundary_by_right_arc[j][1] == 2:
                if weight2_blocks[-1]["comp"] != c:
                    raise AssertionError(
                        ("weight-2 block crosses D(P) components",
                         weight2_blocks[-1]["comp"], c)
                    )
                weight2_blocks[-1]["arcs"].append(j)
            else:
                weight2_blocks.append(dict(comp=c, arcs=[j]))
        for b in weight2_blocks:
            first, last = self.arcs[b["arcs"][0]], self.arcs[b["arcs"][-1]]
            b["entry"] = first[0]
            b["exit"] = last[-1]
        self.weight2_blocks = weight2_blocks

        # Historical ``Path.blocks`` grouped consecutive arcs by component
        # colour. Name that object accurately, while retaining the alias for
        # callers that rely on its entry/exit and indexing semantics.
        component_runs = []
        for b in weight2_blocks:
            if component_runs and component_runs[-1]["comp"] == b["comp"]:
                component_runs[-1]["arcs"].extend(b["arcs"])
            else:
                component_runs.append(
                    dict(comp=b["comp"], arcs=list(b["arcs"]))
                )
        for run in component_runs:
            first, last = self.arcs[run["arcs"][0]], self.arcs[run["arcs"][-1]]
            run["entry"] = first[0]
            run["exit"] = last[-1]
        self.component_runs = component_runs
        self.blocks = self.component_runs

        # t_H counts maximal weight-2 blocks; r_H counts chronological
        # component runs. ``b_H`` remains a compatibility spelling of t_H.
        self.t_H, self.r_H = {}, {}
        for b in weight2_blocks:
            self.t_H[b["comp"]] = self.t_H.get(b["comp"], 0) + 1
        for run in component_runs:
            self.r_H[run["comp"]] = self.r_H.get(run["comp"], 0) + 1
        self.b_H = self.t_H

        # Exact P6 weights live on boundaries of maximal weight-2 blocks.
        self.eta_conn = self.eta_int = 0
        self.crossings, self.internals = [], []
        for b1, b2 in zip(weight2_blocks, weight2_blocks[1:]):
            right_arc = b2["arcs"][0]
            i, w = boundary_by_right_arc[right_arc]
            if w < 3:
                raise AssertionError(("nonmaximal weight-2 block boundary", i, w))
            ca, cb = b1["comp"], b2["comp"]
            charge = w - 3 if ca != cb else w - 2
            rec = dict(i=i, w=w, defect=self.defect[i], charge=charge, frm=ca, to=cb,
                       a=self.verts[i], b=self.verts[i + 1])
            if ca != cb:
                self.crossings.append(rec)
                self.eta_conn += charge
            else:
                self.internals.append(rec)
                self.eta_int += charge

            if self.simple and self.defect[i] != charge:
                raise AssertionError(
                    ("P6 boundary charge disagrees with edge defect",
                     i, w, ca, cb, self.defect[i], charge)
                )

        self.skips = 0
        for i, (w, _dp, _dc, _dv) in enumerate(self.dpcv):
            # improper skip: stays in the same rotation class, jumping shift(y)
            if w != 1 and self.verts[i + 1] == shift(shift(self.verts[i])):
                self.skips += 1

        # eta_rev counts revisits (extra runs); J_int counts internal splices
        # (extra maximal blocks inside one component run).
        self.X = sum(
            b1["comp"] != b2["comp"]
            for b1, b2 in zip(weight2_blocks, weight2_blocks[1:])
        )
        self.eta_rev = sum(v - 1 for v in self.r_H.values())
        self.J_int = sum(self.t_H[c] - self.r_H[c] for c in self.t_H)
        self.j = self.beta + self.eta_rev + self.J_int
        if self.eta_rev != self.X - self.kappa + 1:
            raise AssertionError("eta_rev != X - kappa + 1")
        if self.simple and self.eta_conn + self.eta_int + self.eta_rev != self.eta:
            raise AssertionError("P6 eta decomposition has a residual")

    # ---- phase cells ----------------------------------------------------- #
    def phase_cell(self, z):
        """Omega(z) = {Lambda(z), Lambda(Qz), ...}, Lambda(z) = genLoop(shift z).

        Q has order n-2, so the cell has n-2 elements.
        """
        out, x = set(), z
        for _ in range(self.n - 2):
            out.add(genloop(shift(x)))
            x = Q(x)
        return frozenset(out)

    # ---- virtual break state, h_reset ------------------------------------ #
    def virtual_break_state(self, run):
        """z = S^g(physical exit), g = d_H.  MATH.md 8.19.1, identity L1.

        The break state is NOT the physical exit when the block is truncated by a
        gap: the physical exit is P^g(z) = T_g(z), and z = S^g(exit) recovers it.
        At g = 0 the two coincide, which is why every Delta_H = 0 witness agreed
        with the old convention and 0 of 36,659 positive-gap components did.

        SCOPE: g is taken to be the component's total deficiency, which is the
        exposed gap only for a component realized as ONE terminal contiguous
        gapped block (r_H = t_H = 1).  Every witness in load_cases() satisfies
        that.  A split or closed deficient block (MATH.md 8.19.3) needs a
        per-block gap instead, so refuse rather than guess.
        """
        c = run["comp"]
        g = self.cinfo[c]["Delta"]
        if g and (self.r_H.get(c, 1) != 1 or self.t_H.get(c, 1) != 1):
            raise AssertionError(
                ("deficient component is not a single terminal block, so its "
                 "exposed gap is not d_H -- supply a per-block gap",
                 c, g, self.r_H.get(c), self.t_H.get(c)))
        x = run["exit"]
        for _ in range(g):
            x = A(x)                            # A = S:  z1 z3 z4 z5 z6 z2
        return x

    def h_reset(self):
        """Components that are deficient or cyclic -- the reset-bound charge."""
        return sum(1 for d in self.cinfo.values()
                   if d["Delta"] > 0 or d["beta"] > 0)

    # ---- transfers, in the CORRECTED convention -------------------------- #
    # The break state of a block with exposed gap g is the VIRTUAL state
    # z = S^g(physical exit); the physical exit is P^g(z) = T_g(z).  Verified
    # over all 720 states and g = 0..4 (3,600 cases each, 0 failures) and on
    # 3,420 transitions of 36,659 positive-gap components -- MATH.md 8.19.1-2.
    #     within a block   entry = tau2(z)
    #     between blocks   z_{i+1} = Q(T_i z_i),  so T_i z_i = Qinv(z_{i+1})
    def transfers(self):
        """Per component-run transition: d with T=P^d, or None if no power fits."""
        out = []
        B = self.component_runs
        for i, (b1, b2) in enumerate(zip(B, B[1:])):
            target = Qinv(self.virtual_break_state(b2))
            d, x, found = 0, self.virtual_break_state(b1), None
            for d in range(self.n):            # P has order dividing n-1 here
                if x == target:
                    found = d
                    break
                x = P(x)
            out.append(dict(i=i, frm=b1["comp"], to=b2["comp"],
                            Delta_H=self.cinfo[b1["comp"]]["Delta"],
                            beta_H=self.cinfo[b1["comp"]]["beta"],
                            virtual_break_state=self.virtual_break_state(b1),
                            physical_exit=b1["exit"],
                            d=found))
        return out

    def one_face(self):
        """entry = tau2(z), z the VIRTUAL break state -- the one-face test."""
        return [
            run["comp"]
            for run in self.component_runs
            if tau2(self.virtual_break_state(run)) != run["entry"]
        ]

    # ---- report ---------------------------------------------------------- #
    def report(self, name: str) -> None:
        print(f"=== {name}   length {self.length}, n = {self.n}")
        if not self.simple:
            print(f"  *** RECOVERED PATH IS NOT SIMPLE: {len(self.verts)} vertices, "
                  f"{len(set(self.verts))} distinct.  R/s/Delta/beta below are "
                  f"PARSE-DEPENDENT and are not the framework's profile. ***")
        print(f"  p={self.p} c={self.c} v={self.v} R={self.R} s={self.s} "
              f"Delta={self.Delta} | e={self.e} r={self.r} l={self.l} "
              f"kappa={self.kappa} beta={self.beta} eta={self.eta}")
        tot = sum(self.defect)
        print(f"  per-edge defects sum to {tot}  (must equal e = {self.e}): "
              f"{'OK' if tot == self.e else '*** MISMATCH ***'}")
        print(f"  eta split: eta_conn={self.eta_conn} eta_int={self.eta_int} "
              f"eta_rev={self.eta_rev}  -> total {self.eta_conn+self.eta_int+self.eta_rev}"
              f"   (eta = {self.eta})")
        print(f"  improper skips (shift^2): {self.skips};  "
              f"weight-2 blocks={len(self.weight2_blocks)}, "
              f"component runs={len(self.component_runs)} over {self.kappa} components")
        nz = [r for r in self.crossings if r["defect"]] + \
             [r for r in self.internals if r["defect"]]
        if nz:
            print(f"  defect-carrying edges ({len(nz)}):")
            for r in nz[:12]:
                kind = "crossing" if r["frm"] != r["to"] else "internal"
                print(f"     edge {r['i']:>4}  w={r['w']}  defect={r['defect']}  "
                      f"{kind}  comp {r['frm']} -> {r['to']}")
        # transfers, in the calibrated convention
        tr = self.transfers()
        bad = self.one_face()
        print(f"  component-run one-face test (entry = tau2(z), z virtual): "
              f"{len(self.component_runs) - len(bad)}/{len(self.component_runs)} runs pass"
              + (f"  failures in components {sorted(set(bad))}" if bad else ""))
        dcount: dict = {}
        for t in tr:
            dcount[t["d"]] = dcount.get(t["d"], 0) + 1
        print(f"  transfers T = P^d across {len(tr)} transitions, d -> count: "
              f"{dict(sorted(dcount.items(), key=lambda kv: (kv[0] is None, kv[0])))}")
        mismatch = [t for t in tr if t["d"] is not None and t["d"] != t["Delta_H"]]
        nofit = [t for t in tr if t["d"] is None]
        print(f"    d = Delta_H of the source component: "
              f"{len(tr) - len(mismatch) - len(nofit)}/{len(tr)}"
              f"   ({len(mismatch)} disagree, {len(nofit)} fit no power of P)")
        print(f"    FRESH RESETS (no power of P fits) = {len(nofit)}")

        # Phase cells in chronological component-run order. This is the legacy
        # diagnostic, not a count of the paper's maximal weight-2 blocks.
        seen_cells = set()
        for run in self.component_runs:
            seen_cells.add(self.phase_cell(self.virtual_break_state(run)))
        _h = self.h_reset()
        _cellcap = 1 + self.eta + _h
        print(f"  distinct phase cells encountered: {len(seen_cells)}   "
              f"(bound: <= 1 + eta + h_reset = {_cellcap}, h_reset = {_h})   "
              f"{'OK' if len(seen_cells) <= _cellcap else '*** VIOLATED ***'}")
        # Computed outside the f-string: a nested same-quote f-string needs
        # PEP 701 (Python 3.12+), and this file must run on the oldest Python a
        # reviewer is likely to have.  The RAW bound (n-2)(1+eta) holds only for
        # reset-good objects (h_reset = 0); the unconditional form charges the
        # deficient or cyclic components separately -- paper App. C.1, MATH.md
        # 8.23.1, ERRATA.md (thm:872-saturated, withdrawn).
        _cap = (self.n - 1) * _h + (self.n - 2) * (1 + self.eta)
        if self.kappa > _cap:
            _verdict = "*** VIOLATED ***"
        elif self.kappa == _cap:
            _verdict = "OK (TIGHT)"
        else:
            _verdict = "OK"
        print(f"  kappa <= (n-1)h_reset + (n-2)(1+eta) = {_cap}: "
              f"kappa = {self.kappa}  {_verdict}"
              + ("" if _h == 0 else
                 f"   [raw (n-2)(1+eta) = {(self.n - 2) * (1 + self.eta)} does NOT "
                 f"apply: h_reset = {_h}]"))
        prof = {}
        for i, d in self.cinfo.items():
            key = (d["Delta"], d["beta"], self.t_H.get(i, 0), len(d["loops"]))
            prof[key] = prof.get(key, 0) + 1
        print("  component profile (Delta_H, beta_H, t_H, #loops) -> count:")
        for k in sorted(prof):
            print(f"     {k} -> {prof[k]}")
        print()


# --------------------------------------------------------------------------- #
# transfer-convention calibration against a known pure Q-run
# --------------------------------------------------------------------------- #

def calibrate(pth: Path, name: str) -> None:
    """Houston's 872 has e = 0 and four full components: a pure Q-run.

    Whichever of the candidate relations below holds on consecutive blocks is the
    convention Pro's `z_{i+1} = Q(T_i z_i)` uses (with T_i = I when full).
    """
    print(f"--- transfer calibration on {name} "
          f"(e={pth.e}, beta={pth.beta}, eta={pth.eta}, "
          f"component runs={len(pth.component_runs)})")
    cands = {
        "unshift(exit) -> Q":            lambda x: Q(unshift(x)),
        "exit -> Q":                     lambda x: Q(x),
        "tau2(unshift(exit))":           lambda x: tau2(unshift(x)),
        "unshift(exit) -> A":            lambda x: A(unshift(x)),
        "unshift(exit) -> P":            lambda x: P(unshift(x)),
    }
    reads = {
        "unshift(entry)": unshift,
        "entry":          lambda x: x,
        "tau2(entry)":    tau2,
    }
    for cname, f in cands.items():
        for rname, g in reads.items():
            hits = 0
            for b1, b2 in zip(pth.component_runs, pth.component_runs[1:]):
                if f(b1["exit"]) == g(b2["entry"]):
                    hits += 1
            n_pairs = len(pth.component_runs) - 1
            if hits:
                print(f"    {cname:<28} == {rname:<16} : {hits}/{n_pairs}"
                      + ("   <-- HOLDS THROUGHOUT" if hits == n_pairs else ""))
    print()


# --------------------------------------------------------------------------- #

def load_cases():
    root = ROOT.parent
    cases = [("n=4 minimal 33", 4, "123412314231243121342132413214321")]
    census = root / "data" / "n5_minimal_census.txt"
    if not census.exists():
        # A missing witness file must never shrink the universe in silence: every
        # caller iterating load_cases() would then "verify" one case and report a
        # pass.  Say so, loudly, on stderr.
        print(f"WARNING: {census} absent -- load_cases() is returning a SMALLER "
              "universe than it should; any check over it proves less than it "
              "claims.", file=sys.stderr)
    if census.exists():
        # Names must be UNIQUE.  They were not: both (1,0) witnesses carry the tag
        # "e=1 v=6 s=0" and all six (0,1) witnesses carry "e=0 v=7 s=4", so any
        # caller deduping by name silently kept one witness per stratum and dropped
        # the other six.  That is the incomplete-count failure mode this campaign
        # was burned by on 2026-07-25 -- here it hit our own loader.  Index them.
        for i, line in enumerate(census.read_text().splitlines(), start=1):
            if ":" in line:
                tag = line.split("(")[1].split(")")[0]
                cases.append((f"n=5 minimal 153 #{i} [{tag}]", 5,
                              line.split(":", 1)[1].strip()))
    for nm, fn in (("n=6 Houston 872", "houston_872_raw.txt"),
                   ("n=6 our 873", "superperm_n6_873.txt")):
        f = root / "data" / fn
        if f.exists():
            cases.append((nm, 6, f.read_text().strip()))
    # The ONLY witness we hold with Delta > 0 (word sha256 0beb1c3e...; see
    # witnesses/README.md and ERRATA.md, thm:872-saturated).  Every case above is
    # saturated, so WITHOUT it this universe cannot discriminate the +Delta term
    # in kappa, the raw reset bound from its generalization, or the virtual break
    # state from the physical exit -- the three places where the saturated sector
    # and the general theorem disagree.  Omitting it is precisely the
    # silently-narrowed-universe failure mode this campaign was burned by.
    f = root / "witnesses" / "872_nonsaturated_counterexample.txt"
    if f.exists():
        cases.append(("n=6 nonsaturated 872 [Delta=2]", 6, f.read_text().strip()))
    else:
        print(f"WARNING: {f} absent -- load_cases() is returning a universe with "
              "NO Delta>0 witness; any check over it is a saturated-sector check "
              "only and proves less than it claims.", file=sys.stderr)
    return cases


def main() -> int:
    cases, only, seen = load_cases(), [], set()
    for c in cases:
        if c[0] in seen:
            continue
        seen.add(c[0])
        only.append(c)
    if "--calibrate" in sys.argv:
        for name, n, s in only:
            calibrate(Path(s, n), name)
        return 0
    for name, n, s in only:
        Path(s, n).report(name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
