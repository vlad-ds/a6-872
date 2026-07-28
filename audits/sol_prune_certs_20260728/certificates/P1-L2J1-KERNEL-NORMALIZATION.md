# PRUNE CERTIFICATE — P1-L2J1-KERNEL-NORMALIZATION

**Verdict:** CERTIFIED  
**Category:** O7/SUB  
**Owner/scope:** `cellclass:d4-l2j1-column`, singleton and two-loop s=1
kernels

`s1_family_search.py`, `normalized_record`, lines 90–124, tries every path
order, applies the unique symbol relabeling sending the first physical start
to `123456`, transports every port and the full class/loop masks, and inserts
the resulting `(ordered ports,class mask,loop mask)` into an exact set.
Incoming carrier contains the complete path cover, incidence E and order;
downstream direct/hash engines read exactly the normalized tuple. Symbol
relabeling is a bijection preserving weight, incidence and support collision;
same full tuple is a same-site final-kept substitute. All orders are tried, so
normalization does not identify non-equivalent chronological orders. This
certifies the producer and direct consumers, not the stopped hash join.
