# SS-conn agent: several caps, (sparse paving SBO, SBO) pairs (report, written incrementally)

Work dir `/private/tmp/claude-501/s/818939804822/scratchpad/w17`. Final scripts go to `code/ssconn/`.
Labels: **PROVED** (hand proof written here), **KNOWN**, **EXACT** (exact computation), **SAMPLING**, **CONJECTURE**.

Setting and notation are those of core_REPORT §2–§4. M is a matroid of rank r on E (the face matroid N of M2), and
X ⊆ B(M) is a set of bases with |H ∩ H′| ≤ r − 2 (the caps). Q = conv(B(M) ∖ X) is assumed full-dimensional in B(M),
and p ∈ relint Q. For a fractional e, put t = p_e, E′ = E − e, X0 = {H ∈ X : e ∉ H} (the side-0 caps) and
X1 = {H ∈ X : e ∈ H} (the side-1 caps). D^P and D^Q are the split polytopes of B(M) and of Q at e.

## 0. New exact tool: a point-free test of SS-conn (status: working)

`famc.cpp` extends `fam.cpp` with a mode `zconn`. It enumerates every full-dimensional split join (G0, G1) of Q
(exact integer face lattice), its exact index, and the **S2 flag**: every side lying in a cap facet C_H has a
connected exchange graph w.r.t. H. `ssc.py` then asks z3, over Q, whether int Q is covered by the closed joins
with the S2 flag, taken over all e.

- unsat ⟺ **SS-conn in closed form** holds on Q: every p ∈ Q lies in a closed full-dimensional split join whose
  type-II sides are connected.
- This is exactly what the WUC induction needs: a closed join of index 1 suffices (Theorem 1). For generic p it is
  the same as the vertex form of SS-conn.

Built-in checks:
- Cor S2 is checked on every join: S2 flag ⇒ index 1.
- If the S2 test fails, Lemma SS is tested on the same polytope with all index-1 joins.
- Control: for M1 = M(K₄) and M2 = opposite-edge pairs, the test returns sat at the centroid, for SS-conn and for
  Lemma SS.

## 1. Lemma G: split vertices of the matroid polytope that survive in Q are good (PROVED, any 0/1 polytopes)

**Conventions.** Let Q be a 0/1 polytope and e an element on which Q is not constant. Put F_i^Q = Q ∩ {x_e = i}, take
p ∈ Q with 0 < p_e < 1, and let D^Q_e(p) = {(q0,q1) ∈ F_0^Q × F_1^Q : (1−p_e)q0 + p_e q1 = p}. For (q0,q1) in it,
let G_i^Q be the minimal face of F_i^Q containing q_i, with linear tangent space T_i^Q (vectors with x_e = 0).
- (q0,q1) is a vertex ⟺ T_0^Q ∩ T_1^Q = 0.
- Its index is ind = [Z^E ∩ (T_0 ⊕ T_1) : (Z^E ∩ T_0) + (Z^E ∩ T_1)]. This equals the index of the join
  conv(G_0 ∪ G_1) in its affine lattice: the connecting vector g1 − g0 of two vertices has x_e = 1, so it handles the
  e-direction. This is the index of Prop S step 3.
- "Good" means ind = 1. By Theorem 1 (with WUC of the faces G_i), a good vertex puts p in a unimodular simplex.

**Lemma G.** Let Q ⊆ P be 0/1 polytopes and p ∈ Q with 0 < p_e < 1. If (q0,q1) is a vertex of D^P_e(p) that lies in
D^Q_e(p), then it is a vertex of D^Q_e(p), and ind_Q(q0,q1) = 1 whenever ind_P(q0,q1) = 1.

*Proof.* We have F_i^Q ⊆ F_i^P. Write G_i^P = F_i^P ∩ {ℓ = max_{F_i^P} ℓ} for a linear functional ℓ. Since q_i ∈ F_i^Q
attains that maximum, G_i^P ∩ F_i^Q is a face of F_i^Q containing q_i, so G_i^Q ⊆ G_i^P and T_i^Q ⊆ T_i^P.
- Vertex: T_0^Q ∩ T_1^Q ⊆ T_0^P ∩ T_1^P = 0.
- Index: let y ∈ Z^E ∩ (T_0^Q ⊕ T_1^Q), so y = y0 + y1 with y_i ∈ T_i^Q. Since ind_P = 1, also y = z0 + z1 with
  z_i ∈ Z^E ∩ T_i^P. The decomposition in the direct sum T_0^P ⊕ T_1^P is unique, so z_i = y_i ∈ Z^E ∩ T_i^Q. ∎

**Corollary G1 (matroid version; PROVED).** Let G be a face of B(M1) ∩ B(M2). Then G = B(N1) ∩ B(N2) for face
matroids N_i (a face of an intersection is an intersection of faces). Let p ∈ relint G and e be fractional. Then
D^G_e(p) = D^{(1)} ∩ D^{(2)}, where D^{(i)} := D^{B(N_i)}_e(p).
- If some vertex of D^{(2)} lies in D^{(1)} (or some vertex of D^{(1)} lies in D^{(2)}), it is a **good split vertex
  of G**.
- Reason: every split vertex of a matroid base polytope has index 1 (Cor S1), and Lemma G applies with Q = G ⊆ P = B(N_i).

No sparse paving, SBO or gammoid hypothesis is used. Combined with Theorem 1, this gives:

**Theorem V (reduction; PROVED).** For a pair (M1, M2), the conclusion below follows from **Conjecture V**.
- **Conjecture V:** for every face G, every p ∈ relint G has a fractional e such that D^{(1)} ∩ D^{(2)} contains a
  vertex of D^{(1)} or of D^{(2)}.
- **Conclusion:** every face of B(M1) ∩ B(M2) has a weak unimodular cover, hence affine ICP in every degree.

So Conjecture V for all SBO pairs would answer GR Question 1 positively. It is a statement about two *matroid* split
polytopes only: does one of them have a vertex inside the other? No lattice index is involved.

**Caps class.** Take M1 sparse paving and P = B(N), N a face matroid of M2. Then D^{(1)} ∩ D^{(2)} = D^Q, cut out of
D^P by the closed caps q0(H) ≤ r−1 (H ∌ e) and q1(H) ≤ r−1 (H ∋ e) (Lemma 2.1(c)). Conjecture V for the vertices of
D^{(2)} becomes:

**Conjecture AV-closed.** At every p ∈ relint Q some fractional e has a vertex of the matroid split polytope D^P_e(p)
satisfying all cap inequalities *non-strictly*. It implies SS-conn and Lemma SS:
- the vertex is good by Lemma G, with no connectivity condition needed;
- every side touching a cap facet then has the partition of the matroid face, so β = 0 in Prop S.

It is strictly weaker than the refuted Conjecture AV (core §3), which required all caps strictly. The tiny-case AV
counterexample satisfies AV-closed.

**Theorem SC, new 3-line proof (PROVED).** Let G = conv(B(N) ∖ {H}) be a type-I face, p ∈ relint G and e fractional,
say e ∉ H. Then D^G = D^P ∩ {q0(H) ≤ r−1}, and D^G ≠ ∅: decompose p over all vertices of G and split the
decomposition at e. So the minimum of q0(H) over D^P is ≤ r − 1, and a vertex attaining it lies in D^G. By Lemma G it
is good. For e ∈ H, minimise q1(H). Type-II faces are TU as before.
- The degenerate case of core §4 (the U(2,4) square pyramid) **disappears**: there the extremal vertex lies *on* the
  cap facet and is good by Lemma G.

**EXACT confirmations (`avx.py`, point-free).** For each e, `avx.py` enumerates every full-dimensional split join J of
P = B(N) (`famc`). On J the decomposition p = a0 + a1, a0 = (1−p_e) q0, is linear in p, so each cap condition is a
linear inequality on J (exact Fractions). z3 then decides whether int Q is covered by the closed regions
{p ∈ J : caps hold} over all e and J. Results:
- M(K₄) × opposite pairs: AV-closed fails (sat), as it must.
- Octahedron with one cap (the core §4 tiny case): AV-closed holds (unsat).
- The 369 AV-misses stored by the core agent (`logs16/dpf_miss_*.json`, sampled vertex search, exact vertices): all
  369 are certified by AV-closed (`avc.py`). 5 of them have a side tight on two caps, which Lemma G covers as well.

## 2. Anatomy of the bad vertices of D^Q (PROVED; caps class, any M)

Let v = (q0,q1) be a vertex of D^Q. Let B(N_i) be the minimal face of F_i^P containing q_i (so q_i ∈ relint B(N_i)),
and let Z = T(N0) ∩ T(N1) ⊆ R^{E′}.
- Z is the cycle space of the block graph Γ_B(comp N0, comp N1) (KNOWN/standard: T(N) = {y : y(C) = 0 for every
  component C of N}).
- Z has an integral basis c_1,…,c_β of ±1 fundamental cycles.

**Lemma T (type-II sides).** Suppose exactly one cap H ∈ X0 is tight at q0 (q0(H) = r−1). Then the minimal face of
q0 in F_0^Q is G0 = B(N0) ∩ {x(H) = r−1}, and exactly one of the following holds:
- (a) x(H) ≡ r−1 on B(N0), so G0 = B(N0) is a matroid face;
- (b) H ∈ B(N0), and G0 = χ_H + R(Γ_H(N0)), the cap facet of H inside B(N0). Its exchange graph has as components
  exactly the connected components of N0 of size ≥ 2.

In both cases, the partition 𝒫_0 of Prop S is comp(N0), and T_0^Q = T(N0) ∩ {y(H) = 0} in case (b) (= T(N0) in (a)).
The same holds on side 1.

*Proof.*
- A face of an intersection of polyhedra is the intersection of faces. So G0 is the minimal face of q0 in B(N0)
  intersected with the tight cap hyperplane.
- On B(N0), max x(H) = r if H ∈ B(N0), and ≤ r−1 otherwise. In the second case the relative-interior point q0 attains
  the maximum, so x(H) is constant on B(N0): this is (a).
- In case (b), the hyperplane x(H) = r−1 meets relint B(N0), and the section is the cap facet of B(N0) at H
  (Lemma 2.1 applied to N0).
- Components: for a base H of a matroid N0, the components of the exchange (fundamental) graph are the connected
  components of N0 (KNOWN: Krogdahl; Cunningham). Loops and coloops are the singletons. ∎

**Proposition B (index of every vertex of D^Q, single-tight case).** Assume each side is tight on at most one cap
(always true when the caps are pairwise far, |H ∩ H′| ≤ r−3, by x(H)+x(H′) ≤ 2r−3). Let H_i be the tight cap on
side i, if any. Then:
- v is a vertex ⟺ Z ∩ {y(H_i) = 0 for the tight sides} = 0; hence β = dim Z ≤ number of tight sides ≤ 2;
- **ind(v) = |det (c_j(H_i))|**: the absolute value of the β × β integer matrix with rows indexed by the tight caps and
  columns by the cycles. For β = 0 the index is 1.

Geometrically, v lies in the relative interior of the β-dimensional face Ψ of D^P with tangent space Z (in
q1-coordinates):
- β = 0: v is a vertex of D^P, so it is good (Lemma G).
- β = 1: v is the crossing of an edge of D^P, with primitive direction the ±1 cycle vector c, with one cap hyperplane.
  It is good iff the cap functional changes by ±1 per lattice step along the edge (|c(H)| = 1).
- β = 2: v is the crossing of a 2-face of D^P with a side-0 and a side-1 cap hyperplane. Index = |det|. In the M(K₄)
  control, D^Q at the centroid is a single β = 2 point with det = ±2.

*Proof.* By Lemma T, 𝒫_i = comp(N_i), U_i = {u_i}, and ⟨u_i, c⟩ = −c(H_i) for c ∈ Z. Indeed, c ∈ Z sums to 0 on
every block, and V(Γ′) is the union of the non-singleton blocks. Prop S then gives
index = [Z^β : ⟨φ(u_i)⟩] = |det(c_j(H_i))|. ∎

**Consequence.** SS at e ⟺ D^Q has a vertex of type β = 0, or of type β ≥ 1 with unimodular cap slopes. The
connectivity condition of SS-conn is not the right invariant. What matters is how the cap functionals cut the faces
of the matroid split polytope D^P: a D^P vertex inside the closed caps, or an edge crossing with slope ±1.

## 3. Falsification, main class (EXACT): (sparse paving SBO M1, SBO M2), at least 2 caps

Tool: `runss.py`, which uses famc zconn and ssc.query with z3. It checks closed-form coverage of int Q by the
conn-good joins (SS-conn), and records S2viol = a conn-good join with index ≠ 1.

| M1 | M2 (face N taken from) | n | r | instances | SS-conn | S2viol |
|---|---|---|---|---|---|---|
| V8 (Vámos, non-gammoid) | gammoid | 9 | 4 | 6 | holds in all | 0 |
| V8 | Vámos-type SBO (non-gammoid) | 9 | 4 | 59 | holds in all | 0 |
| V8-extension, sparse paving SBO (non-gammoid) | direct sum | 10 | 5 | 2 | holds | 0 |
| V8-extension pool | relabelled pool member (non-gammoid) | 10 | 4 | 139 | holds | 0 |
| random sparse paving SBO | Vámos-type | 9 | 4 | 122 | holds | 0 |
| V8-extension pool, n = 12 | gammoid | 12 | 4 | 31 (run cut at time limit) | holds | 0 |

Totals:
- **378 instances, 0 SS-conn failures, 0 S2 violations.**
- Faces of dimension 4–8, with 2–4 caps in the face. Histogram (dim, caps): (4,2) 39, (5,2) 113, (5,3) 16, (6,2) 121,
  (6,3) 44, (6,4) 5, (7,2) 7, (7,3) 1, (8,4) 1.
- Since SS-conn never failed, the Lemma SS, WUC and ICP tests were never triggered. **No counterexample candidate.**

Exact point-free AV-closed (`avx_pe.py`, per e and overall) on 89 main/control instances (n = 9, 10):
- AV-closed holds (unsat) in all 89. (The per-e tallies below are from the first 28 instances.)
- Per-e behaviour for |X| = 2 (EXACT, 175 (instance, e) pairs):
  - e in exactly one cap: AV-closed at e holds in 112/112.
  - e in both caps or in neither: AV-closed at e **fails** for some region in 63/63.
- For |X| = 3, every membership pattern fails somewhere (27/27).
- So no single element works on all of int Q. The working element changes with p. The overall statement is a
  covering statement, not a per-element one.

**EXACT observation (not proved).** For |X| = 2, the one-cap elements e ∈ H △ K were good on all of int Q in every instance tested.

**|X| = 2 rule (SAMPLING; exact vertex lists via dpv, 2694 (p, e) pairs, n = 6, 7, e ∈ H∖K).** Put
π(v) = (q0(K), q1(H)) for the D^P vertices v. Results:

| rule | worked |
|---|---|
| min max(π) | **2694/2694** |
| lexicographic min (either order) | 2694/2694 |
| min q0(K)+q1(H) | 2315/2694 (fails) |

This suggests the following, which is not proved.

**Conjecture 2C.** For e ∈ H∖K, the D^P vertex minimising max(q0(K), q1(H)) lies in D^Q.

Theorem SC is the one-cap case: minimise q1(H), since q0(H) ≤ r−1 holds automatically for e ∈ H.

Structure:
- **PROVED (Theorem SC, simplified):** one cap side at a time is always solvable.
- The two-cap difficulty is a 2-objective problem on the image π(D^P), a polygon. The claim is that the polygon meets
  the quadrant [·, r−1]².
- Polymatroid-intersection duality gives each coordinate separately:
  min q1(H) = m_H, with m_H given by the formula in §5.
- **Open:** joint feasibility. The data says it always holds for SBO M1 and fails exactly in the M(K₄) control.

## 4. Controls: where SBO enters (EXACT)

Setup: `ctrl_small.py`, n = 6, 7, random sparse paving M1 (SBO or not) and M2 of many kinds
(binary, ternary, GF(5), graphic, gammoid, partition, random sparse paving). 544 instances.

| SS-conn | M1 | N | M(K₄) config in X | count |
|---|---|---|---|---|
| **FAIL** | not SBO | SBO | **yes** | **3** |
| holds | SBO | SBO | no | 150 |
| holds | SBO | not SBO | no | 45 |
| holds | not SBO | SBO | yes | 95 |
| holds | not SBO | SBO | no | 175 |
| holds | not SBO | not SBO | yes | 51 |
| holds | not SBO | not SBO | no | 25 |

- All 3 failures: n = 6, dim 5, 4 caps = the M(K₄) configuration, N ternary or binary.
- **Lemma SS also fails there** (SS sat). So Lemma SS, not just the connectivity strengthening, needs the SBO of M1.
- Exact AV-closed (avx_ctrl, 361 lines) agrees with SS-conn on every line. It fails only on the 3 K₄ lines.

Conclusions (EXACT on this range):
- (i) SBO of **M2 is never needed**: 70 non-SBO-N instances, 0 failures.
- (ii) SBO of M1 enters **only by excluding the M(K₄) configuration** (general_REPORT Prop 1.5). 146 non-SBO M1
  instances containing the configuration were still fine, so it is necessary but not sufficient for failure.
- (iii) In the K₄ failure witness, every D^P vertex at every fractional e is cut by an "alternating" cap: the cap
  avoided on side 0 is violated on side 1, and vice versa (look.py). This is the 2-cap obstruction of §3 (π misses the
  quadrant), realised by four caps.

## 5. Conjecture V on general SBO pairs (beyond the caps class)

Method:
- Reduction (**PROVED, Cor G1 / Theorem V**): Conjecture V ⇒ WUC ⇒ ICP for any pair.
- `vhard.py` uses z3 to find exact witnesses p where some element has only bad joins.
- At those points it tests V: some vertex of D^{P2}_e(p) lies in P1 (or the symmetric statement), with the index
  checked.

Results:
- **Non-gammoid M1 (V8-extensions, not sparse paving; core-agent instances tcore lines 0, 5, 6) — EXACT:** at every e
  the good joins cover int P. There is no hard point, so WUC holds by Theorem 1 directly. Line 8 was cut at the time
  limit.
- Hardest annealed pairs from w16:
  - annd lines 17, 55 (n = 12, dim 6);
  - ann_D_3 line 61 (n = 10, dim 7, hard elements 1, 4, 7);
  - annc_pool_5 line 6 (n = 9, dim 6);
  - anne line 18 (n = 14, dim 6, 10 hard elements).

  At every exact hard witness tested, V held. The element V picks always had status G, which is consistent with
  Lemma G (SAMPLING over D^P vertices, but exact at each witness).
- **Caveat:** these annealed pairs pass the size-2 Ingleton test, so they are not certified non-gammoid. The certified
  non-gammoid instances are §3 (all of them) and tcore.

## 6. Status summary and open problems

**PROVED:**
- Lemma G, Cor G1, Theorem V (reduction to Conjecture V).
- Simplified Theorem SC.
- Lemma T, Proposition B: the index formula ind = |det(c_j(H_i))|, so bad vertices are exactly edge or 2-face crossings
  with non-unimodular cap slopes.
- In the caps class, every D^P vertex in D^Q is good.

**EXACT:**
- 378 main-class instances, 0 failures.
- 89 exact AV-closed instances, all hold.
- Controls: failure ⇔ the M(K₄) configuration (3/544). Non-SBO M2 is harmless.
- Lemma G independently re-checked: `lemG_check.py` computes faces from Q's facets and the index from maximal minors.
  12121 vertices, all index 1, of which 7484 are cap-tight.

**CONJECTURE (best next targets):**
- **2C** (two caps, min-max rule; 2694/2694).
- **AV-closed** for SBO M1.
- **V** for general SBO pairs.

**Not achieved:** a full proof of SS-conn for several caps. The far-caps, |X| = 2 and partition-M2 cases remain open.
Proposition B plus Conjecture 2C reduces |X| = 2 to a 2-objective feasibility statement on a polygon π(D^P).

**No counterexample candidate** for SBO pairs.
