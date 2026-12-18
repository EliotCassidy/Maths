# Leaf Lemma: report

## 0. Summary

1. **The Leaf Lemma as stated is false**, including under the minimal-T' choice. Smallest counterexample found: k = 5, |L| = 3, T' is a spider (§1). It is realised as the unique mnTU submatrix of a 10-vertex chordal graph.
2. **Exact characterisation (proved).** Call an internal row i *dominated* if S(i) ⊊ S(x) for some node x of T'. Here S(x) is the set of columns whose subtree contains x. Then:

   > **Leaf Lemma ⇔ no internal row is dominated.**

   The proof uses neither mnTU nor integrality of Q nor the minimal choice of T'. It follows from a general theorem about exact covers by subtrees (**Theorem Y**, §2), proved by induction on leaves.
3. **Consequence for the target theorem (proved, modulo the Chervet–Grappe–Robert criterion).** If G is chordal and its clique matrix is not TU, then G is not box-perfect. This needs no witnesses, no Leaf Lemma and no minimal choice. For any mnTU submatrix A (rows = maximal cliques K_1..K_k), the face F_A = STAB(G) ∩ {x(K_i) = 1 for all i} of the whole graph G has affine hull exactly {x : x(K_i) = 1 for all i}. This is Theorem Y with I = the rows and the family = all vertices of G, and it applies because distinct maximal cliques are incomparable. The face-defining matrix has maximal minors ±2 (det A) and ±1, from a vertex private to a leaf row of T'. So it is not equimodular (§3). Together with Cameron, this gives: **a chordal graph is box-perfect iff its clique matrix is TU.**
4. Side findings:
   - Conjecture W (leaf rows weight 2, internal rows weight 4) is false even when I ≠ ∅ and the minimal choice holds.
   - The reduction "(E2) ⇔ (a) & (b)" is wrong as stated: a Steiner node whose row is an affine combination of the A_I rows can be covered by every packing while the Lemma still holds.
   - Details are in §4.

All computations used at most 2 processes. Scripts are `code/leaf_*.py`; data files are `data/leaf_*`.

---

## 1. Counterexamples to the Leaf Lemma

### Counterexample 2 (smallest; k = 5, spider, |L| = 3)

- T' has edges 0–1, 1–8, 8–4, 8–5, 5–6.
- Rows are 0, 1, 4, 5, 6. Leaves L = {0, 4, 6}, internal rows I = {1, 5}, Steiner node Σ = {8} (the centre).
- Columns (subtrees):

| column | nodes |
|---|---|
| s0 | {0,1,5,6,8} |
| s1 | {0,1,4,5,8} |
| s2 | {1,5,8} |
| s3 | {5,6,8} |
| s4 | {1,4,8} |

```
       s0 s1 s2 s3 s4
row0 :  1  1  0  0  0
row1 :  1  1  1  0  1
row4 :  0  1  0  0  1
row5 :  1  1  1  1  0
row6 :  1  0  0  1  0      det = 2, all proper minors in {0,±1}  (mnTU)
```

- Every column contains the Steiner node 8, so a packing has at most one column. That column must cover both 1 and 5, so it is s0, s1 or s2.
- The resulting uncovered sets are U = {4}, {6}, {0,4,6}. Three points cannot affinely span R^3.
- The minimality hypothesis holds: rows V(T') \ {ℓ} restricted to S give a TU matrix for each leaf ℓ, so Q is integral.
- The internal rows are dominated by the Steiner node: S(1) = {s0,s1,s2,s4} ⊊ S(8) = all five columns.
- Chordal realisation (`code/leaf_cex2_graph.py`):
  - Vertices are s0..s4 plus a private simplicial vertex at each of the nodes 0, 4, 6, 1, 5.
  - The result is a 10-vertex chordal graph `I~~ASbg{?` whose clique matrix has exactly **one** mnTU submatrix, namely this A.
  - So for this graph the leaf-witness route fails for every choice of A. The graph is nevertheless not box-perfect: brute force with `boxperfect.py` finds a non-equimodular face.

### Counterexample 1 (k = 6, |L| = 4, T' not a spider)

- T' has edges 1–5, 1–6, 1–10, 6–8, 7–8, 3–8, 3–9.
- Rows are 1, 5, 6, 7, 9, 10. L = {5, 7, 9, 10}, I = {1, 6}, Σ = {8, 3}.
- Columns: s0 = {3,7,8,9}, s1 = {1,3,6,7,8,10}, s2 = {1,5,6,8,10}, s3 = {1,5}, s4 = {6,7,8}, s5 = {1,3,6,7,8,9}.
- The verification script is `code/leaf_cex1.py`. It checks:
  - det A = 2, and the matrix is exactly mnTU;
  - every leaf ℓ has rows V(T') \ {ℓ} TU.
- There are four packings: {s5}, {s3,s4}, {s2}, {s1}, with U = {5,10}, {9,10}, {7,9}, {5,9}. Every one has |U| = 2, so the affine dimension is 3 < 4.
- The obstruction: S(6) = {s1,s2,s4,s5} ⊊ S(8) = {s0,s1,s2,s4,s5}. Column s0 is never usable.
- Chordal realisation: the 6 columns plus private vertices at 5, 10, 7, 9, 6 give the 11-vertex graph `JzzxbBK\`BW?`.
  - Its clique matrix has a unique mnTU submatrix, and the leaf condition fails for it.
  - The graph is still non-box-perfect. The non-equimodular face found by brute force is exactly the face with all 6 rows of A tight over **all** 11 vertices, which is the face used in §3.
- Variants that replace the private vertex at 6 by subtrees {1,6}, {1,5,6}, {1,6,10}, {1,5,6,10} are all non-box-perfect (`data/leaf_cex1_variants.txt`).

### How often this happens

Random search over random trees and subtree families (`code/leaf_search2.py`, `code/leaf_search3.py`; k ≤ 11):

- 9,004 + 15,652 mnTU instances with I ≠ ∅ were tested (the two runs may share a few instances).
- **The Leaf Lemma failed in 136 + 236 of them, every time together with a dominated internal row.** Of these, 98 + 178 satisfy the minimality hypothesis (rows V(T') \ {ℓ} TU for each leaf ℓ).
- **It held in all 8,868 + 15,416 instances with no dominated internal row.**

---

## 2. Theorem Y (exact covers by subtrees) and the characterisation

**Setting.**

- T is a finite tree. F is a finite family of non-empty subtrees (node sets inducing connected subgraphs) of T, with repetitions allowed (members are labelled).
- For a node x, S(x) = {v ∈ F : x ∈ v}. Let I ⊆ V(T).
- An *exact cover of I* is a subfamily C ⊆ F of pairwise disjoint members such that every x ∈ I lies in a member of C. It then lies in exactly one.
- H(I) = {y ∈ R^F : Σ_{v∈S(x)} y_v = 1 for all x ∈ I}.

**Hypothesis (N).**

- (N1) S(x) ≠ ∅ for every x ∈ I.
- (N2) There are no x ∈ I and y ∈ V(T) with S(x) ⊊ S(y).

**Theorem Y.** If (N) holds, then:

- (Y1) every member of F belongs to some exact cover of I (and an exact cover exists);
- (Y2) aff{χ_C : C an exact cover of I} = H(I).

**Lemma Z.** Assume (N) holds and the statement (Y1) holds for every family on the tree T. Let p ∉ I be a node such that no x ∈ I has S(x) ⊆ S(p). Then some exact cover of I avoids p, i.e. no member of it contains p.

*Proof.*

- Add a new member * = {p} and put p into I. Check that the augmented instance satisfies (N):
  - (N1) holds because * ∈ S⁺(p) and nothing else changed.
  - For x = p: * belongs to no S⁺(y) with y ≠ p, so S⁺(p) ⊄ S⁺(y).
  - For x ∈ I and y ≠ p: nothing changed.
  - For x ∈ I and y = p: S(x) ⊊ S(p) ∪ {*} would mean S(x) ⊆ S(p), which is excluded by assumption.
- By (Y1) there is an exact cover containing *. Deleting * leaves pairwise disjoint members of F that avoid p and cover I. ∎

*Proof of Theorem Y.* Induction on |V(T)|, for all F and I at once.

**Base case: |V(T)| = 1, T = {v}.** Every member equals {v}.

- If I = {v}: the exact covers are the single members. (N1) gives F ≠ ∅. The affine hull of the unit vectors is {Σ y = 1} = H(I).
- If I = ∅: the exact covers are ∅ and the single members, whose affine hull is R^F = H(∅).

**Inductive step.** Let ℓ be a leaf of T with neighbour p.

- Let Z = {v ∈ F : v = {ℓ}} and S_0 = S(ℓ) \ Z. Every member of S_0 contains p.
- Reduced family F' = F \ Z, each member restricted to T − ℓ (still non-empty, labels kept). Then S'(x) = S(x) for every x ≠ ℓ.
- Observation (O): two members of F' that are disjoint on T − ℓ are disjoint on T, because if both contained ℓ, both would contain p.

**Case A: ℓ ∈ I and Z = ∅.**

1. S(ℓ) = S_0 ⊆ S(p), so (N2) forces S(ℓ) = S(p).
2. Set I' = (I − ℓ) ∪ {p}. The reduced instance satisfies (N): S'(p) = S(ℓ) ≠ ∅, and S(p) ⊊ S(y) would give S(ℓ) ⊊ S(y).
3. By (O) and S(ℓ) = S(p), the exact covers of I in F and of I' in F' are the same subfamilies.
4. Rows ℓ and p define the same functional, so H(I) = H'(I').
5. (Y1) and (Y2) therefore transfer directly.

**Case B: ℓ ∈ I and Z ≠ ∅.** Set I' = I − ℓ. The reduced instance satisfies (N).

1. *Exact covers of I.* They are exactly:
   - the C' ∈ 𝒞' that meet S_0 (these already cover ℓ), and
   - C' + z for C' ∈ 𝒞' with C' ∩ S_0 = ∅ and z ∈ Z.

   Here 𝒞' is the set of exact covers of I' in F', which is non-empty by induction.
2. *Claim: some C'_0 ∈ 𝒞' avoids S_0.* Trivial if S_0 = ∅. Otherwise suppose every C' meets S_0.
   - Every member through p but not ℓ lies in some C' by induction (Y1). That C' also contains an S_0 member through p, which contradicts disjointness. Hence S(p) = S_0.
   - If p ∈ I, then S(p) = S_0 ⊊ S_0 ∪ Z = S(ℓ), which violates (N2).
   - If p ∉ I, then every C' covers p. Lemma Z, applied on T − ℓ, where the induction hypothesis holds, gives x ∈ I' with S(x) ⊆ S(p) = S_0 ⊊ S(ℓ), which violates (N2).
3. *(Y1).* Members of F' are covered by induction. Each z ∈ Z lies in C'_0 + z.
4. *(Y2).* Fix z ∈ Z and let φ_z(y') = (y', (1 − y'(S_0)) e_z).
   - φ_z is affine and injective, and maps 𝒞' into 𝒞. So aff 𝒞 ⊇ φ_z(H'(I')).
   - The covers C'_0 + z and C'_0 + z' give the directions e_z − e_{z'}.
   - Since H(I) = {(y', w) : y' ∈ H'(I'), Σ_Z w = 1 − y'(S_0)}, we have H(I) = φ_z(H') + span{e_z − e_{z'}} ⊆ aff 𝒞.

**Case C: ℓ ∉ I.** The reduced instance (T − ℓ, F', I) satisfies (N).

- The exact covers are C' ∈ 𝒞', plus C' + z when C' ∩ S_0 = ∅.
- H(I) = H'(I) × R^Z.
- If Z ≠ ∅, the argument of Case B, step 2, gives some C'_0 avoiding S_0 (if p ∈ I, use (N2) with y = ℓ). This gives the directions e_z, hence aff 𝒞 = H(I), and (Y1) holds. ∎

**Converse (Proposition D).**

- If (N1) fails, there is no exact cover.
- If x ∈ I and S(x) ⊊ S(y), then no member of S(y) \ S(x) is ever used. This is because the member covering x contains y. The same holds fractionally on Q: A_x y = 1 and A_y y ≤ 1 force y_v = 0 there.

### Corollary 1 (corrected Leaf Lemma)

**Statement.** Let A be any invertible node×subtree matrix in the Leaf Lemma setting (rows on T', every column meeting T'). Assume no internal row i is dominated, i.e. there is no node x of T' with S(i) ⊊ S(x). Then the vectors {χ(U(P))} of the packings affinely span R^L.

**Proof.**

1. Packings are exactly the exact covers of I in the family {T_v ∩ T'}. These members are non-empty, since every column contains at least 2 rows.
2. By Theorem Y, the packings' affine hull is {y : A_I y = 1}.
3. Since A is invertible, y ↦ χ(U) = 1 − A_L y maps {y : A_I y = 1} onto R^L. ∎

The same argument gives (E1) for Q without any integrality assumption, because the packings lie in Q.

**Necessity (for mnTU A).**

1. Suppose S(i) ⊊ S(x). Then y_v = 0 for v ∈ S(x) \ S(i) on all of Q.
2. y_v is not constant on {A_I y = 1}: e_v = A^T u with u = (row v of A^{-1}). The vector u has all entries ±½ (A^{-1} = N/2), so it is not supported on I, because L ≠ ∅.
3. Hence dim Q < |L| and the Lemma fails.

So for mnTU A: **Leaf Lemma ⇔ (E1) ⇔ no dominated internal row.**

Special case |I| = 1 (an elementary direct proof was found first):

- Singletons {v}, v ∈ S(r), and pairs {v,u} with u ∉ S(r) disjoint from T_v give linear rank k.
- If such a v does not exist for some u, Helly's property gives a node x with S(x) ⊇ S(r) ∪ {u}.

### Corollary 2 (generalised Leaf Lemma)

**Statement.** Let D be the set of dominated internal rows. For R = L ∪ J with J ⊇ D, the R-packings have uncovered vectors that affinely span R^R. Here an R-packing is a set of pairwise disjoint columns covering every row outside R exactly once.

**Proof.** Apply Theorem Y with I \ J. ∎

Checked on all 136 failing instances (`code/leaf_check_LD.py`).

---

## 3. Consequence: non-TU clique matrix ⇒ not box-perfect (chordal G)

**Theorem C.** Let G be chordal with clique tree T, and suppose its clique matrix B is not TU. Then G is not box-perfect.

**Proof.**

1. *Setting.* Take any mnTU submatrix A = B[rows, S]. Its rows are maximal cliques K_1..K_k, which are nodes of T. Put F_A = {x ∈ STAB(G) : x(K_i) = 1, i = 1..k}. G is perfect, so STAB(G) is the clique polytope, and F_A is a face.
2. *Vertices of F_A are exact covers.* Represent each vertex u of G by its subtree T_u = {cliques containing u}. Then:
   - a set X is stable iff its subtrees are pairwise disjoint;
   - |X ∩ K_i| = 1 iff node i is covered exactly once.

   So the vertices of F_A are exactly the exact covers of I = {K_1..K_k} by the family F = {T_u : u ∈ V(G)}.
3. *Hypothesis (N) holds.* For every node x of T, S(x) = K_x. Maximal cliques are non-empty and pairwise incomparable.
4. *Affine hull.* By Theorem Y, F_A ≠ ∅ and aff F_A = {x : M x = 1}, where M = B[rows, V(G)] (k × n, full row rank since it contains A). Hence M is a face-defining matrix of F_A.
5. *M is not equimodular.*
   - The minor on columns S is det A = ±2.
   - Let ℓ be a leaf of the Steiner tree T' of the rows and p its neighbour in T'. Take t ∈ K_ℓ \ K_p, which exists because these are distinct maximal cliques.
   - T_t is connected, contains ℓ and avoids p, so it lies on ℓ's side of the edge ℓp. Every other row lies on p's side. So column t of M is e_ℓ.
   - By Cramer's rule and A^{-1} = N/2, the minor on S − v + t equals ±(N e_ℓ)_v = ±1 ≠ 0.
   - Maximal minors of absolute value 2 and 1 mean M is not equimodular.
6. *Conclusion.* By Chervet–Grappe–Robert (a polyhedron is box-TDI iff each face has an equimodular face-defining matrix; equimodularity does not depend on which face-defining matrix is chosen), STAB(G) is not box-TDI. Hence G is not box-perfect. ∎

(More generally, any vertex meeting an odd number of the rows gives an odd nonzero minor.)

With Cameron (TU ⇒ box-perfect): **a chordal graph is box-perfect iff its clique matrix is TU.**

**Computational confirmation** (`code/leaf_face_check.py`, `code/leaf_face_check2.py`, the latter using the `boxperfect.py` machinery):

- For every mnTU submatrix of every connected non-TU chordal graph on n ≤ 8 vertices (1 + 12 + 197 submatrices for n = 6, 7, 8):
  - F_A has dimension n − k;
  - the tight-constraint row basis has rank k and is **not** equimodular.
- The same holds for the 10- and 11-vertex counterexample graphs above.
- It also holds on 438 larger random chordal graphs (n up to ~20) built from the mnTU instances, including 6 where the Leaf Lemma failed (`code/leaf_face_random2.py`).
- **n = 9 (exhaustive): all 3,551 mnTU submatrices of all 1,868 connected non-TU chordal graphs on 9 vertices pass** (rank k, not equimodular). See `data/leaf_face_check2_9.txt`.

What the coordinator should double-check:

- the exact wording of the CGR theorem: "face-defining matrix" means a full-row-rank M with aff F = {x : Mx = d};
- the definition of box-perfect used (the clique system is TDI for perfect G, so box-TDI system ⇔ box-TDI polyhedron).

---

## 4. Other findings

- **(E2) as stated is too strong.** In 38 of the 184 instances with I ≠ ∅ from the first search run (`data/leaf_search_2.txt`), strict feasibility of (E2) failed. Examples with the Lemma true (`code/leaf_search.py`, first run) show a Steiner node lying in every packing while its row A_σ equals an internal row. The correct reduction (with Q integral) is:
  - (a) every column lies in some packing, and
  - (b') every Steiner σ whose row is not affinely implied by A_I y = 1 is avoided by some packing.
- **Conjecture W is false even with I ≠ ∅ and the minimal choice.** Example in `data/leaf_search2_a.txt`: k = 8, wL = [2,2,2,4,4], wI = [4,6,6]. Over the final data, W failed in 94 non-dominated instances, all with |L| ≥ 4, and held in all 15,322 non-dominated instances with |L| = 3.
- **What does hold for |L| = 3** (observed, not proved, and not needed any more):
  - every non-dominated instance satisfies W, so y* = ¼·1 and the four parity packings partition S;
  - the shapes for k = 4, 5, 6, 7 reduce to 1, 1, 3 and 2 matrix classes;
  - the k = 5 class is the coordinator's matrix 11110/11101/11000/10010/01001.
- **Not every T' is a spider:** 29 non-dominated instances with |L| = 4 or 5 had non-spider T'.

## 5. Files

- `code/leaf_lib.py`: generators, mnTU shrinking, packings, LP.
- `code/leaf_search.py`, `code/leaf_search2.py`, `code/leaf_search3.py`: random searches. Logs and instances are in `data/leaf_search*.txt` and `data/leaf_inst_*.jsonl`.
- `code/leaf_cex1.py`, `code/leaf_cex1_graph.py`, `code/leaf_cex1_variants.py`, `code/leaf_cex2_graph.py`: the counterexamples and their graphs.
- `code/leaf_conjX.py`, `code/leaf_conjY.py`, `code/leaf_thmY_test.py`: tests of Theorem Y on general trees and families (no mnTU). Results:
  - the existence part was tested on 214,964 random non-dominated instances with no failure;
  - (Y1) and (Y2) were tested on 6,904 non-dominated instances (duplicates allowed) with no failure;
  - in dominated instances, Y1 failed every time.
- `code/leaf_check_LD.py`: Corollary 2 check.
- `code/leaf_face_check.py`, `code/leaf_face_check2.py`, `code/leaf_face_random*.py`: Theorem C checks.
- `data/leaf_face_check2_9.txt`: n = 9 exhaustive run of `leaf_face_check2.py`: graphs = 1868, faces = 3551, rank == k: 3551, not equimodular: 3551.
