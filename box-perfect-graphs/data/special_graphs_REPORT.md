# The four "special" minimal non-box-perfect graphs on 8 vertices

GCpe^g, GCpe^w, GCZNNo and GCrmt[ are 4 of the 9 minimally non-box-perfect connected 8-vertex graphs in
`census_8.txt`. Earlier tests found that they are not unit-vector extension graphs.

**Status labels.** [PROVED] means there is a short proof here, using the
Chervet–Grappe–Robert (CGR) criterion as cited. [COMPUTED] means an exact computer check
in `code/special_*.py`, with output in `data/special_*_out.txt`. [CONJ] means a conjecture.
Minimality on 8 vertices comes from the existing census; it is not re-proved here.

## 0. Summary

1. **One bad face each.** [COMPUTED] Each special graph has exactly one non-equimodular face (a "bad face"). It is a 3-dimensional
   simplex (4 stable sets) of rank 5, and every face-defining matrix has maximal minors {1,2}.
   * For GCpe^g, GCpe^w and GCZNNo, the matrix is [C5 | e | e | w]: a C5 cycle block, two unit columns,
     and one column w of weight 3. One non-unit column is the minimum possible (Section 3).
   * GCrmt[ **is** a unit-vector extension [A | I_3] after all. The catch is that A is 5×5 with |det A| = 2 but is
     **not** mnTU. That is why the earlier mnTU-based test missed it.
2. **All 4 come from the two small obstructions by a face-preserving "split".**
   * Definition: split(G; v, X, Y) deletes v and adds two non-adjacent vertices x ~ X, y ~ Y, with X, Y ⊆ N(v).
     It is CGR's unfolding without the vertex z.
   * [PROVED] The Split Lemma (Section 2) says that a split satisfying a simple face condition keeps a bad face.
   * GCpe^g, GCpe^w and GCZNNo are 2 splits of the 3-sun. GCrmt[ is 1 split of the dominating vertex of
     co-3-sun + dominating vertex.
   * Equivalently, GCpe^w and GCrmt[ arise by reversing even-pair contractions.
   * None of the 4 is an unfolding, a substitution (none has a module), a graph with a universal vertex, a complete join,
     or obtained by complementation plus a universal vertex.
3. **One invariant covers all 11 minimal obstructions on ≤ 8 vertices: the face type** (Section 1.3).
   * A 3-simplex face is bad iff all 3 "pair" membership classes occur and at least one "singleton" class occurs
     [PROVED, plus a finite check].
   * The 3-sun's face type is shared by 7 graphs. Splits and unfoldings only add vertices to classes that already exist.
4. **Infinite families.**
   * Zigzag graphs Z_k and Z'_k, with face [C_{2k+1} | e | e | w], where w has weight 2k−1:
     - Z_1 = 3-sun, Z_2 = GCpe^g, Z'_2 = GCpe^w.
     - Non-box-perfect for all k [PROVED, given perfection, which is checked for k ≤ 4].
     - Minimal for k ≤ 4 (n = 10 and 12) [COMPUTED].
   * The GCZNNo pattern does not survive to k = 3.
   * The net-split family (GCrmt[) is finite: m = 1, 2, 3 give one minimal graph each (7, 8, 9 vertices); m = 4 gives none.
5. **The 9-vertex census was not run.** The machine rebooted mid-session and the coordinator asked me to skip it.
   I did write and validate a fast exact tester for it (Section 5).

## 1. The four graphs

### 1.1 Labelled models (isomorphisms checked with networkx)

| graph | model (labels a_i, b_i, w, c, p, q or x, y, z, p_x, p_y, p_z, d_i) |
|---|---|
| GCpe^g = **Z_2** | Path a1–b1–a2–b2. w is adjacent to all four path vertices. c ~ a1, a2, b2. Ears: p ~ {a1, c}, q ~ {b2, c}. Labels: a1=0, b1=4, a2=1, b2=5, w=6, c=7, p=3, q=2. |
| GCpe^w = **Z'_2** | Z_2 plus the edge c b1 (graph6 edge 4–7). |
| GCZNNo = **Z''_2** | Z_2 plus the edge q b1. Labels: a1=0, b1=6, a2=1, b2=4, w=5, c=7, p=3, q=2. |
| GCrmt[ | The net is a triangle x, y, z with pendants p_x ~ x, p_y ~ y, p_z ~ z. Add non-adjacent d1, d2, both complete to {x, y, z, p_y}, with d1 ~ p_z and d2 ~ p_x. Labels: x=0, y=4, z=7, p_x=3, p_y=1, p_z=2, d1=5, d2=6. |

In the 3-sun's own labels (central triangle a, b, c and ears e_ab, e_bc, e_ca), Z_2 is the 3-sun with two
changes: a is replaced by a1, a2, and b is replaced by b1, b2. The ear e_ab becomes w. Section 2 gives the exact neighbourhoods.

### 1.2 Structural properties [COMPUTED, `special_struct.py`, full output in `special_struct_out.txt`]

| property | GCpe^g | GCpe^w | GCZNNo | GCrmt[ |
|---|---|---|---|---|
| degrees | 4,4,2,2,3,4,4,5 | 4,4,2,2,4,4,4,6 | 4,4,3,2,4,4,4,5 | 5,3,2,2,5,5,5,5 |
| maximal cliques / ω | 6 triangles / 3 | 8 triangles / 3 | 6 triangles + edge {2,6} / 3 | 4 triangles + 2 K4 / 4 |
| chordal / co-chordal | no / no | no / no | no / no | no / no |
| weakly chordal | yes | yes | **no** (complement has a C6) | yes |
| comparability / co-comparability | no / no | no / no | no / no | no / no |
| parity graph | no | no | no | no |
| even pairs | (0,1), (1,2), (6,7) | (0,1), (1,2), (3,4), (4,5), (6,7) | (0,1), (1,2) | (0,1), (0,2), (1,7), (2,4), (3,4), (3,7), (5,6) |
| clique cutsets | {0,7}, {5,7}, {1,5,7} | {0,7}, {5,7}, {0,4,7}, {1,5,7} | {0,7} | 8, e.g. {0,6}, {5,7} |
| modules (homogeneous sets) | none | none | none | none |
| 2-joins (G / complement) | one, degenerate (V1 = triangle {a1,p,c}) / none | none / none | one, degenerate / none | none / none |
| star cutsets | yes (e.g. {1,6,7}) | yes | yes | yes |
| universal vertex / complete join | no / no | no / no | no / no | no / no |
| simplicial vertices | 2, 3 (= q, p) | 2, 3 | 3 | 2, 3 (= p_z, p_x) |
| complement box-perfect | yes | yes | yes | **no** (complement contains a 3-sun) |

Consequences:
* **Weak box-perfect graph theorem.** None of the 4 has a universal vertex, so the theorem (G and its complement box-perfect ⇔ G⁺ box-perfect) does not produce them.
* **Substitution.** None has a module, so none comes from vertex substitution or duplication.

### 1.3 All non-equimodular faces [COMPUTED, `special_faces.py`, `special_types.py`]

Each graph has exactly **one** bad face. Its automorphism orbit is trivial; |Aut| is 1, 2, 1, 2 respectively.
No bad face has an x_v = 0 equality, as minimality requires.

**GCpe^g and GCpe^w (same face).**
* Tight cliques: {a1,c,p}, {a1,b1,w}, {a2,b1,w}, {a2,b2,w}, {b2,c,q}. All 5 are needed (rank 5).
* Face stable sets: {a1,a2,q}, {b1,b2,p}, {c,w}, {w,p,q}.
* Face matrix, with column order (a1, b1, a2, b2, c | p, q | w):

```
        a1 b1 a2 b2 c | p q | w
a1cp    1  0  0  0  1 | 1 0 | 0
a1b1w   1  1  0  0  0 | 0 0 | 1
a2b1w   0  1  1  0  0 | 0 0 | 1
a2b2w   0  0  1  1  0 | 0 0 | 1
b2cq    0  0  0  1  1 | 0 1 | 0
```

* The first block is the cycle matrix of the 5-cycle c–a1–b1–a2–b2–c (mnTU, det 2).
* This is the only decomposition: one row basis, one mnTU block, 2 unit columns and one column w of weight 3.
* In GCpe^w the extra cliques {a1,b1,c} and {a2,b1,c} are not tight.

**GCZNNo.** The face is the same as for Z_2, in GCZNNo's labels:
* Tight cliques: {0,3,7}, {0,5,6}, {1,4,5}, {1,5,6}, {2,4,7}.
* Again [C5 | e | e | w(weight 3)].
* The maximal cliques {1,4,7} and {2,6} (the latter is the extra edge q b1) are not tight.

**GCrmt[.**
* Tight cliques (6 of them, rank 5): {x,y,z,d1}, {x,y,z,d2}, {p_x,x,d2}, {p_y,y,d1}, {p_y,y,d2}, {p_z,z,d1}.
* Face stable sets: {d1,d2}, {p_x,p_z,y}, {p_x,p_y,z}, {p_y,p_z,x}.
* No row basis has a 5×5 mnTU column block.
* Drop the row {p_y,y,d2}. Then p_x, p_y and p_z are all unit columns, and the face matrix is
  **[A | I_3]** with A on columns (x, y, z, d1, d2), |det A| = 2 [COMPUTED, `special_misc.py`].
* A is not mnTU: it has 3 proper submatrices of determinant 2, for example a 3×3 one.
* So GCrmt[ is a unit-vector extension of a **non-minimal** non-TU square matrix of determinant 2.
  The minimum number of non-unit columns is 0.

**Dual description ("face type"), which explains all 11 graphs.**
* For a full-row-rank M, the maximal minors equal the complementary maximal minors of any matrix D
  whose rows span ker M (Grassmann–Plücker), up to one common factor.
* For a face, D can be taken as the differences S_i − S_0 of the face's vertices.
* So a 3-simplex face is bad iff D is non-equimodular. D depends only on which membership classes occur.
  A vertex's class is its membership vector in {0,1}^4 modulo complement, ignoring the constant vectors.
  There are 7 classes (the Fano points): 4 singletons {i} and 3 pair-splits ij|kl.
* **Lemma [PROVED by the duality, plus a check of all 2^7 class sets in `special_fano.py`].** A 3-simplex face is bad
  iff all 3 pair classes occur and at least one singleton class occurs.

Types of the bad faces in the census (`special_types_out.txt`):

| type | graphs | class multiplicities |
|---|---|---|
| τ1: 3 pairs + 3 singletons | 3-sun; unfoldings G?qax{, G?otQ{, G?qm`{; GCpe^g, GCpe^w, GCZNNo | 3-sun: all 1. Unfoldings: one class ×3. The 3 special graphs: two singleton classes ×2. |
| τ2: all 7 classes | co-3-sun + dominating vertex; G?qe\|{; GCrmt[ | GCrmt[: d's class ×2 |
| 5-dim simplex face | GCrr}{ (only one) | — |

So, at the level of faces, the specials are the 3-sun face and the co-3-sun + dominating vertex face with some vertex classes **multiplied**.

## 2. Operations producing them

**Split Lemma [PROVED].**
* Setup:
  - F is a face of STAB(G) with face-defining clique matrix M; its rows form a family 𝒦 of cliques with full row rank k.
  - 𝒮 is a family of n − k + 1 affinely independent stable sets on F.
  - v is a vertex and X, Y ⊆ N(v).
* Hypotheses:
  - (i) every K ∈ 𝒦 with v ∈ K has K∖v ⊆ X or K∖v ⊆ Y;
  - (ii) some K0 ∈ 𝒦 with v ∈ K0 has K0∖v ⊆ X ∩ Y.
* Conclusion: G' = split(G; v, X, Y) has a face whose face-defining matrix M' has every nonzero |maximal minor| of M
  among its own nonzero |maximal minors|. Hence, if G' is perfect and M is non-equimodular, G' is not box-perfect.
* Proof:
  - Build M'. Replace v by x in the rows K ∋ v with K∖v ⊆ X (in particular K0). Replace v by y in the rows with K∖v ⊆ Y.
    Add the row r_y = K0 − v + y.
  - Build 𝒮'. Each S ∋ v becomes S − v + {x, y}; the other sets of 𝒮 stay as they are. These are stable because X, Y ⊆ N(v).
    They meet every row exactly once, and they stay affinely independent.
  - Minors avoiding v. For a k×k block A of M avoiding column v, take the columns of A plus y in M'.
    Subtract the K0-row from r_y; r_y becomes the unit vector at y. Expanding along it gives det A.
  - Minors using v. If A uses column v, take the columns of A minus v, plus x and y. Replace col_x by col_x + col_y;
    this is v's column with an extra 1 in r_y. Subtract the K0-row from r_y, then expand. This again gives det A.
  - Full row rank and the dimension count then make M' face-defining (CGR, Observation 4.11).
* CGR's unfolding is the same construction plus z, which adds a vertex of the complementary class.
* In the face-type picture, a split adds two vertices to v's class (x and y replace v).
* Matrix picture: a split duplicates the row K0. The unit columns ("ears") lying in K0 become weight-2 columns.
  **This is exactly where the extra column W comes from.**

Results of `special_split_search.py`, `special_merge.py` and `special_split_verify.py` [COMPUTED].

**GCpe^g = 2 splits of the 3-sun**, both satisfying (i) and (ii):
* Step 1: split a into a1 ~ N(a) = {b, c, e_ab, e_ca} and a2 ~ {b, c, e_ab}, with K0 = {a, b, e_ab}.
  This step adds a "partial twin"; the intermediate 7-vertex graph still contains the 3-sun.
* Step 2: split b into b1 ~ {a1, a2, e_ab} and b2 ~ {a2, c, e_ab, e_bc}, with K0 = {a2, b, e_ab}.
* GCpe^w and GCZNNo come from analogous 2-step splits (2 and 1 realisations; listed in `special_split_search_out.txt`).

**GCrmt[ = 1 split of the dominating vertex d of co-3-sun + dominating vertex.**
* X = N(d) − {p_x}, Y = N(d) − {p_z}.
* There are 3 realisations, all satisfying the face condition.

**Reverse operations.**
* Union-merging the two vertices of a doubled class (x, y ↦ one vertex with N(x) ∪ N(y)) always gives a non-box-perfect
  7-vertex graph. It contains the 3-sun, or for GCrmt[ is isomorphic to co-3-sun + dominating vertex.
* For GCpe^w, both doubled pairs (a1,a2) and (b1,b2) are **even pairs**. Contracting them in turn gives exactly the 3-sun.
* For GCrmt[, (d1,d2) is an even pair, and contracting it gives co-3-sun + dominating vertex.
* For GCpe^g and GCZNNo, only (a1,a2) is an even pair.
* So "reverse even-pair contraction" explains GCpe^w and GCrmt[ fully, and GCpe^g and GCZNNo partly.

**Operations that do not explain them.**
* CGR unfolding, strict or relaxed: it produces only G?qax{, G?otQ{ and G?qm`{.
* Substitution or duplication: no modules.
* Complement plus universal vertex: no universal vertex.
* Single splits of the 3-sun with both X, Y proper: these never give a minimal 8-vertex graph; the first split must be a partial twin.

**Sanity check of the lemma.** There are 939 face-condition splits of the 11 minimal graphs on ≤ 8 vertices.
678 of them are perfect, and all 678 are non-box-perfect.

**Not explained by splits or unfoldings of the 2 small obstructions.** G?qe|{ (a split of a non-minimal 7-vertex graph)
and GCrr}{. No union-merge of GCrr}{ is non-box-perfect, so GCrr}{ looks "primitive". It is a unit-vector extension
with a 5-dimensional bad face.

**Realisation lemma (trivial) and realisation spaces [COMPUTED, `special_realise8.py`].**
* Any graph in which the tight rows are cliques and the face sets are stable keeps the bad face.
* Zigzag face, k = 2: 13 forced edges and 5 free pairs. This gives 16 perfect isomorphism classes.
  The ones with no induced 3-sun are **exactly GCpe^g, GCpe^w and GCZNNo**.
* GCrmt[ face: 2 free pairs. The only minimal realisation is **GCrmt[**.
* So the specials are precisely the minimal realisations of these two faces.

## 3. Generalised extensions [A | units | W]

* **Non-equimodularity test [PROVED].** Let M = [A | U | W] with A nonsingular. Then M is equimodular iff
  A⁻¹[U W] is totally unimodular, since the maximal minors of [I | N] are the minors of N.
* **Corollary.** If |det A| = 2 and some unit column e_r has A⁻¹e_r non-integral, then M is non-equimodular whatever W is.
  - This holds for every unit column when A is mnTU, since then A⁻¹ = ±adj(A)/2 with adj(A) ∈ {0,±1}.
  - So the W columns never cause the badness. They are needed only for the **face condition**: the stable sets meeting
    every row exactly once must span dimension n − k.
* **Counting bound.** If the face has dimension d and u columns are units, then |W| ≥ d − u.
  - GCpe^g, GCpe^w and GCZNNo have exactly 2 unit vertices (p, q). Their bad face is unique and its 5 tight cliques are forced,
    so the minimum is |W| = 1 [COMPUTED: unique decomposition].
  - GCrmt[ has |W| = 0 once det-2 non-mnTU blocks A are allowed.
* **Mechanism [PROVED].**
  - Each split that duplicates the row K0 turns the unit columns in K0 into weight-2 columns.
  - In Z_k, the 3-sun's ear e_ab = w is duplicated 2k − 2 times: weight 2k − 1, and the C3 block grows to C_{2k+1}.
  - So W columns are "ears of duplicated rows".
* **Suggested generalised notion.** A "generalised extension" is a face matrix [A | I_R | W] with |det A| = 2 and
  A⁻¹I_R non-integral, A not necessarily mnTU.
  - On ≤ 8 vertices, all 11 minimal obstructions have such a bad-face matrix with |W| ≤ 1 [COMPUTED].
  - |W| = 0 for the 7 unit-extension graphs (the 3-sun, co-3-sun + dominating vertex, and the 5 flagged by `ext_face.py`)
    and for GCrmt[ (non-mnTU A).
  - |W| = 1 for GCpe^g, GCpe^w and GCZNNo.
  - **[CONJ]** Minimal obstructions are the minimal perfect realisations of faces of this kind.
  - A rough, untested **[CONJ]**: |W| is at most the number of split steps away from a unit-extension face.

## 4. Infinite families [`special_families.py`, `special_zk.py`, `special_realise_big.py`]

### 4.1 Zigzag graphs Z_k

**Definition.**
* Path a1 b1 a2 b2 … ak bk, and w adjacent to the whole path.
* c ~ a1, …, ak, bk, and c is not adjacent to w.
* Ears p ~ {a1, c} and q ~ {bk, c}.
* Z'_k = Z_k + c ~ all b_i.

**Face.**
* The face is [C_{2k+1} | e_p | e_q | w], with rank 2k + 1 and dimension 3.
* Its stable sets are {a_*, q}, {b_*, p}, {c, w}, {w, p, q}.
* **Non-box-perfect for every k for which Z_k is perfect [PROVED]**: the face is checked directly.

| k | n | Z_k | Z'_k | Z''_k (q ~ b_1..b_{k−1}) |
|---|---|---|---|---|
| 1 | 6 | 3-sun | — | — |
| 2 | 8 | GCpe^g, minimal | GCpe^w, minimal | GCZNNo, minimal |
| 3 | 10 | perfect, **minimal** (23 s) | perfect, **minimal** | **imperfect** |
| 4 | 12 | perfect, **minimal** (597 s) | perfect, **minimal** (512 s) | imperfect |

**All realisations at k = 3 [COMPUTED, `special_zig3_out.txt`].**
* The full realisation space of the k = 3 face has 12 free pairs. It contains 1600 perfect graphs in 533 isomorphism classes.
* Exactly **5** of these classes are minimal. All 5 differ from the forced graph only by edges at c.
  Writing N_c for c's neighbours on the path, they are:
  - {a1, b1, b3}
  - {a1, b1, b2, b3}
  - {a1, b1, a2, b2, b3}
  - {a1, b1, a2, a3, b3}
  - the whole path (= Z'_3)
* Z_3 = {a1, a2, a3, b3} matches {a1, b1, b2, b3} under the path reversal.
* No minimal realisation has an edge at q, so the GCZNNo pattern is a k = 2 accident.
* **[CONJ]** For every k ≥ 2, Z_k and Z'_k are minimal. More generally, Z_k(N_c) is minimal when consecutive c-neighbours
  on the path are at distance 1 or at an even distance (that is what makes it perfect), subject to the minimality pattern above.

### 4.2 Net-splits (GCrmt[ family) [COMPUTED]

* Construction: the net plus m pairwise non-adjacent d_i, each complete to the triangle and adjacent to any subset of the pendants.
* m = 1: co-3-sun + dominating vertex. m = 2: GCrmt[ (unique).
* m = 3: exactly one new minimal 9-vertex obstruction, **H{OffRc**, with d_i ~ p_i (i = x, y, z).
  It has 18 edges, a type-τ2 bad face of rank 6, and no induced minimal ≤ 8-vertex obstruction.
* m = 4: none. So this family is finite.

## 5. Bonus: 9-vertex census — NOT run

* `special_fastbp.py` is an exact box-perfection test for graphs whose vertex-deleted subgraphs are all box-perfect.
  It checks only faces cut out by clique equalities that lie in no hyperplane x_v = 0; the justification is in the docstring.
* Validation: run on all 7,321 connected perfect 8-vertex graphs that contain neither small obstruction,
  it flags exactly the 9 census graphs (120 s).
* Planned pipeline (not run):
  1. Compute canonical forms (labelg) of all 9 deletions of each `geng -c 9` graph.
  2. Keep graphs whose deletions are all perfect, box-perfect 8-vertex graphs.
  3. Run the fast test on those.
* By-products already found on 9 vertices: H{OffRc (Section 4.2).

## Files

* Code: `code/special_lib.py`, `special_faces.py`, `special_types.py`, `special_struct.py`, `special_ops.py`,
  `special_split_test.py`, `special_split_search.py`, `special_merge.py`, `special_split_verify.py`, `special_misc.py`,
  `special_families.py`, `special_realise8.py`, `special_realise_big.py`, `special_zk.py`, `special_fano.py`,
  `special_fastbp.py`, `special_fast_validate.py`.
* Output: `data/special_*_out.txt`.
