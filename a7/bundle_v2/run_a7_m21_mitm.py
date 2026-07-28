#!/usr/bin/env python3
"""Run the three exact 21+21 seam joins excluding a 42-macro budget-21 chain."""
from __future__ import annotations
from proof_checks import require
import argparse,re,subprocess
from pathlib import Path
JOBS=((21,10,21,10),(21,10,21,11),(21,11,21,10))
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--binary',type=Path);a=ap.parse_args()
 root=Path(__file__).resolve().parent;binary=(a.binary or root/'a7_mitm_verify').resolve();pairs=disj=0
 for job in JOBS:
  p=subprocess.run([str(binary),*map(str,job)],text=True,capture_output=True)
  require(p.returncode in (0,1),f'join process failed for {job}: {p.stderr.strip()}')
  line=p.stdout.strip();m=re.search(r'pairs=(\d+) disjoint=(\d+)',line);require(m, str(line))
  P,D=map(int,m.groups());pairs+=P;disj+=D;require(D==0, 'verification failed: run_a7_m21_mitm.py:13')
  print(re.sub(r'sec=[0-9.eE+-]+','sec=REPLAY',line))
 require(pairs==293568 and disj==0, 'verification failed: run_a7_m21_mitm.py:15')
 print(f'PASS M21 seam jobs=3 pairs={pairs} disjoint={disj}')
if __name__=='__main__':main()
