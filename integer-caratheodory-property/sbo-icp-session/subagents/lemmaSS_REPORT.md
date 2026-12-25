# Lemma SS (split saturation): report of the Lemma-SS agent

**Status.** Lemma SS is **not proved** in general. This report establishes:

1. **Theorem 1 is correct.** I re-checked every step. There is one small gap, in the derivation of (SS′), and it is filled below (§1.2). The duality step is now a proved lemma rather than a computer check. It holds for any two saturated sublattices; the hypothesis A ∩ B = 0 is not needed (§1.3).
2. **New reformulations** (§2). Lemma SS depends only on the lattice polytope Q and the coordinate e. There is an equivalent covering form; a two-graph form (cycle lattices of two bipartite graphs); a mod-ℓ form; a factorisation D(p) = K₁ ∩ K₂ into single-matroid decomposition polytopes; and an exact criterion for the case where M₂ is a partition matroid ("rainbow criterion").
3. **Proved cases** (§3, full proofs):
   - every vertex of D(p) that is a vertex of K₁ or K₂ is good;
   - **both matroids laminar** (this includes partition matroids and direct sums of uniform matroids): every vertex is good. The same holds for **M₂ uniform with M₁ arbitrary** (the single-matroid case);
   - **M₂ = U_{1,S} ⊕ U_{r−1,E∖S}, M₁ arbitrary** (the setting of Theorem C): every vertex at every e ∈ S is good;
   - **unimodular vertex configurations** (for example the rank-2 rainbow case): every vertex is good;
   - **rigid splits** in any dimension: if p ∈ relint Q, Q is IDP and D(p) is a single point, then that point is good;
   - **dim Q ≤ 3** (Theorem 4): for every 2-normal 0/1 polytope of dimension ≤ 3, every fractional e has a good vertex, and the lexicographic form holds as well. So Lemma SS, in all its forms, holds for every Q ∈ 𝒞 with dim Q ≤ 3. Examples are the rank-3 rainbow case with three pairs, and any pair with dim P ≤ 3. Exactly one input is used: one degree-2 lattice point, via Davies–McDiarmid. This is where IDP/SBO enters.
4. **Counterexamples** (§4, exact rational data):
   - **The lexicographic form of Lemma SS is false.** So is the stronger "every fractional e has a good vertex" form, **for an SBO pair**. Take M₁ an explicit SBO matroid of rank 4 on 8 elements and M₂ = the partition matroid {a_i,b_i}. Then P is 4-dimensional. At an explicit p, the split at e = a₁ has exactly two vertices, and both have index 2. Lemma SS itself still holds at that p, through other elements e.
   - A second SBO example (11 elements, a 4-dimensional face) shows that lexmax and lexmin can both be bad even when good vertices exist at that e. This holds in the identity order, the reversed order, and half of all coordinate orders.
   - For general IDP 0/1 polytopes, the every-e form fails in dimensions 4 and 5, with indices 2, 3 and 4.
5. **Where SBO/IDP must enter** (§5). The choice of the vertex at a fixed e cannot carry the proof: at e = a₁ in Example A **no** vertex of D(p) is good. A strong-base-ordering uncrossing argument at the lexicographic vertex (item 3 of the brief) is therefore impossible as stated. Any proof must choose e. No counterexample to Lemma SS itself (the "some e, some vertex" form) was found anywhere:
   - SBO pairs;
   - IDP 0/1 polytopes in the 4-, 5- and 6-cubes. In the 6-cube, the 8 failures found were all checked exactly and all are non-IDP.

Throughout, "**good**" means L₀ + L₁ = Z^{E′} ∩ (T₀ ⊕ T₁), equivalently index 1; "bad" means index > 1. Scripts are in `/private/tmp/claude-501/s/818939804822/scratchpad/w2/` (listed in §6).

---------------------------------------------------------------------------------------------------

## 0. Notation

- Q ∈ 𝒞, p ∈ Q, and e with t = p_e ∈ (0,1). E′ = E − e.
- F₀ = Q ∩ {x_e=0} and F₁ = Q ∩ {x_e=1}.
- D(p) = {(q₀,q₁) ∈ F₀×F₁ : (1−t)q₀ + tq₁ = p}.
- G_i is the minimal face of F_i containing q_i, T_i is its tangent space (inside R^{E′}), and L_i = Z^{E′} ∩ T_i.
- For a vertex, Z₀ and Z₁ are the zero sets of q₀ and q₁, and W = E′ ∖ (Z₀ ∪ Z₁).
- π_j^0 is the block partition of a maximal chain of tight sets of q₀ in N_j∖e, and π_j^1 is the same for q₁ in N_j/e. Here Q = B(N₁) ∩ B(N₂) with N_j direct sums of minors of M_j.

**Fact V.** (q₀,q₁) ∈ D(p) is a vertex iff T₀ ∩ T₁ = 0. If T₀ ∩ T₁ = 0, there is at most one point of D(p) in relint G₀ × relint G₁.

*Proof.* If 0 ≠ v ∈ T₀ ∩ T₁, then (q₀ ± εtv, q₁ ∓ ε(1−t)v) ∈ D(p). Conversely, the minimal face of D(p) containing (q₀,q₁) is D(p) ∩ (G₀×G₁). Its tangent space is {(a,b) ∈ T₀×T₁ : (1−t)a+tb=0} ≅ T₀ ∩ T₁. ∎

## 1. Re-check of Theorem 1

### 1.1 The steps

All steps are correct.

- **Faces in the class.** Every face of P = B(M₁) ∩ B(M₂) is the intersection of a face of B(M₁) with a face of B(M₂). A face of a matroid base polytope is the base polytope of a direct sum of minors. SBO is closed under minors and direct sums. So 𝒞 is closed under faces.
- **The faces F_i and G_i.** F₀ and F₁ are proper faces, since x_e is not constant on Q. G_i is a face of F_i, so G_i ∈ 𝒞 and dim G_i < dim Q. The induction hypothesis therefore applies to G_i. Vertices of Q are exactly its 0/1 points (Edmonds).
- **Saturation of Λ(σ₀)+Λ(σ₁).** Let D_i be the direction space of σ_i, so D_i ⊆ T_i. Take v ∈ Z^{E′} ∩ (D₀ ⊕ D₁). Then v ∈ Z ∩ (T₀ ⊕ T₁) = L₀ + L₁ by Lemma SS, say v = u₀ + u₁ with u_i ∈ L_i. Since T₀ ∩ T₁ = 0, the decomposition along T₀ ⊕ T₁ is unique. Hence u_i equals the D_i-component, so u_i ∈ Z ∩ D_i = Λ(σ_i). ✓
- **The simplex S = conv(σ₀ ∪ σ₁).** Its direction space is D₀ ⊕ D₁ ⊕ R(b₀−a₀), where b₀ − a₀ has e-coordinate 1. This gives affine independence. Now let v be an integral vector in that span. It has v_e ∈ Z, and v − v_e(b₀−a₀) is integral in D₀ ⊕ D₁. So it lies in Λ(σ₀)+Λ(σ₁), which is generated by edge vectors of S. ✓ So S is a saturated simplex containing p.
- **Lemma 0.** w − kv₀ ∈ Λ(S) = Z⟨v_i − v₀⟩. The coordinates kλ_i are unique, hence integral. ✓

### 1.2 The gap in (SS′), filled

The note goes from "the tight sets span the same lattice as the chain blocks" straight to "T_i^⊥ ∩ Z^{E′} is spanned by the blocks and the zero unit vectors". That second step also needs the integer row span to be **saturated** in its real span. This is true, for the following reason.

The rows are the block indicators of two partitions of E′ (one per matroid), each element lying in exactly one block of each, plus some unit vectors. That matrix is the transpose of a bipartite incidence matrix with unit rows appended, so it is totally unimodular (TU). For a TU matrix A, (R^m A) ∩ Z^n = Z^m A. To see this, let z = yA be integral. The polytope {y′ : y′A = z, ⌊y⌋ ≤ y′ ≤ ⌈y⌉} is nonempty, bounded and TU-defined with integral right-hand side, so it has an integral vertex.

T_i^⊥ is the real span of the tight rows, since aff G_i = {tight equalities}. So T_i^⊥ ∩ Z^{E′} = R_i, the integer span of the blocks of π_1^i, π_2^i and the units of Z_i.

### 1.3 Duality lemma (proof; replaces the 2,837-case check)

**Lemma D.** Let A, B ⊆ Z^n be saturated sublattices, and write X^⊥ = {y ∈ Z^n : y·X = 0}. Then sat(A+B)/(A+B) ≅ sat(A^⊥+B^⊥)/(A^⊥+B^⊥). No hypothesis A ∩ B = 0 is needed.

*Proof.*
1. Since A and B are saturated, Z^n/A and Z^n/B are free. Let φ: Z^n → Z^n/A ⊕ Z^n/B be x ↦ (x+A, x+B).
2. The map (x+A, y+B) ↦ x−y+(A+B) is onto Z^n/(A+B), and its kernel is im φ. Indeed, if x−y = a+b, then (x+A, y+B) = φ(x−a). So coker φ ≅ Z^n/(A+B), whose torsion is sat(A+B)/(A+B).
3. Dually, Hom(Z^n/A, Z) = A^⊥, and φ^*: A^⊥ ⊕ B^⊥ → Z^n is (α,β) ↦ α+β. So coker φ^* = Z^n/(A^⊥+B^⊥), whose torsion is sat(A^⊥+B^⊥)/(A^⊥+B^⊥).
4. An integer matrix and its transpose have the same Smith normal form, so the two torsion groups are isomorphic. ∎

Apply this with A = L₀ and B = L₁ in Z^{E′}, so that A^⊥ = R₀ and B^⊥ = R₁. Since T₀ ∩ T₁ = 0, we have T₀^⊥ + T₁^⊥ = R^{E′}. So the vertex is good iff R₀ + R₁ = Z^{E′}, which is (SS′). ✓

`t1.py` checks the duality numerically. It compared the direct SS′ index with the dual index from `splitlat.py` on 1,164 exact vertices and found no disagreement.

### 1.4 Free reductions (used below)

- **(R1) Geometric nature.** D(p), G_i, T_i and L_i depend only on the lattice polytope Q ⊆ R^E and the coordinate e. Lemma SS is a statement about 0/1 polytopes with coordinate splits. The matroids enter only through which polytopes occur.
- **(R2) Reduction to the relative interior.** If p ∈ relint Q′ for a face Q′ of Q, then D_Q(p) = D_{Q′}(p) and the faces G_i are the same. So it suffices to treat p ∈ relint Q.
- **(R3) Strict interiority in both polytopes.** If p ∈ relint Q, replace N_j by the matroid of the minimal face of B(N_j) containing p. That face contains Q, and the new matroid is still a direct sum of minors of M_j. Remove loops and coloops, which are fixed coordinates. Then 0 < p < 1, and the only tight sets of p in N_j are unions of components of N_j.
  - Consequence: if X ⊆ E′ is tight both for q₀ in N_j∖e and for q₁ in N_j/e, then X or X+e is a union of components. The proof compares p(X) with r(X) when e ∉ cl X, and p(X+e) with r(X+e) when e ∈ cl X.
- **(R4) Complementation.** The map x ↦ 1−x sends (M₁,M₂) to (M₁*,M₂*), swaps F₀ and F₁, and preserves all lattices. SBO is closed under duality.

## 2. Reformulations

### 2.1 Covering form

For p ∈ relint Q, the vertices of D(p) are in bijection with the pairs (G₀,G₁) of faces of F₀, F₁ such that T₀ ∩ T₁ = 0 and p ∈ relint conv(G₀ ∪ G₁). This follows from Fact V and the uniqueness of t = p_e.

So Lemma SS for Q is equivalent to
  relint Q ⊆ ⋃_e ⋃_{good (G₀,G₁) at e} relint conv(G₀ ∪ G₁).

For generic linear c on q₁, the c-optimal vertices give a regular "Cayley" subdivision of Q into joins conv(G₀ ∪ G₁). If, for some e and c, every cell is good, then induction gives a unimodular triangulation of Q.

### 2.2 Two-graph form

Put D(p) = K₁ ∩ K₂, with K_j = {(q₀,q₁) ∈ B(N_j∖e) × B(N_j/e) : (1−t)q₀ + tq₁ = p}, the decomposition polytope of one matroid. At a vertex v of D(p), let τ_j = T_0^{(j)} ∩ T_1^{(j)}. This is the tangent space of the minimal face of K_j at v. It equals the **cycle space of the bipartite graph H_j**, defined as follows: its vertices are the blocks of π_j^0 and of π_j^1, restricted to W, and each f ∈ W is an edge joining its π_j^0-block to its π_j^1-block.

**Proposition 2.1.**
- (a) v is a vertex iff cyc_R(H₁) ∩ cyc_R(H₂) = 0.
- (b) v is good iff cyc_Z(H₁) + cyc_Z(H₂) is saturated. Equivalently, the four partitions together with the units of Z₀ ∪ Z₁ generate Z^{E′}.
- (c) v is bad iff there are a prime ℓ and 0 ≠ y ∈ F_ℓ^W with y(B ∩ W) = 0 for every block B of the four partitions. For ℓ = 2 this says: there is a nonempty Y ⊆ W that meets every block in an even number of elements, i.e. Y is an Eulerian subgraph of both H₁ and H₂.

*Proof.*
- (a) T₀ ∩ T₁ = τ₁ ∩ τ₂.
- (b) The lattice Λ_j generated by the blocks of π_j^0, π_j^1 and the units is TU-generated, as in §1.2. So Λ_j = Z ∩ τ_j^⊥. Then apply Lemma D to Z∩τ₁ and Z∩τ₂.
- (c) Λ = Λ₁ + Λ₂ has full rank. If Λ ≠ Z^{E′}, the finite group Λ*/Z^{E′} has an element y/ℓ of prime order. ∎

All bad vertices observed for SBO pairs have index 2. For abstract pairs of bipartite graphs, indices 3 and 4 also occur (`twograph.py`: 12 cases of index 3 among 8,212 full-rank random instances). So whether only index 2 occurs for SBO pairs is a genuine question.

### 2.3 Rainbow criterion (M₂ a partition matroid; fully general by doubling)

Let N₂ have capacity-1 blocks S₁, …, S_r. Then τ₂ = {v on W : v(S_i ∩ W) = 0 for all i}. Define ψ: Z^W → Z^I by ψ(c) = (c(S_i ∩ W))_i, where I is the set of blocks meeting W.

**Proposition 2.2.** A vertex is good iff ψ(cyc_Z(H₁)) is a saturated sublattice of Z^I. Here ψ is injective on cyc_R(H₁) by the vertex condition.

*Proof.*
1. ψ is onto Z^I and ker ψ_R = τ₂.
2. ψ(Z ∩ (τ₁⊕τ₂)) = Z^I ∩ ψ(τ₁). To see this, lift an integral target ψ(c), c ∈ τ₁, to any integral v with ψ(v) = ψ(c). Then v − c ∈ τ₂.
3. Both Z∩(τ₁⊕τ₂) and Z∩τ₁ + Z∩τ₂ contain ker ψ ∩ Z = Z∩τ₂.
4. So the two lattices coincide iff their ψ-images do. ∎

In words: a vertex is bad exactly when some combination of the exchange cycles of the N₁-graph changes every block sum by a multiple of ℓ, without being an integral combination of cycles that do so.

**Corollary 2.3 (two capacity-1 blocks).** Let M₂ = U_{1,S₁} ⊕ U_{1,S₂} ⊕ U_{r−2,R} and split at e ∈ S₁. Then D(p) = K₁′ ∩ {y(S₂) = t}, where y = tq₁ and K₁′ = K₁ ∩ {y_{S₁−e} = 0} is a face of K₁. Every vertex of D(p) is one of the following:
- a vertex of K₁′, which is good (Prop. 3.1); or
- the crossing of an edge of K₁′ with the hyperplane y(S₂) = t. Such a vertex is good **iff |c(S₂)| = 1**, where c is the primitive direction of the edge (an alternating cycle of H₁). We always have c(S₂) ≠ 0.

*Proof.* The N₂-constraints reduce to q₁|_{S₁−e} = 0 and q₁(S₂) = 1. Apply Prop. 2.2 with I = {S₂, R}. Then cyc(H₁) = Rc, c(W) = 0 and ψ(c) = c(S₂)(1,−1). The lattice ψ(Z∩(τ₁⊕τ₂)) is Z(1,−1), by the lifting argument above. ∎

This is a precise reduction but **not a proof** of the two-block case. Bad crossings do occur, but in the tests some vertex at the same e was always good. `twoblock.py` ran 939 random SBO M₁ (transversal or sparse paving) and 9,517 splits at e ∈ S₁ ∪ S₂, finding 37,216 vertices. Of these, 32 were bad; 24 splits had a bad vertex, and 0 splits had all vertices bad. To finish, one would need to show that some edge of K₁′ crossing level t has |c(S₂)| = 1, or that a vertex of K₁′ lies on the level. I could not prove this.

## 3. Proved cases

**Proposition 3.0 (TU certificate).** Let 𝓡 ⊆ R₀ + R₁ be a set of integer rows whose real span is R^{E′} and whose matrix is TU. Then the vertex is good.

*Proof.* A TU matrix of full column rank n has an n×n submatrix of determinant ±1, so Z𝓡 = Z^{E′}. Hence R₀ + R₁ = Z^{E′}. ∎

**Proposition 3.1 (vertices of a factor).** If v is a vertex of K₁ (or of K₂), then v is good. Equivalently: if H₁ or H₂ is a forest.

*Proof.* τ₁ = 0, so Λ₁ = Z∩τ₁^⊥ = Z^{E′}, by Prop. 2.1(b). ∎

**Theorem 3.2 (laminar pairs; every vertex good).** Suppose N₁ and N₂ are laminar matroids, i.e. I is independent iff |I ∩ L| ≤ c_L for all L ∈ ℒ_j, with ℒ_j a laminar family. Then every vertex of D(p), at every e, is good. This covers direct sums of uniform matroids and two partition matroids. The case M₂ uniform with M₁ arbitrary (the single-matroid case) is not laminar on the M₁ side; it is handled by the remark below the proof.

The class of laminar matroids is closed under minors and direct sums, so by Theorem 1 such pairs have a WUC. These pairs are gammoids, so ICP was already known (GR Thm 11); the point is that the method works here.

*Proof.*
1. {x ∈ [0,1]^E : x(L) ≤ c_L} is TU-defined and integral, with integer points exactly the independent sets. So B(N_j) is its face x(E) = r.
2. N∖e and N/e are laminar on the family ℒ′ = {L−e}, with capacities c_L and c_L − [e∈L] respectively.
3. Hence the affine hull of each face G_i is cut out by tight members of ℒ₁′ ∪ ℒ₂′, unit rows and E′. These form two laminar families plus units, which is TU.
4. The rows lie in R₀ + R₁, and they span T₀^⊥ + T₁^⊥ = R^{E′}. Apply Prop. 3.0. ∎

*Remark (single matroid).* If M₂ = U_{r,n} and M₁ is arbitrary, the only N₂-rows are E′ and the singletons where q_i = 1. These are already among the N₁-chain rows. So the rows are two chains plus units (TU), and every vertex is good.

**Theorem 3.3 (one capacity-1 block; M₁ arbitrary).** Let M₂ = U_{1,S} ⊕ U_{r−1,E∖S}, and let e ∈ S be fractional. Then every vertex of D(p) is good. Together with the single-matroid remark, this gives Lemma SS, and so a WUC, for all faces of B(M) ∩ {x(S) = 1}, for every matroid M. This recovers and strengthens Theorem C of proof_REPORT. SBO is not used. By (R4) the same holds for U_{|S|−1,S} ⊕ U_{r−|S|+1,E∖S}.

*Proof.* Let Λ₁ be the TU-generated lattice of the N₁-blocks and the units. The N₂-rows are as follows:
- 1_{S−e}, which is a sum of units because S−e ⊆ Z₁;
- 1_{E−S} = 1_{E′} − 1_{S−e};
- singletons where q_i = 1, which are N₁-tight and hence blocks;
- for q₀, sets of the form (supp ∩ block) ∪ (zeros), which also lie in the span.

So R₀ + R₁ = Λ₁. Λ₁ is saturated (TU) of full rank, hence Λ₁ = Z^{E′}.

For faces: a face of this class has N₂ equal to a direct sum of minors of U_{1,S} ⊕ U_{r−1,E∖S}. Either some s ∈ S is fixed to 1 (single matroid), or the block is still U_{1,S′}. Lemma SS needs only one e. If no e ∈ S is fractional, then p_s = 1 for some s ∈ S, and the minimal face is a single-matroid polytope. ∎

**Proposition 3.4 (unimodular configurations).** Suppose every subset S of the vertex set of Q satisfies Z⟨S − s₀⟩ = Z^E ∩ span(S − s₀). Then every vertex of every D(p) is good. Example: Q ⊆ Δ_a × Δ_b, i.e. rank-2 rainbow (two capacity-1 blocks covering E after contracting the singleton blocks), for **any** M₁. Its vertices e_i + e_j are columns of a bipartite incidence matrix.

*Proof.* Take S = vert G₀ ∪ vert G₁. Then Z⟨S−a₀⟩ = L₀ + L₁ + Z(b₀−a₀) and Z∩span(S−a₀) = Z∩(T₀⊕T₁) + Z(b₀−a₀). Intersect both with {x_e = 0}. For Δ_a×Δ_b, every set of columns of a TU matrix generates a saturated lattice. The difference lattice is then cut out from it by the integral functionals x_e and x(S_a). ∎

**Proposition 3.5 (relative interiors; rigid splits; any dimension).** Let Q be a 0/1 polytope, p ∈ relint Q, and 0 < p_e < 1.
- (a) D(p) meets relint F₀ × relint F₁, and dim D(p) = dim(T(F₀) ∩ T(F₁)).
- (b) If D(p) is a single point, then G_i = F_i, T(F₀) ∩ T(F₁) = 0 and Q = conv(F₀ ∪ F₁).
- (c) **(Lemma B)** Suppose Q = conv(G₀ ∪ G₁) with G₀ ⊆ {x_e=0}, G₁ ⊆ {x_e=1}, T₀ ∩ T₁ = 0, and L₀ + L₁ not saturated. Then Q is **not IDP**.
- (d) Hence, if Q is IDP and D(p) is a single point, that point is good.

*Proof.*
- (a) Write p = Σ_v λ_v v with every λ_v > 0. This is possible because p ∈ relint Q: put p′ = p + ε(p − b) ∈ Q, where b is the barycentre of the vertices; then p is a positive combination of p′ and b. Splitting by level gives (q₀′, q₁′) ∈ D(p) with q_i′ ∈ relint F_i. Near this point, D(p) is the affine set {(q₀′+a, q₁′−(1−t)a/t) : a ∈ T(F₀) ∩ T(F₁)}, intersected with F₀ × F₁.
- (b) By (a), the unique point lies in relint F₀ × relint F₁, so G_i = F_i. All vertices of Q lie at levels 0 and 1, so Q = conv(F₀ ∪ F₁).
- (c) The integer points of 2mQ at level x_e = m are the points of m a₀ + m b₀ + Λ′ that lie in mG₀ + mG₁, where Λ′ = Z∩(T₀⊕T₁). Any sum of 2m vertices with m at each level lies in m a₀ + m b₀ + L₀ + L₁. For m large, mG₀ + mG₁ contains a ball larger than a fundamental domain of L₀+L₁, so it meets every coset of L₀+L₁ in Λ′. Pick a coset other than L₀+L₁ itself. Its point z ∈ 2mQ ∩ Z^E is not a sum of 2m vertices.
- (d) follows from (b) and (c). ∎

**Theorem 4 (dimension ≤ 3).** Let Q ⊆ R^E be a 0/1 polytope with dim Q ≤ 3 that is **2-normal**, i.e. every point of Z^E ∩ 2Q is a sum of two vertices. Let p ∈ relint Q and 0 < p_e < 1. Then D(p) has **at most one bad vertex**, and if D(p) is a single point that point is good. Consequently, for **every** fractional e, D(p) has a good vertex, and for every ordering of E at least one of lexmax and lexmin is good.

*Proof.*

**Step 0: a bad vertex is a pair of edges with equal support.** We have dim(T₀ ⊕ T₁) ≤ dim Q − 1 ≤ 2, because T₀ ⊕ T₁ ⊕ R(b−a) ⊆ T(Q). A vertex with T₀ = 0 or T₁ = 0 is good. So a bad vertex needs dim Q = 3 and G₀ = [A₀,B₀], G₁ = [A₁,B₁] edges. Put u = χ_{B₀} − χ_{A₀} and w = χ_{B₁} − χ_{A₁}; these are independent vectors in {0,±1}^{E′}, and their 2×2 minors lie in {0,±1,±2}.
- If some f has u_f ≠ 0 = w_f, then the minor at (f,g), for g ∈ supp w, equals ±1. So badness forces supp u = supp w =: U.
- Then all minors are even, the index is 2, and h := (u+w)/2 = u|_{U₊} is integral. Here U₊ = {u = w} and U₋ = {u = −w}. Both are nonempty, since u ≠ ±w.

**Step 1: the 0/1 points of aff Q.**
- Z^E ∩ T(Q) = Zh + Zu + Z(χ_{A₁}−χ_{A₀}). (Z∩span(u,w) has index 2 over Zu+Zw and contains h.)
- A level-0 lattice point is A₀ + αh + βu. Off U it equals A₀. On U₊ it equals A₀ + (α+β)u, and on U₋ it equals A₀ + βu. Since A₀ + u = B₀ is 0/1, the point is 0/1 iff α+β, β ∈ {0,1}.
- So the level-0 0/1 points are A₀, B₀, X = A₀ + u|_{U₊} and Y = A₀ + u|_{U₋}, forming a parallelogram P₀ with diagonals [A₀,B₀] and [X,Y].
- In the same way, using w = u on U₊ and w = −u on U₋, the level-1 points are A₁, B₁, X′ = A₁ + u|_{U₊} and Y′ = A₁ − u|_{U₋}. They form a parallelogram P₁ with diagonals [A₁,B₁] (direction w) and [X′,Y′] (direction u).
- F_i ⊆ P_i, and Q is lattice-equivalent to a subpolytope of the unit 3-cube, with e a cube coordinate.

**Step 2: at most one bad vertex.**
- Edge directions of P₀ and P₁: the sides are ±u|_{U₊} (support U₊) and ±u|_{U₋} (support U₋); the diagonals are u, −w for P₀ and w, u for P₁ (support U).
- A bad pair consists of two independent edges with the same support. So it is ([A₀,B₀],[A₁,B₁]) or ([X,Y],[X′,Y′]).
- A 0/1 polygon F₀ ⊆ P₀ has at most one diagonal of P₀ as an edge. If it contained both diagonals it would be P₀, which has neither as an edge. The same holds for F₁.
- So at most one bad face pair exists, and by Fact V at most one bad vertex.

**Step 3: a single point is good.** Suppose D(p) = {(q₀,q₁)} is bad, with G₀ = [A₀,B₀] and G₁ = [A₁,B₁].
- If F₀ ≠ G₀, then F₀ is a triangle with edge [A₀,B₀], and for one sign σ the direction σw points into F₀ from relint[A₀,B₀]. Then (q₀ + sσw, q₁ − s(1−t)σw/t) ∈ D(p) for small s > 0, a contradiction. So F₀ = G₀, and similarly F₁ = G₁.
- Hence Q = conv{A₀,B₀,A₁,B₁}.
- Then z = (χ_{A₀}+χ_{B₀}+χ_{A₁}+χ_{B₁})/2 is integral: on U each pair contributes 1, and off U we have χ_{A₀} = χ_{B₀} and χ_{A₁} = χ_{B₁}. Also z ∈ 2Q and z_e = 1.
- Any sum of two vertices equal to z must be χ_{A₀ or B₀} + χ_{A₁ or B₁}. Each of the four choices forces u = ±w. This contradicts 2-normality.

**Step 4: the lexicographic vertices.** Lexmax and lexmin of q₁ coincide only if q₁ is constant on D(p). Since q₁ determines q₀, that means D(p) is a point. ∎

*Corollary 4.1.* Lemma SS holds for every Q ∈ 𝒞 with dim Q ≤ 3, for every fractional e and with the lexicographic rule. These Q are IDP by Davies–McDiarmid, and (R2) reduces to relint of the minimal face, which lies in 𝒞 with dim ≤ 3. Examples:
- every SBO pair with dim P ≤ 3;
- the rainbow case with at most three capacity-1 pairs and the remaining blocks singletons, i.e. M₁ of rank 3 on six elements with the pairing partition; here Q lies in a 3-cube;
- every face of dimension ≤ 3 of any SBO pair.

The only polytopes in the 3-cube where Lemma SS fails are the two even/odd tetrahedra. An exhaustive check of all 151 full-dimensional subsets of {0,1}³ agrees (`georun.py 3 all`).

## 4. Counterexamples

### 4.1 Example A: an SBO pair on 8 elements where every vertex at e = a₁ is bad

E = {a₁,a₂,a₃,a₄,b₁,b₂,b₃,b₄}.

- **M₂** is the partition matroid with blocks {a_i,b_i}, i = 1..4. It is SBO.
- **M₁** has rank 4. Its 22 non-bases (the other 48 four-sets are bases) are:
  `a1a2a3a4 a1a2a3b1 a1a2a3b2 a1a2a3b3 a1a2a3b4 a1a2b2b3 a1a2b2b4 a1a2b3b4 a1a3b2b3 a1a3b2b4 a1a3b3b4 a1a4b2b3 a1b1b2b3 a1b2b3b4 a2a3b2b3 a2a3b2b4 a2a3b3b4 a2a4b3b4 a2b1b3b4 a2b2b3b4 a3a4b1b2 a3b2b3b4`.
  - It has three 3-point lines: a₁a₂a₃, a₁b₂b₃ and a₂b₃b₄.
  - It was found with z3 (`z3rain.py`). I then checked independently by brute force (`verA.py`) that it satisfies the basis exchange axiom and is **strongly base orderable**, checking all ordered pairs of bases.
- **Common bases** (8): b₁b₂b₃b₄, b₁b₂b₃a₄, b₁b₂a₃b₄, b₁a₂b₃a₄, b₁a₂a₃b₄, b₁a₂a₃a₄, a₁b₂a₃a₄, a₁a₂b₃a₄. In cube coordinates x_i = x_{a_i}, these are the points V_A = {0000, 0001, 0010, 0101, 0110, 0111, 1011, 1101}. P is 4-dimensional and IDP. IDP was also checked exactly in degrees ≤ 3 (`idpexact.py`).
- **The point.** p_{a·} = (10/23, 25/43, 20/39, 24/37) and p_{b_i} = 1 − p_{a_i}. Its minimal face is P itself (dimension 4).
- **The split at e = a₁** (equivalently b₁):
  - F₁ is the edge [A,B], with A = a₁b₂a₃a₄ and B = a₁a₂b₃a₄. Its direction is w = e_{a₂} − e_{a₃} − e_{b₂} + e_{b₃}.
  - F₀ is the 3-cube (in a₂,a₃,a₄) minus the two antipodal points 011 and 100. Its two "cut" facets are parallel:
    - x_{a₂} + x_{b₃} + x_{b₄} ≤ 2 (the line a₂b₃b₄), tight at b₁b₂b₃b₄, b₁a₂b₃a₄, b₁a₂a₃b₄;
    - x_{a₃} + x_{a₄} + x_{b₂} ≤ 2 (the circuit a₃a₄b₁b₂, since b₁ is in every base of F₀), tight at b₁b₂b₃a₄, b₁b₂a₃b₄, b₁a₂a₃a₄.
  - D(p) is a segment: q₁ = (1−λ)A + λB, with λ ∈ [413141/1240980, 609889/620490].
  - At both ends, q₀ lies on one of the two cut triangles. Each end has G₁ = [A,B] and G₀ = a triangle with the common normal ν = (1,−1,−1) on (a₂,a₃,a₄), and ν·w = 2.
  - The index is **2 at both ends** (exact; `edgecase.py`, `witnessA.py`). A witness is e_{b₃} − e_{a₃} = (ℓ + w)/2 ∈ Z∩(T₀⊕T₁) ∖ (L₀+L₁), with ℓ = e_{b₂}+e_{b₃}−e_{a₂}−e_{a₃} ∈ L₀.
  - In rainbow terms: the N₁-exchange cycle c = +a₂ −b₃ +b₂ −a₃ has block sums ψ(c) = (2, −2) on the blocks {a₂,b₂} and {a₃,b₃}.
  - The ℓ = 2 obstruction set is Y = {a₂,a₃,b₂,b₃}.
- **Lemma SS still holds at this p.** Each e ∈ {a₂,a₃,a₄,b₂,b₃,b₄} has a good vertex (`verA.py`). Over 129 sampled points of all faces of this pair (`checkpair.py`), the exist-form held at all of them, and the every-e form failed at 3.
- A second SBO matroid, with the same rainbow structure and another 4-cube polytope V_B, behaves the same way at e = a₄ (`z3B.out`).

**Consequences.**
- (i) The conjecture "for every fractional e, lexmax or lexmin is good" (split_saturation.md, final section) is **false**, for every ordering.
- (ii) The every-e strengthening of Lemma SS is false for SBO pairs, even with M₂ a partition matroid and on 8 elements.
- (iii) By Theorem 4 this is the smallest possible dimension.

### 4.2 Example C: lexmax and lexmin both bad while good vertices exist (11 elements)

The data are `../w/pairs_c1.txt`, line 20 (0-indexed), n = 11, with p = (2/5,3/5,3/5,0,1,2/5,2/5,3/5,3/5,0,2/5), e = 7 (and e = 10).

- The minimal face has dimension 4 and is lattice-isomorphic to R × I in the 4-cube, with R = conv{111,101,001,010,100} and the pairs (0,2), (1,6), (5,8), (7,10) complementary.
- D(p) at e = 7 has 8 vertices: 2 good, 6 of index 2.
- Lexmax and lexmin are both bad in the identity order, the reversed order and a random order (`lexid.py`), and in 24 of the 48 signed coordinate orders of the reduced model (`lexcube.py`).
- So even a cleverly ordered lexicographic rule can fail when good vertices exist.

### 4.3 General IDP 0/1 polytopes

- **Dimension 4.** The two 4-cube polytopes V_A and V_B above were found first as IDP 0/1 polytopes. IDP was checked exactly up to degree 3 (= dim − 1, which suffices by the Hilbert-basis degree bound).
- **Dimension 5.** V₉ = {00000, 00010, 00100, 01000, 10001, 10110, 11000, 11110, 11111} is IDP (exact check, degrees ≤ 4). At p = (24/37, 1/2, 25/44, 18/47, 10/33) and e = 5th coordinate, D(p) is a segment with indices 3 and 2 at its ends. F₀ has facet normal (−2,1,1,1) and ν·w = 3. Another 5-dimensional example has vertex indices {2,2,2,2,2,3,4,4} at its bad e (IDP by the LP check `precise.py`). These facet normals are not 0/±1, so V₉ is not in 𝒞 in these coordinates.

## 5. Where SBO / IDP must enter

1. **Theorem 4 uses exactly one degree-2 lattice point.** The only obstruction in dimension ≤ 3 is a non-2-normal tetrahedron. Davies–McDiarmid rule it out for SBO pairs.
2. **Prop. 3.5 uses IDP in high degree.** A non-saturated join that is the whole polytope is never IDP. This is the general mechanism: a bad vertex is invisible to IDP only when its join conv(G₀∪G₁) is not a face of Q.
3. **The vertex choice at a fixed e cannot carry the proof (Example A).** At e = a₁ every vertex is bad, so no argument that uncrosses tight sets at a chosen vertex of D(p) for that e can succeed. This includes the strong-base-ordering uncrossing at the lexicographic vertex proposed in the brief. Any proof must use the choice of e, i.e. it must compare different coordinates.
   - In Example A the bad e is the one whose slice F₁ is a single edge, while every other e works.
   - Note that the two bad ends in Example A come from two **parallel** cut facets of F₀. They are the lines {a₂,b₃,b₄} and {a₃,a₄,b₁,b₂}, and the edge [A,B] crosses each of them by 2.
4. **Mixed uncrossing.** The rainbow criterion (Prop. 2.2) shows exactly what uncrossing has to achieve: the exchange cycles of the N₁-graph must have a saturated block-sum image. In Example A the single cycle has block sums (2,−2). So no uncrossing within N₁'s tight sets can repair it at that e.
5. **IDP alone may suffice (open).**
   - The 6-cube search produced 8 polytopes at which Lemma SS failed. All 8 are not IDP; exact checks show each fails normality in degree 3.
   - No IDP 0/1 polytope violating Lemma SS was found. The sample was about 875 IDP polytopes in the 4-cube and about 487 in the 5-cube, with 1–3 random interior points each. In the 6-cube, 333 further 2-normal polytopes all satisfied Lemma SS (at 1 point each); their full IDP was not checked.
   - **Question:** does Lemma SS hold for every IDP 0/1 polytope? If so, every IDP 0/1 polytope would have ICP. Random 0/1 polytopes are far from extremal, so this is weak evidence.

## 6. Computations (all exact where it matters)

Scripts are in `/private/tmp/claude-501/s/818939804822/scratchpad/w2/`:
- `core.py` computes vertices of D(p) by LP, then re-solves them exactly in rationals from their tight sets, verifies them, and computes the exact SS′ index.
- `geo.py`, `exact01.py`, `edgecase.py` and `idpexact.py` handle arbitrary 0/1 polytopes.
- `z3rain.py` asks whether a given V ⊆ {0,1}^k is the rainbow set of an SBO matroid.

| Test | Size | Result |
|---|---|---|
| exact SS′ index vs dual index (`t1.py`) | 1,164 vertices | always equal (Lemma D) |
| exact lexmax/lexmin, random orders, SBO pairs n = 8–13 (`lexhunt.py`) | 967 points, about 4,500 (point, e) splits | 2 splits with both lexicographic vertices bad (Example C); other vertices good there |
| random-vertex hunt, SBO pairs (`hunt.py`) | 3,819 vertices | 3 bad (index 2); minimal face dim 6 |
| two-block rainbow, M₁ random SBO (`twoblock.py`) | 9,517 splits | 32 bad vertices, 0 all-bad splits |
| rainbow k = 4, 5, random transversal / SBO-sparse-paving M₁ (`rainbow.py`) | 833 points | every-e held at all (Example A needed a targeted search) |
| single-matroid K_M a base polyhedron? (`kbase.py`) | 138 SBO cases (random interior p) | no: 25 are not, so this shortcut is unavailable |
| 3-cube, exhaustive (`georun.py`) | 151 polytopes | fails only on the 2 non-IDP tetrahedra |
| 4-, 5-, 6-cube random 0/1 (`georun3.py`, `georun6.py`) | see §5.5 | every-e fails for some IDP polytopes; exist-form fails only for non-IDP ones |

## 7. What remains

- **Lemma SS in its exist form** (some e, some vertex) is the right target. The every-e and lexicographic forms are false.
- Promising next cases:
  - **Two capacity-1 blocks** (Cor. 2.3): show that some edge of K₁′ crossing level t has |c(S₂)| = 1.
  - **dim Q = 4.** Here the argument must use two different coordinates, as Example A shows.
- A rule for choosing e. The natural candidates are:
  - maximise dim D(p) = dim T(F₀) ∩ T(F₁);
  - maximise min(|vert F₀|, |vert F₁|).

  For these see the addendum below. In Example A the failing e has |vert F₁| = 2, so the max-min(|vert F₀|,|vert F₁|) rule avoids it.

## Addendum: rules for choosing e (small, inconclusive experiment)

`rules.py` drew random 2-normal 0/1 polytopes in the 4- and 5-cube, each with one interior point. When some e was bad, it recorded whether each candidate rule picked a good e.

- **4-cube:** about 406 instances had every e good, and 2 had some e bad. In both, the rules max dim D(p), max min(dim F₀, dim F₁), max min(|vert F₀|, |vert F₁|) and max #vertices of D(p) picked a good e. The rule "t closest to 1/2" failed once. In one of the 2 instances, a bad e also attained the maximum dim D(p), so that rule succeeded there only through tie-breaking.
- **5-cube:** 614 instances, all with every e good, so the run was uninformative.

The sample is far too small to support any rule. I stopped the runs before completion.
