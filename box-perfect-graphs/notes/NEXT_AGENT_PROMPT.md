> Historical working notes. Relative paths in the text start at the project root. See the [current preprints](../README.md) and [numbering guide](../audit/second-round.md).

# Historical prompt for the next research agent

> **[PROVED]** The task below is complete. For current work start with `RESUME.md`,
> `notebook.md` §18 and `paper/main.tex` §8. The original prompt follows for context.

Copy everything below the line into a new session (Claude Code or similar, with shell access and GitHub access).

---

You are continuing a mathematical research project on **box-perfect graphs**. It is Question 1 and the
"forbidden structures" programme of a LAMSADE PhD proposal by Denis Cornaz (Université Paris Dauphine). Your final
goal is to **prove Conjecture K below** (a forbidden-structure characterisation of box-perfect K4-free perfect graphs).
The current bottleneck is to prove the combinatorial statement **(P_D)**.

## 0. Resources

**Repository.** GitHub `EliotCassidy/Maths` (public; the old name `EliotCassidy/maths` redirects). Everything is in
the folder `box-perfect-graphs/`:
```
git clone https://github.com/EliotCassidy/Maths.git && cd Maths/box-perfect-graphs
```

**Read first, in this order.**
1. `RESUME.md`: entry point, proved results, open threads.
2. `data/I_REPORT.md`: the latest work on statement (I). This is where you start.
3. `data/conjK_REPORT.md`: Conjecture K and the reduction to (I) (Theorems S, Q, Lemma B, Lemma R, Lemma D).
4. `data/k4free_REPORT.md`: Odd Cycle Face Lemma, Theorem T, census of K4-free minimal obstructions (n ≤ 10).
5. `paper/main.tex` / `paper/main.pdf`: LaTeX draft. Section 8 is on K4-free graphs and contains Lemma 8.7
   (= M1), Corollary 8.8, Lemmas 8.9 and 8.10, and Proposition 8.11 (the reduction to (P_D)).
6. `notebook.md`: full research log, §0–17.
7. `papers/`: PDFs and text of the reference papers (DZZ 2018, CGR 2021, Chervet–Grappe WBPGT, CNP, CGV, the
   proposal, …).
8. `bibliography.md`, `ai_methods.md`.

**Code** (`code/`, Python 3). Key files:
* `k4f_lib.py`: graph6 I/O, stable sets, maximal cliques, equimodularity test, bad-face enumeration.
* `conjK_lib.py`: perfection test, maximal bad faces, random K4-free perfect extensions.
* `k4f_clean.py`: odd clique cycles and the clean test.
* `I_explore.py`: full face lattice of STAB(G) above full-support faces.
* `I_pure3.py`: facets via qhull and a "bad proper face" search, for arbitrary vector sets.
* `I_PD.py` / `I_PDf.py`: random tests of (P_D), with all faces or facets only.
* `I_star*.py`: tests of the refuted shortcut (★).
* `I_M1check.py`: sanity check of Lemma M1.

**Data** (`data/`): censuses `k4f_minimal_{6,8,10}.txt` (graph6), `census_8.txt`, `cens9_minimal9.txt`, and the reports.

**Environment.**
```
pip install numpy sympy networkx scipy python-sat
apt-get install -y nauty texlive-latex-extra
```
Paper build: `cd paper && pdflatex main.tex && pdflatex main.tex`.

If arxiv.org is blocked, the GCS mirror works:
`https://storage.googleapis.com/arxiv-dataset/arxiv/arxiv/pdf/YYMM/<id>vN.pdf`.

**Saving work.** Commit and push regularly to `main` of `EliotCassidy/Maths`, inside `box-perfect-graphs/`. Keep
`RESUME.md`, `notebook.md` and the relevant `data/*_REPORT.md` up to date. Copy new code to `code/`.

## 1. Rules (scientific integrity)

* Never invent results, citations or references. If you cite a paper, it must be in `papers/` or found and read by
  you.
* Never present a computation as a proof. Label every claim **[PROVED]** (complete proof written down and checked
  line by line), **[COMPUTED]** (exact computer check, with the script name) or **[CONJ]/[OPEN]**.
* When you believe you have a proof, try hard to break it:
  - test every intermediate lemma numerically with the existing tools;
  - look for counterexamples on random and exhaustive small instances.

  Several plausible lemmas in this project were refuted this way (see the "ruled out" lists in the reports).
* Do not assume minimally non-TU matrices are binary unless the setting forces it.
* If you use subagents, verify their proofs yourself before recording them as PROVED.

## 2. Definitions

* G is perfect, so STAB(G) = QSTAB(G) = {x ≥ 0 : x(K) ≤ 1 for every maximal clique K}.
* G is box-perfect iff the clique system is box-TDI. By Chervet–Grappe–Robert (Thm 1.4) this holds iff every face of
  STAB(G) has an equimodular face-defining matrix.
* A face F is **bad** if its tight-constraint row space W is not **regular**, where regular means every
  minimal-support vector is a multiple of a {0,±1} vector. W is regular iff W^⊥ is regular. Faces with zeros reduce
  to full-support faces of G − Z, so only full-support faces matter.
* For a full-support face F:
  - 𝒯 = 𝒯_F is the set of tight maximal cliques;
  - W = span χ(𝒯);
  - L = W^⊥ = lin(F);
  - P_F = conv χ(𝒯), which lies on {y : x̄·y = 1} for x̄ ∈ relint F.

  The faces of STAB(G) containing F correspond, order-reversed, to the faces of P_F. **F is simplicial** if χ(𝒯) is
  linearly independent.
* **Odd clique cycle** C = (x₁, K₁, …, x_k, K_k): k odd, K_i maximal cliques, K_i ∩ X = {x_i, x_{i+1}}.
  - F_C = STAB ∩ {x(K_i) = 1 for all i}.
  - C is **clean** if F_C ≠ ∅, every x_i lies in some vertex of F_C, and no other maximal clique is tight on F_C.
  - Odd Cycle Face Lemma [PROVED]: a clean odd cycle makes G non-box-perfect.

**Conjecture K [OPEN].** A K4-free perfect graph is box-perfect iff no induced subgraph has a clean odd clique cycle.
It is verified for n ≤ 10.

**Statement (I) [OPEN].** In a K4-free perfect graph, every maximal bad full-support face is simplicial.
* Theorem Q [PROVED]: (I) ⇒ Conjecture K, and (I) is equivalent to (Q′): every maximal bad face has 𝒯 equal to a
  clean odd cycle.

## 3. What was proved last session (see `data/I_REPORT.md` and paper Section 8)

* **Lemma M1 [PROVED, arbitrary real vectors].** Let 𝒯 be finite on an affine hyperplane missing 0, and let every
  facet of P = conv 𝒯 span a regular subspace. Then every non-±1 circuit d of L has |supp d| = dim W + 1, and
  W ∩ R^{V∖D} = 0.

  *Proof idea.* Every facet normal must lie in L + R^D, or d would survive as a bad circuit of that facet. The facet
  normals plus L span R^V.
* **Corollary M2 [PROVED].** If F is bad and all its covers are good, then:
  - every tight clique meets D;
  - P_F ≅ Q = conv{χ(K ∩ D)} ⊂ d^⊥ ∩ R^D, where each K ∩ D is a d-zero-sum pair or triple;
  - a face of Q with non-regular span gives a bad face above F.
* **Lemma M3 [PROVED].** Let a facet of Q be regular, with normal h. Then:
  - the columns (d_k, h_k) lie in ±{α, β, α+β};
  - the facet normal can be chosen in {0,±1}^D;
  - the vertices off the facet are only (i) pairs across two classes of equal |d|, or (ii) triples (t, t, −2t) with
    the two t's in the same class.
* **Lemma M4 [PROVED].** If all facets are regular, then after scaling |d| takes the values {1,2} or {1,2,3}.
* **Proposition [PROVED].** (P_D) ⇒ (I) (even ⇒ "every non-simplicial bad face has a bad cover") ⇒ Conjecture K.

## 4. The target: (P_D)

**(P_D).** Setting:
* D is finite; d ∈ R^D has no zero entry, and {|d_k|} is {1,2} or {1,2,3}.
* 𝒬 is a family of 2- and 3-subsets K of D with d(K) = 0, whose indicator vectors span d^⊥ and lie on an affine
  hyperplane missing 0.

Claim: if every facet of Q = conv χ(𝒬) spans a regular subspace of R^D, then |𝒬| = |D| − 1 (Q is a simplex).

You may also use the extra structure available in the graph setting:
* the K ∩ D come from distinct maximal cliques of a K4-free perfect graph;
* all proper faces, not just facets, are regular;
* Lemma M1 holds for *every* bad circuit of L, not only d.

**Evidence [COMPUTED].**
* 0 failures in 1,940 random instances (facets only) and 8,771 (all faces).
* Graph data: every non-simplicial bad face had a bad cover (33/33).

**Known dead ends [COMPUTED].**
1. "Some coordinate face {K : u ∉ K} is a bad facet" (★) is false. Exhaustive n = 6 gives 18 failures, e.g.
   d = (1,1,1,1,−2,−2) with 𝒬 = {235, 135, 124, 034, 025, 015}; only non-coordinate facets are bad there.
2. The analogue with 0/1 vectors of weight up to 5 is false: d = (−1,−1,−1,1,1,2),
   𝒬 = {23, 24, 04, 13, 01235, 01245}. So the size-≤3 hypothesis must be used.
3. Circuits among the tight cliques are not just "squares"; circuits with 6 and 8 cliques occur in bad faces.

**Suggested plan.**
1. **Case {|d|} = {1,2}.** Write D = N⁺ ∪ N⁻ ∪ T⁺ ∪ T⁻, by magnitude and sign. The sets are:
   - N⁺N⁻ pairs and T⁺T⁻ pairs;
   - triples {n, n′, t} with n, n′ ∈ N^± and t ∈ T^∓.

   Encode this as a signed or gain graph on N, with triples as edges labelled by T-vertices. Use Lemma M3 to list
   all possible regular facets (a facet normal is z ∈ {0,±1}^D with d = a·z on A, d = c·z on C, and |d| = |c − a|
   on the zero set B). Show that a non-simplex Q always has a facet z whose zero set has rank |D| − 2 and that is
   not regular. Test every intermediate claim with `I_PDf.py`-style scripts, and exhaustively for |D| ≤ 7.
2. Then do the case {1,2,3}.
3. Alternatively, find a different, conceptual proof. For example, show that a non-simplex Q has a facet ℱ whose
   off-facet vertex set has ≥ 2 elements, and use the pair/triple description of off-facet vertices (Lemma M3) to
   build a bad facet adjacent to it. Ridges lie in exactly two facets, which may help.
4. If (P_D) turns out false, find the smallest counterexample. Then check whether it is realisable by tight cliques
   of a K4-free perfect graph (use the extra hypotheses above). If it is, it refutes (I); Conjecture K may still hold
   via (I′) (see `conjK_REPORT.md`, Theorem E).
5. Once (P_D) is proved, write the full proof chain into `paper/main.tex` as Section 8: M1 → M2 → M3 → M4 → (P_D)
   → (I) → (Q′) → Conjecture K. Remove "(I) remains open" and update the abstract, the open problems,
   `RESUME.md` and the notebook. Then push.

Secondary threads, if time remains (see `RESUME.md`): the structure conjecture for general minimal obstructions;
the n = 11 K4-free census; the disjoint-big-cliques chordal case; proposal Questions 2 and 3 (bad even pairs).
