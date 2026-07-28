#!/usr/bin/env python3
"""Arithmetic/structural verifier for the conditional bound a(7) >= 5896.

Imported mathematics: the n-uniform defect/confinement identities, the
first-occurrence canonical clean-component theorem, and the master-capacity
theorem from the accompanying n=6 work.

New finite inputs: the exact relaxed capacities M_7(0..21), independently
checked by direct DFS, seam joins, and targeted continuation search.
"""
from __future__ import annotations
from proof_checks import require
from dataclasses import dataclass
from collections import Counter

BASELINE=5884
DELTA_LEVEL=11
M=(5,5,9,9,13,13,16,16,20,20,24,24,27,27,31,31,34,34,36,38,40,41)
NEG=-10**9

# REQ[k] is a certified lower bound on the gap needed by k macros.
# It is exact for k<=41.  For k=42 we use only REQ[42]>=22, certified
# by M_7(21)=41; no exactness claim at k=42 is needed.
REQ=(0,)+tuple(
    min((g for g,m in enumerate(M) if m>=k),default=22)
    for k in range(1,43)
)
require(REQ[42]==22, 'the certified lower bound used for length 42 must be 22')

def partition_lower(max_len:int):
    """Best additive lower bound on gap cost from disjoint subchains."""
    d=[0]*(max_len+1);pick=[0]*(max_len+1)
    for L in range(1,max_len+1):
        vals=[(REQ[k]+d[L-k],k) for k in range(1,min(42,L)+1)]
        d[L],pick[L]=max(vals)
    return d,pick

def one_chain_upper(max_gap:int):
    # Support gives L <= floor((720+g)/6), so 200 is ample through g=66.
    d,pick=partition_lower(200)
    W=[]
    for g in range(max_gap+1):
        eligible=[L for L,cost in enumerate(d) if cost<=g]
        W.append(max(eligible))
    # The conservative partition closure must reproduce the exact small table.
    require(tuple(W[:22])==M, 'partition closure does not reproduce exact M_7(0..21)')
    return W,d,pick

def convolutions(W,maxc):
    F=[[NEG]*len(W) for _ in range(maxc+1)]
    for g in range(len(W)):F[0][g]=0
    for c in range(1,maxc+1):
        for g in range(len(W)):
            F[c][g]=max(W[a]+F[c-1][g-a] for a in range(g+1))
    return F

def taxed_capacity(W,K,G):
    """Safe endpoint-tax envelope for K pre-hard regions plus one suffix."""
    E=[max(0,w-1) for w in W[:G+1]]
    dp=[NEG]*(G+1);dp[0]=0
    for _ in range(K):
        nxt=[NEG]*(G+1)
        for total in range(G+1):
            nxt[total]=max(dp[total-a]+E[a] for a in range(total+1))
        dp=nxt
    return max(dp[total-a]+W[a] for total in range(G+1) for a in range(total+1))

@dataclass(frozen=True)
class Branch:
    e:int;l:int;s:int;j:int;beta:int;q:int;x:int;Delta:int;kappa:int;B:int;Gamma:int

@dataclass(frozen=True)
class HardSummary:
    qA:int;h:int;K:int;G:int;N:int;capacity:int

def stage1(F):
    """Over-generated master-capacity survivors at delta=11."""
    out=[]
    d=DELTA_LEVEL
    for l in range(d+1):
        e=d-l
        for s in range(6*l+1):
            Delta=6*l-s
            for j in range(e+1):
                x=e-j
                for beta in range(j+1): # deliberately no beta<=s-1 filter
                    q=j-beta;kappa=120+l-s+beta
                    hs=(0,) if j==0 else range(1,j+1)
                    bound=max(h+F[1+x+h+q][Delta] for h in hs)
                    if kappa<=bound:
                        out.append(Branch(e,l,s,j,beta,q,x,Delta,kappa,
                                          120+d-x-s,6*(d-beta-x)-s))
    return out

def hard_summaries(b:Branch,F):
    """Blockwise intervalization outside the genuinely hard portfolio.

    Hard means cyclic, or both multi-loop and multi-block.  qA is the split
    rank inside hard components; h is their number; K=qA+h is their number of
    chronological block occurrences.  Setting hard deficiency to zero is the
    safe, largest clean-budget relaxation.
    """
    out=[]
    for qA in range(b.q+1):
        hmin=1 if b.beta+qA>0 else 0
        hmax=min(b.s-b.beta,b.beta+qA)
        for h in range(hmin,hmax+1):
            K=qA+h;G=b.Gamma-6*qA;N=b.B-K
            if G<0:continue
            cap=F[1+b.x+K][G]
            if N<=cap:out.append(HardSummary(qA,h,K,G,N,cap))
    return out

def main():
    W,cost,pick=one_chain_upper(66);F=convolutions(W,80)
    print('Exact relaxed capacities:')
    print('M7(0..21)='+','.join(map(str,M)))
    print('Conservative partition-closure caps: '+', '.join(f'W({g})={W[g]}' for g in (21,30,36,38,42,48,54,60,62,63,64,65,66)))

    # A transparent certificate for W(66)<=130.
    require(cost[131]==67, '131-macro partition certificate must require 67 gap units')
    parts=[];L=131
    while L:
        k=pick[L];parts.append(k);L-=k
    require(sum(parts)==131 and sum(REQ[k] for k in parts)==67, 'invalid 131-macro partition witness')
    print(f'131-macro local-window certificate: parts={parts}, required_gap=67')

    s1=stage1(F)
    print(f'\nStage 1, conservative master-capacity relaxation: survivors={len(s1)} by_s={dict(sorted(Counter(b.s for b in s1).items()))}')
    s2=[]
    for b in s1:
        hs=hard_summaries(b,F)
        if hs:s2.append((b,hs))
    require(len(s1)==62 and len(s2)==14, f'survivor-count mismatch: stage1={len(s1)} stage2={len(s2)}')
    print(f'Stage 2, blockwise intervalization: survivors={len(s2)}')

    expected=set()
    for l in range(1,8):
        q=11-l;e=q
        expected.add((e,l,4,q,0,q,0,6*l-4,120+l-4,127,62,((4,4,8,38,119,120),)))
        options=[]
        for r in (4,5,6):
            if r<=q:
                vals={(4):(8,36,117,117),(5):(10,30,115,115),(6):(12,24,113,113)}[r]
                K,G,N,cap=vals;options.append((r,r,K,G,N,cap))
        expected.add((e,l,6,q,0,q,0,6*l-6,120+l-6,125,60,tuple(options)))
    got=set()
    for b,hs in s2:
        got.add((b.e,b.l,b.s,b.j,b.beta,b.q,b.x,b.Delta,b.kappa,b.B,b.Gamma,
                 tuple((h.qA,h.h,h.K,h.G,h.N,h.capacity) for h in hs)))
    require(got==expected, 'blockwise intervalization survivor set mismatch')

    # Every surviving hard portfolio must have deficiency zero: spending even
    # one unit lowers its untaxed capacity below the required macro count.
    rows=[]
    for b,hs in s2:
        for h in hs:
            require(h.G==0 or h.N>F[1+b.x+h.K][h.G-1], 'hard portfolio is not forced full')
            require(b.x==0, 'endpoint-tax survivors unexpectedly have x>0')
            tax=taxed_capacity(W,h.K,h.G)
            require(h.N>tax, 'endpoint-tax envelope fails to eliminate a survivor')
            rows.append((b.s,h.qA,h.K,h.G,h.N,h.capacity,tax))
    print('Stage 3, forced-full endpoint tax:')
    for row in sorted(set(rows)):print('  s,qA,K,G,N,untaxed,taxed =',row)
    require(sorted(set(rows))==[
        (4,4,8,38,119,120,112),
        (6,4,8,36,117,117,109),
        (6,5,10,30,115,115,105),
        (6,6,12,24,113,113,101),], 'endpoint-tax signature table mismatch')
    print(f'\nVERIFIED, conditional on the imported abstract theorems: a(7) >= {BASELINE+DELTA_LEVEL+1}')
if __name__=='__main__':main()
