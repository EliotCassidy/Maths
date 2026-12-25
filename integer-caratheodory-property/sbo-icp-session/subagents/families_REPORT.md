# Families stress test of Lemma SS, R2s and Conjecture J (families agent) — written incrementally

Work dir: `/private/tmp/claude-501/s/818939804822/scratchpad/w10`; scripts copied to `code/families/`.
Labels: **SAMPLING** = floating-point point containment (tolerance 1e-9, closed sets) at random points, with exact
integer face lattices, joins and indices; **EXACT** = Fractions / z3 over the rationals only.

## 0. Tools (new, written for this run)

- `fam.cpp` (C++). Input: a 0/1 vertex set V ⊂ {0,1}^E in a unimodular lattice chart (from `gpoly.Chart`) and the exact,
  complete facet list (from `gpoly.facets_full`). It builds the exact face lattice (bitsets), all full-dimensional
  **split joins at every element e ∈ E** (not only chart coordinates: slices x_e = 0 / x_e = 1 for every e), and their
  exact indices |det(D0, D1, g1−g0)| / (δ(D0)δ(D1)) (δ = gcd of maximal minors; integer arithmetic). At each query point:
  - (i) **PY**: for every vertex v, first exit facet of the ray v→p; good if a tied exit facet has lattice distance 1 from v;
  - (ii) **SS**: per fractional e, 'G' if some index-1 split join at e contains p, 'B' if only bad ones, '0' if none
    (the last must never occur at an interior point — it is a built-in consistency check);
  - (iii) **R2s**: Φ0 = facets of minimal lattice slack at p (ties kept). `R2any`: some good split join containing p has
    a side inside some tied Φ0; `R2all`: this holds for every tied Φ0 (the form checked by z3 in general_REPORT §7);
  - (iv) **J**: only where SS fails, all full-dimensional joins of pairs of faces are searched for a saturated one containing p.
- `famlib.py` (driver + point generators), `mats.py` (matroid generators), `trans.cpp` (transversal bases), `gen.py`,
  `run.py` (random family runs), `anneal.py` (adversarial search inside the families), `exactchk.py` (independent exact
  re-check with gpoly faces, saturated tangent bases and Fractions).
- Calibration (all as expected): Example D — at the general agent's PY-failure witness fam reports PY = 0, SS = 1 (every
  fractional e good), R2s = 1; BGHMW (IDP, no unimodular cover) at its J-witness (27/52, 79/208, 25/52, 245/624, 79/208):
  SS = PY = R2s = J = 0 (all five coordinates 'B'); parity tetrahedron at (½,½,½): everything fails; odd parity class of
  the 5-cube: SS fails at 13/120 random interior points.

- Facets: exact and complete via **Edmonds' theorem**: all candidate inequalities x(S) ≤ r_i(S) (both matroids, all S ⊆ E)
  and x_e ≥ 0, keeping those whose tight vertex set has affine rank d−1 (exact integer rank); converted to primitive chart
  normals. Agreement with gpoly's independent qhull + exact gift-wrapping facets: 61/61 instances and 61/61 random faces
  (identical normals and right-hand sides). Faces use the same candidate list (every facet of a face G is G ∩ a facet of P).
- `zfast.py` (EXACT): join H-descriptions computed in C++ by exact integer generalized cross products (`fam zdump`:
  facets F0′∗G1 and G0∗F1′ of each full-dim join, pyramids {v}∗Φ over distance-1 facets), then z3 over the rationals with
  margin ε > 0 (open uncovered set ⇔ sat, closedness of covered sets as in ssproof Prop. 4). Per element e: "is int Q
  covered by the good split joins at e alone?" (unsat ⇒ e works on all of int Q ⇒ Lemma SS on int Q); full SS query if
  every e fails somewhere; R2s per facet region {Φ has minimal lattice slack}; PY. Validation: Example A — exactly a1, b1
  fail (sat, witnesses re-confirmed 'B' by fam), the other 6 elements unsat, R2s 11/11 unsat, PY unsat; Example D —
  PY **sat** (witness (99/202, 635/1616, 203/404, …)), R2s 22/22 unsat, elements 3 and 8 fail on open sets (witnesses
  re-confirmed by fam), the other 7 non-constant elements unsat. All as in general_REPORT §7.
- Positive control for single-coordinate failure: Example A at p_a = (10/23, 25/43, 20/39, 24/37) — fam gives status
  `BGGGBGGG` (a1 and b1 fail, all other e good), exactly as in split_saturation.md.

## 1. Random family runs (`run.py`) — interim, SAMPLING with exact joins

Instances: n = 9–13, rank 3–6, dim P ∈ [6, 9], ≤ 130 vertices; both matroids strictly SBO (`sbo.cpp`); P plus up to 5
random faces of dim ≥ 5 (two of maximal dimension). Points per P: 300 if P has a bad split join, else 60; per face
120 / 40. Point kinds (equal shares): Dirichlet interior points (α ∈ {0.15,…,2}), points near facets (ε ∈ [0.003, 0.2]),
facet centres pulled inward, w/k (sums of k ≤ 7 random vertices; boundary ones are dropped and counted), and points inside
randomly chosen *bad* split joins (the only places where a coordinate can fail); plus a hill-climb on the number of
failing coordinates from the 5 worst points.

Families: TP = random transversal × generalised partition matroid (blocks of size 1–4, not all pairs, capacities between
1 and |block|−1); GP = gammoid (restriction of a strict gammoid on n+1…n+4 vertices) × partition; TT, GT, GG =
transversal/gammoid pairs; LS = laminar (random laminar family with capacities, half of them dualised) × general SBO
(transversal, gammoid, cotransversal, sparse-paving SBO, or a minor of the Example D / PY-failure matroids);
ST = (truncation of) a direct sum of two pieces from {T, G, coT, L, coL, SP, U} × {P, T, G, L, ST}.

| family | instances | dim 6/7/8/9 | P with a bad split join | max index | split joins (bad) | points on P | points on faces (faces tested) | SS fails | PY fails | R2any fails | R2all fails | max # failing e at a point |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TP transversal × partition | 80 | 36/30/11/3 | 11 | 3 | 1.75M (8,739) | 5,331 | 10,540 (800) | 0 | 0 | 0 | 0 | 0 |
| GP gammoid × partition | 380 | 175/122/63/20 | 16 | 3 | 9.50M (22,976) | 17,938 | 50,172 (3,800) | 0 | 0 | 0 | 0 | 0 |
| TT transversal × transversal | 62 | 13/17/24/8 | 23 | 4 | 14.7M (78,835) | 7,272 | 9,505 (620) | 0 | 0 | 0 | 0 | 0 |
| GT gammoid × transversal | 240 | 47/71/76/46 | 36 | 3 | 56.1M (65,695) | 16,722 | 33,221 (2,400) | 0 | 0 | 0 | 0 | 0 |
| GG gammoid × gammoid | 40 | 8/8/14/10 | 9 | 3 | 14.9M (30,178) | 3,456 | 5,828 (400) | 0 | 0 | 0 | 0 | 0 |
| LS (co)laminar × general SBO | 85 | 22/26/18/19 | 16 | 2 | 12.8M (29,558) | 6,583 | 11,645 (850) | 0 | 0 | 0 | 0 | 0 |
| ST sums / truncations | 280 | 67/79/80/54 | 11 | 2 | 23.7M (5,036) | 12,693 | 35,544 (2,800) | 0 | 0 | 0 | 0 | 0 |
| ST2 truncations of Example-D-type sums | 150 | 43/42/39/26 | 39 | 4 | 29.4M (180,049) | 13,821 | 21,502 (1,500) | 0 | 0 | 0 | 0 | 0 |
| **total** | **1,317** | | **161** | | | **83,816** | **177,957 (13,170)** | **0** | **0** | **0** | **0** | **0** |

All 2 × 1,317 matroids passed the strict two-sided SBO brute force (0 notSBO; this includes all ST truncations and all 150 ST2 truncations of Example-D-type sums). The built-in
consistency check (a fractional e at an interior point lying in no full-dim split join, status '0') never fired.
Skipped draws (dimension outside 6–9, < 7 common bases, > 130 vertices) are logged in `out/*.jsonl` summary lines.

**Sampling power (calibration, `calibA2.py`, 3,000 points each with the same generators).** Fraction of sampled points
at which at least one coordinate fails, on instances where exact z3 shows failing coordinates: Example A 129/2633
(mixed kinds) and 296/2999 (inside bad joins); Example B 32/2758 and 48/2999; **Example D 0/2649 and 1/3000**, although
z3 shows that elements 3 and 8 fail on open sets. So in dimension ≥ 6 "no failing coordinate seen" at a few hundred
sampled points is weak evidence; the exact per-element z3 analysis (§3) is the informative test.

## 2. Doubled instances and truncations

**Doubled instances** (`dbl.py`). N = M1 ⊕ M2* on 2n elements with the partition into pairs {e, e′}. Its common bases are
S ∪ (E∖S)′ for S a common basis of (M1, M2), so the polytope is lattice-affinely the same, with x_{e′} = 1 − x_e; in
particular the doubled instance carries *no new information* for SS/R2s/PY/J (the coordinate splits at e and e′ are the
same splits). Computed from scratch (bases of N, Edmonds facets of (N, pairs)) as a consistency check on 6 TT
instances with bad split joins (dims 6–9): identical dimension, vertex count and facet count; per-element split-join
counts equal at e and e′ and equal to those of (M1, M2); index histograms exactly doubled; 1,200 corresponding points
with **0 mismatches** in SS/PY/R2any/R2all/per-element status. (SBO of N follows from closure of SBO under duality and
direct sums; the strict brute-force check is too slow at 2n ≈ 20 elements and was not run.)

**Truncations** (`t_trunc.py`). All truncations T_k of the six Example D / PY-failure matroids (n = 9, 10; ranks 4, 5;
every k ≥ 2) are strictly SBO, and so are 60/60 random truncations T_{r−1}(K ⊕ U or T) of their sums with 2–3-element
uniform/transversal pieces. In the ST family (truncations of sums of T, G, coT, L, coL, SP, U pieces) every generated
matroid was strictly SBO (0 notSBO among 280 ST instances).

## 3. Exact results (EXACT: integer faces/joins/indices, z3 over the rationals)

### 3.1 Whole-polytope WUC certificates by the "all-good element" criterion (`cert.py`)

Criterion: if some element e is non-constant on a face G and **no full-dimensional split join of G at e has index > 1**,
then e works at every point of relint G (closedness, ssproof Prop. 4), so Lemma SS holds on relint G. Applied to P and to
**every** face of dimension ≥ 5 (dimension ≤ 4: dim4_REPORT), this certifies Lemma SS on all faces, hence a WUC of P and
the affine ICP in every degree (Theorem 1).

| run | instances | faces of dim ≥ 5 checked | faces passing | instances fully certified |
|---|---|---|---|---|
| cert_A: TP_1 + GP_1 (all) | 160 (dims 6/7/8/9: 80/57/18/5) | 21,896 | 21,883 | **157** |
| cert_B: TT, GT, GG, LS, ST (first 27, then stopped) | 27 (6/7/8/9: 6/9/8/4) | 20,274 | 20,231 | **25** |

So **182 of the 187 instances are certified exactly** by the criterion alone.

cert_A left 13 faces open in 3 instances. The 8 of these faces with dim ≤ 7 and ≤ 45 vertices were queued for z3
(`zopen.py`), and **5 were settled** (dims 5, 5, 6, 6, 7) before I stopped the run. For each settled face:
- a single element's good split joins cover its whole interior;
- R2s holds on all 80 facet regions (all five faces together);
- PY holds.

One of the 3 instances (TP, dim 8, 68 vertices, its only open face of dimension 5) is now fully certified. That makes
**183 instances with an exact WUC, and hence ICP in every degree.**

Still open:
- 3 of the 8 queued faces;
- the two whole polytopes P of dimension 7 (52 vertices) and 9 (68 vertices) in cert_A, and their remaining faces;
- the 43 open faces of cert_B.

They were too large for the z3 time available. None of them is evidence against anything.

### 3.2 Per-element exact analysis (`zfast.py`): does every element e work everywhere?

For each instance, for **every** element e with a bad split join, z3 asks "is int Q covered by the good split joins at e
alone?". Then R2s on every facet region, and PY.

| set | instances (distinct polytopes) | dims | non-constant elements tested | elements failing somewhere | R2s facet regions (unsat / total) | PY |
|---|---|---|---|---|---|---|
| annealed best (`annbest`, highest bad-join fractions found, up to 34 %, max per-element 51 %) | 30 (19) | 6–7 | 287 | **0** | 360 / 360 | holds in all 30 |
| random-run instances with the largest bad fractions (`zsel`, LS, TT, GT, TP, GP) | 8 | 6–7 | 76 | **0** | 120 / 120 | holds in all 8 |
| open faces of cert_A (`zopen`) | 5 faces | 5–7 | 44 | **0** | 80 / 80 | holds in all 5 |
| ST2 (truncations of Example-D-type sums) with the most bad joins (`zsel2`) | 1 | 6 | 10 | **0** | 11 / 11 | holds |

Contrast (same code): Example A has 2 failing elements (a1, b1) and Example D has 2 (elements 3 and 8). In **no** family
instance did a single element fail anywhere. So in these families a stronger statement than Lemma SS held: **every**
non-constant element works at **every** interior point ("SS for all e"). For Example D, this is false.

### 3.3 Cross-validation of fam against independent exact code (`xval.py`)

`exactchk.py` was written independently of fam: faces from gpoly's face lattice, indices |det| with saturated tangent
bases (`gpoly.tangent`), containment by exact Fraction solves. It was run at exact rational points (denominators ≤ 10⁴) of the zsel instances: inside bad joins, in the interior and
near facets. Result: **8 instances, 316 exact points, 0 mismatches** in the per-element status strings, PY, R2any and
R2all.

## 4. Adversarial search inside the families

- `anneal.py` (sampling objective = worst-point fraction of failing elements + bad-join fractions; simulated annealing on
  the presentations: transversal set systems, strict-gammoid digraphs, partition blocks and capacities, laminar families)
  covered TP, GP, TT, GT, GG, LT, LG, cLT and cLG, dims 6–8. It ran about 4,000 logged evaluations (more were unlogged)
  with about 650,000 sampled points. Bad-join fractions rose from about 0.5 % (random) to 34 % overall and 51 % at one
  element, with dim 6–7 and 13–34 vertices. There was **no failing element at any sampled point**, and no PY, R2s or SS
  failure. Every final instance was strictly SBO.
- `anneal2.py` used an **exact objective**: the number of elements failing somewhere, by z3, on dim 6–7 instances with
  ≤ 26 vertices.
  - TP, seed 2: 66 logged evaluations, started from the annealed best. **0 evaluations had any failing element**, and
    0 z3 queries returned unknown.
  - TP, seed 1 (random start): it was stopped early and found nothing.
  - The chain was slow, about 5 min per step at 40 s timeouts, so the other pair types were not run.

## 5. Escalation status (as required by the brief)

- No sampled point anywhere failed Lemma SS: every point had a good split at some e, and in fact at every e.
- No exact z3 query found an open region where even one element fails, let alone all of them.
- So the z3 "all e fail" query, the J search (fam `J` flag; the exact `exactchk.J`) and the exhaustive ICP test at kp
  were **never triggered**. There is no point without a saturated join, and nothing to re-verify.
- R2s (both the any-tie and all-ties forms) and PY never failed at a sampled point. R2s held exactly on all 600+
  facet regions tested by z3, and PY held exactly on all 43+ polytopes tested by z3.
- Note that PY does fail in Example D and the cf pairs. The PY failures there are adversarial, and the random and
  annealed family instances never produced the "broken complete quadrilateral" configuration.

## 6. Conclusions

1. **No counterexample** to Lemma SS, R2s, J or the Gijswijt–Regts conjecture was found in transversal, gammoid,
   partition (non-pair blocks), laminar and colaminar, sum and truncation families, or in doubled instances, in dims 6–9.
   This rests on 1,317 strictly SBO instances, 13,170 faces and about 262,000 sampled points, plus about 650,000 points
   in the adversarial runs.
2. **Exact:** 183 instances (dims 6–9) are certified to have a WUC on every face, hence the affine ICP in every degree,
   by the all-good-element criterion plus z3 on the residual faces. A further 38 hard instances (19 distinct annealed
   polytopes and 8 random ones; dims 6–7) satisfy "every element works everywhere", R2s and PY exactly on the whole
   polytope (faces not all checked).
3. These families are much tamer than the adversarial pairs of earlier reports.
   - Random instances rarely have bad split joins at all: 161 of 1,317 have any.
   - Even after annealing to 30–50 % bad joins, no element ever fails.
   - The sampling statistics alone would be weak evidence: the Example D calibration shows 0–1 hits in 3,000 points
     where z3 finds failing elements. The exact per-element results in §3 carry the weight.
4. **Suggested lemma (unproved, labelled).**
   - *Conjecture F:* for M1 transversal or gammoid and M2 a partition, transversal or gammoid matroid, every
     non-constant element e works at every interior point of every face.
   - Evidence: §3.2 (exact, 0 failing among 363+ element tests on the hardest instances found) and §3.1.
   - Conjecture F would give Lemma SS with a free choice of e for these classes. It fails for general SBO pairs
     (Examples A and D).
5. **Doubled instances** are lattice-affinely identical to the original pair, with identical splits. They were checked
   as a code consistency test (0 mismatches) and add no new cases.
6. **Not done or limits:**
   - Only 27 of the 862 TT/GT/GG/LS/ST/ST2 instances went through the whole-face certificate.
   - The two large open polytopes (dims 7 and 9) and 43 open faces of cert_B were not settled exactly.
   - No dim-8/9 instance was given the per-element z3 analysis (too slow).
   - The exact annealer ran only for TP.
   - SBO of the doubled matroids M1 ⊕ M2* was taken from closure properties, not brute-forced.

## 7. Files

Work dir `/private/tmp/claude-501/s/818939804822/scratchpad/w10`, copied to `code/families/`. The main files are
`fam.cpp`, `famlib.py`, `mats.py`, `gen.py`, `trans.cpp`, `run.py`, `anneal.py`, `anneal2.py`, `cert.py`, `zfast.py`,
`zopen.py`, `exactchk.py`, `xval.py`, `dbl.py`, `t_trunc.py`, `calib*.py`, `summ.py`, `zsum.py`, `sel.py` and
`pickann.py`. Outputs are in `out/*.jsonl` (in w10; per-instance records with bases) and `logs/`. There are no
escalation files: `esc/` is empty.
