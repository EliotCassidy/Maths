# Peel2 agent: two undecided pairs settled, Conjecture Peel 2* tested, and an inductive statement that survives direct sums

Scripts, instances, logs: `code/peel2/` (README there). Labels: **PROVED**, **COMPUTER-ASSISTED PROOF**, **EXACT** (exact arithmetic; range and number of programs given), **SAMPLING**, **CONJECTURE**.

## 0. Summary
1. **Task 1 settled (EXACT, two programs).** Both undecided (10,5) pairs have WUC on every face, hence affine ICP in every degree. Both contain a certified non-gammoid. The second program (z3, new) proves more: κ(p) ≤ 2 at every non-vertex point of every face.
2. **Peel 2\* was not broken.** No point with κ ≥ 3 was found. It is still open.
3. **Sums cannot break it in the way they broke Peel, if the parts have "Property T" (PROVED, Theorem D).** Property T (§2) is closed under direct sums, and its version T_f gives κ ≤ 2. So κ does not grow with the number of parts for such parts. Without T, no bound on κ for sums is proved.
4. **T and T_f held in every SBO case tested (EXACT, one program):** 1267 earlier pairs, 189 pairs of the C9 and AG(2,3) families, nine P7-type pairs, T8 pair. They fail for M(K₄) × opposite pairs. Most of the 1267 are weak tests: in 1123 of them one base always suffices.
5. **Partial theorems.** Theorem N (any two matroids): if at most 1/m inequalities are critical, one base can be removed with weight m. Theorem I (**uses SBO**, any rank, any SBO pair): every p ∈ Q with Np integral for some N ≤ 4 lies in a saturated simplex of common bases. M(K₄) × pairs violates this already for N = 2.
6. **Not done:** a proof of Peel 2\* or of T, or any bound on κ, for general SBO pairs.

## 1. Task 1
Lines 87 and 990 of `pairs1267.txt` (n = 10, r = 5).

| pair | bases | strictly SBO | gammoid status |
|---|---|---|---|
| 87 | 149 / 158 | yes / yes (`peel_sbo.cpp`, all pairs of bases) | M1 transversal, so a gammoid; **M2 is not a gammoid** |
| 990 | 185 / 138 | yes / yes | **M1 is not a gammoid**; M2 strict gammoid and transversal |

*Certificates (PROVED by the α-argument of peel_REPORT §1; gammoids are closed under minors and duals; `nong.py`).* A simple rank-3 matroid on q points with Σ_L(|L|−2) > q−3 over its lines is not a gammoid.
Pair 87: M2\*/{0,7} restricted to {1,2,3,4,5,6,8} has lines 124, 568, 138, 346, 235 (5 > 4). Pair 990: M1/{4,7} has lines 025, 238, 189, 0369, 156 on {0,1,2,3,5,6,8,9} (6 > 5).

**Program 1** (`peelp.cpp`): the earlier `peel.cpp` with the strata divided over processes and a node count per stratum; rules unchanged. The old failure was only the global cap.
Pair 87: all 113,372 strata proved (8.35 M nodes). Pair 990: all 132,047 strata (6.92 M nodes). Rule 3 was never used. The largest stratum needed 2.85 M nodes. Control M(K₄) × pairs: EXCEPTION at the centroid.

**Program 2** (`allf.py`; z3 over Q; no code or case division shared with program 1). One query per inequality f covers all faces at once: every slack is 0 or ≥ m, and f has slack m. It adds instances of the rule LC_f of §2 until z3 reports unsat.
Pair 87: 288 of 288 queries unsat; pair 990: 305 of 305. By Prop. A and Lemma K this proves WUC again. Control: M(K₄) × pairs fails for all 16 f.

The direct search for an uncovered point was not run, since it became pointless.

## 2. Property T and direct sums
**Setting.** 𝒢 = all inequalities x_e ≥ 0 and ρ_i(F) − x(F) ≥ 0 (F a flat of M_i), g(·) their slacks. p ∈ Q is a non-vertex, m(p) = the smallest *positive* slack over **all of 𝒢** (the earlier Rule 2 used only elements and rank-1 flats).
m(p) ≤ 1/2: take e with 0 < p_e < 1 and K = cl₁(e). If p(K) < 1, then p_e or 1 − p(K) ≤ 1 − p_e is a positive slack ≤ 1/2. If p(K) = 1, two elements of K have positive values with sum ≤ 1.

For a level 0 < μ ≤ m(p) let W(p,μ) be the set of t ∈ [0,1] such that some common bases u, v satisfy μ(t g(u) + (1−t) g(v)) ≤ g(p) for all g. Feasible bases with positive weight lie in the minimal face. W is closed and symmetric under t ↦ 1−t.
Call t ∈ (0,1) **odd** if such u, v exist with equality for some g with |g(u) − g(v)| = 1. There are finitely many odd points, because g(u) ≠ g(v) determines t.
- **T(p,μ):** for every t₀ ∈ [0,1/2], either t₀ ∈ W, or there is an odd t₁ with t₀ < t₁ ≤ 1/2.
- **T_f(p)**, for f with f(p) = m(p) = μ: the same using only bases with f(v) = 1. **LC_f** is the case t₀ = 0.

**Proposition A (PROVED).** If LC_f holds at p for one f attaining m(p), then κ(p) ≤ 2.
*Proof.* If 0 ∈ W, one base v with f(v) = 1 can be removed with weight m; f vanishes afterwards: Rule 1′. Otherwise there are u, v, g and t₁ ∈ (0,1/2]. Remove t₁m·u + (1−t₁)m·v; the total is m ≤ 1/2. At the remainder f and g vanish, with rows (1,1) and (g(u),g(v)), whose determinant is ±1. ∎

**Theorem D (PROVED; any matroids).** Let p = (p₁,…,p_c) be a point of a direct sum of pairs and 0 < μ ≤ m(p). If T(p_i,μ) holds for all i, then T(p,μ) holds. If μ = m(p) is attained by f in part 1, and T_f(p₁) and T(p_i,μ) (i ≥ 2) hold, then T_f(p) holds, so κ(p) ≤ 2.
*Proof.* Every inequality of the sum is a sum of inequalities of the parts, so m(p) ≤ m(p_i) for non-vertex p_i, feasibility is componentwise, and W(p) = ∩W(p_i) (with W_f for part 1). If p_i is a vertex, W(p_i,μ) = [0,1].
Start at t = t₀. If t ∈ W(p_i) for all i, stop. Otherwise take i with t ∉ W(p_i); T gives an odd t′ of part i with t < t′ ≤ 1/2; replace t by t′. The values increase strictly and lie in a finite set, so this stops at some t\* ∈ ∩W(p_i).
If t\* = t₀, then t₀ ∈ W(p). Otherwise t\* is odd in the part that produced it last. Use its pair (u_i,v_i) and g there, and any feasible pair at t\* in the other parts: g is an inequality of the sum, so t\* is odd for p. ∎

*Exact failure criterion at level μ (PROVED).* If |g(u) − g(v)| ≤ 2 for all critical g of the parts (e.g. parts of rank ≤ 3), LC fails for the sum iff ∩W(p_i) contains neither 0 nor a point that is odd in some part.
Reason: equality at g = Σg_i forces equality at every g_i, and differences in {0,±1,±2} that add up to ±1 include a ±1. With differences ≥ 3 the condition is still sufficient for LC but a coincidence such as 3 − 2 = 1 could also give a rule.

**Consequence (COMPUTER-ASSISTED PROOF, one program, `allt.py`).** T and T_f hold at all points of all faces for the nine 7-element pairs of peel_REPORT §3, the gammoid P7 pair and the T8 pair. Hence **κ ≤ 2 at every non-vertex point of every direct sum of any number of copies of these pairs.** These are exactly the parts that refuted Conjecture Peel.

*At the refuting point P7 ⊕ T8* (m = 13/36, attained by flats of T8): W(P7) = [1/91, 90/91], with odd points 2/91 and 89/91, and W_f(T8) = [0,1]. So Rule 2\* applies with amounts 1/126 and 89/252 to the bases 3469 and 3477 (gammoid version: 3467, 3469).
`sumver.py` checks both over all 2¹⁵ subsets: the remainder is in Q and the minors have gcd 1; a control with wrong amounts gives gcd 0. Note that the end 1/91 of W is *not* odd, so "every window ends at an odd point" would be a false lemma.

**Conjecture T.** For SBO pairs T and T_f hold at every non-vertex p. It implies Peel 2\*, WUC and GR Question 1, and unlike the bare bound κ ≤ 2 it is known to be stable under direct sums.

## 3. Evidence for T and attempts to break it
All T-tests are complete exact decisions (z3 over Q, one program) for all p in the stated range, not samples of points. "Relint" means relatively interior points of Q only.

| test | range | result |
|---|---|---|
| T and T_f, relint | 1267 hard SBO pairs, n = 7–10 | all hold |
| T and T_f, relint | C9 × all 180 labellings; AG(2,3) × 9 | all hold |
| T and T_f, all faces | nine P7-type pairs, gammoid P7, T8 | all hold |
| LC_f, all faces (so κ ≤ 2 and WUC) | the nine P7-type pairs, AG(2,3) × 9, 15 of the C9 pairs, the two pairs of §1, and **all 144 non-trivial pairs** among the 1267 (`allfaces_input.txt`) | all hold |
| LC (T at t₀ = 0), relint | every rank-3 type (25) × every labelled loopless rank-3 matroid, n = 6: 30,289 pairs with at least two common bases, SBO or not | fails only for M(K₄) × opposite pairs (met 3 times) |
| LC, relint | P7 ⊕ P7; P7 ⊕ U(4,8) | hold. P7 ⊕ P7 ⊕ P7: time-out (covered by Theorem D) |

**How strong is this?** In 1123 of the 1267 pairs a single base always suffices at level m, so T is trivial there. The other 144 are the real tests; for them the z3 program also gives a second proof of WUC, independent of `peel.cpp`. At their blocked points 1/m lies between about 2.25 and 2.97 (bisection with step 1/24, `kmax.py`).

**Adversarial searches (SAMPLING over pairs; no failure of T or LC for an SBO pair).**
- *Joint annealing of pair and point* (`annt.cpp` mode 13), objective: smoothed number of odd triples at level m. From the 144 hard pairs, 20 s each: 185,714 steps, 15,853 accepted. Nothing came near failure; the lowest counts were at P7-type centroids, not at larger matroids.
- *From the failing side* (`fan.py`): walks on pairs where T fails (M(K₄) × pairs plus free parts, n = 6–11), minimising the number of base pairs that violate SBO. All seven runs stopped at 6 violating pairs, the value of M(K₄) itself, never 0.
- *Even split* (`annt.cpp` mode 12): can two bases always be removed with m/2 each? The largest possible total stayed ≥ 1.25 m in short runs (n = 7–9).
- *Near p = ½·1, n = 2r* (`half.py`): SBO pairs with few partitions of E into two common bases. With ½·1 relatively interior the fewest found was 4 (n = 8) and 9 (n = 10). 2,260 pairs tested for 2 ≤ 1/m ≤ 2.02: T holds. (A first version admitted degenerate pairs and was vacuous; discarded.)
- *Few common bases around a non-saturated 5-simplex* (`star.py`, n = 8): 2,303 pairs, T holds (relint).
- *Large 1/m* (`kann.py`): walks that raise 1/m at a blocked point reached 2.85, below the ≈ 2.97 already present among the 144 pairs; T proved at 89 records, 2 time-outs (n = 12). No blocked point of an SBO pair with 1/m ≥ 3 is known to me.
- *Hardness for the prover as objective* (`tann.py`): one rule instance per round; 3,687 pairs with exact T-tests, all hold; the maximum rose only from 12 to 25 instances.

No κ ≥ 3 point exists to examine, so the follow-up checks (saturated simplex, ICP there) did not arise. Rules with gcd-1 minors but no f-row were not searched separately; they could only help Peel 2\*.

## 4. Partial theorems
**Theorem N (PROVED, any two matroids).** Let 0 < μ ≤ 1/2 be a level and call g critical if g(v) > g(p)/μ for some common base v of the minimal face. If the number c of critical inequalities satisfies cμ ≤ 1, some v satisfies μ g(v) ≤ g(p) for all g, so W(p,μ) = [0,1].
*Proof.* Write p = Σμ_v v over the minimal face and s_g = g(p)/μ (positive for critical g). If every v is blocked, then Σ_{g critical} g(v)/s_g > 1 for every v. Averaging with weights μ_v gives Σ_g g(p)/s_g = cμ > 1. ∎
- So one or two critical inequalities never block, at any level μ ≤ 1/2. This is stronger than C1 and C2 of the last report in one respect, and weaker in another: v need not satisfy f(v) = 1, so it feeds T (parts of a sum), not T_f or Rule 1′ directly.
- M(K₄) × pairs: μ = 1/2, c = 4, not covered, as it must be. At all 145 blocked SBO points and at the control, c ≥ 2/μ, with equality only at M(K₄). I could not prove that.

**Theorem I (PROVED; uses SBO).** Let (M1,M2) be an SBO pair, N ≥ 2, w ∈ NQ integral, and g(w) = 1 for some g ∈ 𝒢 (slacks of w taken in NQ). Then Rule 1′ applies at p = w/N with amount 1/N, and the remainder is w′/(N−1) with w′ ∈ (N−1)Q integral.
*Proof.* w is a sum of N common bases v₁,…,v_N (Davies–McDiarmid; proof below). Since Σg(v_i) = 1, some g(v_i) = 1. For every h, h(v_i) ≤ h(w). Remove v_i. ∎
*Decomposition.* Replace e by w_e parallel copies; this keeps SBO, and the new ground set E′ splits into N bases B_i of M1 and into N bases C_i of M2 (Edmonds). Choose both to maximise Σ|B_i∩C_i|. If B_i ≠ C_i for some i, there is x ∈ B_i∩C_j with i ≠ j.
Take an SBO bijection for M1 between B_i and B_j and one for M2 between C_i and C_j. Their union is a graph made of two matchings, hence bipartite. Its two colour classes split B_i∪B_j into two bases of M1 and C_i∪C_j into two bases of M2. Now all of (B_i∪B_j)∩(C_i∪C_j) is matched, including x, which was not: contradiction. ∎

**Corollary I4 (PROVED; uses SBO).** If p ∈ Q and Np is integral for some N ≤ 4, p lies in a saturated simplex of common bases.
*Proof.* Induct on N; vertices are clear. Let w = Np, e fractional, K = cl₁(e). *N = 2:* w_e = 1. *N = 3:* w_e = 1, or w_e = 2 and then either N − w(K) = 1 or another element of K has value 1. *N = 4:* if some w_e is 1, clear; if some w_e = 3, the same argument with K; if all w_e are even, 2p is integral and N = 2 applies.
So some slack is 1; apply Theorem I and the induction hypothesis to the remainder, and add v_i back as in Lemma K. ∎
*Where SBO enters:* only in the decomposition of w. For M(K₄) × pairs, w = 1 ∈ 2Q is not a sum of two common bases and the conclusion fails.
*N = 5 is the first open case:* w ∈ {2,3} on the fractional elements and all positive slacks ≥ 2. If p = (v₁+…+v₅)/5, each fractional e gives an edge {i,j} on {1,…,5} (the two bases that contain e, or the two that avoid it). The simplex v₁…v₅ is saturated of dimension 4 iff this graph is connected and not a star K_{1,4}.
(The columns (v_i(e))_i together with the all-one vector must generate Z⁵. The edges of a connected bipartite graph with sides A, B generate {Σ_A = Σ_B}, and the all-one vector adds index | |A|−|B| |, which is 1 for sides 2|3 and 3 for a star; the connected non-bipartite case has index 2 before and 1 after.)
A star can be repaired if the exchange graph between the centre c and some leaf x has at least two cycles: swapping one cycle moves some, not all, of the edges {c,y} (y ≠ x) to {x,y}, and the edge {c,x} stays. The single-cycle case, and disconnected graphs, are unresolved.

**Proposition E (PROVED; uses SBO).** Let x = p/m. Suppose there is an integral w ∈ NQ, N ≥ 2, with g(w) ≤ ⌈g(x)⌉ for all g ∈ 𝒢. Then 1/2 ∈ W(p,m); in fact [1−σ,σ] ⊆ W(p,m), where σ > 1/2 is the minimum of g(x)/⌈g(x)⌉ over the non-integral g(x) (σ = 1 if there are none).
*Proof.* Decompose w = Σv_i and take u = v₁, v = v₂. Put s = g(x), c = ⌈s⌉, so g(u)+g(v) ≤ c. If both are ≤ s, the inequality holds for all t. Otherwise one equals c and the other is 0, s is not an integer, and s > 1 because positive slacks of x are ≥ 1. The condition is tc ≤ s or (1−t)c ≤ s, and s > c−1 ≥ c/2. ∎
Such a w existed, always with N = 2, at all 408 blocked points tried on the hard pairs (SAMPLING). Whether it always exists is open. M(K₄) × pairs satisfies the numerical hypothesis with w = 1, N = 2, but w does not decompose. So SBO is used exactly there.

## 5. What a proof still needs
- By Prop. A it is enough to prove LC_f. By Theorem N and the data, the difficulty sits at 2 < 1/m < 3 with many critical flats.
- SBO enters so far only through "integral points of NQ are sums of common bases". For p with 1/m and p/m integral this already gives κ = 1 (Theorem I). T is a version for real points; the gap is passing from the integral w near p/m to p itself.
- Prop. E gives a window around 1/2. Missing is an odd point: an end of type (c,0) with c ≥ 2 has the wrong parity.

## 6. Failures, limits, caveats
- `tee.py`, `allt.py`, `lev.py`, `allf.py` share the flat enumeration and z3; there is no second T-prover. A second evaluation without z3 (`tpoint.py`: explicit windows in Fractions) confirmed T at the exact blocked point of each of the 144 hard pairs, at levels m, 0.97m and 0.9m, and fails at the control. For the two pairs of §1 there are two programs.
- `allf.py` was not run on the 1123 easy pairs or on most C9 pairs. T and T_f on *all faces* were tested only for the small parts of §2.
- The searches used floating point (`annt.cpp`) only to propose points. The first mode-13 runs from uniform matroids drifted to tiny polytopes and say nothing.
- Conjecture T was tested only for rank ≤ 5 and n ≤ 10 (12 in a few walks), and mostly at relatively interior points.
- Corollary I4 was also tested on 5,940 integral points of four SBO pairs, without failure; the control fails.
- For a short time 7 processes ran instead of 6. One group of my own search processes was stopped through a command-line pattern instead of recorded PIDs, and one stray `pkill` with a pattern that matched nothing was issued.
- No literature search was made for T or Theorem N.
