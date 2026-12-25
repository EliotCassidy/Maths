# Box-perfect K4-free graphs: census, structure and two theorems

> This report uses the combined manuscript’s numbering. See the [current papers](../README.md) and [correspondence table](../audit/second-round.md).

Status labels: **[PROVED]** means a complete proof is given here. It uses as black boxes only the
Chervet–Grappe–Robert criterion (CGR Thm 1.4), Cameron's theorem (B_G TU ⇒ box-perfect) and Berge's theorem for
hypergraphs with edges of size ≤ 3. **[COMPUTED]** means an exact computer check (code in `code/k4f_*.py`).
**[CONJ]** means a conjecture.

## 0. Summary

1. **Census [COMPUTED].** The connected minimally non-box-perfect K4-free graphs number 1, 0, 6, 0, 80 for
   n = 6, 7, 8, 9, 10:
   * n = 6: the 3-sun.
   * n = 8: the 6 K4-free graphs of `census_8.txt`.
   * n = 10: 80 graphs, listed in `k4f_minimal_10.txt`.
2. **Odd Cycle Face Lemma [PROVED, any perfect graph].** A *clean* odd clique cycle (defined in §2) forces a
   non-equimodular face. This gives one uniform proof that the 3-sun, every Σ_m (odd m ≥ 5), every zigzag Z_k
   (k ≥ 1) and every [odd cycle | private ears] graph are not box-perfect.
3. **Theorem T [PROVED].** Let 𝒯 be the class of K4-free perfect graphs in which no edge of a hole lies in a
   triangle. For G ∈ 𝒯 the following are equivalent:
   * G is box-perfect;
   * G has no induced 3-sun;
   * B_G is totally unimodular.

   𝒯 strictly contains the K4-free chordal graphs (Theorem A of the paper) and the bipartite graphs. It was checked on
   all 21,349 connected graphs of 𝒯 with 6 to 10 vertices, with 0 violations [COMPUTED].
4. **Pattern [COMPUTED].** All 86 minimal obstructions on 8 and 10 vertices satisfy the following:
   * Each has exactly one bad face. It is a 3-simplex for 85 of them; the exception has a 5-dimensional face.
   * Each has a clean odd clique cycle, of length 5 (n = 8) or 7 (n = 10). The single exception at n = 10 has length 5.
   * The amended structure conjecture of `census9_REPORT.md` holds for all 86 (details in §4).
   * They fall into three families:
     - unit-vector extensions: 36 at n = 10;
     - non-extension CGR unfoldings: 39;
     - zigzag realisations: 5.

     The zigzag graphs are exactly the obstructions that are neither extensions nor unfoldings: 3 on 8 vertices and
     5 on 10.
5. **Theorem K [PROVED].** A K4-free perfect graph is box-perfect iff no induced subgraph has a clean odd clique
   cycle. See §2 for ⇒ and the proof in paper §8 for ⇐.

6. **Recognition [PROVED].** [Theorem 10.6 and checks](k4_hard_REPORT.md)
   show coNP-completeness even with exactly four triangles. At most three triangles
   suffice for box-perfection. A common vertex of all triangles also suffices.

## 1. Census (step 1) [COMPUTED]

**Method** (`k4f_census.py`, `k4f_census10.py`, `k4f_lib.py`).
* Input: `geng -kP` (K4-free perfect), level by level.
* A graph is a *candidate* iff every vertex-deleted subgraph is box-perfect. The good sets for smaller orders are
  cached in `k4f_good_<m>.txt`, keyed by nauty canonical form.
* Each candidate is decided as follows:
  - disconnected ⇒ box-perfect;
  - B_G TU ⇒ box-perfect (Cameron). TU is tested by the Berge odd-cycle criterion, which was validated against brute
    force on 600 random graphs;
  - otherwise, exact enumeration of all faces cut out by clique equalities that lie in no hyperplane x_v = 0
    (CGR criterion; justification in `special_fastbp.py`).

**Counts.**

| n | K4-free perfect | connected | candidates | minimal obstructions |
|---|---|---|---|---|
| ≤ 7 | — | — | — | 3-sun only |
| 8 | 4184 | 3485 | 4008 | 6 |
| 9 | 42450 | 37576 | 33685 (11490 face-tested) | 0 |
| 10 | — | 529478 | 431216 | 80 |

**Validation.**
* At n ≤ 8 the census reproduces exactly the K4-free members of the independent census `census_8.txt`: G?qax{,
  G?otQ{ = Σ₅, G?qm`{, GCpe^g = Z₂, GCpe^w = Z′₂ and GCZNNo.
* 40 random non-TU 9-vertex graphs declared box-perfect were re-checked with the brute-force tester `boxperfect.py`,
  which looks at all faces. All 40 agree.
* n = 7 and 9 have no K4-free minimal obstructions. All 27 minimal obstructions on 9 vertices contain K4.

Files: `k4f_minimal_{6,8,10}.txt`, `k4f_c10_{0,1}.progress` (status of every 10-vertex candidate),
`k4f_census_log.txt`.

## 2. The Odd Cycle Face Lemma [PROVED]

**Definition.** An *odd clique cycle* of G is C = (x₁, K₁, …, x_k, K_k), where:
* k ≥ 3 is odd;
* the x_i are distinct vertices and the K_i are distinct maximal cliques;
* K_i ∩ X = {x_i, x_{i+1}}, where X = {x₁, …, x_k} and indices are taken mod k.

This is exactly an odd-cycle submatrix of B_G.

Let F_C = STAB(G) ∩ {x(K_i) = 1 for all i}. C is **clean** if:
* (a) F_C ≠ ∅;
* (b) every x_i lies in some vertex (stable set) of F_C;
* (c) no maximal clique other than K₁, …, K_k is tight on all of F_C.

**Lemma.** If G is perfect and has a clean odd clique cycle, then G is not box-perfect.

*Proof.*
1. **The face-defining matrix.** F_C is a face, and its vertices are the stable sets meeting every K_i exactly once.
   Let Z = {v : x_v ≡ 0 on F_C}. By (b), Z ∩ X = ∅. By (c), the constraints tight on all of F_C are exactly
   x(K_i) ≤ 1 and x_z ≥ 0 (z ∈ Z). So the row space of a face-defining matrix is W = span{χ(K_i), e_z}.
2. **A vector of W.** Put v = Σ_i (−1)^i χ(K_i) and let v′ be v with its Z-coordinates set to 0, so v′ ∈ W.
   * Since x_j lies only in K_{j−1} and K_j, we get v′(x_j) = 0 for j ≥ 2, and v′(x₁) = −2 because k is odd.
   * For every vertex S of F_C, v′·χ(S) = Σ(−1)^i = −1, which is odd. So v′ has an odd entry.
3. **v′ is elementary.** Suppose w = Σλ_iχ(K_i) + Σμ_z e_z is nonzero with supp w ⊆ supp v′. Then for j ≥ 2,
   0 = w(x_j) = λ_{j−1} + λ_j. So λ alternates, and w is a multiple of v′.
4. **Elementary vectors of an equimodular row space.** If a full-row-rank matrix M is equimodular, every elementary
   vector of row(M) is a multiple of a {0,±1} vector.
   * Let σ be the support of an elementary vector. The columns outside σ have rank r − 1.
   * Choose r − 1 independent columns B among them. Up to a common factor, the entries of the vector are
     ±det M[B ∪ {j}].
5. **Conclusion.** v′ has entries −2 and odd, so it is not such a multiple. Hence no face-defining matrix of F_C is
   equimodular, and G is not box-perfect by CGR Thm 1.4 (G is perfect, so its clique system is TDI). ∎

**Corollaries [PROVED].**
* **3-sun.** The three ear triangles, with X the central triangle, form a clean cycle.
* **Σ_m, for every odd m ≥ 5.**
  - Take K₀ = {0,1,t_a}, K₁ = {1,2,t_b}, K₂ = {2,3,t_c} and K_i = {i, i+1} for 3 ≤ i ≤ m−1.
  - These transversals cover all of X and show that T = {0,1,2} is not tight: {t_a,t_b,t_c,4,6,…,m−1},
    {0,t_b,3,5,…,m−2}, {1,t_c,4,…,m−1} and {2,t_a,4,…,m−1}.
  - The only other maximal clique is T.
  - Σ_m is perfect: its only hole is the even hole C_{m−1}, and it has no C̄₇ because the core has maximum degree 3.
* **Z_k, for every k ≥ 1.**
  - Take X = {a₁, b₁, …, a_k, b_k, c} with the 2k+1 cliques {a_i,b_i,w}, {b_i,a_{i+1},w}, {b_k,c,q} and {c,a₁,p}.
  - The four transversals {a_*,q}, {b_*,p}, {c,w} and {w,p,q} miss every other maximal clique. These are {a_k,b_k,c}
    and the edges {c, a_i}.
  - Z_k is perfect for every k: every hole is a C₄, and C̄₇ is excluded by degree counting. This removes the "k ≤ 4"
    restriction in `special_graphs_REPORT.md`.
* **[odd cycle | private ears].** Any odd clique cycle in which every K_i has a vertex lying in no other maximal clique
  is clean: the private vertices form a transversal that misses every other clique. This recovers DZZ Lemma 2.2 for
  ω ≤ 3. Example: the 10-vertex obstruction I?B@c\mFo = [C₅ | I₅].

**Sanity check [COMPUTED].** 1726 non-TU box-perfect graphs were tested: all of them with ≤ 8 vertices, plus a
sample of 3000 graphs on 9 vertices. None has a clean odd clique cycle (`k4f_validate_clean.py`).

## 3. Theorem T [PROVED]

**Class 𝒯.** G is K4-free and perfect, and no edge of a hole of G lies in a triangle. Equivalently, no vertex
outside a hole H is adjacent to two consecutive vertices of H.
* Membership is polynomial: the edge ab with a common neighbour is on a hole iff a and b are connected in
  G − ab − (N(a) ∩ N(b)).
* 𝒯 contains all K4-free chordal graphs and all bipartite graphs. It is closed under induced subgraphs.

**Theorem T.** For G ∈ 𝒯: box-perfect ⇔ 3-sun-free ⇔ B_G TU.

*Proof.*
1. **TU ⇒ box-perfect** is Cameron's theorem.
2. **Box-perfect ⇒ 3-sun-free**, because the 3-sun is not box-perfect (§2) and box-perfection is hereditary.
3. **3-sun-free ⇒ TU.** Suppose B_G is not TU. The rows of B_G have size ≤ 3, so by Berge there is an odd clique
   cycle. Take one with k minimal and let U = X.
   * **k ≥ 5 is impossible.**
     - Let e = x_a x_b be a chord of the Hamiltonian cycle C = x₁…x_k of G[U]. Let A be the arc of C between x_a and
       x_b with an even number p ≥ 2 of edges.
     - If some maximal clique L ⊇ e has L ∩ V(A) = {x_a, x_b}, then A together with L is an odd clique cycle of
       length p + 1 < k, contradicting minimality.
     - So every chord lies in a triangle. Chords exist, because G[U] is not an odd hole.
     - If G[U] had a hole H, its edges would lie in no triangle (definition of 𝒯), so they would all be edges of C.
       Then H = C, which has chords: a contradiction. Hence G[U] is chordal.
     - Now the argument of Theorem A applies. A simplicial vertex x_s of G[U] has adjacent cycle-neighbours
       x_{s−1}, x_{s+1}. The chordal triangle lemma gives x_m with t′ = {x_{s−1}, x_{s+1}, x_m} a maximal clique.
       Then (x_{s−1}, K_{s−1}, x_s, K_s, x_{s+1}, t′) is an odd clique cycle of length 3 < k. Contradiction.
   * **k = 3.**
     - T = {x₁, x₂, x₃} is a triangle and K_i = {x_i, x_{i+1}, w_i}. The w_i are distinct and w_i is not adjacent to
       x_{i+2}, because G is K4-free.
     - If w₁ ~ w₂, then w₁ x₁ x₃ w₂ is a hole whose edge x₁x₃ lies in the triangle T, which 𝒯 forbids.
     - So the w_i are pairwise non-adjacent, and they induce a 3-sun with T. Contradiction. ∎

Corollary: box-perfection in 𝒯 is decidable in O(n⁶).

**Verification [COMPUTED, `k4f_verifyT.py`].** All connected graphs of 𝒯 with ≤ 10 vertices were checked:
47, 166, 724, 3315 and 17097 graphs for n = 6, …, 10. The three conditions agree on every one of them, so there are
0 violations.

**Why 𝒯 cannot be enlarged naively.** Box-perfect but non-TU K4-free graphs exist:
* the 3-sun plus one edge between two ears (a C₄ hole with an edge in a triangle);
* Σ_m − t_c (box-perfect, because Σ_m is minimal), whose hole C_{m−1} has the edge 02 in the triangle {0,1,2}.

So outside 𝒯 "box-perfect ⇔ TU" fails. The clean-cycle condition of §2 is what replaces TU there.

## 4. Pattern analysis of the 86 obstructions (step 2) [COMPUTED, `k4f_classify.py`]

The full per-graph data is in `k4f_classify_out.txt` (JSON lines) and `k4f_classify_log.txt`.

**Shared features.**
* Each graph has exactly 1 bad face.
* For 85 of them the bad face is a 3-simplex: 4 stable sets, minors {1,2}, rank n − 3.
* The exception is I?B@c\mFo: a 5-dimensional face with 8 vertices and rank 5, of type [C₅ | I₅].
* Every one has a clean odd clique cycle. Its length is 5 for n = 8 and 7 for n = 10, except I?B@c\mFo (length 5).
* None has a universal vertex. (A K4-free graph with a universal vertex u has G − u bipartite, so operation 3,
  (co-H)⁺, cannot occur.)

**Holes.**
* All 86 are non-chordal.
* 5 of them are C₄-free; their only holes are C₆. These are Σ₇ = I?BD?pPIw, I?bB@bEfO, I?B@cXaFO, I?BDA_jEw and
  I?b@bE[pO.
* The other 81 contain a C₄.

**Families.**

| family | n = 8 | n = 10 | identification |
|---|---|---|---|
| unit-vector extension, bad face [A \| units], \|det A\| = 2 | 3 (G?qax{, Σ₅, G?qm`{) | 36 (incl. Σ₇ and [C₅\|I₅]) | — |
| not an extension, but a strict CGR unfolding of a smaller obstruction | 0 | 39 | faces [A \| units \| W] |
| neither (reverse split only) | 3 (Z₂, Z′₂, GCZNNo) | 5 | **exactly the 5 zigzag realisations of the k = 3 face**: Z₃ and N_c ∈ {a₁b₁b₃, a₁b₁a₂b₂b₃, a₁b₁a₂a₃b₃, whole path} |

* 77 of the 86 are strict CGR unfoldings of a perfect non-box-perfect graph with n − 2 vertices.
* All 86 are reverse splits of a perfect non-box-perfect graph with n − 1 vertices. Here splits are taken in the
  sense of `census9_REPORT.md`. This original test merges two non-adjacent vertices into v
  with N(v) ⊇ N(x) ∪ N(y) without imposing the face condition.

**Face-conditioned alternatives.** The [second check](../audit/second/README.md)
verifies a construction for every one of these 86 entries. There are 38 with
both a unit extension and an unfolding, one with only a unit extension among
these two tests, and 39 with only an unfolding. For the remaining eight it
checks a split on the required parent face. See the K4free rows marked S in
[verify.log](../audit/second/verify.log) and the certificate table in the
[preprint](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf). The eight witnesses suffice for the disjunction.
The existence of a face-conditioned split for each of the other 78 was not tested.

## 5. Conjectures and what remains open (step 3)

* **Theorem K [PROVED].** The missing implication follows from (P_D) and the maximal
  bad face theorem. See [the proof](I_REPORT.md) and [the graph reduction](conjK_REPORT.md).
  The minimal obstructions are precisely the induced-subgraph-minimal graphs carrying
  a clean odd clique cycle within the K₄-free perfect class.
* **Infinite families (all [PROVED] non-box-perfect):**
  - 3-sun;
  - Σ_m;
  - Z_k and their N_c-variants, whenever the variant is perfect and the 4 transversals miss the other cliques (this is
    the same check as for Z_k);
  - [odd cycle with chords | private ears];
  - CGR unfoldings and Split-Lemma splits of all of these.

  Theorem 6.4 of the preprint proves minimality for Σₘ and the specified F₃(t)
  family. The finite computations alone do not prove minimality in general.
* **(K4, C₄, odd-hole)-free graphs.** This natural class is automatically perfect. Its obstructions up to 10 vertices
  are the 3-sun and the five C₆-graphs listed above, so it is not just {3-sun, Σ_m}. An explicit family description is still open.
* **Not done.** The n = 11 census. An isomorphism grouping of
  the 36 + 39 non-zigzag graphs into parametrised families (beyond Σ₇ and [C₅|I₅]).

## 6. A restriction on the extra columns [PROVED]

Let F be a maximal bad full-support face of a K₄-free perfect graph. By Theorem K's
local form (Q′), write its tight cliques in cycle order as K₁,…,Kₖ with cycle vertices X.
For w outside X mark the rows containing w. If there are any marks, then either

* all cyclic gaps (numbers of unmarked rows between successive marks) are even, so
  the column has odd weight, or
* exactly two consecutive rows are marked, so the column duplicates the column of
  their common cycle vertex.

**Proof.** No proper subfamily of the tight cliques can contain an odd clique cycle.
Indeed, independence makes that cycle clean by Theorem S. Imposing its equalities
gives a strictly larger face by the same theorem and a bad one by the Odd Cycle Face
Lemma. If a gap between marks i and j has odd length g, follow the path of g unmarked
rows from x_{i+1} to x_j. Close the path through w using K_j and K_i. Each of these
two rows meets the new cycle vertices only in w and the corresponding endpoint,
and none of the path rows contains w. This gives an odd clique cycle of length g+2.
It must use all k rows, so there are exactly two marks, adjacent around the other
side. Otherwise all gaps are even and the number of marks has the parity of k. ∎

**[PROVED] Minimal obstructions.** In a minimally non-box-perfect K₄-free perfect graph,
a bad face must have full support by the zero-coordinate argument. On a maximal bad
face no vertex can have an unmarked column. Otherwise delete that vertex and restrict
a positive relative-interior point. Every tight clique remains maximal. Any new maximal
clique would have extended by the deleted vertex, so is strictly slack at the restricted
point by positivity. All other slack cliques stay slack. The same clean cycle thus survives
in a proper induced subgraph, a contradiction. Each row has room for at most one vertex
outside X, giving **k < n ≤ 2k**. Equality n = k is impossible since the cycle equations
alone on X would force every coordinate to be 1/2, whereas the nonempty face contains
a stable set.

**[COMPUTED]** In the three samples of `code/I_K_exact.py` described in
`I_REPORT.md`, the gap test ran on respectively 12, 87 and 150 cycle presentations of
bad faces with good covers. Among nonzero extra columns the counts (odd, duplicate)
were (36,0), (263,0) and (461,16). Every census obstruction had all columns covered.
**[OPEN]** Can the duplicate alternative occur in a minimal obstruction?

## Files

* Code: `code/k4f_lib.py`, `k4f_census.py`, `k4f_census10.py`, `k4f_validate9.py`, `k4f_analyze.py`,
  `k4f_clean.py`, `k4f_validate_clean.py`, `k4f_verifyT.py`, `k4f_classify.py`.
* Data: `data/k4f_minimal_{6,8,10}.txt`, `k4f_good_{1..9}.txt`, `k4f_c10_{0,1}.progress`,
  `k4f_classify_out.txt`, `k4f_classify_log.txt`, `k4f_verifyT_out.txt`.
