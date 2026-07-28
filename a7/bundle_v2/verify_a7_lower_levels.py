#!/usr/bin/env python3
"""Independent receipt for the ordinary master-capacity kills at delta 8, 9, 10.

This script does not import the delta-11 verifier.  It rebuilds the conservative
partition-closure cap from the frozen exact table M_7(0..21), computes its
max-plus convolutions, and checks the deliberately enlarged branch universe
0 <= beta <= j.  The load-bearing receipts are margins 27, 16, and 5.
"""
from __future__ import annotations
from proof_checks import require

CAP=(5,5,9,9,13,13,16,16,20,20,24,24,27,27,31,31,34,34,36,38,40,41)
NEG=-10**9

need=[0]*43
for k in range(1,42):
    need[k]=next(g for g,v in enumerate(CAP) if v>=k)
need[42]=22  # certified lower bound from M_7(21)=41; exactness is not claimed

mincost=[0]*241
for n in range(1,len(mincost)):
    mincost[n]=max(need[k]+mincost[n-k] for k in range(1,min(42,n)+1))
W=[max(n for n,c in enumerate(mincost) if c<=g) for g in range(67)]
require(tuple(W[:22])==CAP,'small-budget partition closure does not reproduce M_7(0..21)')

F=[[NEG]*len(W) for _ in range(90)]
for g in range(len(W)):F[0][g]=0
for c in range(1,len(F)):
    for g in range(len(W)):
        F[c][g]=max(W[a]+F[c-1][g-a] for a in range(g+1))

def level_receipt(delta:int):
    total=0;survivors=0;minimum=10**9;arg=None
    for e in range(delta+1):
        l=delta-e
        for j in range(e+1):
            x=e-j
            for s in range(6*l+1):
                D=6*l-s
                for beta in range(j+1):
                    total+=1;q=j-beta;kappa=120+l-s+beta
                    hs=(0,) if j==0 else range(1,j+1)
                    bound=max(h+F[1+x+h+q][D] for h in hs)
                    margin=kappa-bound
                    if margin<minimum:
                        minimum=margin;arg=(e,l,s,j,beta,q,x,D,kappa,bound)
                    if margin<=0:survivors+=1
    return total,survivors,minimum,arg

def main():
    expected={8:(2145,0,27),9:(3190,0,16),10:(4576,0,5)}
    for d in (8,9,10):
        total,survivors,margin,arg=level_receipt(d)
        require((total,survivors,margin)==expected[d],
                f'delta={d} receipt mismatch: got={(total,survivors,margin)}, expected={expected[d]}')
        require(arg is not None and arg[8]-arg[9]==margin,
                f'delta={d} minimizing branch does not realize the reported margin')
        print(f'delta={d} branches={total} survivors={survivors} min_margin={margin} arg={arg}')
    # The branch cited in bundle v1 is not the minimum-margin branch under the
    # uniform-W calculation; it fails more strongly, by 33.
    cited=(0,8,0,0,0)
    e,l,s,j,beta=cited;q=j-beta;x=e-j;D=6*l-s;kappa=120+l-s+beta
    hs=(0,);bound=max(h+F[1+x+h+q][D] for h in hs)
    require((D,kappa,bound,kappa-bound,W[48])==(48,128,95,33,95),
            'cited delta=8 branch receipt mismatch')
    print('cited_delta8_branch=(e=0,l=8,s=0,j=0,beta=0) '
          'Delta=48 kappa=128 bound=W(48)=95 margin=33')
    print('PASS lower levels: delta8 margin=27; delta9 margin=16; delta10 margin=5')
if __name__=='__main__':main()
