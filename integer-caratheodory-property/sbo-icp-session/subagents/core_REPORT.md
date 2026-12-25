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

## 3. Towards Lemma SS in the caps class: a refuted shortcut and the refined target

**Shortcut tried and REFUTED (EXACT).** By Cor. S1 it would suffice that some fractional e has a vertex of the
*matroid* split polytope D^P_e(p) (P = B(M2)) lying strictly inside all caps ("Conjecture AV"). It held at 7,200
top-dimensional sample points (LP sampling, `dp_avoid.py`), and at 1,800 further points every miss disappeared with
more objectives — but it is **false on faces**: `dp_faces.py` / `dpf_inspect.py` give an exact counterexample on a
3-dimensional type-I face, B(N) = octahedron Δ(2,4) on the free coordinates {2,4,5,6}, X ∩ B(N) = one vertex H, the face
of Q is the square pyramid conv(B(N) ∖ H), and at p = (0,0,113/374,0,69/187,117/187,263/374,1,1) (p(H) = 560/187 < 3)
each of the four fractional elements has exactly 3 split vertices of D^P, all inside or on the cap. Lemma SS still
holds there: the good split vertices lie on the square cap facet C_H, whose exchange graph K_{2,2} is connected. So
type-II vertices cannot be avoided; they have to be used.

**Refined target (CONJECTURE SS-conn).** In the caps class with M1 sparse paving SBO and M2 SBO, at every p in the
relative interior of a type-I face there are a fractional e and a vertex of D^Q_e(p) all of whose type-II sides have a
connected minimal exchange subgraph. By Cor. S2 this implies Lemma SS, hence (Theorem 1, plus WUC of type-II faces,
which are faces of bipartite root polytopes, a totally unimodular point configuration, KNOWN — Postnikov 2009) a WUC
and ICP for every such pair.
- Control: for M(K₄) × (opposite-edge pairs) at the centroid, no element has such a vertex (`dp_conn.py`), as it
  must (that polytope is not IDP).
- Evidence: see §4.3.

## 4. Theorem SC: one cap, any matroid (PROVED)

**Theorem SC.** Let M be *any* matroid and H a base of M. Then every face of Q = conv(B(M) ∖ {H}) has a weak
unimodular cover; hence Q has affine ICP in every degree. Equivalently: for the sparse paving (laminar, hence gammoid)
matroid L_H whose only circuit-hyperplane is H, every pair (L_H, M) satisfies WUC and ICP, **for every matroid M** —
in particular for every non-gammoid SBO matroid M (Vámos, all its extensions, …), so this is an infinite class of
pairs containing an arbitrary non-gammoid. No SBO hypothesis is needed.

*Proof.* Induction on dimension over the class 𝒮 = {faces of such Q}. By Lemma 2.1 a face is of type I — again
conv(B(N) ∖ {H}) with N a face matroid and H ∈ B(N), or just B(N) — or of type II, a face of the cap facet
C_H = χ_H + R(Γ_H). Type-II faces have a WUC: the vectors e_b − e_a of a bipartite graph form a totally unimodular
configuration, so every affinely independent subset spans a unimodular simplex of the affine lattice (Z ∩ T is spanned
by the configuration, Prop. S step 1–2), and Carathéodory puts every point in such a simplex. Plain base polytopes are
covered by Cor. S1 + Theorem 1. So let Q = conv(B(M) ∖ {H}) be full-dimensional in B(M) with dim ≥ 2, p ∈ relint Q;
then p ∈ relint B(M), p(H) < r − 1, and p_e ∈ (0,1) exactly for the elements e that are neither loops nor coloops.
Fix such an e, write P = B(M) and D^P, D^Q for the split polytopes of P and Q at e (D^Q ⊆ D^P, nonempty).
- e ∉ H: F1^Q = B(M/e) has no cap, F0^Q = B(M∖e) ∖ {H}, and D^Q = D^P ∩ {q0(H) ≤ r−1}. Let (q0,q1) be a vertex of
  D^P **minimising q0(H)**. If q0(H) < r − 1 it is a vertex of D^Q; q0 lies off the cap facet, so the minimal faces of
  q0, q1 in F0^Q, F1^Q have the same tangent spaces as in F0^P, F1^P, and the vertex is good by Cor. S1.
- e ∈ H: symmetric, with F0^Q = B(M∖e), F1^Q = B(M/e) ∖ {H − e}; take a vertex of D^P minimising q1(H).
Then Theorem 1 (the faces G_i are proper faces in 𝒮, with WUC by induction) puts p in a saturated simplex.
*Degenerate case:* for every fractional e the minimum is ≥ r − 1. Write p = Σ_B λ_B χ_B with **all** vertices
B ∈ V(Q) = B(M) ∖ {H} and λ_B > 0 (possible, p ∈ relint Q). For e ∉ H the point
(Σ_{B∌e} λ_B χ_B/(1−t), Σ_{B∋e} λ_B χ_B/t) lies in D^P, so Σ_{B∌e} λ_B (|B∩H| − (r−1)) ≥ 0; every term is ≤ 0, so
**every base B ≠ H avoiding e is adjacent to H**. For e ∈ H similarly **every base B ≠ H containing e is adjacent
to H**. Take a base B with d(B,H) ≥ 2 (if none exists, Q ⊆ {x(H) = r−1}, which contradicts full dimension). Then
B ∩ H consists of coloops and E ∖ (B ∪ H) of loops; so, writing E′, B′, H′ for E, B, H without loops and coloops,
B′ = E′ ∖ H′ and r′ := |H′| = d(B,H) ≥ 2. If r′ ≥ 3, basis exchange gives, for x ∈ B′, a y ∈ H′ with B″ = B − x + y a
base. Then d(B″,H) = r′ − 1 ≥ 2 and y ∈ B″ ∩ H is not a coloop, which contradicts degeneracy at e = y. So r′ = 2 and
|E′| = 4: M is, up to loops and coloops, a rank-2 matroid on 4 elements with complementary bases H′, B′, i.e. U(2,4),
U(2,4) minus one other pair, or U(1,2) ⊕ U(1,2). Q is then a square pyramid with apex at lattice distance 1 from its
square base, a unimodular tetrahedron, or a unimodular triangle; each has a unimodular triangulation. ∎

**EXACT sanity checks.** (`sc_rule.py`, exact rational vertices) At random rational relative-interior points of
type-I faces conv(B(N) ∖ {H}) of random matroids M on 9 elements (V8 extensions, gammoids, laminar, partition and
random sparse paving matroids; the last are often not SBO), the rule "some fractional e has its extremal split vertex
strictly off the cap" held at every point except in the tiny case, exactly as the proof says (see §6 for counts).
The AV counterexample of §3 is precisely this tiny case (octahedron on 4 free coordinates, one cap).

**Why one cap is easy and several caps are not.** With one cap, D^Q is D^P cut by a single half-space, so an extremal
vertex of D^P survives. With several caps, D^P is cut by one family of side-0 half-spaces and one family of side-1
half-spaces. The half-spaces within a family have disjoint violation regions (Lemma 2.1(b)), but a side-0 cap and a
side-1 cap can together cut off every vertex of D^P. The good vertices must then be found on cap facets, with
connected exchange graphs (Cor. S2). This is exactly where the sparse-paving matroid's SBO hypothesis (no M(K₄)
configuration, Prop. 1.5 of general_REPORT) has to enter.

## 5. Counterexample route (bounded compute) — no candidate

All instances below contain a certified non-gammoid (a V8 deletion minor ⇒ Ingleton violation), n = 9 or 12, rank 4
or 6, i.e. inside the open window of §0. The "exact Lemma SS" test is the bridge `ev` (z3 per split group plus maxsim);
an ICP test would only have been run on an SS failure, and none occurred.
| run | instances | dims | bad joins / joins | groups failing SS | 
|---|---|---|---|---|
| t_core part (V8-ext × partition) | 22 | 6–7 | 3,004 / 817,402 | 0 (EXACT) |
| t_core mix (V8-ext × gammoid/laminar/partition) | 19 | 6–7 | 3,308 / 461,839 | 0 (EXACT) |
| anneal16 (pair form, n=9, maximise near-failure) | 19 accepted states | 6–7 | — | 0; best score 0.01 |
| anneal16r (rainbow N = V8 ⊕ U(2,4), n=12) | 134 evaluated, 293 steps | 6 | — | 0; best score 0.075 |
Annealing objective = 10·maxsim/#groups + 3·nfail/#groups + (bad joins)/(joins); since nfail stayed 0 throughout,
the best scores (0.01, 0.075) are pure bad-join fractions. An SS failure needs maxsim = #groups (score ≥ 10);
the search never produced even a single failing group. **No Lemma SS failure, no WUC failure and no ICP failure was found;
there is no counterexample candidate.**

## 6. Evidence for the caps-class statements (counts)

M1 is a random single-element extension of V8 that is paving and copaving (so sparse paving), **certified
non-gammoid**, and SBO unless marked ctrl. M2 is SBO: a gammoid, laminar, partition, or a
relabelled certified non-gammoid V8 extension ("vam"). Faces are argmax faces of random 0/1/2 weights, type I, dim ≥ 2.
Points are random rational points in the relative interior, biased towards caps.
- **AV, top-dimensional (SAMPLING, LP):** 7,200 points with 4 misses, of which 2 were rechecked as artefacts (§3);
  dp_all: 450 + 450 points (sbo / ctrl). AV-some held at all of them. **AV-all fails** at 55 sbo and 46 ctrl points.
- **AV on faces (EXACT certificates, `dp_faces.py`):** 2,154 points on 718 type-I faces; 1,633 are certified by an
  exactly verified avoiding vertex. All 521 misses are small faces (dim ≤ 5, see `dpf_classify.py`). Every miss with
  one cap is the tiny case of Theorem SC (rank 2 on 4 free elements: 292 of the 345 recorded). The other 53 have 2–3
  caps.
- **SS-conn on faces (vertices EXACT, connectivity via float LP ⇒ SAMPLING):** 1,332 sbo points (all four M2 kinds)
  and 1,059 ctrl points: 0 misses. All 345 recorded AV misses also pass SS-conn with 200 objectives. Every point is
  therefore covered by a split vertex that is good by Cor. S2. The M(K₄) control fails SS-conn, as it must.
  Honest caveat: the non-SBO V8 extensions in the ctrl pool also pass. Their failure of SBO lies in minors that random
  faces seldom isolate, so this test does **not** show that SBO of M1 is what makes SS-conn true.
- **Theorem SC rule (`sc_rule.py`, EXACT):** 2,148 points, 0 failures; the 648 points where the extremal rule fails
  are all tiny-case faces, as the proof predicts. This includes 9 non-SBO M.
- **Prop S index formula:** 21,658 + 252 bad joins, exact agreement (§2).
- **Counterexample route:** §5, no candidate.

## 7. What is proved, and the precise open core

**PROVED here**
1. Prop S (index of a split join in the caps class equals [Z^β : ⟨φ(u)⟩]) and the duality lemma (§2).
2. Cor S1: every split vertex of a matroid base polytope is good. Cor S2: a bad split vertex in the caps class
   needs a type-II side with a disconnected exchange subgraph.
3. **Theorem SC:** for every matroid M (SBO or not, gammoid or not) and every base H, conv(B(M) ∖ {H}) has a WUC
   on every face, hence affine ICP in all degrees. In particular every pair (L_H, M) with M an arbitrary
   **non-gammoid** SBO matroid satisfies Gijswijt–Regts Question 1. This gives an infinite family, unbounded in size, in which the non-gammoid
   member is arbitrary. Its limitation: the partner L_H is the "one-cap" sparse
   paving matroid (laminar, so a gammoid), so this is a non-gammoid paired with a very thin gammoid, not two
   non-gammoids.
4. The reduction: Conjecture SS-conn (§3) for all type-I faces ⇒ WUC and ICP for every pair (sparse paving SBO M1,
   SBO M2), with no gammoid assumption on M2. With Cor. S1 and the type-II TU argument, only SS-conn remains.

**EXACT, no counterexample:** §5 and §6. Seeds: V8 and many certified non-gammoid SBO extensions, some neither
paving nor copaving. Example A is a gammoid pair (cotransversal, explicit |Z| = 2 presentation verified). B, D and the
other annealed examples have unknown gammoid status: no Ingleton violation found and no small T/Z presentation.

**Open core, stated precisely.** (i) Conjecture SS-conn: several caps, where a side-0 and a side-1 cap together cut
off every vertex of D^P, and a split vertex on a cap facet with a connected exchange graph must be shown to exist.
The tiny one-cap case shows that such vertices are sometimes the only good ones. The natural attack is to move along
the cap facet C_H = χ_H + R(Γ_H) inside the split polytope until Γ′ becomes connected. The obstruction is that
moving may enter another cap's facet, and the SBO hypothesis (no M(K₄)-configuration of circuit-hyperplanes,
general_REPORT Prop. 1.5) must forbid the cycle that blocks every such move. I could not complete this argument.
(ii) Pairs where neither matroid is sparse paving. There the intersection is not "a matroid polytope minus caps",
Prop S does not apply, and the bad-join structure is not understood.

**Why angles (a)–(c) stalled.**
- (a) Lemma CC cubes: the cubes repair the index only when the defect is generated by 4-cycles of a single exchange
  graph. In the caps class the defect is a disconnection between components of two different sides' exchange graphs
  (β counts cycles of the *block graph*), and no single cube spans it.
- (b) A cube-based WUC needs a lattice-generating family of unimodular cubes on every face. This already fails on the
  tiny faces (square pyramids), which need the simplex on the cap facet.
- (c) The TU flow lift: gammoids are exactly the matroids with a network-flow (TU) coordinate lift, and Ingleton
  violation rules out any linear, hence any TU, lift. Non-coordinate lifts lose the projection argument of TU-WUC.
  For non-gammoids the replacement must be intrinsic, and Prop S + Theorem SC is the intrinsic substitute in the caps
  class.
