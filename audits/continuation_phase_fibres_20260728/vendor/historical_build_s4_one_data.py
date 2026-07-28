#!/usr/bin/env python3
import sys,struct,importlib.util
from pathlib import Path
HERE=Path(__file__).resolve().parent
def load(name,path):
 sp=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(sp);sys.modules[name]=m;sp.loader.exec_module(m);return m
fh=load('fh',HERE/'five_hole_j1_obstruction.py');g=load('g',HERE/'s7_j2_geometry.py')
for d in (0,1):
 rows=g.viable_one(d,Dtot=6,N=21);keys=set()
 for counts,t,modes,layouts in rows:
  for lay in layouts:keys.update(zip(lay,modes))
 keys=sorted(keys,key=lambda x:(x[0][0],x[0][1],x[1]));kid={k:i for i,k in enumerate(keys)}
 with open(HERE/f's4_one_d{d}_records.bin','wb') as f:
  f.write(struct.pack('<I',len(keys)))
  for (B,L),mo in keys:
   rr=fh.all_records((B,L),mo);f.write(struct.pack('<iiiI',B,L,ord(mo),len(rr)))
   for r in rr:
    cm=r['union'];lm=r['loopset'];f.write(struct.pack('<HHQQQQQ',fh.PID[r['start']],fh.PID[r['exit']],cm&((1<<64)-1),(cm>>64)&((1<<64)-1),lm&((1<<64)-1),(lm>>64)&((1<<64)-1),(lm>>128)&((1<<64)-1)))
 fl=[]
 for counts,t,modes,layouts in rows:
  for lay in layouts:fl.append(tuple(kid[x] for x in zip(lay,modes)))
 with open(HERE/f's4_one_d{d}_cases.txt','w') as f:
  f.write(f'{len(keys)} {len(fl)}\n')
  for i,((B,L),mo) in enumerate(keys):f.write(f'CAT {i} {B} {L} {mo}\n')
  for x in fl:f.write('CASE '+' '.join(map(str,x))+'\n')
 print('d',d,'layouts',len(fl),'categories',len(keys))
