#!/usr/bin/env python3
"""Frozen-artifact audit for the corrected a7_5896 bundle v2."""
from __future__ import annotations
from proof_checks import require
import ast,csv,re,argparse
from pathlib import Path

ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path)
a=ap.parse_args();R=(a.root or Path(__file__).resolve().parent).resolve()
BASE=(5,5,9,9,13,13,16,16,20,20,24)
FULL='5,5,9,9,13,13,16,16,20,20,24,24,27,27,31,31,34,34,36,38,40'

def base(path:Path):
    vals={};nodes={}
    for line in path.read_text().splitlines():
        m=re.search(r'G=(\d+) M=(\d+) nodes=(\d+)',line)
        if m:
            g,v,n=map(int,m.groups());vals[g]=v;nodes[g]=n
    require(tuple(vals.get(g,-1) for g in range(11))==BASE,
            f'base capacity mismatch in {path.name}: {vals}')
    return nodes

require(base(R/'a7_macro_chain_0_10.log')==base(R/'a7_macro_chain_0_10_independent.log'),
        'C++ and Python base node counts differ')
require('sec=REPLAYe' not in (R/'a7_macro_chain_0_10.log').read_text(),
        'runtime normalization left a scientific-notation exponent')

cpp={};diagnostic=None
for line in (R/'a7_mitm_tight.log').read_text().splitlines():
    m=re.search(r'L1=(\d+) C1=(\d+) L2=(\d+) C2=(\d+).*prefix_unique=(\d+).*suffix_unique=(\d+).*pairs=(\d+) disjoint=(\d+)',line)
    if not m:continue
    L1,C1,L2,C2,A,B,P,D=map(int,m.groups())
    require(D==0,f'nonzero disjoint count in tight join {(L1,C1,L2,C2)}')
    if line.startswith('DIAGNOSTIC '):
        diagnostic=(L1,C1,L2,C2,A,B,P,D)
    else:
        key=(L1,C1,L2,C2)
        require(key not in cpp,f'duplicate mathematical join in tight log: {key}')
        cpp[key]=(A,B,P)
unique_pairs=sum(P for _,_,P in cpp.values())
require(len(cpp)==48 and unique_pairs==794286,
        f'unique join aggregate mismatch: jobs={len(cpp)} pairs={unique_pairs}')
require(diagnostic is not None and diagnostic[6:]==(72,0),
        f'repeated diagnostic receipt mismatch: {diagnostic}')
summary=(R/'a7_mitm_tight.log').read_text()
require('unique_jobs=48 unique_pairs=794286' in summary and
        'diagnostic_pairs=72 total_executed_pairs=794358' in summary,
        'corrected tight-join summary missing')

seen=0
for name in ('a7_mitm_independent_low.log','a7_mitm_independent_g19.log'):
    text=(R/name).read_text();require('PASS independent' in text,f'{name} lacks PASS receipt')
    for line in text.splitlines():
        m=re.search(r'split=(\d+)/(\d+)\+(\d+)/(\d+) A=(\d+) B=(\d+) pairs=(\d+) disjoint=(\d+)',line)
        if m:
            L1,C1,L2,C2,A,B,P,D=map(int,m.groups())
            require(D==0 and cpp[(L1,C1,L2,C2)]==(A,B,P),
                    f'independent seam mismatch for {(L1,C1,L2,C2)}')
            seen+=1
require(seen==42,f'independent seam case count mismatch: {seen}')
coarse=(R/'a7_mitm_independent_parallel.log').read_text()
require('PASS independent' in coarse and 'G=20' in coarse,'independent G=20 receipt missing')

ref=(R/'a7_capacity_refine.log').read_text()
require(f'M7(0..20)={FULL}' in ref and 'PASS capacity receipt cross-check' in ref,
        'capacity receipt cross-check failed')
m21=(R/'a7_m21_refine.log').read_text()
require('unsat_nodes=173905 M=41 witness_nodes=21818' in m21 and 'PASS M7(21)=41' in m21,
        'M7(21) receipt mismatch')
m21c=(R/'a7_m21_mitm.log').read_text()
require('jobs=3 pairs=293568 disjoint=0' in m21c and m21c.count('disjoint=0')==4,
        'M21 seam receipt mismatch')

lower=(R/'verify_a7_lower_levels.log').read_text()
require('delta=9 branches=3190 survivors=0 min_margin=16' in lower and
        'delta=10 branches=4576 survivors=0 min_margin=5' in lower and
        'delta8 margin=27' in lower and 'bound=W(48)=95 margin=33' in lower,
        'delta 8/9/10 receipt mismatch')
v=(R/'verify_a7_5896.log').read_text()
require('survivors=62' in v and 'survivors=14' in v and 'a(7) >= 5896' in v,
        'primary delta-11 verifier receipt mismatch')
x=(R/'crosscheck_a7_5896.log').read_text()
require('PASS independent arithmetic' in x and 'a(7)>=5896' in x,
        'independent delta-11 verifier receipt mismatch')

rows=list(csv.DictReader((R/'A7_DELTA12_FRONTIER.csv').open()))
require(len(rows)==332,f'delta12 frontier row count mismatch: {len(rows)}')
require(sum(int(r['beta'])>0 for r in rows)==59,'delta12 beta-positive count mismatch')
d12=(R/'a7_delta12_frontier.log').read_text()
require('output=A7_DELTA12_FRONTIER.csv' in d12,'delta12 log/file name mismatch')

for path in R.glob('*.py'):
    tree=ast.parse(path.read_text(),filename=str(path))
    require(not any(isinstance(node,ast.Assert) for node in ast.walk(tree)),
            f'bare assert remains in {path.name}')
require((R/'.python-version').read_text().strip()=='3.12.12','pinned Python version file mismatch')
require((R/'CHANGELOG.md').exists(),'CHANGELOG.md missing')

print('PASS audit v2: base 2-impl; 48 unique C++ joins/794286 pairs; '
      '72-pair diagnostic separated; delta8/9/10 receipts; 3 M21 joins; '
      'independent Python joins; exact M0..21; two delta11 arithmetic implementations; '
      'delta12 branches=332; explicit checks only')
