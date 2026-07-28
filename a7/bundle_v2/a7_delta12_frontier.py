from __future__ import annotations
from proof_checks import require
import csv,json,importlib.util
from pathlib import Path
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path);ap.add_argument('--output',type=Path);args=ap.parse_args()
R=(args.root or Path(__file__).resolve().parent).resolve()
spec=importlib.util.spec_from_file_location('v',R/'verify_a7_5896.py');v=importlib.util.module_from_spec(spec);import sys;sys.modules['v']=v;spec.loader.exec_module(v)
LEVEL=12
W,cost,pick=v.one_chain_upper(72);F=v.convolutions(W,100)
rows=[]
for l in range(LEVEL+1):
 e=LEVEL-l
 for s in range(6*l+1):
  D=6*l-s
  for j in range(e+1):
   x=e-j
   for beta in range(j+1):
    q=j-beta;kappa=120+l-s+beta;B=120+LEVEL-x-s;Gamma=6*(LEVEL-beta-x)-s
    hs=(0,) if j==0 else range(1,j+1)
    mb=max(h+F[1+x+h+q][D] for h in hs)
    if kappa>mb:continue
    H=[]
    for qA in range(q+1):
     hmin=1 if beta+qA>0 else 0
     hmax=min(s-beta,beta+qA)
     for h in range(hmin,hmax+1):
      K=qA+h;G=Gamma-6*qA;N=B-K
      if G<0:continue
      cap=F[1+x+K][G]
      if N>cap:continue
      full=int(G==0 or N>F[1+x+K][G-1])
      tax=None
      if full and x==0:
       tax=v.taxed_capacity(W,K,G)
       if N>tax:continue
      H.append({'qA':qA,'h':h,'K':K,'G':G,'N':N,'cap':cap,'full':full,'tax':tax})
    if H:
     rows.append({'delta':LEVEL,'e':e,'l':l,'s':s,'j':j,'beta':beta,'q':q,'x':x,'Delta':D,'kappa':kappa,'B':B,'Gamma':Gamma,'master_bound':mb,'hard_summaries':json.dumps(H,separators=(',',':'))})
fields=['delta','e','l','s','j','beta','q','x','Delta','kappa','B','Gamma','master_bound','hard_summaries']
out=(args.output or R/'A7_DELTA12_FRONTIER.csv')
with out.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
print(f'PASS delta12 frontier rows={len(rows)} beta_positive={sum(r["beta"]>0 for r in rows)} output={out.name}')
