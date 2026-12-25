# Conjecture R2s / Lemma SS: report of the R2s agent

(Work dir `scratchpad/w9`; scripts copied to `code/R2s/`. Python venv `scratchpad/venv`. All decisions exact: integers,
Fractions, z3 linear real arithmetic; floating point only proposes facets in `gpoly.py`, which verifies them exactly.)

**Status (updated as work proceeds).** Lemma SS, Conjecture R2s and Conjecture J are **still open** in general.
New in this report:

- **Theorem CS (proved, any rank).** For M₁ **paving** (any paving matroid, SBO not needed) and M₂ **any partition
  matroid** (arbitrary blocks and capacities), every split vertex has index 1 or 2, and the bad ones are exactly the
  *crossed squares* (§2). Corollaries: a fractional e lying in no big hyperplane of M₁ is good at every point; a bad
  vertex has both sides on (distinct) cut facets; an all-bad coordinate forces a *K₄ configuration* of four
  hyperplanes (Partner Lemma, §3).
- **Task 1 in general (§1).** Matroid form of the face-graph criterion; for M₂ a partition matroid the obstruction is a
  vector that is balanced on three partitions of W; 4-element index-2 obstructions are exactly "three perfect
  matchings of K₄"; relation to the broken complete quadrilateral.
- **Theorem K3 (proved, any rank, §4).** For M₁ sparse paving with transversal circuit-hyperplanes and M₂ a
  capacity-1 partition matroid with **all blocks of size ≥ 3**, (PY) holds at every interior point, with an explicit
  apex (a neighbour of the minimal-slack cut). SBO is not needed. Together with Theorem P this would give WUC for
  all SBO pairs of this class (𝒦′) **if** the mixed case (blocks of sizes 2 and ≥ 3) also has (PY): **Conjecture K3m**,
  supported by exact z3 searches (§5) — in the mixed case, even without SBO, some neighbour of the minimal-slack cut
  was always a good apex.
- **Computations (§5).** R2s holds (exact z3, every facet region) on all 244 hardest 5-dimensional IDP {0,±1}-cut
  0/1 polytopes flagged by the ssce sweep; (PY) and Lemma SS hold on 76 random (paving SBO, partition) instances of
  dimension 5–6; no coordinate with all split vertices bad occurs in 150 random SBO (paving, partition-with-capacities)
  instances of dimension 4–5; Theorem CS checked on 93,233 split joins.
- **No counterexample** to Lemma SS, R2s, J or ICP was found; so the ICP-at-kp test (task item 4) never triggered.

---------------------------------------------------------------------------------------------------

## 0. Notation

Q = B(N₁) ∩ B(N₂) ∈ 𝒞, p ∈ relint Q, e fractional, t = p_e, E′ = E − e, D(p) the split polytope, (q₀,q₁) a vertex
with minimal faces G₀ ⊆ F₀ = Q∩{x_e=0}, G₁ ⊆ F₁ = Q∩{x_e=1}. "Good" = index 1. For a face G and j ∈ {1,2} let
N_j^G be the face matroid of B(N_j∖e) (G ⊆ F₀) or of B(N_j/e) (G ⊆ F₁) at a relative-interior point of G; it is a direct
sum of minors of M_j, so SBO if M_j is. Its **components** are the classes of the relation "every tight set of G contains
both or neither" (tight sets of a point form a ring family; blocks of a maximal chain are exactly these classes; each
block minor is connected by maximality). W = Frac(G₀) ∩ Frac(G₁) = elements fractional on both sides.

(Proofs of the facts quoted from earlier reports — Fact V, Lemma D, ssproof Prop. 1–2 — are not repeated.)

---------------------------------------------------------------------------------------------------

## 1. Task 1: which matroid structures make a split vertex bad

**Proposition 1.1 (component form of the face-graph criterion).** (G₀,G₁) is bad iff for some prime ℓ there is
0 ≠ y ∈ F_ℓ^{E′} with y(C) ≡ 0 (mod ℓ) for every component C of each of the four face matroids
N₁^{G₀}, N₂^{G₀}, N₁^{G₁}, N₂^{G₁}. Such y vanishes off W (elements integral on one side are singleton components).

*Proof.* ssproof Prop. 2: C_G^ℓ is the kernel of the incidence matrix of the bipartite face graph H_G whose vertices
are the components of N₁^G and N₂^G and whose edges are the elements; flow conservation at a vertex C reads y(C) = 0
(with one side negated, which does not change the kernel up to the sign convention). Badness is C_{G₀}^ℓ ∩ C_{G₁}^ℓ ≠ 0
(ssproof Prop. 1). ∎

**Corollary 1.2 (M₂ a partition matroid ⊕U(c_k,S_k)).** The N₂-components on W are the sets S_k ∩ W, *the same on
both sides*. So, writing π^S = {S_k∩W}, π⁰ = N₁^{G₀}-components ∩ W, π¹ = N₁^{G₁}-components ∩ W (three partitions
of W): the vertex is bad iff some 0 ≠ y ∈ F_ℓ^W is balanced (sums to 0 mod ℓ) on every block of π^S, π⁰ and π¹. The vertex
condition says the same system has only y = 0 over R.

*Proof.* For U(c,S) at a point q, a set X is tight iff q(X) = min(c,|X|), i.e. X consists of ones of q or X ⊇ supp q ∩ S;
so the components meeting Frac(q) are S ∩ Frac(q) and singletons. Restrict to W ⊆ Frac(q₀)∩Frac(q₁). ∎

By doubling (M₁ ⊕ M₂*, pairs) this is fully general, so Corollary 1.2 is *the* general obstruction: **three
partitions of W whose block indicators span R^W but not Z^W**. Two partitions never do this (bipartite incidence
matrices are TU), which is why laminar pairs are always good (LSS Thm 3.2).

**Proposition 1.3 (4-element index-2 obstructions = three perfect matchings of K₄).** Let Y ⊆ W, |Y| = 4, and suppose
Y meets every component of the four face matroids in an even number of elements (so χ_Y is a common mod-2 flow and the
vertex is bad). For each face matroid that splits Y into two pairs, call the induced perfect matching of Y its *trace*.
Then **the traces of the four face
matroids on Y include all three perfect matchings of K₄ on Y** (for M₂ a partition matroid: μ₂⁰ = μ₂¹, and μ₁⁰, μ₁¹
are the two other matchings).

*Proof.* Y meets each component in 0, 2 or 4 elements, so each face matroid either has a perfect-matching trace or
has Y inside one component. Real flows of H_{G_i} supported in Y lie in {y(Y) = 0} (3-dimensional) and are:
(α) if μ₁^i ≠ μ₂^i, the line spanned by the ±1 vector whose sign classes are the pairs of the third matching ν^i
(conservation at a component meeting Y in two elements gives them opposite signs); (β) if both traces equal μ, or one is μ
and the other matroid has Y in one component, the plane {y(P) = 0 for P ∈ μ}; (δ) if neither has a trace, all of
{y(Y)=0}. The vertex condition forbids a common real flow supported in Y. (δ) meets everything; two planes of type (β)
in a 3-space meet; a plane (β, matching μ) and a line (α, sign matching ν) meet unless μ = ν, in which case the traces
are μ = ν on one side and the two other matchings on the other; two lines (α) meet iff ν⁰ = ν¹, and if ν⁰ ≠ ν¹ the traces
{μ₁⁰,μ₂⁰} ∪ {μ₁¹,μ₂¹} = (complement of ν⁰) ∪ (complement of ν¹) are all three matchings. ∎

Examples A and B (all-bad e = a₁): Y = {a₂,a₃,b₂,b₃}; traces M₂: {a₂b₂, a₃b₃}; N₁^{G₀}: {a₂b₃, a₃b₂} (from the line
{a₂,b₃,b₄} and {a₃,a₄,b₂}); N₁^{G₁}: {a₂a₃, b₂b₃} (`allbad.py A`, output in §5).

**Relation with the broken complete quadrilateral.** A pyramid with apex v over the exit facet x(L) ≤ r(L) fails iff
the lattice distance r(L) − |v∩L| is ≥ 2 (general_REPORT §7). For splits the analogous mechanism is
Corollary 3(b) of ssproof: if G₁ is an edge [A,B] and G₀ lies in the facet x(L) = r(L) of F₀, the index is
|ν·w| = | |B∩L| − |A∩L| |. So the *same* far flats that defeat pyramids defeat edge–facet splits exactly when an edge of
F₁ crosses them by 2, i.e. B∖A ⊆ L and (A∖B)∩L = ∅ with |A△B| = 4. In the 4-element obstruction of Prop. 1.3 the
three matchings are realised by two such flats (one per side) and the M₂ blocks: a *complete quadrangle* on Y
(4 points, 6 pairs), the point–line dual of the complete quadrilateral. In Example D the minimal common flows of all
3,309 bad full-dimensional split joins have supports of size 4 (ℓ = 2), 5–7 (ℓ = 3), 6 (ℓ = 2); **all 2,921 of the 4-element
ones lie inside one of the two 7-point planes that carry the broken quadrilaterals** (M₁-plane {0,1,3,4,5,8,9},
M₂-plane {1,2,3,5,6,8,9}; 798 inside both), while the 6- and 7-element ones do not (`supp.py`). So in Example D the
index-2 K₄-matching obstructions are produced by the broken-quadrilateral planes, the same flats that defeat pyramids.

---------------------------------------------------------------------------------------------------

## 2. Theorem CS: paving M₁ with an arbitrary partition matroid M₂

**Setting (class 𝒫).** M₁ paving of rank r (all circuits of size ≥ r), M₂ = ⊕_k U(c_k, S_k), Σc_k = r.
A *big hyperplane* is a hyperplane H of M₁ with |H| ≥ r. Then Q = Π_k Δ(c_k,S_k) ∩ ⋂_H {x(E∖H) ≥ 1}
(Edmonds; for paving, r(A) = |A| for |A| ≤ r−1 and r(A) = r−1 iff A lies in a hyperplane). Only H with
|H∩S_k| ≥ c_k for all k matter (otherwise the cut is implied by the integral polytope ΠΔ).

**Faces.** A face of B(M₁) is B(⊕ minors along a chain of flats). For paving M₁ a chain of tight flats is
I₁ ⊂ … ⊂ I_s (independent, rank ≤ r−2) ⊂ [H] ⊂ E, and M₁|H/I_s = U(r−1−|I_s|, H∖I_s), M₁/H = U(1, E∖H)
(every (r−1)-subset of H is independent). So a face of Q is either **laminar** (a hyperplane is tight: both face
matroids are direct sums of uniform matroids, TU, every split vertex good — LSS Thm 3.2) or again in 𝒫 after removing
fixed coordinates (M₁/I∖D is paving). Hence 𝒫 ∪ {laminar} is face-closed.

**Lemma 2.1 (two blocks per side).** At a split vertex, the N₁-components on each side meet W in at most two blocks.
More precisely, on side 0 the tight hyperplanes of q₀ (in M₁∖e) that meet W all contain the same (r−2)-set I of ones of
q₀, pairwise meet exactly in I, are at most two, and have q₀(H∖I) = 1; the blocks on W are {H∩W, W∖H} (one tight
hyperplane) or {P₁∩W, P₂∩W} (two, H_i = I ⊔ P_i). The same holds on side 1 for M₁/e (paving of rank r−1; its
hyperplanes are H − e for hyperplanes H ∋ e of M₁).

*Proof.* Tight sets of q₀ of rank ≤ r−2 are independent, hence consist of ones, and miss W. Tight sets of rank r contain
supp q₀ ⊇ W. A tight set X of rank r−1 lies in a hyperplane H with q₀(H) ≥ q₀(X) = r−1, so H is tight and X∩W = H∩W.
So the partition of W is generated by {H∩W : H tight hyperplane}. If H∩W ≠ ∅ then |H ∩ ones| ≤ r−2 (otherwise
q₀(H∖ones) ≤ 0). For two tight H ≠ H′ meeting W: H∩H′ has ≤ r−2 elements, hence is independent and tight, so it consists of
ones; H∪H′ spans, so q₀(H∪H′) = r; submodular equality q₀(H)+q₀(H′) = q₀(H∪H′)+q₀(H∩H′) gives |H∩H′| = r−2, hence
H∩H′ = H∩ones = H′∩ones =: I, independent of the pair. So H_i = I ⊔ P_i with P_i disjoint and q₀(P_i) = 1; since
q₀(E′∖I) = 2 there are at most two, and with two, W ⊆ P₁ ∪ P₂. ∎

**Theorem CS.** In class 𝒫, at every fractional e and every vertex of D(p):
1. Σ_k (|S_k∩W| − 1) ≤ 2 over the blocks meeting W;
2. the index is 1 or 2;
3. the index is 2 iff exactly two blocks meet W in two elements, S_k∩W = {f₁,g₁}, S_l∩W = {f₂,g₂}, all other blocks
   meet W in ≤ 1 element, and the side-0 and side-1 N₁-partitions {A₀, W∖A₀}, {A₁, W∖A₁} satisfy (after renaming)
   A₀∩Y = {f₁,f₂}, A₁∩Y = {f₁,g₂}, Y = {f₁,g₁,f₂,g₂} (a **crossed square**: the three partitions induce the three
   perfect matchings of Y). The obstruction is χ_Y.

*Proof.* By Cor. 1.2 and Lemma 2.1 the system is: y(S_k∩W) = 0 for all k, y(A₀) = 0, y(A₁) = 0 (y(W) = 0 is implied).
For each block k the space {y ∈ R^{S_k∩W} : y(S_k∩W) = 0} has dimension |S_k∩W| − 1 and maps to R² by
y ↦ (y(A₀∩S_k), y(A₁∩S_k)); the total map must be injective (vertex condition), so Σ(|S_k∩W|−1) ≤ 2, proving 1.
Only blocks with ≥ 2 elements carry y. Within a block two elements with the same membership type (in A₀?, in A₁?) would
give a real kernel vector, so types are distinct. Cases:
- one block {f,g}: kernel mod ℓ is a·u ≡ 0 with u = τ(f) − τ(g) ∈ {0,±1}² ∖ 0, forcing a ≡ 0: good;
- one block {f,g,h}: three distinct points of {0,1}² form a unimodular triangle, so the 2×2 matrix (τ(f)−τ(h), τ(g)−τ(h))
  has determinant ±1: good;
- two blocks {f₁,g₁}, {f₂,g₂}: the kernel mod ℓ is {(a,b) : a u₁ + b u₂ ≡ 0}, u_i ∈ {0,±1}²∖0 independent; it is nonzero iff
  ℓ | det(u₁,u₂) ∈ {±1,±2}, i.e. iff {u₁,u₂} = {±(1,1), ±(1,−1)}: one pair is split by neither or both of A₀, A₁, the
  other by exactly one each, which is the crossed square after renaming. The index is |det| = 2. ∎

*Check (`check_cs.py`, exact):* every full-dimensional split join at every e of 80 random paving/partition pairs (dims
3–5, SBO not imposed; 93,233 joins, 1,308 bad) and of Example B (808 joins, 144 bad): properties 1–3 hold with 0 violations. Example A is
**not** paving (it has 3-point lines in rank 4) and indeed violates Lemma 2.1 (3 blocks on a side) — a useful control.

**Corollary 2.2.** In class 𝒫:
(a) a bad vertex at e has a tight big hyperplane H₁ ∋ e on side 1 (q₁(H₁) = r−1 as a point of Q) and a tight big
hyperplane H₀ on side 0 with |H₀∖e| ≥ r, H₀ ≠ H₁; so both G₀ and G₁ lie in cut faces {x(E∖H) = 1} of Q;
(b) **if e lies in no big hyperplane of M₁, every vertex of D_e(p) is good** (at every p); in particular Lemma SS
holds at every p having such a fractional e;
(c) all split obstructions are mod 2 (no index 3, 4, 5 as in Example D).

*Proof.* (a) A bad vertex needs both N₁-partitions nontrivial on W. On side 1 a tight hyperplane H₁−e of M₁/e meeting W
has (r−3) ones and mass 1 on ≥ 2 fractional elements, so |H₁| ≥ r; on side 0, |H₀∖e| ≥ (r−2)+2. If H₀ = H₁ the two
traces A₀, A₁ would coincide on W. (b), (c) are immediate from (a) and Theorem CS. ∎

---------------------------------------------------------------------------------------------------

## 3. All-bad coordinates in class 𝒫: the Partner Lemma (K₄ configuration)

**Lemma 3.1.** In class 𝒫 suppose every vertex of D_e(p) is bad, and let v be a vertex with crossed square
Y = {f₁,g₁} ∪ {f₂,g₂} (labels as in Theorem CS, with A₀ = H₀∩W, A₁ = H₁∩W for tight hyperplanes H₀ on side 0 and
H₁ ∋ e on side 1). Then there are further big hyperplanes H₀′ (tight on side 0 at another vertex) and H₁′ ∋ e (tight on
side 1 at another vertex) with H₀′∩Y = {g₁,g₂} and H₁′∩Y = {g₁,f₂}. Together with the two M₂-blocks, the traces of
H₀, H₀′, H₁, H₁′ on Y are **all six pairs of Y**.

*Proof.* Perturb q₀ by Δ = a(χ_{f₁}−χ_{g₁}) + b(χ_{f₂}−χ_{g₂}) and q₁ by −λΔ, λ = (1−t)/t. This keeps (1−t)q₀+tq₁ = p,
all M₂-block sums, ones, zeros and all other coordinates; for small |a|,|b| the box constraints on Y stay slack. Among
the M₁-tight sets only H₀ and H₁ involve Y (Lemma 2.1), with Δ(A₀) = a+b and Δ(A₁) = a−b. If H₀ (resp. H₁) is the only
tight hyperplane on its side, feasibility is a+b ≤ 0 (resp. a−b ≥ 0); if the side has two tight hyperplanes the
condition is an equality. Since v is a vertex the feasible cone in the (a,b)-plane is pointed; in the generic case it is
spanned by ρ₁ = (1,−1) (keeps H₀ tight, slackens H₁) and ρ₂ = (−1,−1) (keeps H₁ tight, slackens H₀).
Move along ρ₁ to the next vertex w of D(p). At w, H₁ is slack. If no hyperplane becomes tight on side 1 at w, the side-1
N₁-partition is trivial on W(w), so w is good by Theorem CS — excluded. Hence a hyperplane H₁′ ∋ e becomes tight on side 1,
i.e. q₁(H₁′) increases along ρ₁: −λΔ(H₁′) > 0, i.e. [f₁∈H₁′] − [g₁∈H₁′] − [f₂∈H₁′] + [g₂∈H₁′] < 0. A box event at w would
remove an element of Y from W(w); then W(w) has at most one 2-element block (W(w) ⊆ W(v), and only Y is non-singleton), so
w is good — excluded. Hence Y ⊆ W(w), w is a crossed square on the same Y, and A₁′ ∩ Y ∈ {{f₁,g₂},{g₁,f₂}}; the sign
condition selects {g₁,f₂}. The side-0 statement is symmetric (move along ρ₂). When a side is two-sided at v, the second
tight hyperplane already gives the partner on that side (its trace is the complement in Y). ∎

So an all-bad coordinate carries a K₄ on Y whose six edges are labelled by two M₂-blocks and four M₁-hyperplanes
(two through e). Under SBO the *planar* version (all four hyperplanes through a common (r−3)-set, after contracting)
would be an M(K₄)-type minor; but, exactly as in ssproof Thm 8 for 𝒦, the four hyperplanes need not share their ones,
and Examples A/B-type configurations (in 𝒦 ⊆ 𝒫) show all-bad coordinates do occur for SBO pairs. **This is where a
proof of Lemma SS for 𝒫 stops; I could not close it.** (𝒦 ⊆ 𝒫, and Lemma SS for 𝒦 in all ranks is itself open.)

---------------------------------------------------------------------------------------------------

## 4. Pyramids in class 𝒦′ (transversal sparse paving × capacity-1 partition): Theorem K3

**Setting.** Blocks S₁,…,S_m with |S_j| = s_j ≥ 2, M₂ = ⊕U(1,S_j), M₁ sparse paving of rank m whose circuit-hyperplanes
are transversals, i.e. a code X ⊆ Π[s_j] of minimum Hamming distance ≥ 2. Vertices of Q are Π[s_j]∖X and
Q = Π_j Δ(1,S_j) ∩ ⋂_{x∈X} {σ_x(y) := Σ_j (1 − y_{j,x_j}) ≥ 1} (matroid intersection plus the sparse-paving
description of B(M₁)). For p ∈ int Q write p_j for the probability vector on block j, s_x = σ_x(p) − 1 (slack of cut x),
d(·,·) Hamming distance. The lattice distance of a vertex v from cut x is at most d(v,x) − 1, and for d(v,x) = 2 it is 1.
For v a vertex the box facets {y_{j,i} ≥ 0} give ratio p_{j,v_j} (distance 1); the redundant upper bounds give larger
ratios. So v is a good pyramid apex iff no cut x with d(v,x) ≥ 3 has s_x/(d(v,x)−1) < min(m_v, s_y : d(v,y) = 2), where
m_v = min_j p_{j,v_j}.

**Theorem K3 (proved; SBO not needed).** If every block has size s_j ≥ 3, then (PY) holds at every p ∈ int Q. Explicitly:
let x₀ ∈ X minimise s_x, let μ = p_{k,g} be the smallest entry of p off x₀ (g ≠ x₀_k), and w = x₀ with coordinate k
changed to g. Then w ∉ X and **for every x ∈ X with d = d(w,x) ≥ 3, s_x > (d−1)·m_w**, so w is a good apex
(it exits through a distance-1 facet).

*Proof.* w ∉ X since d(w,x₀) = 1. Put q_j = p_{j,x₀_j}, n_j = 1 − q_j ≥ (s_j−1)μ ≥ 2μ, so μ ≤ 1/2, and τ = m_w =
min(μ, q_j : j ≠ k). Fix x with d = d(w,x) ≥ 3, A = {j : x_j ≠ w_j}, and a_j = 1 − p_{j,x_j}. For x_j ≠ x₀_j,
a_j = q_j + (mass of the other s_j − 2 entries) ≥ q_j + μ.
- *x_k = g (k ∉ A).* s_x = Σ_A a_j − μ + Σ_{j∉A∪k} n_j ≥ Σ_A q_j + dμ − μ ≥ dτ + (d−1)μ > (d−1)τ.
- *x_k = x₀_k (k ∈ A, x differs from x₀ exactly on A′ = A∖k).* Minimality s_x ≥ s_{x₀} gives Σ_{A′} a_j ≥ Σ_{A′} n_j =
  (d−1) − Σ_{A′} q_j; with a_j ≥ q_j this gives Σ_{A′} a_j ≥ (d−1)/2. Then s_x = Σ_{A′} a_j + Σ_{j∉A′} n_j − 1 ≥
  (d−1)/2 + n_k − 1 ≥ (d−3)/2 + 2μ. If s_x < (d−1)τ ≤ (d−1)μ then (d−3)/2 < (d−3)μ, impossible for μ ≤ 1/2.
- *x_k = h ∉ {x₀_k, g} (x differs from x₀ exactly on A).* Here a_j ≥ q_j + μ for all j ∈ A (for j = k because of the
  g-entry). Minimality: Σ_A a_j ≥ d − Σ_A q_j; so 2Σ_A a_j ≥ d + dμ and s_x ≥ (d−2)/2 + dμ/2. Then s_x < (d−1)μ would
  force (d−2)/2 < (d−2)μ/2, i.e. μ > 1.
Every cut at lattice distance ≥ 2 thus has ratio > m_w = p_{j,w_j} for some j, and the minimum ratio over the facets is
attained only by facets taking value 1 at w (box facets or cuts with d(w,y) = 2), which are at lattice distance 1. ∎

**Faces.** A face of Q not inside a cut facet is a 𝒦′ polytope with smaller blocks (Q ∩ {y_{j,i} = 0}) or fewer blocks
(y_{j,i} = 1), with code X ∩ (sub-box) of distance ≥ 2. A cut facet {σ_x = 1} has vertex set {x with one coordinate
changed}, all of which are vertices (code distance 2); these Σ(s_j−1) points form a **unimodular simplex** in the
affine lattice (coordinates y_{j,i}, i ≠ x_j, identify the lattice with {z ∈ Z^N : Σz = 0}+e). So:

**Corollary K3.** If (PY) held at interior points of all 𝒦′ polytopes with *mixed* block sizes (some 2, some ≥ 3), then by
Theorem K3 for sizes ≥ 3, Theorem P (sizes all 2, using SBO ⇒ (N)) and the face description above, every SBO pair in
𝒦′ would have a WUC, hence affine ICP. **The mixed case is open.** The natural rule fails there: at sizes (2,3,2),
X = {(0,0,0),(0,1,1)}, p = ((71,29),(38,32,30),(60,40))/100 the rule picks w = (1,0,0) (μ = 0.29 in the size-2 block),
and x = (0,1,1) captures it: s_x/2 = 0.285 < m_w = 0.29; other vertices (e.g. (0,2,0)) are good there. The variant
restricted to size-≥3 blocks also fails (`kp_z3r5.py`: 2–58 failures per family). Whether (PY) itself holds in the
mixed case under SBO is tested in §5 (`kp_pyz3.py`).

---------------------------------------------------------------------------------------------------

## 5. Computations (running log)

| script | test | result |
|---|---|---|
| `allbad.py A`, `allbad.py B` | exact z3 points where every vertex at e is bad; anatomy of the bad vertices | A: e ∈ {a₁,b₁}; B: several e; all bad vertices are 4-element K₄-matching obstructions (Prop. 1.3) |
| `atpoint.py A …` | all split vertices at the A all-bad point x = (4/5,1/5,4/5,9/10,1/5,4/5,1/5,1/10) | only e = a₄, b₄ good, through a *pyramid-type split* (F₀ or F₁ a single vertex); a₂, a₃, b₂, b₃ also all-bad there |
| `badstats.py D` | all 3,309 bad full-dim split joins of Example D | index 2: 3,091 (supports 4 or 6), index 3: 132 (mod 3, supports 5–7), index 4: 86 (Z/4 or (Z/2)²) |
| `check_cs.py` | Theorem CS on 80 random paving/partition pairs (93,233 joins, 1,308 bad) + Example B | 0 violations; all bad joins are crossed squares of index 2; Example A (non-paving) violates Lemma 2.1 (3 blocks on a side) as expected |
| `test_pp.py` | (PY) and Lemma SS, exact z3 over all of int Q, random paving SBO M₁ × random partition M₂ with capacities, dim 5 (60) and dim 6 (16) | all hold |
| `kprime.py` | sparse paving SBO with transversal circuit-hyperplanes × capacity-1 partition into three 3-blocks (dim 6; codes of size 4, 6, 9 incl. a full Latin-square code) | (PY) holds |
| `r2s_dim5.py` | **R2s** (z3, every facet region) on the masks flagged by the ssce dim-5 sweep (maxsim ≥ 1) and the 94 largest | **all 244 masks: R2s holds in every facet region** (each region query unsat) |
| `allbad_pp.py` | class 𝒫 with SBO checked (strict two-sided `sbo`): for every fractional e, exact z3 search for a point where every vertex of D_e(p) is bad; 150 instances, dims 4–5, blocks of size ≥ 2 or ≥ 3 | 1,047 coordinates: 970 never have a bad vertex, 77 have bad vertices, **0 all-bad** (Lemma SS holds coordinate-wise there) |
| `kp_test.py`, `kp_test2.py` | 𝒦′, random codes (no SBO), ~35,000 exact random points, exit over the full H-description | (PY) never fails unless all blocks have size 2 (then it fails without (N), as expected); the rule of Theorem K3 never fails with all blocks ≥ 3 |
| `kp_z3.py`, `kp_z3w.py` | exact z3 search for a failure of the Theorem K3 apex (strong and weak capture forms) | sizes (3,3,3) 240 codes, (3,3,3,3), (4,3,3), (5,3,3): **0** (as proved); mixed (3,2,2): 240 failures — the rule needs all blocks ≥ 3; (2,2,2,2,2): failures (control) |
| `kp_z3r5.py` | rule variant: argmin restricted to blocks of size ≥ 3 | fails in mixed sizes (2–58 per family) |
| `kp_pyz3.py` | exact z3: is there p ∈ int Q with **no** good pyramid apex? | mixed sizes (3,2,2), (3,2,2,2), (3,3,2,2), (3,2,2,2,2), random codes with and without (N*): **0**; (2,2,2,2,2) without (N): 4 of 20 codes fail; with (N*): 0 |
| `kp_nbz3.py` | exact z3: can all neighbours of a minimal-slack cut x₀ be bad apexes? | mixed sizes (3,2,2) 60 codes, (3,2,2,2) 40, (2,3,2,2,2) 25, (3,3,2,2) 30: **never** (Conjecture K3m′ below); "r2-apex or r5-apex is good" fails twice |
| `supp.py D …` | supports of minimal common mod-ℓ flows of bad split joins of Example D vs the two broken-quadrilateral planes | §1: all 2,921 four-element supports lie in one of the two planes |

---------------------------------------------------------------------------------------------------

## 6. Conjectures and open problems (unproved statements)

- **Conjecture K3m.** In 𝒦′ with at least one block of size ≥ 3 (other blocks of size 2), (PY) holds at every interior
  point, without SBO. Stronger, **Conjecture K3m′**: some neighbour x₀[k→g] of a minimal-slack cut x₀ is a good apex.
  Where the Theorem K3 rule fails (§4 proof), the failing cases are exactly: (2a) the minimum μ sits in a size-2 block k,
  x agrees with x₀ on k and every large block lies in A′ (e.g. d = 3); (2b) μ sits in a large block k, x_k is a third
  element, and A contains size-2 blocks with μ > 1/3. K3m + Theorem K3 + Theorem P would give WUC (hence ICP) for every
  SBO pair in 𝒦′.
- **Lemma SS for class 𝒫** (paving × partition): open. By Theorem CS and Lemma 3.1 it reduces to excluding a K₄
  configuration of four big hyperplanes and two blocks at every vertex of D_e(p) simultaneously; Examples A/B (Example A
  is not paving; B is) show that single coordinates can be all-bad in 𝒦 ⊆ 𝒫, so the statement must use several e.
- **Conjecture R2s, Conjecture J**: open in general; no counterexample (§5).
- **Class (b)** (both transversal) and **class (c)** (pairs with N of bounded rank): no new results here. Class (c) with
  rank ≤ 5 is a finite check (exhaustive dim-5 sweep, about 20 CPU-hours), not run.

## 7. Files

Scripts (copied to `code/R2s/`): `lib9.py` (paving/partition generators, common bases, rank), `examples.py` (A, B, D,
cf11, cf13a, cf13b loaders), `anat.py` (face-matroid components, common mod-ℓ flows), `allbad.py`, `atpoint.py`,
`badstats.py`, `supp.py`, `check_cs.py`, `test_pp.py`, `allbad_pp.py`, `kprime.py`, `r2s_dim5.py`, `kp_rules.py`,
`kp_test.py`, `kp_test2.py`, `kp_z3.py`, `kp_z3w.py`, `kp_z3r5.py`, `kp_pyz3.py`, `kp_nbz3.py`, `apex.py`, `gen_dbg.py`.
Logs: `code/R2s/logs/`. They import `code/general/gpoly.py`, `menu.py`, `rules2.py`, `sbolib.py` via sys.path.
