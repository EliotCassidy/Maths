# Lemma SS counterexample search (ssce) — report (written incrementally)

Working directory: `/private/tmp/claude-501/s/818939804822/scratchpad/w4`. Key scripts copied to `code/ssce/`.
All claims are labelled **EXACT** (rational/integer arithmetic or z3 over the rationals) or **SAMPLING** (floating point
membership tests at random points; indices are always exact integers).

## 0. Conventions

- For a full-dimensional 0/1 polytope Q = conv V ⊆ [0,1]^d and a cube coordinate e, a *full-dim join* at e is a pair of faces
  (G0 ⊆ Q∩{x_e=0}, G1 ⊆ Q∩{x_e=1}) with dim G0 + dim G1 = d − 1 and independent tangent spaces; its *index* is
  δ(H0 ∪ H1)/(δ(H0)δ(H1)) (gcd of maximal minors). Coordinate e *fails* at p if p lies in no good (index-1) join at e.
  By ssproof Prop. 4 (closedness) only full-dim joins matter, and the set where e fails is open.
- A **Lemma SS counterexample** in Q needs a point p ∈ int Q at which *every* coordinate fails ("maxsim = d").
- `fails[e]` = number of sampled points where e fails; `maxsim` = max over sampled points of the number of
  simultaneously failing coordinates.

## 1. The dimension-5 sweep (SAMPLING), finished

Input: `idp5.txt`, 150,859 masks. Provenance (re-checked by me): `pm1.cpp` enumerates the 1,226,525 orbits (under the
hyperoctahedral group B_5) of full-dimensional subsets of {0,1}^5 and keeps the 193,189 whose convex hull has **only
{0,±1} facet normals** (`pm1_5.txt`); `idpf64.cpp` keeps the IDP ones (k-normal for k ≤ 4 = d−1). I re-tested the
42,330 rejected masks with an independent exact filter using the true facets (`idpff.cpp` + `mkfac.py`): **0** of them
is IDP, and 3,000 accepted masks all pass, so idp5.txt is exactly the set of IDP classes with {0,±1} facets.
(Calibration of `idpff` in dim 4: it finds exactly the 303 IDP classes of dim4_REPORT; the w4 file `idp4.txt` has only
the 233 with {0,±1} facets — the other 70 have a facet such as (1,1,1,2).)

Run: `evalpm.py 5 3000 <part> 9 idp5.txt`, 9 shards, all printed `DONE` (16,763 + 8×16,762 = 150,859 masks;
≈13,100 s each). Per mask 3,000 points (half Dirichlet(0.4), half Dirichlet(1.0) mixtures of vertices, pulled 1% to
the barycentre). Output: `code/ssce/ev5_all.txt` (a mask is printed iff maxsim ≥ 2 or every coordinate fails somewhere).

Results:

| quantity | value |
|---|---|
| masks with maxsim ≤ 1 (never two coordinates failing at one sampled point) | 150,708 |
| masks with maxsim = 2 | 146 |
| masks with maxsim = 3 | 4 |
| masks with maxsim ≥ 4 | **0** (no `VERIFY` line) |
| masks where every coordinate fails at *some* sampled point | 6: 25335678, 440027, 441814, 7060801, 7060811, 7060805 (all have maxsim ≤ 2) |

**EXACT re-check of the 6 extreme masks** (`z3full.py`, z3 over the rationals, exact facets and exact indices): for each,
"∃ p ∈ int Q failing at all 5 coordinates" is **unsat**. Positive control: the non-IDP mask 1771476585 gives sat, with
witness p = (16/31, 1/2, 15/31, 16/31, 67/186).

**Coverage caveat.** By dim4_REPORT Lemmas 1–3 every 5-dim Q ∈ 𝒞 maps by a unimodular cotree chart to a 5-dim IDP 0/1
polytope, and splits at chart coordinates are transported. That the chart image has only {0,±1} facet normals is
**not proved**. EMPIRICAL support (exact facets): 0 of 51,534 faces (dims 3–7) of Example D and of random
sparse-paving pairs on 7–9 elements have a facet normal with an entry of absolute value ≥ 2 in chart coordinates
(`testfac2.py`); the weaker "{0,±1}-cut vertex set" property held on 203,919 faces (`testpm*.py`). Also, only
cube-coordinate splits are tested; a face of 𝒞 has at least these splits available, so the test is conservative.

## 2. Exact dimension-5 checks (EXACT, partial)

`exact5.py` + `z3full.py`: for a mask, a coordinate with no bad full-dim join never fails; otherwise z3 (linear real
arithmetic, exact rational facets) decides "∃ p ∈ int Q failing at all 5 coordinates" (p must avoid every closed good
full-dim join at every e; hint: p in the open interior of some bad join at each e, valid since fail sets are open).

- All 151 masks printed by the sweep (maxsim ≥ 2 or all coordinates failing somewhere): 150 decided **unsat**, 1 trivial
  (a coordinate without bad joins). (`code/ssce/ex5_printed_z3.txt`)
- The first 94 candidate masks of the full list in order (the largest, 27–32 vertices): all **unsat**
  (`code/ssce/ex5_partial_z3.txt`). A complete exact sweep costs ≈2–6 s per mask in Python/z3 (≈1.5 s of it is exact join
  enumeration) and most masks have bad joins at every coordinate, so it was not completed (≈20 CPU-hours).
- So: no Lemma SS counterexample among 5-dim {0,±1}-cut IDP 0/1 polytopes, by sampling over all 150,859 classes and
  exactly for every class where sampling saw ≥ 2 simultaneous failures.

## 3. Products (direct sums): a structural remark and a test

**Remark (EXACT, elementary).** For Q = R × R′ (direct sum of two SBO pairs; Q ∈ 𝒞) and a coordinate e of the R-factor,
p = (r, r′), t = r_e:

  D_Q(p) = D^R_e(r) × S^{R′}_t(r′),  where  S_t(r′) = {(b0,b1) ∈ R′×R′ : (1−t)b0 + t b1 = r′}

is a *generalised (Minkowski) split* with no coordinate restriction. Vertices of D_Q are products of vertices, the
lattices split as direct sums, so e works at p iff D^R_e(r) has a good vertex **and** S^{R′}_t(r′) has a good vertex.
Hence Lemma SS can fail on a product even if it holds on both factors, if S_t is "all bad" for the relevant t's.
On the other hand WUC (and ICP) pass to products (staircase triangulation of σ×τ is unimodular for the product
lattice Λ(σ)×Λ(τ) = Z ∩ span(σ×τ)), so **a product can never be a counterexample to the conjecture**, only to Lemma SS.

**Test (SAMPLING, `gensplit.py`, `gsscan.py`).** For all 233 IDP {0,±1}-cut polytopes R′ of the 4-cube, 400 random
(r′, t) each: S_t(r′) always had a good vertex (vertices = pairs of faces (B0,B1), T0∩T1 = 0, dim B0 + dim B1 = 4,
index exact). So products with ≤4-dim factors give nothing new (consistent with the dim-5 sweep, which contains all
products of lower-dimensional {0,±1}-cut IDP polytopes).

## 4. Searches in dimension ≥ 6 (SAMPLING unless stated) — final

All 6-dim searches restrict to IDP 0/1 polytopes with {0,±1} facet normals (supported empirically by §1) and use
cube-coordinate splits. Any point failing at ≥ d−1 coordinates would have been re-verified exactly; **none arose**.
The machine was heavily oversubscribed (load ≈ 85 on 10 cores, other agents' jobs), so throughput was low.

| search | polytopes tested | best maxsim (of 6) |
|---|---|---|
| Example D (`exDs.py`): 6,000 random points, original 10 coordinates and 6-coordinate chart | 1 | **0** (no coordinate ever fails, though index-3/4 vertices exist) |
| symmetric, twisted cyclic x_i→x_{i−1}, x_0→1−x_5, near the centre (`symsearch3.py`) | 27 (complete) | 0 |
| symmetric, C6 + complementation, near the centre | 111 (complete) | 0 |
| symmetric, A4 acting on the 6 edges of a tetrahedron, near the diagonal | 853 (complete) | 1 |
| symmetric, C6 (covers every group containing a 6-cycle), near the diagonal | 2,903 (complete) | 3 |
| symmetric, shift with all flips (conjugate to C6 by flipping alternate coordinates: same 2,903, same result — sanity check) | 2,903 (complete) | 3 |
| symmetric, regular S3 (no 6-cycle), near the diagonal | 3,600 (16,363 of 65,535 orbit unions; stopped) | 0 |
| random cube cuts by {0,±1} halfspaces + deletions (`rand6.py`, 2 seeds) | 13,536 (12,534 trivially fine: some coordinate has no bad join) | 1 |
| class 𝒦, m = 6: random (N)-codes, random + targeted points (`kscan.py`) | ≈300 codes with bad joins at every coordinate | 1 |
| annealing from lifts V×{0,1} of the dim-5 maxsim-3 masks (`anneal7.py`) | ≈3,000 steps per run | 3 (only the inherited 3) |

Symmetric searches test the strongest structured candidates: if a point fixed by a coordinate-transitive group fails at
one coordinate, it fails at all, and an open neighbourhood is a counterexample. They never came close (≤ 3 of 6).
The 7-cube twisted-cyclic search (10 orbits) and 𝒦 at m = 7 were too slow under the load and were stopped with no result.

**Step (3) of the brief was never triggered**: no point with all coordinates failing was found, so there was nothing to
test for pyramids/saturated joins or ICP. The tool for it is ready and tested (`joincheck.py`): exact Lemma SS status, all
saturated joins of ssproof Theorem 12 (all dimensions, incl. pyramids), a saturated simplex containing p, exhaustive ICP at
w = kp. Control: at the non-IDP 5-cube mask 1771476585, p = (16/31, 1/2, 15/31, 16/31, 67/186), every coordinate fails,
269 joins contain p, **none saturated**, no saturated simplex contains p; ICP at k = 186 still holds at that w.

## 5. Additional exact facts (dim 5)

- maxsim 3 is attained exactly: mask 26711838 at p = (50/99, 625/1584, 65/176, 199/528, 199/528) (coordinates 0,1,2 bad,
  3,4 good) and mask 132184191 at p = (253/420, 17/28, 509/840, 331/840, 167/280) (2,3,4 bad), via z3 + `exact.status`.
- **No 4 simultaneous failures** (z3, all five 4-subsets of coordinates: 50 queries, all unsat) for the 10 most extreme
  masks: the 4 maxsim-3 masks 26711838, 26711870, 26711934, 132184191 and the 6 "every coordinate fails somewhere"
  masks 25335678, 440027, 441814, 7060801, 7060811, 7060805 (`four5.py`, `logs/four5.txt`).

## 6. Conclusions

1. **No counterexample** to Lemma SS was found, hence nothing that could disprove the Gijswijt–Regts conjecture.
2. **Dimension 5 (sampling over all 150,859 IDP classes with {0,±1} facets; exact on the extremes):** at most 3 of the 5
   coordinates fail at any point, and exactly 3 does occur. A complete exact dim-5 certificate is a ≈20 CPU-hour z3 job
   with `exact5.py` (not run; 244 masks done exactly, all unsat).
3. **Dimension 6 (sampling only):** best maxsim 3 of 6 in every search, including all C6-symmetric polytopes.
   The gap d − maxsim grows from 2 (d = 5) to 3 (d = 6) in what was sampled, which supports Lemma SS (weak evidence: sampling).
4. **Products** cannot be conjecture counterexamples: WUC and ICP pass to products. They can only break Lemma SS, through
   all-bad generalised splits S_t, and none was seen in dim ≤ 4.
5. Open points worth recording: (i) a proof that cotree-chart images of faces of 𝒞 have {0,±1} facet normals, which would
   make the dim-5 sweep complete for 𝒞 (empirically true on 51,534 faces); (ii) the full exact dim-5 z3 sweep;
   (iii) the w4 file `idp4.txt` misses 70 of the 303 dim-4 IDP classes (those with a non-{0,±1} facet). That does not
   affect dim4_REPORT, which used all 303.

Scripts: `code/ssce/` (`evalpm.py`, `fast.py`, `gx.py`, `exact.py`, `jn.cpp`, `z3full.py`, `exact5.py`, `four5.py`,
`chart.py`, `testpm*.py`, `testfac2.py`, `idpff.cpp`, `mkfac.py`, `pm1.cpp`, `closed.cpp`, `idpf64.cpp`, `cmp4.py`,
`gensplit.py`, `gsscan.py`, `symsearch3.py`, `line.py`, `kscan.py`, `tsamp.py`, `rand6.py`, `anneal6.py`, `anneal7.py`,
`exDs.py`, `joincheck.py`, `icp.py`); outputs in `code/ssce/` and `code/ssce/logs/`. To run them, copy back next to
`jn`/`idpf2` built from `jn.cpp`/`idpf64.cpp` (paths are hard-coded to the w4 scratch directory).
