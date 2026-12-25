> Historical working notes. Relative paths in the text start at the project root. See the [current preprints](../README.md) and [numbering guide](../audit/second-round.md).

# How to resume this project

Topic: Question 1 of the LAMSADE PhD proposal "Box-perfect graphs" (advisor D. Cornaz):
"Given a minimally non-totally unimodular matrix, what is the minimum number of unit vectors
to be added as new columns to obtain a matrix describing a face of the stable set polytope of
some perfect graph?", and the proposal's broader goal: forbidden-structure characterisations
of box-perfect graphs.

Start with `notebook.md` (the full research log, §0–26), then the [preprint](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf).
The [build instructions](../README.md#building-the-preprints) cover BibTeX and the three TikZ inputs.

See the [first](../audit/README.md) and [second](../audit/second/README.md)
internal reviews and [editorial revision](../audit/revision.md).
Theorem A addresses the question attributed to Cameron and
Edmonds (1982) by a forbidden-configuration criterion. Section 1.1 gives
the short proof used in Section 9. See [replication](../REPLICATION.md)
for the exact chordal rerun and the two test pools.
Run `sh audit/second/check.sh` to replicate the second review checks.

## Proved results (see paper)
1. **Question 1.** For 0/1 minimally non-TU (mnTU) matrices A of order m:
   - r(A) ∈ {0} ∪ [3, m]. For even order, r⁺ ≠ 4 and r is zero or at least five.
   - The only imperfect cores G(A) are odd holes. Maximum rows alone do not determine r (Proposition 5.8).
   - r⁺(A) ≥ max(3, w_max − 1) and r⁺(A) ≤ m − 1 for m ≥ 4;
   - r = r⁺ = 3 for odd cycles, r⁺ = m − 1 for an all-ones row, and r = r⁺ = m − 2 for a row of weight m − 1 when m is odd and at least five.
   - two infinite families, so r is unbounded.
   - Conjecture r⁺ = max(3, w_max − 1) is FALSE (refuted at m = 8).
2. **Main theorem (chordal graphs).** A chordal graph is box-perfect ⇔ its maximal-clique
   matrix is TU ⇔ it has no induced minimal chordal graph with non-TU clique matrix.
   Corollary: polynomial-time recognition.
   - Proof: Theorem Y (exact covers by subtrees of a tree) plus the Chervet–Grappe–Robert
     criterion. Theorem Y was found by an AI agent, checked line by line, and tested
     independently (`code/my_thmY_random.py`, `code/verify_thmY.py`).
3. **Chordal graphs with ω ≤ 3.** Box-perfect ⇔ 3-sun-free (via Berge's theorem).
4. **Σ_m family.** Σ_m (odd m ≥ 5; Σ₅ = DZZ's Fig. 2.2 graph) is an infinite family of
   counterexamples to the forbidden-family assertion of Ding–Zang–Zhao, arXiv v2, Conjecture 1.4.
   Theorem 6.4 proves minimality of Σₘ and the specified F₃(t) graphs.
   Proposition 6.5 disproves minimality for general optimal extensions under Interpretation II.
5. **Theorem K [PROVED]** (paper §8, formerly Conjecture K). A K₄-free perfect graph
   is box-perfect iff no induced subgraph has a clean odd clique cycle. Every maximal
   bad full-support face has exactly the cliques of such a cycle as its tight set.
   - [Zero-sum classification](../data/I_REPORT.md) (Theorem 8.11). Compare all facet
     normals to force one magnitude-2 coordinate. Delete it and rule out any odd
     cycle missing a vertex by lifting its alternating sum to a containing facet.
   - [Graph reduction](../data/conjK_REPORT.md), Odd Cycle Face Lemma and Theorem T
     in [the K₄-free report](../data/k4free_REPORT.md). See §6 there for the gap
     restriction on extra columns and the bound k < n ≤ 2k on minimal obstructions.
   - [COMPUTED] Exact tests in `code/I_PD_exact.py` and `code/I_K_exact.py`.
     The earlier `NEXT_AGENT_PROMPT.md` is historical.

6. **General perfect graphs [PROVED]** (paper §9, [proof guide and tests](../data/structure_REPORT.md)).
   - Theorem 9.2 refutes the witness version of Conjecture 9.1 on ten vertices
     (`Ilu]@_Wz_`, clique number four). The graph has an unrestricted reverse split
     and a good face using nonmaximal clique rows. Neither witnesses its bad face.
   - Theorem 9.4 gives a flag basis with minor magnitudes 1 and 2 at every maximal
     bad full-support face. Theorem 9.6 gives a forbidden induced subgraph description
     by set families and parity. Corollary 9.7 uses a stable-set cover and all common
     maximal cliques. Both apply at arbitrary clique number.
   - Run `python3 code/parity_obstruction.py 'Ilu]@_Wz_'` to find a smallest
     induced certificate, or `python3 code/structure_exact.py` for the checks.

7. **Intrinsic minimality and all graphs [PROVED]** (paper §9.4–9.5,
   [report](../data/intrinsic_REPORT.md)). Theorem 9.9 tests every perfect completion
   of Definition 9.5 by asking whether every admissible pair forces every vertex.
   It gives a Boolean condition on free pairs. Corollary 9.10 excludes admissible
   pairs, odd holes and odd antiholes. Proposition 9.11 rules out induced minors.
   - Run `python3 code/intrinsic.py 'GxfB@_' 'GxfBD_' 'GCrmt[' 'FxVD?'`.
   - [COMPUTED] `code/intrinsic_check.py` compares all vertex subsets against
     integer-minor face tests on the atlas, census entries and random extensions.

8. **Incidence graphs and recognition [PROVED]** (paper §10.1–10.3,
   [report and reproduction](../data/recognition_REPORT.md)).
   - Theorem 10.1 realises every allowed incidence graph in a split graph.
     Theorem 10.2 verifies a proposed pair in at most 2n + 1 maximum-weight
     stable-set calls on perfect inputs and also computes forced vertices
     in polynomial time.
   - Theorem 10.3 characterises the hosts Γ(X₀,M) by compatible odd cycles
     and three-edge stars. Theorem 10.5 reduces 3-SAT to finding an
     admissible pair, even a cycle of given input length. Box-perfection
     recognition is coNP-complete even on weakly chordal graphs.
   - [COMPUTED] Run `python3 code/incidence_check.py` and
     `python3 code/ear_conflicts_check.py` for the regression suites.

9. **K₄-free recognition [PROVED]** (paper §10.4,
   [proof guide and tests](../data/k4_hard_REPORT.md)).
   - Theorem 10.6 gives coNP-completeness on K₄-free perfect graphs with
     four triangles and NP-completeness of clean odd clique cycle detection,
     in the graph or in an induced subgraph. Only q has unbounded degree.
   - Lemma 10.7 shows that fewer than four triangles or a common vertex
     of all triangles guarantees box-perfection in this class. Corollary
     10.8 describes all minimal obstruction supports in the reduction.
   - [COMPUTED] Run `python3 code/k4_hard.py 'EyuG' 'FxVD?'` for examples
     and `python3 code/k4_hard_check.py` for the checks.

## Computed data (`data/`)
- **Minimal non-box-perfect graphs.**
  - Counts 1, 1, 9, 27 for n = 6..9: `census_8.txt`, `cens9_minimal9.txt`;
    reports in `census9_REPORT.md` and `special_graphs_REPORT.md`.
  - Minimal chordal obstructions: 1, 1, 1, 3, 7 for n = 6..10
    (`minimal_nonTU_chordal_{9,10}.txt`).
- **K₄-free perfect graphs (census and analysis done; `data/k4free_REPORT.md`).**
  - Minimal obstructions: 1, 0, 6, 0 for n = 6..9 (`k4f_minimal_*.txt`).
  - **80 on n = 10** (`k4f_minimal_10.txt`, from `k4f_c10_*.progress`, both halves complete).
- The witness version of Conjecture 9.1 fits the old 38 examples through nine
  vertices. The ten-vertex graph in Theorem 9.2 lies outside those lists.

## Open threads (next steps)
1. **K₄-free [OPEN].** Hardness at bounded maximum degree, the n = 11
   census and whether duplicate columns can occur
   in a maximal bad face of a minimal obstruction.
2. **General structure [OPEN].** Investigate uniqueness of the bad face,
   bounds on non-unit columns, and weaker versions allowing arbitrary splits.
3. **Disjoint big cliques:** chordal graphs whose cliques of size ≥ 4 are pairwise disjoint;
   find the explicit list (odd suns, S̄₃⁺, tree-house graphs; Caoduro–Neuwohner–Paat
   Thm 1.4).
4. **Extensions [OPEN].** See §12 on r⁺ for fixed maximum rows, r = 4 in odd
   order, feasible sizes, sharp bounds and minimality of optimal extensions.
5. **Proposal Q2/Q3:** bad even pairs. General splits need not invert even-pair contractions.

## Environment notes
- arXiv PDFs: the official mirror `https://storage.googleapis.com/arxiv-dataset/arxiv/arxiv/pdf/YYMM/ID vN.pdf`.
  Context papers (PDF + extracted text) are in `papers/` and `papers/sweep/`, at the owner's request.
  Most arXiv papers are not openly licensed for redistribution; consider making the repo private.
- Tools: Python 3 + numpy, sympy, networkx, scipy, python-sat; nauty (`apt install nauty`); LaTeX for the paper.
- Exact box-perfection tester: `code/boxperfect.py`. The faster one is in `code/special_*.py`.
