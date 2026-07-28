#!/usr/bin/env python3
"""Independent arithmetic cross-check for the conditional a(7)>=5896 rung.

This implementation does not import the primary verifier and uses an inverse
capacity/min-plus formulation rather than its forward one-chain construction.
"""
from __future__ import annotations
from proof_checks import require
from collections import Counter
CAP=[5,5,9,9,13,13,16,16,20,20,24,24,27,27,31,31,34,34,36,38,40,41]
LEVEL=11
BAD=-10**8

# Minimum certified cost of an arbitrary consecutive piece of k<=42 macros.
need=[0]*43
for k in range(1,43):
    need[k]=next((g for g,v in enumerate(CAP) if v>=k),22)

# Superadditive closure: choose the most expensive certified partition.
mincost=[0]*241
for n in range(1,len(mincost)):
    mincost[n]=max(need[k]+mincost[n-k] for k in range(1,min(42,n)+1))
W=[]
for g in range(73):W.append(max(n for n,c in enumerate(mincost) if c<=g))
require(W[:22]==CAP and W[66]==130 and mincost[131]==67, 'verification failed: crosscheck_a7_5896.py:24')

# At-most-budget max-plus tables.
F=[[BAD]*len(W) for _ in range(90)]
for g in range(len(W)):F[0][g]=0
for c in range(1,len(F)):
    for g in range(len(W)):
        best=BAD
        for a in range(g+1):best=max(best,W[a]+F[c-1][g-a])
        F[c][g]=best

def endpoint(K,G):
    # Use an exact-budget DP and maximize over every total <=G.
    e=[max(0,x-1) for x in W]
    dp={(0,0):0}
    for i in range(K):
        nd={}
        for (used,_),v in dp.items():
            for a in range(G-used+1):
                nd[(used+a,i+1)]=max(nd.get((used+a,i+1),BAD),v+e[a])
        dp=nd
    ans=0
    for (used,_),v in dp.items():
        for a in range(G-used+1):ans=max(ans,v+W[a])
    return ans

master=[]
for e in range(LEVEL+1):
    l=LEVEL-e
    for j in range(e+1):
        x=e-j
        for s in range(6*l+1):
            D=6*l-s
            for beta in range(j+1):
                q=j-beta;kappa=120+l-s+beta
                hvals=(0,) if j==0 else range(1,j+1)
                possible=False
                for h in hvals:
                    if kappa-h<=F[1+x+h+q][D]:possible=True;break
                if possible:
                    master.append((e,l,s,j,beta,q,x,D,kappa,131-x-s,66-6*beta-6*x-s))
require(len(master)==62, 'verification failed: crosscheck_a7_5896.py:65')

portfolio=[]
for b in master:
    e,l,s,j,beta,q,x,D,kappa,B,Gamma=b
    choices=[]
    for qa in range(q+1):
        lo=int(beta+qa>0);hi=min(s-beta,beta+qa)
        for h in range(lo,hi+1):
            blocks=qa+h;budget=Gamma-6*qa;macros=B-blocks
            if budget>=0 and macros<=F[1+x+blocks][budget]:
                choices.append((qa,h,blocks,budget,macros))
    if choices:portfolio.append((b,choices))
require(len(portfolio)==14 and Counter(b[2] for b,_ in portfolio)==Counter({4:7,6:7}), 'verification failed: crosscheck_a7_5896.py:78')

signatures=set()
for b,choices in portfolio:
    x=b[6]
    require(x==0, 'verification failed: crosscheck_a7_5896.py:83')
    for qa,h,K,G,N in choices:
        # Positive hard deficiency would leave G-1 or less.
        require(G==0 or N>F[1+K][G-1], 'verification failed: crosscheck_a7_5896.py:86')
        t=endpoint(K,G);require(N>t, 'verification failed: crosscheck_a7_5896.py:87')
        signatures.add((b[2],qa,K,G,N,F[1+K][G],t))
require(signatures=={
    (4,4,8,38,119,120,112),
    (6,4,8,36,117,117,109),
    (6,5,10,30,115,115,105),
    (6,6,12,24,113,113,101),
}, 'verification failed: crosscheck_a7_5896.py:89')
print('PASS independent arithmetic: partition_cap_W66=130; master=62; portfolio=14; endpoint residual=0; a(7)>=5896 conditional')
