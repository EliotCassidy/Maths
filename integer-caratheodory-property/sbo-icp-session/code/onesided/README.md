# code/onesided: base polytopes that split, separations in one matroid only
Report: `subagents/onesided_REPORT.md`. Run from this folder, `PYTHONDONTWRITEBYTECODE=1`; Python 3 with numpy, scipy (z3 for program 2). `S` = a scratch folder.
Compile: `g++ -O3 -std=c++17 -o $S/peelp ../peel2/peelp.cpp; g++ -O3 -march=native -o $S/sbo ../ngam/sbo.cpp; g++ -O3 -march=native -o $S/split split.cpp; g++ -O3 -march=native -o $S/idp idp.cpp`

| result | commands |
|---|---|
| Lemma 1, Theorems 2 and 3 on random matroids, control M(K4) | `python3 t_split.py $S/peelp 1 300` (3 s) |
| Theorem 4 (free extensions, truncations), Lemma 4a | `python3 t_pext.py $S/sbo 1 1500` (1 s) |
| Theorem 5: the simplex of the proof on X1-X4, control M(K4) | `python3 glue2.py 20 1` (2 min) |
| facts of X1-X4: SBO, connected, paving, minors, dim Q | `python3 facts2.py $S/sbo` (1 min) |
| X1-X4 irreducible: product separations of both matroids, level splits | `python3 -c "import glue2; from olib import *; [print(line(n,A,B)) for _,n,A,B,_,_ in glue2.examples()]" > $S/x.in; $S/split seps < $S/x.in` (7 s) |
| AG(2,3) pieces of Theorem 8, program 1 | `for k in leafpar leafser leafpar3 tr1 trpar trser midpp midps midss; do python3 agpieces.py $k > $S/$k.in; python3 runp.py $S/peelp $S/$k.in 0 1 300; done` (first six 4 min, midps/midss 30 min) |
| the same, program 2 (z3, no shared code) | `PYTHONPATH=../peel2:..:../peel python3 ../peel2/allf.py $S/leafpar.in 0 1` (80 s; needs `mvlib.so` in the current folder, see `../peel2/README.md`) |
| pieces of X4 | `python3 x4pieces.py > $S/x4.in; python3 runp.py $S/peelp $S/x4.in 0 1 600` |
| middle slab: naive reduction false, Conjecture M | `$S/idp 21 25 3 2 1` prints counterexamples (matroids that are not SBO); `$S/idp 12 90 3`, `$S/idp 13 90 4`, `$S/idp 14 90 3 3` must print BAD=0 |
| the n = 8 counterexample to the naive reduction | `python3 naive.py $S/peelp` |
| split-rigid or not | `python3 rigid.py $S/sbo`; `python3 rigidf.py $S/sbo pairs.in 160` |
| Task B, rigid pairs | `python3 starts.py > $S/st.in; $S/split desc 1 12 < $S/st.in > $S/rig.out; python3 tb.py $S/split $S/sbo $S/rig.out 1 60 $S/tb1; python3 runp.py $S/peelp $S/tb1.RP 0 1 200` (also `tb1.RR`, sorted by n and with 600 s: 53 proved, 7 time-outs, more than an hour with 2 processes) |
| Task B, middle slab | `python3 mid.py 1 60 P7 $S/msP; python3 mid.py 1 40 P7,ML $S/msM; python3 mid.py 1 12 AG,ML $S/msA; python3 runp.py $S/peelp $S/msP.in 0 1 600` |

`olib.py`: splits, stressed hyperplanes, series/parallel replacement (on top of `../ngam/mlib.py`). `runp.py`: one exact WUC decision per pair, sequential. `logs/`: outputs of the runs quoted in the report.
