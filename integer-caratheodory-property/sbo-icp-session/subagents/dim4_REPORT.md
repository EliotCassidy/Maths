# Lemma SS in dimension 4: report of the dim-4 agent

**Status.**

- **Lemma SS holds for every Q ∈ 𝒞 with dim Q = 4.** The proof has two parts. A rigorous reduction (§1) sends every such Q, by a lattice-preserving coordinate projection, to a 4-dimensional IDP 0/1 polytope in {0,1}⁴, and the split coordinates are carried along. An exhaustive exact computation (§2) over all 303 symmetry classes of such polytopes covers *every* interior point; it is not a sample.
- **Corollary.** Every Q ∈ 𝒞 with dim Q ≤ 4 has a weak unimodular cover (WUC), and so the affine ICP in every degree. In particular, the Gijswijt–Regts question has a positive answer for every SBO pair whose common-base polytope has dimension ≤ 4.
- **Rule for choosing e** (§3, verified exactly). Avoid any coordinate one of whose slices F₀, F₁ is an *octahedron*. If every fractional coordinate has an octahedral slice, take one that minimises the barycentric mass p puts on its octahedral side.
- **Example B (new, §4).** This is an SBO pair (sparse paving M₁ of rank 4 on 8 elements, M₂ the partition matroid {aᵢ,bᵢ}) with dim P = 4 and S₄ symmetry, in which **every** coordinate e has interior points p where all vertices of D(p) at e are bad. So no choice of e that ignores p can work, even for SBO pairs in dimension 4. Lemma SS still holds at every p.

The computations use exact rationals and integers throughout. Coverage of each interior is decided by z3's linear real arithmetic, which is exact. Scripts are in `/Users/cassidy/Documents/Maths/sbo-icp-session/code/dim4/`; the working copy is `/private/tmp/claude-501/s/818939804822/scratchpad/w3/`. Notation follows `split_saturation.md` and `lemmaSS_REPORT.md`: "good" means index 1, and Fact V and (R2) are used as stated there.

---------------------------------------------------------------------------------------------------

## 0. Statements

**Theorem A (Lemma SS, dim 4).** Let Q ∈ 𝒞 with dim Q = 4, and let p ∈ Q be a non-vertex. Then there are e ∈ E with 0 < p_e < 1 and a vertex of D(p) with L₀ + L₁ = Z^{E′} ∩ (T₀ ⊕ T₁).

**Corollary A′.** Every Q ∈ 𝒞 with dim Q ≤ 4 has a WUC. Hence every integral w ∈ kQ is Σ nᵢvᵢ, where the nᵢ ∈ Z≥0 sum to k and the vertices vᵢ are affinely independent. This holds in particular for Q = P = B(M₁) ∩ B(M₂) with M₁, M₂ SBO and dim P ≤ 4.

*Proof of A′.* Run the induction of Theorem 1 (split_saturation.md). For Q ∈ 𝒞 it uses Lemma SS for Q and WUC for proper faces G₀, G₁ ∈ 𝒞, which have smaller dimension. Lemma SS is known for dim ≤ 3 (Theorem 4 / Cor. 4.1 of lemmaSS_REPORT) and proved here for dim 4. Lemma 0 then gives the ICP. ∎

**Theorem B (finite statement, verified by exhaustive exact computation).** Let V ⊆ {0,1}⁴ be such that conv V is 4-dimensional and IDP (for these polytopes this is equivalent to 2-normality, §2.4). Let p ∈ int conv V. Then some coordinate j ∈ {1,2,3,4} has a vertex of D_j(p) that is good. More precisely:

- (B1) If neither slice V ∩ {x_j = 0} nor V ∩ {x_j = 1} is an *octahedron*, meaning the 3-cube minus an antipodal pair (§3), then **every** p ∈ int conv V has a good vertex at j.
- (B2) Define ω_j(p) = −1 if no slice of j is an octahedron. Otherwise let ω_j(p) be the maximum of 1 − p_j (if the 0-slice is an octahedron) and p_j (if the 1-slice is). Then every j that minimises ω_j(p) has a good vertex at p.

## 1. The reduction to the 4-cube (rigorous)

### 1.1 Unimodular coordinate charts

**Lemma 1 (cotree chart).** Let Q ∈ 𝒞 and d = dim Q. Then:

- (a) There is J ⊆ E with |J| = d such that the coordinate projection π_J is injective on aff Q and maps Z^E ∩ aff Q *bijectively onto* Z^J.
- (b) Every e ∈ E for which x_e is not constant on Q lies in such a J.

*Proof.*

1. Write Q = B(N₁) ∩ B(N₂), with N_j direct sums of minors of M_j. Fix p ∈ relint Q, and let F_j be the minimal face of B(N_j) containing p.
2. Q ⊆ F_j, because a face of B(N_j) that contains a relative-interior point of the convex set Q ⊆ B(N_j) contains Q. Also F₁ ∩ F₂ ⊆ B(N₁) ∩ B(N₂) = Q. Hence Q = F₁ ∩ F₂.
3. p ∈ relint F₁ ∩ relint F₂, so T(Q) = T(F₁) ∩ T(F₂). For v ∈ T(F₁) ∩ T(F₂), p ± εv lies in F₁ ∩ F₂ for small ε.
4. F_j = B(N_j′) for a matroid N_j′ (faces of base polytopes are base polytopes). For any matroid N, T(B(N)) = {x : x(C) = 0 for every connected component C of N}, where loops and coloops count as singleton components.
   - "⊆" holds because x(C) = r(C) on B(N).
   - Equality holds by dimension: dim B(N) = |E| − κ(N) (Edmonds), and the equations x(C) = 0 have disjoint supports.
5. Let H be the bipartite graph whose two sides are the components of N₁′ and of N₂′, with each f ∈ E an edge joining its N₁′-component to its N₂′-component. By steps 3 and 4, T(Q) = ker A_H, where A_H is the vertex–edge incidence matrix of H. Negate the rows of one side: this turns ker A_H into the flow space of H with every edge oriented from side 1 to side 2.
6. Choose a spanning forest of H and let J be its complement (the cotree). A flow is uniquely determined by its values on J, and any values on J extend to a flow whose tree values are ± sums of the J-values (fundamental circuits). So π_J : Z^E ∩ T(Q) → Z^J is an isomorphism, and |J| = dim T(Q) = d.
7. With a vertex v₀ ∈ Z^E of Q, we have Z^E ∩ aff Q = v₀ + (Z^E ∩ T(Q)), and π_J maps it onto π_J(v₀) + Z^J = Z^J. Injectivity on aff Q holds since T(Q) ∩ ker π_J = 0.
8. For (b): x_e is non-constant on Q iff some flow is nonzero on e, iff e is not a bridge of H, iff some spanning forest avoids e. ∎

Set Q′ = π_J(Q) and Φ = π_J|_{aff Q}. Then Q′ = conv V with V = Φ(vert Q) ⊆ {0,1}^J, which is a 4-dimensional 0/1 polytope in the 4-cube when d = 4.

### 1.2 Transport of Lemma SS

**Lemma 2.** Let e ∈ J and p ∈ relint Q. Then 0 < p_e < 1. Moreover (q₀,q₁) ↦ (Φq₀, Φq₁) is a bijection D_Q(p) → D_{Q′}(Φp) at coordinate e, which maps vertices to vertices and preserves the index [Z ∩ (T₀ ⊕ T₁) : L₀ + L₁].

*Proof.*

1. x_e is a coordinate of R^J and Q′ is full-dimensional, so x_e is non-constant on Q. A non-constant affine function that is 0/1 on the vertices takes values in (0,1) on relint Q.
2. Φ is an affine isomorphism aff Q → R^J that commutes with x_e. So it maps F_b^Q = Q ∩ {x_e = b} onto the slices of Q′, maps faces to faces, maps D_Q(p) onto D_{Q′}(Φp), and maps minimal faces G_i to minimal faces.
3. Let ρ = dΦ : T(Q) → R^J. It restricts to an isomorphism Z^E ∩ T(Q) → Z^J.
4. For T_i ⊆ T(Q) ∩ {x_e = 0} we have L_i = Z^{E′} ∩ T_i = Z^E ∩ T_i = (Z^E ∩ T(Q)) ∩ T_i. Under ρ this becomes Z^J ∩ ρ(T_i), and likewise for T₀ ⊕ T₁. So the index is preserved. ∎

**Lemma 3 (IDP transfers).** Q is IDP with respect to Z^E iff Q′ is IDP with respect to Z^J.

*Proof.* For z ∈ k·aff Q: z ∈ Z^E iff z − kv₀ ∈ Z^E ∩ T(Q), iff π_J(z) ∈ Z^J (by Lemma 1). So the extension of Φ to k·aff Q is a bijection kQ ∩ Z^E → kQ′ ∩ Z^J. It is additive, and it maps vertices to vertices. ∎

Every Q ∈ 𝒞 is IDP: P is IDP by Davies–McDiarmid, and a face of an IDP polytope is IDP, because a decomposition of a lattice point of kF into vertices of P can only use vertices of F. So **V ranges over the 4-dimensional IDP subsets of {0,1}⁴**.

### 1.3 Proof of Theorem A from Theorem B

1. Let p ∈ Q be a non-vertex, and let Q₁ be the minimal face of Q containing p. By (R2), Lemma SS for Q at p is Lemma SS for Q₁ at p.
2. If dim Q₁ ≤ 3, the claim is Theorem 4 of lemmaSS_REPORT (Q₁ is 2-normal, being IDP).
3. Otherwise Q₁ = Q and p ∈ relint Q. Choose a chart J (Lemma 1). Then V = Φ(vert Q) is a 4-dimensional IDP subset of {0,1}⁴ (Lemma 3), and Φp ∈ int conv V.
4. Theorem B gives j ∈ J with a good vertex of D_{Q′}(Φp) at j. By Lemma 2, e = j is fractional for p, and the corresponding vertex of D_Q(p) is good. ∎

## 2. The exhaustive computation (Theorem B)

### 2.1 Exact criterion

**Lemma 4 (covering form).** Let Q′ = conv V be full-dimensional, p ∈ int Q′, and j a coordinate with slices F₀, F₁. The vertices of D_j(p) correspond bijectively to the pairs (G₀, G₁) of nonempty faces of F₀, F₁ with T₀ ∩ T₁ = 0 and p ∈ relint conv(G₀ ∪ G₁).

*Proof.*

1. For finite S, relint conv S is the set of strictly positive convex combinations of S. Since G₀ ⊆ {x_j = 0} and G₁ ⊆ {x_j = 1}, it follows that relint conv(G₀ ∪ G₁) = {(1−s)a + sb : 0 < s < 1, a ∈ relint G₀, b ∈ relint G₁}.
2. If (q₀, q₁) is a vertex with minimal faces G_i, then q_i ∈ relint G_i, and T₀ ∩ T₁ = 0 (Fact V). So p lies in that set.
3. Conversely, if p = (1−s)a + sb as above, then s = p_j = t, so (a, b) ∈ D(p) with minimal faces G₀, G₁, and Fact V makes it a vertex. Uniqueness holds by Fact V. ∎

So **j has a good vertex at p iff p ∈ ⋃ relint conv(G₀ ∪ G₁)**, the union over good pairs at j. The index of a pair is computed from vertex differences: let D_i be the vertex-difference vectors of G_i, and let δ(S) be the gcd of the maximal minors of S. This gcd equals [sat ZS : ZS], by Smith normal form. Then

  index = δ(D₀ ∪ D₁) / (δ(D₀) δ(D₁)).

The reason: L₀ ⊕ L₁ ⊇ ZD₀ ⊕ ZD₁ with index δ(D₀)δ(D₁), the sum is direct because T₀ ∩ T₁ = 0, and sat(ZD₀ + ZD₁) = Z ∩ (T₀ ⊕ T₁).

### 2.2 Enumeration

- The hyperoctahedral group B₄ (order 384) acts on {0,1}⁴ by coordinate permutations and complementations. It preserves the family of coordinate splits, and it preserves indices: complementing x_j swaps F₀ and F₁ at j and acts by a signed permutation elsewhere. So it suffices to take one V per orbit.
- There are **402 orbits** of subsets of {0,1}⁴, which matches the known count. Of these, 347 are full-dimensional.
- IDP was tested exactly by **Lemma 5** below: an orbit is IDP iff every point of kQ ∩ Z⁴ is a sum of k points of V for k = 2, 3. This gives **303 IDP orbits** (56,261 labelled sets) and 44 non-IDP orbits. All 44 already fail 2-normality.

**Lemma 5 (degree bound).** For a lattice polytope P of dimension d all of whose lattice points are vertices (for example a 0/1 polytope), P is IDP iff it is k-normal for 2 ≤ k ≤ d − 1.

*Proof.* Triangulate P using its vertices. Then no simplex Δ = conv(v₀, …, v_d) contains another lattice point. Let x = Σλᵢ(vᵢ,1) be a lattice point of the cone over Δ. Its fractional part y = Σ{λᵢ}(vᵢ,1) is a lattice point of degree ≤ d. If its degree were d, then Σ(1 − {λᵢ})(vᵢ,1) would be a degree-1 lattice point in relint Δ, which is impossible. So every element of the Hilbert basis has degree ≤ d − 1. ∎

### 2.3 Algorithm (lib.py, run4.py)

For each orbit V and each j ∈ {1,…,4}:

1. Compute all faces of F₀ and F₁. They are obtained by intersecting facets, and the facets are found by exhaustive enumeration of affinely spanning vertex subsets. Every facet of a k-polytope contains k affinely independent vertices, so no facet is missed.
2. List all pairs (G₀, G₁) with rank(D₀ ∪ D₁) = rank D₀ + rank D₁, and compute their indices exactly.
3. For each good pair, compute an exact H-description of relint conv(G₀ ∪ G₁): the equations of its affine hull and strict facet inequalities, with facets again found by exhaustive subset enumeration.
4. Ask z3 (exact rational linear arithmetic) whether there is p ∈ R⁴ with p ∈ int conv V and p ∉ relint J for every good join J, taking the good joins over **all four** coordinates. Then repeat the question with the good joins of a **single** coordinate j.

An "unsat" answer is a proof that the good relative interiors cover int conv V. A "sat" answer gives an exact rational point where all vertices are bad.

### 2.4 Results

| class | orbits | Lemma SS at every interior point (some j) | every j works at every interior point | some j fails somewhere |
|---|---|---|---|---|
| IDP (⟺ 2-normal here) | 303 | **303** | 298 | 5 |
| non-IDP | 44 | 31 | 0 | 44 |

The five IDP orbits with a failing coordinate are listed below; "missing" gives the points of {0,1}⁴ not in V.

| orbit (mask) | \|V\| | missing points | failing coordinates | octahedral slice |
|---|---|---|---|---|
| 1725 = **Example A** | 8 | 0001 0110 1000 1011 1100 1101 1110 1111 | x₁ | x₁ = 0 |
| 5821 | 9 | 0001 0110 1000 1011 1101 1110 1111 | x₁ | x₁ = 0 |
| 6631 | 9 | 0011 0100 1001 1010 1101 1110 1111 | x₁ | x₁ = 0 |
| 7911 | 10 | 0011 0100 1000 1101 1110 1111 | x₁, x₂ | x₁ = 0, x₂ = 0 |
| 27581 = **Example B** | 11 | 0001 0110 1010 1100 1111 | x₁, x₂, x₃, x₄ | every coordinate |

Exact witness points for each failing (V, j) are in `results4.txt`. For example, at orbit 27581 and j = 4, the point p = (5/9, 5/9, 5/9, 5/9) has all vertices bad at x₄.

**Validation.**

- **Every vertex enumerated.** For all 1,388 pairs (V, j), including the non-IDP ones, z3 confirms that *all* pairs (G₀, G₁), good or bad, cover int conv V. This is the theorem that D(p) always has a vertex, so it checks that no join was lost (`sanity_cover.py`; 0 failures).
- **Agreement with the earlier LP code.** At 135 random interior points (540 splits) of 45 sampled orbits, including all five above, every vertex of D(p) found by the earlier LP-based code (`w2/geo.py`, 4,320 vertices) matched one of the exactly enumerated joins containing p, with the same index and the same dimensions (`crosscheck.py`; 0 mismatches).
- **Example A reproduced.** It is orbit 1725, with exactly x₁ failing, as in lemmaSS_REPORT.
- **Face lattices.** The face enumeration returns 81 faces for the 4-cube and 27 for the 3-cube.

Run time is about 6 minutes in total.

## 3. The rule for choosing e

**Octahedra.** Let F be a 3-dimensional 0/1 polytope in a 3-cube. F is combinatorially an octahedron iff F = {0,1}³ ∖ {u, 1 − u}, the cube minus an antipodal pair. Of the three classes of 6-point subsets of {0,1}³, the f-vectors are (6,9,5), (6,11,7) and (6,12,8), and only the antipodal class has the last one (`sanity.py`). Being an octahedron is a combinatorial property, so it does not depend on the chart. An octahedron has two parallel "cut" triangles; their normal is (1,1,1) after complementing coordinates.

**Facts (exact, all 303 IDP orbits, `hyp.py`).**

- Of the 1,212 pairs (V, j), 9 have a failing coordinate, and **every one of the 9 has an octahedral slice**.
- The converse fails: 52 pairs with an octahedral slice still work everywhere.
- This is (B1).

**Theorem C (rule; computer-verified as (B2), `rule.py`).** Let Q ∈ 𝒞 with dim Q = 4 and p ∈ relint Q. For fractional e ∈ E:

- put ω_e(p) = −1 if neither F₀^e nor F₁^e is an octahedron;
- otherwise put ω_e(p) = max({1 − p_e : F₀^e octahedral} ∪ {p_e : F₁^e octahedral}).

Then **every e minimising ω_e(p) over the fractional e ∈ E** has a good vertex of D(p). In particular, any fractional e with no octahedral slice works for all p ∈ relint Q simultaneously.

*Proof.*

1. Let e be a minimiser. By Lemma 1(b), e lies in some chart J, and e still minimises ω over J ⊆ E.
2. Octahedrality of a slice and the value ω_e(p) are invariant under the chart map and under B₄.
3. For each of the 9 failing pairs (V, j), z3 proves that the set {p ∈ int conv V : ω_j(p) ≤ ω_i(p) for all i, and no good join at j contains p} is empty.
4. For non-failing j there is nothing to prove. Then apply Lemma 2. ∎

The rule depends on p only in the all-octahedral case, and that dependence is necessary (§4).

## 4. Example B: an SBO pair with no p-independent choice of e

Let E = {a₁,…,a₄, b₁,…,b₄}, and let M₂ be the partition matroid with blocks {aᵢ, bᵢ}.

**M₁** is the sparse paving matroid of rank 4 whose circuit-hyperplanes (equivalently, its only non-bases) are the five sets

  H₀ = {b₁,b₂,b₃,b₄} and Hᵢ = ({a₁,a₂,a₃,a₄} − aᵢ) + bᵢ, for i = 1..4.

These pairwise meet in ≤ 2 elements, so M₁ has 65 bases. `exB.py` checks by brute force that M₁ satisfies basis exchange and is **strongly base orderable**: for every ordered pair of bases (S, T), some bijection σ : S∖T → T∖S makes (S − X) ∪ σ(X) a basis for every X. An equivalent labelling, found first by z3 and verified separately by `verB.py`, has circuit-hyperplanes a₁a₂a₃a₄, a₁a₂b₃b₄, a₁a₃b₂b₄, a₂a₃b₁b₄, a₄b₁b₂b₃.

**The polytope.**

- With xᵢ = x_{aᵢ}, the common bases are V_B = {x ∈ {0,1}⁴ : |x| ∈ {1, 2, 4}}, which has 11 points. P = conv V_B is 4-dimensional and IDP (exact).
- S₄ permutes the indices. Every slice x_{aᵢ} = 0 is the octahedron {|y| ∈ {1,2}}. Every slice x_{aᵢ} = 1 is {000, 100, 010, 001, 111}.
- Every coordinate of E is ±xᵢ + const. The split at bᵢ is the split at aᵢ with the two levels swapped.

**Every e fails somewhere.** At p = (37/77, 40/77, 4/7, 43/77), where p_{bᵢ} = 1 − p_{aᵢ}, take e = a₁ (equivalently b₁). Then D(p) has exactly 6 vertices, all of **index 2**. In each of them:

- G₀ is one of the two parallel cut triangles {0001, 0010, 0100} and {0011, 0101, 0110};
- G₁ is one of the edges [1111, 1001], [1111, 1100], [1111, 1010];
- the edge direction, e.g. (0,1,1,0), has ν·u = 2 against the triangle normal ν = (0,1,1,1).

No good join at a₁ has p in its closure (checked exactly), so all vertices at a₁ stay bad on a whole neighbourhood of p. The LP code finds only index 2 at e = a₁. By the S₄ symmetry, each aᵢ and bᵢ fails at the correspondingly permuted point.

**Lemma SS still holds at every p ∈ int P** (z3: unsat). At the point above, e = a₃ (where p is largest) has 7 good vertices among its 15. The rule of §3 becomes: *split at aᵢ (or bᵢ) for an i maximising p_{aᵢ}*, and this is verified for all p.

**Consequences.**

- (i) Lemma SS for 𝒞 cannot be proved by fixing e from Q alone: not by the slice shape, not by dim D(p) (which is constant on relint Q by Prop. 3.5(a) of the previous report), and not by vertex counts.
- (ii) This sharpens Example A, where e = a₂, a₃, a₄ work at every p.

## 5. Structural remarks and open points

1. **Bad vertices in dimension 4.** In a chart with e = x₄, a bad vertex has (dim G₀, dim G₁) ∈ {(1,1), (1,2), (2,1)}. At a generic point (off all walls) only (1,2) and (2,1) occur. For (1,2), with edge direction u and primitive normal ν of the polygon G₁ in R³, the index is |ν·u|. Every observed failure of a coordinate is of the "parallel cut triangles of an octahedron versus a crossing edge" type, as in Examples A and B.
2. **Index 3 occurs, but never causes a failure.** Among the joins of IDP 4-cube polytopes, the indices observed are 1 (208,763 joins), 2 (3,998) and **3 (117)**. *Open:* whether index-3 vertices occur in 𝒞. None has been seen for SBO pairs.
3. **Realisability of the exceptional orbits.** In the rainbow form (M₂ = {aᵢ,bᵢ}, M₁ SBO of rank 4 on 8 elements), z3 (`w2/z3rain.py`) finds SBO realisations for orbits 1725, 7911 and 27581, and none for 5821 and 6631. "None" excludes only this rainbow form, not membership in 𝒞. The proof of Theorem A does not depend on these facts.
4. **Non-IDP orbits.** 13 of the 44 non-IDP orbits violate Lemma SS at an interior point. The other 31 satisfy it in the interior. The induction of Theorem 1 works for any family of 0/1 polytopes closed under faces, and WUC implies IDP. So each of these 31 must violate Lemma SS on some proper face, which is consistent with Theorem 1.
5. **What the dim-4 proof used.** Only the following:
   - Davies–McDiarmid IDP, and in fact only 2-normality, since 2-normal ⟺ IDP for 4-dimensional 0/1 polytopes in the 4-cube;
   - the bipartite-graph structure of T(Q), used to obtain unimodular coordinate charts.

   So the proof works for every 4-dimensional 2-normal 0/1 polytope that has a unimodular coordinate chart.
6. **Question (not a conjecture).** Does an analogue of the ω-rule hold in higher dimension: "split along a coordinate whose slices carry no parallel-facet obstruction, or else minimise the mass p places on the obstructed slice"? Making this precise needs a dimension-free definition of the obstruction. In dimension 4 it is exactly an octahedral slice.

## 6. Files

All of these are in `/Users/cassidy/Documents/Maths/sbo-icp-session/code/dim4/`; the working copy is in `/private/tmp/claude-501/s/818939804822/scratchpad/w3/`.

- `lib.py` — exact linear algebra, faces and facets, IDP test, join enumeration and indices, z3 covering query.
- `enum4.py` — the 402 orbits, the 347 full-dimensional ones and the 303 IDP ones.
- `run4.py` — the main exact covering run, for all four coordinates together and for each one separately.
- `results4.txt` — per orbit: its vertices, per-coordinate status with exact witnesses, and the union status.
- `rule.py` — the ω-rule check (B2).
- `hyp.py` — the octahedron statistics (B1).
- `sanity.py` — face-lattice and octahedron sanity checks.
- `sanity_cover.py` and `sanity_cover.out` — the all-joins covering check.
- `crosscheck.py` and `exB.py` — use the earlier helpers in `../w2` (`geo.py`) for the LP cross-check. In `exB.py` the brute-force SBO verification and the exact data do not need those helpers.
- `verB.py` and `rain_27581.out` — Example B: z3 output and independent brute-force verification.
- `testA.py`, `show5.py`, `region.py`, `misc.py` — Example A, the exceptional orbits, sampling of the bad regions, and statistics.

**Trust base.**

- Python `fractions` and integer arithmetic, used for every facet, face and index computation.
- z3's decision procedure for linear real arithmetic, which uses exact rationals. It supplies the unsat answers, 303 for Theorem B and 9 for the rule.
- Python `fractions` again, to re-check the witnesses z3 returned in the sat cases (the failure witnesses).
