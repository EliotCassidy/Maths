# vconj: Conjecture V, Theorem 2C, gammoid covers (see subagents/vconj_REPORT.md)

C++: `c++ -O3 -std=c++17 -I. -o X X.cpp` (run here; `bits/stdc++.h` is included). Python needs numpy, scipy (HiGHS) and z3. `lib/` holds unmodified copies of the
earlier toolkit modules these scripts import, plus the `sbo` and `trans` binaries (macOS). Search scripts write to `out/` and expect `./vqc` to be compiled. gc.py, gen18.py, n6all.py,
xchk.py and some of lib/ still contain absolute scratchpad paths, to be adjusted if that folder is gone.
Checked from this folder: verif.py + vq.py, vgc.py on gc_v8.jsonl, and vqc/cap2/ss1 compile. The other scripts were only run in the scratch folder.
Pair files: `n k1 B1.. k2 B2.. weights on common bases (B1 order)`.

| file | purpose |
|---|---|
| **vfail1.txt, vfail2.txt** | exact failures of Conjecture V: SBO × pairs, and transversal × pairs |
| vq.py | EXACT: all vertices of D^Q_e(p), V test, index (Fractions) |
| hs2.py | independent floating-point cross-check (qhull, rank test) |
| verif.py, simp.py | exact matroid/SBO check + vq; saturated simplex through p |
| vqc.cpp, pairann.py, gamann.py | fast float search for V failures; joint annealing of (M1,p); same with M1 an explicit gammoid |
| vt.cpp | exact enumeration of all vertices of a matroid split polytope (int64); xchk.py compares with ssconn/dpv.py |
| vmain.cpp, vmain2.cpp | V by full enumeration of D^(1), D^(2); hill-climbing; near.py = bridge near miss |
| cap2.cpp | Conjecture 2C adversary, patterns e in one / both / neither cap, lexicographic rules |
| cap3.cpp, cap3b.cpp, ss1.cpp | several caps: per-element V status, minimal blocking sets, slope ±1 edge crossings (SS) |
| cube.cpp | AV-closed for sparse paving × pairs in the m-cube |
| gc.py, vgc.py, gcrun.py, gc3.py, gcv8.py, gc_certificates/ | gammoid covers: CEGAR search, independent verifier, runs, certificates |
| partner.py, ag.py, ag2.py | V at non-GC points against transversal partners; AG(2,3) |
| gen18.py, genN.py, gencap.py, n6all.py, pairs6.py, collect.py, *.txt | instance generators and instance files; controls ctrl.txt, xk4.txt |
