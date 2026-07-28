# PRUNE CERTIFICATE — P1-L2J1-CHAIN-BUDGET

**Verdict:** CERTIFIED  
**Category:** BND/INV  
**Owner/scope:** `cellclass:d4-l2j1-column`, unaffected s=1–3 families

`l2_j1_column_release/five_hole_j1_obstruction.py`,
`chain_templates`, lines 69–86, enumerates exact macro chains of requested
length and budget. At each extension it rejects only
`budget+q>B` or overlap with the accumulated 120-class mask; at terminal it
keeps exactly `budget==B`. The full carrier is
`(current macro ID,ordered path,used class mask,budget,target B,L)`;
downstream reads the exact ordered chain, endpoints, class union and loop
union. All exact W3 successors are in `ADJ`, equality to `B` survives, and
class overlap is monotone and forbidden in a simple covering path.
Initialization tries every root macro with `q<=B`; expansion tries every
compatible successor; each rejection is universally impossible; every exact
chain is emitted. Iteration order affects only listing order.
