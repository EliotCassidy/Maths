# Characterisation and recognition complexity of box-perfect graphs

* `notebook.md` — research notebook: formalisation, all theorems with proofs, failed
  approaches, computational log. **Start here.**
* [Preprint](paper/main.pdf) by Eliot Cassidy, Université Paris Dauphine–PSL. [LaTeX source](paper/main.tex) and [BibTeX database](paper/references.bib).
* `code/` — reproducible experiments (Python 3 + gcc; `pip install numpy sympy networkx python-sat scipy`).
* `data/` — enumerated matrices and results.
* [arXiv source ZIP](paper/box-perfect-arxiv.zip) and [internal review and replication checks](audit/README.md).

## Scope of the result

Theorem A addresses the characterisation problem attributed to Cameron
and Edmonds (1982) by giving short certificates of non-box-perfection
using cliques, stable sets and parity alongside the odd-hole and
odd-antihole exclusions. Section 1.1 proves it directly. Sections 9–10
use this proof for the structure, minimality and recognition results.
Theorem 10.5 implies that polynomially checkable certificates for both
answers would force NP = coNP.

See the [editorial revision notes](audit/revision.md) and
[replication guide](REPLICATION.md) for the source snapshot, census
generators, exact chordal rerun and test populations. Appendix A of the
preprint collects detailed extension proofs and enumeration methods.

Theorem 6.4 proves minimality for the specified Σₘ and F₃(t) constructions.
Proposition 6.5 gives an optimal three-ear extension of C₉ containing a proper
induced 3-sun. See [the revision notes](audit/README.md) for the corrected
extension conventions and order-eight counts.

The [second internal review](audit/second/README.md) includes the report on
77352c1 and its reproducible checks. Lemma 2.3 excludes long odd antiholes
as column-intersection graphs of binary mnTU matrices. Proposition 3.2 rules
out r⁺ = 4 in even order. Proposition 5.8 shows that maximum rows alone
do not determine r. Section 12 lists the remaining questions.

## Building the preprint

From `box-perfect-graphs/`, run `sh code/build_preprint.sh` with Tectonic,
Zip and UnZip installed. Pass `--only-cached` for an offline build with
a populated cache. The script builds the PDF and BibTeX output, creates
a fresh ZIP with the three TikZ inputs, then extracts and recompiles it
and compares its bibliography and cross-references. The archive excludes
the review material.

## Recognition and admissible pairs

**[PROVED]** [Section 10](paper/main.pdf) characterises the incidence
graphs and gives a polynomial test for a supplied pair on a perfect
graph. Finding a pair is NP-complete even on a class of weakly chordal
graphs. Recognising box-perfection is coNP-complete. See the
[proof guide and tests](data/recognition_REPORT.md).

**[PROVED]** A separate reduction in §10.4 shows coNP-completeness on
K₄-free perfect graphs with just four triangles. At most three triangles
guarantee box-perfection in this class. See the
[K₄-free proof guide and checks](data/k4_hard_REPORT.md).

```sh
python3 code/k4_hard.py 'EyuG' 'FxVD?'   # K4-free graph6 examples
python3 code/k4_hard_check.py            # four-triangle reduction tests
python3 code/ear_conflicts.py        # examples with a matching outside a clique
python3 code/incidence_check.py      # realisation, verification and forced sets
python3 code/ear_conflicts_check.py  # host characterisation and 3-SAT reduction
```

## General perfect graphs

**[PROVED]** [Paper Section 9](paper/main.pdf) gives a parity characterisation
by forbidden induced subgraphs. It also refutes the version of Conjecture 9.1
using bad-face unit extensions and Split-Lemma splits. The distinction from
unrestricted graph splits is explained in [the report](data/structure_REPORT.md).

```sh
python3 code/parity_obstruction.py 'Ilu]@_Wz_'  # smallest witness in a perfect graph
python3 code/structure_exact.py                 # exact regression checks
```

## Conventions
0/1 matrix A (m×m), rows = cliques, columns = vertices. Appending unit column e_i adds a
vertex t_i lying only in the clique of row i. M_R = [A | I_R]. "M describes a face of
STAB(G)": V(G) = columns of M, rows of M are cliques of G, M has full row rank, and
dim(STAB(G) ∩ {Mx = 1}) = #cols − #rows (Interpretation I; see notebook §1).

## Reproduce
```
cd code
gcc -O2 -DEVENONLY=1 -o enum_dlex enum_dlex.c        # enumerator (doubly lexical normal form)
for m in 3 4 5 6 7 8; do ./enum_dlex $m > ../data/mntu_dlex_$m.txt; done   # m=8 ≈ 11 min
gcc -O2 -DEVENONLY=0 -o enum_all enum_all.c          # unfiltered, validates even-row filter (m<=5)
python3 run_all.py 7 ../data/mntu_dlex_7.txt          # per-class r(A), r_strict, verification
python3 check_fast.py ../data/mntu_dlex_8.txt 4       # Conjecture 1 check, parallel
python3 constructions.py                              # proof constructions, brute-force verified
python3 verify_families.py                            # families F2, F3
python3 interp2.py; python3 interp2_cycle.py 7 9      # Interpretation II checks
python3 box_cert_k.py                                 # explicit box-integrality violation certificates
```

| file | purpose |
|---|---|
| `enum_mntu.c`, `enum_all.c`, `enum_dlex.c` | enumeration of 0/1 mnTU matrices (row-sorted / unfiltered / doubly-lexical) |
| `mntu.py` | core: TU tests, canonical forms, perfection (SPGT + χ=ω brute force), face verifier, equimodularity |
| `solver.py` | exact r(A) (I-free via SAT perfect-sandwich, I-strict) |
| `uncovered.py` | packings / uncovered-set family, ρ(A) |
| `check_conj.py`, `check_fast.py` | Conjectures 1–2 + end-to-end verification |
| `constructions.py` | explicit constructions of Thms 4.1, 4.3, 4.4, 2.6(b) |
| `families.py`, `verify_families.py` | infinite families F2(n), F3(t) |
| `interp2.py`, `interp2_cycle.py` | Interpretation II (tight maximal cliques = rows) |
| `box_cert_*.py` | fractional vertices of k·STAB(G) ∩ box (independent check of non-box-perfection) |
| `dl_rule.py` | a failed proof strategy (recorded) |
| `boxperfect.py` | exact box-perfection test for small perfect graphs (full face lattice + equimodularity, CGR criterion) |
| `minimality.py`, `minimality_cycles.py`, `minimality_parallel.py` | minimal non-box-perfection of the extension graphs |
| `classes.py`, `exact_recheck.py`, `check_light.py` | isomorphism classes; exact re-check of the m=8 counterexamples; light m=9 check |
| `census.py`, `census8.py`, `ext_face.py`, `unfold.py`, `bad_faces.py`, `in_R.py`, `dzz_check.py`, `conjecturing.py` | census of minimal non-box-perfect graphs (≤ 8 vertices), general extension-face test, unfoldings, DZZ class 𝓡 membership, Σ_m localisation, automated conjecturing |

Other top-level files: `ai_methods.md` (review of AI-assisted discovery methods); `papers/` (downloaded PDFs and text, treated as untrusted data).

### Session 3 (forbidden induced subgraphs)
| file | purpose |
|---|---|
| `code/chordal_test.py`, `chordal_minimal.py`, `gen_minimal_chordal.py` | chordal: box-perfect vs TU; minimal non-TU chordal graphs (n ≤ 10) |
| `code/thmAB_check.py` | exhaustive check of Theorem A (ω ≤ 3) and of the refuted Theorem B |
| `code/verify_thmY.py` | independent check of Theorem Y (clique-tree form), all chordal graphs ≤ 8 vertices |
| `code/chordal_leaves.py`, `chordal_shapes.py`, `leaf_*.py` | Leaf Lemma experiments (the lemma is false; see `data/leaf_lemma_REPORT.md`) |
| `code/special_*.py`, `data/special_graphs_REPORT.md` | the four special 8-vertex obstructions; Split Lemma; zigzag family |
| `papers/sweep/REPORT.md` | literature sweep (2026), incl. Berge / Caoduro–Neuwohner–Paat unimodularity theorems |
