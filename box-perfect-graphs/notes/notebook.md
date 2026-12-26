> Historical working notes. Relative paths in the text start at the project root. See the [current preprints](../README.md) and [numbering guide](../audit/second-round.md).

# Research notebook — minimally non-TU matrices, unit vectors, and faces of stable set polytopes of perfect graphs

Started 2026-12-18. This AI-assisted log uses the labels
**[PROVED]** (complete proof given here), **[COMPUTED]** (exhaustive / exact computation,
finite range only), **[CONJECTURE]**, or **[CITED]** (taken from the literature, with
the caveat in §0 about what I could and could not read).

---------------------------------------------------------------------------------------

## 0. Sources and access limitations (read this first)

* **The proposal itself** ("PhD title: Box-perfect graphs", advisor Denis Cornaz,
  LAMSADE, Paris Dauphine-PSL; file `sujet_these_box-perfect_VO2026_Denis.pdf`, supplied
  by the user on 2026-12-18) was read in full. Relevant facts:
  - Box-perfect = "the clique inequalities form a box-totally dual integral system".
  - Question 1 is verbatim as quoted. It is introduced as "a first step" towards the
    objective "build infinite families of box-perfect and non box-perfect graphs ... a
    lead towards a suitable conjecture of forbidden structures". The planning item for
    Jan–Mar 2027 reads "Via the study of Question 1, provide new families of non
    box-perfect graphs."
  - ⇒ The intended use is exactly Prop. 2.7: an extension with r ≥ 1 gives a
    non-equimodular face, hence a perfect, non-box-perfect graph. So r⁺ is the intended
    quantity, unit vectors are **columns** (confirmed), and the relevant output is
    *families of (ideally minimal) non-box-perfect graphs*.
  - References listed: Cameron 1982 (thesis), Cameron 1989 (Discrete Math. 74(1):15–27,
    "A min-max relation for the partial q-colourings of a graph. Part II: Box
    perfection"), Chervet–Grappe "The essence of a box-totally dual integral polytope"
    (in preparation), Chervet–Grappe 2024 (weak box-perfect graph theorem),
    Chervet–Grappe–Robert 2021, Ding–Zang–Zhao 2018.
  - Questions 2–4 of the proposal (bad even pairs, operations preserving box-perfection,
    recognition) are out of scope here.
* `arxiv.org`, `ar5iv` and `lamsade.dauphine.fr` are unreachable from the sandbox, so
  statements attributed to the papers are either provable facts or come from
  abstracts/snippets (marked).

## 1. Formalisation of the question

Quoted question: *"Given a minimally non-totally unimodular matrix, what is the minimum
number of unit vectors to be added as new columns to obtain a matrix describing a face of
the stable set polytope of some perfect graph?"*

### 1.1 Minimally non-TU (mnTU)
An integer matrix is mnTU if it is not TU but every proper submatrix is TU.
* mnTU ⇒ square (a non-TU square submatrix must be the whole matrix). [PROVED, trivial]
* If m ≥ 2 all entries are in {0,±1} (each entry is a proper 1×1 submatrix). The 1×1
  matrices [a], |a| ≥ 2, are mnTU; they can never be part of a clique matrix (entries are
  0/1), so they are outside the scope of the question. [PROVED, trivial]
* **Scope decision.** A face of STAB(G) is cut out by clique inequalities x(Q) ≤ 1 and
  x_v ≥ 0, whose coefficient matrix is 0/1. Hence the question only makes sense for
  **0/1** mnTU matrices. Row/column negation preserves mnTU-ness but not 0/1-ness. A signed
  mnTU matrix whose sign pattern cannot be scaled to 0/1 has no admissible extension, for
  example the 4-cycle matrix with one entry −1 (det ±2, mnTU, but its unsigned version has
  det 0). By convention r = ∞ for these. Row and column *permutations* change nothing
  (relabel cliques and vertices).
* 0/1 mnTU matrices have m ≥ 3 (2×2 0/1 matrices have det ∈ {0,±1}). m = 3: only C₃.

### 1.2 "Adding unit vectors as columns"
Appending e_i ∈ ℝ^m as a new column = adding a new vertex t_i that lies only in the
clique of row i. For a set R ⊆ [m] write M_R = [A | I_R] (columns e_i, i ∈ R), r = |R|.
Multisets (repeated e_i) never help (Lemma 2.4), so r(A) is a minimum over subsets R.

### 1.3 "A matrix describing a face of STAB(G)"
**Interpretation I (main).** M ∈ {0,1}^{m×N} *describes a face of STAB(G)* if
V(G) = columns of M, every row of M is the incidence vector of a clique of G, M has full
row rank, and the face F := STAB(G) ∩ {x : Mx = 1} satisfies aff(F) = {x : Mx = 1},
i.e. dim F = N − m. (F is automatically a face: it is the intersection of the faces of
the valid inequalities x(Q_i) ≤ 1.) Equivalently M is a *face-defining matrix* of F in
the sense of Chervet–Grappe–Robert.
* **I-free**: G may be any perfect graph with these properties → r(A).
* **I-strict**: G must be the column-intersection ("conflict") graph G(M) → r_strict(A).
* **I⁺**: require r ≥ 1 → r⁺(A). This is the variant relevant to box-perfection, since
  r = 0 gives a 0-dimensional face, whose defining matrix is trivially equimodular
  (Prop. 2.7).
* **Interpretation II (stronger):** one could additionally require the rows of M to be
  *exactly* the maximal cliques of G that are tight on F. The constructions below are
  checked against this as well (§6.3).
Extra vertices of G outside the columns of M are pointless: they would be fixed at 0 on F
and add unit *rows* to the face system. I do not use them.

**Formal target.**
r(A) = min{ |R| : ∃ perfect G such that [A | I_R] describes a face of STAB(G) }.

## 2. Basic lemmas

**Lemma 2.1 (Camion/Padberg type) [PROVED].** Let A ∈ {0,±1}^{m×m}, m ≥ 2, be mnTU. Then
|det A| = 2 and every entry of A⁻¹ is ±½. If A is 0/1, every row and column has even
weight.
*Proof.* (det) Induction on m. m = 2: entries are nonzero (else det ∈ {0,±1}), so
det ∈ {0,±2}, hence ±2. For m ≥ 3 pivot on an entry a = ±1. The Schur complement S has
entries ±det of 2×2 submatrices (proper, so in {0,±1}). Every square submatrix of S has
det = ±det of a square submatrix of A containing the pivot. So S is mnTU of order m−1
with det S = ±det A, and induction applies. (Cofactors) Let B = A minus row i. B is TU
with rank m−1. Let c be column i of adj(A); its entries are dets of proper submatrices,
so c ∈ {0,±1}^m, and Ac = det(A)e_i = ±2e_i. Suppose c_l = 0. Then A minus column l (TU,
full column rank m−1) has the unique solution y = ±c/2 of A_{−l} y = e_i. A TU matrix of
full column rank with an integral right-hand side in its column space has an integral
solution (solve on a nonsingular (m−1)×(m−1) row-submatrix, whose inverse is integral).
Contradiction, so c ∈ {±1}^m and A⁻¹ = adj(A)/det A has all entries ±½. (Parity) Write
N = 2A⁻¹ ∈ {±1}^{m×m}. Then AN = 2I gives Σ_j a_ij N_jk ≡ Σ_j a_ij ≡ 0 (mod 2) for every
row i, and NA = 2I gives the same for columns. ∎
(Computationally confirmed for all 0/1 mnTU with m ≤ 8; unfiltered enumeration for
m ≤ 5 confirms evenness, §6.)

**Lemma 2.2 (Helly for TU) [PROVED].** If B is a TU 0/1 matrix and a set Q of its columns
pairwise share a row, then all columns of Q share a common row.
*Proof.* Take a minimal counterexample Q' ⊆ Q; |Q'| = t ≥ 3. For q ∈ Q', the set Q'∖q has
a common row i_q, and q ∉ i_q. The rows i_q are distinct, and B[{i_q}, Q'] = J − I has
|det| = t − 1 ≥ 2. Contradiction. ∎

**Lemma 2.3 [PROVED].** Let A be 0/1 mnTU with m ≥ 4 and G(A) its column-intersection
graph. Then (a) if G(A) is complete, A has an all-ones row; (b) ω(G(A)) = w_max(A), the
largest row weight; (c) every proper induced subgraph of G(A) is perfect. So G(A) is
either perfect, or it is itself an odd hole or odd antihole on all m columns. In the odd
hole case A is the odd-cycle matrix C_m.
*Proof.* (a) For each column q, A minus q is TU, so by 2.2 the other columns share a row
i_q. If some i_q contains q, that row is all-ones. Otherwise the m rows i_q form J − I,
so A = J − I up to permutation and |det| = m − 1 = 2, i.e. m = 3. (b) A clique Q ≠ all
columns lies in a TU column-submatrix, so 2.2 puts it inside one row. If Q = all columns,
(a) gives an all-ones row. (c) For Q ⊊ columns, {x ≥ 0 : A_Q x ≤ 1} is integral
(TU, Hoffman–Kruskal). Its integer points are the stable sets of G(A)[Q]. By (b)/2.2 every
maximal clique of G(A)[Q] is contained in a row, so this polytope equals QSTAB(G(A)[Q]).
Hence STAB = QSTAB and G(A)[Q] is perfect (Chvátal 1975 + Lovász 1972). So an imperfect
G(A) is minimally imperfect, which by the SPGT means an odd hole or odd antihole. If it is
an odd hole, every row is a clique of size ≤ 2, so all rows have weight 2. A square 0/1
matrix with weight-2 rows, even column weights and |det| = 2 is the incidence matrix of a
connected unicyclic graph with all degrees even, i.e. an odd cycle. ∎
(Open point: can G(A) be an odd antihole C̄_m, m ≥ 7? Not for m ≤ 8 [COMPUTED]. The
upper-bound constructions below do not need to know.)

**Lemma 2.4 (reduction) [PROVED].** Let A be 0/1 nonsingular, R ⊆ [m], and for
s ∈ {0,1}^R put x_s := A⁻¹(1 − I_R s). For a graph H on the columns, let
  V_R(H) := { s : x_s ∈ {0,1}^m and supp(x_s) is stable in H }.
Then ∃ perfect G with [A|I_R] describing a face ⇔ ∃ perfect H ⊇ G(A) with V_R(H)
affinely spanning ℝ^R. Repeated unit columns never help.
*Proof.* On {M x = 1} the map (x_C, x_T) ↦ x_T is an affine bijection onto ℝ^R with
inverse s ↦ (x_s, s). So dim F = dim aff{ s : (x_s, s) is a stable set of G }, and the
target is N − m = r. (⇐) Let G = H plus vertices t_i (i ∈ R) with N(t_i) = supp(row i).
Each t_i is simplicial (its neighbourhood is a clique of H ⊇ G(A)). Simplicial vertices
lie in no odd hole or antihole, so G is perfect. A set supp(x_s) ∪ {t_i : s_i = 1} is
stable in G iff supp(x_s) is stable in H, because s_i = 1 forces (Ax_s)_i = 0. (⇒) Take
H = G[C]: it is perfect, contains G(A) (rows are cliques), and the point set only grows.
(Multisets) With multiplicities k_i, projecting the face onto the set-version loses at
most Σ(k_i − 1) dimensions, so spanning the multiset version forces spanning the set
version. ∎

Note x_s ∈ {0,1}^m with Ax_s = 1 − s ≤ 1 means supp(x_s) is a **packing** (pairwise
disjoint column supports). So if G(A) is perfect, H = G(A) is optimal and
  r(A) = r_strict(A) = ρ(A) := min{|R| : {χ_{U(P)} : P packing, U(P) ⊆ R} spans ℝ^R affinely},
where U(P) = rows not covered by P ("uncovered-set family").

**Lemma 2.5 (parity) [PROVED].** If x_s is integral then |s| ≡ m (mod 2). (Proof:
1ᵀAx_s = Σ_j c_j x_j with all column weights c_j even, and 1ᵀAx_s = m − |s|.) The parity
class {s ∈ {0,1}^r : |s| ≡ m} spans an affine space of dimension 0, 0, 1 for r = 0, 1, 2
and all of ℝ^r for r ≥ 3. For r = 3 the class has exactly 4 points, so all 4 are needed.

**Proposition 2.6 (trivial bounds) [PROVED].**
(a) r(A) ≤ m for every 0/1 matrix of full row rank: take R = [m] and H = complete graph.
Then G is the split graph with clique = columns and independent set {t_i} with
N(t_i) = supp(row i). The face has the n+1 vertices T and {j} ∪ {t_i : a_ij = 0}.
(The 3-sun = this construction for C₃.)
(b) r(A) = 0 ⇔ A⁻¹1 ∈ {0,1}^m (an exact cover of the rows by columns). For ⇐ use the
complete split graph with independent set supp(A⁻¹1). Then m is even (2.5).
(c) r(A) ∉ {1, 2}. If m is odd, r(A) ≥ 3. If m is even and A⁻¹1 ∉ {0,1}^m then
r(A) ≥ 4 (r = 3 would need s = 000, i.e. an exact cover).

**Proposition 2.7 (link to box-perfection) [PROVED modulo CITED theorem].** If
[A|I_R] describes a face F of STAB(G) with r ≥ 1, it is not equimodular. The basis A has
|det| 2; replacing column j of A by e_i (i ∈ R) gives |det| = |cofactor| = 1 by 2.1.
Equimodularity is invariant under M ↦ TM, so *no* face-defining matrix of F is
equimodular. By Chervet–Grappe–Robert (box-TDI polyhedron ⇔ every face-defining matrix
is equimodular), STAB(G) is not box-TDI, so G is perfect but **not box-perfect**.
With r = 0 the face is a single vertex, which yields no such certificate. This is why
r⁺(A) is the meaningful quantity.

## 3. Lower bound

**Theorem 3.1 [PROVED].** If [A|I_R] (R ≠ ∅) describes a face of STAB(G), G perfect,
H = G[columns], then |R| ≥ ω(H) − 1 ≥ ω(G(A)) − 1. If some row k ∈ R has supp(row k) ⊇ Q
for a maximum clique Q of H, then |R| ≥ ω(H). Consequently, for m ≥ 4,
  r⁺(A) ≥ max(3, w_max(A) − 1),
and any R with |R| = w_max − 1 avoids every maximum-weight row.
*Proof.* Let X be the vertex set of F projected to the column coordinates. It affinely
spans L = {A⁻¹(1 − I_R s) : s ∈ ℝ^R}. On L, x_j = (A⁻¹1)_j − Σ_{i∈R} (A⁻¹)_{ji} s_i is
non-constant, since all coefficients are ±½ (Lemma 2.1, **the only place mnTU is
used**). So every column j belongs to some vertex of F. Each vertex meets a clique Q of H
in ≤ 1 element, so the projection to ℝ^Q of X contains every e_q and lies in
{0} ∪ {e_q}. Affine maps do not increase dimension, so r ≥ |Q| − 1. If k ∈ R, the
coordinate s_k is non-constant, so some vertex has t_k, misses supp(row k) ⊇ Q and
projects to 0. That gives r ≥ |Q|. Finally use 2.3(b) and 2.6(c). ∎

## 4. Upper bounds and exact values

**Theorem 4.1 [PROVED].** For every 0/1 mnTU A with m ≥ 4, r⁺(A) ≤ m − 1.
*Proof.* Let k be a heaviest row, J = supp(row k), K = [m]∖J, R = [m]∖{k}. For l ∈ K, the
set J ∪ {l} is not a clique of G(A), since it would have size w_max + 1 > ω (2.3(b)). As
J is a clique, l is disjoint from some j(l) ∈ J. Take the m packings {j} (j ∈ J) and
{l, j(l)} (l ∈ K). Each covers row k exactly once, so U ⊆ R. They are affinely
independent (differences from e_{j₀} are block-triangular). Let H = K_m minus the edges
l–j(l). Its complement is a star forest (bipartite), so H is perfect (König/Lovász).
H ⊇ G(A), and all chosen packings are stable in H. Apply Lemma 2.4. ∎

**Theorem 4.2 (all-ones row) [PROVED].** If A has an all-ones row (m even), then
r⁺(A) = m − 1, and r(A) = 0 if A has an all-ones column, r(A) = m − 1 otherwise.
(Lower bound 3.1 with w_max = m. With an all-ones row every packing has ≤ 1 column, so an
exact cover is a single all-ones column.)

**Theorem 4.3 (row of weight m−1) [PROVED].** If m ≥ 5 is odd and w_max(A) = m − 1, then
r(A) = m − 2.
*Proof.* Lower: 3.1 and r ≠ 0 (m odd). Upper: k heavy, l₀ the unique column outside
row k. N[l₀] is a clique of G(A), because N(l₀) ⊆ J and J is a clique. It is proper by
2.3(a), so by 2.2 some row d ⊇ N[l₀], and d ≠ k. Let D = {k, d} and R = [m]∖D. The
packings P_j = {j} (j ∈ J ∩ d) and {j, l₀} (j ∈ J∖d; disjoint from l₀ since j ∉ N(l₀))
exactly cover D. Their J-projections are the distinct e_j, so these m−1 points are
affinely independent in an (m−2)-dimensional space. Let H = K_m minus the star
{l₀ j : j ∈ J∖d}; it is perfect and contains G(A). ∎

**Theorem 4.4 (odd cycles) [PROVED].** r(C_m) = r⁺(C_m) = 3 for every odd m ≥ 3, while
r_strict(C_m) = ∞ for m ≥ 5.
*Proof.* Lower bound 2.6(c). Upper: vertices 1..m, edges e_i = {i, i+1},
R = {e₁, e₂, e_m}. The four packings forced by Lemma 2.5 are O' = {3,5,…,m},
E = {4,6,…,m−1}, E∪{1} and E∪{2}. All are stable in H = O' ∨ (E ⊔ K₂{1,2}) (a join, so a
cograph, hence perfect). H contains C_m. r_strict = ∞ because G(C_m) = C_m is imperfect.
∎ (Verified by brute force for m = 3,…,11.)

**Theorem 4.5 (infinite families; r unbounded) [PROVED].**
(i) F₂(n), n odd ≥ 3, m = n+1: columns 0..n, cycle on 1..n with e_i = {i,i+1}.
Rows: all-ones; {0} ∪ ({1..n}∖e_n); e₁, …, e_{n−1}. Then F₂(n) is mnTU, and
r(F₂(n)) = m − 1 for m ≥ 6.
*Proof of mnTU.* Pivoting on (all-ones row, column 0) gives Schur complement C_n with one
row negated, which is mnTU. Square submatrices containing that row and column correspond
to proper submatrices of it (or to itself, giving |det A| = 2). Submatrices without
column 0 are interval matrices (order 1..n), hence TU. Submatrices with column 0 but
without the all-ones row: column 0 has at most one 1 there; expand and get an interval
matrix. No column of F₂(n) is all-ones for m ≥ 6 (column weights ≤ 4). Apply 4.2. ∎
(ii) F₃(t), t ≥ 2, m = 2t+1: a path v₁…v_{2t} plus a column u. Rows: all but v₁; all but
v_{2t}; the 2t−1 path edges. Then F₃(t) is mnTU and r(F₃(t)) = m − 2.
*Proof of mnTU.* Without u the matrix is an interval matrix. With u and exactly one heavy
row, expand along u. With u and both heavy rows, subtract one from the other (giving
−e_{v₁} + e_{v_{2t}} restricted) and expand along u. The result has ≤ 2 nonzeros per
row, with the graph of a signed even 2t-cycle. Proper submatrices are forests, so their
dets are in {0,±1}. The full cycle has det ±2 (product of the two "sides" with one sign
flipped). Apply 4.3. ∎
**Hence there is no universal upper bound on r(A): r(A) = m − 1 (m even) and r(A) = m − 2
(m odd) occur for every size.** Universal lower bound: r⁺ ≥ 3, attained by every odd
cycle. r = 0 is attained for every even m ≥ 4 (e.g. F₂(n)ᵀ, §6.4).

**Corollary 4.6.** Each extension above (r ≥ 1) is a perfect, non-box-perfect graph
(Prop. 2.7). The all-ones-row constructions are split graphs.

## 5. Conjectures

**Conjecture 1 (made after m ≤ 7; REFUTED at m = 8).** "For every 0/1 mnTU A with m ≥ 4:
r⁺(A) = max(3, w_max(A) − 1), and r(A) = 0 if A⁻¹1 ∈ {0,1}^m, else r(A) = r⁺(A)."
* Holds for all classes with m ≤ 7, and for w_max ∈ {2, m−1, m} in general (proved).
* **FALSE at m = 8** [COMPUTED, exact]. 150 of 2297 normal-form matrices, i.e. 8 of 111
  classes, violate it. All 150 were re-checked with exact sympy ranks over every R of
  every size, with G(A) perfect so r = ρ by Lemma 2.4 (`data/conj1_counterexamples_8*.txt`).
  Example A⋆ (rows; character j = column j):
  `00111111 11001111 00001111 00010111 00110011 00010001 01000010 10001000`.
  Here w_max = 6, feasible sizes = {6,7,8}, so r = 6 > 5. Violations: w_max = 6 with
  r⁺ = 6 (6 classes) and w_max = 4 with r⁺ = 5 (2 classes). In all of them, two or three
  maximum-weight rows together cover all columns.
* Heuristic explanation: two-clique projection. If heavy rows k₁, k₂ ∈ D, the projection
  of the face onto J₁ ∪ J₂ consists of points e_a (a ∈ J₁∩J₂) and e_b + e_c
  (b ∈ J₁∖J₂, c ∈ J₂∖J₁, disjoint columns). Its affine dimension is
  |J₁∪J₂| − 1 − c(B), where B is the realized pair graph. If a heavy row is in R, then
  r ≥ w (Thm 3.1). For A⋆, |J₁ ∪ J₂| = 8 and c(B) = 1 give 6. Turning this into a general
  formula needs control of c(B): only c(B) ≤ min(|J₁∖J₂|, |J₂∖J₁|) is automatic, which
  gives nothing new.

**Surviving observations (m ≤ 8, recorded as questions):** (i) w_max − 1 ≤ r⁺ ≤ w_max + 1;
(ii) the feasible sizes ≥ 1 form the interval [r⁺, m] (old "Conjecture 2", holds for all
m ≤ 8); (iii) r = 4 never occurs; (iv) for odd m ≤ 7, r⁺ = max(3, w_max − 1). The partial
m = 9 sample (132 matrices, all with w_max = 8, already covered by Thm 4.3) is
uninformative.

Failed approach (recorded): the "d_l rule" (D = {k} ∪ {a row ⊇ N[l] ∩ (J∪{l}) : l ∈ K})
generalises 4.3 but fails on 8/40 doubly-lexical 6×6 matrices with w = 4. In those the
optimal D uses a row containing two columns of K.

## 6. Computations (code in `code/`, data in `data/`)

* `enum_dlex.c`: enumerates 0/1 mnTU m×m matrices with rows strictly decreasing and
  columns non-decreasing (doubly lexical ordering, Lubiw 1987). Rows are restricted to
  even weight (Lemma 2.1). Partial TU is checked incrementally and the full definition is
  re-checked at the end. Validated against the row-only enumerator (`enum_mntu.c`, m ≤ 6)
  and the unfiltered enumerator (m ≤ 5): identical class sets.
* Classes up to row/col permutation: m = 3: 1, 4: 1, 5: 2, 6: 6, 7: 21 (canonical forms by
  brute force). Doubly-lexical representatives: 1, 1, 4, 40, 263, 2297 (m = 3..8).
* `solver.py`: exact r(A) under I-free (affine bases of V_R + SAT perfect-sandwich
  encoding: forbidden induced odd holes/antiholes) and I-strict.
* Every optimum is re-verified end-to-end (`mntu.verify_face`). The program builds the
  actual graph G, enumerates *all* its stable sets, computes the exact affine dimension of
  the face (sympy) and checks perfection by SPGT brute force. The SPGT routine was
  cross-checked against a χ = ω check on every induced subgraph.

### 6.1 Results (r = r_free; m ≤ 7 classes)
| m | classes | r values | r_strict = ∞ |
|---|---|---|---|
| 3 | 1 | 3 | – |
| 4 | 1 | 0 (r⁺ = 3) | – |
| 5 | 2 | 3, 3 | C₅ |
| 6 | 6 | 0 ×5, 5 ×1 | – |
| 7 | 21 | 3 ×10, 5 ×11 | C₇ |
All satisfy Conjecture 1 and 2. All optimal extensions with r ≥ 1 are non-equimodular.
### 6.2 m = 8 (2297 normal forms, 111 classes; `data/check_8.txt`)
Class values of r: 0 ×57, 5 ×42, 6 ×4, 7 ×8. Breakdown (wmax, r=0?, r⁺ : classes):
(4,yes,3):28 (4,yes,5):1 (4,no,5):1 (6,no,5):41 (6,yes,5):25 (6,no,6):4 (6,yes,6):2
(8,no,7):8 (8,yes,7):1. Every optimum was verified end-to-end and is non-equimodular. The
feasible-size interval holds throughout. Conjecture 1 is violated by 8 classes (see §5).
### 6.3 Interpretation II
The heavy-row construction (Thm 4.1) satisfies II (tight maximal cliques = rows, rows
maximal) for every matrix with m ≤ 7, and so do F₂(5), F₂(7), F₃(3), F₃(4). The first
odd-cycle construction fails II for m ≥ 7. The second one (H = C_m + chord {0,2},
R = 3 consecutive edges) satisfies II; this is proved in Thm 4.4 of the paper and checked
for m = 5…13.
### 6.4 Transposition: r is NOT invariant under A ↦ Aᵀ (also mnTU): r(F₂(5)) = 5,
r(F₂(5)ᵀ) = 0; r(F₂(7)) = 7, r(F₂(7)ᵀ) = 0; r(F₃(3)) = 5, r(F₃(3)ᵀ) = 3.

## 7. Log of later results
* Explicit non-box-perfection certificates, independent of CGR (`box_cert_*.py`):
  fractional vertices of k·STAB(G) ∩ {x_T fixed} with k, box integral. 3-sun: k = 2,
  x = (½,½,½,1,1,1). F₂(3): k = 2. F₂(5), F₃(3): k = 3, x_C = ½·1. F₂(7): k = 4. General
  pattern: x_C = ½1, k = w_max/2, x_{t_i} = k − w_i/2, valid when all exactly covered
  rows have maximum weight and ω(H) ≤ w_max. Random-objective LP search with k = 2 found
  nothing for F₂(5); that was a weak search, not evidence.
* Infinite families F₂(n) (r = m−1) and F₃(t) (r = m−2): proved mnTU (paper, Theorem "Infinite families"),
  checked numerically up to m = 10.
* m = 8 computation refutes Conjecture 1 (§5). Lesson: the m ≤ 7 pattern was an artefact
  of small size; heavy rows interact once two heavy rows can cover all columns.
* Access: arXiv / LAMSADE unreachable; literature status is from search snippets only.
  No paper found (as of 2026-12-18 searches) that states r(A) or the bounds above.

## 8. Minimal non-box-perfect graphs from the extensions (the proposal's actual goal)
Tool: `code/boxperfect.py`. It decides box-perfection exactly for small perfect G via the
CGR criterion (every face of STAB(G) has an equimodular face-defining matrix). It
enumerates the whole face lattice by closure of tight-constraint sets and checks a row
basis of each tight system. Validation: the 3-sun is minimally non-box-perfect (bad face
[C₃|I₃]); the complement of the 3-sun plus a dominating vertex is non-box-perfect
(literature example); P₄, C₆, K₄ and the complement of the 3-sun are box-perfect.
Caveat: the CGR criterion is used as cited.

Results (`code/minimality.py`, `code/minimality_cycles.py`):
| source | construction | n | result |
|---|---|---|---|
| C₅ | Thm 4.4 cograph H (graph6 GxvBCO) | 8 | minimally non-box-perfect |
| C₅, C₇ | Σ_m = C_m + chord {0,2} + ears on {0,1},{1,2},{2,3} (GxfB@_, IxCKM@_K?) | 8, 10 | minimally non-box-perfect |
| F₂(3) | split, Thm 4.2 (F~h`_) | 7 | minimally non-box-perfect; ≅ co-3-sun + dominating vertex (known) |
| F₂(5) | split, Thm 4.2 (J~~|r?oE?W?) | 11 | minimally non-box-perfect |
| F₃(2) | Thm 4.3 (Gz~B@_) | 8 | minimally non-box-perfect |
| F₃(3) | Thm 4.3 (K~|~}@_K?o@_) | 12 | minimally non-box-perfect (820 s) |
| C₉ (Σ₉) | (KxCGGE@oB?E?) | 12 | minimally non-box-perfect (all 12 deletions box-perfect, `data/minimality_sigma9.txt`) |

Observations: two non-isomorphic minimal obstructions come from the same matrix C₅.
Σ_m (m ≥ 7) is not chordal, hence not split. **Conjecture 3:** Σ_m (all odd m ≥ 5) and
the F₂/F₃ extension graphs are minimally non-box-perfect. Non-box-perfection is proved
for all of them; minimality is only computed.

## 9. Literature read in full (2026-12-18, second pass)
Access: arXiv PDFs via the official arXiv bulk-data mirror on Google Cloud Storage
(`storage.googleapis.com/arxiv-dataset/...`). The weak box-perfect graph theorem PDF came
from Grappe's LAMSADE page, after the user approved adding `www.lamsade.dauphine.fr`,
`lamsade.dauphine.fr` and `hal.science` to the environment. Texts are in `papers/txt/`.

**Ding–Zang–Zhao, On box-perfect graphs (arXiv:1608.04572v2; JCTB 128 (2018)).**
* Q = bipartite graphs whose biadjacency matrix is mnTU. 𝓡: take (U,V,E′) ∈ Q and add
  edges in V making each N(u) a clique; if some u has N(u) = V, delete it (§2). **In our
  language, 𝓡 = extensions [A | I_R] with R = [m]** (or [m]∖{k} for an all-ones row k).
  Lemma 2.2: no member of 𝓡 is box-perfect.
* Thm 2.3: a split graph is box-perfect ⇔ it has no induced member of S ⇔ it is totally
  unimodular. Thm 2.4: S = the minimally non-box-perfect split graphs. ⇒ Our F₂(n)
  extension graphs (split, all-ones row) lie in S, so their minimality is **known**.
  Correction: my earlier "open problem" about split graphs with TU biadjacency is resolved.
  The relevant matrix is the whole clique matrix, which contains the all-ones row and so A.
* Fig. 2.2: the full extension of C₅ with G″ = C₅ + chord is not minimal. Deleting two
  ears gives H, which they prove minimally non-box-perfect. **H ≅ Σ₅** (checked by
  isomorphism after reading off the rendered figure). Their example is exactly the
  phenomenon of Question 1: 5 unit vectors reduced to 3 = r(C₅).
* Conjecture 1.4: perfect G is box-perfect ⇔ ESP ⇔ no induced member of 𝓡.

**Chervet–Grappe–Robert (arXiv:1804.08977v1; Math. Program. 188 (2021)).** Thm 1.4 is the
equimodular face-defining-matrix criterion I used. §6.2 restates DZZ's conjecture
(Conj 6.3), proves that unfolding a vertex preserves non-box-perfection (Lemma 6.4), and
refutes the conjecture with G_v (unfolded S₃, 8 vertices; Prop 6.5). **G_v ≅ my first C₅
extension (cograph H)**, so Question 1 reproduces their counterexample.

**Chervet–Grappe, A weak box-perfect graph theorem (JCTB 169 (2024)).** G and its
complement are both box-perfect ⇔ G⁺ (G plus a universal vertex) is box-perfect;
corollary: when a complete join is box-perfect.

**Chervet–Grappe–Vallée (arXiv:2504.05930) and Choi–Vallée (arXiv:2608.08334).** Totally
equimodular matrices; thin te-interlaces are essentially inverses of mnTU matrices; the
complement-mnTU matrices are exactly C₃ and C₅ up to complement operations. Lemma 5.8
(adding a column to an mnTU matrix) is related in spirit but different.

### New results from this pass
* **Theorem (Σ_m vs 𝓡) [PROVED].** For every odd m ≥ 5, Σ_m has no induced member of 𝓡
  and Σ_m ∉ 𝓡. Proof: localisation to the fixed 7-vertex graph W, whose clique matrix is
  TU (paper, Theorem "sigmaR"). So {Σ_m} is an infinite family of counterexamples to DZZ
  Conjecture 1.4, extending their own H = Σ₅ and CGR's single G_v.
* Remark (to confirm with the authors): as literally stated, DZZ Conj 1.4 is contradicted
  by their own H, since 𝓡 has no 8-vertex member (the unique 4×4 0/1 mnTU matrix has an
  all-ones row) and H is minimal.
* 𝓡-membership checked by exhaustive partition search (`code/in_R.py`; sanity: 3-sun ∈ 𝓡,
  full C₅ extension ∈ 𝓡). Σ₅, Σ₇, G_v, F₃(2), F₃(3) ∉ 𝓡; all minimal ⇒ all refute
  Conj 1.4.
* Census (`code/census.py`): on ≤ 7 vertices the minimal non-box-perfect graphs are
  exactly the 3-sun and S̄₃⁺; both are extension graphs. 8 vertices: see §10.
* Graffiti-style conjecturing for r⁺ (`code/conjecturing.py`): no formula fits; in the
  data r⁺ > max(3, w_max − 1) only when two heaviest rows cover all columns (necessary,
  not sufficient).
* AI-methods review: see `ai_methods.md`.

## 10. Census of minimal non-box-perfect graphs (≤ 8 vertices) [COMPUTED]
Method: networkx atlas (≤ 7 vertices) and nauty `geng -c 8` (11,117 connected graphs).
Each graph is decided exactly with `boxperfect.py`, after filtering out graphs that
contain an induced 3-sun or S̄₃⁺ (the only minimal obstructions on ≤ 7 vertices).
* ≤ 7 vertices: the 3-sun and S̄₃⁺ (co-3-sun + dominating vertex). Both are extension
  graphs.
* 8 vertices: exactly 9 minimal obstructions (`data/census_8*.txt`), none in 𝓡.
  - Unit-vector extension graphs (general face test `ext_face.py`): G?qax{ (= CGR G_v =
    our C₅ cograph extension), G?otQ{ (= Σ₅ = DZZ H = CGR's second unfolding), G?qm`{
    (unfolded S₃; a C₅ extension where one t has an extra edge), G?qe|{ (= F₃(2)
    extension), GCrr}{.
  - NOT extension graphs: GCpe^g, GCpe^w, GCZNNo, whose bad face is [A | units | one
    non-unit column], and GCrmt[, whose bad face has no full-size mnTU block.
  - Unfoldings of S₃ (`unfold.py`): exactly the first three.
* ⇒ The refinement "box-perfect ⇔ no induced unit-vector extension graph" holds on ≤ 7
  vertices and **fails on 8**. A corrected forbidden-structure conjecture needs (a)
  extensions by a few non-unit columns, (b) unfoldings, and possibly (c) a further type
  (GCrmt[). This is direct input for the proposal's plan ("End of 2027: express a
  suitable conjecture for the structures to be excluded").
* Correction to my own earlier text: an interim version of the paper said the refined
  conjecture held on ≤ 8 vertices. That was written before the census finished and has
  been fixed.

## 11. Toward a forbidden-induced-subgraph theorem: chordal graphs (session 3)
**Literature (agent sweep, `papers/sweep/REPORT.md`):** no characterization of box-perfect
chordal graphs is known (Grappe's HDR 2021; Lancini–Pisanu survey 2026). The only
"box-perfect ⇔ TU" theorem is DZZ Thm 2.3 for split graphs. DZZ Thm 8.1: claw-free perfect
graphs are box-perfect iff S₃-free. Thm 6.1: perfect complements of line graphs are
box-perfect iff {S₃, S̄₃⁺}-free. Berge [Hypergraphs §5.3], quoted in Caoduro–Neuwohner–Paat
arXiv:2411.10593 Thm 1.1: a hypergraph with edges of size ≤ 3 is unimodular iff it has no
odd cycle (as a partial subhypergraph). CNP Thm 1.4: if the edges of size ≥ 4 are pairwise
disjoint, it is unimodular iff it has no odd cycle and no tree house.

**Data [COMPUTED]:** for every connected chordal graph on ≤ 9 vertices, box-perfect ⇔ clique
matrix TU. Minimal non-TU chordal graphs: n = 6: 3-sun; 7: S̄₃⁺; 8: G?qe|{ (= F₃(2)
extension); 9: three graphs (H?bBEn~, H?`enNZ, HCOffVf). All have exactly 3 simplicial
vertices and all are non-box-perfect. The n = 10 search uses `gen_minimal_chordal.py`
(simplicial extension of TU graphs, vectorised TU test, nauty canonical dedupe; validated by
reproducing n = 9).

**Theorem A [PROVED] (paper Thm "omega3").** Chordal, ω ≤ 3: box-perfect ⇔ 3-sun-free ⇔
clique matrix TU. Proof: Berge's theorem plus a minimal-odd-cycle argument (a simplicial
vertex of G[U] together with the chordal triangle lemma shortens any odd cycle to length 3;
length 3 plus ω ≤ 3 plus chordality gives an induced 3-sun). Verified on all 2224 such graphs
on ≤ 9 vertices.

**Theorem B (refuted as first stated).** "Chordal with pairwise disjoint cliques of size
≥ 4: box-perfect ⇔ {3-sun, S̄₃⁺}-free." It holds on ≤ 9 vertices (4464 graphs) but FAILS at
10: the 5-sun (= DZZ S₅) is in the class, {3-sun, S̄₃⁺}-free, and not box-perfect. A correct
list must contain all odd suns S_{2n+1}, plus whatever the tree houses of CNP Thm 1.4 force;
to be determined from the n = 10 data.

**General chordal framework [PROVED except the Leaf Lemma].** For an mnTU submatrix A of
B_G with Steiner tree T′ in the clique tree: leaf rows have witnesses t_ℓ with
N(t_ℓ) ∩ S = N_ℓ ∩ S, pairwise non-adjacent. So G contains G(A,T′) (the intersection graph
of the column subtrees plus one simplicial vertex per leaf row). The Leaf Lemma (internal-row
exact packings span ℝ^L) is equivalent to strict feasibility of
{y > 0, A_I y = 1, A_Σ y < 1}. Verified for every mnTU submatrix of every chordal graph on
≤ 9 vertices. Conjecture W (leaf rows weight 2, internal rows weight 4) is FALSE in general
(star realisations with a Steiner centre).
⇒ **Conjecture (chordal):** box-perfect ⇔ TU ⇔ no induced G(A,T′). For split graphs this is
exactly DZZ Thm 2.3.

## 12. The four special 8-vertex obstructions (agent report: `data/special_graphs_REPORT.md`)
* Each of GCpe^g, GCpe^w, GCZNNo, GCrmt[ has exactly one non-equimodular face: a 3-simplex
  of rank 5 with maximal minors {1,2}. For GCpe^g, GCpe^w, GCZNNo its matrix is
  [C₅ | e_p | e_q | w] with w of weight 3, and one non-unit column is the minimum.
  **Correction:** GCrmt[ *is* a unit-vector extension [A | I₃], with A 5×5, |det A| = 2 but
  A not minimally non-TU. My earlier test only looked for mnTU blocks.
* **Split operation:** replace v by non-adjacent x ~ X, y ~ Y with X, Y ⊆ N(v) (unfolding
  without z). **Split Lemma [PROVED, via CGR]:** if every tight clique K ∋ v has K∖v ⊆ X or
  ⊆ Y, and some tight K₀ ∋ v has K₀∖v ⊆ X ∩ Y, the bad face survives (minors are preserved).
  GCpe^g, GCpe^w, GCZNNo are splits of the 3-sun; GCrmt[ is a split of S̄₃⁺'s dominating
  vertex. Equivalently, these are reversed even-pair contractions, which connects to Question 2
  of the proposal ("bad even pairs").
* Face-type invariant: a 3-simplex face is bad iff all 3 "pair" membership classes and at
  least one "singleton" class occur. This covers all minimal obstructions on ≤ 8 vertices
  except GCrr}{.
* Infinite families: zigzag graphs Z_k, Z′_k with face [C_{2k+1} | e | e | w]; Z₁ = 3-sun,
  Z₂ = GCpe^g, Z′₂ = GCpe^w. Non-box-perfect whenever perfect [PROVED]; minimal at k ≤ 4
  (10 and 12 vertices) [COMPUTED]. The GCrmt[ pattern gives one new minimal 9-vertex graph,
  H{OffRc.
* Synthesis for the forbidden-structure goal: minimal obstructions on ≤ 8 vertices arise from
  (a) unit-vector extensions [A | I_R] (Question 1), with A any |det| = 2 matrix, not
  necessarily mnTU, and (b) splits/unfoldings, i.e. reversed even-pair contractions
  (Question 2).

## 13. MAIN RESULT: box-perfect chordal graphs [PROVED]
**Theorem C.** A chordal graph G is box-perfect ⇔ its maximal-clique matrix B_G is TU ⇔ G
contains no induced member of 𝓜_ch (the minimal chordal graphs with non-TU B_G).
* (⇐) Cameron (DZZ Prop 1.3(2)).
* (⇒) Take an mnTU submatrix A of B_G (rows K₁..K_k). **Theorem Y** (exact covers by subtrees;
  proved by the proof agent, then checked by me line by line, `data/leaf_lemma_REPORT.md` §2):
  if no node of I is dominated (S(x) ⊊ S(y)), the exact covers of I affinely span H(I).
  Applied to the clique tree with all vertices and I = {K_i}: maximal cliques are never
  dominated, so aff(STAB(G) ∩ {x(K_i) = 1}) = {x : M x = 1}, with M = B_G[K, V]. M has
  minor ±2 (A) and ±1 (a vertex of a Steiner-leaf clique outside its Steiner neighbour has
  column e_ℓ; mnTU cofactors are ±1). So M is not equimodular, and by CGR Thm 1.4 (quoted:
  "it is enough to exhibit a face-defining matrix having two maximal nonzero determinants of
  different absolute values") G is not box-perfect.
* Independent verification: the clique-tree form of Theorem Y holds on all 58,702 families of
  maximal cliques of all chordal graphs with ≤ 8 vertices (`code/verify_thmY.py`), with 0
  failures. The face statement was checked by the agent for all 3,761 mnTU submatrices of
  non-TU chordal graphs on ≤ 9 vertices.
* Corollaries: polynomial recognition (Seymour's TU test), answering Question 4 for chordal
  graphs. DZZ Thm 2.3 (split) is the special case. Theorem A: for ω ≤ 3, 𝓜_ch = {3-sun}.
* History: the first route (Leaf Lemma, witnesses only at leaf rows) is FALSE. The proof
  agent found counterexamples (10- and 11-vertex chordal graphs where an internal row is
  dominated by a Steiner node) and proved: for mnTU A, Leaf Lemma ⇔ no dominated internal
  row. The fix was to use the face over the whole graph instead of the witness subgraph.
* Known members of 𝓜_ch: 3-sun (6), S̄₃⁺ (7), G?qe|{ (8), three on 9 vertices; the
  n = 10 list is being generated. Infinite subfamilies: DZZ's 𝒮 (including odd suns
  S_{2n+1}), the F₃(t) extension graphs.
* 𝓜_ch up to 10 vertices [COMPUTED, `data/minimal_nonTU_chordal_{9,10}.txt`]: counts 1, 1, 1,
  3, 7 for n = 6..10. At n = 10: the 5-sun and one more split graph (both in DZZ's 𝒮), and five
  non-split graphs with ω = 4 and 3 simplicial vertices. Spot check: I?AIg}~^w is non-box-perfect
  by the brute-force face test, as Theorem C predicts.
* Theorem B (cliques of size ≥ 4 pairwise disjoint) remains open with the corrected list
  (odd suns, S̄₃⁺, tree-house graphs); by Theorem C it is purely a question about TU
  (Caoduro–Neuwohner–Paat Thm 1.4).
* **Independent validation of Theorem Y (general trees)** [COMPUTED, my own code
  `code/my_thmY_random.py`, which shares nothing with the agent's leaf_* code]: 19,115 random
  instances (random trees ≤ 8 nodes, ≤ 9 random subtrees with repetitions, random I satisfying
  (N)), with 0 failures of (Y1) and 0 of (Y2). Control (`my_thmY_control.py`, (N2) dropped):
  10,944 (Y1) and 8,396 (Y2) failures among 17,312 instances. So the tester detects failures,
  and (N2) is exactly the needed hypothesis. Together with my line-by-line check of the
  inductive proof (Cases A/B/C and Lemma Z), I consider Theorem Y established.

## 14. Census of minimal obstructions on 9 vertices (agent: `data/census9_REPORT.md`) [COMPUTED]
* Exactly **27** minimally non-box-perfect connected graphs on 9 vertices
  (`data/cens9_minimal9.txt`). All 27 and their 243 vertex-deletions were cross-checked with
  `boxperfect.py`. Totals: 1, 1, 9, 27 for n = 6, 7, 8, 9 (38 graphs). None of the 27 is split;
  3 are chordal (they agree with 𝓜_ch at n = 9, consistent with Theorem C).
* 19 have a unit-vector extension face [A | U] with |det A| = 2. 18 are splits of smaller
  non-box-perfect graphs; 6 are unfoldings of S̄₃⁺.
* **Three-operation structure (conjecture, fits all 38):** every minimal obstruction is
  (i) a unit-vector extension (Question 1), or (ii) a split/unfolding of a smaller obstruction,
  or (iii) complement + universal vertex of a smaller obstruction. The 3 graphs needing (iii)
  are H@Mi}^~, HBfHz^~, HHbIx~~, the complements + universal vertex of G?qax{, G?otQ{,
  G?qm`{. I verified this by isomorphism. Operation (iii) preserves non-box-perfection by the
  weak box-perfect graph theorem: if G is not box-perfect, neither is Ḡ⁺.
* Proved by the agent: bad faces have dimension ≥ 3; every bad 3-dimensional face has maximal
  minors {1,2}; a bad 3-simplex face has ≥ 3 of the 4 singleton classes; in a minimal obstruction
  no coordinate is constant on a bad face.
* Five new minimal obstructions on 10 vertices (I?GVb\^~w, ICOpOkN~w, I@@cY|z~w, ICCWYSf~w,
  I@@a[|z~w).

## 15. K₄-free perfect graphs: census finished (agent run, completed after interruptions)
* Minimal non-box-perfect K₄-free (ω ≤ 3) perfect connected graphs: 1, 0, 6, 0 for n = 6..9,
  and **80 on n = 10** (`data/k4f_minimal_10.txt`; both census halves complete:
  205,407 + 225,809 candidates). The jump from 0 to 80 shows that the K₄-free class has a rich,
  infinite obstruction list (it contains Σ_m, the zigzag graphs, the unfolded 3-sun), unlike
  chordal ω ≤ 3, where the 3-sun alone suffices.
* Classification subsequently completed in `data/k4free_REPORT.md`.
* **[PROVED, agent; checked line by line by me]** Odd Cycle Face Lemma (any perfect graph):
  a clean odd clique cycle ⇒ not box-perfect (an elementary vector with entries −2 and odd
  cannot lie in an equimodular row space). **Theorem T:** for K₄-free perfect graphs in which
  no edge of a hole lies in a triangle (contains all K₄-free chordal and all bipartite
  graphs): box-perfect ⇔ 3-sun-free ⇔ TU. Verified on all 21,349 such graphs with 6–10
  vertices.
* 86 K₄-free obstructions (n = 8, 10): each has a unique bad face. 39 are unit-vector
  extensions, 77 are unfoldings, and the remaining 8 are zigzag realisations. The
  three-operation conjecture holds (reverse splits checked without the face condition).
  **Conjecture K:** K₄-free perfect G is box-perfect ⇔ no induced subgraph has a clean odd
  clique cycle (true for n ≤ 10). Report: `data/k4free_REPORT.md`.

## 16. Conjecture K: reduction (agent report `data/conjK_REPORT.md`; all proofs CHECKED line by line by me)
* Not proved. Agent-proved reductions:
  - **Theorem S:** a face with no zero coordinates and linearly independent tight cliques
    makes every odd clique cycle among its tight cliques clean.
  - **Lemma B:** Berge's criterion for rows of weight ≤ 3, via Camion.
  - **Theorem E / Theorem Q:** K ⇔ (I′), and (I) ⇔ (Q′) ⇒ K for maximal bad full-support faces.
  - **Lemma D:** non-±1 minimal-support directions ⇔ the support contains a tight triangle.
* Computed: each of the 87 minimal obstructions has exactly one bad face, whose tight set is
  one clean odd cycle (length 3, 5 or 7). (Q′) had 0 failures on 323 random K₄-free perfect
  graphs (≤ 12 vertices) with bad faces.
* Failed routes (with counterexamples in the report): minimum-length odd cycle (false twins,
  e.g. H@hP~ws); "bad cycle face ⇒ clean" (IK@_oh]{W); "strictly shorter bad cycle exists"
  (J@hP~w_G@o_).
* NEXT: prove (I), or the alternative pair (A) + (U) stated in the report.
* Verification (coordinator): Theorem S (normal-cone/simplicial argument), Lemma B (Camion ⇒
  Eulerian multigraph with an odd edge count ⇒ odd cycle; replaces the Berge citation), Corollary 1,
  Theorem E, Lemma R, Theorem Q (incl. the reduction G → G − Z, which preserves badness since
  unit rows split off in maximal minors) and Lemma D are all correct. This establishes the sufficiency of (I). See §18 for its proof.

## 17. Attack on statement (I) (2026-12-18)

Full report: `data/I_REPORT.md`.
* **Proved.**
  - Lemma 0: the face lattice above a full-support face depends only on 𝒯.
  - **Lemma M1** (for arbitrary real vectors): if every facet of P_F is regular, then every bad circuit d of lin F has
    |supp d| = r + 1, and W ∩ R^{V∖D} = 0.
  - Lemma M3: the shape of a regular facet (rank-2 columns in ±{α, β, α+β}, normal in {0,±1}^D).
  - Lemma M4: |d| takes the values {1,2} or {1,2,3}.
  - Together these reduce (I) to the combinatorial statement **(P_D)**. Its only hypothesis is that facets are
    regular, so it also gives the stronger (H1): a non-simplicial bad face has a bad cover.
* **Computed.**
  - (P_D) and (H1): 0 failures. Pure set-system version with weights ≤ 3: 0 failures.
  - The weight-5 analogue fails. Coordinate facets alone (★) fail at |D| = 6.
* **[OPEN at the end of §17, resolved in §18]** (P_D), hence (I).

## 18. Theorem K and the zero-sum classification (2026-12-18)

**[PROVED]** [Paper §8](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf), [full combinatorial proof](../data/I_REPORT.md),
[graph reduction](../data/conjK_REPORT.md). The hypothesis in (P_D) forces more than a
simplex. The homogeneous facet normals together with d span the ambient space by
pointedness. Every pair of indices must therefore separate on some facet, since
otherwise dᵢeⱼ − dⱼeᵢ annihilates this spanning set. M3 and M4 now rule out {1,2,3}
and leave exactly one index t of magnitude 2. Deleting t turns the rows into distinct
edges spanning the coordinate space on the remaining vertices. An odd cycle exists.
If it misses a vertex, the lifted rows lie in a proper coordinate face and hence in
some facet. Their alternating sum has support {i,t} and magnitudes 2 and 1, elementary
even in d^⊥. This contradicts regularity of that facet. Thus every odd cycle spans and
there can be no chord. This proves (P_D), H1, (I), (Q′) and K.

**[PROVED]** The earlier Theorem E needed an explicit full-support argument. Invert
the odd cycle matrix to keep the cycle equalities while making zero coordinates
positive. Also, the original reduction only gave (I) ⇒ K and (I′) ⇔ K.
For minimal obstructions the extra columns obey a cyclic gap restriction and
k < n ≤ 2k. See [the proof in §6](../data/k4free_REPORT.md).

**[COMPUTED]** `code/I_PD_exact.py` checked 1,351,767 eligible families through
seven coordinates (sorted d up to sign), with 32 all-regular-facet families, and
15,221 eligible subfamilies from 300 larger random pools. `code/I_K_exact.py`
checked the small graph atlas, all 87 known census obstructions and 100 extensions.
The counts, seeds and method are in `data/I_REPORT.md` §5. No finite check enters
the proof.

**[OPEN]** Recognition complexity for the K₄-free perfect class and explicit
structure of its minimal obstructions. The general structure conjecture is separate.

## 19. Arbitrary clique number, parity and Conjecture 9.1

**[PROVED]** The witness formulation in `data/census9_REPORT.md` §2 fails for
`Ilu]@_Wz_`. All details are in [paper §9](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf) and
[the report](../data/structure_REPORT.md). I searched for a 5-cycle block with
a weight-three column and four unit columns. Requiring stable sets to
distinguish all vertices obstructs every Split-Lemma split from a bad face
once uniqueness of that face is established. The example has two degree-two
vertices but both have adjacent neighbours. Excluding all vertices of degree
two during the search would have missed it. The original paper's wording
requires care. Merging 0 and 2 gives an unrestricted split source, and a
different, good face has a determinant-two block if nonmaximal cliques are
allowed. Neither fact explains non-box-perfection by the proposed operations.

**[PROVED]** Comparing all facet normals as in §18 still forces exactly one
magnitude-two index without any clique-size bound. Only the subsequent graph
projection in §18 required small cliques. Normalise a tight row basis on a
maximum determinant column basis. Every outside column is zero, a copy of a
basis column or a dense half-sign column. This follows by applying the circuit
shape both before and after a basis exchange. The nonzero maximal minors
therefore have ratio at most two, by divisibility of sign determinants.
A flag above the face gives a clique basis with integer right inverse, fixing
the scale to 1 and 2. A flag inside the face gives stable points affinely
independent modulo two.

**[PROVED]** A determinant-two column basis A with even row sums makes
Az = A1/2 inconsistent modulo two. A left-kernel witness is an even collection
of marked incidences with total 2 modulo 4. The converse follows by reducing
an odd-denominator solution modulo two. This yields Theorem 9.6, a parity
description of forbidden graphs and a way to generate all minimal obstructions
by increasing order. Corollary 9.7 gives an equivalent cover test.

**[COMPUTED]** `code/structure_exact.py` and `code/parity_obstruction.py`
verify the example on all 13,263 nonempty faces and test the general results
on the census lists, atlas and random extensions. See the report for the
separate test populations. **[OPEN]** An intrinsic minimality criterion on the
free pairs, the unrestricted operation conjecture and recognition complexity.

## 20. Intrinsic minimality and arbitrary graphs (2026-12-19)

**[PROVED]** Theorem 9.9 resolves the free-pair question left in §19.
The new ingredient is to choose a stable transversal separately for each
odd clique, so its support can be controlled. The union of the choices is
covered automatically. Each mark occurs by omitting it from a selected row
and avoiding the remainder. The common tight rows all have even trace,
which suffices for the parity contradiction even with extra zero traces.
Conversely trim an even dependence to a minimal one and restrict to its
union before forgetting unused marks. This lets us lift the witness to
maximal cliques of the ambient graph. A vertex is essential exactly when
every admissible pair forces it. The paper gives the resulting Boolean rule.

**[PROVED]** One generating pair is insufficient, as witnessed by the
sixteen completions in the paper. A square restriction also fails on
`GCrmt[`. Corollary 9.10 gives three forbidden structures for arbitrary
graphs. Proposition 9.11 rules out induced minors even for a single
contraction between perfect graphs.

**[COMPUTED]** See [tests and reproduction](../data/intrinsic_REPORT.md).
`code/intrinsic_check.py` compares the result for every W with exact face
supports. The census includes four minimal graphs with two admissible
pairs using maximal cliques. Multiple pairs need not mean multiple bad
faces. **[OPEN]** Recognition complexity and unrestricted graph splits.

## 21. Incidence graphs and recognition complexity (2026-12-19)

**[PROVED]** Section 10 resolves the general recognition question from
§20. The parity condition on proper subfamilies is just rank k − 1
on the k-clique side over the binary field. All allowed incidence graphs
occur in split graphs, by a clique of marks with one independent vertex
per row. This is a realisation result for unrestricted hosts.

A supplied parity pair in a perfect graph is admissible precisely when
its marks are the symmetric difference of an even number of stable
transversals. Compute the direction space of the transversal face by
growing two spaces, differences and certified constant objectives.
Each new query direction increases the sum of their dimensions. At most
2n + 1 weighted stable-set calls suffice, followed by integral row
halving and binary elimination. The same test with one vertex forbidden
computes its forced status. The flag lemma justifies the binary dimension.

**[PROVED]** Theorem 10.3 gives a separate route to hardness. Put a
clique on V(J), one ear per edge and a matching M on the ears. A compatible
odd cycle gives an odd sun. A compatible three-edge star gives the
complement of the 3-sun with a universal vertex. Conversely the matched
rows of every face can be eliminated, leaving a bipartite incidence
matrix, possibly with the ones row on paths and even cycles, or a core
of at most three supported vertices when the core is tight. This gives
a TU basis. The full proof handles zero coordinates and both types of
matched pairs.

Theorem 10.5 uses local matches to block the three-edge stars and distant
matches to forbid choosing a false literal. The remaining compatible odd
cycles encode 3-SAT. All odd cycles have the same input-dependent length.
This proves NP-completeness of detection on the represented hosts and
coNP-completeness of recognising box-perfection. **[OPEN]** Clique number
grows in the reduction. In particular the K₄-free case remains open.

**[COMPUTED]** See [the recognition report](../data/recognition_REPORT.md)
for exact comparisons of the two verifiers and forced sets, face tests,
oracle checks, and exhaustive and random formula tests. The proof and
regressions were developed with AI assistance.

## 22. Hardness with four triangles (2026-12-19)

**[PROVED]** Theorem 10.6 resolves the bounded clique question from §21.
For perfect graphs the complexity changes from trivial at clique bound
two to coNP-complete at three. Detecting a clean odd clique cycle is
NP-complete even without taking an induced subgraph. Lemma 10.7 gives
two sharp thresholds within the K₄-free class. Any obstruction needs at
least four triangles and no vertex can meet all its triangles. The hard
graphs have four triangles and deleting two vertices makes them bipartite.

The construction replaces the large clique by two bipartite chains.
Triangle cst must be missed by a transversal. This forces p and q, and
q forbids the right vertices of the variable chain. Alternation changes
at the row abr. Before that row the path is confined to the clause chain,
and afterwards it cannot revisit any of its junctions. Conflict edges
must be a matching. Allowing a common endpoint for occurrences of one
sign failed on the formula consisting of all four binary clauses on two
variables. This is now a regression case.

The second converse proof uses only a tight odd cycle and the face
criterion. If cst were also tight, two row differences identify p with t
and q with s. Clearing the resulting sparse columns gives bipartite
incidence rows and hence a TU basis. Corollary 10.8 identifies all
minimal induced obstruction supports from the satisfying choices.

**[COMPUTED]** See [the report](../data/k4_hard_REPORT.md) for path checks
on 1,870 formula instances, SAT checks, face tests and comparisons with
the census. The proof and tests were developed with AI assistance.
**[OPEN]** Does hardness persist at bounded maximum degree? Only q has
unbounded degree in the reduction.

## 23. Preprint preparation

The [preprint](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf) now carries the title *Characterisation and
recognition complexity of box-perfect graphs* and the author affiliation
Université Paris Dauphine–PSL. The introduction gives a roadmap. The three
TikZ figures illustrate Theorem 9.2, Proposition 9.11 and Theorem 10.5.
Section 12 retains the bounded-degree problem. The final unnumbered section
consolidates the disclosures of AI assistance.

The typesetting comparison with the preceding source covered 52 formal
statements and 46 proofs, including the extended construction in the proof
of Theorem 10.6. It allowed for heading changes, incidence-vector notation
and typesetting. All numbered results kept their numbers. The six-file
source archive rebuilt offline with Tectonic and BibTeX, with matching
renderings on all 36 pages. These checks concern preservation and layout.
The mathematical results have not undergone independent peer review here.

## 24. Corrections following internal review

The [AI-assisted assessment](../audit/README.md) records issues in revision
`6b7451e`. Its original section and item references are historical. The
current manuscript uses published Chervet–Grappe–Robert numbering and
the specified Ding–Zang–Zhao preprint version.

**[PROVED]** Proposition 4.2 bounds the size of a positive extension with
two prescribed rows outside R. Theorem 6.4 proves minimality of Σₘ and
the specified F₃(t) construction by single deletions. Proposition 6.5
settles the former universal optimality question negatively. The C₉
extension has three simplicial ears and exactly the required tight maximal
cliques, yet its six x,z vertices induce a 3-sun. Added core edges matter.

**[PROVED]** The answer to Cameron and Edmonds is the forbidden-configuration
criterion in the introduction, combining Corollary 9.10 and Theorem 10.2.
Theorem 9.2 refutes the face-conditioned witness conjecture.

**[COMPUTED]** `sh audit/check.sh` runs the independent implementations
in `code/audit/`. In Table 2 there are four distinct-unit witnesses, one
requiring repeated units and four with no such mnTU block. For the 86
listed K₄-free graphs, 39 have determinant-two unit witnesses. The matrix
enumeration gives six exceptional classes at (6,6) and two at (4,5)
for (maximum row weight, r⁺), comprising 112 and 38 arrays. These numbers
supersede any earlier conflicting entries. The audit checks the supplied
graph lists without independently regenerating the full censuses.

**[OPEN]** Section 12 retains arbitrary splitting and recognition at bounded
maximum degree. The internal checks do not replace independent peer review.

## 25. Second internal review and shorter proof

[Report on 77352c1 and replication instructions](../audit/second/README.md).
The following results supersede the corresponding questions in earlier entries.

**[PROVED]** Theorem A in the [preprint](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf) states the
forbidden-configuration answer to the question attributed to Cameron and
Edmonds in 1982. Section 1.1 takes the first change of determinant magnitude
along a basis exchange path. The resulting elementary direction and the
good covers of the bad face give the parity certificate. This route uses the
flag lemma and bypasses the normal form. Sections 8–10 retain the stronger
local results, the test for minimality and the recognition reductions.

**[PROVED]** Lemma 2.3 excludes long odd antiholes by an odd maximal clique.
For a perfect core use the affine packing test, and for an imperfect core
use the odd-cycle theorem. Proposition 3.2 excludes r⁺ = 4 in even order.
When zero occurs among the four-unit vectors, a triangle on the uncovered
pairs would give a three-unit extension. Full dimension then forces a star
and the all-ones vector, contradicting the half-inverse formula. In
Proposition 5.8 two matrices with the same unique maximum row have r = 0
and r = 5, both with r⁺ = 5. The proof uses a pivot and interval orders.

**[COMPUTED]** The second checks cover 137 graph entries with overlaps,
446 primitive bad directions up to sign, and nine small formulas in the
four-triangle construction. Of 86 K₄-free entries, 78 have a unit or
unfolding witness and the other eight have face-conditioned split witnesses.
These checks concern the supplied lists. They do not establish completeness.

**[OPEN]** See §12 for unrestricted splits, whether maximum rows determine
r⁺, r = 4 at odd order, feasible sizes and bounds, minimal positive extensions,
and bounded-degree recognition in the K₄-free perfect class.

## 26. Editorial revision of 78c505e

The [response](../audit/revision.md) records checks on the AI report.
Section 1.1 supplies the core argument used by Section 9. Appendix A
contains the longer extension proofs. Theorem A supplies short negative
certificates. By Theorem 10.5 short, polynomially verifiable certificates
of membership would imply NP = coNP. The two questions are distinct.

**[COMPUTED]** The [exact chordal rerun](../audit/chordal.log) generated
connected parents up to order nine from a single vertex and tested
simplicial extensions with integer signings. The numbers of minimal
classes at orders six through ten are 1, 1, 1, 3 and 7. The main and
second audit pools share 118 isomorphism classes. See the [replication
guide](../REPLICATION.md) for the counts, timings and limitations.


## 27. Two standalone preprints

The [revision note](../audit/second-round.md) maps the 44-page manuscript
to [recognition](../recognition/recognition.pdf) and
[extensions](../extensions/extensions.pdf). The companion now proves
minimality of the chorded odd-cycle family by a direct deletion argument.
The [new census](../audit/census.log) recovered every stored obstruction
class up to isomorphism through nine vertices and through ten for K₄-free
perfect graphs. The bounded-degree question and the version with
unrestricted splits remain open.

## 28. Feasible sets of unit columns

Two former questions are settled in the [extensions preprint](../extensions/extensions.pdf).
Theorem 3.4 reduces any feasible set of four units to a feasible triple.
Theorem 5.9 gives the interval of positive sizes. The stronger assertion
about enlarging each particular feasible set is proved for perfect
column-intersection graphs of order at least four. The odd-hole argument
starts from one specified triple. See the [revision note](../audit/post-split.md)
for the scope of the finite checks and Section 8 for the remaining questions.

## 29. Positive feasibility for arbitrary row sets

Theorem 5.9 now extends the enlargement assertion in §28 to every binary
mnTU matrix. For nonempty sets, the packing test is equivalent to both
interpretations, allowing a different host. For odd cycles, a packing
missing at least three edges gives at least three odd gaps. Conversely
three such gaps supply a triple. Joining the endpoint sets of the
three remaining paths gives a perfect core that works for every
superset of that triple (Theorem 5.10).

Corollary 5.11 decides feasibility of a given nonempty set in polynomial
time. The complexity of minimising its size remains open. See the
[proof and verification notes](../audit/positive-feasibility.md).
