#!/usr/bin/env python3
"""Independent continuation proof for the G=20 capacity boundary.

The exact table only through G=19 gives a partition-closure ceiling of 42 at
G=20.  Starting from that non-circular ceiling, an exhaustive concrete DFS
excludes length 41 and constructs length 40.
"""
from __future__ import annotations
from proof_checks import require
import hashlib,importlib.util,json,sys,time
from pathlib import Path

def load(path):
 sp=importlib.util.spec_from_file_location('m21ind',path);m=importlib.util.module_from_spec(sp);sys.modules['m21ind']=m;sp.loader.exec_module(m);return m

def main():
 t=time.perf_counter();R=Path(__file__).resolve().parent;m=load(R/'a7_m21_refine.py');_,sup,nxt=m.build()
 # Exact through 19; the 42 at 20 is the safe partition closure, not M(20).
 U=(5,5,9,9,13,13,16,16,20,20,24,24,27,27,31,31,34,34,36,38,42)
 def search(L,C,want=False):
  nodes=0;states=[];gaps=[];ans=None
  def dfs(z,used,spent,length):
   nonlocal nodes,ans
   nodes+=1;rem=L-length;b=C-spent
   if rem==0:
    ans=(tuple(states),tuple(gaps),used);return True
   if b<0 or rem>U[b]:return False
   for g in (0,2,1,3,4,5):
    if spent+g>C:continue
    mm=sup[z][g]
    if used&mm:continue
    states.append(z);gaps.append(g)
    for w in nxt[z][g]:
     if dfs(w,used|mm,spent+g,length+1):return True
    states.pop();gaps.pop()
   return False
  return dfs(0,0,0,0),nodes,ans
 found,nodes,_=search(41,20);require(not found and nodes==34141, 'verification failed: a7_mitm_independent_parallel.py:37')
 found,wn,ans=search(40,20,True);require(found and ans is not None, 'verification failed: a7_mitm_independent_parallel.py:38')
 digest=hashlib.sha256((json.dumps(ans[0])+json.dumps(ans[1])).encode()).hexdigest()
 print(f'G=20 forbidden_length=41 unsat_nodes={nodes} M=40 witness_nodes={wn} cost={sum(ans[1])} classes={ans[2].bit_count()} sha256={digest}')
 print('gaps='+','.join(map(str,ans[1])))
 print(f'PASS independent G=20 sec={time.perf_counter()-t:.3f}')
if __name__=='__main__':main()
