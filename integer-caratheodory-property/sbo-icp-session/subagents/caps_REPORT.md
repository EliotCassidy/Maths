# Sparse paving SBO × partition matroid with capacities: report of the caps agent

(Work dir `scratchpad/w13`; scripts copied to `code/caps/`. All decisions exact: z3 linear real arithmetic,
Python Fractions, integer determinants. `code/pavpart/plib.py` and `code/general/gpoly.py` reused unmodified.)

**Status: final.** Summary in §9. Main new result: Theorem 5.2 (an uncaptured pyramid apex exists whenever two finite
lemmas A‴, B‴ hold for the spec, no SBO), and Theorem 5.4 / Corollary 5.5 (A‴, B‴ verified for every relevant spec with
|E| ≤ 12, so **target (2) holds for |E| ≤ 12**; computer-assisted, two independent exact checks).

## 0. Setting

M₁ sparse paving of rank r on E = ⊔_j S_j, M₂ = ⊕_j U(c_j,S_j), Σc_j = r. X = circuit-hyperplanes of M₁ that are
M₂-bases (a code: |x △ x′| ≥ 4). Q = Π_jΔ(c_j,S_j) ∩ {y(E∖x) ≥ 1 : x ∈ X}; vertices = M₂-bases not in X.
Slack s_x(p) = p(E∖x) − 1 = Σ_{e∈x}(1−p_e) − 1. m_v = min(p_e (e∈v), 1−p_e (e∉v)).
x *captures* v iff d = |v∖x| ≥ 3 and s_x < (d−1)m_v (pavpart §6.1); v is a good pyramid apex if no x captures it.
By pavpart §6.1 (face reduction, per-block complementation) the target is: a saturated join at every interior
point of every full-dimensional instance with ≥ 2 blocks, all s_j ≥ 2c_j, some c_j ≥ 2.

## 1. Splits at a simplex-like block (proved; any paving M₁, no SBO)

**Proposition 1.1.** Let M₁ be paving (not necessarily sparse) and M₂ = ⊕_j U(c_j,S_j); let Q = B(M₁) ∩ B(M₂) be
full-dimensional in aff Π_jΔ(c_j,S_j) with all blocks non-trivial (0 < c_j < s_j). Let k be a block with
c_k ∈ {1, s_k − 1} and e ∈ S_k. Then at every p ∈ int Q, every vertex (q₀,q₁) of the split polytope D_e(p)
satisfies W ∩ S_k = ∅, where W = Frac(q₀) ∩ Frac(q₁). Consequently, **if m = 2, every split vertex at e is good**,
so p lies in a saturated join (split_saturation Thm 1), using only WUC of the proper faces G₀, G₁.

*Proof.* If c_k = 1: q₁ ∈ F₁ ⊆ {x_e = 1}; x(S_k) = 1 and x ≥ 0 force x_f = 0 for f ∈ S_k − e, so q₁ is integral on
S_k. If c_k = s_k − 1: q₀ ∈ F₀ ⊆ {x_e = 0}; x(S_k) = s_k − 1 and x ≤ 1 force x_f = 1 for f ∈ S_k − e, so q₀ is
integral on S_k. In both cases W ∩ S_k = ∅. The M₂-blocks on E′ = E − e are S_j (j ≠ k) and S_k − e (for M₂∖e
and M₂/e alike). By Theorem CS (R2s_REPORT §2, any paving M₁, any partition matroid) a vertex of index ≠ 1 has
index 2 and needs **two distinct** M₂-blocks meeting W in exactly two elements each. If m = 2 the only block
that can meet W is the block ≠ k, so the index is 1. ∎

**Remarks.** (a) Degenerate cases: p ∈ int Q is fractional everywhere, so every e is a split coordinate; t = p_e ∈ (0,1).
(b) Faces of Q are again laminar pairs or instances of the same class (pavpart §6.1), so the induction of
split_saturation Thm 1 applies; the WUC of the faces G₀, G₁ is the induction hypothesis.
(c) Together with the per-block complementation (sparse case, s_j ≥ 2c_j WLOG), Prop. 1.1 settles, for sparse
paving M₁ and also for arbitrary paving M₁, every interior point of every instance with **exactly two blocks one of which
has capacity 1 or co-capacity 1**. No SBO is used.

## 2. (PY) with capacities: computations (exact z3, no SBO imposed)

`t_py.py spec seed N mix`: random sparse codes (half greedy-maximal, some thinned), full-dimensional instances only;
z3 asks for an interior p at which **every** vertex is weakly captured (necessary for (PY) to fail).

| spec (s:c) | codes | (PY) fails somewhere |
|---|---|---|
| (4:2,2:1) | 299 | 0 |
| (4:2,3:1) | 300 | 0 |
| (5:2,2:1) | 300 | 0 |
| (5:2,3:1) | 300 | 0 |
| (6:2,2:1) | 300 | 0 |
| (6:3,2:1) | 300 | 0 |
| (6:3,3:1) | 300 | 0 |
| (7:3,2:1) | 300 | 0 |
| (8:4,2:1) | 300 | 0 |
| (4:2,4:2) | 300 | 0 |
| (4:2,2:1,2:1) | 300 | 0 |
| (5:2,2:1,2:1) | 300 | 0 |
| single blocks (5:2),(6:2),(6:3) 60 each, (8:4) 30 greedy | 210 | 0 |
| single block (7:3) | 6 greedy | 2 (both: X = a Fano plane, NOTSBO) |

Structured instances (`t_cayley.py`, `t_ag32.py`):
- (7:3,2:1) with X = {L+a : L ∈ F_a} ∪ {L+b : L ∈ F_b}, F_a a Fano plane, F_b a second Fano plane (disjoint from F_a, or
  partially overlapping lines removed) or empty: 9 instances, **(PY) holds** (z3 unsat), all NOTSBO.
- AG(3,2) (Steiner quadruple system, 14 planes) and 21 random sub-families, single block (8:4): (PY) holds, all NOTSBO.
- Fano × Fano in (7:3,7:3) (49 codewords, 1,176 vertices): z3 timed out (unknown) after 26 min.

**Observation 2.1.** In every exact test, (PY) failed only for the single block (7:3) with X = a complete Fano plane
(the pavpart §6.3 example; all 50/200 failures of pavpart's `py73` run and the 2 here are Fano planes). It never failed
with two or more non-trivial blocks, **even without SBO**, nor in a single block with any other code (e.g. a Fano plane
inside (8:4) does not break (PY)).

**Lemma 2.2 (where a Fano plane or a Pasch configuration can sit; proved).** Let X ⊇ {C ∪ L_i} with C an (r−3)-set and
L_i triples on a point set P disjoint from C. All C ∪ L_i are M₂-bases, so n_j := |L_i ∩ S_j| = c_j − |C ∩ S_j| does not
depend on i. Put π_j = |P ∩ S_j|.
(a) Fano plane (7 lines, each point on 3): 3π_j = 7n_j, so 7 | π_j and **P lies inside a single block** S_k, with
c_k ≥ 3 and s_k − c_k ≥ 4.
(b) Pasch configuration (4 triples pairwise meeting in one point, 6 points; = M(K₄), points = edges of K₄, lines =
triangles): 2π_j = 4n_j, so π_j ∈ {0,2,4,6}; a 2-point part must meet every triangle once, i.e. be an opposite pair of
edges. So the distribution over blocks is 6, 4+2, or 2+2+2. **The 2+2+2 case is exactly a parity class in a 2×2×2
sub-cube** (the (N′)-obstruction of K3m Prop 4.1); the 4+2 case lives in a (4:2)-type × (2:1)-type face.
*Proof.* Count incidences between P_j = P ∩ S_j and the lines. ∎

So for blocks with c_j ≤ 2, or with s_j − c_j ≤ 3 (e.g. (6:3)), no Fano plane exists at all.

## 3. The neighbour rule and SBO (exact z3)

**K3c′ (neighbour rule):** for every min-slack codeword x₀, some vertex w with |w∖x₀| = 1 is not captured.
`t_nb.py` asks z3 for interior p with x₀ of minimal slack and every neighbour of x₀ weakly captured.

| spec | SBO only? | codes | x₀ tested | failures |
|---|---|---|---|---|
| (7:3) | SBO | 1,149 | 4,922 | **0** |
| (7:3) | all | 399 (303 SBO) | 1,899 | 350, **all NOTSBO, all X = Fano plane** |
| (7:3,2:1) | SBO | 209 | 1,416 | 0 |
| (7:3,2:1) | all | 400 | 3,422 | 4 (NOTSBO, tie x₀ among several min-slack cuts; other vertices good) |
| (5:2,2:1,2:1) | SBO / all | 171 / 300 | 1,070 / 2,066 | 0 / 0 |
| (6:3), (6:3,2:1), (8:4), (4:2,2:1,2:1), (4:2,4:2) | all | 399–400 each | 1,348–2,929 each | 0 |
| (5:2,3:1), (6:2,2:1), (8:3) | all | 400 each | 2,083 / 1,950 / 2,394 | 0 |

`an73.py`: for single-block (7:3) codes, **SBO ⟺ no Pasch configuration** (0 mismatches in 400 random codes); the
neighbour rule fails only for the full Fano plane, not for codes containing a Pasch configuration only.
So SBO is far stronger than what pyramids need; the only pyramid obstruction seen is a Fano plane filling a whole
(7:3) block (and, in the all-binary case, the (N′) parity class).

## 4. The antipodal pair rule (Conjecture AP-c) is false, also under SBO

AP-c: x₀ min slack, w = x₀ − f + g a vertex, u a vertex with u ∩ w = ∅ ⇒ w or u not captured. (`t_pair.py`)

| spec | codes | pairs | both captured |
|---|---|---|---|
| (7:3) SBO only | 155 | 12,321 | 3,925 |
| (7:3,2:1) SBO only | 51 | 4,080 | 555 |
| (5:2,2:1) | 149 | 4,948 | 1,540 |
| (6:2,2:1), (7:2,2:1), (8:2,2:1) | 150 each | 7,500 each | 2,958 / 2,025 / 2,143 |
| (4:2,4:2), (5:2,4:2), (4:2,2:1,2:1), (4:2,3:1,2:1), (6:2,2:1,2:1) | 150 each | 2,072 / 7,338 / 1,491 / 3,490 / 7,500 | **0** |

Exact witness (verified with Fractions, `chk_pair.py`): (5:2,2:1), S₁ = {0,…,4}, S₂ = {5,6}, X = {046, 126, 345},
x₀ = 126, w = 026, u = 135, p = (17/20, 1/10, 17/20, 1/10, 1/10 | 1/8, 7/8): w is captured by 345 (m_w = 17/20), u by
046. In every test "some pair rescues" held (no x₀ with all pairs doubly captured).

**Observation 4.1.** All AP-c failures found are in instances that are a **single block** or have **m = 2 with a
capacity-1 block** — precisely the instances already settled by splits (lemmaSS: M₂ uniform; Prop. 1.1). In all
tests with m ≥ 3, or m = 2 with both capacities ≥ 2, AP-c held (also pavpart §6.2: (5:2,3:1,2:1), (5:2,2:1,2:1,2:1),
(6:3,2:1,2:1), (6:2,3:1,2:1), 0 failures).

### 4.1 Abstract Lemma A‴ (exhaustive, exact)

*Lemma A‴ (statement).* w, u vertices with w ∩ u = ∅; x ≠ x′ codewords (|x △ x′| ≥ 4); x captures w and x′ captures u.
Then contradiction.  Other codewords only add constraints on p, so it suffices to check four M₂-bases w,u,x,x′
and p ∈ int ΠΔ with s_x, s_{x′} > 0 (`t_lemA.py`: x fixed by symmetry, all x′, w, u enumerated, one z3 LP each).
A z3 "unsat" for a spec **proves Lemma A‴ for every code of that spec**.

| spec | configurations | feasible (Lemma A‴ fails) |
|---|---|---|
| (4:2,4:2) | 64 | 0 |
| (5:2,4:2) | 1,104 | 0 |
| (5:2,5:2) | 15,912 | 0 |
| (6:3,4:2) | 3,247 | 0 |
| (4:2,2:1,2:1) | 36 | 0 |
| (4:2,2:1,2:1,2:1) | 475 | 0 |
| (5:2,3:1,2:1) | 3,648 | 0 |
| (6:2,2:1,2:1) | 3,426 | 0 |
| (6:3,2:1,2:1) | 1,395 | 0 |
| (6:3,3:1,2:1) | 8,528 | 0 |
| (7:3,2:1,2:1) | 24,300 | 0 |
| (8:4) single block | 256 | 0 |
| (5:2,2:1) | 12 | 12 (x, x′ differ in both blocks) |
| (5:2,3:1) | 126 | 24 (both blocks) |
| (7:3,2:1) | 2,320 | 36 (both blocks) |
| (7:3) single block | 36 | 36 |

So Lemma A‴ holds (for all codes) in every tested spec with m ≥ 3 or with two blocks of capacity ≥ 2, and fails
exactly in the "split-settled" specs (Observation 4.1). Abstract Lemma B‴ (`t_lemB.py`: x₀, x, w = x₀ − f + g, u, with
0 < s_{x₀} ≤ s_x, x captures w and u): (5:2,3:1,2:1) 216 configurations, 0 feasible; (4:2,2:1,2:1), (4:2,4:2),
(5:2,2:1), (4:2,2:1,2:1,2:1), (5:2,4:2), (6:3,2:1,2:1): no configuration exists (if all s_j = 2c_j then u = E∖w and
|w∖x| + |u∖x| = r, so both ≥ 3 needs r ≥ 6).

## 5. Pyramid apex at interior points: reduction to two finite lemmas, and |E| ≤ 12 (main result)

Setting of this section: M₁ sparse paving with code X (M₂-bases, |x △ x′| ≥ 4), M₂ = ⊕_j U(c_j,S_j) with all
s_j ≥ 2c_j (per-block complementation, pavpart §6.1), Q full-dimensional in aff ΠΔ(c_j,S_j), p ∈ int Q, so
0 < p_e < 1 and s_x > 0 for all x ∈ X. Vertices of Q = M₂-bases not in X. N(x₀) = {x₀ − f + g : f ∈ x₀∩S_j,
g ∈ S_j∖x₀} (the vertices at distance 1 from x₀; none is in X since |x △ x′| ≥ 4).

**Lemma A‴ (antipodal lemma, statement for a spec σ).** For all M₂-bases x ≠ x′ with |x △ x′| ≥ 4 and w, u with
w ∩ u = ∅, w,u ∉ {x,x′}, and all p ∈ int ΠΔ with s_x, s_{x′} > 0: x does not capture w, or x′ does not capture u.

**Lemma B‴ (two-cut lemma, statement for σ).** For all M₂-bases x₀ ≠ x with |x₀ △ x| ≥ 4, w ∈ N(x₀), u with u ∩ w = ∅,
u ∉ {x₀,x}, and all p with 0 < s_{x₀} ≤ s_x: x does not capture both w and u.

Both statements involve only four or five M₂-bases and not the rest of X (other codewords only add constraints on p),
so each is a finite list of strict linear systems.

**Lemma 5.1 (E‴, existence of the pair; proved).** Assume all s_j ≥ 2c_j, some 0 < c_j, and either some s_k > 2c_k
or some c_k ≥ 2. Then for every x₀ ∈ X there are w ∈ N(x₀) and an M₂-basis u ∉ X with u ∩ w = ∅; precisely
(a) if some block has s_k > 2c_k, every w ∈ N(x₀) has such a u;
(b) if all s_j = 2c_j and some c_k ≥ 2, some w ∈ N(x₀) has u = E∖w ∉ X.
*Proof.* N(x₀) ≠ ∅ since 0 < c_j < s_j for some j. (a) Put u_j = any c_j-subset of S_j∖w_j for j ≠ k (possible as
s_j − c_j ≥ c_j). In block k, S_k∖w_k has s_k − c_k ≥ c_k + 1 elements, so there are two c_k-subsets U, U′ of it with
|U △ U′| = 2. The two resulting M₂-bases u, u′ are disjoint from w and |u △ u′| = 2, so not both are codewords.
(b) The antipode of w is unique, u = E∖w, an M₂-basis since s_j − c_j = c_j. As w = x₀ − f + g runs over N(x₀),
E∖w = x̄₀ − g + f runs over the neighbours of x̄₀ := E∖x₀. In block k, |x̄₀ ∩ S_k| = |x₀ ∩ S_k| = c_k ≥ 2; take g ∈ x̄₀∩S_k
and f ≠ f′ in x₀∩S_k. Then x̄₀ − g + f and x̄₀ − g + f′ differ in 2 elements, so not both are in X. ∎

**Theorem 5.2 (apex rule from A‴ and B‴; proved).** Let σ be a spec satisfying the hypotheses of Lemma 5.1 for which Lemmas
A‴ and B‴ hold. Then for every sparse paving M₁ on σ with Q full-dimensional, every p ∈ int Q, every min-slack
codeword x₀ and every pair (w,u) from Lemma 5.1: w or u is uncaptured, hence a good pyramid apex at p. (If X = ∅ every
vertex is good.) No SBO is used.
*Proof.* Suppose w is captured by x and u by x′. If x ≠ x′, Lemma A‴ is contradicted. So x = x′. x ≠ x₀ because
|w∖x₀| = 1 < 3 and capture needs |w∖x| ≥ 3. By minimality 0 < s_{x₀} ≤ s_x, and x captures w and u, contradicting
Lemma B‴. ∎

**Lemma 5.3 (sufficient "direct" condition for one A‴ configuration; proved by hand).** Write A = x∩x′, B = x∖x′,
B′ = x′∖x, C = E∖(x∪x′), R = E∖(w∪u), δ = |B| = |B′| ≥ 2, a = |w∩B′|, b = |u∩B|. If

  max(0, a − 1 − |A∩u|) + max(0, b − 1 − |A∩w|) ≤ |A∩R| + δ − 2,

then x capturing w and x′ capturing u is impossible (for every p in ΠΔ, no interiority used).
*Proof.* Summing the per-block identity p(S_j∖x_j) + p(S_j∖x′_j) = δ_j + Σ_{A_j}(1−p) + p(C_j) (from p(S_j) = c_j =
|A_j| + δ_j) gives s_x + s_{x′} = δ − 2 + Σ_{e∈A}(1 − p_e) + Σ_{e∈C} p_e. Let d = |w∖x| = a + |w∩C| and
d′ = |u∖x′| = b + |u∩C|. Capture says s_x < (d−1)t for every term t of w (t = p_e for e ∈ w, 1 − p_e for e ∉ w), hence
s_x < Σ λ_e t_e for any weights λ ≥ 0 with Σλ = d − 1; likewise s_{x′} < Σ μ_e t′_e with Σμ = d′ − 1 on terms of u.
Choose the weights: weight 1 on p_e for each e ∈ w∩C (a w-term) and for each e ∈ u∩C (a u-term); weight 1 on the
w-term 1 − p_e for e ∈ A∩u, on the u-term 1 − p_e for e ∈ A∩w, and the elements of A∩R (where both terms are 1 − p_e)
shared between w and u as needed; the remaining weight, max(0,a−1−|A∩u|) + max(0,b−1−|A∩w|) minus what A∩R absorbs,
goes on arbitrary terms (each ≤ 1). If some count overshoots (e.g. a − 1 < |A∩u|, or d − 1 < |w∩C| when a = 0), use
fewer of those terms; dropped terms are ≥ 0. Then Σλt + Σμt′ ≤ Σ_{A}(1−p) + Σ_C p + (leftover) ≤ s_x + s_{x′} by
the hypothesis, while it is > s_x + s_{x′}. Contradiction. ∎

Lemma 5.3 decides 22/36 configurations of (4:2,2:1,2:1), 40/64 of (4:2,4:2), 2,898/3,648 of (5:2,3:1,2:1),
1,098/1,395 of (6:3,2:1,2:1) (`t_cert.py`; it never claimed a feasible configuration). The rest need the block
equations more cleverly. Typical exact certificate (`farkas2.py`), (4:2,2:1,2:1), δ = 3, block 0 = {0,1,2,3} with
0 ∈ A∩w, 1 ∈ B∩u, 2 ∈ B′∩u, 3 ∈ C∩w: ½·[s_x < 2p₃] + ¼·[s_{x′} < 2p₂] + ¼·[s_{x′} < 2p₁] gives
s_x + s_{x′} < 2p₃ + p₂ + p₁, while s_x + s_{x′} = 2 − p₀ + p₃ and p₀+p₁+p₂+p₃ = 2. A uniform hand proof of A‴ for
m ≥ 3 is **not** achieved; it is the main open lemma.

**Theorem 5.4 (computer-assisted; Lemmas A‴, B‴ for all relevant specs with |E| ≤ 12).** Call a normalised spec
(0 < c_j ≤ s_j/2) *relevant* if m ≥ 2, some c_j ≥ 2, and not (m = 2 with a block of capacity 1). For all relevant
specs with n = Σs_j ≤ 12 (15 specs with n ≤ 10, 51 more with n ∈ {11,12}; list from `specs.py`), Lemmas A‴ and B‴
hold. Method: x (resp. x₀) is fixed (Π Sym(S_j) acts transitively on M₂-bases and preserves all conditions), every
x′, w, u is enumerated, and each strict system is decided twice:
1. `t_ap_spec.py`: z3 exact rational arithmetic, "unsat" for each system;
2. `verify_cert.py` (independent: scipy-HiGHS LP to find a dual support, then an exact Fractions Gaussian solve and a
   check of the Farkas certificate y ≥ 0, Σ_{strict} y = 1, yᵀA + zᵀE_eq = 0, yᵀb + zᵀc ≤ 0 — this proves
   infeasibility of the strict system regardless of the floating-point step).

n ≤ 10 (both methods, all certified, 0 feasible):

| spec | A‴ configs | B‴ configs |
|---|---|---|
| (4:2,2:1,2:1) | 36 | 0 |
| (4:2,2:1,2:1,2:1) | 475 | 0 |
| (4:2,3:1,2:1) | 264 | 0 |
| (4:2,3:1,3:1) | 1,876 | 128 |
| (4:2,4:1,2:1) | 900 | 0 |
| (4:2,4:2) | 64 | 0 |
| (4:2,4:2,2:1) | 1,127 | 0 |
| (5:2,2:1,2:1) | 540 | 0 |
| (5:2,3:1,2:1) | 3,648 | 216 |
| (5:2,4:2) | 1,104 | 0 |
| (5:2,5:2) | 15,912 | 864 |
| (6:2,2:1,2:1) | 3,426 | 120 |
| (6:2,4:2) | 7,518 | 288 |
| (6:3,2:1,2:1) | 1,395 | 0 |
| (6:3,4:2) | 3,247 | 0 |

(B‴ configs = 0 means the hypotheses cannot hold: e.g. if all s_j = 2c_j, u = E∖w and |w∖x| + |u∖x| = r.)
n ∈ {11,12}: §5.1.

Specs where A‴ **fails** (exact feasible points): (5:2,2:1) 12/12, (5:2,3:1) 24/126, (7:3,2:1) 36/2,320, (7:3) 36/36
— all non-relevant (m = 2 with a capacity-1 block, or m = 1); e.g. (7:3,2:1): x = {0,1,2,7}, x′ = {0,3,4,8},
w = {3,4,5,8}, u = {1,2,6,7}, p = (3/10,1/5,1/5,7/10,7/10,7/10,1/5 | 1/4,3/4).

**Corollary 5.5 (target (2) for |E| ≤ 12).** Let M₁ be sparse paving SBO and M₂ = ⊕U(c_j,S_j) with |E| ≤ 12. Then
Q = B(M₁) ∩ B(M₂) has a WUC on every face, hence the affine ICP.
*Proof.* By pavpart §6.1 every face is either a laminar pair or the common-base polytope of a smaller instance of the
same kind (sparse paving × partition, |E| ≤ 12), which after per-block complementation has all s_j ≥ 2c_j; it remains
to give a saturated join at every interior point of each full-dimensional such instance. Cases by normalised spec:
- all c_j = 1: Theorem W / W′ (K3m, pavpart), using (N′) on binary faces, which comes from SBO (K3m Prop. 4.1) —
  **this is the only place SBO is used**;
- m = 1: splits (lemmaSS, M₂ uniform);
- m = 2 with a capacity-1 block: Prop. 1.1 (every split vertex at an element of that block is good) + split
  saturation Theorem 1;
- relevant specs: Theorem 5.2 with Theorem 5.4 and Lemma 5.1 gives an uncaptured vertex, a good pyramid apex.
These cases are exhaustive. ∎
(The reliance on earlier reports — pavpart §6.1, Theorem W′, lemmaSS, split saturation, WUC ⇒ ICP — is as stated
there; I did not re-verify those proofs.)

### 5.1 n ∈ {11,12}: the 51 remaining relevant specs

z3 (`t_ap_spec.py`): **0 feasible** in all 51 specs, 4,347,707 A‴ configurations and 231,380 B‴ configurations in
total. Independent certificates (`verify_cert.py`): every configuration of all 66 specs (n ≤ 12) certified, and the configuration counts agree with z3 spec by spec. (For 2,111 configurations in 6 specs the dual support returned by HiGHS was not independent; the fallback solves the dual LP by simplex and certifies those too. Logs: `w13/logs/vc_*.log`.)

| spec | A‴ configs | B‴ configs | spec | A‴ configs | B‴ configs |
|---|---|---|---|---|---|
| (4:2,2:1,2:1,2:1,2:1) | 3,681 | 256 | (6:2,4:2,2:1) | 73,188 | 3,900 |
| (4:2,3:1,2:1,2:1) | 2,912 | 160 | (6:2,5:2) | 98,514 | 6,048 |
| (4:2,3:1,3:1,2:1) | 17,080 | 1,080 | (6:2,6:2) | 578,304 | 32,832 |
| (4:2,4:1,2:1,2:1) | 8,985 | 540 | (6:3,2:1,2:1,2:1) | 10,721 | 672 |
| (4:2,4:1,3:1) | 6,240 | 432 | (6:3,3:1,2:1) | 8,528 | 432 |
| (4:2,4:1,4:1) | 20,484 | 1,440 | (6:3,3:1,3:1) | 50,296 | 2,808 |
| (4:2,4:2,2:1,2:1) | 8,837 | 520 | (6:3,4:1,2:1) | 26,337 | 1,404 |
| (4:2,4:2,3:1) | 7,096 | 360 | (6:3,4:2,2:1) | 25,845 | 1,288 |
| (4:2,4:2,4:1) | 22,173 | 1,188 | (6:3,5:2) | 38,637 | 1,620 |
| (4:2,4:2,4:2) | 21,657 | 1,056 | (6:3,6:2) | 214,692 | 9,180 |
| (5:1,4:2,2:1) | 2,160 | 0 | (6:3,6:3) | 75,845 | 2,952 |
| (5:1,4:2,3:1) | 14,760 | 960 | (7:2,2:1,2:1) | 13,950 | 720 |
| (5:2,2:1,2:1,2:1) | 5,553 | 324 | (7:2,3:1,2:1) | 87,300 | 6,240 |
| (5:2,3:1,2:1,2:1) | 32,088 | 2,040 | (7:2,4:2) | 32,050 | 1,680 |
| (5:2,3:1,3:1) | 23,916 | 1,920 | (7:2,5:2) | 396,510 | 23,040 |
| (5:2,4:1,2:1) | 11,844 | 720 | (7:3,2:1,2:1) | 24,300 | 1,344 |
| (5:2,4:1,3:1) | 76,248 | 5,544 | (7:3,3:1,2:1) | 140,696 | 7,920 |
| (5:2,4:2,2:1) | 13,269 | 660 | (7:3,4:2) | 58,708 | 2,688 |
| (5:2,4:2,3:1) | 78,432 | 4,176 | (7:3,5:2) | 642,492 | 27,216 |
| (5:2,5:1,2:1) | 27,648 | 1,584 | (8:2,2:1,2:1) | 43,380 | 2,520 |
| (5:2,5:2,2:1) | 145,503 | 7,488 | (8:2,4:2) | 102,900 | 5,760 |
| (6:1,4:2,2:1) | 4,260 | 0 | (8:3,2:1,2:1) | 194,220 | 11,220 |
| (6:2,2:1,2:1,2:1) | 30,372 | 1,980 | (8:3,4:2) | 476,620 | 21,660 |
| (6:2,3:1,2:1) | 22,044 | 1,584 | (8:4,2:1,2:1) | 34,505 | 1,872 |
| (6:2,3:1,3:1) | 137,520 | 10,080 | (8:4,4:2) | 84,513 | 3,520 |
| (6:2,4:1,2:1) | 69,894 | 4,752 |  | | |

Sample beyond |E| = 12 (z3 only, 0 feasible): (7:3,2:1,2:1,2:1) 161,168 / 8,040; (9:4,2:1,2:1) 688,765 / 28,160;
(5:2,2:1,2:1,2:1,2:1) 37,299 / 2,160; (9:2,2:1,2:1) 112,476 / 6,720; (7:3,3:1,3:1) 784,096 / 36,096 (A‴ / B‴ configurations). (9:3,4:2) was started but stopped unfinished.

## 6. Split steps with capacities (computations)

`t_split.py spec`: for each element e, all split vertices of D_e (via `gpoly.full_joins`), and z3 `uncovered`: is there
p ∈ int Q at which no split vertex at e is good (index 1)? "works" = no such p; "FAIL" = such p exists.

| run | instances | SBO | elements failing |
|---|---|---|---|
| (4:2,2:1,2:1), SBO only | 57 | 57 | simplex-block elements: never; hypersimplex-block elements: in 4 instances |
| (4:2,2:1,2:1), all codes, Pasch tags | 75 | 26 | 9 instances where **every** element fails (all NOTSBO, a Pasch through every element); simplex failures only in Pasch-containing codes; SBO: hypersimplex failures in 2 |
| (4:2,3:1), SBO | 108 | 108 | none |
| (5:2,2:1), SBO | 77 | 77 | none |
| (4:2,4:2), SBO / all | 11 / 3 | 11 / 1 | none |

`t_embB*.py` (Example B of R2s embedded next to a (4:2) block, SBO, float LP sampling): near the bad fibre at
ε = 0.01 the simplex element a₁ produced only index-2 vertices, while the elements of the (4:2) block always had an
index-1 vertex. So there is **no fixed-element split rule** ("split at a simplex element" fails), and splits alone are
not a route for m ≥ 3; for m = 2 with a capacity-1 block they are exactly right (Prop. 1.1).
The instances where all splits fail had pyramids available (the (PY) runs of §2 include these two codes:
X = [163,92,102,105,153,83,172,150] and [101,149,83,106,172,163,154,92], weak (PY) query unsat), consistent with
Theorem 5.2/5.4 — pyramids need no SBO there.

**Crossed squares at m = 2 (hand count).** At a crossed-square split vertex for m = 2 (Theorem CS: two blocks each
meeting W in two elements), W = Y, no element flips, and exactly one cut is tight on each side (τ₀ = τ₁ = 1,
b₀ = b₁ = 2). With a capacity-1 block this configuration cannot occur at e in that block (Prop. 1.1).

## 7. Conjectures and negative results (clearly marked)

**Negative (exact counterexamples).**
- AP-c fails even under SBO for (7:3) and for m = 2 with a capacity-1 block (§4: exact witness in (5:2,2:1)).
- Lemma A‴ fails for (5:2,2:1), (5:2,3:1), (7:3,2:1), (7:3) (§5). These are all covered by splits.
- (PY) fails for a single (7:3) block with X a Fano plane (not SBO; pavpart §6.3).
- No "fixed element" split rule (§6).

**Conjectures (evidence only).**
- **C1 (Lemma A‴ and B‴ for every relevant spec).** True for all 66 relevant specs with |E| ≤ 12 (Theorem 5.4).
  This would give target (2) in full, with SBO used only through (N′) on all-capacity-1 faces. Lemma 5.3 settles
  60–80% of configurations by a uniform argument; the remainder need the block equations.
- **C2 ((PY) for ≥ 2 non-trivial blocks without SBO).** No failure in the 3,900 exact tests of §2, including
  non-relevant specs such as (5:2,2:1) and (7:3,2:1) where A‴ fails.
- **C3 (neighbour rule K3c′ under SBO).** §3: 0 failures under SBO; non-SBO failures only for Fano planes in (7:3)
  and ties in (7:3,2:1).
- **C4.** For sparse paving × capacities, WUC ⟺ (N′) (the only obstructions seen are the Fano plane, which SBO
  excludes, and the 2+2+2 Pasch = (N′) parity class).

## 8. Target (3): general paving M₁

Proved: Prop. 1.1 (m = 2 with a capacity-1 or co-capacity-1 block, any paving M₁ — no complementation needed).
Theorem 5.2 uses sparseness (|x △ x′| ≥ 4 in A‴, s_j ≥ 2c_j after complementation, and the closed form of s_x);
for paving M₁ the cuts are hyperplane cuts y(E∖H) ≥ 1 with |H| ≥ r possibly large, complementation is not available,
and the pair rule is known to fail (pavpart §6.2, exact witness). Not extended here; open.

## 9. Summary

**Proved (by hand).**
- Prop. 1.1: m = 2 with a block of capacity 1 or co-capacity 1 → every split vertex at an element of that block is good
  (any paving M₁, no SBO).
- Lemma 2.2: a Fano plane in a sparse code lies in one block (c ≥ 3, s − c ≥ 4); a Pasch configuration is distributed
  6, 4+2 or 2+2+2, and 2+2+2 is exactly the (N′) parity class.
- Lemma 5.1 (E‴): the pair (w,u) always exists (s_j ≥ 2c_j, some c_j ≥ 2 or some s_j > 2c_j).
- Theorem 5.2: if Lemmas A‴ and B‴ hold for a spec, every interior point of every sparse-paving instance on it has an
  uncaptured vertex (a good pyramid apex): w or u. No SBO.
- Lemma 5.3: a uniform sufficient condition for A‴ configurations (covers ~60–80%).

**Computer-assisted (exhaustive, exact, two independent methods).**
- Theorem 5.4: A‴ and B‴ hold for all 66 relevant specs with |E| ≤ 12 (4.4 M + 0.24 M configurations; z3 and exact
  Farkas certificates). Hence Corollary 5.5: **target (2) — WUC on every face and ICP — holds for sparse paving SBO M₁
  × ⊕U(c_j,S_j) whenever |E| ≤ 12**; SBO is needed only on all-capacity-1 faces, via (N′).
- A sample of n = 13 specs also passes (z3).

**Checked (random/structured exact tests; evidence only).** (PY) never fails with ≥ 2 blocks, without SBO (§2); the
neighbour rule never fails under SBO (§3); the only (PY)/neighbour obstruction seen is a Fano plane filling a (7:3)
block (not SBO).

**False.** AP-c and A‴ for m = 1 and for m = 2 with a capacity-1 block (exact witnesses); fixed-element split rules.

**Open.**
1. Lemma A‴ / B‴ for all relevant specs (Conjecture C1). This would settle target (2) completely. A hand proof
   should use ≥ 3 blocks or two blocks with c ≥ 2 (A‴ is false otherwise); Lemma 5.3 is the start, and the remaining
   configurations need the block equations p(S_j) = c_j inside a block (§5, example certificate).
2. Target (3), general paving: only Prop. 1.1. Sparseness is used throughout §5.

**Files.** Scripts in `code/caps/` (copies of `scratchpad/w13`): `t_ap_spec.py` (z3, A‴/B‴ per spec),
`verify_cert.py` (independent exact Farkas check), `specs.py` (list of relevant specs; `L10.txt`, `L1112.txt`),
`t_cert.py` (Lemma 5.3 statistics), `farkas.py`/`farkas2.py` (certificate display), `t_py.py`, `t_nb.py`,
`t_pair.py`, `t_lemA.py`, `t_lemB.py`, `t_split.py`, `t_cayley.py`, `t_ag32.py`, `t_prod.py`, `t_embB*.py`,
`t_rules.py`, `an73.py`, `confs.py`, `chk_pair.py`, `chk_allfail.py`, `diag1.py`, `lib13.py` (imports
`code/pavpart/plib.py` by absolute path; the SBO tester needs `sbo` compiled from `sbo.cpp` next to `lib13.py`:
`g++ -O2 -o sbo sbo.cpp`), `run*.sh` (chains with `timeout`; paths point at `scratchpad/w13`). Logs stay in
`scratchpad/w13/logs/`.
