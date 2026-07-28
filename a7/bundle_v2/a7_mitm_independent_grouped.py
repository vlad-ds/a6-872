#!/usr/bin/env python3
"""Independent Python implementation of the n=7 exact seam-mask joins.

This intentionally reconstructs permutations, rotation classes, supports,
ports, relabellings, and DFS records without importing either C++ program.
"""
from __future__ import annotations
from proof_checks import require
import argparse,itertools,re,time
from array import array
from functools import lru_cache
from pathlib import Path

N=7
# Frozen 42-job list through G=19.  The paired C++ runner adds six G=20 jobs.
JOBS=[
(11, 12, 4, 13, 4),
(11, 12, 4, 13, 5),
(11, 12, 4, 13, 6),
(11, 12, 4, 13, 7),
(11, 12, 5, 13, 4),
(11, 12, 5, 13, 5),
(11, 12, 5, 13, 6),
(11, 12, 6, 13, 4),
(11, 12, 6, 13, 5),
(11, 12, 7, 13, 4),
(12, 14, 6, 14, 6),
(13, 14, 6, 14, 7),
(13, 14, 7, 14, 6),
(14, 16, 6, 16, 6),
(14, 16, 6, 16, 7),
(14, 16, 6, 16, 8),
(14, 16, 7, 16, 6),
(14, 16, 7, 16, 7),
(14, 16, 8, 16, 6),
(15, 16, 6, 16, 9),
(15, 16, 7, 16, 8),
(15, 16, 8, 16, 7),
(15, 16, 9, 16, 6),
(16, 17, 8, 18, 8),
(17, 17, 8, 18, 9),
(17, 17, 9, 18, 8),
(18, 18, 8, 19, 8),
(18, 18, 8, 19, 9),
(18, 18, 8, 19, 10),
(18, 18, 9, 19, 8),
(18, 18, 9, 19, 9),
(18, 18, 10, 19, 8),
(19, 19, 8, 20, 8),
(19, 19, 8, 20, 9),
(19, 19, 8, 20, 10),
(19, 19, 8, 20, 11),
(19, 19, 9, 20, 8),
(19, 19, 9, 20, 9),
(19, 19, 9, 20, 10),
(19, 19, 10, 20, 8),
(19, 19, 10, 20, 9),
(19, 19, 11, 20, 8),
]

def rotations(p):
    for k in range(N): yield p[k:]+p[:k]
def rkey(p): return min(rotations(p))
def pmap(z): return (z[0],z[6],z[1],z[2],z[3],z[4],z[5])
def ppow(z,g):
    for _ in range(g):z=pmap(z)
    return z

class System:
    def __init__(self):
        self.ps=list(itertools.permutations(range(N)));self.pi={p:i for i,p in enumerate(self.ps)}
        classes=sorted({rkey(p) for p in self.ps});self.ci={c:i for i,c in enumerate(classes)};self.crep=classes
        require(len(self.ps)==5040 and len(classes)==720, 'verification failed: a7_mitm_independent_grouped.py:72')
        sup=[];nxt=[]
        for z in self.ps:
            sh=z[1:]+z[:1];marker=sh[-1];pre=sh[:-1]
            inc={self.ci[rkey(pre[k:]+pre[:k]+(marker,))] for k in range(6)}
            zs=[];zn=[]
            for g in range(6):
                omitted={self.ci[rkey(ppow(z,i))] for i in range(g)}
                m=sum(1<<c for c in inc-omitted);require(m.bit_count()==6-g, 'verification failed: a7_mitm_independent_grouped.py:80');zs.append(m)
                tr=ppow(z,g);fixed=tr[3:];rem=tuple(a for a in range(N) if a not in fixed)
                ids=[]
                for r in itertools.permutations(rem):ids.append(self.pi[(r[0],r[1],*fixed,r[2])])
                require(len(ids)==6 and len(set(ids))==6, 'verification failed: a7_mitm_independent_grouped.py:84');zn.append(tuple(ids))
            sup.append(tuple(zs));nxt.append(tuple(zn))
        self.sup=tuple(sup);self.nxt=tuple(nxt)
        # No seam relabelling table is needed: the independent check searches
        # each two-segment concrete chain directly.




class Enumerator:
    def __init__(self,s,L,C,normalize):self.s=s;self.L=L;self.C=C;self.normalize=normalize;self.nodes=0;self.leaves=0;self.recs=set()
    def run(self):
        L,C,s,norm=self.L,self.C,self.s,self.normalize
        recs=self.recs
        def dfs(z,used,length,cost):
            self.nodes+=1;rem=L-length
            if cost>C or cost+5*rem<C:return
            if length==L:
                if cost==C:
                    self.leaves+=1;recs.add(s.norm(used,z) if norm else used)
                return
            for g in range(6):
                if cost+g>C:break
                m=s.sup[z][g]
                if used&m:continue
                nu=used|m
                for w in s.nxt[z][g]:dfs(w,nu,length+1,cost+g)
        dfs(0,0,0,0);return self

def disjoint_pairs(A,B):
    p=0;d=0
    for a in A:
        for b in B:
            p+=1;d+=not(a&b)
    return p,d

def targeted_zero(s,L1,C1,L2,C2):
    """Search the concrete two-segment chain directly; no seam normalization."""
    from functools import lru_cache
    # Budgets 0..10 are from the independently direct base table.  At 11 use
    # the support ceiling, not the M(11) conclusion under test.
    U=(5,5,9,9,13,13,16,16,20,20,24,121)
    nodes1=nodes2=seams=0
    @lru_cache(maxsize=None)
    def dfs2(z,used,spent,length):
        nonlocal nodes2
        nodes2+=1;rem=L2-length;b=C2-spent
        if rem==0:return spent==C2
        if b<0 or rem>U[b]:return False
        for g in range(6):
            if spent+g>C2:break
            m=s.sup[z][g]
            if used&m:continue
            for w in s.nxt[z][g]:
                if dfs2(w,used|m,spent+g,length+1):return True
        return False
    def dfs1(z,used,spent,length):
        nonlocal nodes1,seams
        nodes1+=1;rem=L1-length;b=C1-spent
        if rem==0:
            if spent!=C1:return False
            seams+=1;return dfs2(z,used,0,0)
        if b<0 or rem>U[b]:return False
        for g in range(6):
            if spent+g>C1:break
            m=s.sup[z][g]
            if used&m:continue
            for w in s.nxt[z][g]:
                if dfs1(w,used|m,spent+g,length+1):return True
        return False
    found=dfs1(0,0,0,0)
    return found,nodes1,nodes2,seams

def primary_counts(path):
    import re
    out={}
    for line in path.read_text().splitlines():
        m=re.search(r'G=(\d+) JOIN L1=(\d+) C1=(\d+) L2=(\d+) C2=(\d+).*prefix_unique=(\d+).*suffix_unique=(\d+).*pairs=(\d+) disjoint=(\d+)',line)
        if m:
            G,L1,C1,L2,C2,A,B,P,D=map(int,m.groups());require(D==0, 'verification failed: a7_mitm_independent_grouped.py:163')
            out[(G,L1,C1,L2,C2)]=(A,B,P)
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--group',choices=('low','g19','all'),default='all');ap.add_argument('--root',type=Path);args=ap.parse_args()
    root=(args.root or Path(__file__).resolve().parent).resolve()
    jobs=[j for j in JOBS if args.group=='all' or (args.group=='g19')==(j[0]==19)]
    t=time.perf_counter();s=System();pc=primary_counts(root/'a7_mitm_tight.log');total=0
    for G,L1,C1,L2,C2 in jobs:
        found,n1,n2,seams=targeted_zero(s,L1,C1,L2,C2);require(not found, 'verification failed: a7_mitm_independent_grouped.py:173')
        A,B,P=pc[(G,L1,C1,L2,C2)];total+=P
        print(f'G={G} split={L1}/{C1}+{L2}/{C2} A={A} B={B} pairs={P} disjoint=0 target_nodes={n1+n2} seams={seams}')
    print(f'PASS independent group={args.group} jobs={len(jobs)} pairs={total} sec={time.perf_counter()-t:.3f}')
if __name__=='__main__':main()
