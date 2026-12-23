# Conjecture P: report of the conjP agent

**Status: Conjecture P is proved, for every m, by hand.** The proof is in §1–§4 and is short. I checked every step by hand. I also checked the two key lemmas, and the full theorem, by exact computation (z3 over the rationals and Python Fractions; §5). No counterexample exists, so step 2 of the task (looking for a counterexample, then testing SBO and ICP directly) was not needed. The targeted searches are reported in §5 anyway.

**Consequence (Corollary 5).**
- Let M₁ be a sparse paving SBO matroid of rank m on {a₁,b₁,…,a_m,b_m}, and let M₂ be the partition into the pairs {a_i,b_i}.
- Then every face of B(M₁) ∩ B(M₂) has a weak unimodular cover.
- Hence it has the affine Integer Carathéodory Property in every degree, **in every rank m**.
- The proof uses only pyramids. It needs no coordinate split and no enumeration.

Notation follows `subagents/ssproof_REPORT.md` §2–3:
- C_m = {0,1}^m, X is a code of minimum distance ≥ 2, V = C_m∖X, and Q = conv V = C_m ∩ ⋂_{x∈X}{σ_x ≥ 1}, where σ_x(y) = ‖y−x‖₁ on the cube (Thm 5).
- For p ∈ int Q and x ∈ X:
  - q^x_k := |p_k − x_k|;
  - s_x := σ_x(p) − 1 = Σ_k q^x_k − 1 > 0 is the *slack* of x at p;
  - x̄ is the antipode of x.

---------------------------------------------------------------------------------------------------

## 0. The explicit form of (PY), re-derived

Fix v ∈ V, put δ_k = |p_k − v_k| ∈ (0,1) and M_v = max_k δ_k. For x ∈ X put D = v△x, d = |D|, and λ_x(v) = (δ(D) − δ(D^c))/(d−1) for d ≥ 2.

Parametrise the ray from v through p as y(s) = v + s(p−v), s ≥ 0.

- **Cube facets.** Each coordinate moves away from v_k at rate δ_k. So the facet {y_k = 1−v_k} is reached at s = 1/δ_k, and the facets through v are never reached.
- **Corner facets.** For k ∈ D the term s_k(x)(y_k−x_k) equals 1 − sδ_k; for k ∉ D it equals sδ_k. Hence σ_x(y(s)) = d − s(d−1)λ_x(v), and σ_x = 1 is reached at s = 1/λ_x(v) when λ_x(v) > 0.
  - If d = 1, then v lies on Δ(x) and σ_x increases along the ray, so Δ(x) is never reached.
- **Lattice distances.**
  - The cube facets not through v are at lattice distance 1 from v.
  - The corner facet Δ(x) has the primitive normal s(x). So it is at lattice distance σ_x(v) − 1 = d − 1 from v.
  - The "far" facets are therefore exactly the corner facets with d ≥ 3.

**Definition.** x *captures* v (at p) if d = |v△x| ≥ 3 and λ_x(v) > M_v.

**Lemma 1.**

(a) For d ≥ 2:

  λ_x(v) > M_v  ⟺  (d−1)·q^x_k > s_x for every k ∈ D.

This is linear in p, and it is what the scripts use.

(b) Suppose no x ∈ X captures v. Then the ray from v through p leaves Q at a point y* of a facet Φ at lattice distance 1 from v. If G is the minimal face of Q containing y*, then p ∈ relint conv({v} ∪ G), and ({v}, G) is a saturated join in the sense of Theorem 12.

(c) Conversely, if some x captures v, the ray leaves through the far facet Δ(x) and through no facet at distance 1. So "(PY) at p" (ssproof §3) ⟺ "some v ∈ V is not captured at p". This confirms the report's explicit form.

One remark on that form: an exit through a corner facet with d = 2 is also an exit at distance 1. The report's form "λ_x ≤ M for all x with d ≥ 3" is nevertheless correct, because by (c) at most one facet is crossed first.

*Proof.*

(a)
1. On D, q^x_k = 1 − δ_k; off D, q^x_k = δ_k. So s_x = d − δ(D) + δ(D^c) − 1.
2. Hence (d−1)(1−δ_k) > s_x ⟺ δ(D) − δ(D^c) > (d−1)δ_k. So the right-hand side of (a) says λ_x > max_{k∈D} δ_k.
3. The direction "⇒" is clear.
4. For "⇐", suppose λ_x > max_D δ and δ_{k′} ≥ λ_x for some k′ ∉ D. Then δ(D) > (d−1)λ_x + δ(D^c) ≥ (d−1)λ_x + δ_{k′} ≥ dλ_x > δ(D), a contradiction.

(b)
1. The exit parameter is s* = min(1/M_v, min{1/λ_x : d ≥ 2, λ_x > 0}). It is > 1 because p is interior.
2. If no x captures v, then 1/λ_x ≥ 1/M_v for every x with d ≥ 3. So s* is attained by a cube facet or by a corner facet with d = 2, and both are at lattice distance 1.
3. Let ℓ be the primitive integral functional of that facet Φ, so ℓ ≡ c on Φ and ℓ(v) = c ± 1.
4. G ⊆ Φ and y* ∈ relint G. Since v ∉ aff Φ, we get p ∈ (v, y*) ⊆ relint conv(v ∪ G).
5. **Saturation.** Let z be integral in T(G) ⊕ R(b−v), with b ∈ G, and write z = t + c′(b−v). Then ℓ(z) = ±c′ is an integer. So t = z − c′(b−v) is integral and lies in T(G), i.e. t ∈ L(G).

(c) The exit point is unique. If x captures v, then by (a) and the exit formula Δ(x) is hit strictly first. ∎

**Pyramid step of the WUC induction (self-contained).**
1. Let σ ⊆ G be a saturated simplex containing y*, which exists by induction on dimension since G is a proper face.
2. Then S = conv({v} ∪ σ) is a simplex containing p.
3. It is saturated: any integral z ∈ span(S − v) is z = t + c′(b′−v) with b′ ∈ σ. Then ℓ(z) = ±c′ ∈ Z, so t is integral in span(σ − b′), i.e. t ∈ Λ(σ).

This is Theorem 12 specialised to G₀ = {v}.

---------------------------------------------------------------------------------------------------

## 1. Lemma A (antipodal lemma)

**Lemma A.** Let X be any code of minimum distance ≥ 2, and let p ∈ int Q. Suppose v, v̄ ∈ V, x ∈ X captures v and x′ ∈ X captures v̄. Then x = x′.

*Proof.*

1. **Setup.** Work in v-centred terms: δ = δ^v, so δ^{v̄} = 1 − δ. Put α = max δ = M_v and β = min δ, so M_{v̄} = 1 − β.
2. Let D = v△x and D′ = v̄△x′. Partition [m] into A = D∖D′, B = D′∖D, C = D∩D′ and R = the rest, with sizes a, b, c, r.
3. **The two captures.**
   - δ(D) − δ(D^c) > (|D|−1)α;
   - (1−δ)(D′) − (1−δ)(D′^c) > (|D′|−1)(1−β).
4. **Add them.** The coefficient of δ_k on the left is +2 on A, −2 on B, and 0 on C ∪ R. So the left side is
   2δ(A) − 2δ(B) + 2|D′| − m ≤ 2aα − 2bβ + 2(b+c) − m.
5. Subtracting the right side, the captures force f(α,β) > 0, where
   f(α,β) = α(a−c+1) + β(c−b−1) + 1 − a − r.
6. f is affine. On the triangle 0 ≤ β ≤ α ≤ 1 its maximum is at a vertex:
   - f(0,0) = 1−a−r;
   - f(1,0) = 2−c−r;
   - f(1,1) = 1−b−r.
7. **Bounding the vertex values.**
   - x ≠ v̄, since v̄ ∈ V. So D ≠ [m], i.e. D^c = B∪R ≠ ∅, and b+r ≥ 1.
   - Likewise x′ ≠ v gives D′^c = A∪R ≠ ∅, so a+r ≥ 1.
   - x = v ⊕ 1_D and x′ = v ⊕ 1_{D′^c}, so x△x′ = D △ D′^c = C ∪ R.
8. **Conclusion.** If x ≠ x′, the code property gives c+r ≥ 2. Then all three vertex values are ≤ 0, so f ≤ 0 on the triangle, a contradiction. ∎

*Check.* `lemmaA.py` tests every (a,b,c,r) for m ≤ 12 with z3. The only satisfiable configurations have c+r = 1, i.e. d(x,x′) = 1, which a code excludes. This matches the proof: the vertex (1,0) is the only one that can be positive.

---------------------------------------------------------------------------------------------------

## 2. Lemma B (two-corner lemma)

**Lemma B.** Let x₀ ≠ x₁ be in X with s_{x₁} ≥ s_{x₀} at p ∈ int Q. Let w ∈ C_m with t = d(w,x₀) ∈ {1,2}. Then x₁ does not capture both w and w̄.

*Proof.*

1. **Normalise.** Flip coordinates (a cube symmetry, which preserves Q's type and every notion above) so that x₀ = 0. Write q = p = q^{x₀} and q′ = q^{x₁}. Let Y = supp x₁ (so |Y| ≥ 2) and T = supp w (so |T| = t).
2. **Slack comparison.** s₁ − s₀ = Σ_{k∈Y}(1 − 2q_k) = |Y| − 2q(Y). Since q′(Y) = |Y| − q(Y), the hypothesis s₁ ≥ s₀ says
   q′(Y) ≥ |Y|/2.   (1)
3. **The capture inequalities.** D := w△x₁ = T△Y, and w̄△x₁ = D^c. Suppose both are captured. By Lemma 1(a):
   - (|D|−1) q′_k > s₁ for k ∈ D;
   - (|D^c|−1) q′_k > s₁ for k ∈ D^c;
   - |D|, |D^c| ≥ 3.
4. **An upper bound on s₁.** Summing the inequalities over D and over D^c gives
   s₁ + 1 = Σ q′ > s₁(2 + 1/(|D|−1) + 1/(|D^c|−1)),
   hence
   s₁ < 1.   (2)
5. **Partition.** Let A = T∩Y, B = Y∖T, C = T∖Y and R = [m]∖(T∪Y). Then D = B∪C and D^c = A∪R. Off Y we have q′ = q, so by (1)
   s₁ + 1 = q′(Y) + q(C) + q(R) ≥ |Y|/2 + q(R).   (3)
6. **Case |A| ≤ 1.**
   1. |D^c| = |A| + |R| ≥ 3 forces R ≠ ∅.
   2. For k ∈ R, q_k > s₁/(|A|+|R|−1) ≥ s₁/|R|. So q(R) > s₁.
   3. Then (3) gives 1 > |Y|/2 ≥ 1, a contradiction.
7. **Case |A| ≥ 2.** This is possible only if t = 2 and T ⊆ Y. Then D = B, and |D| ≥ 3 gives |Y| ≥ 5. Now (3) gives s₁ ≥ 3/2, contradicting (2). ∎

*Remark.* The same argument proves Lemma B for any t, provided |T∩Y| ≤ 1 or |Y| ≥ 4. `claimB.py` (t = 1, m ≤ 16) and `claimBt.py` (t = 2 for m ≤ 14, t = 3 for m ≤ 10) find every non-trivial case unsat in z3.

---------------------------------------------------------------------------------------------------

## 3. The theorem

**Theorem P.** Let X ⊆ {0,1}^m be a code of minimum distance ≥ 2 satisfying (N), and let Q = conv({0,1}^m∖X). Then **(PY) holds at every p ∈ int Q**.

Explicitly:
1. Let x₀ ∈ X have minimal slack s_{x₀}(p).
2. Choose w as follows:
   - w = x₀⊕e_j for some j with x̄₀⊕e_j ∉ X, if such a j exists;
   - otherwise w = x₀⊕e_i⊕e_j ∉ X.
3. Then w or w̄ is a vertex v ∈ V that no corner captures. The ray from v through p leaves Q through a facet at lattice distance 1 from v.

*Proof.*

1. **Trivial cases.**
   - If X = ∅, Q is the cube.
   - If m ≤ 2, no vertex is at distance ≥ 3 from a corner.
   - So assume X ≠ ∅ and m ≥ 3.
2. **Existence of w with w, w̄ ∈ V and d(w,x₀) ∈ {1,2}.** Put z = x̄₀.
   - If z⊕e_j ∉ X for some j, then w = x₀⊕e_j works. It is adjacent to x₀ ∈ X, so it is not in X, and w̄ = z⊕e_j ∉ X.
   - Otherwise N(z) ⊆ X. Apply (N) to the 3-face through x₀ on coordinates {1,2,3}. Its parity class {x₀, x₀⊕e₁⊕e₂, x₀⊕e₁⊕e₃, x₀⊕e₂⊕e₃} is not contained in X. So some w = x₀⊕e_i⊕e_j ∉ X. Its antipode z⊕e_i⊕e_j is adjacent to z⊕e_i ∈ X, so it is not in X.
3. **One of w, w̄ is not captured.** Suppose both are captured.
   1. By Lemma A they are captured by the same x₁.
   2. x₁ ≠ x₀, because x₀ cannot capture w (d(w,x₀) ≤ 2 < 3).
   3. Minimality of x₀ gives s_{x₁} ≥ s_{x₀}.
   4. This contradicts Lemma B.
4. Lemma 1(b) finishes the proof. ∎

**What (N) is used for.** It is used only to find w in step 2. Lemmas A and B hold for every code of distance ≥ 2.

**Corollary 4 (all faces).** Every face of an (N)-polytope Q ∈ 𝒦 has the closed form of (PY) of Lemma 1(b) at every relative-interior point. Hence every face has a WUC.

*Proof.*
1. By Thm 5, a face is either K-type or S-type.
   - **K-type faces with ≥ 3 free coordinates S.** These are 𝒦-polytopes in the unimodular chart Z^S, with code X∩K. Condition (N) is inherited, because 3-faces of K are 3-faces of the cube. Apply Theorem P.
   - **K-type faces of dimension ≤ 2.** These are 0/1 points, segments, unimodular triangles and squares. For each, every vertex is at lattice distance 1 from every facet not containing it.
   - **S-type faces Δ(x,I).** These are unimodular simplices.
2. Induct on dimension with the pyramid step of §0. ∎

**Corollary 5 (main consequence).** Let M₁ be sparse paving and SBO of rank m on {a₁,b₁,…,a_m,b_m}, and M₂ the partition matroid into pairs. Then every face of B(M₁) ∩ B(M₂) has a WUC, and so the affine ICP in every degree (Lemma 0 of split_saturation.md).

*Proof.*
1. SBO ⇒ (N) is ssproof Prop. 7(a). I re-read it.
2. That proof needs M(K₄) not to be SBO. I checked this with a strict two-sided brute force (`mk4.py`): 12 of the 256 ordered pairs of bases fail.
3. Then apply Corollary 4 in the unimodular transversal chart (ssproof §2). ∎

This extends ssproof Corollary 11 from m ≤ 5 to all m.

---------------------------------------------------------------------------------------------------

## 4. Remarks

1. **Why the old rule failed.** The rule v = round(p)⊕e_{k*} chooses the apex near p. The proof instead chooses an antipodal pair hinged at the *closest corner* x₀. Lemma A is the key fact: the two members of an antipodal pair can only be captured jointly by one corner. Lemma B shows that corner would have to be closer to p than x₀.
2. **Without (N).** Top-level (PY) can fail only if *every* minimal-slack corner x₀ has N(x̄₀) ⊆ X and its whole distance-2 sphere in X.
   - Computed: for m ≤ 5 the only top-level failure among all 288 + 21 + 6 code orbits is the parity class with m odd (m = 3, 5), as in ssproof. Odd m is where V has no antipodal pair.
   - Restricting the z3 query to antipodal pairs (`antip.py`) gives the same answer for every orbit with m ≤ 5.
   - **Conjecture P′ (labelled, not proved):** top-level (PY) holds for every distance-2 code except a full parity class with m odd.
   - Evidence for P′: m ≤ 5 exhaustive. Also 30 codes at m = 5 and 3 at m = 7 that are a parity class minus a few points (at most 8 at m = 5, at most 5 at m = 7), and 40 random dense subsets of the parity class at m = 6. All pass (`nonN.py`). Faces of non-(N) codes can still fail (the tetrahedron).
3. **Beyond 𝒦.** The proof uses the special cube-minus-corners geometry and the slack function. It does not transfer to 𝒞 as it stands: (PY) fails in Example D (ssproof §1). Conjectures J and SS for general 𝒞 remain open.

---------------------------------------------------------------------------------------------------

## 5. Computations (all exact)

Scripts are in `/Users/cassidy/Documents/Maths/sbo-icp-session/code/conjP/`; the working copy is `/private/tmp/claude-501/s/818939804822/scratchpad/w7/`.

**Library.** `pycore.py` provides:
- the capture test, in exact Fractions;
- a z3 query "∃ p ∈ int Q with every v ∈ V captured", which is (PY) failing on an open set (the strict form suffices by Lemma 1(c) and openness);
- (N) and the code test.

`cross5.py` re-runs all m ≤ 5 orbits with this encoding. It reproduces ssproof exactly: every (N) orbit passes; the m = 3 and m = 5 parity classes fail. Every sat witness is re-checked in Fractions.

**Checks of the proof.**

| Script | What it checks | Result |
|---|---|---|
| `lemmaA.py` | Lemma A, every (a,b,c,r), m ≤ 12 | only d(x,x′) = 1 configurations are sat |
| `claimB.py`, `claimBt.py` | Lemma B, all \|Y\| and positions; t = 1 (m ≤ 16), t = 2 (m ≤ 14), t = 3 (m ≤ 10) | all non-trivial cases unsat |
| `verify_rule.py orbits` | every (N) orbit, m = 3, 4, 5; every x₀; every candidate w | 32 + 330 + 9,490 queries "s_{x₀} minimal and both w, w̄ captured", all unsat |
| `verify_rule.py z3` (m = 6, 7) | random (N)-codes (25 at m = 6, 10 at m = 7) | 909 + 693 queries, all unsat; 5,000 + 2,000 random exact points |
| `verify_rule.py pts` (m = 8, 10) | 30 random (N)-codes at m = 8, 20 at m = 10 | 9,000 + 4,000 random exact points |

At every sampled point the rule's apex was re-checked independently: the exit parameter was computed over the full H-description, and the first facet hit is at lattice distance 1.

**Independent full (PY) queries.** These do not use the proof; all are z3 unsat, i.e. (PY) holds.

| Codes | Count | Result |
|---|---|---|
| m = 6, random maximal (N)-codes | 60 | unsat |
| m = 6, weight-biased maximal (N)-codes | 60 | unsat |
| m = 7, random maximal (N)-codes (\|X\| = 27–31) | 20 | unsat |
| Hamming [7,4] code (m = 7, perfect, so X ∪ N(X) is the whole cube) | 1 | unsat |
| m = 7, {wt ≡ 0 mod 4} and {wt ≡ 2 mod 4} | 2 | unsat |
| m = 8, extended Hamming [8,4,4] | 1 | unsat |
| m = 8, {wt ≡ 0 mod 4} (\|X\| = 72) | 1 | unsat (318 s) |
| m = 8, {wt ≡ 1 mod 4} (\|X\| = 64) | 1 | not completed: stopped after about 8 min, no answer |

All the codes in this table satisfy (N). The weight-class codes {wt ≡ r mod 4} are dense, roughly 1/4 of the cube.

**Adversarial search.** `climb.py` maximises the capture margin F_X(p) over p, by alternating assignment and HiGHS LP, while annealing over (N)-codes; positives would be re-checked in z3.
- It correctly finds the m = 5 parity-class failure (F = 1/2).
- Over m = 6 (two runs) and m = 7 (one run), the best value reached was F = 0. That value occurs at the cube centre, where distance-(m−1) corners tie, and it was never positive.
- I stopped these runs once the proof was complete.

**Not run.**
- No (PY) failure was found, so the SBO test and the direct ICP test of task step 2 never had a candidate to test.
- The general saturated-join fallback was not needed.

---------------------------------------------------------------------------------------------------

## 6. Status summary

- **Proved:**
  - Lemma A (any distance-2 code);
  - Lemma B;
  - Theorem P, i.e. Conjecture P: (N) ⇒ (PY) for all m;
  - Corollary 4: WUC for all faces of (N)-polytopes in 𝒦;
  - Corollary 5: WUC and ICP for (sparse paving SBO, partition into pairs) in every rank.
  - (N) ⇔ IDP in 𝒦 for all m. This was ssproof's labelled conjecture "N⇔IDP". IDP ⇒ (N) is ssproof Prop. 7(b); (N) ⇒ IDP follows from Corollary 4, since WUC ⇒ ICP ⇒ IDP.
  - The explicit form of (PY) from ssproof §3 is re-derived and correct.
- **Conjectures, labelled:**
  - **P′** (§4.2);
  - **J** and **Lemma SS** for general 𝒞 remain open.
