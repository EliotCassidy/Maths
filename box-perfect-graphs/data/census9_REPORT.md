# Minimal non-box-perfect graphs on 9 vertices, and the structure of all minimal obstructions on ≤ 9 vertices

> **Later update [PROVED].** The amended conjecture in §2 fails at ten vertices
> under its stated bad-face and Split-Lemma conditions. See
> [the general report](structure_REPORT.md) for the counterexample, scope and
> parity theorem. The results below record the earlier census.


**Status labels.**
* [COMPUTED]: an exact computer check. Scripts are `code/cens9_*.py`; outputs are `data/cens9_*`.
* [PROVED]: a proof is given here.
* [CONJ]: a conjecture.
* [COND]: relies on a result quoted from the project but not re-proved here.

## 0. Summary

* **Task 1 [COMPUTED].** There are exactly **27** minimally non-box-perfect connected graphs on 9 vertices (list in §1).
  - Together with the 11 known ones on ≤ 8 vertices, that makes 38 minimal obstructions on ≤ 9 vertices.
  - Every one of the 38 has **exactly one bad face**, and that face's maximal minors are **{1, 2}**.
* **Task 2.** The structure conjecture as stated has **exactly 3 exceptions** on ≤ 9 vertices: `H@Mi}^~`, `HBfHz^~` and `HHbIx~~`.
  - Each exception is (co‑H)⁺, the complement of a minimal 8-vertex obstruction H plus a universal vertex.
    The three H are G?qax{, G?otQ{ and G?qm`{.
  - Adding the operation H ↦ (co‑H)⁺ (proved below to preserve non-box-perfection) removes every exception.
* **Task 3.**
  - New theorems: Lemma 3.1 and Theorems 3.2–3.4 below.
  - New [CONJ]: uniqueness of the bad face, minors {1, 2}, and |W| ≤ 1.
  - Spin-off: **5 new minimal obstructions on 10 vertices**, built as (co‑H)⁺ [COMPUTED + PROVED].

## 1. Task 1: the 9-vertex census

### Method

**Level sets.**
* nauty builds canonical sets BP_k of all box-perfect graphs on k ≤ 8 vertices, connected or not. Script: `cens9_levels.py`.
* Induction step: G is in BP_k iff
  - every G − v is in BP_{k−1},
  - G is not C_k or co-C_k (odd k ≥ 5), and
  - G is not one of the known minimal obstructions.
* The known minimal obstructions are the 3-sun, F@d^w and the 9 graphs in `census_8.txt`.
* Minimal obstructions are connected, because box-TDI-ness of a block-diagonal system holds block by block.
* Check: BP_8 contains 7312 connected graphs. This equals the 7321 candidates of the 8-vertex validation minus the 9 obstructions.

**Candidates.**
* A candidate is a connected 9-vertex graph G whose deletions G − v are all in BP_8, and which is not C9 or co-C9.
* Such a G is automatically perfect.
* This is equivalent to the requested prefilter: perfect, with no induced copy of any of the 11 known obstructions.
* Result: **106 978 candidates** out of the 261 080 graphs.

**Exact test.**
* I ran `special_fastbp.bad_clique_faces` on every candidate, in 2 processes (2744 s each). Script: `cens9_run.py`.
* This test is exact when all deletions are box-perfect. It checks the faces cut out by clique equalities that lie in no x_v = 0.
* Result: **27 graphs flagged**, listed in `data/cens9_minimal9.txt`.
* Each flagged graph is minimal, since all its deletions are box-perfect.
* Cameron's TU filter was not needed.

**Cross-checks [COMPUTED].**
* `boxperfect.box_perfect` is the original exact tester, which checks all faces including those with x_v = 0 equalities.
  It confirms all 27 are non-box-perfect and that all 243 of their deletions are box-perfect (`cens9_crosscheck_flagged_out.txt`).
* All 27 have a non-TU clique matrix, as Cameron's theorem requires.
* The 3 chordal ones coincide, up to isomorphism, with the 3 graphs in `chordal_minimal_9.txt`. That file is independent and based on the TU theorem.
* H{OffRc (= `HCOcy{~`), found earlier, is in the list.
* A random sample of 120 non-flagged candidates was re-tested with `box_perfect`: all 120 are box-perfect, 0 disagreements (`cens9_crosscheck_sample_out.txt`, 460 s). An earlier 400-graph run was cut off by the session interruption.

### Per-graph data [COMPUTED]

Script: `cens9_analyze.py`. Full JSON is in `cens9_analysis_9.jsonl` and `cens9_analysis_le8.jsonl`.

Columns:
* **face**: rank / dim / #vertices (stable sets) / S = simplex or nonS / #tight maximal cliques.
* **type**: Fano type of a 3-dim bad face, followed by the class multiplicities.
  - τ1 = 3 pair classes + 3 singletons.
  - τ2 = all 7 classes.
* **ext**: does the bad face have a tight-clique row basis of the form [A | unit columns] with |det A| = 2? The note says whether A is mnTU.
* **min|W|**: the minimum number of non-unit columns outside a block A with |det A| = 2 and [A | U] non-equimodular. The weight of the W column is in brackets.
* **split src**: the canonical sources H of a reverse split satisfying the Split Lemma condition. "nm:" means H is non-box-perfect but not minimal.
* **unf src**: the source of a reverse strict CGR unfolding.
* **#spl L/all**: the number of reverse splits satisfying the lemma condition / all reverse splits from a perfect non-box-perfect H.
* **(co‑H)⁺**: the minimal H such that G ≅ (co‑H)⁺. These are exactly the graphs with a universal vertex.

| g6 | m | chordal | split | ω | #simp | Aut | face | type | ext | min\|W\| | split src | unf src | #spl L/all | (co‑H)⁺ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `H?DH\n]` | 17 | n | n | 4 | 2 | 1 | 6/3/4/S/6 | τ2 3111111 | yes (mnTU) | 0 | nm:`G?Og~{` | `F@d^w` | 1/11 | |
| `H?DPS~~` | 18 | **Y** | n | 4 | 3 | 2 | 6/3/4/S/6 | τ2 2211111 | yes (mnTU) | 0 | nm:`G?`X~{` | – | 2/4 | GCrr}{ |
| `H?DSP^n` | 16 | n | n | 4 | 3 | 1 | 6/3/4/S/6 | τ2 3111111 | yes (mnTU) | 0 | nm:`G?G]Z{` | `F@d^w` | 1/14 | |
| `H?IOy^j` | 16 | n | n | 4 | 3 | 1 | 6/3/4/S/6 | τ2 3111111 | yes (mnTU) | 0 | nm:`G?Og~{` | `F@d^w` | 1/17 | |
| `H?Isy\|z` | 19 | n | n | 4 | 2 | 1 | 6/3/4/S/6 | τ2 2211111 | yes (mnTU) | 0 | nm:`G?`X~{`, `GCrmt[` | – | 2/9 | |
| `H?MZBuv` | 18 | n | n | 4 | 2 | 1 | 6/3/4/S/6 | τ2 2211111 | no | 1 (3) | nm:`G@_i~{`, nm:`GDPh{{` | – | 2/9 | |
| `H?MZJuv` | 19 | n | n | 4 | 2 | 1 | 6/3/4/S/6 | τ2 2211111 | no | 1 (3) | nm:`G@_i~{`, `GCrmt[` | – | 2/4 | |
| ``H?O\`^\`` | 16 | n | n | 4 | 2 | 1 | 6/3/4/S/6 | τ2 3111111 | yes (mnTU) | 0 | nm:`G?Og~{` | `F@d^w` | 1/13 | |
| `H?cQHNn` | 15 | n | n | 4 | 3 | 2 | 6/3/4/S/6 | τ2 3111111 | yes (mnTU) | 0 | nm:`G?G]Z{` | `F@d^w` | 1/16 | |
| `H?d@G~f` | 15 | n | n | 4 | 3 | 2 | 6/3/4/S/6 | τ2 3111111 | yes (mnTU) | 0 | nm:`G?Og~{` | `F@d^w` | 1/17 | |
| `H@?\|Y~~` | 21 | n | n | 5 | 3 | 2 | 4/5/6/S/4 | – (9 classes) | yes (mnTU) | 0 | – | – | 0/4 | G?qe\|{ |
| `H@@Ls\|^` | 18 | **Y** | n | 4 | 3 | 1 | 6/3/4/S/6 | τ2 2211111 | yes (mnTU) | 0 | nm:`G?`X~{`, nm:`GCdXz[` | – | 2/13 | |
| `H@Dq\Uz` | 18 | n | n | 4 | 2 | 1 | 6/3/4/S/6 | τ2 2211111 | no | 1 (3) | nm:`G@_i~{`, nm:`GDPh{{` | – | 2/13 | |
| `H@EIZm}` | 18 | n | n | 4 | 2 | 1 | 6/3/4/S/6 | τ2 2211111 | no | 1 (3) | `GCrmt[`, nm:`GCDH^{` | – | 2/8 | |
| `H@EJa]\|` | 17 | n | n | 4 | 2 | 1 | 6/3/4/S/6 | τ2 2211111 | no | 1 (3) | nm:`GCDH^{`, nm:`GDPh{{` | – | 2/12 | |
| `H@MQW~^` | 19 | n | n | 4 | 3 | 2 | 6/3/4/S/**7** | τ2 2211111 | yes (**non**-mnTU) | 0 | `G?qe\|{` | – | 2/2 | |
| **`H@Mi}^~`** | 23 | n | n | 5 | 2 | 2 | 4/5/6/S/4 | – (9) | **no** | 1 (3) | – | – | 0/0 | **G?qax{** |
| `H@h]^vv` | 23 | n | n | 4 | 0 | 2 | 3/**6/8/nonS**/3 | – (9) | yes (mnTU, C3) | 0 | – | – | 0/4 | |
| `HAGX\|Z^` | 19 | n | n | 4 | 2 | 1 | 6/3/4/S/7 | τ2 2211111 | yes (non-mnTU) | 0 | nm:`G?Mr}{`, `G?qe\|{` | – | 2/5 | |
| `HAJe\|~z` | 23 | n | n | 4 | 0 | 2 | 3/**6/8/nonS**/3 | – (9) | yes (mnTU, C3) | 0 | – | – | 0/6 | |
| **`HBfHz^~`** | 24 | n | n | 5 | 1 | 1 | 4/5/6/S/4 | – (9) | **no** | 1 (3) | – | – | 0/0 | **G?otQ{** |
| `HCOcy{~` (= H{OffRc) | 18 | **Y** | n | 4 | 3 | 6 | 6/3/4/S/6 | τ2 3111111 | yes (mnTU) | 0 | nm:`G@MY~[`, nm:`GCdXz[` | – | 6/9 | |
| `HCXHg}~` | 19 | n | n | 4 | 2 | 1 | 6/3/4/S/7 | τ2 2211111 | yes (non-mnTU) | 0 | nm:`G?Mr}{`, `G?qe\|{` | – | 2/4 | |
| **`HHbIx~~`** | 23 | n | n | 5 | 1 | 1 | 4/5/6/S/4 | – (9) | **no** | 1 (3) | – | – | 0/0 | **G?qm`{** |
| ``H`EbY~~`` | 22 | n | n | 4 | 0 | 1 | 4/5/6/S/4 | – (9) | yes (mnTU) | 0 | – | – | 0/0 | GCpe^g |
| ``H`GRY~~`` | 21 | n | n | 4 | 1 | 2 | 4/5/6/S/4 | – (9) | yes (mnTU) | 0 | – | – | 0/2 | GCpe^w |
| `HoDPr^~` | 21 | n | n | 4 | 0 | 1 | 4/5/6/S/4 | – (9) | yes (mnTU) | 0 | – | – | 0/2 | GCZNNo |

### Tallies [COMPUTED]

* **Chordal:** 3. **Split graphs:** 0. **ω:** 4 for 23 graphs, 5 for 4 graphs.
* **Simplicial vertices:** 0 to 3. Four graphs have none: `H@h]^vv`, `HAJe|~z`, ``H`EbY~~`` and `HoDPr^~`.
* **Bad faces:**
  - Every graph has exactly 1 bad face, with maximal minors {1, 2}.
  - 18 bad faces are 3-simplices of rank 6, all of type τ2. Of these, 7 have multiplicities 3111111 and 11 have 2211111.
  - 7 are 5-simplices of rank 4.
  - 2 are 6-dimensional non-simplex faces of rank 3. Their face matrix is [C3 | six unit columns], with two private vertices per clique.
* **Unit-vector extension [A | I], |det A| = 2:** 19 graphs.
  - A is mnTU for 16 of them. A is not mnTU for 3 (`H@MQW~^`, `HAGX|Z^`, `HCXHg}~`).
* **The other 8 have min|W| = 1, with W of weight 3.** No graph needs |W| ≥ 2.
* **Strict CGR unfolding of a smaller obstruction:** 6 graphs, all unfoldings of F@d^w.
* **Split-Lemma split of a smaller non-box-perfect graph:** 18 graphs. Most sources are non-minimal 8-vertex graphs; GCrmt[ and G?qe|{ also occur as sources.
* **(co‑H)⁺ of an 8-vertex minimal H:** 8 graphs.

## 2. Task 2: the structure conjecture on all 38 obstructions with ≤ 9 vertices

**Conjecture as given.** Every minimal obstruction either
* has a bad face [A | unit columns] with |det A| ≥ 2, or
* is a split or an unfolding of a smaller non-box-perfect graph.

**Interpretation used.**
* "Split": all reverse splits (x, y non-adjacent; N(v) ⊇ N(x) ∪ N(y) arbitrary) from a perfect non-box-perfect H. This is reported both with and without the Split-Lemma face condition.
* "Unfolding": CGR's, with X ∪ Y = N(v) and no edges between X∖Y and Y∖X. Strict and relaxed (no edge condition) versions were both checked.

**Results [COMPUTED].**
* **≤ 8 vertices: all 11 satisfy it.**
  - Unit extension (|det A| = 2): 3-sun, F@d^w, G?qax{, G?otQ{, G?qe|{, G?qm`{, GCrmt[ (A not mnTU) and GCrr}{.
  - Lemma splits: GCpe^g, GCpe^w and GCZNNo. These are 2-step splits through non-minimal 7-vertex graphs, as in the special report.
* **9 vertices: 24 of the 27 satisfy it.**
* **The exceptions are exactly `H@Mi}^~`, `HBfHz^~` and `HHbIx~~`.**
  - Their unique bad face is a 5-simplex. The face-defining matrix is 4 × 9 with only 4 tight cliques, so the row basis is forced.
  - Every |det A| = 2 block leaves 4 unit columns plus one weight-3 column. The search over all 126 column sets was exhaustive.
  - They have **no** reverse split from any perfect non-box-perfect 8-vertex graph, with or without the lemma condition (0/0).
  - They have **no** reverse unfolding from a non-box-perfect 7-vertex graph, strict or relaxed.
* **All 3 exceptions are (co‑H)⁺ for a minimal 8-vertex H:** H = G?qax{, G?otQ{ and G?qm`{ respectively.
  - These are precisely the three CGR unfoldings of the 3-sun.
* Example, `H@Mi}^~` (vertex 8 universal):
  - Tight cliques: {0,5,7,8}, {1,6,7,8}, {2,3,4,8}, {4,5,6,7,8}.
  - Face matrix: [A on cols 4,5,6,8 (det 2) | units 0, 1, 2, 3 | w = col 7 = e₁ + e₂ + e₄].
  - Its "unit-extension twin" `H@?|Y~~` = (co‑G?qe|{)⁺ has the same A, with a 4th unit column in place of w.

**Amended conjecture [CONJ]** (holds for all 38 on ≤ 9 vertices, and for the 7 known larger ones: the five k = 3 zigzag realisations, Z_4 and Z'_4). Every minimal obstruction is one of:
1. a unit-vector extension: some bad face [A | I], |det A| = 2;
2. a Split-Lemma split or a CGR unfolding of a smaller non-box-perfect graph;
3. (co‑H)⁺ for a smaller minimal obstruction H.

Operation 3 provably creates obstructions (Theorem 3.4).

## 3. Task 3: common invariants, theorems and conjectures

### Notation (the dual "class matrix")

* Let F be a face of a 0/1 polytope, d = dim F, and S₀, …, S_d affinely independent vertices of F.
* Define the d × n 0/1 matrix C by C_{iv} = S_i(v) XOR S₀(v).

**Lemma 3.1 [PROVED].** F has an equimodular face-defining matrix iff C is equimodular. The nonzero maximal minors of a face-defining matrix and of C are proportional as sets.

*Proof.*
* The rows of D = (S_i − S₀) span the direction space L of aff F. D equals C with the columns v having S₀(v) = 1 negated.
* A face-defining matrix has row space L^⊥.
* Write a full-row-rank matrix as B[I | N] with B nonsingular. Then [I | N] is equimodular iff N is TU, iff [−Nᵀ | I] is equimodular. The latter spans the orthogonal complement.
* The maximal minors of [I | N] and [−Nᵀ | I] agree up to sign (they are the minors of N). ∎

**Theorem 3.2 [PROVED].** (Holds for every 0/1 polytope and, in (c), every graph G.)

(a) Every face of dimension ≤ 2 is equimodular. Hence every bad face has dimension ≥ 3.
* Reason: 1 × 1 and 2 × 2 0/1 matrices have det ∈ {0, ±1}.

(b) A 3-dimensional face is bad iff, relative to some (equivalently, any) 4 affinely independent vertices, C contains all three columns 110, 101, 011 and at least one further nonzero column.
* Then its maximal minors are exactly {1, 2}.
* Reason: a 3 × 3 0/1 matrix has |det| ≤ 2, with equality iff its columns are {110, 101, 011}.
* Any of 100, 010, 001, 111 together with two of those gives det ±1.
* If only these three classes occur, every nonzero minor is ±2.
* This re-proves the "Fano lemma" of the special report without the computer check.

(c) **If F is a bad 3-simplex of STAB(G), at least 3 of the 4 singleton classes occur.** So F has type τ1 or τ2 (types with 1 or 2 singletons are impossible).
* *Setup.* Suppose singletons {i} and {j} are both missing. Then S_i ∖ S_j consists of the vertices with membership {i,k} or {i,l}, and S_j ∖ S_i of those with membership {j,k} or {j,l}.
* *No edges between the two halves.* {i,k} and {j,k} are both inside S_k, so they are non-adjacent. Likewise {i,l} and {j,l}.
* So G[S_i △ S_j] has no edge between P₁ = class (ik|jl) and P₂ = class (il|jk). Both are nonempty, because a bad face contains all three pair classes.
* *New vertices.* Swapping P₁ gives stable sets S_i' = S_i △ P₁ and S_j' = S_j △ P₁. They satisfy S_i' + S_j' = S_i + S_j, so they lie on F (F is a face). They are different from S_i and S_j.
* *Contradiction.* In a simplex they would have to be {S_k, S_l}. That gives S_i + S_j = S_k + S_l, an affine dependence. ∎

**Theorem 3.3 [PROVED].** Let G be a connected minimal obstruction with n ≥ 2 and F a bad face. Then no coordinate is constant on F. Equivalently, all columns of C are nonzero.
* x_v ≡ 0 on F is impossible, because it would give a bad face of STAB(G − v). This is the argument in `special_fastbp.py`.
* If x_v ≡ 1 on F, then x_u ≡ 0 on F for every u ∈ N(v), and N(v) ≠ ∅. Contradiction.

**Theorem 3.4 [PROVED]: face duality.**
* *Statement.* Let H be perfect on n vertices, and let F be a face of STAB(H) with stable-set vertices S₀, …, S_d (affinely independent, spanning aff F) and tight-clique rank r = n − d.
* Let G = (co‑H)⁺, with universal vertex u. Then F* = {x ∈ STAB(G) : x(S_i + u) = 1 for all i} is a face of dimension r and rank d + 1.
* F* is bad if F is bad. Hence H not box-perfect ⇒ (co‑H)⁺ not box-perfect, and G is perfect.
* *Proof, dimension.* Each S_i + u is a clique of G. The rows [S_i | 1] are linearly independent.
* The points [K | 0], for r linearly independent tight cliques K of F, together with [0 | 1], are r + 1 affinely independent stable sets of G on F*. So dim F* = r and the row space is exactly span{[S_i | 1]}.
* *Proof, badness.* Subtract the row [S₀ | 1] from the other rows. The maximal minors that use column u are then ± the maximal minors of D. So they take two different absolute values when F is bad. ∎
* *Minimality corollary [COND].* If H is minimal and co‑H is box-perfect, then (co‑H)⁺ is minimal. This uses the weak box-perfect graph theorem cited in `special_graphs_REPORT.md`: G⁺ box-perfect ⇔ G and co‑G box-perfect.
* *Converse.* Every minimal obstruction with a universal vertex u equals (co‑H)⁺ with H = co‑(G − u) minimal [COND, same theorem].
* *Data [COMPUTED].* At n = 9 these are exactly the 8 graphs marked in §1: 8 of the 9 eight-vertex obstructions have a box-perfect complement; GCrmt[ does not. At n = 7 the only one is F@d^w = (net)⁺.
* *Observed rank/dim pattern.* The data match (rank, dim) ↦ (dim + 1, rank) exactly. For example, GCrr}{ is 3/5 and its partner H?DPS~~ is 6/3.

**New 10-vertex obstructions [COMPUTED; non-box-perfection PROVED].** Script: `cens9_plus10.py`.
* Of the 27 nine-vertex obstructions, 5 have a box-perfect complement: `H@MQW~^`, `H@h]^vv`, `HAGX|Z^`, `HAJe|~z` and `HCXHg}~`.
* The corresponding minimal 10-vertex obstructions are **`I?GVb\^~w`, `ICOpOkN~w`, `I@@cY|z~w`, `ICCWYSf~w`, `I@@a[|z~w`**.
* Minimality was checked directly, not only via the [COND] corollary:
  - every G − v with v ≠ u is a connected 9-vertex graph that is a census candidate and is not flagged, hence box-perfect;
  - G − u = co‑H is box-perfect.
* Each has a unique bad face with minors {1, 2} and min|W| = 0.

### Invariants of all known minimal obstructions [COMPUTED]

The data set is the 38 graphs on ≤ 9 vertices, the 7 larger known ones and the 5 new 10-vertex graphs.

1. **Exactly one bad face.**
2. **Its maximal minors are {1, 2}.**
3. **Face-matrix shape.** The tight-clique matrix has a row basis [A | U | W] with |det A| = 2, U unit columns, [A | U] already non-equimodular, and **|W| ≤ 1**.
   - |W| = 1 occurs only with weight 2k − 1 in the zigzag family. It is weight 3 for all |W| = 1 cases on ≤ 9 vertices.
4. **Every 3-dimensional bad face is a simplex**, of type τ1 or τ2 by Theorem 3.2(c). On 9 vertices only τ2 occurs.
5. **Dimension.**
   - Bad-face dimensions are 3, 5 and 6 only.
   - Non-simplex bad faces occur only for the rank-3 "C3-core" faces [C3 | units] of `H@h]^vv` and `HAJe|~z`, and of the 10-vertex graphs obtained by duality from rank-3 faces.
   - The number of tight cliques exceeds the rank only for GCrmt[, H@MQW~^, HAGX|Z^ and HCXHg}~.
6. **Simplicial vertices and splitness.** The only split graphs among the 38 are the 3-sun and F@d^w; none on 8–9 vertices is split. #simplicial ≤ 3.

**Strongest conjecture consistent with the data [CONJ].** For every minimally non-box-perfect graph G:
* (i) STAB(G) has a **unique** non-equimodular face F;
* (ii) the nonzero maximal minors of F's face-defining matrices are exactly {1, 2};
* (iii) F's tight-clique matrix is [A | U | W] with |det A| = 2, U unit columns, |W| ≤ 1 and [A | U] non-equimodular;
* (iv) G arises by operation 1, 2 or 3 of §2.

What is proved:
* (ii) holds whenever dim F = 3 (Theorem 3.2b).
* Bad faces have dim ≥ 3; 3-dimensional bad simplices have type τ1 or τ2.
* Operation 3 preserves non-box-perfection.
* (i), (iii) and (iv) in general remain open.

## Files

**Code** (`/home/user/research/code/`): `cens9_lib.py`, `cens9_levels.py`, `cens9_run.py`, `cens9_analyze.py`, `cens9_crosscheck.py`, `cens9_bigcheck.py`, `cens9_complement.py`, `cens9_plus10.py`.

**Data** (`/home/user/research/data/`):
* `cens9_minimal9.txt` (the 27 graphs)
* `cens9_candidates.txt`, `cens9_bp8.txt`
* `cens9_flagged_{0,1}.txt`, `cens9_run_{0,1}.log`
* `cens9_analysis_{le8,9}.jsonl`
* `cens9_bigcheck_out.txt`
* `cens9_crosscheck_flagged_out.txt`, `cens9_crosscheck_sample_out.txt`
