# How to resume this project

Topic: Question 1 of the LAMSADE PhD proposal "Box-perfect graphs" (advisor D. Cornaz):
"Given a minimally non-totally unimodular matrix, what is the minimum number of unit vectors
to be added as new columns to obtain a matrix describing a face of the stable set polytope of
some perfect graph?", and the proposal's broader goal: forbidden-structure characterisations
of box-perfect graphs.

Start with `notebook.md` (the full research log, §0–16), then `paper/main.pdf` (draft).

## Proved results (see paper)
1. **Question 1.** For 0/1 minimally non-TU (mnTU) matrices A of order m:
   - r(A) ∈ {0} ∪ [3, m];
   - r⁺(A) ≥ max(3, w_max − 1) and r⁺(A) ≤ m − 1 for m ≥ 4;
   - exact values for odd cycles (3), an all-ones row (m − 1), and a row of weight m − 1 (m − 2);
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
   counterexamples to Ding–Zang–Zhao's Conjecture 1.4.
5. **Odd Cycle Face Lemma and Theorem T** (K₄-free; paper §"K4-free perfect graphs").

## Computed data (`data/`)
- **Minimal non-box-perfect graphs.**
  - Counts 1, 1, 9, 27 for n = 6..9: `census_8.txt`, `cens9_minimal9.txt`;
    reports in `census9_REPORT.md` and `special_graphs_REPORT.md`.
  - Minimal chordal obstructions: 1, 1, 1, 3, 7 for n = 6..10
    (`minimal_nonTU_chordal_{9,10}.txt`).
- **K₄-free perfect graphs (census and analysis done; `data/k4free_REPORT.md`).**
  - Minimal obstructions: 1, 0, 6, 0 for n = 6..9 (`k4f_minimal_*.txt`).
  - **80 on n = 10** (`k4f_minimal_10.txt`, from `k4f_c10_*.progress`, both halves complete).
- **Structure conjecture (fits all 38 obstructions on ≤ 9 vertices).** Every minimal
  obstruction is either a unit-vector extension [A | U] with |det A| = 2, or arises from a
  smaller obstruction by one of:
  - unfolding;
  - split;
  - G ↦ complement(G) + universal vertex.

## Open threads (next steps)
1. **K₄-free:** DONE so far:
   - Odd Cycle Face Lemma (proved): a clean odd clique cycle forces non-box-perfection.
   - Theorem T (proved): K₄-free perfect graphs with no hole edge in a triangle are
     box-perfect ⇔ 3-sun-free ⇔ TU.
   - Census to n = 10 fits the structure conjecture.
   - Reduction (agent, `data/conjK_REPORT.md`, checked line by line): Conjecture K ⇔ (I)
     every maximal bad face has linearly independent tight cliques. (I) held in all tests.
   - Attack on (I) (`data/I_REPORT.md`, paper Lemma 8.7 to Prop. 8.11; next-agent brief in `NEXT_AGENT_PROMPT.md`): proved Lemma M1. If all facets above a bad face F are
     good, every bad circuit d of lin F has |supp d| = rank + 1, and P_F embeds in d^⊥ ∩ R^D. Regular facets have
     0/±1 normals, and |d| ∈ {1,2} or {1,2,3}. So (I) reduces to the combinatorial statement (P_D) on zero-sum
     pairs and triples: 0 failures in ~10k tests, not yet proved. A proof must use non-coordinate facets
     (counterexample to (★) at |D| = 6) and weight ≤ 3 (the weight-5 analogue fails).
   OPEN: Conjecture K, i.e. K₄-free perfect G is box-perfect ⇔ no induced subgraph has a clean
   odd clique cycle. The missing step: every bad face yields a clean odd cycle. Also the n = 11
   census.
2. **Structure conjecture:** prove uniqueness of the bad face, the [A | U | W] shape, and the
   three operations.
3. **Disjoint big cliques:** chordal graphs whose cliques of size ≥ 4 are pairwise disjoint;
   find the explicit list (odd suns, S̄₃⁺, tree-house graphs; Caoduro–Neuwohner–Paat
   Thm 1.4).
4. **Proposal Q2/Q3:** bad even pairs (splits = reversed even-pair contractions).

## Environment notes
- arXiv PDFs: the official mirror `https://storage.googleapis.com/arxiv-dataset/arxiv/arxiv/pdf/YYMM/ID vN.pdf`.
  Context papers (PDF + extracted text) are in `papers/` and `papers/sweep/`, at the owner's request.
  Most arXiv papers are not openly licensed for redistribution; consider making the repo private.
- Tools: Python 3 + numpy, sympy, networkx, scipy, python-sat; nauty (`apt install nauty`); LaTeX for the paper.
- Exact box-perfection tester: `code/boxperfect.py`. The faster one is in `code/special_*.py`.
