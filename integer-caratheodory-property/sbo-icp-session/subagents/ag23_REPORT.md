# AG(2,3) agent: B(AG(2,3)) ∩ B(N) for rank-3 N on 9 elements

Scratch: `/private/tmp/claude-501/s/818939804822/scratchpad/w19`. Final scripts and logs: `code/ag23/`.
Labels: **PROVED** (hand proof here), **COMPUTER-ASSISTED PROOF** (exhaustive, exact, second program), **EXACT** (exact, one program,
with its range), **SAMPLING**, **CONJECTURE**. Notation: L = line (rank-2 flat), K = parallel class (rank-1 flat), h_F(v) = |v ∩ F|.
WUC = every point lies in a saturated simplex of common bases (lattice of the homogenized vertices saturated in {(k,w)}, k integral).

## 0. Prior status (please read)
The **ICP** half of this target was already claimed in the user's repo: `integer-caratheodory-property/matroids/rank_three.md`,
"two SBO matroids of rank ≤ 3 have affine ICP in every degree" (computer-assisted draft, checked internally only). core_REPORT §0 records
it; the later reports that call AG(2,3) × N the smallest open case overlook it. So the first open window is **n ≥ 9, rank and corank ≥ 4**.
Nothing below uses that draft. What is new here: an independent proof for AG(2,3), of the stronger statement WUC, for **every** N
(SBO or not); and an exact prover that also settles pairs inside the open window (§5).

## 1. Result
**Theorem 1 (COMPUTER-ASSISTED PROOF).** Let N be **any** matroid of rank 3 on the 9 points of AG(2,3): any labelling, SBO or not, simple or
not, loops allowed. Then every point of Q = B(AG(2,3)) ∩ B(N) lies in a saturated simplex of common bases. Hence every face of Q has a WUC and
affine ICP holds in every degree. (If N has rank ≠ 3, Q is empty.)

**Corollaries (PROVED from Theorem 1).**
- (a) The same for AG(2,3)|S and any rank-3 N on S, and for the duals.
- (b) Call M *AG-covered* if B(M) is a union of polytopes B(G), bases(G) ⊆ bases(M), where G is a gammoid or a relabelled AG(2,3). Any two AG-covered
  rank-3 matroids on 9 elements satisfy the conclusion (pointwise argument of Theorem GC; use TU-WUC for two gammoids, Theorem 1 otherwise).
- (c) (AG(2,3) ⊕ M′, N ⊕ N′) satisfies it whenever (M′,N′) does: a product of two saturated simplices has a unimodular staircase triangulation.

## 2. The peeling rules (PROVED; any two matroids M1, M2 of the same rank r)
Let p ∈ Q = B(M1) ∩ B(M2), S = supp p, all p_x < 1. Put
  m = min over { p_x : x ∈ S } ∪ { 1 − p(K) : K a class of M1|S or M2|S with p(K) < 1 } > 0,
and let f be a functional attaining it: f = x_e (e *included*) or f = 1 − x(K) (K *omitted*). A common base v ⊆ S is **eligible** if f(v) = 1 and v
meets every class with p(K) = 1. For a flat F of rank ρ ≥ 2 of either matroid let d_F = p(F) − ρ + ρm (the demand).

- **Rule 1.** An eligible v with m·h_F(v) ≥ d_F for all F.
- **Rule 2.** Eligible u, v, a flat G with h_G(u) = h_G(v) + 1, and λ = d_G − m h_G(v) ∈ [0,m] with λh_F(u) + (m−λ)h_F(v) ≥ d_F for all F.
- **Rule 1′** (used only by `peel.cpp`). Any common base v in the minimal face of p and any inequality g ≥ 0 of the system {x_e ≥ 0, 1 − x(K) ≥ 0, ρ − x(F) ≥ 0} with
  g(v) = 1, g(p) > 0 and h(p) ≥ h(v) g(p) for every other inequality h.
- **Rule 3** (`peel.cpp` only). p lies in an explicitly given saturated simplex of common bases.

**Lemma P.** If at every non-vertex p (with all p_x < 1) one of the rules applies, and the pairs (M1/x, M2/x) have the property too, then Q has the WUC property.
*Proof.* Induct on the dimension of the minimal face of p. If p_x = 1, pass to (M1/x, M2/x). Rule 1: p = m v + (1−m)p′. Then p′ ∈ Q: coordinates are ≥ 0
since p_x ≥ m; p(K) − m h_K(v) ≤ 1−m by the choice of m or because v meets the tight class K; and p(F) − m h_F(v) ≤ ρ(1−m) is the demand
inequality. Also f(p′) = 0 < f(p), so p′ lies in a smaller face of the minimal face of p, and by induction in a saturated simplex σ on whose vertices
f = 0. On the homogenized lattice f is integral and f(v) = 1, so the coefficient of v in any lattice point of the span of σ ∪ {v} is an integer; hence
σ ∪ {v} is saturated and independent. Rule 2: p = λu + (m−λ)v + (1−m)p′; as before p′ ∈ Q, f(p′) = 0, and g = ρ − x(G) vanishes at p′. For a lattice
point with coefficients c_u, c_v: f gives c_u + c_v ∈ Z, g gives (ρ−h_G(v))(c_u+c_v) − c_u ∈ Z, so both are integers.
Rule 1′ is Rule 1 with amount g(p) and g in place of f. Rule 3 needs no argument. ∎

**Lemma R2.** In rank ≤ 2, Q always has the WUC property. *Proof.* Every facet inequality x_e ≥ 0, x(K) ≤ 1 has slack 0 or 1 at every common base. Peel any v in the
minimal face of p as far as possible; the constraint that stops it has slack 1 at v. Repeat as in Rule 1. ∎

**What is special about AG(2,3) (PROVED; explains the result, not needed by the programs).** Call F critical if d_F > 0. *If |S| ≥ 8, at most one line of
AG(2,3) is critical.* Every p_x ≤ 1−m, so a critical line has 3 points in S. If A, B are critical and meet in q ∈ S, then at least 3 points of S lie outside, so
p(A)+p(B) ≤ 3 − 3m + p_q ≤ 4 − 4m, but criticality needs > 4 − 4m. If they do not meet in S, p(A)+p(B) ≤ 3 − 2m, so m > 1/2, against 8m ≤ 3.

## 3. The exhaustive part
By Lemmas P and R2 it suffices to treat each S with |S| ≥ 4 (|S| = 3 is a vertex) and each loopless rank-3 N on S, all p_x < 1. AGL(2,3) has
2, 2, 2, 1, 1, 1 orbits on subsets of size 4, …, 9.

**Program A (`verif.cpp`, integers only, no solver).** Enumerates every labelled N (partition into classes × linear space on the classes), keeps one N per
Aut(AG|S)-orbit, and for each N, each set of tight classes and each choice of f splits the cone of (w,k) into polyhedral pieces on each of which one fixed rule
1 or 2 works; emptiness is decided by an exact integer-pivoting simplex. Overflow and non-exact division abort.

| \|S\| | S type | labelled N | orbits checked | exceptions to rules 1–2 |
|---|---|---|---|---|
| 4 | line + point / no line | 11 / 11 | 5 / 3 | 0 / 0 |
| 5 | one line / two lines | 106 / 106 | 26 / 29 | 0 / 1 |
| 6 | two / three lines | 1,232 / 1,232 | 65 / 265 | 0 / 0 |
| 7 | 5 lines | 22,172 | 2,191 | 0 |
| 8 | 8 lines | 803,583 | 17,719 | 0 |
| 9 | AG(2,3) | 70,820,187 | 169,068 | 0 |

The orbit sizes add up to the labelled counts in every row; the simple part agrees with the numbers of labelled linear spaces 6, 32, 353, 8390, 433039, 50166354
(minus the one-line space; the values for 5 and 6 points were checked by hand, the larger ones are quoted from memory of the OEIS). The single exception (|S| = 5, N with lines 578 and 268 in the labels of the figure (x,y) ↦ 3x+y, 6 common bases) has a WUC: two programs
prove it (`wuc.py`, a cover by 4 saturated simplices; `peel.cpp`). Points of larger supports that peel down to this pair are then covered by the induction in Lemma P.

**Program B (`z3_cubes.py`, independent: z3 over Q, different organisation).** N is *symbolic* (Booleans for parallel pairs and collinear triples) together with p; cubes fix the
position of two critical N-lines (or of the only one), up to symmetry. The query "no rule-1 base", with rule-2 mixtures added lazily, must become unsat.
**All jobs unsat:** |S| = 4, 5, 6, 7, 8, 9: 2, 280, 1,776, 4,698, 6,290, 3,856 jobs. One job (|S| = 9, no. 3669) timed out and was finished after splitting it by which AG line is critical
(14 sub-jobs, all unsat, `z3_split.py`). B also meets exactly one exceptional N, the same as A. Both programs were written in this session and share rules 1–2 (proved in §2), but no code.

**Controls.** The same Program A with M1 = M(K₄) reports exactly 6 exceptional N (up to symmetry): the opposite-pairs partition matroid and five others that contain an opposite pair as
a class. `wuc.py` (exact) shows that all six really fail WUC. Program B with M(K₄) in place of AG(2,3) (`ctl_z3.py`) also stops at an N
that fails WUC.

## 4. What the proof uses, and rank 3 in general
- SBO of N is **not** used. On the AG side only the line set enters: AG(2,3) is simple and any 6 points span at most 3 full lines, so no restriction is M(K₄) (4 lines on 6 points).
  That is where a proof covering M(K₄) × opposite pairs breaks: there rule 1 and 2 fail at the centroid.
- **All rank-3 pairs on n ≤ 7 elements (EXACT; `verif` on every isomorphism type of M1 against every labelled N, exceptions re-tested with `peel`).** Loopless types: 3, 9, 25, 70 for n = 4, 5, 6, 7.
  1. SBO × SBO: WUC holds always.
  2. M1 **simple** and SBO, N arbitrary: WUC holds always.
  3. Failures occur only when one side is not SBO (n = 6: only M(K₄); n = 7: 438 exceptional pairs up to Aut(M1), each with a non-SBO side; "failure" at n = 7 means no saturated simplex through an exact p was found
     in 200,000 random pivots, so these are not certified).
- **Conjecture R3.** If M1 is a simple rank-3 SBO matroid, then WUC holds for M1 × N for every matroid N, on any number of elements. (Simplicity is needed: pairs × M(K₄).)
- The other dense rank-3 matroids of vconj_REPORT §3 on 9 elements were not run against all N (small automorphism groups make it about 10² times longer). AG(2,3) minus a point is included in (a).

## 5. Beyond rank 3: an exact prover for single pairs, and pairs in the open window
`peel.cpp` proves WUC for one given pair of matroids of any rank (rules 1, 2, 1′, 3, all supports, all contractions, exact integers). It is point-free: the output WUC-PROVED covers every
real point of every face, so affine ICP in every degree. About 0.5 s for n = 9, r = 4 and 2 s for n = 10. Results are **EXACT** but rest on this one program.

| family | n, r | pairs | result |
|---|---|---|---|
| AG(2,3) × every relabelled AG(2,3) (9 double cosets; also covered by Theorem 1) | 9, 3 | 9 | all proved |
| C9 × every relabelled C9; C9 = free coextension of AG(2,3) minus a point (118 bases, strictly SBO) | 9, 4 | 180 = all labellings | all proved |
| C10 × every relabelled C10; C10 = free coextension of AG(2,3) (198 bases, strictly SBO, **not GC**) | 10, 4 | 35 = all labellings | all proved |
| C10 × random transversal (60) and random sparse paving SBO (60) | 10, 4 | 120 | all proved |
| free coextension of C9 (244 bases, strictly SBO) × random relabelling | 10, 5 | 72 | all proved |
| AG(2,3) ⊕ U(1,2) (strictly SBO, **not GC**) × random relabelling | 11, 4 | 12 | all proved |
| random sparse paving SBO × {sparse paving SBO, transversal, dual transversal, partition} | 9, 4 | 150 | all proved |
| same | 10, 5 | 260 | all proved |
| same | 11, 5 | 60 | all proved |
| old hard pairs: cand15, cand15b, Example B, **vfail1, vfail2** (where Conjecture V fails) | 8–12 | 5 | all proved |

- C10 is not GC because GC passes to contractions and C10/x = AG(2,3). So C10 × C10 (all labellings) is a complete family **inside the open window** with a non-GC, non-gammoid matroid on both
  sides. That C9 is non-GC is only evidence (its contraction AG(2,3) minus a point is one of the "stuck" matroids of vconj §3).
- Controls that fail, as they must: M(K₄) × pairs; the same ⊕ U(1,3) on both sides (n = 9); AG(3,2) × four pairs.
- Independent cross-check (**SAMPLING**, `pointcheck.py`, separate code, final simplices verified exactly): 90 random points on C9 pairs, 25 on C10 pairs, 245 on the random (10,5) and (11,5) pairs, 0 uncovered; the three failing controls: 15 of 15 uncovered.
- Forty random pairs with a non-SBO sparse paving side (n = 9, r = 4) were also all proved, so random pairs are weak tests; the structured controls are the meaningful ones.

## 6. Not needed / not done
- Steps 1–3 of the plan (uncovered region U, minimal N, the split-vertex argument) became unnecessary: Theorem 1 covers all p and all N directly.
- **Lemma SS is not proved here** for AG(2,3) pairs. The route is peeling, which gives WUC without a split vertex of index 1.
- No failure of WUC or ICP for an SBO pair was found anywhere.

## 7. Open
- A hand proof of Theorem 1 (rank_three.md contains most of the needed case analysis for SBO N), and Conjecture R3.
- The general conjecture for rank and corank ≥ 4. The rules give no uniform argument there.
  An observation worth following up: **rule 3 was never needed** for an SBO pair, so rules 1, 2, 1′
  sufficed at every real point of every SBO pair above, including all rank-3 SBO pairs on ≤ 7 elements (EXACT). **Conjecture Peel.** For SBO pairs, at every non-vertex p rule 2 or rule 1′ applies
  (rule 1 is a case of 1′). This is a purely combinatorial statement with no lattice index; it would settle GR Question 1.
- A second, independent program for the families of §5 (n ≥ 9, rank ≥ 4).
