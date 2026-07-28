# PRUNE CERTIFICATE — P1-L2J1-R1-MANDATORY-SUPPORT

**Verdict:** CERTIFIED  
**Category:** INV/BND  
**Owner/scope:** `cellclass:d4-l2j1-column`, one-hole repeated-component R1
frontiers

`r1_probe_generic.py`, lines 11–28, and `r1_parallel.py`, lines 12–22.
For `dA<=2` positional modes use the proved four-full patterns; for `dA=3`
the probe deliberately uses unrestricted `u` modes. Both early and final
filters require the two boundary full loops and their endpoint classes absent
from clean support, and require total clean overlap with those loop class
sets `<=dA`. Full carrier is
`(location,layout,ordered clean records,a2,dA,accumulated class/loop masks)`;
downstream exact tree reconstruction reads the five-field projection derived
from it. Required full support is unavailable to A if clean-used, and the
one omitted incidence per deficiency unit gives the universal overlap cap.
Partial masks only grow, so early rejection is preserved; equality survives.
All masks and endpoint identities are retained to the final check.
