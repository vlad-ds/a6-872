#!/usr/bin/env python3
"""Cross-check the displayed n=7 relaxed capacity table through budget 20.

The table below is frozen input, not derived by this script.  Upper bounds are
supplied by the complete seam-join receipts in a7_mitm_tight.log.  This script
checks those receipts and independently reconstructs the interface algebra to
validate an explicit witness at every strict increase.
"""
from __future__ import annotations
from proof_checks import require
import argparse,hashlib,importlib.util,json,re,sys
from pathlib import Path
M=(5,5,9,9,13,13,16,16,20,20,24,24,27,27,31,31,34,34,36,38,40)

def load(path,name):
 sp=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(sp);sys.modules[name]=mod;sp.loader.exec_module(mod);return mod

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path);a=ap.parse_args();R=(a.root or Path(__file__).resolve().parent).resolve()
 base={}
 for line in (R/'a7_macro_chain_0_10.log').read_text().splitlines():
  m=re.search(r'G=(\d+) M=(\d+)',line)
  if m:base[int(m.group(1))]=int(m.group(2))
 require(tuple(base.get(g,-1) for g in range(11))==M[:11], 'base table receipt mismatch')
 tight=(R/'a7_mitm_tight.log').read_text();require(tight.count('disjoint=0')==50 and 'unique_jobs=48 unique_pairs=794286' in tight and 'diagnostic_pairs=72 total_executed_pairs=794358' in tight, 'tight-join receipt mismatch')
 m21=load(R/'a7_m21_refine.py','m21base');_,sup,nxt=m21.build()
 print('M7(0..20)='+','.join(map(str,M)))
 for g,L in [(g,M[g]) for g in range(21) if g==0 or M[g]>M[g-1]]:
  found,nodes,ans=m21.search(sup,nxt,L,g);require(found and ans is not None, f'missing witness for frozen table entry G={g}, L={L}')
  digest,classes=m21.validate(sup,nxt,ans,L,g)
  print(f'witness G={g} L={L} nodes={nodes} cost={sum(ans[1])} classes={classes} sha256={digest} gaps='+','.join(map(str,ans[1])))
 print('PASS capacity receipt cross-check')
if __name__=='__main__':main()
