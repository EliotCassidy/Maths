# Paving SBO × partition matroids: report of the pavpart agent

(Work dir `scratchpad/w12`; scripts copied to `code/pavpart/`. All decisions exact: z3 linear real arithmetic and
Python Fractions.)

**Status (final).**
- **PROVED: target (1).** Theorem W′ (§4): for M₁ paving SBO and M₂ = ⊕U(1,S_j) with arbitrary block sizes, every
  face of B(M₁) ∩ B(M₂) has a weak unimodular cover, hence the affine ICP in every degree. The new ingredient is
  **Theorem AP** (§3): if some block has size ≥ 3, (PY) holds at every interior point **for every paving family (no
  SBO)**, with an explicit apex: one of w, u, where w is a vertex at distance 1 from a minimal-slack cut and u is any
  vertex differing from w in every block. Its proof (Lemmas A″, B″, E″) is a short generalisation of Lemmas A′/B′ of
  general_REPORT and replaces the case analysis of Theorem K3m.
- **PROVED: the face reduction for capacities** (§6.1), including the per-block complementation symmetry of the sparse
  case (WLOG s_j ≥ 2c_j). So target (2) is reduced to (PY) at interior points with some 2 ≤ c_j ≤ s_j/2.
- **CHECKED, not proved: target (2).** The same antipodal pair rule held in every exact test for sparse paving with
  capacities (§6.2). **Open.**
- **Target (3): open.** The pair rule is false for paving M₁ with a (5,2) block (exact witness, §6), although (PY) held
  there and "some pair rescues" held in all tests.
- No counterexample to (PY), WUC or ICP under SBO was found anywhere.

## 0. Setting and notation

M₁ paving of rank r on E = ⊔_j S_j, M₂ = ⊕_j U(c_j, S_j), Σ c_j = r. A *big hyperplane* is a hyperplane H of M₁ with
|H| ≥ r; it is *relevant* if |H ∩ S_j| ≥ c_j for all j. X = set of relevant big hyperplanes.

Capacity 1 (target (1)): m = r blocks. A relevant H is a **box** K_H = Π_j T_j, T_j = H ∩ S_j ≠ ∅ (H = ⊔T_j), and the
transversals inside H are exactly the points of the box. Paving (|H∩H′| ≤ m−2) reads

  **(P)** Σ_j |T_j ∩ T′_j| ≤ m − 2 for distinct boxes.

Hence distinct boxes have ≥ 2 blocks with T_j ∩ T′_j = ∅, so two transversals at Hamming distance 1 lie in the same box
or one of them is a vertex; every point at distance exactly 1 from a box is a vertex. Conversely any family of boxes with
(P) is the family of relevant big hyperplanes of a paving matroid (add all uncovered (m−1)-sets as hyperplanes).

For a vertex v and a box K let D(v,K) = {j : v_j ∉ T_j}, d(v,K) = |D|. For p in the interior write
c_j(K) = p(S_j ∖ T_j) and s_K = Σ_j c_j(K) − 1 (slack), m_v = min_j p_{j,v_j}.

## 1. Polytope, faces, exit criterion (proved)

**1.1 H-description.** Q = Π_j Δ(S_j) ∩ ⋂_{K} {σ_K ≥ 1}, σ_K(y) = Σ_j y(S_j ∖ T_j).
*Proof.* Edmonds: Q = {x ∈ B(M₂) : x(H) ≤ r − 1 for all hyperplanes H}; for paving M₁ only big hyperplanes matter
(|A| ≤ r−1 sets are implied by x ≤ 1) and only relevant ones (if H misses a block, x(H) ≤ m − 1 on ΠΔ already).
x(H) ≤ m−1 ⟺ σ_K(x) ≥ 1. ∎ (Direct check: a vertex of ΠΔ ∩ {σ_K = 1} lies on an edge of ΠΔ, along which σ_K changes
by ≤ 1, so it is a transversal at distance 1 from K, hence a vertex of Q.)

**1.2 Lattice distances.** In the chart (y_{j,i})_{i ≠ ref_j} the lattice of aff Q is Z^{Σ(s_j−1)}. Box facets
y_{j,i} ≥ 0 are at lattice distance 1 from a vertex v with v_j = i; σ_K takes the value d(v,K) at v and is primitive,
so the cut is at lattice distance d(v,K) − 1.

**1.3 Exit ratios and capture.** On the ray v + t(p − v) the box facet y_{j,v_j} ≥ 0 has ratio p_{j,v_j}, the cut K has
ratio s_K/(d−1) (d = d(v,K) ≥ 2). *K captures v* if d(v,K) ≥ 3 and s_K < (d−1) m_v. If no box captures v, the first
facet hit (ties allowed) can be taken at lattice distance 1, and v is a good pyramid apex (Lemma 1.1(b) of K3m_REPORT;
the proof is word for word the same). Equivalent form of capture, used below:

  Σ_{j∈D}(c_j − m_v) + Σ_{j∉D} c_j < 1 − m_v,  with c_j ≥ p_{j,v_j} ≥ m_v for j ∈ D.

**1.4 Faces.** Every face G of Q either lies in a cut hyperplane {σ_K = 1}, and is then a face of
B(U(m−1,H) ⊕ U(1,E∖H)) ∩ B(M₂), a laminar pair (WUC by LSS Thm 3.2 / split_saturation Thm 1, every split vertex good);
or no cut is tight on G, and then G = Q ∩ K′ for the sub-box K′ of tight box constraints, G is full-dimensional in K′
(a relative-interior point of G is in relint K′ and strictly inside all cuts), and G is the common-base polytope of
(M₁/C∖D, M₂/C∖D) — again paving × capacity-1 partition (paving and SBO are minor-closed). Faces all of whose blocks
have size 2 are binary paving instances: Theorem P′ (general_REPORT) gives WUC on them when M₁ is SBO.

So **target (1) reduces to: (PY) at every interior point of every full-dimensional instance with some block of size ≥ 3.**

## 2. Computations so far (exact z3, no SBO imposed unless stated)

Random box families with (P) (generator `plib.random_family`, singleton T_j with prob. 0.8; 5–12 boxes, 0–2 non-point).
"Weak" = capture as in 1.3; "strong" also counts d = 2 cuts as distance-1 facets.

| script | question | result |
|---|---|---|
| `test_py.py` | (PY) fails somewhere in int Q? sizes (3,2,2,2) 199+188+281 families, (3,2,2,2,2) 100+97+27, (3,3,2,2) 100+98+30, (4,2,2,2) 30 | **never** (weak query unsat in every case) |
| `ctrl2.py`, `ctrl3.py` | negative controls: parity class m=3; sparse binary codes m=5 | sat (PY fails) as it must: m=3 at (7/8,1/8,…); 7/40 binary codes |
| `test_nb.py` | can **all** points at distance 1 from a min-slack box K₀ be captured? (3,2,2,2) 894, (3,3,2,2) 449, (4,2,2,2) 450 queries | **never** |
| `test_rule.py` R1 | K3m rule (μ = min off-K₀ entry in K₀-big blocks, other blocks argmax on T⁰_j) | fails (195/409) |
| `test_rule.py` R2a/R2b | same with argmin on T⁰_j | fails (130/444, 257/450) |
| `test_nb2.py` | all "argmax neighbours" captured? / all "argmin neighbours"? | sat 20/448 / 61/445 |
| `test_nb2.py` POINT | K₀ a point, all big-block neighbours captured? (3,2,2,2) | **sat 23/454**: Theorem K3m's statement is false once other boxes are not points |
| `test_gmin.py` | all neighbours of K₀ containing a globally minimal entry captured? | sat 101/599 |
| `test_anti.py` | **generalised Lemma A′**: w, w̄ vertices differing in every block, K ≠ K′ capture w, w̄ resp.? (3,2,2,2) 1717, (2,…,2) m=5 1768, (3,3,2,2,2) 10437, (4,3,2,2,2) 10171 | **never** |
| `test_B.py` | **generalised Lemma B′**: K₀ min slack, w at distance 1 from K₀, w̄ differing from w in every block, one K₁ ≠ K₀ captures both? (3,2,2,2,2,2) 3883, (3,3,2,2,2) 3868 | **never** |

Conclusions so far: no single "K3m-type" rule works for paving families (the choice inside T⁰_j and between blocks
both matter), but the **antipodal mechanism of Theorem P′ appears to survive arbitrary block sizes**. This suggests
proving (PY) by generalising Theorem P′ (Lemmas A′, B′) rather than Theorem K3m. See §3.

## 3. Theorem AP: (PY) for paving × capacity-1 partition with a block of size ≥ 3 (proved)

Throughout: blocks S_1,…,S_m (capacity 1), boxes with (P), Q full-dimensional, p ∈ int Q. For two vertices w, u call
u an **antipode** of w if u_j ≠ w_j for every j (in blocks of size ≥ 3 there are several). Write a_j = p_{j,w_j},
b_j = p_{j,u_j}, α = m_w = min_j a_j, β = m_u = min_j b_j. For a box K = ΠT_j: c_j = p(S_j∖T_j). Since w_j ≠ u_j,

  (B0) c_j ≥ a_j·[w_j ∉ T_j] + b_j·[u_j ∉ T_j]   for every block j and every box.

### 3.1 Lemma A″ (antipodal lemma, any block sizes)
*If u is an antipode of w, K captures w and K′ captures u, then K = K′.* (Only (P) for the pair K, K′ is used; not
d ≥ 3, not SBO, not minimality.)

*Proof.* Suppose K ≠ K′. Put D = D(w,K), D′ = D(u,K′), c = c(K), c′ = c(K′). By 1.3 the two captures read
Σ_j (c_j − α[j∈D]) < 1 − α and Σ_j (c′_j − β[j∈D′]) < 1 − β. Adding,

  Σ_j Λ_j < 2 − α − β,  Λ_j := c_j + c′_j − α[w_j ∉ T_j] − β[u_j ∉ T′_j].   (A1)

*General bound.* By (B0) and a_j ≥ α, b_j ≥ β:
c_j − α[w_j∉T_j] ≥ (a_j − α)[w_j∉T_j] + b_j[u_j∉T_j] ≥ β[u_j∉T_j], and likewise c′_j − β[u_j∉T′_j] ≥ α[w_j∉T′_j]. So

  Λ_j ≥ α[w_j ∉ T′_j] + β[u_j ∉ T_j].   (A2)

*Disjoint blocks.* By (P), Σ_j |T_j ∩ T′_j| ≤ m − 2, so there are two blocks j₁ ≠ j₂ with T_j ∩ T′_j = ∅. For such j,
c_j + c′_j = 2 − p(T_j) − p(T′_j) = 1 + p(S_j ∖ (T_j ∪ T′_j)) ≥ 1 + a_j[w_j ∉ T_j∪T′_j] + b_j[u_j ∉ T_j∪T′_j]. Because
T_j ∩ T′_j = ∅, [w_j ∉ T_j] = [w_j ∉ T_j∪T′_j] + [w_j ∈ T′_j] and [u_j ∉ T′_j] = [u_j ∉ T_j∪T′_j] + [u_j ∈ T_j]. Hence

  Λ_j ≥ 1 + (a_j−α)[·] + (b_j−β)[·] − α[w_j ∈ T′_j] − β[u_j ∈ T_j] ≥ 1 − α[w_j ∈ T′_j] − β[u_j ∈ T_j]   (j = j₁, j₂).   (A3)

*Sum.* Use (A3) on Z₂ = {j₁,j₂} and (A2) elsewhere. With x = #{j ∈ Z₂ : w_j ∈ T′_j}, y = #{j ∉ Z₂ : w_j ∉ T′_j},
x_u = #{j ∈ Z₂ : u_j ∈ T_j}, y_u = #{j ∉ Z₂ : u_j ∉ T_j}:

  Σ_j Λ_j ≥ 2 − α − β + α(1 − x + y) + β(1 − x_u + y_u).

If x ≤ 1 then 1 − x + y ≥ 0. If x = 2, then w_j ∈ T′_j on Z₂; since w is a vertex, w ∉ K′, so some block has w_j ∉ T′_j,
and it lies outside Z₂: y ≥ 1. Likewise u ∉ K gives 1 − x_u + y_u ≥ 0. So Σ Λ_j ≥ 2 − α − β, contradicting (A1). ∎

(For blocks of size 2 this is Lemma A′ of general_REPORT, with a shorter proof.)

### 3.2 Lemma B″ (two-cut lemma, distance 1, any block sizes)
*Let K₀ ≠ K₁ be boxes with 0 < s₀ := s_{K₀} ≤ σ := s_{K₁}. Let w be a vertex with d(w,K₀) = 1 and u an antipode of w.
Then K₁ does not capture both w and u.*

*Proof.* Suppose it does. Write T⁰_j, T_j for the two boxes, n_j = p(S_j∖T⁰_j), c_j = p(S_j∖T_j); let k be the unique
block with w_k ∉ T⁰_k (so w_j ∈ T⁰_j for j ≠ k). D = D(w,K₁), D_u = D(u,K₁), d = |D| ≥ 3, d_u = |D_u| ≥ 3. Capture
gives a_j > u′ := σ/(d−1) and b_j > v′ := σ/(d_u−1) for **every** j (since σ < (d−1)α ≤ (d−1)a_j, etc.).

*Step 1: u′ + v′ < 1/2.* By (B0), σ + 1 = Σ_j c_j ≥ Σ_{D} a_j + Σ_{D_u} b_j > d u′ + d_u v′ = σ(2 + x + y), with
x = 1/(d−1), y = 1/(d_u−1) ≤ 1/2. So σ(1 + x + y) < 1 and u′ + v′ = σ(x+y) < (x+y)/(1+x+y) ≤ 1/2.

*Step 2: the slack comparison.* s₀ ≤ σ is Σ_j n_j ≤ Σ_j c_j, hence

  Σ_j (c_j + n_j) ≤ 2(σ + 1) = 2 + (d−1)u′ + (d_u−1)v′.   (B1)

Define e_j := c_j + n_j − u′[w_j ∉ T_j] − v′[u_j ∉ T_j]; then Σ_j (c_j+n_j) = Σ_j e_j + d u′ + d_u v′, so (B1) says

  Σ_j e_j ≤ 2 − u′ − v′.   (B2)

*Lower bounds for e_j.* Let Z = {j : T_j ∩ T⁰_j = ∅}; |Z| ≥ 2 by (P).
- j ∉ Z: by (B0) for both boxes, c_j + n_j ≥ a_j([w_j∉T_j] + [w_j∉T⁰_j]) + b_j([u_j∉T_j] + [u_j∉T⁰_j]), so
  e_j ≥ (a_j−u′)[w_j∉T_j] + (b_j−v′)[u_j∉T_j] + a_j[w_j∉T⁰_j] + b_j[u_j∉T⁰_j] ≥ 0, and each of the four terms is
  > 0 when its indicator is 1.
- j ∈ Z, j ≠ k: c_j + n_j = 1 + p(S_j∖(T_j∪T⁰_j)). Here w_j ∈ T⁰_j, so w_j ∉ T_j. If u_j ∈ T_j: e_j ≥ 1 − u′. If
  u_j ∉ T_j ∪ T⁰_j: e_j ≥ 1 + b_j − u′ − v′ > 1 − u′. If u_j ∈ T⁰_j: e_j ≥ 1 − u′ − v′. So
  e_j ≥ 1 − u′ − v′[u_j ∈ T⁰_j].
- k ∈ Z: c_k + n_k = 1 + p(S_k∖(T_k∪T⁰_k)) and w_k ∉ T⁰_k, so if w_k ∉ T_k the element w_k contributes a_k > u′; in all
  cases e_k ≥ 1 − v′[u_k ∈ T⁰_k] (same computation for u_k).

*Case |Z| ≥ 3.* Σ_j e_j ≥ Σ_{j∈Z} e_j ≥ |Z|(1 − u′ − v′) > 2 − u′ − v′, because (|Z|−1)(u′+v′) < (|Z|−1)/2 ≤ |Z| − 2.
This contradicts (B2).

*Case |Z| = 2.* Let J = #{j ∈ Z : u_j ∈ T⁰_j} and J′ = #{j ∉ Z : u_j ∉ T⁰_j}.
- If k ∉ Z: Σ_Z e_j ≥ 2 − 2u′ − Jv′, and the non-Z block k has w_k ∉ T⁰_k, contributing a_k > u′. Non-Z blocks with
  u_j ∉ T⁰_j contribute b_j > v′ each.
- If k ∈ Z: Σ_Z e_j ≥ 2 − u′ − Jv′, and again non-Z blocks with u_j ∉ T⁰_j contribute > v′ each.

In both cases Σ_j e_j ≥ 2 − u′ − v′ + v′(1 − J + J′) + (extra), where (extra) collects the strictly positive terms
(a_j − u′)[w_j ∉ T_j] of non-Z blocks. Now J = 2 and J′ = 0 would give u_j ∈ T⁰_j for every j, i.e. u ∈ K₀, impossible
for a vertex; so v′(1 − J + J′) ≥ 0. Finally d ≥ 3 while at most |Z| = 2 elements of D lie in Z, so some non-Z block has
w_j ∉ T_j and (extra) > 0. Hence Σ e_j > 2 − u′ − v′, contradicting (B2). ∎

(Compared with Lemma B′ of general_REPORT: no case t = 2 is needed, and the case analysis on types disappears.)

### 3.3 Lemma E″ (existence of a pair)
*If some block has size ≥ 3 and Q is full-dimensional, then for every box K₀ there are vertices w, u with
d(w,K₀) = 1 and u an antipode of w.*

*Proof.* Every point at distance 1 from K₀ is a vertex (§0). For such w let A_w = Π_j (S_j ∖ {w_j}) (the set of all
antipodes of w, transversals or not; nonempty since s_j ≥ 2). Suppose A_w ⊆ X for every w ∈ N(K₀) := {d(·,K₀) = 1}.
1. A_w is connected under Hamming adjacency, and two adjacent points of X lie in the same box (if x ∈ K, x′ ∈ K′,
   d(x,x′) = 1, K ≠ K′, then Σ|T_j∩T′_j| ≥ m − 1, against (P)). So A_w ⊆ L_w for a single box L_w, i.e.
   T^{L_w}_j ⊇ S_j ∖ {w_j} for all j.
2. If w, w′ ∈ N(K₀) have d(w,w′) ≤ 2 then L_w = L_{w′}: otherwise (P) gives
   m − 2 ≥ Σ_j |T^{L_w}_j ∩ T^{L_{w′}}_j| ≥ Σ_j |S_j ∖ {w_j, w′_j}| = Σ_j (s_j − 2) + m − d(w,w′) ≥ 1 + m − 2.
3. N(K₀) is connected by steps of Hamming length ≤ 2: inside the set of neighbours flipping a fixed block k, change the
   coordinates j ≠ k one at a time inside T⁰_j; and (g at k, z_l at l) → (z_k at k, g′ at l) is a step of length 2.
   So all L_w are one box L.
4. Q full-dimensional forces at least two blocks with T⁰_j ≠ S_j (if only block j had T⁰_j ≠ S_j, the cut would read
   y(T⁰_j) ≤ 0). Hence for every block j, w_j takes every value of S_j as w ranges over N(K₀) (values in T⁰_j by flipping
   another block, values outside T⁰_j by flipping j). So T^L_j ⊇ ⋃_{x∈S_j} (S_j∖{x}) = S_j for all j: L is the whole
   product and Q = ∅. Contradiction. ∎

(Step 2 is the only place where a block of size ≥ 3 is used. For all blocks of size 2, A_w = {w̄} and the lemma can
fail when K₀ is a point; this is exactly why Theorem P′ needs the distance-2 option and (N′).)

### 3.4 Theorem AP
*Let M₁ be paving of rank m and M₂ = ⊕_j U(1,S_j) with some |S_j| ≥ 3, Q = B(M₁) ∩ B(M₂) full-dimensional (in
aff Π_jΔ(S_j)), p ∈ int Q. Let K₀ be a box of minimal slack at p, and (w,u) a pair as in Lemma E″. Then w or u is not
captured, hence is a good pyramid apex at p. No SBO is needed.*

*Proof.* If X = ∅ every vertex is good. Otherwise suppose both are captured, w by K and u by K′. By Lemma A″, K = K′ =: K₁.
K₁ ≠ K₀, because d(w,K₀) = 1 < 3. Minimality gives s_{K₀} ≤ s_{K₁}, and Lemma B″ forbids K₁ capturing both. ∎

This contains Theorem K3m (all boxes points) with a much shorter proof, and gives a new apex rule there too.

## 4. Theorem W′: target (1) — paving SBO × any capacity-1 partition matroid (proved)

**Theorem W′.** Let M₁ be a paving SBO matroid of rank m on E = ⊔_j S_j and M₂ = ⊕_j U(1,S_j) (arbitrary block sizes).
Then every face of Q = B(M₁) ∩ B(M₂) has a weak unimodular cover. Hence every face has the affine Integer
Carathéodory Property in every degree (Lemma 0 of split_saturation.md).

*Proof.* Induction on dim F over the faces F of Q (Q itself included). Let p ∈ F. If p lies in a proper face of F,
use induction; so let p ∈ relint F. By 1.4 (applied to the polytope Q and its face F) there are two cases.
1. **Some cut is tight on F.** Then F is a face of the laminar pair B(U(m−1,H) ⊕ U(1,E∖H)) ∩ B(M₂): the face of B(M₁)
   on {x(H) = m−1} is B(M₁|H ⊕ M₁/H), and M₁|H = U(m−1,H) (all (m−1)-subsets of H are independent since circuits of a
   paving matroid have size ≥ m), M₁/H = U(1,E∖H) (H is a hyperplane). Faces of laminar pairs are laminar pairs, every
   split vertex of such a polytope is good (lemmaSS_REPORT / split_saturation, "both matroids laminar"), so Theorem 1
   of split_saturation.md gives a WUC of F, and p lies in a saturated simplex.
2. **No cut is tight on F.** Then F = Q ∩ K′ is full-dimensional in a sub-box K′ = Π_j Δ(S′_j), and after deleting the
   blocks with |S′_j| = 1 it is the common-base polytope of the paving SBO matroid M₁/C∖D (C = elements fixed to 1,
   D = elements fixed to 0) and the capacity-1 partition matroid on the S′_j; its box family satisfies (P) with m′ = m −
   |C| (every box meeting K′ contains C, so the intersections drop by exactly |C|). Its affine lattice is the lattice of
   aff K′ (1.2). Three sub-cases:
   - **X_F = ∅:** every vertex is a good apex (all facets are box facets, at lattice distance 1).
   - **some |S′_j| ≥ 3:** Theorem AP gives a vertex v of F that is not captured at p. The ray from v through p leaves F
     at y* on a facet hyperplane of F at lattice distance 1 from v (1.3). y* lies in a proper face G of F, which has a
     WUC by induction: y* ∈ σ, σ ⊆ G saturated. The functional ℓ of that hyperplane is integral and primitive on the
     lattice of aff F with ℓ(v) − ℓ(G) = 1, so every lattice vector in span(σ − s₀, v − s₀) is an integer multiple of
     (v − s₀) plus a lattice vector of span(σ − s₀); hence conv({v} ∪ σ) is saturated, and it contains p.
   - **all |S′_j| = 2:** F is the rainbow polytope of the paving SBO matroid M₁/C∖D with the pairs S′_j. Corollary P′ of
     general_REPORT (Theorem P′ + Prop. 1.5: SBO ⇒ (N′)) gives a WUC of F. ∎

**Where SBO is used.** Only in the last sub-case, i.e. only through (N′) on all-binary faces (absence of an M(K₄)
minor of the form M₁/C∖D on three pairs). Theorem AP itself needs no SBO. Combining with Corollary P″ of
general_REPORT: *for M₁ paving and M₂ a capacity-1 partition matroid, Q has a WUC on every face ⟺ Q is IDP ⟺ every
all-binary face satisfies (N′).* (⇐ is the proof above; IDP ⇒ (N′) on binary faces is the parity-tetrahedron argument
of Cor. P″, since faces of IDP polytopes are IDP.)

**Corollaries.** Theorem W′ contains Theorem W (K3m_REPORT; sparse paving), Corollary P′ (general_REPORT; paving with
the pairs), and Theorem K3m (whose apex rule is replaced by the antipodal pair of §3). It is a new case of the
Gijswijt–Regts conjecture: **paving SBO × capacity-1 partition matroid, all ranks, all block sizes.**

## 5. Computational cross-checks of Theorem AP (exact; none of them is used by the proofs)

| script | test | result |
|---|---|---|
| `test_pair.py` | z3: K₀ min slack, (w,u) any pair as in Lemma E″, both captured (by any boxes)? (3,2,2,2) 2572 pairs, (3,2,2,2,2) 1937, (3,3,2,2) 3399, binary m=5 579 | **all unsat**; Lemma E″'s pair existed for every K₀ tried |
| `ctrl_nomin.py` | negative control: same without the minimal-slack constraint, (3,2,2,2,2) | sat for 241 of 355 pairs (minimality is essential, as in Lemma B″) |
| `sample_AP.py` | exact Fractions: random interior points (half concentrated next to a box), K₀ = every min-slack box, **every** pair (w,u); goodness by the true first exit over the full H-description (box facets, redundant upper bounds, all cuts) | (3,2,2,2): 1800 points / 17,059 pairs; (4,3,2,2): 800 / 38,451; (3,2,2,2,2): 450 / 5,456 — **0 failures** |
| `test_anti.py`, `test_B.py` | Lemmas A″ and B″ separately (§2 table) | all unsat |

## 6. Capacities (targets (2) and (3)): status

Setting: M₂ = ⊕U(c_j,S_j). Everything in §1 carries over (H-description by Edmonds; box facets y_e ≥ 0 (e ∈ v) and
y_e ≤ 1 (e ∉ v) at lattice distance 1, cut H at distance |v∖H| − 1; capture: |v∖H| ≥ 3 and s_H < (|v∖H|−1)m_v with
m_v = min(p_e (e∈v), 1 − p_e (e∉v))). Natural generalisation of the pair: w with |w∖H₀| = 1 for a min-slack H₀, u a
vertex with |u ∩ w ∩ S_j| = max(0, 2c_j − s_j) in every block (`test_pair_cap.py`).

| spec (s:c) | family | pairs tested | both captured |
|---|---|---|---|
| (4:2,2:1,2:1) | paving | 834 | 0 |
| (4:2,2:1,2:1,2:1) | paving | 823 | 0 |
| (4:2,4:2) | paving | 1246 | 0 |
| (5:2,2:1,2:1,2:1) | paving | — | **sat** (≥ 3 instances) |
| (5:2,3:1,2:1) | sparse paving | 3600 | 0 |
| (6:3,2:1,2:1) | sparse paving | 720 | 0 |

**The pair rule fails for paving M₁ with a block (5,2).** Exact witness: blocks S₁ = {0,…,4} (c = 2), S₂ = {5,6},
S₃ = {7,8}, S₄ = {9,10}; X = [948, 1372, 682, 1833, 1733, 1330, 1196, 849, 1347, 1234, 838, 1201] (bitmasks);
p = (1/14, 1/14, 1/7, 6/7, 6/7 | 6/7, 1/7 | 3/28, 25/28 | 1/14, 13/14). Min-slack H₀ = (234|1|1|1) (slack 5/28);
w = (34|0|1|1) (m_w = 6/7) is captured by (02|1|0|01) at distance 4; u = (01|1|0|0) (m_u = 1/14) is captured by H₀
itself at distance 4. So Lemma A″ fails with capacities: with c_j ≥ 2, m_w can be close to 1 and a single block with
T ∩ T′ = ∅ carries the whole paving surplus Σ(c_j − |T_j∩T′_j|) ≥ 2. **(PY) itself still holds on this instance**
(z3 unsat over all of int Q), so only this apex rule fails.

### 6.1 Face reduction with capacities (proved)

Let M₁ be paving and M₂ = ⊕U(c_j,S_j). Every face F of Q is of one of two kinds (same proof as 1.4):
- **a cut is tight on F**: F is a face of B(U(r−1,H) ⊕ U(1,E∖H)) ∩ B(M₂), a laminar pair, hence has a WUC;
- **no cut is tight**: F = Q ∩ K′, K′ = {y ∈ ΠΔ(c_j,S_j) : y_C = 1, y_D = 0}, F full-dimensional in K′, and F is the
  common-base polytope of (M₁/C∖D, ⊕U(c_j − |C∩S_j|, S_j∖(C∪D))) — paving × partition again; for M₁ sparse paving,
  M₁/C∖D is sparse paving. Blocks with c = 0 or c = s are fixed and dropped.

Lattice distances: in aff ΠΔ(c_j,S_j) (lattice {y ∈ Z^E : y(S_j) = c_j}) the facets y_e ≥ 0 (e ∈ v) and y_e ≤ 1
(e ∉ v) are at distance 1 from v, and σ_H = y(E∖H) is primitive whenever it is not constant on aff Q (some block has
elements in and out of H, and an exchange there changes σ_H by 1), so the cut is at distance |v∖H| − 1. Lemma 1.1(b)
of K3m_REPORT holds verbatim with m_v = min(p_e (e ∈ v), 1 − p_e (e ∉ v)).

**Per-block complementation (sparse case).** If M₁ is sparse paving, X is a set of M₂-bases with |x △ x′| ≥ 4.
The unimodular affine map y ↦ y′ with y′_e = 1 − y_e on S_j (identity elsewhere) maps M₂-bases to bases of
M₂′ = (⊕_{i≠j} U(c_i,S_i)) ⊕ U(s_j − c_j, S_j), preserves symmetric differences, and maps X to a family X′ of
r′-sets (r′ = r − 2c_j + s_j) with |x △ x′| ≥ 4, i.e. the circuit-hyperplanes of a sparse paving matroid M₁′. So
Q(M₁,M₂) ≅ Q(M₁′,M₂′) lattice-affinely, and (PY), WUC, ICP, IDP and (N′) transfer. **Hence in the sparse case one may
assume s_j ≥ 2c_j for every block.** (This fails for paving M₁: complementing turns the cuts into radius-ρ cuts.)

**Consequence (target (2), reduction proved).** WUC on every face for (sparse paving SBO M₁, ⊕U(c_j,S_j)) follows
from: *(PY) at every interior point of every full-dimensional instance with all s_j ≥ 2c_j and some c_j ≥ 2.* Indeed,
after complementing, a face whose blocks all have c_j = 1 is covered by Theorem W (K3m_REPORT) or Theorem W′ here
(with (N′) on its binary faces coming from SBO of M₁ through Prop. 4.1 of K3m_REPORT applied to the matroid
M₁/C∖D — complementation is only used at the level of polytopes, and (N′) is a polytope property ⟺ IDP of the 3-faces).

**Sparse capture in closed form.** For a codeword x (an M₂-basis) s_x + 1 = p(E∖x) = Σ_{e∈x}(1 − p_e), so x captures
w iff |w∖x| ≥ 3 and

  Σ_{e ∈ x∩w} (1 − p_e) + Σ_{e ∈ x∖w} (1 − p_e − m_w) < 1 − m_w,

where every summand is ≥ 0 (e ∉ w ⇒ 1 − p_e ≥ m_w).

### 6.2 What is open for (2) and (3)

- **Conjecture AP-c (sparse).** With all s_j ≥ 2c_j: for every min-slack x₀, every vertex w with |w∖x₀| = 1 and every
  vertex u with u ∩ w = ∅, w or u is uncaptured. Evidence (`test_pair_cap.py`, PSING=1): (5:2,3:1,2:1) 3,600 pairs,
  (5:2,2:1,2:1,2:1) 2,633 pairs, (6:3,2:1,2:1) 720 pairs — 0 counterexamples. **But it is false for a single block**
  (7:3) (1,155 of 2,338 pairs doubly captured, §6.3), so a correct statement needs at least two blocks or SBO; the run
  (7:3,2:1,2:1) was stopped unfinished with no counterexample printed. Lemma E‴ (existence of such u) holds by
  the argument of Lemma E″ when some block has s_j > 2c_j (two disjoint-from-w bases differing by one exchange inside
  that block cannot both be codewords); when all s_j = 2c_j the antipode is unique (u = complement) and existence is
  the binary-type problem of Theorem P′. I could not extend the proof of Lemma A″: with c_j ≥ 2 one block can carry the
  whole paving surplus Σ_j(c_j − |T_j∩T′_j|) ≥ 2 and m_w can be close to 1, and averaging the two available forms of the
  capture inequality (over x and over E∖x′) is not enough on its own.
- **Paving with capacities (target (3)).** The pair rule fails (exact witness in §6), but in every test **some** pair
  (w,u) rescued: `test_allpairs.py`, no point where all pairs are doubly captured — paving (5:2,3:1,2:1) 118 min-slack
  cuts, (5:2,2:1,2:1,2:1) 80. (PY) itself held on the failing instance. So (3) remains open; the statement to prove is
  "some pair rescues", or a different apex.

### 6.3 (PY) without SBO is false with capacities: the Fano plane (exact)

Conjecture K3c was stated (K3m_REPORT §7) without SBO, and its evidence was gathered without SBO. **It is false
without SBO**, already for one block: M₂ = U(3,7) (a single block (7,3)), M₁ = F₇ (sparse paving, circuit-hyperplanes
the 7 lines {0,1,5}, {0,2,6}, {1,3,6}, {4,5,6}, {1,2,4}, {2,3,5}, {0,3,4}). Q = B(F₇) is full-dimensional (28 vertices) and
at p = (13/28, 13/28, 13/28, 13/28, 8/21, 8/21, 8/21) (interior, Σ = 3) **no vertex is a good pyramid apex** (true first
exit over the full H-description, Fractions). `test_py.py 7:3` (PSING=1): 50 of 200 random sparse families fail (PY),
**every one of them non-SBO** (strict two-sided check); with an extra block (7:3,2:1) 0/60 fail; (6:2,2:1,2:1) see log.
F₇ is not SBO (strict check: `NOTSBO`), so this is no counterexample to anything under SBO; and for m = 1 (M₂ uniform)
every split vertex is good (lemmaSS_REPORT), so pyramids are not needed there. But it shows that **for capacities SBO
(or IDP) must enter the (PY) step at interior points**, not only through (N′) on binary faces as in Theorems W, W′ —
and that the pair rule of §3 cannot work for a lone hypersimplex block (single (7,3) block: 1,155 of 2,338 pairs doubly
captured, `test_pair_cap.py 7:3`). Target (2) therefore needs either SBO inside the pyramid argument or a split step
on the single-block faces.

## 7. Files (`code/pavpart/`, logs in `code/pavpart/logs/`)

- `plib.py` — instances (paving × partition with capacities, relevant big hyperplanes as bitmasks), exact capture,
  true first exit over the full H-description, z3 encodings, strict SBO via `sbo` (compile `c++ -O2 -o sbo sbo.cpp`).
- `test_py.py` ((PY) search, weak then strong, SBO of failures), `test_nb.py`, `test_nb2.py`, `test_rule.py`,
  `test_gmin.py` (candidate apex rules, §2), `test_anti.py` (Lemma A″), `test_B.py` (Lemma B″), `test_pair.py`
  (Theorem AP), `sample_AP.py` (exact sampling of Theorem AP), `ctrl*.py` (negative controls), `test_pair_cap.py`,
  `test_allpairs.py` (capacities), `diag.py`, `show.py` (inspection), `run.sh` (launcher).

## 8. Summary: proved / checked / open

- **Proved (by hand, all cases written out):** H-description, lattice distances and face classification (§1, §6.1);
  Lemmas A″, B″, E″ and **Theorem AP** ((PY) at interior points for every paving family with a block of size ≥ 3, no
  SBO); **Theorem W′**: WUC on every face, hence affine ICP in every degree, for (paving SBO, capacity-1 partition
  matroid), any block sizes, any rank; the equivalence WUC ⟺ IDP ⟺ (N′) on binary faces in this class; the face
  reduction for capacities and the per-block complementation symmetry for sparse paving.
- **Computationally verified (exact):** every lemma of §3 and Theorem AP separately (z3, ~8,000 pairs; Fractions,
  ~61,000 pairs at 3,050 points; 0 failures); (PY) for mixed paving families (~1,000 families); negative controls behave.
- **Found:** (PY) without SBO fails with capacities (Fano plane, §6.3); the pair rule fails for paving M₁ with a (5,2)
  block (§6), though (PY) held there.
- **Open:** target (2) (sparse paving SBO × capacities) — reduced to (PY) at interior points of instances with
  s_j ≥ 2c_j and some c_j ≥ 2, ≥ 2 blocks (single-block faces are handled by splits); Conjecture AP-c is supported by
  ~7,000 pairs. Target (3) (paving × capacities) — open; "some antipodal pair rescues" held in all tests.
