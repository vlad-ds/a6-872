#!/usr/bin/env python3
"""Independent targeted proof that the relaxed n=7 macro capacity M_7(21)=41.

The DFS uses an admissible remaining-length upper-bound cut.  Entries through
budget 20 come from capacities already established independently; the budget-21
entry is their conservative partition-closure cap 48.  The target upper bound
under test is 41, so this cut is non-circular.
"""
from __future__ import annotations
from proof_checks import require
import hashlib,itertools,json,time
N=7
# Admissible remaining-length caps.  Index 21 is a conservative closure cap,
# not the M_7(21) conclusion.
UPPER=(5,5,9,9,13,13,16,16,20,20,24,24,27,27,31,31,34,34,36,38,40,48)

def rotations(p):
    for k in range(len(p)): yield p[k:]+p[:k]
def rkey(p): return min(rotations(p))
def P(z): return (z[0],z[-1],*z[1:-1])
def Ppow(z,g):
    for _ in range(g): z=P(z)
    return z

def build():
    ps=list(itertools.permutations(range(N))); pi={p:i for i,p in enumerate(ps)}
    cs=sorted({rkey(p) for p in ps}); ci={c:i for i,c in enumerate(cs)}
    sup=[];nxt=[]
    for z in ps:
        sh=z[1:]+z[:1]; marker=sh[-1]; pre=sh[:-1]
        inc={ci[rkey(pre[k:]+pre[:k]+(marker,))] for k in range(6)}
        zs=[];zn=[]
        for g in range(6):
            omitted={ci[rkey(Ppow(z,i))] for i in range(g)}
            require(omitted<=inc, 'verification failed: a7_m21_refine.py:26')
            mask=sum(1<<c for c in inc-omitted);require(mask.bit_count()==6-g, 'verification failed: a7_m21_refine.py:27')
            zs.append(mask)
            tr=Ppow(z,g); fixed=tr[3:]; rem=tuple(a for a in range(N) if a not in fixed)
            ids=[]
            for r in itertools.permutations(rem): ids.append(pi[(r[0],r[1],*fixed,r[2])])
            require(len(ids)==6 and len(set(ids))==6, 'verification failed: a7_m21_refine.py:32')
            zn.append(tuple(ids))
        sup.append(tuple(zs));nxt.append(tuple(zn))
    require(len(ps)==5040 and len(cs)==720, 'verification failed: a7_m21_refine.py:35')
    return ps,tuple(sup),tuple(nxt)

def search(sup,nxt,L,C):
    nodes=0;gaps=[];states=[];answer=None
    def dfs(z,used,spent,length):
        nonlocal nodes,answer
        nodes+=1
        rem=L-length; budget=C-spent
        if rem==0:
            answer=(tuple(states),tuple(gaps),used);return True
        if budget<0 or rem>UPPER[budget]: return False
        for g in (0,2,1,3,4,5):
            if spent+g>C: continue
            m=sup[z][g]
            if used&m: continue
            states.append(z);gaps.append(g)
            for w in nxt[z][g]:
                if dfs(w,used|m,spent+g,length+1): return True
            states.pop();gaps.pop()
        return False
    return dfs(0,0,0,0),nodes,answer

def validate(sup,nxt,ans,L,C):
    states,gaps,used=ans
    require(len(states)==len(gaps)==L and sum(gaps)<=C and states[0]==0, 'verification failed: a7_m21_refine.py:60')
    seen=0
    for i,(z,g) in enumerate(zip(states,gaps)):
        m=sup[z][g];require(not (seen&m), 'verification failed: a7_m21_refine.py:63');seen|=m
        if i+1<L: require(states[i+1] in nxt[z][g], 'verification failed: a7_m21_refine.py:64')
    require(seen==used, 'verification failed: a7_m21_refine.py:65')
    digest=hashlib.sha256((json.dumps(states)+json.dumps(gaps)).encode()).hexdigest()
    return digest,seen.bit_count()

def main():
    t=time.perf_counter();ps,sup,nxt=build()
    found,nodes,_=search(sup,nxt,42,21);require(not found and nodes==173905, 'verification failed: a7_m21_refine.py:71')
    found,w_nodes,ans=search(sup,nxt,41,21);require(found and ans is not None and w_nodes==21818, 'verification failed: a7_m21_refine.py:72')
    digest,classes=validate(sup,nxt,ans,41,21)
    print(f'G=21 forbidden_length=42 unsat_nodes={nodes} M=41 witness_nodes={w_nodes} cost={sum(ans[1])} classes={classes} sha256={digest}')
    print('gaps='+','.join(map(str,ans[1])))
    print(f'PASS M7(21)=41 sec={time.perf_counter()-t:.3f}')
if __name__=='__main__':main()
