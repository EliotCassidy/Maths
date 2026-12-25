# Conjecture V agent (report, written incrementally)

Scratch: `/private/tmp/claude-501/s/818939804822/scratchpad/w18`. Final scripts: `code/vconj/`.
Labels: **PROVED** (full hand proof here), **EXACT**, **SAMPLING**, **CONJECTURE**. Notation as in ssconn_REPORT / core_REPORT.

## 1. Conjecture 2C is true (PROVED; any matroid N, no SBO)

**Theorem 2C.** Let N be a matroid of rank r, P = B(N), H and K bases with |H ∩ K| ≤ r−2, Q = conv(B(N) ∖ {H,K}),
p ∈ Q, e ∈ H∖K with t = p_e ∈ (0,1). Then some vertex of D^P_e(p) satisfies q0(K) ≤ r−1 and q1(H) ≤ r−1. In
particular the vertex minimising max(q0(K), q1(H)) does, and it is a good split vertex of Q (Lemma G).

*Proof.* Put D = D^P_e(p), x = q0(K), y = q1(H), and let R ⊂ R² be the polygon {(x,y) : (q0,q1) ∈ D}.

(0) *Support fact.* If (q0,q1) ∈ D and q1(H) > r−1, then in **every** expression of q1 as a convex combination of bases of N
containing e, H has positive coefficient (every other base B has |B∩H| ≤ r−1). Likewise q0(K) > r−1 forces K to occur
in every expression of q0 by bases avoiding e. (e ∈ H, e ∉ K.)

(1) R meets the quadrant {x ≤ r−1, y ≤ r−1}: split a decomposition of p over B(N) ∖ {H,K} at e. Call such a point g.

(2) Suppose no vertex of D maps into the quadrant. Every vertex of R is the image of a vertex of D, so no vertex of R lies in
it. Let u_0, …, u_m be the lower-left chain of R: u_0 is the lexicographic minimum for (x, then y), u_m the one for
(y, then x), and consecutive u_i, u_{i+1} are the two ends of an edge of R on which some functional αx + βy with α, β > 0
is minimised over R.
 - Each u_i minimises over R some functional with α, β > 0, so u_i cannot exceed g in both coordinates. Hence each u_i
   violates **exactly one** of x ≤ r−1, y ≤ r−1.
 - By (1), x(u_0) ≤ r−1 and y(u_m) ≤ r−1. So u_0 violates y ≤ r−1 and u_m violates x ≤ r−1.
 - Hence for some i, v := u_i has y(v) > r−1 and w := u_{i+1} has x(w) > r−1, and both minimise L = αx + βy, α, β > 0.

(3) Lift v, w to points (v0,v1), (w0,w1) of D and let z = (z0,z1) be their midpoint; z also minimises L over D. By (0), H occurs
in an expression of v1, hence of z1; K occurs in an expression of w0, hence of z0.

(4) |H∖K| ≥ 2, so choose h ∈ H∖K with h ≠ e. By **symmetric basis exchange** there is f ∈ K∖H with H−h+f and K−f+h both
bases of N. The first contains e, the second avoids e. For small ε > 0 replace weight ε of H by H−h+f in z1, and
weight tε/(1−t) of K by K−f+h in z0. This gives z1 + ε(χ_f − χ_h) and z0 − (tε/(1−t))(χ_f − χ_h), again a point of D.
It lowers y = q1(H) by ε and x = q0(K) by tε/(1−t), so it lowers L. Contradiction. ∎

Where the hypotheses enter: e ∈ H∖K makes the two caps lie on opposite sides; |H∩K| ≤ r−2 supplies h ≠ e.
**Consequence (with Theorem 1 / Theorem SC):** for every matroid N and bases H, K with |H∩K| ≤ r−2, every face of
conv(B(N) ∖ {H,K}) has a WUC, hence affine ICP. (Type-I faces have ≤ 2 caps, again with |H∩K| ≤ r−2 in the face
matroid; type-II faces are TU.)

**Adversarial check (SAMPLING over p, but each p decided by exact enumeration of all vertices, `cap2.cpp`).** Hill-climbing on p
to minimise the fraction of D^P-vertices in both caps, N random (gammoid, GF(2,3,5)-linear, sparse paving; SBO not required):
no failure for e ∈ H∖K at n = 6 (18,428 points), 7 (23,585), 8 (10,302), 9 (19,369). At n = 10 only a small run was done (312 points, pattern e ∈ H∖K, 0 failures).
Controls that do fail: e ∈ H∩K (147 failures in 7,879) and e in neither (126 in 7,981), n = 6.
**Refuted (EXACT):** the lexicographic rules ("minimise q0(K), then q1(H)", or the reverse), which had passed 2694/2694 samples
in ssconn_REPORT. Example: n = 6, N = line 7 of `n6.txt`, H = {0,1,4}, K = {0,3,5}, e = 4; thousands of failures at n = 6–9.

## 2. When do two caps on the SAME side block an element? (PROVED)

**Proposition BL.** Let J ≠ K be bases of N with |J∩K| = m ≤ r−2, p ∈ conv(B(N)∖{J,K}), t = p_e ∈ (0,1), and e ∉ J∪K.
Suppose no vertex of D = D^P_e(p) satisfies q0(J) ≤ r−1 and q0(K) ≤ r−1. Then
  p(E∖(J∪K)) < 1  and  p(J∩K) > |J∩K| − 1.
By duality (N → N*, bases → complements, p → 1−p) the same two inequalities hold if e ∈ J∩K is blocked.

*Proof.* As in Theorem 2C, step (2) (it only uses that the quadrant is met) there are α, β > 0 and v, w ∈ D minimising
L = α q0(K) + β q0(J) with v0(K) > r−1, w0(J) > r−1. Let z be the midpoint and Φ the L-minimal face of D. K and J occur in expressions of
z0. Let B be any basis (containing e) that occurs in some expression of z1, and let S ⊆ B∖K, e ∉ S. By **multiple symmetric exchange**
(Greene; Woodall) there is T ⊆ K∖B, |T| = |S|, with (K∖T)∪S and (B∖S)∪T both bases. As in 2C step (4) this is a feasible
direction at z. It changes q0(K) by −|T| and q0(J) by |S∩J| − |T∩J| (times a positive factor), so minimality gives
  (†) −α|T| + β(|S∩J| − |T∩J|) ≥ 0.
- If α > β, (†) forces S = ∅ for every admissible S, so B∖K = {e} for all such B. Hence q1(K) = r−1 at z and at v
  (the minimal face of v1 lies in that of z1). That is the largest possible value of q1(K) on D, so q0(K) is minimal on D at v; but the minimum
  is ≤ r−1 because D meets the quadrant. Contradiction with v0(K) > r−1. Symmetrically α < β is impossible.
- So α = β, and (†) says S ⊆ J and T∩J = ∅. Take S = B∖K∖e: then B ⊆ J∪K∪e, and T ⊆ K∖J∖B with |T| = |K∖B|−1, so B misses at most
  one element of J∩K.
- Write O′ = E∖(J∪K)∖e. Then v1(O′) = 0 and v1(J∩K) ≥ m−1. From v0(K) > r−1: v0(O′) ≤ v0(E∖K) < 1 and v0(J∩K) > m−1. Hence
  p(O′) = (1−t)v0(O′) < 1−t, i.e. p(E∖(J∪K)) < 1, and p(J∩K) = (1−t)v0(J∩K) + t v1(J∩K) > m−1. ∎

**Lemma D (dominance; PROVED).** Let X be any cap set with pairwise |H∩H′| ≤ r−2, p ∈ conv(B(N)∖X), and put a0 = (1−t)q0, a1 = t q1. Let
L = Σ_{J∈X, e∉J} b_J a0(J) + Σ_{H∈X, e∈H} b_H a1(H) with all b ≥ 0. If b_K > Σ_{J≠K} b_J, then no L-minimal point of D violates K.
*Proof.* Say e ∉ K (the other case is dual) and K is violated at an L-minimal v. For B occurring in v1 and s ∈ B∖K, s ≠ e, symmetric
exchange gives a feasible direction that lowers a0(K) by 1 unit and changes every other term by at most 1 unit, so it lowers L. Hence
B∖K = {e} for all such B, q1(K) = r−1 is maximal, q0(K) is minimal over D, so ≤ r−1. Contradiction. ∎

So for |X| = 2 every fractional e is V-good unless p is close to **both** caps in the sense of Prop. BL.

## 3. A new reduction that settles the Vámos-type pairs: gammoid covers

**Definition.** M is **gammoid-covered (GC)** if B(M) = ⋃ B(G) over gammoids G on E with bases(G) ⊆ bases(M).

(The point-wise idea is not new in the project: README "Theorem A" shows by AG(2,3), p = (1/3)^9, that not every SBO matroid is GC. What is
new is that the certified non-gammoids used so far ARE GC.)

**Theorem GC (PROVED, given GR Theorem 11 / Theorem TU-WUC of bridge_REPORT).** If M1 and M2 are GC, every point of B(M1) ∩ B(M2) lies in a
saturated simplex of common bases; so every face has a WUC and affine ICP holds in every degree.
*Proof.* Let p ∈ B(M1)∩B(M2). Choose gammoids G_i with p ∈ B(G_i), bases(G_i) ⊆ bases(M_i). By TU-WUC, p lies in a saturated simplex with
vertices in bases(G1)∩bases(G2) ⊆ bases(M1)∩bases(M2). If p lies in a face, so does the minimal simplex containing it. ∎
GC is closed under duality, direct sums, deletion and contraction (restrict to p_e = 0 or 1), because gammoids are.

**Theorem V8 (PROVED by hand).** The Vámos matroid V8 is GC. *Proof.* Let P0..P3 be the pairs, with circuit-hyperplanes P_i∪P_j for
(i,j) ≠ (2,3), and K = P2∪P3, a basis. Then B(V8) = (B(V8) ∩ {x(K) ≤ 3}) ∪ (B(V8) ∩ {x(K) ≥ 3}).
- {x(K) ≤ 3}: this is B(G_a), G_a = V8 with basis K removed (cap lemma 2.1: |K∩H| ≤ 2 for all circuit-hyperplanes H). The non-bases of G_a are the six
  P_i∪P_j. G_a is the truncation to rank 4 of the transversal matroid with sets P0,P1,P2,P3,E (a 4-set has a matching iff it is not
  some P_i∪P_j), and truncations of gammoids are gammoids.
- {x(K) ≥ 3}: by the cap lemma this is conv(K ∪ N(K)). Let G_b have bases {B : |B∩K| ≥ 3} (all 4-sets with at most one element outside K), a laminar
  matroid, hence a gammoid. Each circuit-hyperplane H has |H∩K| ∈ {0,2}, so bases(G_b) ⊆ bases(V8), and N(K) ∪ {K} = bases(G_b). ∎

**Corollary (PROVED).** Every pair with both sides among V8, its minors and dual, gammoids, and direct sums of these satisfies GR Question 1.
**Generalisation (same proof).** A sparse paving M is GC if its circuit-hyperplane family can be enlarged, keeping pairwise
intersections ≤ r−2, to the family of a sparse paving gammoid.

**GC certificates (EXACT, `gc.py`; re-verified by the separately written `vgc.py`).** `gc.py` alternates z3 (find p ∈ B(M) outside the current
gammoid polytopes) and a MILP (find a gammoid G = T/Z ∋ p, |Z| ≤ 1). A result "GC" is a finite list of explicit presentations whose polytopes
cover B(M) (z3 unsat over Q). `vgc.py` recomputes every bases list by augmenting paths, checks containment and asks a different z3 encoding.
Control: with only the first half of each list, vgc finds an uncovered point every time.

Certified GC, all strictly SBO, all re-verified:

| class | n | r | distinct matroids certified |
|---|---|---|---|
| V8 (also proved by hand above) | 8 | 4 | 1 |
| loopless single-element extensions of V8, **not sparse paving** (98–117 bases; certified non-gammoids) | 9 | 4 | 12 |
| sparse paving single-element extensions of V8 (certified non-gammoids) | 9 | 4 | 12 |
| random sparse paving SBO, ≥ 4 circuit-hyperplanes | 8 | 3 | 8 |
| same | 9 | 3 | 17 |
| same | 8 | 4 | 15 |

"Distinct" means distinct labelled base families, not isomorphism classes. Every V8-extension whose run finished was GC (the last runs were stopped early, so this is not an exhaustive list).

- Not certified ("stuck": the floating-point MILP finds no gammoid with |Z| ≤ 1 at an exact p; this is EVIDENCE of non-GC, not proof): M(K₄) (as it must be, since
  M(K₄) × opposite pairs fails ICP at the centroid), AG(2,3) at (1/3)^9 (proved non-GC in the README), 11 dense rank-3 sparse paving SBO matroids with
  5–12 lines on 8–9 elements (9 reported infeasible, 2 hit the time limit) and one rank-4 one on 8 elements (time limit), e.g. n = 8, lines {2,3,6},{0,5,6},{0,3,4},{1,4,6},{1,2,5}.
- **Consequence for the project:** V8 and its extensions, the certified non-gammoids used as "core" test instances, form pairs that are
  now settled whenever both sides are GC. The remaining core is pairs with a **non-GC** SBO matroid, such as AG(2,3).

## 4. Conjecture V is FALSE for SBO pairs (EXACT)

**Instance** (`code/vconj/vfail1.txt`): n = 12, r = 6, M2 = U(1,2)^6 with pairs {i, i+6}, M1 a strictly SBO matroid with 359 bases, 19 common
bases, dim Q = 6. At p = Σ w_B χ_B / 2464 (weights in the file),
  p = (1107/1232, 199/224, 157/1232, 529/616, 283/308, 145/1232; 1 − these),
no fractional e has a vertex of D^(1)_e(p) in D^(2)_e(p) or conversely.

| e (e+6 is the same) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| vertices of D^Q_e(p) | 27 | 26 | 19 | 10 | 34 | 20 |
| of them vertices of D^(1) or D^(2) | 0 | 0 | 0 | 0 | 0 | 0 |
| of them of index 1 | 23 | 14 | 12 | 4 | 21 | 13 |

How it was decided. By Lemma G a vertex of D^(i) in the other polytope is a vertex of D^Q, so it suffices to list the vertices of D^Q.
- Program 1 (`vq.py`): exact double description in Fractions; vertex-of-D^(i) test by block graphs; index by integer kernels.
- Program 2 (`hs2.py`): qhull in an SVD chart (floating point, membership to 1e-7); vertex-of-D^(i) test by the rank of the M_i-tight rows. Same vertex
  counts, 0 vertices of D^(1) or D^(2). (So one of the two programs is exact, the second is a floating-point cross-check.)
- Both report 0 at the M(K₄) centroid control and 4 of 4 for U(3,6) × pairs.
- SBO: exact matroid test plus a new strict SBO test (`verif.py`, backtracking), and the C++ `sbo` program at every search step.

**What survives (EXACT at this p).** Lemma SS holds at every e (index-1 vertices above). p lies in an explicit saturated simplex on 7 common bases
(`simp.py`). So this is **not** a counterexample to Lemma SS, WUC or ICP. It only kills the route "V ⇒ ICP" for general SBO pairs.
The gammoid status of M1 is unknown (no Ingleton violation with sets of size ≤ 2 in M1 or M1*). M1 is not sparse paving.

**How it was found.** At the dim-6 near miss (bridge instance, step 23) V already holds only through 1 of the 32 vertices of D^(2) at e = 0, 1.
Annealing (M1, p) jointly, M1 strictly SBO, M2 fixed, reached a failure after 114 moves in one of 6 chains (`pairann.py`, `vqc.cpp`).

**V fails even for a gammoid pair (EXACT, same two programs)** (`code/vconj/vfail2.txt`, found by `gamann.py`). M1 is the transversal matroid on {0..11} with sets
  {3,5,6,7,9,11}, {0,8,11}, {0,3}, {2,9,10}, {2,3,4,5,11}, {1,10,11}   (366 bases),
M2 = U(1,2)^6 with pairs {i,i+6}, 24 common bases, dim Q = 6, and
  p = (703/9278, 43451/46390, 8501/9278, 21926/23195, 43473/46390, 2583/46390; 1 − these).
Vertices of D^Q_e(p) for e = 0..5: 4, 15, 33, 21, 26, 28; none is a vertex of D^(1) or D^(2). Every element has index-1 vertices (4, 13, 25, 20, 26, 24).
Every face of this pair has a WUC by TU-WUC. **So V is strictly stronger than WUC, already where WUC is a theorem**, and V cannot be the right general target.

**Relation to the non-gammoid core (PROVED from vfail2 by a direct-sum argument).** M1 of vfail1 is not certified non-gammoid and vfail2 is a gammoid pair, so neither is
itself a core instance. But V on all faces also fails for pairs containing a certified non-gammoid: take M1 ⊕ V8 and M2 ⊕ N′ with (M1,M2,p) = vfail2, N′ any SBO matroid
sharing a basis B with V8, and the point (p, χ_B). Only elements of the first summand are fractional and each split polytope is the old one times a point, so V fails there.
This is a degenerate (proper-face) example. **No full-dimensional V failure with a certified non-gammoid was found or specifically searched for after vfail1.**

## 5. Where V was not broken

- **n = 6, r = 3, all SBO pairs up to isomorphism (1192 pairs; SAMPLING over p, hill-climbed, exact at each p):** no failure. The same search
  on the 80 pairs containing M(K₄) found 6 failing pairs.
- **577 earlier SBO pairs of dim 5–6** (gammoid/transversal × pairs, V8 × Vámos-type, V8-extension and annealed pairs; `vqc.cpp`, 250 evaluations each, 368 of them
  again with 400 evaluations and a better objective): no failure with the pair held fixed. The pool had 2265 non-control pairs; the other ~1700 were not finished or were outside the
  dimension limits, so nothing is claimed for them. V failures looked rare at fixed pairs; it took joint annealing of the pair and p. The controls with non-SBO M1 gave 4 failures, all confirmed exactly, all also failing Lemma SS.
- **Non-GC points:** for 11 SBO matroids at the exact "stuck" points of §3 and AG(2,3) at (1/3)^9, against 1,468 transversal matroids N with p ∈ B(N): V holds in all.
  Control M(K₄) at the centroid: the opposite-pairs partner is found and fails.
- **Caps class over the cube (M1 sparse paving, M2 = pairs), `cube.cpp`:** annealing p and a K₄-free cap set for m = 4–7 (0.9–26 million evaluations, floating
  point): AV-closed never failed; for m = 3 with a parity class it fails at once. **AV-closed for sparse paving SBO M1 therefore remains open.**

## 6. Three or more caps (task 3): not proved

EXACT at each sampled p, SAMPLING over p (`cap3.cpp`, `cap3b.cpp`, `ss1.cpp`; K₄-free cap sets, arbitrary N):
- **Which cap sets block an element.** Minimal blocking sets have two caps on one side (2+0, 0+2), or shapes 1+2, 2+1, 0+3; with M(K₄) also 2+2. Shape 1+1 never occurs,
  as Theorem 2C says.
- **Refuted rule:** "some e ∈ H△K is V-good, for H, K the two caps with largest p(H)". It held at n = 6 but fails at n = 7
  (`x7.txt` line 41, p = (33,44,1,12,33,0,12)/45). V itself holds there, at e = 1 ∈ H∩K.
- **Evidence that every e is SS-good for few caps (SAMPLING over p).** Call e SS1-good if D^P has a vertex in all caps, or an edge crossing one cap hyperplane at slope ±1 inside the others
  (index 1 by Prop. B of ssconn_REPORT for that one cap; it stays index 1 in Q by Lemma G applied to Q ⊆ conv(B(N)∖{H})).
  With 3 or 4 caps, K₄-free, **no** bad (p,e) was found: 3 caps, n = 6: 179,262 pairs (p,e); 3 caps, n = 7: 147,656; 4 caps, n = 7: 65,638; caps files x83/x84, n = 8: 7,799 and 7,763; 3-subsets of Example B: 238,842;
  4-subsets of Example B: 119,552. With M(K₄): 53 points where every e is bad. With the 5 caps of Example B: single elements do fail (up to 24% for one type), never all.
- **Conjecture 3C.** If |X| ≤ 3, then for every matroid N, every p and every fractional e, some split vertex of D^Q_e(p) has index 1. (No SBO needed: M(K₄) needs
  4 caps.) By duality and relabelling it would be enough to treat an e lying in exactly one of the three caps.

**Why the 2C argument stops.** With three caps L has three coefficients, and the exchange H → K can be paid for by the third cap: at a point where H and K are violated one
needs b_J ≥ b_H + b_K. This does occur (shape 1+2), so vertices of D^P alone do not suffice at a fixed e; one must use edge crossings or change e.

## 7. Task 4 and status

A proof of V for all SBO pairs is impossible (§4). The SBO bijection is therefore not located in any general argument here. Theorem 2C, Prop. BL and Lemma D use no SBO; they do not
contradict the M(K₄) control, because that control needs four caps, two on each side of every e.

**PROVED:** Theorem 2C and its corollary (WUC and ICP for conv(B(N)∖{H,K}), any N); Prop. BL; Lemma D; Theorem GC; V8 is GC, hence all pairs from V8, its minors and dual, gammoids and
direct sums of these.
**EXACT:** GC certificates in §3; V fails for an SBO pair and even for a (transversal, partition) pair (§4); lexicographic and top-two rules fail.
**OPEN:** Lemma SS, WUC and ICP for pairs with a non-GC SBO matroid; AV-closed / SS-conn for sparse paving SBO M1 with ≥ 3 caps; Conjecture 3C.
**Recommended target instead of V:** Lemma SS directly, on non-GC matroids (AG(2,3) and dense rank-3 configurations).
