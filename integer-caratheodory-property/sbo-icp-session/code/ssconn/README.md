# ssconn — scripts for Conjecture SS-conn / AV-closed / V (see subagents/ssconn_REPORT.md)

The scripts depend on the w16 toolkit: fam.cpp, famlib.py, dp_exact.py, cert.py, zfast.py, gen.py, bits/stdc++.h.
These are in code/core and the earlier code dirs. Compile with `c++ -O2 -std=c++17 -I . -o famc famc.cpp`.

| script | purpose |
|---|---|
| famc.cpp | fam + `zconn` mode: all split joins with index and type-II-side connectivity, cap list as input |
| ssc.py | SS-conn closed coverage test by z3 (EXACT); `run(n,B1,B2,X,...)` |
| sgen.py | sparse paving / SBO / non-gammoid instance generators |
| runss.py | main falsification driver: `runss.py seed count m1kind m2kind n r faceprob tmo dmin dmax` |
| pool10.py | pools of sparse-paving strictly-SBO V8 extensions (n = 10–12) |
| summ.py | tally out/ss_*.jsonl |
| ctrl_small.py | n = 6–8 controls with non-SBO M1/M2, K4-configuration detection |
| avx.py, avx_batch.py, avx_pe.py | EXACT point-free AV-closed test (overall / per element) |
| avc.py, avc_ctrl.py | AV-closed by sampling with exact vertices |
| dpv.py | exact enumeration of all D^P_e(p) vertices |
| rule.py, rule2.py, twocap.py | element-choice and two-cap vertex-choice rules (Conjecture 2C) |
| vtest.py, vhard.py | Conjecture V for general pairs at exact hard witnesses |
| lemG_check.py | independent exact re-check of Lemma G (faces from facets, index via maximal minors) |
