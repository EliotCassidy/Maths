# ag23: WUC for AG(2,3) × every rank-3 matroid, and an exact prover for single pairs

See `subagents/ag23_REPORT.md`. Compile: `c++ -O3 -std=c++17 -o verif verif.cpp`, `c++ -O3 -std=c++17 -o peel peel.cpp`. Python needs numpy, scipy, z3-solver.
Scripts import `../sbo_strict.py`, `../verify_ssproof/vconj_check.py` and read `../cand15*.txt`, `../vconj/vfail*.txt`.

| file | purpose |
|---|---|
| verif.cpp | Program A. One M1 (rank 3) against every labelled loopless N; exact integers. `python3 mkin.py 012345678 \| ./verif part parts` ; `part = -1` only counts |
| mkin.py | input for verif: AG(2,3) restricted to the given points; `mkin.py 012345 K4` is the M(K4) control |
| z3_base.py, z3_mix.py, z3_cubes.py | Program B (symbolic N, z3). `python3 z3_cubes.py \|S\| part parts [start]`; every line must end in `unsat`. ctl_z3.py: failing control |
| wuc.py | exact WUC test of a small polytope from its list of common bases (used for the exceptional pairs) |
| peel.cpp | exact WUC prover for one pair of matroids of any rank; stdin lines `n k1 B1.. k2 B2..` (bit masks) |
| families.py | pair lists for peel: `ag`, `co9`, `co10`, `rand n r count seed [ctl]` |
| families2.py, families3.py | further random-relabelling lists (co9co, agsum; 10self, 10trans, 10spav) |
| old_pairs.py, ctl.py | earlier hard pairs; controls that must fail (first three) and one that must pass |
| genm.py, allpairs.sh, exc2.py | all rank-3 M1 on n points up to isomorphism; each against all N; re-test of the exceptions with peel |
| pointcheck.py | independent sampled cross-check of peel (`pointcheck.py points step < pairs`) |
| r4.py, dc.py | rank-4 examples; automorphisms and orbits of labelled copies |
| out/ | logs of the runs quoted in the report |

`verif` for |S| = 9 takes about 15 minutes per part of 8. verif.cpp and peel.cpp share the simplex routine; Program B shares nothing with either.

Logs in `out/`: verif_4to8, verif_9 (Program A); z3_4..z3_9, z3_9_job3669_split (Program B; job 3669 of |S| = 9 timed out and was split); rank3_n4to7_exceptions (all M1);
peel_g1 = co9, g3 = co10, g5 = ag, r94 = `rand 9 4 150 1`, r105 = `rand 10 5 60 1`, q105 = `rand 10 5 200 7`, q115 = `rand 11 5 60 7`, old = old_pairs.py,
h1, q9co = `families2.py co9co 12 1`, `co9co 60 9`, h2 = `families2.py agsum 12 1`, q10sp, q10tr = `families3.py 10spav 60 9`, `10trans 60 9`.
