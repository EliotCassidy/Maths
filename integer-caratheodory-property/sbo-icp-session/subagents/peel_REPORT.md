# Peel agent: Conjecture Peel is false; what replaces it

Scripts, instances and logs: `code/peel/` (README there). Labels: **PROVED** (hand proof here), **COMPUTER-ASSISTED PROOF**, **EXACT** (exact arithmetic, stated range),
**SAMPLING**, **CONJECTURE**. Definitions of p, m, f, eligible, d_F, Rules 1, 2, 1′, WUC: ag23_REPORT §2. Slack functions h: x_e, 1 − x(K), ρ − x(F).

## 0. Summary
1. **Conjecture Peel is false (EXACT)**: SBO pair, n = 15, r = 7, both sides non-gammoids. It also fails for a pair of gammoids, where WUC is known (TU argument, see §7),
   and for a connected pair. So it is the wrong statement. **ICP and WUC are not in danger**: p lies in an explicit saturated simplex.
2. **Weakest correct version (PROVED)**: "Rule k*" (k bases, k arbitrary) at every p is *equivalent* to WUC at every p. With k ≤ 2 (**Rule 2***) it still implies WUC; no failure of k ≤ 2 was found.
3. A side question of the Maths-repo draft `rank_four.md` (one removable base always exists for connected pairs, n ≥ 8) has answer **no** (EXACT, n = 9, r = 4, p = (4,3,…,3)/7).
4. **PROVED**: at most one critical non-tight flat ⇒ Rule 1 applies, for any two matroids. Two critical flats: a rank-3 special case only.
5. No general proof of Rule 2* for SBO pairs. Open.

## 1. The refutation
**Mechanism (PROVED).** For a common base v in the minimal face let λ*(v) = min_{h(v)>0} h(p)/h(v). Rule 1′ at v ⇔ the minimum is attained by some h with h(v) = 1.
Let p = (p₁,p₂) in a direct sum of pairs. Suppose (i) p₁ has no Rule 1′ base, and max λ* = A₁; (ii) every Rule 1′ amount of p₂ is > A₁; (iii) m(p₂) < m(p₁), and for every f attaining m(p₂) no two
eligible bases u₂, v₂ and λ ∈ [0,m] satisfy λh(u₂) + (m−λ)h(v₂) ≤ h(p₂) for all h. Then neither Rule 1′ nor Rule 2 applies at p.
*Proof.* Inequalities of the sum are sums g₁+g₂. If g(v) = 1, one part has value 1 at v and the other 0; applying the condition of Rule 1′ to the part with value 1 shows the other part vanishes at p, so g may be taken in one
component. Rule 1′ for (v₁,v₂) with g in component i is then Rule 1′ for v_i at p_i, with amount λ ≤ λ*(v_j) for the other j. i = 1 contradicts (i); i = 2 contradicts λ ≤ A₁ and (ii). Rule 2 in the sum has the
bit f in component 2 by (iii), and its u, v project to a forbidden pair there. ∎

**Instance.** Matroids of rank 3 and 4 below; p = w/252, w = (108⁷, 7·(19,19,19,20,16,20,15,16)).
- *P7 pair*, 7 points, p₁ = (3/7)⁷. M1 has lines 012 034 135 236 456; M2 has lines 013 245 236 146 056 (30 bases each, 26 common). No Rule 1′ base; A₁ = 5/14; m = 3/7.
- *T8 pair*, n = 8, r = 4 (52 and 50 bases, 39 common; masks in `refute.py`), p₂ = (19,19,19,20,16,20,15,16)/36. Rule 1′ amounts are 13/36, 5/12, 4/9, all > 5/14. m = 5/12, attained only by x₆; 23 eligible bases, no pair has a window.
- *Gammoid version*: the same with P7 replaced by M1 lines 012 034 135, M2 lines 245 236 146 056 (28 common bases; same A₁, m).

**What was checked (EXACT, `refute.py`; it uses every subset instead of flats and shares no code with the search programs).** All matroids: base exchange and strict SBO true. The sum was also tested directly, not only through the lemma:
1014 common bases, no Rule 1′ base, m = 5/12 attained by one coordinate, 598 eligible bases, no pair with a window. Gammoid version: 1092 common bases, no Rule 1′ base; there the window test was run on the T8 component only, and the lemma does the rest.
In both, p is a positive integral combination (at k = 252) of 13 common bases spanning a saturated simplex. Control: with U(3,7) for P7 the program finds 35 Rule 1′ bases.

**The P7 matroids are non-gammoids (PROVED, using standard facts).** A rank-3 gammoid is a restriction of a strict gammoid N of rank 3, and Mason's α is ≥ 0 on every set of N. Let S be the 7 points together with the N-closures of the five lines, with t further classes.
Each further class is on one of the five lines, so α(S) ≤ (7+t) − 3 − (5+t) = −1. Contradiction. (The gammoid version was checked with Mason's criterion, `gam.py`.)

**Not only direct sums (EXACT, one program each).**
- *No common separator* (`glue.py`): swapping one or two elements between the P7 part and a second 8-element pair on side 2. For links (3,10),(6,12) and k = 504: 437 common bases, p in the relative interior, no Rule 1′ base, no window for the unique bit (278 eligible bases).
- *Both matroids connected* (`free_product.py`): the free products of the P7 and T8 matroids (2877 and 2817 bases; all pairs of bases tested, base exchange and strict SBO true). p lies on the facet x(E₁) = 3, where the face is the direct sum. No Rule 1′ base; 598 eligible; no window.
- No failure at a *relative interior* point of a *connected* pair was found (annealing, n ≤ 11, SAMPLING).

## 2. The correct version
**Rule k\*.** p non-vertex in Q. Common bases v₁,…,v_k in the minimal face of p, λ_i > 0, Σλ_i < 1, p = Σλ_i v_i + (1−Σλ_i)p′ with p′ ∈ Q, such that the matrix G = (g(v_j)), with g over all system inequalities vanishing at p′,
has rank k and its k×k minors have gcd 1. (Enough: k such inequalities with determinant ±1.) Rule 1′ is k = 1; Rule 2 is a case of k = 2. "All system inequalities" means x_e and all flats of both matroids, connected or not.

**Lemma K (PROVED).** If at every non-vertex p of Q some Rule k* applies (k may depend on p), every p ∈ Q lies in a saturated simplex of common bases, so WUC and affine ICP in every degree hold.
*Proof.* Induct on the dimension of the minimal face Φ of p. Some g vanishing at p′ has g(v_j) > 0 for some j, so g(p) > 0 and p′ is in a proper face Φ′ of Φ, on which all rows g of G vanish. By induction p′ is in a saturated simplex σ of bases in Φ′.
Let z be an integral vector (k,w) in the span of σ ∪ {v_j}: z = Σc_j v_j + y, y ∈ span σ. The homogenized g is integral at z and 0 at y, so Gc is integral, so c is integral because G has trivial Smith form. Then y is integral, hence an integral combination of σ.
With z = 0 the same computation gives independence. ∎

**Theorem H (PROVED).** Conversely, if p lies in the relative interior of a saturated simplex {v₀,…,v_d} of common bases, d ≥ 1, then Rule d* applies with p′ = v₀. So *"some Rule k* applies at every p" ⇔ every p lies in a saturated simplex*.
*Proof.* Rank and gcd 1 mean: c ∈ R^d and Gc integral imply c integral. Let z = Σc_j(v_j − v₀). For g tight at v₀, the homogeneous form satisfies g(z) = Σc_j g(v_j) ∈ Z. If e ∉ v₀, x_e is tight, so z_e ∈ Z. Write v₀ = {e₁,…,e_r}, F_i = cl₁(e₁,…,e_i): all F_i are tight at v₀, so
z(F_i) ∈ Z, and z(F_i) − z(F_{i−1}) is z_{e_i} plus coordinates outside v₀. So z is integral, of degree 0, in the span of the simplex; saturation gives c integral. ∎

So unrestricted k is a reformulation, not progress. The useful question is a bound on k. Let κ(p) be the least k.
**Conjecture Peel 2\*.** For SBO pairs κ(p) ≤ 2 at every non-vertex p.

## 3. Attacks on Rule 2*
- *At the refuting points* of §1 with the second 8-element pair (k = 504; no link, one link, two links): Rule 2* applies (EXACT; explicit bases, weights, inequalities in `out/glue.txt`).
- *Nine 7-element pairs* (all pairs of rank-3 line systems, up to isomorphism, of the P7 kind: no common base meets every line): z3 over Q, all relatively interior p: Rule 1′ alone fails for each; {1′,2} suffices and {1′,2*} suffices (COMPUTER-ASSISTED PROOF, one program, `out/cegar7.txt`).
- *Direct sums of up to 6 blocked components* (`grid.cpp`): for given integral points it decides Rules 1′ and 2* for the sum completely, since weights with determinant ±1 are integral. Components: P7 points without Rule 1′, 8- and 10-element points with large Rule 1′ amounts, 9- and 10-element points without Rule 1′.
  Four libraries of 24–26 points: 652 pairs of components without a Rule 1′ base, all with Rule 2* (at least 32 good weight pairs), and the greedy extensions tried (3 to 6 components) all had more choices than the worst pair of the same library. EXACT per point, SAMPLING over points. Control: M(K₄) × pairs has none.
- *Annealing with the number of Rule 2\* choices as objective*, n = 7, 9, r = 3, 4: no failure (SAMPLING; short runs, few steps).
- *1267 SBO pairs without a common separator* (strict SBO re-tested for all; in 1254 both matroids are connected), produced by the annealers (7 ≤ n ≤ 10, most at (8,4), (9,4), (10,5), i.e. selected to be hard): `peel.cpp` of the AG agent proves WUC for 1265 on all faces, using only Rules 1, 1′, 2 (Rule 3 never). Two (10,5) pairs hit the node cap of 3·10⁶ and stay undecided (a rerun with a larger cap was stopped after 12 minutes without result). EXACT, one program.
- Whether κ is bounded at all for SBO pairs is **open**. I could not produce κ ≥ 3.

## 4. No single removable base (answers a question in rank_four.md)
**EXACT (`single9.py`, code of `refute.py`).** n = 9, r = 4, M1 with 86 and M2 with 100 bases, both strictly SBO and connected (both strict gammoids), 67 common bases, p = (4,3,3,3,3,3,3,3,3)/7 strictly inside every inequality.
No common base satisfies Rule 1′ (max λ* = 5/14, m = 3/7). Rule 2 applies (422 pairs for the first bit), and p lies in a saturated simplex. The annealer found many more such points for n = 9, 10, some with a side that is neither a strict gammoid nor transversal.

## 5. Partial proofs
**Theorem C1 (PROVED, any two matroids, any rank).** Fix f attaining m. If at most one flat F with p(F) < ρ(F) has d_F > 0, Rule 1 applies.
*Proof.* Write p = Σμ_v v over common bases in the minimal face; f(v) ∈ {0,1}. Let E = {v : f(v) = 1}, so Σ_E μ_v = m. For **every** flat, Σ_E μ_v h_F(v) = p(F) − Σ_{v∉E} μ_v h_F(v) ≥ p(F) − (1−m)ρ = d_F. (∗)
So some v ∈ E has m·h_F(v) ≥ d_F. Flats with d ≤ 0 ask nothing, and tight flats have h_F(v) = ρ on the minimal face. ∎
By (∗) the *average* of E always meets all demands; the whole difficulty is to replace it by one or two bases.

**Proposition C2 (PROVED).** Let exactly two non-tight flats F, G be critical and π = (h_F,h_G). Rule 1 or Rule 2 applies unless a Pareto edge [π(u),π(v)] of conv π(E) has both coordinate differences ≥ 2.
*Proof.* By (∗) conv π(E) contains a point ≥ (d_F,d_G)/m; a Pareto-maximal such point is a vertex (Rule 1) or on an edge of negative slope between consecutive points of π(E). If neither end works, the weights meeting both demands form an interval with F tight at one end and G tight at the other; use the end where the difference is 1. ∎
*For SBO pairs* in the bad case: for any exchange bijections φ₁, φ₂ between u∖v and v∖u, swapping a union of cycles gives bases of E again, whose images stay on the edge; as π(u), π(v) are consecutive, exactly one cycle moves π.

**Proposition C3 (PROVED, any two matroids).** Rank 3, no tight proper flat, f = x_e, exactly two critical flats, F a line of M1 and G a line of M2. Then Rule 1 or 2 applies.
*Proof.* Otherwise π takes the values (0,2) at u = {e,a,b}, (2,0) at v = {e,c,d}, and no eligible base meets both F and G. So e ∉ F ∪ G. In N_i = M_i/e (rank 2), each of the pairs ac, ad, bc, bd is parallel in N₁ or N₂, while a∦b, c∦d; so, up to names, a∥c, b∥d in N₁ and a∥d, b∥c in N₂.
An x ∈ F∩G in the support would be a non-loop in both N_i; its parallel class contains at most two of a,b,c,d in each N_i, and two such pairs share an element, so some base {e,x,y} is eligible: contradiction. So F∩G is empty on the support.
p(F) > 2 − 2m and the classes of c, d weigh ≤ 1−m, so there is x ∈ F not parallel in M1 to c, d. Then {x,a}, {x,b} are bases of N₁, so dependent in N₂, so x ∥ e in M2. Symmetrically some y ∈ G is ∥ e in M1. Then 2m ≤ p_e + p_y ≤ 1 − m, so m ≤ 1/3.
But 4 − 4m < p(F) + p(G) ≤ 3 − p_e = 3 − m gives m > 1/3. ∎

*Test against M(K₄) × opposite pairs*: at the centroid all four lines are critical, so C1–C3 say nothing there, as they must. None of the three uses SBO in an essential way, so they cannot settle the conjecture alone; SBO has to enter with ≥ 3 critical flats, or with two in the case left by C2.
`crit.py` tests C1 and C3 on random (also non-SBO) pairs: no violation in over 10⁵ points for C1; the non-trivial case of C3 occurred only twice, so that test is weak.

## 6. Open
- Conjecture Peel 2*, or any bound on κ, for SBO pairs. Proof of the case left by C2 (one cycle, both differences ≥ 2), also for rank ≥ 4; three or more critical flats.
- A relatively interior failure of Peel for a connected pair; a failure with fewer than 15 elements.
- WUC/ICP for SBO pairs with rank and corank ≥ 4. Nothing here suggests a failure.
- Task 4 (second exact program for C10 × C10) was **not done**; one z3 run on a C10 pair hit its time limit without result.

## 7. Reliance and caveats
- The refutation (§1, first instance) and §2, §5 do not rely on any draft. "WUC is known for gammoid pairs" is the TU argument quoted in bridge_REPORT; the explicit simplex makes it unnecessary at this p.
- Read as context, drafts checked internally only: Maths-repo `rank_three.md`, `rank_four.md`, `seven_elements.md`, `eight_elements.md`. The notion of a single removable base and the question in §4 come from there.
- §3 uses `peel.cpp` of ag23, unchanged; its correctness was not re-examined. Searches used floating point only to propose instances.
- The log `out/cegar7.txt` consists of two runs: the first hit a time limit, and pairs 7 and 8 were run again separately.
