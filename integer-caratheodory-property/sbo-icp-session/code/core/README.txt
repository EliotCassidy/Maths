Core agent scripts (see subagents/core_REPORT.md). They import the bridge helpers (ev.py, maxsim.py, mops.py, famlib.py,
gpoly.py, zfast.py, mats.py, ex.py, exactchk.py) and binaries fam/fam2/sbo from code/bridge + code/families; the
sys.path lines point to the scratch dir w16 (a copy of w14 plus these files); adjust.
cert.py           rank tables, Ingleton search (non-gammoid certificate), Mason-Ingleton transversality, Vamos V8
certex.py         classification of the project's examples (Ingleton / transversal / cotransversal / paving)
gammoid_search.py z3 search for M = T/Z, T transversal (gammoid certificate), brute-force re-verification
seeds16.py        single-element extensions of V8 via linear subclasses (certified non-gammoid seeds)
t_core.py         exact Lemma-SS evaluation (bridge ev) on (certified non-gammoid M1, SBO M2) pairs, n = 9
anneal16.py       exact annealing on such pairs (M1 keeps an Ingleton violation)
anneal16r.py      exact annealing on rainbow polytopes of certified N (12 el., rank 6) vs pairs
caps_classify.py  Prop. S check: bad split joins in the caps class, type I/II, recomputed index
dp_avoid.py, dp_all.py, dp_recheck.py, dp_ctrl.py   Conjecture AV sampling (LP vertices of matroid split polytopes)

Added in the final phase:
dp_exact.py     exact (Fraction) re-derivation of split-polytope vertices; AV certifier
dp_faces.py     AV on type-I faces (found the tiny-case AV counterexample); dpf_inspect.py, dpf_classify.py
dp_conn.py      Conjecture SS-conn test (vertices of D^Q exact, exchange-graph connectivity by LP)
conn_on_miss.py SS-conn recheck of all AV misses
sc_rule.py      exact sanity check of the Theorem SC extremal-vertex rule (any matroid M, one cap)
single_cap.py   one-cap bad-join census (too slow with fam; killed, no results)
