# General / paving rainbow case: report of the general agent

(Resumed from an interrupted agent whose scratch scripts were in `scratchpad/w8`; I re-read and re-ran all of them before using anything. `lbcase.py` was an unfinished experiment and is not used.)

Scripts: `/Users/cassidy/Documents/Maths/sbo-icp-session/code/general/` (compile `c++ -O2 -o sbo sbo.cpp` there first; Python venv `scratchpad/venv`).

**Status summary (updated as work proceeds)**

- **PROVED (Part 1): Theorem P′.** If N is a *paving* SBO matroid of rank m on {a₁,b₁,…,a_m,b_m} and M₂ is the partition into pairs, every face of B(N) ∩ B(M₂) has a weak unimodular cover, hence affine ICP in every degree, **in every rank**. This strictly extends the sparse-paving theorem of `conjP_REPORT.md`.
- **Part 2 (computed, exact).** Example D and three new PY-failing SBO pairs satisfy Lemma SS on every face of dimension ≥ 5. So they have a WUC, hence ICP in all degrees (§7).
  - Coordinate-only slack rules fail.
  - The facet-anchored split rule **R2s** (Conjecture R2s) held everywhere tested.
  - PY failure is caused by "broken complete quadrilaterals", which SBO permits (§6–7).
- **Part 3.** No SBO instance with a point lacking a saturated join was found, so no ICP test at kp was needed (§8).

---------------------------------------------------------------------------------------------------

## 1. Rainbow polytope of a paving matroid: exact H-description and faces

**Setting.** N paving of rank m on E = {a_k, b_k : k ∈ [m]}; identify a transversal with y ∈ C_m = {0,1}^m (y_k = 1 iff a_k chosen). V = transversal bases, X = C_m ∖ V = transversal non-bases, Q = conv V.

**Subcubes.** A subcube is K = (F, c): F ⊆ [m] the fixed coordinates, c ∈ {0,1}^F, S = [m]∖F free. For subcubes K, L put δ(K,L) = #{k ∈ F_K ∩ F_L : c_k ≠ c'_k} (= Hamming distance between K and L).

**Lemma 1.1 (structure of X).** Each transversal non-basis T lies in a unique hyperplane H_T (paving: rank T = m−1). For a hyperplane H containing a transversal, the transversals in H form the subcube K_H with S = {k : a_k,b_k ∈ H}, F = {k : |H ∩ {a_k,b_k}| = 1}, c = the side in H. Hence X = ⊔_H K_H, and for distinct such H, H′:

  |H ∩ H′| = m + |S∩S′| − δ(K_H,K_{H′}) ≤ m − 2  ⟺  **δ(K,K′) ≥ 2 + |S ∩ S′|**   (paving condition).

*Proof.* Count: |H∩H′| = 2|S∩S′| + |F∩S′| + |S∩F′| + |F∩F′| − δ and m = |S∩S′|+|F∩S′|+|S∩F′|+|F∩F′|. Two distinct hyperplanes of a paving matroid of rank m meet in a flat of rank ≤ m−2, i.e. in ≤ m−2 elements. ∎

Consequences used below: (i) distinct subcubes are at Hamming distance ≥ 2, so **two adjacent points of X lie in the same subcube**; (ii) the neighbours N(K) = {points at distance exactly 1 from K} are all in V. We may assume Q is full-dimensional (otherwise pass to the cube face it spans, see Lemma 1.3); then every K has |F| ≥ 2 (|F| = 1 would put a whole cube facet into X).

**Theorem 1.2 (H-description).** With σ_K(y) := Σ_{k∈F} |y_k − c_k| (linear on the cube: Σ_F s_k(c)(y_k − c_k), s_k(c) = 1 − 2c_k),

  Q = [0,1]^m ∩ ⋂_{K} {σ_K ≥ 1}.

The cut of K is a facet (for |F| ≥ 2): {y ∈ Q : σ_K = 1} = Δ_F(c) × [0,1]^S, where Δ_F(c) = conv{c ⊕ e_j : j ∈ F}. The lattice distance of a vertex v from it is σ_K(v) − 1 = d_F(v,c) − 1 (normal ±1-vector, primitive).

*Proof.* "⊆": a point of V lies in no K, so σ_K ≥ 1 by integrality. "⊇": if σ_K(y) = 1, then y ∈ [0,1]^m ∩ {σ_K = 1} = Δ_F(c) × [0,1]^S, whose vertices (c⊕e_j, z) are at distance 1 from K, hence in V by (ii). Otherwise y is in a face of the right-hand side touching no cut; a vertex of that face is a cube vertex with σ_K ≥ 1 > 0 for all K, so in V. ∎

**Lemma 1.3 (faces).** Every face G of Q is either
- (a) contained in a cut facet, hence a face of Δ_F(c) × [0,1]^S, which is again a product Δ_{F′} × [0,1]^{S′} (in its own affine lattice); or
- (b) G = Q ∩ K′ for a cube face K′ in which G is full-dimensional; then G = conv(K′∖X) is a polytope of the same type in the unimodular chart Z^{S′} with code X ∩ K′, and **the paving condition and (N′) below are inherited**.

*Proof.* If a cut is tight on G, (a). Else G = Q ∩ K′ with K′ the cube face of the tight cube inequalities; a relative-interior point of G is in relint K′ and strictly inside every cut, so G is full-dimensional in K′. Inheritance: if K∩K′ and L∩K′ are nonempty then c_K, c_L agree with K′ on its fixed coordinates, so δ is unchanged and free sets only shrink. 3-faces of K′ are 3-faces of C_m. ∎

**Lemma 1.4 (products Δ × cube are trivially fine).** In P = Δ_{F′}(c) × [0,1]^{S′} every vertex has lattice distance ≤ 1 from every facet (facets are y_k = 0, 1 with y_k primitive on the affine lattice, since y_k takes two values differing by 1 on vertices). Hence every ray from a vertex v through p ∈ relint P leaves through a facet at distance 1: (PY) holds, and the face family of products is closed. ∎

**Condition (N′).** No 3-dimensional face of C_m meets X in exactly one parity class (four points pairwise at distance 2). (For sparse paving this is the old (N).)

**Proposition 1.5 (SBO ⇒ (N′)).** If N is paving and SBO, X satisfies (N′).

*Proof.* Let K₃ be a 3-face on coordinates {i,j,k} with X ∩ K₃ = one parity class P₀; the other class P₁ ⊆ V. Let C be the m−3 elements fixed by K₃ and D their partners; C is independent (it lies in a basis from P₁). N′ = N/C ∖ D has rank 3 on {a_i,b_i,a_j,b_j,a_k,b_k}; its bases are the triples T′ with T′ ∪ C a basis of N. The four triples of P₀ are dependent and pairwise meet in one element (a complete quadrilateral); the four of P₁ are bases. Any other triple has the form {a_i, b_i, z} (up to renaming). There is a triple of P₀ containing a_i and z, say T′; let H be the hyperplane spanned by T′ ∪ C. If {a_i,b_i,z} ∪ C were dependent it would lie in a hyperplane H′ ⊇ C ∪ {a_i, z}, which meets H in ≥ m−1 elements, so H′ = H. Then H contains a_i and b_i, i.e. coordinate i is free in K_H, so K_H also contains the transversal obtained from T′ ∪ C by switching a_i → b_i, which is in P₁ — contradiction. So N′ has exactly the four quadrilateral triples as non-bases: N′ ≅ M(K₄), which is not SBO (strict brute force, `test_sbo.py`: `MK4 NOTSBO`). SBO is minor-closed. ∎

*Computed:* among 450 random paving subcube codes at m = 5, 6 without imposing (N′), (N′) ⟺ "N_X strictly SBO" in every case (`t2.py`: m=5: 257 (N′)&SBO, 43 ¬(N′)&¬SBO; m=6: 142 / 8). Here N_X is the paving matroid whose big hyperplanes are exactly the H_K. (Only "⇒" is proved.)

---------------------------------------------------------------------------------------------------

## 2. (PY) in explicit form

For a vertex v and p ∈ int Q put δ_k = |p_k − v_k|, M_v = max_k δ_k. For a subcube K let D = (v ⊕ c) ∩ F, d = |D|, F∖D the agreeing fixed coordinates. Along y(s) = v + s(p − v): cube facets not through v are reached at s = 1/δ_k (distance 1); σ_K(y(s)) = d − s(δ(D) − δ(F∖D)), so the K-cut (distance d − 1) is reached at s = (d−1)/(δ(D) − δ(F∖D)).

**Definition.** K *captures* v (at p) if d ≥ 3 and λ_K(v) := (δ(D) − δ(F∖D))/(d−1) > M_v.

As in conjP Lemma 1: if no K captures v, a facet at lattice distance 1 is hit first (ties allowed), and ({v}, G) with G the minimal face of the exit point is a saturated join (Theorem 12 of ssproof with G₀ = {v}). (PY) at p ⟺ some vertex is uncaptured.

**Slack form.** With q^K_k = |p_k − c_k| (k ∈ F) and slack s_K = σ_K(p) − 1 = Σ_F q^K − 1 > 0, one has λ_K(v) = 1 − s_K/(d−1). Hence

  K captures v ⟺ d ≥ 3, q^K_k > s_K/(d−1) for k ∈ D, and |p_k − v̄_k| > s_K/(d−1) for k ∈ S_K

(the condition for k ∈ F∖D is automatic, by the argument of conjP Lemma 1(a)).

---------------------------------------------------------------------------------------------------

## 3. Lemma A′ (antipodal lemma for subcubes)

**Lemma A′.** Let X be a union of subcubes pairwise at Hamming distance ≥ 2 and p ∈ int Q. If v, v̄ ∈ V, K captures v and K′ captures v̄, then K = K′.

*Proof.* Work with δ = δ^v (so δ^{v̄} = 1 − δ), α = max δ = M_v, β = min δ (M_{v̄} = 1 − β). For each coordinate let ε_k = +1 if k ∈ F_K and c_k ≠ v_k, −1 if k ∈ F_K and c_k = v_k, 0 if k ∈ S_K; ε′_k likewise for K′ (still relative to v). Then D = {ε = 1}, D′ (for v̄) = {ε′ = −1}, and the two capture inequalities read

  Σ ε_k δ_k > (d − 1)α,   Σ ε′_k δ_k − Σ ε′_k > (d′ − 1)(1 − β),   d = #{ε = 1}, d′ = #{ε′ = −1}.

Adding and bounding δ_k ≤ α where ε_k + ε′_k > 0 and δ_k ≥ β where it is < 0 gives f(α, β) > 0 for an affine f on the triangle 0 ≤ β ≤ α ≤ 1. Its vertex values are
- f(0,0) = 1 − #{ε′ = +1}; and #{ε′ = +1} ≥ 1, otherwise v ∈ K′;
- f(1,1) = 1 − #{ε = −1}; and #{ε = −1} ≥ 1, otherwise v̄ ∈ K;
- f(1,0) = Σ_k g(ε_k, ε′_k) + 2 with g = max(ε+ε′,0) − ε′ − [ε=1] − [ε′=−1]. A 9-entry table gives g = −1 exactly for (ε,ε′) ∈ {(1,−1), (−1,1)} and g = 0 otherwise. So f(1,0) = 2 − δ(K,K′).

If K ≠ K′, δ(K,K′) ≥ 2 and all three values are ≤ 0, contradiction. ∎

*Check (exact, `lemA_types.py`).* WLOG δ is constant on each of the 9 types (the feasible set is convex and invariant under permuting coordinates of one type). Every type-count vector with m ≤ 11 (22,029 non-trivial systems at m = 11, all m ≤ 11 done): z3 **unsat** when δ(K,K′) ≥ 2 (`lemA_d2.log`). Negative control with δ(K,K′) ≥ 1 (`lemA_d1.log`): sat systems appear from m = 5 on, all with δ(K,K′) = 1.

---------------------------------------------------------------------------------------------------

## 4. Lemma B′ (two-cut lemma for subcubes)

**Lemma B′.** Let K₀ ≠ K₁ be subcubes with δ(K₀,K₁) ≥ 2, p ∈ (0,1)^m with 0 < s₀ := s_{K₀}(p) ≤ s₁ := s_{K₁}(p). Let w satisfy either
- (t = 1) |(w ⊕ c₀) ∩ F₀| = 1 (w arbitrary on S₀), or
- (t = 2) S₀ = ∅ (K₀ is a single point) and d(w, c₀) = 2.

Then K₁ does not capture both w and w̄.

*Proof.* Flip coordinates (cube symmetries preserve everything) so that c₀ = 0 on F₀, c₁ = 0 on F₁∖F₀, w = 0 on S₀ ∩ S₁. Put Y = {k ∈ F₀∩F₁ : c₁,k = 1}, so |Y| = δ(K₀,K₁) ≥ 2, and q₁ = q^{K₁}: q₁ = 1 − p on Y, q₁ = p on F₁∖Y. Write σ = s₁. Classify coordinates into nine types with counts n₁,…,n₉:

| type | where | w | in D = (w⊕c₁)∩F₁? |
|---|---|---|---|
| T1 / T2 | F₀∩F₁∖Y | 0 / 1 | D′ / D |
| T3 / T4 | Y | 0 / 1 | D / D′ |
| T5 / T6 | F₀∖F₁ | 0 / 1 | (free in K₁) |
| T7 / T8 | F₁∖F₀ | 0 / 1 | D′ / D |
| T9 | S₀∩S₁ | 0 | (free) |

Here D′ = F₁∖D, a = |D| = n₂+n₃+n₈, b = |D′| = n₁+n₄+n₇, and t = n₂+n₄+n₆ (the coordinates of F₀ where w ≠ c₀ = 0).

Suppose K₁ captures w and w̄ (so a, b ≥ 3). Put u = σ/(a−1), v = σ/(b−1). By §2 (slack form, applied to w and to w̄):
- q₁,k > u on D, q₁,k > v on D′;
- for k ∈ S₁: |p_k − w̄_k| > u and |p_k − w_k| > v.

In particular p_k > v on T1, T5, T7, and p_k > u on T2, T6, T8.

*Step 1: σ < 1.* σ + 1 = q₁(F₁) > a·u + b·v = σ(a/(a−1) + b/(b−1)) > 2σ.

*Step 2: slack comparison.* s₀ + 1 = p(F₀) and σ + 1 = q₁(Y) + p(T1) + p(T2) + p(T7) + p(T8). With p(Y) = |Y| − q₁(Y), s₀ ≤ σ becomes q₁(Y) ≥ |Y|/2 + (p(T5)+p(T6) − p(T7) − p(T8))/2, hence

  σ + 1 ≥ |Y|/2 + p(T1) + p(T2) + ½(p(T5)+p(T6)+p(T7)+p(T8)) > |Y|/2 + σΦ,

where Φ = (n₁ + (n₅+n₇)/2)/(b−1) + (n₂ + (n₆+n₈)/2)/(a−1). (The inequality is strict as soon as Φ > 0.) So a contradiction follows once

  (|Y| − 2)/2 ≥ σ(1 − Φ), with strictness.   (★)

Since σ < 1, (★) holds if |Y| ≥ 4. The remaining cases:

*t = 1.*
- j ∈ T4 (n₄ = 1). Then b − 1 = n₁ + n₇ ≥ 2 and the first term of Φ is ≥ ½. If n₃ = 1: a − 1 = n₈ and the second term is ½, so Φ ≥ 1. If n₃ = 2: |Y| = 3, and (★) reads ½ ≥ σ(1−Φ), true since Φ ≥ ½ and σ < 1.
- j ∈ T2 or T6 (n₄ = 0, |Y| = n₃). Then b = n₁ + n₇ ≥ 3 and the first term is (n₁ + (n₅+n₇)/2)/(n₁+n₇−1) > ½. The second term is (1 + n₈/2)/(n₃+n₈) for T2 and ((1+n₈)/2)/(n₃+n₈−1) for T6; both equal ½ when n₃ = 2, giving Φ > 1. If n₃ = 3, (★) reads ½ ≥ σ(1 − Φ) with Φ > ½.

*t = 2, S₀ = ∅* (n₇ = n₈ = n₉ = 0; Φ = (n₁ + n₅/2)/(b−1) + (n₂ + n₆/2)/(a−1)).
- n₄ = 2: a = n₃ ≥ 3, so |Y| ≥ 5.
- n₂ = 2: b = n₁ ≥ 3, first term n₁/(n₁−1) > 1.
- n₆ = 2: a = n₃ ≥ 3. If n₃ = 3, (|Y|−2)/2 = ½ and the second term is ½; otherwise |Y| ≥ 4.
- n₂ = n₄ = 1: b = n₁ + 1, so n₁ ≥ 2 and the first term is ≥ 1.
- n₂ = n₆ = 1: b = n₁ ≥ 3, first term > 1.
- n₄ = n₆ = 1: a = n₃ ≥ 3, so |Y| ≥ 4. ∎

*Remarks.*
1. Lemma B′ is false for t = 2 when K₀ has free coordinates. The smallest exact witness (`lemB_t2.log`) is m = 7 with types (T4, T7, T8) = (2, 1, 4) and p = 57/92 on T4, 3/23 on T7, 2/23 on T8. This is why the rule below uses t = 1 whenever S₀ ≠ ∅.
2. The free-coordinate constraints for k ∈ S₁ (types T5, T6) are needed. Dropping them gives sat systems from m = 8 on (`lemB_drop.py`).

*Check (exact, by type symmetrisation).* All type vectors with paving δ(K₀,K₁) ≥ 2 + n₉ were tested with z3, all **unsat**:
- t = 1, m ≤ 12: 5,528 systems at m = 12 (`lemB_t1.log`);
- t = 2 with S₀ = ∅, m ≤ 14 (`lemB_t2pt.log`).

---------------------------------------------------------------------------------------------------

## 5. Theorem P′ and the consequence

**Theorem P′.** Let X ⊆ C_m be a union of subcubes satisfying the paving condition δ(K,L) ≥ 2 + |S_K∩S_L| and (N′), with Q = conv(C_m∖X) full-dimensional. Then (PY) holds at every p ∈ int Q. Explicitly:
1. let K₀ be a cut of minimal slack s_K(p);
2. if S₀ ≠ ∅, let w = (c₀ ⊕ e_j on F₀, z on S₀) with w̄ ∉ X;
3. if S₀ = ∅ (K₀ = {x₀}), let w = x₀ ⊕ e_j with w̄ ∉ X if possible, otherwise w = x₀ ⊕ e_i ⊕ e_j with w, w̄ ∉ X.

Then one of w, w̄ is an uncaptured vertex.

*Proof.*

*Existence of w.* w ∉ X always holds in step 2 and in the first option of step 3, since w is a neighbour of K₀.

- *S₀ ≠ ∅.* Suppose w̄ ∈ X for all j and z. Then for each j ∈ F₀ the subcube {c̄₀ ⊕ e_j} × {0,1}^{S₀} ⊆ X is connected, so it lies in one subcube K_j, with S_{K_j} ⊇ S₀. For j ≠ j′ (|F₀| ≥ 2), K_j and K_{j′} contain points at distance 2. If K_j ≠ K_{j′}, paving gives δ ≥ 2 + |S₀| ≥ 3, a contradiction. So all K_j equal one L. L contains points taking both values at every k ∈ F₀, so S_L ⊇ F₀ ∪ S₀ = [m], and L is the whole cube. Contradiction.
- *S₀ = ∅, with N(z) ⊆ X for z = x̄₀.* First, z ∉ X: otherwise its subcube would contain all of N(z) and be the whole cube. Next, z ⊕ e_i ⊕ e_j ∉ X: otherwise it would be adjacent to z⊕e_i ∈ K_i and to z⊕e_j ∈ K_j, so K_i = K_j would contain z. Finally, if every x₀ ⊕ e_i ⊕ e_j lay in X, take subcubes L_{ij} ∋ x₀ ⊕ e_i ⊕ e_j. Each fixes i and j, since x₀⊕e_i ∉ X. Hence L₁₂, L₁₃, L₂₃ are distinct. Then x₀ ⊕ e₁ ⊕ e₂ ⊕ e₃ ∉ X, because it is adjacent to points of two distinct subcubes. So the 3-face on {1,2,3} at x₀ meets X in exactly the parity class of x₀, contradicting (N′).

*Conclusion.* If both w and w̄ were captured, Lemma A′ makes them captured by a single K₁. K₁ ≠ K₀, since d_{F₀}(w, c₀) ≤ 2 < 3. Minimality gives s₁ ≥ s₀, which contradicts Lemma B′. ∎

**Corollary P′ (main result of Part 1).** Let N be a paving SBO matroid of rank m on {a₁,b₁,…,a_m,b_m} and M₂ the partition matroid into the pairs. Then every face of B(N) ∩ B(M₂) has a weak unimodular cover. Hence the common-base polytope has the affine ICP in every degree (Lemma 0 of split_saturation.md), in every rank.

*Proof.*
1. The transversal chart is unimodular, and V is the set of common bases.
2. By Lemma 1.1 and Prop. 1.5, X satisfies the paving condition and (N′).
3. By Lemma 1.3, every face is a product Δ × cube (Lemma 1.4) or a full-dimensional polytope of the same type in a smaller cube, with the hypotheses inherited.
4. Every such face has (PY) at every relative-interior point: by Theorem P′, Lemma 1.4, or trivially in dimension ≤ 2.
5. Theorem 12 of ssproof_REPORT.md (pyramid case), applied by induction on dimension, finishes the proof. ∎

This contains the sparse-paving theorem (all subcubes are points, Lemma B′ with S₀ = ∅) as a special case.

**Corollary P‴ (copaving).** The rainbow polytope of N* is the antipodal image y ↦ 1−y of that of N, since T is a basis of N iff E∖T, the complementary transversal, is a basis of N*. SBO is closed under duality. Hence Corollary P′ also holds when N is **copaving** SBO.

**Corollary P″ (where SBO enters).** For a paving N (rainbow with the pairs), the following are equivalent:
- (N′);
- the rainbow polytope Q is IDP;
- every face of Q has a WUC;
- the affine ICP holds in every degree.

SBO implies all four.

*Proof.*
- (N′) ⇒ WUC is Theorem P′ with Lemmas 1.3–1.4.
- WUC ⇒ ICP ⇒ IDP is standard.
- IDP ⇒ (N′): if a 3-face K₃ has X∩K₃ equal to one parity class, then Q∩K₃ is a face of Q equal to the other parity class. That is a lattice tetrahedron of normalised volume 2, and twice its centroid is a lattice point of 2(Q∩K₃) that is not a sum of two vertices. Faces of IDP polytopes are IDP.
- SBO ⇒ (N′) is Prop. 1.5. ∎

So in the paving rainbow class **SBO is used only through the exclusion of M(K₄) minors of the special form N/C∖D**, which is exactly IDP. This supports the repository's stronger conjecture: IDP alone suffices for common-base polytopes.

**Exact computational checks of Part 1** (none of them is used by the proof):

| Script | Test | Result |
|---|---|---|
| `t3.py` | rule apex of Theorem P′, exit recomputed over the full H-description in Fractions; random paving (N′)-codes with subcubes of free dimension up to m−2; m = 6, 7, 8, 9, 10, 12; 60 codes × 90 points each | **0 failures** (32,400 points); (N′) enforced for m ≤ 9 |
| `t5.py` | targeted at the distance-2 branch (X ∋ 0 and all weight m−1 points, p near 0), m = 5–10, 3,000 points each | **0 failures**, distance-2 branch used at ≈ 95% of the points |
| `t1.py` (previous agent), `t4.py` | full (PY) z3 query, independent of the proof, with N_X strictly SBO (`sbo.cpp`); m = 6: 40 + 80 codes, m = 7: 30 codes | all **unsat** (PY holds) |
| `rule1.py` (previous agent) | per-code z3 Lemma A/B checks, m = 5 | 0 violations |

---------------------------------------------------------------------------------------------------

## 6. General rainbow SBO N: H-description, and where the Theorem P′ argument stops

**Theorem 6.1 (H-description, any matroid N).** Let N be any matroid of rank m on {a_k,b_k}. For A ⊆ E(N) define:
- F_A = {k : |A∩{a_k,b_k}| = 1};
- c_A = the side lying in A;
- f_A = #{k : a_k,b_k ∈ A};
- ρ_A = |F_A| + f_A − r_N(A).

Then the rainbow polytope is

  Q = [0,1]^m ∩ ⋂_A {σ_{K_A}(y) ≥ ρ_A},  where K_A = (F_A, c_A).

*Proof.* By Edmonds' intersection theorem, Q = B(N) ∩ B(pairs) = {x ≥ 0, x(A) ≤ r_N(A), x(a_k)+x(b_k) = 1}. Substitute x(a_k) = y_k and x(b_k) = 1−y_k. Then x(A) = f_A + |F_A| − σ_{K_A}(y). ∎

Each cut excludes the "ball" of radius ρ−1 around a subcube, and a vertex v is at lattice distance σ_K(v) − ρ from it. In the paving case only ρ = 1 cuts are needed (Thm 1.2). For N = M₁ ⊕ M₂* this is the common-base polytope of (M₁,M₂) itself, so the rainbow form changes nothing for Example D. (Being a pyramid apex is lattice-affine invariant.)

**Lemma 6.2 (Lemma A with radii; same proof as Lemma A′).** Capture now means λ_K = 1 − s_K/(d−ρ_K) > M_v. If v, v̄ ∈ V, (K,ρ) captures v and (K′,ρ′) captures v̄, the vertex values of the affine function f are:
- f(0,0) = ρ′ − σ_{K′}(v) ≤ 0;
- f(1,1) = ρ − σ_K(v̄) ≤ 0;
- **f(1,0) = ρ + ρ′ − δ(K,K′).**

So the antipodal lemma survives exactly when the two excluded balls are separated, δ(K,K′) ≥ ρ + ρ′. Nested or overlapping cuts (non-paving flats) break it.

**Why the P′ method cannot be the general rule.**
1. For N = M₁ ⊕ M₂* with r(M₁) ≠ |E|/2, V has **no antipodal pairs at all**: w̄ is the complement of a common base. Example D has rank 4 on 10 elements.
2. Even when antipodes exist, Lemma 6.2 needs separated cuts.
3. And (PY) itself fails for SBO pairs: Example D, and now three further SBO pairs (§7).

The paving case is exactly the case in which all cuts are radius-1 and pairwise separated (δ ≥ 2). That is what makes pyramids work there.

## 7. Exact join-menu computations on general SBO instances (Part 2)

**Tool.** `gpoly.py` computes everything for an arbitrary 0/1 vertex set V exactly:
- the saturated affine lattice chart Z^n ∩ aff V (integer kernel by unimodular column operations), giving lattice distances and indices in the true lattice;
- the complete facet list: qhull proposes candidates, each is verified exactly, and completeness is enforced by exact recursive gift-wrapping across every ridge;
- the face lattice;
- every full-dimensional join (G₀,G₁), with its index |det(L₀ basis, L₁ basis, b − a)| in the chart;
- the H-description of each join (facets F₀∗G₁ and G₀∗F₁).

`menu.py` / `uncovered()` then ask z3 for p with margin ε > 0 inside int Q and outside every join of a menu. "unsat" means the menu covers int Q: the uncovered set would be open, and by the closedness argument of ssproof Prop. 4 (sub-joins of saturated joins are saturated) the covered part of int Q is closed. "sat" returns an exact witness with a whole ε-ball uncovered.

Menus:
- **PY**: pyramids over distance-1 facets;
- **SS**: coordinate splits (Lemma SS);
- **W1**: splits along any functional of lattice width 1;
- **J**: all saturated joins (Conjecture J).

The facet lists were cross-checked against the brute-force `dim4/lib.facets` on 40 random 0/1 sets and on Example D (22 facets, identical), in `test_gpoly.py`. The join indices were cross-checked against the independent gcd-of-minors formula of `dim4/lib` (original coordinates) on 600 random split joins of Example D: 0 mismatches (`crosscheck_idx.py`). The same script places 200 random exact interior points of Example D, all of them, in some open saturated split join.

**Negative controls** (`control.py`), all behave as they must:
- BGHMW (IDP, no unimodular cover, dim 5): PY, SS, W1 and J all **sat**. For example, J leaves x = (27/52, 79/208, 25/52, 245/624, 79/208) uncovered.
- The parity tetrahedron: everything sat at (½,½,½).
- The odd parity class of the 5-cube: PY, SS and J sat.

**Results on SBO instances** (all matroids strictly SBO by `sbo.cpp`; `runcand.py`, `exAB.py`):

| instance | n | dim | #V | facets | full joins (index histogram) | PY | SS | J |
|---|---|---|---|---|---|---|---|---|
| Example D (`cand15b.txt`) | 10 | 6 | 24 | 22 | 30,363 ({1: 25398, 2: 4537, 3: 207, 4: 212, 5: 9}) | **fails** | holds | holds |
| `pyfail_cf11.txt` (new) | 9 | 6 | 27 | 22 | 20,847 ({1: 20349, 2: 480, 3: 18}) | **fails** | holds | holds |
| `pyfail_cf13a.txt` (new) | 9 | 6 | 26 | 23 | 26,186 ({1: 25244, 2: 876, 3: 66}) | **fails** | holds | holds |
| `pyfail_cf13b.txt` (new) | 9 | 6 | 27 | 22 | 20,847 | **fails** | holds | holds |
| `cand15.txt` | 11 | 6 | 26 | 21 | 26,412 (max index 5) | holds | holds | holds |
| Example A (rainbow chart) | 8 | 4 | 8 | 11 | 214 | holds | holds | holds |
| Example B (rainbow chart) | 8 | 4 | 11 | 13 | 601 | holds | holds | holds |
| ω-witness 𝒦-code, m = 5 | — | 5 | 25 | 17 | 9,138 | holds | holds | holds |

"holds" means z3 unsat over all of int Q; "fails" means sat with an open uncovered region. The new pairs come from the counterexample agent's `climbfar` CANDPAIR outputs (`cex_agent/runs/cf_1{1,3}.txt`); the pairs themselves are saved in `code/general/pyfail_*.txt`. PY-failure witnesses, each re-checked by `verify_py.py` (exact first exit of every vertex ray over the complete facet list):

- cf11: x = (25/39, 25/39, 27/52, 1, 27/52, 27/52, 27/52, 25/39, 0);
- cf13a: x = (29/70, 1, 113/210, 29/70, 29/70, 29/70, 41/105, 0, 29/70);
- cf13b: x = (3/7, 1, 37/84, 5/12, 17/42, 19/42, 3/7, 0, 3/7);
- Example D: x = (343/585, 439/1170, 257/585, 163/390, 242/585, 79/195, 328/585, 0, 19/45, 74/195).

**Indices of general joins.** Full-dimensional joins of index 5 exist in Example D and in cand15. So non-split joins can carry odd-prime obstructions too, which goes beyond the index 3 and 4 found by ssproof.

**Whole-polytope certificates (new, exact).** `faces_ss.py` runs the SS query on every face of dimension ≥ 5. Lemma SS holds on every one of them:
- **Example D: 23/23 faces;**
- **cf11: 23/23 faces;**
- **cf13a: 24/24 faces;**
- **cf13b: 23/23 faces.**

Lemma SS is known for every face of dimension ≤ 4 (dim4_REPORT). Theorem 1 of split_saturation.md then gives:

> **Corollary 7.1.** Example D and the SBO pairs cf11, cf13a and cf13b have a weak unimodular cover of every face. Hence their common-base polytopes have the affine ICP in every degree.

ICP for these dimension-6 instances was previously known only for k ≤ 15, from the repo's general dimension-6 bound.

**Slack-type rules** (`ruleC.py`, `rules2.py`, `rule5.py`, exact z3 over each rule's region):

| rule | statement | result |
|---|---|---|
| Rc1 | split at the coordinate whose cube facet has the minimal slack | **fails**: Example A at e = 0, x = (13/28, 13/28, 15/28, 15/28). It holds on Example D and cf11 |
| Rc2 | split at the coordinate closest to ½ | **fails**: Examples A and B (every e), and Example D (e = 3, 8) |
| R5 | if the minimal-lattice-slack facet Φ₀ is a coordinate facet {x_e = c}, split at e; otherwise R2s | **fails**: Example B, e = 0, x = (13/28, 15/28, 15/28, 15/28). It holds on Example A, the ω-witness, Example D, cf11 and cf13a |
| **R2s** | some good split vertex (G₀,G₁), at some e, with G₀ ⊆ Φ₀ or G₁ ⊆ Φ₀, where Φ₀ is a facet of minimal lattice slack | **holds** in every facet region of Examples A and B, **Example D (22/22), cf11 (22/22), cf13a (23/23)** and 9 random paving codes at m = 5 |
| R2 | as R2s but any saturated join | holds wherever R2s holds |

So the slack rule cannot pick the coordinate e alone, as Example B already showed in dimension 4. What survives so far is a rule that ties the split vertex to the minimal-slack facet. **Conjecture R2s (labelled):** in every Q ∈ 𝒞, at every p ∈ relint Q, there is a good split vertex with one side contained in a facet of minimal lattice slack at p.

In the paving class, the Theorem P′ join is ({w}, ·) with w on the facet of K₀ whenever w is uncaptured, which is the R2 shape. The case where the apex is w̄ is not of R2 shape, so R2 for pyramids is not what Theorem P′ proves.

**Anatomy of the PY failure in Example D** (`facet_types.py`, exact). Each facet was identified with an inequality of the matroid-intersection system. There are 10 facets x_e ≥ 0, 3 facets x_e ≤ 1 and 9 rank facets x(L) ≤ 2, with L a 3-element line of M₁ or M₂.

At the witness, every vertex's ray first hits one of eight line facets x(L) ≤ 2, at lattice distance 2. The lines are M₁: {0,1,3}, {0,8,9}, {1,4,5}, {3,4,8} and M₂: {1,2,9}, {1,6,8}, {2,5,8}, {3,5,6}.

So the far facets are 3-point lines, at distance 2 from bases disjoint from L. They play the role that the circuit-hyperplane corners play in 𝒦. Those lines pairwise overlap, so Lemma 6.2's separation condition fails.

**The far flats live in one 7-element flat** (`facet_types.py` plus rank computations). In all four PY-failure instances, the union of the capturing far flats is a 7-element set of rank r − 1:

| instance | M₁ capturing flats | M₂ capturing flats | union |
|---|---|---|---|
| Example D | lines {0,1,3}, {0,8,9}, {1,4,5}, {3,4,8} | lines {1,2,9}, {1,6,8}, {2,5,8}, {3,5,6} | M₁: {0,1,3,4,5,8,9}; M₂: {1,2,3,5,6,8,9}; rank 3 each |
| cf13a / cf13b | 5 lines | 3–4 lines | the same 7-element plane in M₁ and in M₂ |
| cf11 | 5 four-point planes | 3 four-point planes | the same 7-element rank-4 flat in both |

In Example D, each set of four lines is coplanar, and 5 of the 6 pairs of lines meet. It is a complete quadrilateral with one intersection point "split": the lines {0,8,9} and {1,4,5} are skew inside the plane. A planar complete quadrilateral would be M(K₄), which SBO forbids.

**This is where SBO must enter beyond Theorem P′.** In the paving rainbow class, the configuration that defeats pyramids is a genuine M(K₄) minor (Prop. 1.5), and (N′) kills it. In general common-base polytopes, pyramids are defeated by these *broken complete quadrilaterals*. SBO allows them (all four instances are strictly SBO), so pyramids genuinely fail. A proof must then use splits (Lemma SS holds at all these instances) or other joins, and would have to show that broken quadrilaterals in both matroids cannot also obstruct every split. Nothing proved here does that.

**Random non-adversarial SBO rainbow instances** (`rand_trans.py`):
- **Instances.** N is a random transversal matroid or a random cotransversal (strict-gammoid) matroid, of rank m on 2m elements. All were strictly SBO.
- **m = 6.** 20 instances of dimension 6, with 31–64 vertices. (PY) holds in every one.
- **m = 7.** 12 instances, of dimensions 6 and 7. (PY) holds in every one.

So PY failures are rare and only appear under adversarial search (`climbfar`). My own climbfar runs (`cfdata/cf6_*.txt`, `cf7_*.txt`, about 25 min each, 5 seeds) produced 5 further candidates: 4 at dimension 6 and 1 at dimension 7 (39 vertices, 351,995 full joins). Exact (PY) holds in all of them, so the floating-point far-exit score "near = 1" was a true near miss. The SS query on the dimension-7 instance was stopped unfinished; it is not needed, since (PY) already gives J there.

---------------------------------------------------------------------------------------------------

## 8. Part 3: points with no saturated join

**None was found.** Conjecture J was checked exactly (z3, all of int Q) in two groups:
- on every SBO instance in §7 where (PY) fails: Example D, cf11, cf13a and cf13b;
- on cand15, Examples A and B, and the ω-witness.

Lemma SS also holds on every face of dimension ≥ 5 of Example D, cf11, cf13a and cf13b. Those polytopes therefore have a WUC (Corollary 7.1). The only failures of J seen were the non-SBO, non-matroidal controls: BGHMW, the parity tetrahedron, and the odd parity class of the 5-cube. Since no SBO candidate arose, the direct exhaustive ICP test at kp was never triggered.

---------------------------------------------------------------------------------------------------

## 9. Status

**Proved (by hand; every step re-checked by exact computation):**
- Lemma A′ (subcube antipodal lemma).
- Lemma B′ (two-cut lemma for t = 1, and for t = 2 when K₀ is a point).
- Lemma 6.2: the radius version, with the exact failure condition δ < ρ + ρ′.
- Theorem 1.2, the H-description of the paving rainbow polytope, and Theorem 6.1, the H-description for general N.
- Lemma 1.3 (faces).
- Prop. 1.5: paving SBO ⇒ (N′).
- **Theorem P′**: for paving codes satisfying (N′), (PY) holds.
- **Corollary P′**: WUC, and hence affine ICP in every degree, for (paving SBO N, pairs) in every rank. This also covers copaving N (Cor. P‴) and blocks of size ≤ 2 after contracting forced elements.
- Corollary P″: in this class, (N′) ⟺ IDP ⟺ WUC ⟺ ICP.

**Computed (exact, reproducible):**
- Lemma SS and Conjecture J hold on all of int Q for Example D and three new PY-failing SBO pairs.
- These four pairs have a WUC (Corollary 7.1: Lemma SS on all faces of dimension ≥ 5, plus the dimension-4 theorem).
- Coordinate-only slack rules fail (Rc1, Rc2, R5). The facet-anchored rule R2s held everywhere tested.
- Anatomy of PY failure: broken complete quadrilaterals.

**Conjectures (labelled, unproved):**
- **R2s**: in every Q ∈ 𝒞, every p ∈ relint Q has a good split vertex with one side inside a facet of minimal lattice slack. Evidence:
  - Examples A and B;
  - Example D;
  - cf11 and cf13a (all facet regions);
  - 9 random paving codes at m = 5.
- **J** and **Lemma SS** in general remain open. No SBO counterexample is known.
- **(N′) ⟺ "N_X is SBO" for paving N_X.** Evidence: 450/450 random codes. Only "⇒" is proved.

**Open, and where a proof must go next.** A general proof cannot be pyramid-only: Example D and the three new pairs defeat pyramids. The obstruction is a pair of overlapping (non-separated) cuts. In matroid language, it is a broken complete quadrilateral of 3-point lines in a 7-point plane of each matroid. SBO permits that configuration; it forbids only the unbroken one, M(K₄). So beyond excluding M(K₄), SBO would have to enter through split saturation, via the face-graph criterion of ssproof §1 at a vertex chosen relative to the minimal-slack facet. That is what Conjecture R2s isolates.

---------------------------------------------------------------------------------------------------

## 10. Files (`code/general/`)

**Part 1**
- `pav.py` — subcube codes, cuts, capture, the canonical paving matroid N_X, and the z3 (PY) query. Written by the previous agent and re-checked.
- `ruleP.py` — the Theorem P′ rule and the exact first-exit computation.
- `lemA_types.py`, `lemB_types.py`, `lemB_run.py`, `lemB_drop.py` — type-symmetrised exhaustive checks of Lemmas A′ and B′.
- `t1.py`, `t2.py`, `t3.py`, `t4.py`, `t5.py`, `rule1.py` — random and targeted checks. The `.log` files hold their outputs.
- `sbo.cpp` / `sbolib.py` — strict two-sided SBO brute force. `test_sbo.py` confirms that M(K₄) is not SBO and that Example D is SBO.

**Part 2 and Part 3**
- `gpoly.py` — the exact general polytope, face and join library.
- `menu.py` — the PY / SS / W1 / J menus. `menu_exD.log` holds its Example D output.
- `control.py` (`control.log`) — negative controls.
- `cands.py` — loads candidate pairs from `cfdata/`, the climbfar outputs.
- `runcand.py`, `runcand_light.py` (`cand_*.log`, `candL_*.log`) — the menus on the candidates.
- `faces_ss.py` (`faces_*.log`) — Lemma SS on all faces of dimension ≥ 5.
- `verify_py.py` — independent re-check of the PY-failure witnesses.
- `facet_types.py` — facet identification and PY-failure anatomy.
- `rules.py`, `rules2.py`, `rules_cand.py`, `ruleC.py`, `rule5.py`, `exAB.py`, `exAB_R2.py` — the slack rules. `rules_exD.log`, `R2s_*.log`, `ruleC.log`, `rule5.log`, `rules2_m5.log`, `exAB*.log` hold their outputs.
- `crosscheck_idx.py` — independent check of the join indices.
- `rand_trans.py` (`rt*.log`) — random transversal and cotransversal instances.
- `pyfail_cf11.txt`, `pyfail_cf13a.txt`, `pyfail_cf13b.txt` — the new SBO pairs in which (PY) fails. Each file has the format "n / rank #bases bases… / rank #bases bases…", with bases as bitmasks.
