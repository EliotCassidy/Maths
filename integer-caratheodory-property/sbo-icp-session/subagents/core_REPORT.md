# Core agent: SBO pairs containing a certified non-gammoid (report, written incrementally)

Work dir `/private/tmp/claude-501/s/818939804822/scratchpad/w16`; final scripts in `code/core/`.
Labels: **PROVED** (hand proof written here), **KNOWN** (cited), **EXACT** (exact computation), **SAMPLING**, **CONJECTURE**.

## 0. What is already covered elsewhere (KNOWN from the user's repo, read before starting)

The repo `integer-caratheodory-property/` already proves (computer-assisted drafts, checked internally):
- ICP for SBO pairs on **≤ 8 elements** (every rank), for **rank ≤ 3 or corank ≤ 3** pairs, and for faces of
  dimension ≤ 5 (all degrees) / ≤ 6 (degree ≤ 15);
- ICP for **sparse paving × sparse paving** pairs of any size (`matroids/extension.md`, no SBO needed);
- a "weakest splitting statement" search that already included pairs of SBO extensions of the Vámos matroid on 9 elements.

Consequently the first genuinely open instances with a non-gammoid have **n ≥ 9 elements, rank and corank ≥ 4,
not both sparse paving, dim Q ≥ 6**. Everything below targets exactly that window.

## 1. Certified non-gammoid SBO seeds (task 1)

**Certificate used (KNOWN).** Gammoids are representable over every infinite field (Mason 1972; Lindström 1973), so
they satisfy Ingleton's inequality
  r(A)+r(B)+r(A∪B∪C)+r(A∪B∪D)+r(C∪D) ≤ r(A∪B)+r(A∪C)+r(A∪D)+r(B∪C)+r(B∪D)
for all subsets A,B,C,D (Ingleton 1971). A violation inside a minor M/Z∖W lifts to M (add Z to all four sets; the
r(Z) terms cancel 5 against 5). So **every matroid with a Vámos minor is a non-gammoid**.

**EXACT (`cert.py`, `certex.py`).**
- V8 (CHs = P_i ∪ P_j for the five pairs (i,j) ≠ (2,3) of P0..P3) is a matroid, strictly two-sided SBO (C++ `sbo` and
  pure-Python `sbo_strict.py` agree), and violates Ingleton at (A,B,C,D) = (P0,P1,P2,P3), deficit 1.
- Single-element extensions of V8 by random linear subclasses of hyperplanes (`seeds16.py`): of 60 sampled
  extensions, 52 are strictly SBO; among them several are **neither paving nor copaving** (e.g. 97, 98, 109, 111, 112,
  113 bases). All contain V8 as a deletion, hence are certified non-gammoids.

**Status of the project's earlier examples (EXACT).** Ingleton searched over all A,B,C,D of size ≤ 2 inside every
contraction by |Z| ≤ 2, for M and M*; Mason–Ingleton transversality on cyclic flats:

| example | Ingleton violation (M or M*) | gammoid certificate |
|---|---|---|
| A: N (8 el., rank 4) | none | **N* is transversal (full Mason–Ingleton test, 7 cyclic flats)** ⇒ N is a strict gammoid; explicit presentation of N as a contraction of a transversal matroid with \|Z\| = 2 found and re-verified by brute-force matching (`gammoid_search.py`). **Example A is a gammoid pair: already solved (GR Thm 11 / bridge TU-WUC).** |
| B: N (8 el., sparse paving, 5 CHs) | none | not transversal, not cotransversal; status unknown (8 elements: covered by the repo anyway) |
| D: M1, M2 (10 el., rank 4) | none | neither transversal nor cotransversal; M1 has no presentation T/Z with \|Z\| ≤ 1 (M1* none with \|Z\| = 0); status **unknown** |
| cf11, cf13a/b, cand15, best annealed instance (annd23) | none | status unknown (M2 of cf11 and of annd23 = partition, gammoid) |

So **none of the previously studied "hard" examples is certified non-gammoid**, and Example A is certifiably a
gammoid pair. Before this report, the only certified-non-gammoid data in the project were the repo's
weak-splitting runs on Vámos extensions.

(Gammoid search by z3 is exponential; for V8 — negative control — |Z| ≤ 2 is unsat in 178 s, |Z| = 3 times out; so
"no small presentation" is inconclusive for D etc.)

## 2. Structure theorem for split vertices when one matroid is sparse paving (task 2; no SBO used)

**Setting ("caps class").** M1 sparse paving of rank r with circuit-hyperplane family X₁, M2 an *arbitrary* matroid,
X = X₁ ∩ B(M2). Then Q = B(M1) ∩ B(M2) = conv(B(M2) ∖ X). This class contains every pair (Vámos-type sparse paving
SBO matroid, any SBO matroid), so it contains certified non-gammoid pairs, and it is strictly larger than everything
proved so far for paving M1 (there M2 was a partition matroid).

**Lemma 2.1 (caps; PROVED).** For H ≠ H′ in X, |H ∩ H′| ≤ r − 2. For H ∈ X put Cap_H = B(M2) ∩ {x(H) ≥ r − 1}. Then
(a) Cap_H = conv(H ∪ N(H)), N(H) = {H − a + b ∈ B(M2)}; (b) the caps are pairwise interior-disjoint;
(c) Q = B(M2) ∩ ⋂_{H∈X} {x(H) ≤ r − 1} and the cap facet is C_H := Q ∩ {x(H) = r−1} = conv N(H) = χ_H + R(Γ_H), the
root polytope of the bipartite exchange graph Γ_H (edge ab iff H − a + b ∈ B(M2)).
*Proof.* (a) B(M2) lies in the vertex cone H + cone(N(H) − H) (edges of a base polytope are single exchanges) and
every generator lowers x(H) by exactly 1, so the part of that cone with x(H) ≥ r−1 is conv(H ∪ N(H)) ⊆ B(M2).
(b) x(H) + x(H′) = x(H ∪ H′) + x(H ∩ H′) ≤ r + (r − 2) on B(M2). (c) By (a),(b) cutting each cap removes exactly the
vertex H and creates no new vertex. ∎
*Faces.* Every face G of Q is either **type I**: G = conv(B(N) ∖ X) full-dimensional in a face B(N) of B(M2) (N a direct
sum of minors of M2), or **type II**: G ⊆ C_H for some H ∈ X, and then G = χ_H + R(Γ′) for a subgraph Γ′ of Γ_H (faces
of C_H are faces of a root polytope). (If a face is not full-dimensional in its minimal matroid face, some cap
inequality is an implicit equality on it.)

**Proposition S (split index formula; PROVED).** Split at e, vertex (q0, q1) of D(p), minimal faces G0 ⊆ F0,
G1 ⊆ F1, E′ = E − e. Give each side i a partition 𝒫_i of E′ and a set U_i of extra rows:
- type I: 𝒫_i = components of N_i (loops/coloops = singletons), U_i = ∅;
- type II (G_i = χ_{H′} + R(Γ′), H′ = H or H − e): 𝒫_i = components K_1,…,K_c of Γ′ plus singletons {f}, f ∉ V(Γ′);
  U_i = {u_i}, u_i = χ_{V(Γ′) ∖ H′}.
Let Γ_B be the bipartite multigraph on 𝒫_0 ⊔ 𝒫_1 with one edge per element f ∈ E′ (joining its two blocks), β its
cyclomatic number, c_1,…,c_β the ±1 fundamental-cycle vectors, φ(y) = (⟨y, c_j⟩)_j ∈ Z^β. Then

  **index of the split vertex = [Z^β : Z⟨φ(u) : u ∈ U_0 ∪ U_1⟩]**   (and β ≤ |U_0| + |U_1| ≤ 2).

*Proof.*
1. Tangent spaces. Type I: T_i = {y : y(K) = 0 for all components K} (dim B(N) = |E| − #components; standard).
   Type II: the vectors e_b − e_a (ab ∈ Γ′) span W = {y : supp y ⊆ V(Γ′), y(K_l) = 0 ∀l} (rank of a connected bipartite
   incidence is |K_l| − 1), and the affine functional y ↦ y(V(Γ′) ∖ H′) equals 1 on every generator, so
   T_i = W ∩ {y(V(Γ′)∖H′) = 0}. So T_i = {y : ⟨ρ, y⟩ = 0 for ρ ∈ 𝓡_i}, 𝓡_i = {χ_B : B ∈ 𝒫_i} ∪ U_i.
2. The row lattice of 𝓡_i is saturated (type I: disjoint blocks; type II: an integral y = Σ α_l χ_{K_l} + Σ β_f e_f + γ u
   has α_l = y on K_l ∩ H′ ≠ ∅, then γ = y − α_l on K_l ∖ H′ ≠ ∅, so all coefficients are integral). Hence
   L_i^⊥ := Z^{E′} ∩ T_i^⊥ = Z𝓡_i.
3. **Duality lemma (PROVED here).** For primitive A, B ⊆ Z^m with span A ∩ span B = 0,
   [(A+B)^sat : A + B] = [Z^m : A^⊥ + B^⊥]. Proof: let i₁ be the left side and ρ: Z^m → A* ⊕ B*, y ↦ (y|_A, y|_B). Since
   U = (A+B)^sat is primitive, Z^m → U* is onto, and U* ⊆ (A⊕B)* has index i₁, so [A*⊕B* : ρ(Z^m)] = i₁; also
   ker ρ ⊆ A^⊥ + B^⊥. ρ(A^⊥) = 0 ⊕ (restriction of (Z^m/A)* to the image B̄ of B in the free group Z^m/A), which has
   index [B̄^sat : B̄] = [U/A : (A+B)/A] = i₁ in B*; symmetrically ρ(B^⊥) has index i₁ in A*. Hence
   [Z^m : A^⊥ + B^⊥] = [ρ(Z^m) : ρ(A^⊥) + ρ(B^⊥)] = i₁² / i₁ = i₁. ∎
   So index = [Z^{E′} : Z𝓡_0 + Z𝓡_1] (T0 ∩ T1 = 0 makes this finite).
4. The block rows form the incidence matrix of the bipartite graph Γ_B: TU, row lattice saturated, equal to
   Z^{E′} ∩ (cycle space)^⊥ = ker φ; φ is onto (a non-tree edge f_j has φ(e_{f_j}) = ±unit). Hence
   Z^{E′}/(Z𝓡_0 + Z𝓡_1) ≅ Z^β / Z⟨φ(u)⟩. ∎

**Corollary S1 (PROVED).** If both sides are type I, the vertex is good. In particular *every* split vertex of every
face of a matroid base polytope is good, so (Theorem 1's induction) every matroid base polytope has a weak unimodular
cover on every face — a 10-line proof of a weak form of Backman–Liu's unimodular triangulation theorem (KNOWN, stronger).

**Corollary S2 (PROVED).** If every type-II side has a *connected* exchange subgraph (c = 1), the vertex is good:
{K, K ∖ H′} ∪ singletons is laminar, a partition is laminar, and a union of two laminar families is TU, so Z𝓡_0 + Z𝓡_1
is saturated and of full rank. **Hence a bad split vertex in the caps class always has a type-II side G_i that is a
free join R(K_1) * ⋯ * R(K_c) with c ≥ 2** (a face of a cap facet whose exchange graph is disconnected).

**EXACT check (`caps_classify.py`).** 50 pairs (M1 = random sparse paving SBO extension of V8 on 9 elements, certified
non-gammoid; M2 = random strictly-SBO gammoid of rank 4) plus 6 mixed pairs; fam enumerates every split join with its
exact integer index; for every bad join I classified both sides and recomputed the index from Proposition S.
**21,658 bad joins, formula = exact index in all of them**; observed types: II/II (β = 2) and I/II, II/I with β = 1
and c = 2 on the type-II side; never a bad join with all type-II sides connected — as Corollary S2 predicts.

Interpretation. The only obstruction in this class is a "disconnected cap face": q_i sits in a cap facet C_H as a
convex combination of exchanges of H in ≥ 2 different components of the exchange graph. In the non-IDP example
M(K₄) × (opposite-edge pairs) this is exactly what happens (each side is an edge H−a₁+b₁ — H−a₂+b₂ of a parity
tetrahedron, c = 2). Corollaries S1–S2 use no SBO, so SBO must exclude *simultaneous* disconnected-cap obstructions at
every element; this is the precise target for the caps class.
