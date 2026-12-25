# Conjecture K3m: report of the K3m agent

(Work dir `scratchpad/w11`; scripts copied to `code/K3m/`. All decisions exact: z3 linear real arithmetic and Python
Fractions. One script, `cert.py`, uses floating-point LP only to *suggest* Farkas multipliers; nothing rests on it.)

## Status

- **Theorem K3m (proved by hand, §2).** In 𝒦′, if at least one block has size ≥ 3, then (PY) holds at every interior
  point, for **every** code X of distance ≥ 2 (no SBO, no (N)). The apex is explicit and is a neighbour of a
  minimal-slack cut x₀, so **Conjecture K3m′ is also proved.** In fact a neighbour inside a block of size ≥ 3 always works:
  - let μ = p_{k,g} be the smallest entry of p *off x₀ inside the blocks of size ≥ 3*, and w = x₀[k→g];
  - w is a good apex, except possibly when k is the *only* block of size ≥ 3, s_k = 3, and w is captured by a cut x with
    x_k = h, the third element of S_k; then w′ = x₀[k→h] is a good apex.
- **Theorem W (proved, §5).** Let M₁ be a sparse paving **SBO** matroid of rank m and M₂ = ⊕_j U(1,S_j) with |S_j| ≥ 2.
  Then **every face** of Q = B(M₁) ∩ B(M₂) has a weak unimodular cover, so Q has the affine ICP in every degree.
  The ingredients are Theorem K3m (mixed sizes, and all sizes ≥ 3 too), Theorem P (all sizes 2), and two facts about faces.
  First, the face description of R2s §4, re-proved in §3 with one correction for tiny faces. Second, the condition (N′),
  which SBO gives on every 2×2×2 sub-box (§4). Circuit-hyperplanes of M₁ that are not transversals are allowed.
- **What SBO is used for:** only (N′), and only on faces all of whose blocks have size 2. Theorem K3m itself needs nothing.
- **Computations (§6):** every step of the proof was cross-checked by exact z3 queries; no counterexample anywhere.
- **Extensions (§7):** partial; see there.

---------------------------------------------------------------------------------------------------

## 1. Setting and the exit criterion

Blocks S₁,…,S_m, s_j = |S_j| ≥ 2; vertices are transversals y ∈ Π[s_j]; X ⊆ Π[s_j] a code of minimum Hamming
distance ≥ 2; V = Π[s_j] ∖ X; Q = conv V. For p ∈ int Q write p_{j,i} > 0 (Σ_i p_{j,i} = 1) and, for x ∈ X,
s_x = σ_x(p) − 1 = Σ_j (1 − p_{j,x_j}) − 1 > 0. d(·,·) is Hamming distance, D(v,x) = {j : v_j ≠ x_j}.
B = {j : s_j ≥ 3} ("big" blocks).

**H-description (re-proved).** Q = Π_jΔ(S_j) ∩ ⋂_{x∈X}{σ_x ≥ 1}, σ_x(y) = Σ_j Σ_{i≠x_j} y_{j,i}.
*Proof.* "⊆": σ_x(v) = d(v,x) ≥ 1 for v ∈ V. "⊇": let P′ be the right side and z a vertex of P′.
- If σ_x(z) = 1 for some x, then z lies in ΠΔ ∩ {σ_x = 1}. This set is the simplex with vertices x[j→i] (i ≠ x_j). Indeed
  the off-x coordinates (y_{j,i})_{i≠x_j} are ≥ 0 with total 1, and they determine y; y_{j,x_j} = 1 − Σ_{i≠x_j} y_{j,i} ≥ 0
  holds automatically.
  These vertices lie at distance 1 from x, hence are in V (distance ≥ 2 code). So z ∈ conv V.
- Otherwise z lies on no cut hyperplane, so it is a vertex of ΠΔ, i.e. a transversal, and not in X since σ_x(x) = 0. ∎

**Exit ratios.** For a vertex v and the ray y(t) = v + t(p − v), t ≥ 0:
- the box facet y_{j,v_j} ≥ 0 is reached at t = 1/(1 − p_{j,v_j});
- the other box constraints y_{j,i} ≥ 0 (i ≠ v_j) increase and are never reached;
- the cut σ_x(y(t)) = d + t(s_x + 1 − d), d = d(v,x), is reached at t = (d−1)/(d−1−s_x) if d ≥ 2, and never if d = 1.

Writing a hit time as 1/(1 − ρ), the *ratio* ρ is p_{j,v_j} for the box facet and s_x/(d−1) for the cut. Smaller ratio
means hit earlier. Lattice distances from v, in the affine lattice of ΠΔ: the box facet is at distance 1 (its functional
y_{j,v_j} is 1 at v, 0 on the facet); the cut x is at distance d(v,x) − 1 (σ_x is primitive, since it takes the
consecutive values d and d−1 on adjacent vertices).

**Definition.** x ∈ X *captures* v (at p) if d = d(v,x) ≥ 3 and s_x < (d−1)·p_{j,v_j} for every j ∈ D(v,x).

**Lemma 1.1 (capture = cut strictly first).**
- (a) If x captures v, then s_x < (d−1)p_{j,v_j} for *every* j, so the cut ratio is < m_v := min_j p_{j,v_j}.
- (b) If no x ∈ X captures v, then the first facet hit by the ray (the one of minimum ratio, ties allowed) can be chosen
  at lattice distance 1 from v. Hence v is a good pyramid apex at p, (PY) holds at p with apex v, and in the WUC
  induction p ∈ conv({v} ∪ σ) with σ a saturated simplex in the minimal face of the exit point (conjP §0, pyramid step).

*Proof.*
- (a) Suppose j′ ∉ D with (d−1)p_{j′,v_{j′}} ≤ s_x. For j ∈ D, p_{j,x_j} + p_{j,v_j} ≤ 1, so 1 − p_{j,x_j} ≥ p_{j,v_j}. Then
  s_x ≥ Σ_{j∈D} p_{j,v_j} + (1 − p_{j′,v_{j′}}) − 1 > d·s_x/(d−1) − s_x/(d−1) = s_x, a contradiction.
- (b) The minimum ratio is min(m_v; s_y/(d(v,y)−1) for d(v,y) ≥ 2). By (a), the condition "not captured" says that every
  cut with d ≥ 3 has ratio ≥ m_v. So the minimum is attained by a box facet or by a cut with d = 2, both at lattice
  distance 1. The saturation argument (conjP Lemma 1(b), pyramid step) only needs one hyperplane at lattice distance 1
  from v that contains the exit point. ∎

So (PY) at p ⟸ "some vertex is not captured". This *weak* (box-only) form ignores the d = 2 cuts, and it is what I prove.

---------------------------------------------------------------------------------------------------

## 2. Theorem K3m

Fix p ∈ int Q with X ≠ ∅ (if X = ∅ every vertex is good, all facets being box facets). Let x₀ ∈ X minimise s_x.
Relabel each block so that x₀_j = 0. Put
- q_j = p_{j,0} and n_j = 1 − q_j (the mass of block j off x₀);
- S := s_{x₀} = Σ_j n_j − 1 > 0.

For x ∈ X, minimality s_x ≥ S reads Σ_{j : x_j≠0} (1 − p_{j,x_j}) ≥ Σ_{j : x_j≠0} n_j.

**Theorem K3m.** Assume B ≠ ∅. Let μ = p_{k,g} = min{p_{j,i} : j ∈ B, i ≠ 0}, and w = x₀[k→g].
1. If w is captured by some x ∈ X, then B = {k}, s_k = 3 and x_k = h, where {0,g,h} = S_k.
2. In that situation w′ = x₀[k→h] is not captured.

Hence some neighbour of x₀ inside a block of size ≥ 3 is not captured, and by Lemma 1.1(b) it is a good apex: **(PY)
holds at every interior point of every 𝒦′ polytope with at least one block of size ≥ 3**, whatever the code.

Throughout, μ < 1/2: block k has at least two off-x₀ entries, each ≥ μ, and their sum is n_k < 1. Also n_j ≥ 2μ for
every j ∈ B. For a cut x put A(x) = {j : x_j ≠ 0} and r_j := n_j − p_{j,x_j} ≥ 0 for j ∈ A(x) (the mass of block j off
{0, x_j}). Then 1 − p_{j,x_j} = q_j + r_j, with r_j = 0 if s_j = 2 and r_j ≥ μ if j ∈ B.

### 2.1 Proof of part 1

Let x capture w, D = D(w,x), d = |D| ≥ 3, and R = Σ_{j∉A(x)} n_j. There are three cases for x_k.

**Case (i): x_k = g.** Then D = A(x)∖{k}.
1. For j ∈ D, p_{j,w_j} = q_j. The slack is s_x = Σ_D (q_j + r_j) + (1 − μ) + R − 1 = Σ_D(q_j + r_j) − μ + R.
2. Let m_D = min_D q_j. Capture gives s_x < (d−1)m_D. Since s_x ≥ d·m_D − μ, this forces m_D < μ. Hence
   Σ_D(q_j + r_j) < (d−1)μ + μ − R = dμ − R.   (1)
3. Minimality: s_x ≥ S = Σ_D n_j + n_k + R − 1 gives Σ_D (2q_j − 1 + r_j) ≥ n_k + μ − 1. That is,
   2Σ_D q_j + Σ_D r_j ≥ d + n_k + μ − 1.   (2)
4. From (1), 2Σ_D q_j + Σ_D r_j ≤ 2Σ_D(q_j + r_j) < 2dμ. With (2) and n_k ≥ 2μ: d − 1 + 3μ < 2dμ, so
   μ > (d−1)/(2d−3) > 1/2. Contradiction.

**Case (ii): x_k = 0.** Then D = A(x) ∪ {k}, |A(x)| = d − 1 ≥ 2, and p_{k,w_k} = μ.
1. For j ∈ A(x), 1 − p_{j,x_j} ≥ q_j (since x_j ≠ 0). Minimality gives Σ_{A(x)}(1 − p_{j,x_j}) ≥ Σ_{A(x)} n_j.
   Adding these: 2Σ_{A(x)}(1 − p_{j,x_j}) ≥ Σ_{A(x)}(q_j + n_j) = d − 1.
2. Hence s_x = Σ_{A(x)}(1 − p_{j,x_j}) + Σ_{j∉A(x)} n_j − 1 ≥ (d−1)/2 + n_k − 1 ≥ (d−3)/2 + 2μ.
3. Capture needs s_x < (d−1)μ, i.e. (d−3)/2 < (d−3)μ.
   - If d = 3 this reads 0 < 0, false.
   - If d ≥ 4 it gives μ > 1/2, false.

**Case (iii): x_k = h ∉ {0,g}.** Then D = A(x) ∋ k. Write A′ = A(x)∖{k}, η = p_{k,h} ≥ μ, and
ρ = n_k − μ − η ≥ (s_k − 3)μ (the remaining off-x₀ mass of block k).
1. The slack is s_x = Σ_{A′}(q_j + r_j) + (1 − η) + R − 1 = Σ_{A′}(q_j + r_j) − η + R.
2. Minimality: Σ_{A′}(2q_j − 1 + r_j) ≥ n_k + η − 1, i.e. 2Σ_{A′} q_j + Σ_{A′} r_j ≥ d − 2 + n_k + η.   (3)
3. Capture at j = k: Σ_{A′}(q_j + r_j) < (d−1)μ + η − R.   (4)
4. Doubling (4) and comparing with (3), using n_k − η = μ + ρ:
   **(2d−3)μ > d − 2 + ρ + 2R + Σ_{A′} r_j.**   (5)
5. Since μ < 1/2, (5) gives ρ + 2R + Σ_{A′}r_j < 1/2 and μ > (d−2)/(2d−3) ≥ 1/3. Now:
   - if s_k ≥ 4, then ρ ≥ μ and (5) gives (2d−4)μ > d−2, i.e. μ > 1/2;
   - if some j ∈ A′ is big, then r_j ≥ μ, and the same contradiction follows;
   - if some big j ∉ A(x) exists, then 2R ≥ 4μ, so (2d−7)μ > d−2. This is impossible for d = 3, and for d ≥ 4 it gives
     μ > (d−2)/(2d−7) > 1/2.

   Hence B = {k}, s_k = 3, and all blocks other than k have size 2. ∎(part 1)

Cases (i) and (ii) are now impossible in *all* size patterns, and (iii) only in the *exceptional configuration*
B = {k}, s_k = 3. In particular, **if two blocks have size ≥ 3, or one has size ≥ 4, then w itself is a good apex.**
For all sizes ≥ 3 this is Theorem K3 again, with a slightly different case (i).

### 2.2 Proof of part 2 (Lemma E)

**Exceptional configuration.** Block k = {0,g,h} has entries q_k, μ, η with q_k + μ + η = 1 and q_k, μ, η > 0. Every other
block is binary {0,1}, with entries q_j, n_j = 1 − q_j. The cut x = (x_k = h; binary support A′), |A′| = d − 1 ≥ 2,
captures w = x₀[k→g]. Suppose, for a contradiction, that some x′ ∈ X captures w′ = x₀[k→h]. Let A″ be the binary
support of x′. Split the binary coordinates into four classes:
- the class a = A′∩A″, with |a| = a;
- the class B = A′∖A″, with |B| = b;
- the class C = A″∖A′, with |C| = c;
- the rest, and put N_r = Σ_rest n_j ≥ 0.

Let q_a, q_b, q_c be the *averages* of q_j over the classes, and n_· = 1 − q_·, t_· = 2q_· − 1.

Every constraint used below is either linear in class sums, or is of the form "for every j in a class". The second kind
implies the same inequality for the class average. So all inequalities below hold for the averages; no symmetry
assumption is needed. (Only x₀, x, x′ are used; the rest of X is never needed.)

From x (capturing w, with D(w,x) = A′ ∪ {k}):
- s_x = a q_a + b q_b + c n_c + N_r − η;
- (Xμ) s_x < (a+b)μ; (Xa) s_x < (a+b)q_a if a > 0; (Xb) s_x < (a+b)q_b if b > 0;
- (Mx) a t_a + b t_b ≥ η − q_k = μ + 2η − 1 (this is s_x ≥ S, with S = Σ_bin n_j − q_k).

(Mx) and (Xμ) give s_x ≥ (a+b−1+μ)/2 and hence **(F1) μ > (a+b−1)/(2a+2b−1) ≥ 1/3, so η < 1 − μ < 2/3.**
I write σ = μ + η = 1 − q_k < 1.

**Case (i′): x′_k = h.**
- D(w′,x′) = A″, so d′ = a + c ≥ 3. Also d(x,x′) = b + c ≥ 2, and a + b ≥ 2.
- s_{x′} = a q_a + c q_c + b n_b + N_r − η.
- (Ya) s_{x′} < (a+c−1)q_a if a > 0; (Yc) s_{x′} < (a+c−1)q_c if c > 0.

Sub-cases:
- **a = 0** (so b ≥ 2, c ≥ 3).
  - (Yc) gives q_c < η − b n_b − N_r ≤ η. (Xb) gives c n_c < η.
  - So 1 = q_c + n_c < η(1 + 1/c) ≤ 4η/3, i.e. η > 3/4, contradicting η < 2/3.
- **a ≥ 1.**
  - (Xa) gives b q_b + c n_c + N_r − η < b q_a. (Ya) gives c q_c + b n_b + N_r − η < (c−1)q_a.
  - Adding: b + c − 2η < (b+c−1)q_a. So (b+c−1)n_a < 2η − 1, hence η > 1/2 and **q_a > 2 − 2η** (as b + c − 1 ≥ 1).
  - **c = 0:** (Ya) gives q_a < η. Then 2 − 2η < η, so η > 2/3. Contradiction.
  - **c ≥ 1, a = 1:** (Yc) gives a q_a < η. Contradiction as before.
  - **c ≥ 1, a ≥ 2:**
    1. (Yc) gives a q_a + b n_b + N_r − η < (a−1)q_c < a − 1. With q_a > 2 − 2η this yields η > (a+1)/(2a+1).
    2. With (F1) and σ < 1: (a+1)/(2a+1) + (a+b−1)/(2a+2b−1) < 1. The left side is
       1 + 1/(2(2a+1)) − 1/(2(2a+2b−1)), so the inequality forces b = 0, and then c ≥ 2.
    3. With b = 0: (Xa) gives c n_c + N_r < η, and (Ya) gives c q_c + N_r − η < (c−1)q_a. Adding:
       q_a > (c − 2η)/(c−1).
    4. (Xμ) gives q_a < μ + η/a < 1 − η + η/a. So c − 2η < (c−1) − (c−1)(a−1)η/a, i.e.
       1 < η(2 − (c−1)(a−1)/a) ≤ η(a+1)/a.
    5. So η > a/(a+1) ≥ 2/3. Contradiction.

**Case (ii′): x′_k = 0.**
- D(w′,x′) = A″ ∪ {k}, so d′ = a + c + 1. Also a + c ≥ 2 and b + c ≥ 1.
- s_{x′} = a q_a + c q_c + b n_b + N_r − q_k.
- (Yη) s_{x′} < (a+c)η; (Ya) s_{x′} < (a+c)q_a; (Yc) s_{x′} < (a+c)q_c.
- (My) a t_a + c t_c ≥ 0 (this is s_{x′} ≥ S).

Note (Xμ)+(Yη): 2a q_a + b + c + 2N_r − η − q_k < (a+b)μ + (a+c)η. Since −η − q_k = μ − 1, this is
**2a q_a + b + c − 1 + 2N_r < (a+b−1)μ + (a+c)η.**   (6)

Sub-cases:
- **a = 0** (b, c ≥ 2). (6) gives b + c − 1 < (b−1)μ + cη ≤ (b+c−1)·max(μ,η) < b+c−1. Contradiction.
- **c = 0** (b ≥ 1, a ≥ 2). (My) gives 2a q_a ≥ a. Then (6) gives a + b − 1 < (a+b−1)μ + aη ≤ (a+b−1)σ < a+b−1,
  since a ≤ a + b − 1. Contradiction.
- **a, b, c ≥ 1.**
  1. (Xa) gives b q_b + c n_c + N_r − η < b q_a. (Ya) gives c q_c + b n_b + N_r − q_k < c q_a.
  2. Adding: (b+c)n_a < η + q_k − 2N_r = 1 − μ − 2N_r. As b + c ≥ 2, 2a q_a > a + aμ.
  3. Then (6) gives a + b + c − 1 < (b−1)μ + (a+c)η ≤ (a+b+c−1)·max(μ,η) < a+b+c−1. Contradiction.
- **b = 0, a ≥ 2, c ≥ 1.**
  1. (Yc) gives q_c > q_a + (N_r − q_k)/a. Substituting in (Yη): (a+c)q_a + (a+c)(N_r − q_k)/a < (a+c)η, i.e.
     q_a < η + q_k/a.
  2. (Mx) with b = 0 gives q_a ≥ 1/2 + (μ + 2η − 1)/(2a). So a + μ + 2η − 1 < 2aη + 2(1 − μ − η), i.e.
     a − 3 + 3μ < (2a−4)η ≤ (2a−4)(1−μ).
  3. Hence μ < (a−1)/(2a−1), contradicting (F1) with b = 0.

**Case (iii′): x′_k = g.**
- D(w′,x′) = A″ ∪ {k}, so d′ = a + c + 1. Also a + c ≥ 2 and b + c ≥ 1.
- s_{x′} = a q_a + c q_c + b n_b + N_r − μ.
- (Yη) s_{x′} < (a+c)η; (Ya), (Yc) as in (ii′).
- (My) a t_a + c t_c ≥ μ − q_k = 2μ + η − 1.

Note (Xμ)+(Yη): **2a q_a + b + c + 2N_r − σ < (a+b)μ + (a+c)η.**   (7)

Sub-cases:
- **a = 0** (b, c ≥ 2). (7) gives b + c < (b+1)μ + (c+1)η ≤ (max(b,c)+1)σ < max(b,c) + 1 ≤ b + c. Contradiction.
- **a, b, c ≥ 1.**
  1. (Xa)+(Ya) gives (b+c)n_a < σ − 2N_r, so 2a q_a > 2a − aσ (as b + c ≥ 2).
  2. Then (7) gives 2a + b + c < (2a+b+1)μ + (2a+c+1)η ≤ (2a + max(b,c) + 1)σ < 2a + b + c. Contradiction.
- **b = 0, c ≥ 1, a ≥ 2.** (Mx) gives 2a q_a ≥ a + μ + 2η − 1. Then (7) gives a + c − 1 < aμ + (a+c−1)η ≤ (a+c−1)σ
  (as c ≥ 1). Contradiction.
- **c = 0, b ≥ 1, a ≥ 2.** (My) gives 2a q_a ≥ a + 2μ + η − 1. Then (7) gives a + b − 1 < (a+b−1)μ + aη ≤ (a+b−1)σ.
  Contradiction.

The three cases exhaust x′_k ∈ S_k = {0,g,h}. ∎(Lemma E, Theorem K3m)

**Remarks.**
1. The relaxed systems are tight at q_k = 0. For example, in case (iii′) with (a,b,c) = (1,1,1), the point q_k = 0,
   μ = η = 1/2, q_a = 1/2, q_b = q_c = 3/4 satisfies every constraint with equality. At q_k = 0, block k is binary and we
   are on a face of the cube type, where (PY) can fail without (N). So the size-3 block is exactly what saves the
   statement.
2. The non-uniform rule is necessary. The Theorem K3 rule (global argmin) fails in mixed sizes (R2s §4). The argmin
   restricted to big blocks fails exactly in the exceptional configuration, e.g. sizes (3,2,2,2),
   X = {(0,0,1,1),(1,0,1,0),(0,1,0,0),(2,0,0,1),(2,1,1,0),(1,1,0,1)},
   p = ((7,13,13),(13,20),(3/2,63/2),(10,23))/33.
   There x₀ = (0,0,1,1); w = (1,0,1,1) is captured by (2,1,1,0), and w′ = (2,0,1,1) is good (`r5fail.py`).
3. A *single* big block's neighbours can all be captured when there are two big blocks (z3 finds examples for sizes
   (3,3,2), (3,3,3), (3,3,2,2); `nbsub.py blk0`). The theorem avoids this because it picks the block of μ.

---------------------------------------------------------------------------------------------------

## 3. Faces of 𝒦′ polytopes (R2s §4 description, checked)

Let Q be a 𝒦′ polytope. For x ∈ X let Δ_x = Q ∩ {σ_x = 1} = conv{x[j→i] : i ≠ x_j}, as in §1.

**Proposition 3.1.** Every nonempty face F of Q is of one of two types.
- **(S)** F is a face of a cut simplex Δ_x, i.e. F = conv{x[j→i] : (j,i) ∈ I} for a set I of off-x positions. Such an F
  is a **unimodular simplex**.
- **(K)** F = conv(V∩K) = Q ∩ K for a sub-box K = Π_jΔ(S′_j), ∅ ≠ S′_j ⊆ S_j, and F is full-dimensional in K.
  - Blocks with |S′_j| = 1 are fixed coordinates; delete them.
  - Then F is the 𝒦′ polytope of the blocks S′_j with |S′_j| ≥ 2 and of the code X_K = X∩K, which still has distance ≥ 2.
  - Its affine lattice Z^E ∩ aff F is the lattice of aff K. In the chart (y_{j,i})_{i ∈ S′_j∖{i_j}} (one reference
    element i_j per block) this lattice is Z^{Σ(s′_j−1)}.
  - In this chart the box functionals y_{j,i} and the cut functionals σ_x (x ∈ X_K) are integral and primitive, so the
    lattice distances of §1 are the lattice distances in aff F.

*Proof.*
1. By the H-description, every facet of Q is a box facet Q∩{y_{j,i} = 0} or a cut facet Δ_x. Every face is the
   intersection of the facets containing it.
2. **F inside some cut hyperplane.** If F ⊆ {σ_x = 1}, then F is a face of Q contained in the face Δ_x, so F is a
   face of Δ_x.
   - In the chart (y_{j,i})_{i≠x_j}, x is 0 and x[j→i] is the unit vector e_{j,i}.
   - So Δ_x is the standard simplex conv{e_{j,i}}. Its affine lattice {z ∈ Z^N : Σz = 1} is generated by the differences
     e_{j,i} − e_{j′,i′}.
   - Hence Δ_x and all its faces are unimodular simplices.
3. **Otherwise.** F = Q ∩ {y_f = 0 : f ∈ Z} = Q ∩ K with S′_j = S_j∖Z_j. As a face of Q, F is the convex hull of the
   vertices of Q in K, i.e. F = conv(V∩K). After deleting fixed blocks, this is conv(K-transversals ∖ X_K).
4. **When F is not full-dimensional in K, it is of type (S).** Reduce K to m′ blocks of sizes s′_j ≥ 2.
   - If X_K = ∅, then F = K is full-dimensional.
   - Otherwise pick x ∈ X_K. Its m′-block neighbours N_K(x) lie in V. They are the vertices of a simplex of dimension
     dim K − 1 spanning {σ_x = 1} ∩ aff K. So F is full-dimensional unless every point of K at distance ≥ 2 from x lies in X.
     - m′ = 1: there is no such point. F = conv N_K(x) ⊆ {σ_x = 1}: type (S).
     - m′ ≥ 2 and some s′_j ≥ 3: the points x[j→i, l→h] and x[j→i′, l→h] (i ≠ i′, both ≠ x_j) are at distance 2 from x and
       adjacent. So they are not both in X, and F is full-dimensional.
     - m′ ≥ 3 and all s′_j = 2: a point z at distance 3 from x and a neighbour z′ of z at distance 2 from x are adjacent, so
       not both are in X. F is full-dimensional.
     - m′ = 2, s′ = (2,2): the only distance-2 point is the antipode. If it lies in X, F is the segment conv N_K(x):
       type (S).
5. **Lattice.** Z^E ∩ aff K consists of the integer points y with y_{j,i} = 0 off S′_j and y(S′_j) = 1. The chart
   coordinates identify it with Z^{Σ(s′_j−1)}. σ_x is primitive on it because it takes the values d and d−1 on adjacent
   vertices. ∎

**Check of R2s §4.**
- R2s writes "faces with y_{j,i} = 0 shrink blocks, y_{j,i} = 1 removes blocks, cut facets are unimodular simplices".
  This is correct.
- One addition: a sub-box face can drop dimension. This happens only for m′ = 1, or m′ = 2 with sizes (2,2) and the
  antipode in X. In both cases the face is then a face of a cut simplex. So the two types above are exhaustive.
- The families are closed under faces: a face of a type-(K) face is a face of Q.

---------------------------------------------------------------------------------------------------

## 4. What SBO gives: condition (N′)

**(N′)** For any three blocks i, j, l, pairs P_i ⊆ S_i, P_j ⊆ S_j, P_l ⊆ S_l, and fixed elements c_t ∈ S_t for the other
blocks, the 2×2×2 sub-box K₀ = P_i × P_j × P_l × Π_t{c_t} does **not** contain four points of X (a parity class).

(N′) is exactly condition (N) for every all-size-2 sub-box face K. Every 3-dimensional sub-cube of such a K is a sub-box
of the form K₀.

**Proposition 4.1.** If M₁ is sparse paving of rank m and SBO, then X satisfies (N′). Here M₁ may also have
non-transversal circuit-hyperplanes.

*Proof* (ssproof Prop. 7(a), adapted).
1. Suppose K₀ contains four code points. Points of a 2×2×2 cube at pairwise distance ≥ 2 form a parity class, so the four
   code points are one parity class.
2. Put C = {c_t}, |C| = m − 3, and Y = P_i ∪ P_j ∪ P_l (6 elements).
   - C is independent, because the other four points of K₀ are transversal bases containing C.
   - Let N = (M₁/C)|Y. It has rank 3 and r_N(T) = r_{M₁}(T ∪ C) − (m−3).
   - A 3-set T ⊆ Y is dependent in N iff T∪C is a non-basis of M₁ of size m. Since M₁ is sparse paving, this means
     T∪C is a circuit-hyperplane.
3. The four code points give four dependent triples. Any two of them meet in exactly one element, since two points of a
   parity class at distance 2 agree in one coordinate.
4. **No other dependent triple T exists.**
   - If T is a transversal of {P_i,P_j,P_l}, then T∪C is a transversal circuit-hyperplane in K₀ at distance 1 from a code
     point. This is impossible.
   - Otherwise T ⊇ {u,u′} = P_i (say) and T ∋ z ∈ P_j ∪ P_l.
     - Some code point of the parity class uses u at block i and z at z's block: fixing two coordinates of a parity class
       fixes the third.
     - Its circuit-hyperplane H then meets H′ = T∪C in at least |C| + 2 = m − 1 elements. This contradicts sparse paving,
       where distinct circuit-hyperplanes share at most m − 2 elements.
5. **N ≅ M(K₄).**
   - Every pair of Y is independent: a pair lies in at most one of the four triples, and in four 3-sets.
   - So N is a rank-3 paving matroid whose only lines with ≥ 3 points are the four triples.
   - Each point lies on exactly two of them, and two of them meet in one point: the complete quadrilateral. This is M(K₄)
     (points ↔ edges of K₄, lines ↔ triangles).
6. M(K₄) is not SBO. This is classical; conjP `mk4.py` re-checks it by strict two-sided brute force: 12 of the 256 ordered
   pairs of bases fail.
7. SBO is closed under minors, so M₁ is not SBO. ∎

Conversely, no other consequence of SBO is used anywhere. In particular Theorem K3m holds for non-SBO, non-IDP-looking
codes, e.g. a full parity class of a 2×2×2 sub-box next to a block of size 3. The size-3 block keeps (PY) true at
interior points. The bad pyramid then lives on the face y_{k,·} = 0, where (N′) is needed.

---------------------------------------------------------------------------------------------------

## 5. Theorem W (WUC and ICP for SBO pairs in 𝒦′)

**Theorem W.** Let M₂ = ⊕_j U(1,S_j) and let M₁ be a sparse paving SBO matroid of rank m on E = ⊔S_j. Then every face
of Q = B(M₁) ∩ B(M₂) has a weak unimodular cover. Consequently every face has the affine Integer Carathéodory
Property in every degree: for every integral w ∈ kF, w = Σ n_i v_i with n_i ∈ Z_{≥0}, Σ n_i = k, and the v_i affinely
independent vertices of F.

*Proof.*
1. **Q is a 𝒦′ polytope.**
   - Blocks of size 1 are fixed coordinates (contract them). So assume |S_j| ≥ 2.
   - By matroid intersection, Q = conv(common bases).
   - The common bases are the transversals that are not circuit-hyperplanes of M₁: rank-m non-bases of a sparse paving
     matroid are exactly its circuit-hyperplanes.
   - Two circuit-hyperplanes share at most m − 2 elements, so X = {transversal circuit-hyperplanes} has distance ≥ 2.
   - Non-transversal circuit-hyperplanes do not affect Q.
2. **Induction.** Induct on dim F over the faces F of Q (Proposition 3.1). Let p ∈ F. If p lies in a proper face, use
   induction. If F is of type (S), F is itself a saturated simplex. So let F be of type (K) and p ∈ relint F. F is a
   full-dimensional 𝒦′ polytope with blocks s′_j ≥ 2 and code X_K.
3. **(PY) at p.** There are four cases.
   - If m′ ≤ 2, every cut is at lattice distance ≤ 1 from every vertex, so every vertex is a good apex.
   - If some s′_j ≥ 3, Theorem K3m gives an uncaptured vertex.
   - If all s′_j = 2 and m′ ≥ 3, F is a 𝒦-polytope in the cube chart (y_{j,u′_j} ∈ {0,1} for S′_j = {u_j,u′_j}). Its code
     satisfies (N) by Proposition 4.1, so Theorem P (conjP §3) gives an uncaptured vertex.
   - (When X_K = ∅ every vertex is good.)
4. **Pyramid step** (Lemma 1.1(b) and conjP §0).
   - The ray from the apex v through p leaves F at y* on a hyperplane at lattice distance 1 from v, in the lattice of
     aff F.
   - y* lies in the relative interior of a proper face G of F, which is a face of Q. By induction y* ∈ σ for a saturated
     simplex σ ⊆ G.
   - Then conv({v} ∪ σ) is a saturated simplex containing p.
5. **ICP.** WUC ⇒ ICP in every degree is Lemma 0 of split_saturation.md. ∎

**Corollary.** Theorem W contains conjP Corollary 5 (all blocks of size 2) as the special case s_j ≡ 2. It also contains
the all-≥3 case (Theorem K3 + §3), now with the faces checked. The class 𝒦′ ∩ SBO is therefore settled: **WUC on every
face, hence ICP; equivalently the Gijswijt–Regts conjecture holds for every pair (sparse paving SBO, capacity-1 partition
matroid).** (Since WUC ⇒ IDP, this also re-proves IDP for these pairs.)

---------------------------------------------------------------------------------------------------

## 6. Computations (all exact; scripts in `code/K3m/`, logs in `code/K3m/logs/`)

"Capture" below is the weak (box) capture of §1. Random codes are greedy distance-2 codes of random target size. x₀ = X[0]
is imposed to be min-slack by constraints.

| script | question | result |
|---|---|---|
| `nbweak.py` | K3m′ in the weak form: can all neighbours of a min-slack x₀ be captured? sizes (3,2,2), (3,2,2,2), (2,3,2,2,2), (3,3,2,2), 30 codes each | never (0) |
| `nbsub.py big` | can all neighbours inside blocks of size ≥ 3 be captured? (3,2,2), (3,2,2,2) 20 codes each; (3,3,2) 25, (3,3,2,2) 20, (4,3,2,2) 20, (3,2,2,2,2) 12 | never (0), the statement of Thm K3m |
| `nbsub.py small` | same for neighbours in size-2 blocks only | sat for 20/20 and 14/20 codes (size-2 neighbours do not suffice) |
| `nbsub.py blk0` | same for the neighbours of *one* big block | sat in (3,3,2) 3/20, (3,3,3) 7/20, (3,3,2,2) 7/20; 0/20 in (4,2,2,2): one must take the block of μ |
| `r5fail.py` | argmin over big blocks fails? | only with a single big block of size 3 ((3,2,2,2), (3,2,2,2,2)); always via x_k = third element; w′ good there (Remark 2) |
| `pair.py` | Step 1 relaxed to X = {x₀,x}: all 24,755 patterns (x, k) over 60 size vectors with blocks of sizes 2–4, m ≤ 5 | capture possible **only** in the exceptional configuration (16 patterns), 0 violations |
| `rcase.py` | Lemma E with the full code: x captures w with x_k = h, and w_h captured? (3,2,2,2), (3,3,2), (4,2,2,2), (3,3,2,2): 41+36+84+107 queries | all unsat |
| `triple.py 10` | Lemma E relaxed to X = {x₀,x,x′}: every class pattern a+b+c ≤ 10, r ≤ 2, all three values of x′_k | all unsat (independent of the hand proof) |
| `verify_rule.py` | the full rule of Thm K3m (w, or w′ in the exceptional configuration) with all codewords: (3,2,2) 196 queries, (3,2,2,2) 228, (2,3,2,2,2) 170, (3,3,2,2) 332, (4,2,2,2) 240, (3,2,2,2,2) 134 | all unsat |
| `sample_rule.py` | 15,500 random exact points (sizes (3,2,2), (3,2,2,2), (2,2,3,2,2,2), (4,2,3,2), (2,…,2,3) with m = 7, (5,2,2)); the rule's apex tested with the **full** first-exit computation over the H-description (box, redundant upper bounds, all cuts) | the apex is always good; the w′ branch was needed 3 times; the assertion "w captured ⇒ exceptional configuration" never failed |
| `cert.py` | floating LP, class-symmetrised Lemma E: Farkas multipliers | used only to find the combinations written in §2.2; several patterns have max margin exactly 0, attained at q_k = 0 (Remark 1) |

---------------------------------------------------------------------------------------------------

## 7. Beyond capacity 1 and beyond transversal circuit-hyperplanes

**Non-transversal circuit-hyperplanes.** These are covered by Theorem W as stated. They do not change Q. The only place
where they could matter is SBO ⇒ (N′), and Proposition 4.1 step 4 handles them.

**Capacities (M₂ = ⊕U(c_j,S_j), M₁ sparse paving of rank Σc_j).**
- **Reduction (sketch; the first two bullets are proved, the third is not fully checked — I did not redo the
  dimension-drop analysis of Prop. 3.1 for sub-hypersimplex faces).**
  - Q = Π_jΔ(c_j,S_j) ∩ {y(E∖H) ≥ 1 : H ∈ X}, where X is the set of circuit-hyperplanes that are M₂-bases; it satisfies
    |H∩H′| ≤ r−2. Other circuit-hyperplanes give redundant cuts, since y(H) ≤ Σ_j min(c_j,|H∩S_j|) ≤ r−1 on ΠΔ.
  - The face of B(M₁) at a tight circuit-hyperplane H is B(U(r−1,H) ⊕ U(1,E∖H)). So every face of Q lying in a cut
    hyperplane is a face of a *laminar pair*. Those have WUC by LSS Thm 3.2 and split_saturation Theorem 1.
  - Every other face is Q ∩ K for a product of sub-hypersimplices (fix y_e = 0 or 1), i.e. a polytope of the same kind.
    Complementing a block (y ↦ 1−y on S_j, H_j ↦ S_j∖H_j) maps the class to itself and exchanges c_j ↔ s_j − c_j.
    So blocks with c ∈ {1, s−1} are simplices, and the only new blocks are hypersimplices with 2 ≤ c ≤ s−2 (s ≥ 4).
  - Hence WUC for (sparse paving SBO, any partition matroid) would follow from:

  **Conjecture K3c.** For Q = ΠΔ(c_j,S_j) ∩ cuts as above, with some block of size ≥ 3, (PY) holds at every interior point.
  Together with Theorem P on all-binary faces, this would give WUC on every face. On those faces (N′) again comes from
  SBO through Prop. 4.1: contract the r − 3 elements fixed at 1 and delete those fixed at 0; the argument is unchanged.
  - The pyramid set-up of §1 carries over: box facets y_e ≥ 0 (e ∈ v) and y_e ≤ 1 (e ∉ v) are at lattice distance 1; the
    cut H is at distance |v∖H| − 1.
  - Lattice-distance-1 capture is "s_H < (d−1)·min(p_e (e∈v), 1−p_e (e∉v))" with d = |v∖H|.
- **Evidence (exact z3, weak capture, no SBO imposed).**
  - (PY) holds for all random codes tested: blocks (4:2,2:1,2:1) 30 codes, (4:2,3:1,2:1) 30, (4:2,4:2) 30,
    (4:2,2:1,2:1,2:1) 40, (4:2,3:1,2:1,2:1) 25, (4:2,2:1,2:1,2:1,2:1) 10 (`capc.py`).
  - The *proof method* of §2 does **not** transfer verbatim. With a (4,2) block plus binary blocks, all exchange-neighbours
    of x₀ inside the hypersimplex block can be captured (`capnb.py`: 6/30 codes for (4:2,2:1,2:1), 8/20 for
    (4:2,2:1,2:1,2:1); e.g. at the octahedron centre).
  - But some neighbour of x₀ (possibly in a binary block) was always uncaptured (`capnball.py`: 0/30 and 0/20; also
    (4:2,4:2,2:1) 0/12, (5:2,2:1,2:1,2:1) 0/12, (6:3,2:1,2:1) 0/10). For
    (4:2,4:2) and (5:2,2:1,2:1) the big-block neighbours already suffice (0/30, 0/20).
  - So Conjecture K3c′ ("some exchange-neighbour of a min-slack cut is a good apex") is supported, but its proof would need
    a different choice than the argmin rule. **Open.**

---------------------------------------------------------------------------------------------------

## 8. Summary: proved / checked / open

- **Proved (by hand, every case written out above):**
  - Lemma 1.1 (capture criterion);
  - the H-description and the face classification of 𝒦′ polytopes (Prop. 3.1);
  - Theorem K3m with its explicit rule, hence Conjectures K3m and K3m′ (any code, no SBO);
  - Prop. 4.1 (SBO ⇒ (N′));
  - **Theorem W: WUC on every face, hence affine ICP in every degree, for every pair (sparse paving SBO M₁,
    capacity-1 partition matroid M₂)**, using Theorem P of conjP for the all-binary faces.
- **Computationally verified (exact):** each step of the proof separately and the final rule (§6); no counterexample.
- **Open:**
  - Conjecture K3c / K3c′ for partition matroids with capacities (hypersimplex blocks with 2 ≤ c ≤ s−2). (PY) and
    "some neighbour of x₀" held in every z3 test, but the argmin rule fails, so a new argument is needed.
  - The face reduction for that case is only sketched (§7).
  - Nothing here addresses paving (non-sparse) M₁ or general SBO pairs; Lemma SS / R2s / J remain open.
