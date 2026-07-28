#!/usr/bin/env python3
"""Run 48 unique exact seam joins for budgets 11..20.

A historical diagnostic repeats one 72-pair join.  It is executed and reported
separately, but is not included in the 794,286-pair mathematical join total.
"""
from __future__ import annotations
from proof_checks import require
import argparse,re,subprocess
from pathlib import Path
UNIQUE_JOBS=[(11,12,4,13,4),(11,12,4,13,5),(11,12,4,13,6),(11,12,4,13,7),(11,12,5,13,4),(11,12,5,13,5),(11,12,5,13,6),(11,12,6,13,4),(11,12,6,13,5),(11,12,7,13,4),
(12,14,6,14,6),(13,14,6,14,7),(13,14,7,14,6),
(14,16,6,16,6),(14,16,6,16,7),(14,16,6,16,8),(14,16,7,16,6),(14,16,7,16,7),(14,16,8,16,6),
(15,16,6,16,9),(15,16,7,16,8),(15,16,8,16,7),(15,16,9,16,6),
(16,17,8,18,8),(17,17,8,18,9),(17,17,9,18,8),
(18,18,8,19,8),(18,18,8,19,9),(18,18,8,19,10),(18,18,9,19,8),(18,18,9,19,9),(18,18,10,19,8),
(19,19,8,20,8),(19,19,8,20,9),(19,19,8,20,10),(19,19,8,20,11),(19,19,9,20,8),(19,19,9,20,9),(19,19,9,20,10),(19,19,10,20,8),(19,19,10,20,9),(19,19,11,20,8),
(20,20,8,21,10),(20,20,8,21,11),(20,20,8,21,12),(20,20,9,21,10),(20,20,9,21,11),(20,20,10,21,10),]
DIAGNOSTIC_JOB=(11,12,4,13,5)

def run_join(binary:Path,job:tuple[int,int,int,int,int])->tuple[str,int,int]:
    G,L1,C1,L2,C2=job
    p=subprocess.run([str(binary),str(L1),str(C1),str(L2),str(C2)],text=True,capture_output=True)
    require(p.returncode in (0,1),f'join process failed for {job}: {p.stderr.strip()}')
    line=p.stdout.strip();m=re.search(r'pairs=(\d+) disjoint=(\d+)',line)
    require(m is not None,f'unparseable join output for {job}: {line}')
    P,D=map(int,m.groups())
    require(D==0,f'nonzero disjoint pair count for {job}: {D}')
    return f'G={G} '+re.sub(r'sec=[0-9.eE+-]+','sec=REPLAY',line),P,D

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--binary',type=Path);a=ap.parse_args()
    root=Path(__file__).resolve().parent;binary=(a.binary or root/'a7_mitm_verify').resolve()
    require(len({j[1:] for j in UNIQUE_JOBS})==48,'unique join list does not contain exactly 48 tuples')
    unique_pairs=unique_disj=0
    for job in UNIQUE_JOBS:
        line,P,D=run_join(binary,job);unique_pairs+=P;unique_disj+=D;print(line)
    require(unique_pairs==794286 and unique_disj==0,
            f'unique join aggregate mismatch: pairs={unique_pairs} disjoint={unique_disj}')
    line,diag_pairs,diag_disj=run_join(binary,DIAGNOSTIC_JOB)
    require(diag_pairs==72 and diag_disj==0,
            f'diagnostic join mismatch: pairs={diag_pairs} disjoint={diag_disj}')
    print('DIAGNOSTIC repeated '+line)
    print('PASS tight joins unique_jobs=48 unique_pairs=794286 '
          'diagnostic_executions=1 diagnostic_pairs=72 total_executed_pairs=794358 disjoint=0')
if __name__=='__main__':main()
