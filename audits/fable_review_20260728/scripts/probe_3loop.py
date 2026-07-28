"""3-loop conformance probe of the PRODUCTION kernel generator.

Compares general_kernel_generator.enumerate_kernels against an independent
brute force on a restricted loop subuniverse, at 3 loops, beta in {0,1,2},
all deltas. This is precisely the regime GAPS.md 7(a) says is invisible to
the shipped 2-loop census: a cyclic kernel carrying a tree-like attachment
requires an r=1 addition AFTER the cycle closes (in some orders), and an
r>=2 rule would under-generate. Read-only import from the TOSHIBA volume.
"""
import sys
from itertools import combinations

sys.path.insert(0, "/Volumes/TOSHIBA/superperm_a6_872_handoff_20260728/superperm_n6/pro/r0r1/superperm_certificate_pipeline")
import general_kernel_generator as G

# pick a subuniverse of loops that actually share classes (so cycles exist)
# take loop 0 and loops sharing >=1 class with it, then a couple of others
root_classes = set(G.LOOP_CLASSES[0])
cand = [l for l in range(144) if set(G.LOOP_CLASSES[l]) & root_classes]
SUB = sorted(set(cand[:8] + list(range(0, 6))))[:10]
print("subuniverse loops:", SUB)
allowed_mask = sum(1 << l for l in SUB)

def masks_of(l):
    cs = G.LOOP_CLASSES[l]
    for bits in range(1, 32):
        cm = em = 0
        deg = 0
        for i, c in enumerate(cs):
            if bits >> i & 1:
                cm |= 1 << c
                em |= 1 << G.FLAG_ID[(c, l)]
                deg += 1
        yield cm, em, 5 - deg

# --- brute force: every connected 3-loop kernel on SUB, any beta, any delta
def stats(edge_mask):
    pairs = []
    m = edge_mask
    while m:
        b = m & -m
        pairs.append(G.FLAG_PAIR[b.bit_length() - 1])
        m -= b
    loops = {l for _, l in pairs}
    classes = {c for c, _ in pairs}
    # connectivity
    adj = {}
    for c, l in pairs:
        adj.setdefault(("c", c), []).append(("l", l))
        adj.setdefault(("l", l), []).append(("c", c))
    start = next(iter(adj))
    seen = {start}; stack = [start]
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w); stack.append(w)
    conn = len(seen) == len(adj)
    beta = len(pairs) - len(adj) + 1
    delta = sum(5 - sum(1 for _, ll in pairs if ll == l) for l in loops)
    return conn, beta, delta

brute = {}  # (beta, delta) -> set of edge masks
per_loop_masks = {l: list(masks_of(l)) for l in SUB}
for trio in combinations(SUB, 3):
    a, b, c = trio
    for cma, ema, da in per_loop_masks[a]:
        for cmb, emb, db in per_loop_masks[b]:
            for cmc, emc, dc in per_loop_masks[c]:
                em = ema | emb | emc
                conn, beta, delta = stats(em)
                if conn:
                    brute.setdefault((beta, delta), set()).add(em)

print("brute-force census by (beta, delta):")
for k in sorted(brute):
    print("  beta=%d delta=%2d : %d" % (k[0], k[1], len(brute[k])))

# --- generator side, canonical_root=True (default), per (beta, delta)
bad = 0
for (beta, delta), want in sorted(brute.items()):
    spec = G.GeneratorSpec(target_loops=3, target_beta=beta, target_delta=delta,
                           allowed_loop_mask=allowed_mask)
    got = {r.edge_mask for r in G.enumerate_kernels(spec)}
    sd = want ^ got
    status = "OK " if not sd else "FAIL"
    if sd:
        bad += 1
    print("%s beta=%d delta=%2d brute=%6d gen=%6d symdiff=%d"
          % (status, beta, delta, len(want), len(got), len(sd)))

# --- also probe the PRODUCTION configuration: canonical_root=False, fixed root,
#     required incidence, forbidden classes -- for beta=0 trees (what the four
#     cells actually consume) AND beta=1 (what the theorem also promises)
root = SUB[0]
req_class = G.LOOP_CLASSES[root][0]
for beta in (0, 1):
    for delta in range(0, 9):
        key = (beta, delta)
        if key not in brute:
            continue
        want = {em for em in brute[key]
                if (em >> G.FLAG_ID[(req_class, root)]) & 1}
        spec = G.GeneratorSpec(target_loops=3, target_beta=beta, target_delta=delta,
                               required_loop_ids=(root,),
                               required_incidences=((req_class, root),),
                               allowed_loop_mask=allowed_mask,
                               canonical_root=False, fixed_root_loop=root)
        got = {r.edge_mask for r in G.enumerate_kernels(spec)}
        sd = want ^ got
        if sd:
            bad += 1
        print("%s fixed-root beta=%d delta=%d brute=%5d gen=%5d symdiff=%d"
              % ("OK " if not sd else "FAIL", beta, delta, len(want), len(got), len(sd)))

print("RESULT:", "ALL AGREE" if bad == 0 else "%d MISMATCHES" % bad)
