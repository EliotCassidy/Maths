# code/ngam: product separations and tests on non-gammoid pairs
Report: `subagents/ngam_REPORT.md`. Python 3 with numpy, scipy (LP only proposes; every answer is verified in integers/Fractions). Run from this folder.
`S` = a scratch folder. Compile:
`g++ -O3 -march=native -o $S/sbo sbo.cpp; g++ -O3 -march=native -ffast-math -std=c++17 -o $S/spat spat.cpp; g++ -O3 -std=c++17 -o $S/peel ../ag23/peel.cpp; g++ -O3 -std=c++17 -o $S/peelp ../peel2/peelp.cpp`

| result | commands |
|---|---|
| AG(2,3) is stable (Theorem U5b), program 1 | `python3 pieces.py > $S/pc.in; $S/peel < $S/pc.in` (9 x WUC-PROVED, 15 s); P7: `python3 pieces.py P7 \| $S/peel` |
| the same, program 2 (z3, no shared code) | in `../peel2`: `PYTHONPATH=..:../peel python3 allf.py $S/pc.in 0 1` (needs z3-solver and `mvlib.so`, see the README there) |
| Theorem U: construction of the proof, plus the M(K4) control | `python3 glue_check.py 25 1` |
| facts of the examples (SBO, connected, not paving, dim Q, Sylvester-Gallai) | `python3 facts.py $S/sbo < $S/pc.in` |
| 40 hard irreducible non-gammoid pairs (H40), and their stability | `python3 an144.py ../peel2/hard144.txt $S/h144.in; python3 fext.py $S/h144.in > $S/fx.in; sh prove.sh $S/fx.in $S/peelp 0 1 600` |
| G1: pairs, SBO, WUC proof of each pair | `python3 mk.py 120 1 $S/g1; sh runsbo.sh $S/g1.in $S/sbo; sh prove.sh $S/g1.in $S/peelp 0 1 600` |
| G2 | `python3 mk2.py $S/h144.in 160 1 $S/sbo $S/g2; sh prove.sh $S/g2.in $S/peelp 0 1 600` |
| G3-G5 (thin, r = 7, 8), sampled WUC at points of non-unimodular simplices | `python3 mk3.py 40 11 7 $S/g4 90; python3 nonuni.py $S/g4.in 25 2` (r = 8: `mk3.py 12 12 8 $S/g5 110`) |
| attack on S' | `$S/spat 40 17 420 < pairs.in`; control `$S/spat 3 1 12 < ../peel2/k4.in` must print FAILS; `drv3.py`, `drv4.py`: hill climbs over pairs as well |
| saturated simplices at the hardest points | `python3 wucpts.py pairs.in spat.log` |

`mlib.py` matroid operations, exact index and barycentric solver; `sat.py` saturated simplex search and exhaustive enumeration; `dumppts.sh`, `hard.sh` LP vertices of the prover where no single base works at the smallest slack.
`logs/`: logs of the runs quoted in the report.
