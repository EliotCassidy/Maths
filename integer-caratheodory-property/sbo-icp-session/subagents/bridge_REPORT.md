# Bridge agent: "transversal / gammoid" → general SBO (report, written incrementally)

Work dir `/private/tmp/claude-501/s/818939804822/scratchpad/w14`; final scripts in `code/bridge/`.
Labels: **PROVED** (hand proof written out here), **KNOWN** (in the literature, cited), **EXACT** (integer/Fraction/z3
computation), **SAMPLING**, **CONJECTURE**.

## 1. Milestone 1: the "nice families" are already covered by Gijswijt–Regts' own theorem

**KNOWN.** Gijswijt–Regts (JCTB 102 (2012); arXiv:1004.4552), Theorem 6: if P = {x : Ax ≤ b} with A totally unimodular
and b integral, then P **and every projection of P** have the ICP. Their Theorem 11: the intersection of two **gammoid**
base polytopes has the ICP (via flow polytopes). Their Question 1 (the conjecture of this project) is stated for SBO
matroids precisely because gammoids ⊊ SBO.

Consequences for this project:
- Transversal matroids, partition matroids, laminar matroids and truncations of gammoids are gammoids. So the families
  TP, GP, TT, GT, GG (and LS/ST whenever both sides are gammoids) of `families_REPORT.md` lie in a class where affine ICP
  is a theorem. **The families stress test (183/187 certified, "Conjecture F") is therefore not evidence about the open
  part of the conjecture**: it explains *why* those families are tame. The open part is exactly pairs in which at least
  one matroid is SBO but not a gammoid (Examples A, B, D, cf11, cf13 are of this kind; none of the families are).
- The "bridge" asked for is therefore: gammoid pairs (ICP known, flow/TU structure) → SBO pairs (no flow structure).

**PROVED (strengthening to WUC, self-contained; I did not find it stated in GR).** Let P = {f ∈ R^A : Mf = b, 0 ≤ f_a ≤ 1
(a ∈ A′)} with M totally unimodular, b integral, and π : R^A → R^E a coordinate projection. Then every point of Q = π(P)
lies in a saturated simplex with vertices in Q ∩ Z^E (a WUC), hence (Lemma 0) affine ICP in every degree.

*Proof.*
1. (Faces of P are compressed.) Let G be a face of P. Its affine hull is {Mf = b, f_a = c_a (a ∈ Fix G)}, Fix G the bounds
   tight on all of G (implicit equalities of a polyhedron). Every facet of G is G ∩ {f_a = c} for a bound. For a vertex v
   of G not on that facet, f_a(v) = 1 − c; f_a is integral on Z^A ∩ aff G and differs by 1 between v and the facet, so
   v has lattice distance exactly 1 from it. Pyramid induction (ssproof Thm 12 with G₀ = {v}): for f ∈ G take any vertex
   v; f lies on the segment from v to the exit point u on a facet Φ ∌ v; by induction u lies in a unimodular simplex
   σ ⊆ Φ, and conv(v ∪ σ) is unimodular (distance 1). So every point of every face of P lies in a unimodular simplex
   (w.r.t. Z^A ∩ aff G) spanned by vertices of that face.
2. (Fibre vertex.) Given p ∈ Q, the fibre P ∩ π^{-1}(p) is a nonempty polytope; let f be a vertex of it and G the minimal
   face of P containing f. If 0 ≠ g ∈ T(G) ∩ ker π, then f ± εg ∈ G lie in the fibre, so f is not a vertex. Hence π is
   injective on aff G.
3. By step 1, f ∈ Δ = conv(f⁰,…,f^m) ⊆ G unimodular. π(Δ) is a simplex (π injective on aff G) with vertices
   w_i = π(f^i) ∈ Q ∩ {0,1}^E, and it contains p.
4. (Saturation.) Let z ∈ Z^E ∩ span(w_i − w_0). Its unique preimage g ∈ span(f^i − f^0) ⊆ T(G) = ker[M; I_Fix] solves
   [M; I_Fix; I_E] g = (0; 0; z). That matrix is TU (unit rows added to a TU matrix) and has full column rank (step 2),
   so g = K′^{-1}(rhs) for a square nonsingular submatrix K′ with det ±1: g is integral. Unimodularity of Δ gives
   g ∈ Z⟨f^i − f^0⟩, hence z ∈ Z⟨w_i − w_0⟩. ∎

For two gammoids M1, M2 on E the common-base polytope is such a projection: glue the linkage networks of M1 and the
reverse of M2 along arcs c_e (e ∈ E), all node capacities 1, flow value r fixed; x_e = flow on c_e (GR §4). So
**every face of B(M1) ∩ B(M2) for gammoids M1, M2 has a WUC** (faces are again gammoid pairs). This does *not* prove
Conjecture F (that every element works in the Lemma-SS sense): the lifted split vertices map to pairs of polytopes
π(H₀), π(H₁) that need not be faces of Q. (Side remark, PROVED by the same TU argument: every coordinate-split vertex
of a TU 0/1 polytope itself is good, since the decomposition z = u₀ + u₁ along T₀ ⊕ T₁ is the unique solution of a TU
system.)

**What this says about a proof of the general case.** Any argument for SBO pairs must use SBO beyond what gammoids
have: there is no flow lift. SBO non-gammoids (and the "broken complete quadrilateral" configurations of
general_REPORT) are the whole difficulty. All further searches in this report use non-gammoid SBO seeds.

Correction of wording above: I have **not** verified that the matroids of Examples A, B, D, cf11, cf13 are non-gammoids
(there is no cheap gammoid test). What is certain: if both matroids of a pair are gammoids, GR Theorem 11 and the WUC
argument above settle it; so a counterexample must contain a non-gammoid SBO matroid. By doubling, the open core is the
rainbow polytope B(N) ∩ B(pairs) of a single SBO matroid N = M1 ⊕ M2* that is not a gammoid (gammoids are closed under
duality, direct sums and minors, so N is a gammoid iff M1 and M2 are).

**EXACT check of the WUC argument** (`gamwuc.py`): 25 random transversal × transversal pairs (n = 7–11, rank 3–5,
dim Q up to 9, up to 233 common bases), 250 random rational points p ∈ Q. For each: exact fibre vertex f of the flow
polytope, check that π is injective on T(G) (exact rank), pyramid recursion inside G (exact), image simplex: all
vertices common bases, affinely independent, p inside (exact barycentrics), saturated (gcd of maximal minors of the edge
matrix = 1). **250/250 passed; no assertion fired.**

## 2. Tools for Target B (all EXACT)

- `ev.py`: per pair, split groups (elements with the same split up to x ↦ 1−x), per-group z3 query "does the group fail
  on an open set?", and a greedy z3 search for the largest set of groups failing at one common point (`maxsim`); a
  Lemma SS failure is `maxsim = #groups`. Calibration: A (1 of 4 groups fails; maxsim 1), B (4/4 fail somewhere,
  **maxsim 1**), D (2/7, maxsim 1), cf11, cf13a, cf13b, cand15 (0/7). The full Lemma-SS query (all groups at one
  point) on Example D takes 16 s (unsat), so in dim 6 the full query is cheap.
- `sym.py`: permutation symmetry group of the vertex set V; z3 query restricted to the H-fixed subspace with margin ε
  (a sat answer gives an open set of aff Q, hence a genuine failure). Positive control: odd parity class of the 5-cube
  (Aut of order 120): sat at (55/126,…,55/126). On A, B, D, cf11, cf13a, cand15: unsat.
- `gsplit.py` + `gs.cpp`: **generalised splits** S_t(r) = {(b0,b1) ∈ R×R : (1−t)b0 + t b1 = r}. Remark (PROVED,
  elementary, cf. ssce §3): S_t(r) is the coordinate split of the prism R × [0,1] at its new coordinate, and for a product
  R × R′ an element e of R works at (r, r′) iff e works in R at r **and** S^{R′}_{r_e}(r′) has a good vertex. So if no
  SBO polytope has an all-bad S_t, Lemma SS for products reduces to the factors; conversely an all-bad S_t is the only
  way a product can violate Lemma SS (products never violate WUC/ICP). Vertices with B0 = R or B1 = R are always good,
  so all-bad needs r to be "deep" (s_v > max(t,1−t) for every vertex v). z3 query = "open set of r uncovered by
  (1−t)B0 + tB1 over good full-dimensional face pairs". Positive control: parity tetrahedron, sat at t = 1/2 and 1/3.
  Results: Examples A and B at t ∈ {1/2, 1/3, 2/5}: unsat; **Example D (43,678 good pairs) at t = 1/2: unsat**.

## 3. Target A: what SBO gives directly (PROVED, elementary; probably implicit in Davies–McDiarmid)

**Lemma CC (cycle cubes).** Let M1, M2 be SBO, A ≠ B common bases, and σ_i : A∖B → B∖A bijections with
A − X + σ_i(X) ∈ B(M_i) for all X ⊆ A∖B (i = 1, 2). Let π = σ2⁻¹σ1 (a permutation of A∖B) with cycles C_1,…,C_c, and
u_j = χ_{σ1(C_j)} − χ_{C_j}. Then the 2^c points A + Σ_{j∈J} u_j (J ⊆ [c]) are common bases, and
K(A,B) = A + Σ_j [0,1]·u_j is a c-dimensional cube contained in Q, unimodular for Z^E ∩ span{u_j}.

*Proof.* If X is a union of cycles of π then σ2⁻¹σ1(X) = X, i.e. σ1(X) = σ2(X), so A − X + σ1(X) is a base of both
matroids; its indicator is A + Σ_{C_j ⊆ X} u_j. The u_j have pairwise disjoint supports and entries ±1, so a real
combination Σλ_j u_j is integral iff every λ_j is an integer: Z⟨u_j⟩ is saturated, and the cube (staircase-triangulated)
is a union of saturated simplices. ∎

**Corollary CC1 (edges).** If [A,B] is an edge of Q, then for every choice of exchange bijections σ1, σ2 the permutation
σ2⁻¹σ1 is a single cycle. (Otherwise (A+B)/2 is the centre of a ≥ 2-dimensional cube K(A,B) ⊆ Q, but the minimal
face of Q containing (A+B)/2 is the edge.) In particular every edge direction B − A is the alternating ±1 vector of one
cycle; more strongly, *all* SBO bijection pairs for (A,B) agree up to a cyclic relabelling.

**Corollary CC2.** Every point of Q of the form (A+B)/2, and more generally every point of ⋃_{A,B} K(A,B), lies in a
saturated simplex of common bases. (This is where SBO is used in IDP proofs; it is far from a cover: a unimodular
triangle has K(A,B) = edges only.)

These are the only SBO-specific tools I could make work by hand. A proof of Lemma SS / J would have to turn the cube
structure of Lemma CC into control of the face lattices of the slices F0, F1 — I found no way to do this (see §6).

## 4. Target B results (interim; all EXACT unless stated)

**4.1 Which "extreme" 0/1 polytopes are SBO common-base polytopes?** (`realize14.py`: z3 SAT over all rank-k subsets of
{a_i,b_i} for the basis-exchange axiom with the rainbow bases fixed to V, plus lazy (CEGAR) strict two-sided SBO
constraints from `./sbo`; unsat = no SBO matroid N of rank k on 2k elements has rainbow polytope conv V. Positive
controls: Examples A, B at k = 4 are realised.) Applied to all **151** dimension-5 masks flagged by the ssce sweep (every
mask where sampling saw ≥ 2 simultaneously failing coordinates, including the 4 with maxsim 3 and the 6 "every coordinate
fails somewhere" masks):
- **123 are not rainbow polytopes of any SBO matroid** (122 not of any matroid at all; mask 132184191 is a matroid
  polytope but not SBO);
- **28 are realised by SBO matroids** (independently re-checked: matroid axioms in Python and strict `./sbo`);
- exact maxsim (z3 Optimize: max # coordinates failing at one point, `maxsim.py`) of the 28 realised ones: **exactly 2
  of 5 for all 28** (`r5max_all.log`). All four maxsim-3 masks of ssce are among the non-realisable ones.
- Caveat: a 5-dimensional face of 𝒞 is always lattice-equivalent to *some* rainbow polytope (doubling), but possibly on
  more than 5 pairs; so "not realisable on 5 pairs" does not prove "not in 𝒞".

**4.2 Generalised splits.** `gsplit.py` at t ∈ {1/2, 1/3, 2/5, 3/7} on the realised maxsim-2 polytope 2025231: unsat
(every S_t(r) has a good vertex). Together with A, B (3 values of t) and Example D (t = 1/2) — no all-bad generalised split
was found in any SBO polytope. So no product counterexample to Lemma SS is available from these factors.

**4.3 Adversarial annealing (exact objective).** Objective = 10·maxsim/#groups + 3·(#groups failing somewhere)/#groups +
bad-join fraction, with maxsim computed exactly by z3 Optimize (`maxsim.py`, 26 s on Example D) and per-group failure by
z3; every matroid strictly SBO (`./sbo`) after every move. 494 exact evaluations in all (dims 5–9, mostly 6–7):

| run | start | moves | best (maxsim / #groups, #groups failing somewhere, dim) |
|---|---|---|---|
| `anneal14`, `anneal14b` | Example D, cf13a | relabel M1/M2, principal-extension re-placement, CH relaxation | 1/8, 3, dim 7 |
| `anneal14c` | sweep pair (cf13a.1*, π cf13a.1*) | same | 2/6, 4, dim 6 |
| `sweep.py` | random (M, πM′) from a 201-matroid pool (A, D, cf11, cf13a/b, cand15, duals, single-element minors, truncations) | short climbs over π | nfail 2/7; full SS query unsat |
| `glue.py` | parallel connections / 2-sums of pieces (A, B, realised dim-5 pairs, faces of D, cf11, cf13a), n = 14 | — | 0 failing groups in every evaluated glue (dims 7–8) |
| `anneal14d/f` (M2 = pairs fixed, moves on N only) | prism R × [0,1] over the realised maxsim-2 polytope 2025231 | relabel/extension/relaxation/tightening of N | **3/6, 4 of 6 failing somewhere, dim 6** |
| `anneal14e` | prism over that dim-6 state (dim 7, 58 vertices) | same | 3/7 |

**Best instance (EXACT, verified twice).** `out/annd_prism-2025231_7.jsonl`, step 23: N strictly SBO of rank 6 on
{a_i = i, b_i = 6+i}, M2 = pairs, dim Q = 6, 29 common bases, groups = the 6 cube coordinates. Coordinates 2,3,4,5 each
fail on an open set; at x = (97/212, 101/212, 113/212, 97/212, 111/212, 103/212; 1 − these) coordinates 3, 4, 5 fail
simultaneously and 0, 1, 2 are good. Independent re-check (`verify14.py`): pure-Python strict SBO test
(`code/sbo_strict.py`) on both matroids: SBO; Fraction-only split status (gpoly faces, `exactchk.Exact`, no fam/z3):
`GGGBBB` — exactly as z3 says. Anatomy (`anat14.py`): the failing coordinates have **only** bad split joins through x,
of index 2 and 3 (so mixed mod-2/mod-3 obstructions coexist), and (PY) holds at x with 21 good apexes, so Conjecture J
holds there. Its prism (dim 7) has maxsim 3/7, as predicted by §4.2 (the prism coordinate never fails).

So the best simultaneous failure found for SBO pairs is **3 of 6** in dimension 6 (2 of 5 for every SBO-realised flagged
dimension-5 rainbow polytope; 1 of 4 for Examples A and B); the gap d − maxsim never fell below 3 in d = 6, 7. **Lemma SS never failed, so J and the
ICP test at kp were never triggered** (no `esc/` file was written).

## 5. Target A: status

**Proved here (by hand, written out above):**
1. *TU-lift WUC theorem* (§1): every coordinate projection of a 0/1 polytope {Mf = b, 0 ≤ f ≤ 1}, M TU, has a weak
   unimodular cover. Hence every face of B(M1) ∩ B(M2) with M1, M2 gammoids (in particular transversal, partition,
   laminar, truncations of these) has a WUC. The ICP part is GR 2012, Thm 6 / Thm 11 (KNOWN). Checked exactly on 250
   points of 25 transversal pairs.
2. *Side remark:* every coordinate-split vertex of a TU 0/1 polytope itself is good (unique TU solution). It does not
   transfer to the projection Q, because the lifted pair (H₀, H₁) maps to polytopes that need not be faces of Q — and,
   consistently, bad split joins do occur in gammoid pairs (families_REPORT).
3. *Product reduction* (§2): for Q = R × R′ and e ∈ R, D_Q(p) = D^R_e(r) × S_{r_e}(r′), so Lemma SS on products holds
   whenever it holds on the factors **and** no generalised split S_t is all-bad; an all-bad S_t is the only way a
   product could break Lemma SS (never ICP).
4. *Lemma CC* and *Corollary CC1* (§3): SBO gives a unimodular "cycle cube" of common bases between any two common
   bases; edges of Q are single exchange cycles.

**Not proved:** Lemma SS, R2s, Conjecture J, or Conjecture F (even for gammoid pairs). I tried to turn the cycle-cube
structure into a repair of bad split vertices (a bad vertex (G₀,G₁) has a common mod-ℓ flow y on W; exchange cycles
through supp y between vertices of G₀ and G₁ would give new faces) but could not control which faces of F₀, F₁ the new
points land in; the lifted-flow argument of §1 is exactly what replaces this for gammoids, and nothing analogous exists
for SBO non-gammoids. The data (§4) show that failing coordinates in SBO pairs carry obstructions of index 2 and 3 at
the same point, so a proof cannot be a parity (mod-2) argument alone.

## 6. Conjectures and open points (labelled; none used in a proof)

- **Conjecture S (generalised splits).** For every Q ∈ 𝒞, r ∈ relint Q and t ∈ (0,1), S_t(r) has a good vertex.
  Evidence (EXACT): A, B (t = 1/2, 1/3, 2/5), Example D (t = 1/2), the realised dim-5 SBO polytope 2025231
  (t = 1/2, 1/3, 2/5, 3/7, 1/4). It would make Lemma SS stable under products.
- **Gap observation (EXACT, not a theorem):** for SBO pairs, the maximal number of split groups failing at one point was
  1 (dim 4, Examples A/B), 2 (dim 5, all 28 SBO-realised flagged masks), 3 (dim 6), 3 (dim 7); never ≥ d − 2.
- **Where to look next for a counterexample:** non-gammoid SBO N whose rainbow polytopes have maxsim ≥ 3 in dim 6
  (the instance of §4.3 is a seed); exhaustive SBO realisation of dim-6 masks is out of reach (C(12,6) = 924 SAT
  variables per mask is fine, but the mask list is not).
- The open core of the Gijswijt–Regts question is precisely pairs containing a non-gammoid SBO matroid (§1).

## 7. Files (`code/bridge/`)

`ev.py` (per-group failure, greedy maxsim), `maxsim.py` (exact maxsim, z3 Optimize), `sym.py`/`sym_ctrl.py` (symmetric
fixed-point query + control), `gs.cpp`/`gsplit.py`/`gs_ctrl.py` (generalised splits + control), `realize14.py`,
`r5max.py`, `masks5.txt` (SBO realisation of the 151 flagged dim-5 masks), `mops.py` (matroid operations), `pool.py`,
`sweep.py`, `anneal14*.py`, `glue.py`, `seeds.py`, `prism2.py`, `verify14.py` (independent re-check), `anat14.py`,
`gamwuc.py` (exact check of §1), `logs/` (realisation, maxsim, gsplit, verification outputs). Full run outputs
(`out/*.jsonl`, with all bases) are in the w14 scratch dir.
