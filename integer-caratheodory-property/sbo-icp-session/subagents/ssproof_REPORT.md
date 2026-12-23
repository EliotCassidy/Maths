# Lemma SS, proof direction: report of the ssproof agent

**Status.** Lemma SS is **not proved** in general, and neither is any statement that implies it in all dimensions. Every proof below was checked line by line. Every computation is exact: rationals and integers throughout, with z3's linear real arithmetic deciding coverage.

**Proved by hand.**

- **(A) What makes a split bad, in any dimension** (§1).
  - The ℓ-rank of the index group equals the dimension of an intersection of two mod-ℓ codes.
  - Equivalently, it is an intersection of mod-ℓ cycle spaces of two bipartite "face graphs" on the same edge set E′.
  - Index 2 means a nonempty common even subgraph.
  - An edge paired with an edge is bad iff the two edges have equal support, and then the index is exactly 2.
  - **The set of points where a fixed e works is relatively closed.** So Lemma SS only has to be checked on a dense set of points, and full-dimensional joins suffice.
- **(B) The rainbow sparse-paving class 𝒦: complete local theory** (§2). Here M₂ is the partition into pairs {aᵢ,bᵢ} and M₁ is sparse paving.
  - Q = (cube) ∩ (corner cuts), with an explicit list of faces and face lattices.
  - Exact classification of bad split vertices: the index is always 2, and the obstruction is two corner simplices sharing exactly two free coordinates with opposite parity.
  - SBO ⇒ IDP-type condition (N), and IDP ⇒ (N).
  - **Partner Lemma:** if every vertex at e is bad, then each bad vertex has partner corners on both sides. The four corners project onto coordinates {e,i,j} as a full parity class of the 3-cube, the "shadow" of the non-IDP tetrahedron.
  - Corollary: a coordinate with at most one removed corner on one side is good at every point.
- **(C) A second route to a weak unimodular cover (WUC)** (§3). A general *join lemma* includes both the coordinate split (Lemma SS) and *pyramids*. Pyramids over lattice-distance-1 facets give a cheap criterion, (PY).

**Computed exactly.**

- **(D) Lemma SS holds for every IDP polytope of 𝒦 of dimension ≤ 5** (all 158 orbits in dimension 5). Hence such pairs have a WUC when the rank is ≤ 5. Every failing coordinate (102 of them) has a slice containing two corners at distance ≥ 3. The dimension-4 ω-rule ("minimise octahedral mass") **is false in dimension 5**; an exact witness is given.
- **(E) (PY) holds for every IDP 𝒦-polytope with m ≤ 5, and for 175 random (N)-codes with m = 6, 7** (160 with m = 6, all IDP-checked; 15 with m = 7, IDP not checked). It also holds for **all 303 IDP 0/1 polytopes of the 4-cube**, which gives an independent, much cheaper certificate of WUC in dimension 4.
- **(F) Example D, a 6-dimensional SBO common-base polytope.** Both matroids were brute-force checked SBO.
  - Split vertices of **index 3 and index 4** occur. This settles the open point of dim4_REPORT §5.2. So the obstruction in 𝒞 is **not** always of mod-2, parallel-facet or octahedral type.
  - At an exact interior point, **(PY) fails** but Lemma SS holds. So pyramids alone cannot prove the conjecture; splits are needed.

Notation follows split_saturation.md, lemmaSS_REPORT.md ("LSS") and dim4_REPORT.md ("D4"). "Good" means index 1. Fact V, Lemma D and the covering form are from LSS §0–§2.

---------------------------------------------------------------------------------------------------

## 1. Bad splits in general (Task 1)

Fix Q ∈ 𝒞, p ∈ relint Q, a fractional e, and a vertex (G₀,G₁) of D(p). Put n = |E′|, Lᵢ = Z^{E′} ∩ Tᵢ, and τ(G₀,G₁) = sat(L₀+L₁)/(L₀+L₁), whose order is the index. For a prime ℓ, let Cᵢ^ℓ ⊆ F_ℓ^{E′} be the image of Lᵢ.

**Proposition 1 (ℓ-rank formula).** dim_{F_ℓ} τ[ℓ] = dim(C₀^ℓ ∩ C₁^ℓ). In particular, (G₀,G₁) is bad iff C₀^ℓ ∩ C₁^ℓ ≠ 0 for some prime ℓ.

*Proof.*
1. Since T₀ ∩ T₁ = 0 (Fact V), the map L₀ ⊕ L₁ → Z^{E′} is injective. Its cokernel K has torsion τ.
2. Tensor 0 → L₀⊕L₁ → Z^{E′} → K → 0 with F_ℓ. Since Tor₁(Z^{E′},F_ℓ) = 0, this gives Tor₁(K,F_ℓ) ≅ ker(L₀/ℓ ⊕ L₁/ℓ → F_ℓ^{E′}).
3. Tor₁(K,F_ℓ) ≅ τ[ℓ], because the free part of K contributes nothing.
4. Each Lᵢ is saturated, hence a direct summand of Z^{E′}. So Lᵢ/ℓ → F_ℓ^{E′} is injective with image Cᵢ^ℓ.
5. The kernel of (a,b) ↦ ā + b̄ is therefore {(c,−c) : c ∈ C₀^ℓ ∩ C₁^ℓ}. ∎

**Proposition 2 (face-graph form).** For a face G ∈ 𝒞, build a bipartite graph H_G as follows. Its vertices are the connected components of the two matroids of G. Loops and coloops count as singleton components; these are the minimal faces of B(N₁), B(N₂) at a point of relint G. Each element f ∈ E is an edge joining its two components. Then:

- T(G) is the cycle (flow) space of H_G.
- L_G is the integer flow lattice of H_G.
- C_G^ℓ = ker_{F_ℓ}(incidence matrix of H_G), the mod-ℓ cycle space.

Hence:

- **(G₀,G₁) is bad iff, for some prime ℓ, the mod-ℓ cycle spaces of H_{G₀} and H_{G₁}, which are graphs on the same edge set E′, meet nontrivially.**
- **The index is even iff some nonempty Y ⊆ E′ has even degree at every vertex of H_{G₀} and of H_{G₁}.**

*Proof.*
1. The first statement is D4 Lemma 1, steps 1–5, applied to G itself.
2. The incidence matrix A, with one side negated, is totally unimodular (TU). So ker_Z A is saturated of rank |E| − rk A.
3. Every nonzero minor of A is ±1, so rk_{F_ℓ} A = rk_Q A. Hence the injective map ker_Z(A)/ℓ → ker_{F_ℓ}(A) is onto, since both sides have the same dimension.
4. Apply Proposition 1. For ℓ = 2 orientations do not matter. ∎

This is the dual of LSS Prop. 2.1(c). That result uses the two *matroid* graphs, with blocks of q₀ and q₁; this one uses the two *face* graphs. The face-graph form makes the "binary code" nature of index-2 obstructions explicit.

**Corollary 3.**

- (a) **Edge–edge (any dimension).** If G₀, G₁ are edges with directions u, w ∈ {0,±1}^{E′}, the vertex is bad iff supp u = supp w, and then the index is exactly 2. This is LSS Thm 4, Step 0, without the dimension bound.
  *Proof.* Cᵢ^2 = {0, supp}, so the 2-rank is 1 iff the supports agree. For odd ℓ, u ≡ cw (mod ℓ) on a common support with u ≠ ±w would force c ≡ 1 and c ≡ −1, impossible. The index is the gcd of the 2×2 minors, which lie in {0,±2} and are not all 0. ∎
- (b) **Edge–hyperplane.** In a chart (D4 Lemma 1), suppose L₀^⊥ = Zν inside the slice lattice, i.e. T₀ ⊕ Rw = T(slice), and G₁ is an edge with direction w. Then the index is |ν·w|. (The index is the gcd of ν′·w over ν′ ∈ L₀^⊥.) This is the dimension-4 "octahedron" mechanism (D4 §5.1).

**Proposition 4 (closedness; dense points suffice).** Let Good_e = {p ∈ relint Q : D_e(p) has a good vertex}. Then Good_e is relatively closed in relint Q. Hence **Lemma SS holds for Q as soon as it holds on a dense subset of relint Q**, for example off any finite union of proper affine subspaces. In particular, only joins conv(G₀∪G₁) of full dimension dim Q need to be considered.

*Proof.*
1. *Sub-pairs of good pairs are good.* Let G′ᵢ ⊆ Gᵢ be nonempty faces. Then T′₀ ∩ T′₁ ⊆ T₀ ∩ T₁ = 0. For z ∈ Z ∩ (T′₀⊕T′₁), saturation of the big pair gives z = u₀ + u₁ with uᵢ ∈ Lᵢ. The decomposition along T₀ ⊕ T₁ is unique, so uᵢ ∈ T′ᵢ ∩ Z = L′ᵢ.
2. *The join's closure.* The join J = conv(G₀∪G₁) is combinatorially G₀ ∗ G₁. A point of cl J with 0 < x_e < 1 lies in relint conv(G′₀ ∪ G′₁) for nonempty faces G′ᵢ ⊆ Gᵢ. By the covering form, (G′₀,G′₁) is then a vertex of D_e(p), and it is good by step 1.
3. So Good_e = relint Q ∩ ⋃_{good (G₀,G₁)} conv(G₀∪G₁), a finite union of closed sets, and the finite union of the Good_e is closed in relint Q.
4. Points lying only in lower-dimensional joins form a finite union of proper affine subspaces. ∎

**What the obstruction is (answer to Task 1).**

1. A bad vertex is always a non-saturated vertex configuration vert G₀ ∪ vert G₁. By LSS Prop. 3.5(c), in an IDP polytope its join is never a face of Q. Beyond that, the obstruction is exactly a nonzero intersection of two mod-ℓ cycle spaces (Prop. 2).
2. **In the class 𝒦** (§2) the obstruction is always of index 2. It is always the "shadow" of the non-IDP parity tetrahedron of a 3-cube on the coordinates {e,i,j} (Thm 8). This is the higher-dimensional form of the dimension-4 octahedron.
3. **In 𝒞 in general it is not always of index 2**, see Example D below. So an argument that only rules out mod-2 obstructions (even subgraphs, parallel facets, octahedra) cannot prove Lemma SS.

### Example D (an SBO pair with index-3 and index-4 split vertices; PY fails, SS holds)

**The pair.** `code/cand15b.txt` gives a pair on E = {0,…,9}:

- M₁ has rank 4 with 84 bases, and M₂ has rank 4 with 60 bases.
- Both satisfy basis exchange and are **strongly base orderable**. `code/ssproof/sbocheck.py` checks, for every ordered pair of bases, a bijection σ with A−X+σX and B−σX+X bases for all X.
- There are 24 common bases, and dim P = 6; x₇ ≡ 0 on P.
- The pair comes from the counterexample agent's far-exit climb (`counterexample_REPORT.md` §4).

**The point.** p = (1/2, 81/172, 85/172, 91/258, 1/2, 91/258, 87/172, 0, 81/172, 91/258) ∈ relint P. It was found by z3 and lies in the relative interior.

1. **(PY) fails at p.**
   - z3 (`cand.py`) returns p as a model of: "p ∈ relint P, and for every common basis v, p lies in the open pyramid conv(v ∪ Φ) over some facet Φ at lattice distance ≥ 2 from v".
   - Facets were computed exactly with `dim4/lib.facets`. Lattice distances use the gcd over the vertex lattice.
2. **Split vertices of index 3 and 4.** Coordinates below are over E′ = E∖e, in increasing element order.
   - At e = 0 there is a vertex with index 3:
     - G₀ = conv{(1,0,1,1,0,1,0,0,0), (1,1,0,1,0,0,0,1,0), (0,0,0,1,1,1,0,1,0)}, a triangle;
     - G₁ = conv{(1,1,0,0,1,0,0,0,0), (1,1,0,0,0,0,0,1,0), (0,1,1,0,0,0,0,0,1), (1,0,0,0,0,1,0,0,1)}, a tetrahedron.
     - So the join is a 6-simplex of common bases of normalised volume 3.
   - At e = 1 there is a vertex with index 4: G₀ is a tetrahedron and G₁ a triangle (`candverify.py` output).
   - Both indices were computed twice:
     - from the SS′ block rows (`w2/core.py`, exact re-solve of the LP vertex);
     - from vertex differences, δ(D₀∪D₁)/(δ(D₀)δ(D₁)), with exact facets of the slices.
3. **Lemma SS holds at p.** Every fractional e has index-1 vertices; for example, at e = 0, 33 of 50 distinct exact vertices have index 1 (`candss2.py`).

So in 𝒞:

- indices > 2 occur;
- the pyramid criterion is not a substitute for splits;
- still, no counterexample to Lemma SS is known.

---------------------------------------------------------------------------------------------------

## 2. The rainbow sparse-paving class 𝒦 (Task 3b, and the model case for Task 2)

**Setting.** E = {a₁,b₁,…,a_m,b_m}, M₂ is the partition matroid with blocks {a_k,b_k}, and M₁ is sparse paving of rank m. Identify a transversal with x ∈ {0,1}^m by x_k = [a_k chosen]. These coordinates form a unimodular chart.

- V = common bases = C_m ∖ X, where C_m = {0,1}^m and X is the set of transversal circuit-hyperplanes.
- Two circuit-hyperplanes meet in ≤ m−2 elements. So **X is a code of minimum distance ≥ 2**, i.e. an independent set of the cube graph.
- Non-transversal circuit-hyperplanes do not affect V.
- 𝒦 denotes the family of polytopes Q = conv(C_m∖X) with X such a code.
- Notation:
  - s_k(x) = 1 − 2x_k, and σ_x(y) = Σ_k s_k(x)(y_k − x_k), which equals ‖y−x‖₁ on the cube;
  - N(x) = {x⊕e_k}, the neighbours of x;
  - Δ(x,I) = conv{x⊕e_i : i ∈ I}.
- **Condition (N):** no 3-dimensional face of the cube contains 4 points of X.

**Theorem 5 (structure).** Let X be a distance-2 code and Q = conv(C_m∖X).

- (a) Q = C_m ∩ ⋂_{x∈X} {σ_x ≥ 1}.
- (b) Every face of Q is one of the following:
  - **K-type:** conv(K∖X) for a face K of the cube;
  - **S-type:** a face Δ(x,I) of a corner facet Δ(x,[m]).
- (c) Face lattices:
  - a K-type face with free coordinates S that is full-dimensional in K has L = Z^S. This always holds for |S| ≥ 3. The exceptions are a point, and a square minus an antipodal pair, which is S-type.
  - Δ(x,I) has L = K_I^{s(x)} := {v ∈ Z^I : Σ_{i∈I} s_i(x)v_i = 0}, and this lattice is generated by vertex differences.

*Proof.*

(a)
1. "⊆" is clear.
2. Let y lie in the right-hand side. If σ_x(y) = 1 for some x, then y ∈ C ∩ {‖y−x‖₁ = 1} = conv N(x). Since X is a code, N(x) ⊆ V, so y ∈ conv V.
3. Otherwise every cut is strict near y, so a vertex of the right-hand side lies on no cut and is a cube vertex not in X. So every vertex of the right-hand side lies in conv V.

(b)
1. Every facet is P ∩ (cube facet) or a corner facet Δ(x,[m]). By (a), the corner facet is conv N(x), an (m−1)-simplex.
2. A face contained in a corner facet is a face of that simplex.
3. Otherwise the face is Q ∩ K for the cube face K cut out by its cube facets, and Q ∩ K = conv(V∩K).

(c) Full-dimensionality for |S| ≥ 3:
1. If X ∩ K = ∅ there is nothing to prove. Otherwise pick x ∈ X ∩ K. The set N_K(x) ⊆ V spans the hyperplane ‖y−x‖ = 1 inside K.
2. Pick z ∈ K with d(z,x) = 3 and a neighbour z′ of z with d(z′,x) = 2. At most one of z, z′ lies in X, and both lie off that hyperplane.
3. For Δ(x,I), the differences (x⊕e_i) − (x⊕e_j) = s_i e_i − s_j e_j form a basis of the root-type lattice K_I^{s(x)}. ∎

**Theorem 6 (bad split vertices in 𝒦).** Let e ∈ [m] and let (G₀,G₁) be a vertex of D_e(p). It is bad iff both of the following hold:

- G₀ = Δ(x₀,I) and G₁ = Δ(x₁,J), with x₀,x₁ ∈ X, x₀,e = 0, x₁,e = 1, and |I|,|J| ≥ 2;
- **I ∩ J = {i,j} has exactly two elements, and x₀,i ⊕ x₀,j ≠ x₁,i ⊕ x₁,j.**

The index is then exactly 2.

*Proof.* Write σ = s(x₀)|_I and τ = s(x₁)|_J.

- *K–K.* L₀ + L₁ = Z^{S₀} + Z^{S₁} with S₀ ∩ S₁ = ∅ (vertex condition). This is saturated.
- *K–S.*
  1. Here T₀ ∩ T₁ = 0 iff |S₀ ∩ J| ≤ 1.
  2. Quotient by the coordinate lattice Z^{S₀}. If S₀ ∩ J = ∅, the image of K_J^τ is K_J^τ, which is saturated. If S₀ ∩ J = {s}, the image is Z^{J∖s}, since v_s = −τ_s Σ_{j≠s} τ_j v_j is integral.
  3. Either way the sum is saturated.
- *S–S.*
  1. Cᵢ^2 are the even subsets of I and of J, and they meet in the even subsets of I ∩ J.
  2. The vertex condition forces |I∩J| ≤ 2. If |I∩J| = 2, then σ|_{ij} and τ|_{ij} are not proportional, which is exactly the parity condition.
  3. If |I∩J| ≤ 1 the 2-rank is 0. For odd ℓ, a common vector is supported on I∩J and killed by σ and τ, whose 2×2 determinant is ±2, a unit mod ℓ. So the vertex is good.
  4. If |I∩J| = 2, Lemma D (LSS §1.3) gives index [Z² : Z(σ_i,σ_j) + Z(τ_i,τ_j)]. This quotient is taken modulo Z^{E′∖{i,j}}, which lies in L₀^⊥ + L₁^⊥. The determinant is ±2, so the index is 2. ∎

Theorem 6 was cross-checked against the gcd-of-minors index on 91,440 joins with m = 4, 5 (0 mismatches, `valid.py`). The explicit H-description of the joins was checked against `dim4/lib.facets` on 8,400 membership tests (0 mismatches, `valid3.py`).

**Proposition 7 (condition (N)).**

- (a) If M₁ is SBO, X satisfies (N).
- (b) If Q is IDP, X satisfies (N).
- (c) (Computed.) For m ≤ 5, (N) ⟺ IDP. The counts are:

| m | code orbits (up to cube symmetry) | IDP | satisfy (N) |
|---|---|---|---|
| 3 | 6 | 5 | 5 |
| 4 | 21 | 16 | 16 |
| 5 | 288 | 158 | 158 |

IDP was tested exactly in degrees ≤ m−1, using D4 Lemma 5 (`enum.py`).

*Proof of (a).*
1. Let K be a 3-face, with free coordinates i, j, k, containing 4 code points. These are pairwise at even distance, so they form one parity class of K.
2. Let C be the set of the m−3 elements fixed by K, and D the set of their partners. C is independent, being a subset of a transversal basis in K.
3. N = M₁/C ∖ D has rank 3 on {a_i,b_i,a_j,b_j,a_k,b_k}. Each of the four circuit-hyperplanes H ⊇ C gives a dependent triple H∖C, since r(H∖C) = (m−1) − (m−3) = 2. These four triples pairwise meet in one point.
4. Any other dependent triple would be H′∖C for a circuit-hyperplane H′ ⊇ C containing a pair {a_i,b_i} and a third element z. In a parity class, the two fixed values (one for i, one for z's coordinate) determine a point. So some transversal line contains the chosen u ∈ {a_i,b_i} and z. Then |H′ ∩ H| ≥ |C| + 2 = m−1, contradicting sparse paving.
5. So N has exactly four non-bases forming a complete quadrilateral, i.e. N ≅ M(K₄), which is not SBO. SBO is minor-closed.

*Proof of (b).* K ∩ Q is then the other parity class, a tetrahedron of normalised volume 2. Twice its centroid is an integral point of 2(K∩Q) that is not a sum of two vertices, and faces of IDP polytopes are IDP. ∎

**Theorem 8 (Partner Lemma; no genericity assumed).** Let Q ∈ 𝒦, p ∈ int Q, and suppose every vertex of D_e(p) is bad. Let v = (Δ(x₀,I), Δ(x₁,J)) be any vertex, with I ∩ J = {i,j}. Put A = J∖I, B = I∖J and R = [m]∖(I∪J∪{e}). Then:

- (i) there is x′₁ ∈ X, x′₁,e = 1, agreeing with x₁ on B ∪ R and differing from x₁ in both i and j;
- (ii) there is x′₀ ∈ X, x′₀,e = 0, agreeing with x₀ on A ∪ R and differing from x₀ in both i and j;
- (iii) x₀ and x₁ differ on all of R;
- (iv) **the restrictions of x₀, x′₀, x₁, x′₁ to the coordinates {e,i,j} are the four points of one parity class of that 3-cube.**

*Proof.*

Step 0 (claim (iii)). For k ∈ R we have q₀,k = x₀,k and q₁,k = x₁,k. Since p_k = (1−t)x₀,k + t·x₁,k ∈ (0,1), the two values differ.

Step 1 (a two-dimensional face). Let D^v ⊆ D_e(p) be the face cut out by the valid equalities y₀,k = x₀,k (k ∈ A∪R) and y₁,k = x₁,k (k ∈ B∪R). Because (1−t)y₀ + t·y₁ = p, every coordinate other than i, j is then fixed. So D^v lies in a plane Π, parametrised by (y₀,i, y₀,j).

Step 2 (constraints active at v). The cube constraints at i, j are slack at v, since those coordinates are fractional on both sides.
- Every F₀-facet through q₀ contains G₀ = Δ(x₀,I). A corner facet Δ(x″) ⊇ N_I(x₀) with x″ ≠ x₀ needs |I| = 2 and x″ = x₀⊕e_i⊕e_j, because two corners share ≤ 2 neighbours.
- So on Π the active F₀-constraints are the line ℓ₀ = {σ·y = c₀} (σ = s(x₀)|_{ij}), one-sided, or two-sided in that exceptional case.
- Likewise the active F₁-constraints give the line ℓ₁ with normal ±s(x₁)|_{ij} =: ±τ.
- σ and τ are independent by Theorem 6.

Step 3 (partner on side 1). If the side-1 constraint at v is two-sided, then x′₁ = x₁⊕e_i⊕e_j ∈ X works. Otherwise:
1. Move from v along ℓ₀ in the direction that strictly increases the x₁-slack. This direction is parallel to τ, since σ ⊥ τ. The segment D^v ∩ ℓ₀ is an edge of D^v, or all of D^v, so its far endpoint w is a vertex of D^v and hence of D_e(p).
2. At w the x₁-cut is slack. Since w is bad, Theorem 6 puts q₁(w) in relint Δ(x′₁,J′) with x′₁ ≠ x₁.
3. Coordinates in B∪R are 0/1 for q₁(w), so they lie outside J′ and x′₁ = x₁ there.
4. q₀(w) is still in relint Δ(x₀,I): only i, j moved, and they stayed fractional. A box constraint becoming tight at i or j would make w good.
5. Hence I ∩ J′ = {i,j}, and by Theorem 6, s(x′₁)|_{ij} = ±τ.
6. If it were +τ, the x′₁-cut restricted to Π would differ from the x₁-cut by a constant, so it would also strictly increase along the segment. It could not become tight at w. Hence s(x′₁)|_{ij} = −τ, i.e. x′₁ differs from x₁ in i and j.

Step 4 (partner on side 0). This is symmetric: move along ℓ₁.

Step 5 (claim (iv)).
1. On (e,i,j) we have x₀ = (0,a,b), x′₀ = (0,ā,b̄), x₁ = (1,c,d) and x′₁ = (1,c̄,d̄), with c⊕d ≠ a⊕b.
2. All four have parity a⊕b, and they are distinct. ∎

**Corollary 9.** If |{x ∈ X : x_e = 0}| ≤ 1 or |{x ∈ X : x_e = 1}| ≤ 1, then e has a good vertex at every p ∈ int Q. In particular this holds if all of X lies on one side of e. ∎

*Meaning.* An all-bad coordinate is witnessed by a projected copy of the forbidden tetrahedron. Condition (N) forbids the unprojected copy, i.e. four such corners agreeing outside {e,i,j}. In the dimension-4 octahedral case, x₀ and x′₀ are antipodal in the slice, because they differ on the one coordinate of B. The four corners of Theorem 8 never all agree outside {e,i,j}: by (iii), x₀ and x₁ already differ on all of R. So (N) yields **no contradiction by itself**, and this is exactly where the attempted proof of Task 2 for 𝒦 stops (§4).

**Theorem 10 (computed; exact).**

- (a) **Lemma SS holds for every IDP Q ∈ 𝒦 with m ≤ 5.** For m = 5 this covers all 158 IDP code orbits. z3 returns "unsat" for "∃ p ∈ int Q outside every good join, at every e" (`ss.py`, `ssp.py`, `collect5.py`).
- (b) For m = 4, exactly one IDP orbit has failing coordinates: X = {0000} ∪ (three weight-2 points) ∪ (one weight-3 point), the 𝒦-form of Example B. All four of its coordinates fail somewhere.
- (c) For m = 5:
  - 23 of 158 orbits have failing coordinates, 102 (orbit, e) pairs in all;
  - 13 orbits have 4 failing coordinates;
  - **10 orbits have all 5 coordinates failing somewhere.**
- (d) **Every one of the 102 + 4 failing (orbit, e) pairs has a slice containing two code points at slice-distance ≥ 3** (`rule5p.py`, `rule.py`). This generalises "octahedral slice": in the 3-cube, distance 3 means antipodal.
- (e) **The ω-rule is false in dimension 5.** Define obstructed slices by (d) and ω_e(p) as in D4 Thm C. Then 60 of the 102 failing pairs (16 orbits) admit an interior point at which e is an ω-minimiser and still has no good vertex. Exact witness (`rulewit.py`):
  - X = {00000, 11100, 11010, 00110, 10001, 01001, 00101}, written with bit k = coordinate k, k = 0..4;
  - p = (1/7, 1/8, 1/8, 1/56, 23/28);
  - ω = (6/7, 7/8, 7/8, 55/56, 5/28), so e = 4 is the strict minimiser, yet e = 4 has no good vertex at p, while coordinates 0–3 do.

The trust base is z3's linear real arithmetic over the rationals (unsat answers) and Python Fractions (witnesses re-checked). The H-description used is Theorem 5(a).

**Corollary 11.** Let M₁ be sparse paving and SBO, of rank m ≤ 5, on 2m elements, and M₂ the partition into pairs. Then every face of B(M₁) ∩ B(M₂) has a WUC, and hence the affine ICP in every degree.

*Proof.*
1. By Prop. 7(a), X satisfies (N); by Prop. 7(c), Q is then IDP.
2. Every face is K-type or a unimodular simplex (Thm 5). K-type faces are 𝒦-polytopes in lower dimension, again satisfying (N).
3. A unimodular simplex satisfies Lemma SS trivially: D(p) is one point and the vertex set is a lattice basis.
4. Run the induction of Theorem 1 inside this face-closed family, using Theorem 10(a). ∎

ICP for dim ≤ 5 was already known in the repository. What is new is the WUC, and the method.

---------------------------------------------------------------------------------------------------

## 3. A second route: general joins and pyramids

**Theorem 12 (join lemma ⇒ WUC).** Let 𝒜 be a face-closed family of lattice polytopes. For Q ∈ 𝒜 and p ∈ relint Q, call a pair of proper faces (G₀,G₁) a *saturated join at p* if all of the following hold:

- aff G₀ ∩ aff G₁ = ∅;
- T₀ ∩ T₁ = 0;
- p ∈ relint conv(G₀∪G₁);
- Z ∩ (T₀⊕T₁⊕R(b−a)) = L₀ + L₁ + Z(b−a) for vertices a ∈ G₀ and b ∈ G₁.

If every p ∈ relint Q, for every Q ∈ 𝒜, has a saturated join, then every Q ∈ 𝒜 has a WUC.

*Proof.*
1. Induct on dimension. Write p = (1−s)q₀ + s·q₁ with qᵢ ∈ relint Gᵢ, and take saturated simplices σᵢ ∋ qᵢ in Gᵢ.
2. S = conv(σ₀∪σ₁) is a simplex, by skewness and independence.
3. Let z be integral in span(S−a′), where a′ ∈ σ₀ and b′ ∈ σ₁. Note b′−a′ ≡ b−a modulo L₀+L₁. So z = u₀ + u₁ + c(b′−a′) with uᵢ ∈ Lᵢ.
4. The uᵢ are the unique components along T₀⊕T₁, so uᵢ ∈ Z ∩ span(σᵢ−·) = Λ(σᵢ), which is generated by edges. ∎

**Special cases.**

- A coordinate split with Gᵢ ⊆ {x_e = i} is a saturated join iff L₀+L₁ is saturated. This is Lemma SS, since x_e(b−a) = 1.
- A **pyramid**, G₀ = {v} and G₁ = Φ a facet, is a saturated join iff v has lattice distance 1 from Φ.
- **(PY):** for every p ∈ relint Q there is a vertex v such that the facet through which the ray from v through p leaves Q has lattice distance 1 from v.
- Since the closed pyramids of a fixed v tile Q, (PY) can be decided on a dense set, as in Prop. 4.

**(PY) in 𝒦: an explicit form.** For a vertex v, let δ_k = |p_k − v_k| and M = max δ_k. For x ∈ X with D = v△x and |D| ≥ 3, the ray from v leaves Q through Δ(x) iff

  λ_x := (δ(D) − δ(E∖D))/(|D|−1) > M,

and the lattice distance of v from Δ(x) is |D|−1. So (PY) says: for every p ∈ int Q some v ∈ V has λ_x ≤ M_v for all x with d(v,x) ≥ 3. Only x with x_{k*} ≠ v_{k*} matter, where k* = argmax δ.

*Derivation.* p = (1−λ)v + λy with y ∈ conv N(x) forces δ_k = λ(1−μ_k) on D and δ_k = λμ_k off D, with μ ∈ Δ. Summing gives λ.

**Computations (exact z3).**

| class | instances | (PY) |
|---|---|---|
| 𝒦, m = 3, 4, 5, all IDP orbits | 5, 16, 158 | holds for all |
| 𝒦, m = 3, 4, 5, non-IDP orbits | | fails exactly for the odd tetrahedron (m = 3) and 1 non-IDP orbit (m = 5); all others pass at the top level |
| 𝒦, m = 6, random (N)-codes, all IDP (checked) | 160 | holds for all |
| 𝒦, m = 7, random (N)-codes (IDP not checked) | 15 | holds for all |
| **all 303 IDP 0/1 polytopes in the 4-cube** (`pyrgen.py`) | 303 | holds for all; it fails for 8 of the 44 non-IDP orbits |

The non-IDP orbits that pass at the top level fail on a face.

- **Corollary.** (PY) in dimension 4, together with WUC in dimension ≤ 3 (LSS Thm 4 plus Theorem 1), gives a **second, independent proof of WUC for dim Q ≤ 4**. The certificate is one z3 query per polytope, quantifier-free with |V| disjunctions, and it needs no split enumeration.
- **Example D shows (PY) fails in 𝒞 in dimension 6**, while Lemma SS holds at the same point. So pyramids cannot replace splits in general. The join lemma is the natural common weakening of both.

**Conjecture P (labelled).** Every Q ∈ 𝒦 satisfying (N) satisfies (PY). Together with Prop. 7(a) and Theorem 12, this would give **WUC and ICP for every pair (sparse paving SBO, partition into pairs), in every rank**. Evidence: the computations above. I could not prove it. The natural vertex choice v = round(p) ⊕ e_{k*} fails at about 0.5% of random points, always near the cube centre with v̄ ∈ X (`pyrrule.py`).

**Conjecture J (labelled).** Every Q ∈ 𝒞 has a saturated join at every relative-interior point. This is weaker than Lemma SS and implies the Gijswijt–Regts question.

---------------------------------------------------------------------------------------------------

## 4. Task 2: can obstructions block every coordinate? What was tried, and where it stops

1. **Potential or extremal choice of e** (the ω-rule, minimising octahedral mass).
   - Proved: a coordinate can only be all-bad if both of its sides carry partner corners (Thm 8). So "one-corner" coordinates are always good (Cor. 9).
   - The dimension-4 rule, minimising the obstructed mass, **is false in dimension 5** (Thm 10(e), exact witness).
   - The weaker necessary condition survives: some slice contains two corners at distance ≥ 3 (Thm 10(d), 106/106 cases). It is labelled **Conjecture H**: in 𝒦, if e fails at some p, then some slice of e contains two corners at slice-distance ≥ 3. I have no proof.
   - Where it stops: Theorem 8 only shows that the partners exist. It does not show they are far apart, and a partner pair at distance exactly 2 is not excluded by the argument.
2. **Induction (slices satisfy SS) plus exchange.**
   - The partner corners in Theorem 8 are the matroid-theoretic exchange data. In the rainbow form, x′₁ = x₁ ⊕ e_i ⊕ e_j ⊕ (changes in A) is the circuit-hyperplane obtained by the double exchange a_i↔b_i, a_j↔b_j (plus exchanges in A).
   - The shadow statement (iv) shows that the four circuit-hyperplanes realise M(K₄) "up to the coordinates in A ∪ B ∪ R". Condition (N), which comes from SBO, rules out only the case where they agree there.
   - Where it stops: I found no way to use SBO beyond (N). For example, the restriction of M₁ to a minor containing all four corners has rank > 3, and SBO of that minor was not exploited.
3. **Change of coordinates (an exchange partner f of a bad e is good).**
   - In the rainbow form the M₂-exchange partner of a_e is b_e, which is the *same* cube coordinate (the split at b_e is the split at a_e with levels swapped). So this idea must use M₁-exchanges, i.e. the coordinates i, j of Theorem 8.
   - Not proved, and not systematically tested. In the ω-witness all four other coordinates are good, which is consistent with the idea but proves nothing.
4. **What would finish 𝒦.** Either Conjecture P (pyramids), whose explicit form in §3 is a purely combinatorial inequality on |p − v|, or a proof that the Theorem 8 configuration cannot occur at all m coordinates simultaneously under (N). Both are open.

---------------------------------------------------------------------------------------------------

## 5. Task 3: further partial results

1. **Points with small denominators.** Suppose p = Σλ_v v (λ > 0) and some fractional e has all v with v_e = 1 equal, or all v with v_e = 0 equal. Then Lemma SS holds at p:
   - (q₀,q₁) = (normalised rest, that vertex) lies in D(p) with T₁ = 0 (or T₀ = 0);
   - so it is a vertex (Fact V), and good, because L₀+0 = L₀ is saturated.
   - For p = w/k with k ≤ 3 and Q IDP, write w = v₁+…+v_k. If the vᵢ are not all equal, any coordinate where they differ splits them 1-vs-rest.
   - So **Lemma SS at w/2 and w/3 is trivial**, for every IDP 0/1 polytope. Already at k = 4 this argument fails when all non-constant coordinates split 2–2.
2. **Dimension 5 in general: not done.**
   - The remaining cost is enumeration: about 1.2·10⁶ symmetry classes in the 5-cube.
   - Prop. 4 removes the lower-dimensional joins. The (PY) query is about 10–100× cheaper than the split query, and settled every dimension-4 case.
   - A feasible pipeline is "IDP filter → (PY) → split query only for (PY)-failures". It was not run.
   - Where it stops: computing facets of the 5-dimensional polytopes. This needs a faster method than the exhaustive d-subset search in `dim4/lib.py`.
3. **M₂ a partition with blocks of size 2 and M₁ sparse paving.** This is the class 𝒦. It is done for rank ≤ 5 (Cor. 11), and reduced to Conjecture P for all ranks.

---------------------------------------------------------------------------------------------------

## 6. Conjectures and open points (all labelled; none is used in a proof)

- **P.** In 𝒦, (N) ⇒ (PY). This would give WUC and ICP for all sparse-paving-SBO / pairs instances.
- **N⇔IDP.** In 𝒦, (N) ⇔ IDP. Proved "⇐"; "⇒" was checked for m ≤ 5.
- **H.** In 𝒦, a failing coordinate has a slice with two corners at distance ≥ 3.
- **J.** Every Q ∈ 𝒞 has saturated joins everywhere. This is weaker than Lemma SS.
- Open from Example D: are index-3 or index-4 vertices ever the *only* vertices at some (p, e) in 𝒞? At the Example D point they coexist with good ones.

## 7. Files

Scripts and data are in `/Users/cassidy/Documents/Maths/sbo-icp-session/code/ssproof/`; the working copy is `/private/tmp/claude-501/s/818939804822/scratchpad/w5/`.

- `kcube.py`: the class 𝒦, comprising:
  - code enumeration up to B_m;
  - the exact IDP test;
  - (N);
  - slice faces of Thm 5;
  - the index formula of Thm 6;
  - the exact H-description of relint of joins;
  - z3 encodings.
- `enum.py` → `codes{3,4,5}.pkl`: code orbits with IDP and (N) flags (Prop. 7c).
- `valid.py`, `valid3.py`: cross-checks of Thm 5(a)/6 and of join membership against `dim4/lib.py`.
- `ss.py`, `ssp.py`, `collect5.py` → `ss4_all.pkl`, `ss5_all.pkl`: Theorem 10(a–c).
- `rule.py`, `rule5p.py` → `rule5_all.txt`, and `rulewit.py`: Theorem 10(d, e).
- `pyr.py` (→ `pyr5_all.out`), `pyr6.py`, `pyr7.py`, `pyrgen.py` (→ `pyrgen4.pkl`): the (PY) computations of §3.
- `cand.py`, `candss2.py`, `candverify.py`, `sbocheck.py`: Example D (PY failure, SS at p, index 3/4 two ways, SBO check).
