# caps2: hand proof of Lemmas A‴ and B‴ (Conjecture C1) — report

(Work dir `scratchpad/w15`; final scripts in `code/caps2/`. Setting and notation: `caps_REPORT.md` §0, §4.1, §5.)

**Status: final.** Conjecture C1 is **PROVED** for every relevant spec (all |E|), by a short hand proof (§2, §3).
Together with Lemma 5.1 and Theorem 5.2 of caps_REPORT, this makes target (2) independent of the |E| ≤ 12 computation (§5).
The proof also explains *exactly* why A‴ fails in the non-relevant specs (§2.4).

## 0. Setting and the one inequality that is needed

E = ⊔_j S_j, |S_j| = s_j, capacities c_j ≥ 1 with s_j ≥ 2c_j, r = Σc_j. All four sets x, x′, w, u below are M₂-bases
(|·∩S_j| = c_j). p ∈ ΠΔ(c_j,S_j) (closed box suffices: interiority and s > 0 are never used). s_x = p(E∖x) − 1.
m_v = min(p_e (e∈v), 1−p_e (e∉v)) ≥ 0. Capture of v by x: d = |v∖x| ≥ 3 and s_x < (d−1)m_v.

Write μ = m_w, μ′ = m_u, M = max(μ,μ′), t = 1 − μ − μ′.

**Fact 0 (PROVED).** If w ∩ u = ∅ and w ≠ ∅ then t ≥ 0. *Proof.* Take e ∈ w; e ∉ u, so μ ≤ p_e and μ′ ≤ 1 − p_e. ∎

**Element types.** For a pair of bases (x, y): A = x∩y, B = x∖y, B′ = y∖x, C = E∖(x∪y); for (w,u): w, u, R = E∖(w∪u).
Subscripts: A_w = |A∩w|, B′_u = |B′∩u| etc.; a subscript j restricts to block S_j. δ = |B| = |B′|, b_j = |B_j| = |B′_j|,
a_j = |A_j|, so c_j = a_j + b_j.

**Lemma 1 (block identity and two block bounds; PROVED).** For every block j put σ_j = p(S_j∖x_j) + p(S_j∖y_j). Then
s_x + s_y = Σ_j σ_j − 2, and

 (I) σ_j = b_j + Σ_{e∈A_j}(1−p_e) + Σ_{e∈C_j} p_e ≥ b_j + μ′A_{w,j} + μA_{u,j} + M·A_{R,j} + μC_{w,j} + μ′C_{u,j};

 (III) σ_j = p(B_j) + p(B′_j) + 2p(C_j) ≥ μ(B_{w,j} + B′_{w,j} + 2C_{w,j}) + μ′(B_{u,j} + B′_{u,j} + 2C_{u,j}).

*Proof.* p(S_j) = c_j = |x_j| gives p(S_j∖x_j) = Σ_{e∈x_j}(1−p_e) = Σ_{A_j}(1−p) + Σ_{B_j}(1−p); and
p(S_j∖y_j) = p(B_j) + p(C_j). Adding, the B_j terms give b_j: this is (I) as an identity. (III) is the definition
of σ_j. The bounds use only the definition of m_w, m_u and w∩u = ∅: for e ∈ A∩w, e ∉ u so 1−p_e ≥ μ′; for e ∈ A∩u,
1−p_e ≥ μ; for e ∈ A∩R, 1−p_e ≥ max(μ,μ′); for e ∈ w, p_e ≥ μ; for e ∈ u, p_e ≥ μ′; p ≥ 0 elsewhere. ∎

((I) summed over all blocks is the identity of caps Lemma 5.3. The new ingredients are Fact 0 — Lemma 5.3 bounded each
term by 1 separately and lost exactly this — and, in one exceptional pattern, (III) in a single block.)

Both lemmas follow from the **sum inequality** (exact computations in §4 show that it is in fact equivalent in every
tested spec: the "sum relaxation" is infeasible exactly when the full system is):

 A‴: s_x + s_{x′} ≥ (|w∖x| − 1)μ + (|u∖x′| − 1)μ′;  B‴: s_x + s_{x₀} ≥ (|w∖x| − 1)μ + (|u∖x| − 1)μ′.

Indeed, in A‴ capture gives s_x < (d−1)μ and s_{x′} < (d′−1)μ′, and adding contradicts the first; in B‴ capture of
w and u by x gives 2s_x < (d_w−1)μ + (d_u−1)μ′, and s_{x₀} ≤ s_x gives s_x + s_{x₀} ≤ 2s_x, contradicting the second.

## 1. The basic estimate

Use (I) in every block, with y = x′ (A‴) or y = x₀ (B‴). Summing,
Σσ_j ≥ δ + μ′A_w + μA_u + M A_R + μC_w + μ′C_u. Write δ − 2 = (δ−2)t + (δ−2)(μ+μ′) and subtract
2 + (D−1)μ + (D′−1)μ′ where D = B′_w + C_w = |w∖x| and D′ = |u∖·|. One gets

**(★)** Σσ_j − 2 − (D−1)μ − (D′−1)μ′ ≥ (δ−2)t + μ(E−1) + μ′(F−1) + M·G,

with E = δ − B′_w + A_u, G = A_R, and F = δ − B_u + A_w (A‴, D′ = B_u + C_u) resp. F = δ − B′_u + A_w (B‴, D′ = B′_u + C_u).
Always E ≥ 0 since B′_w ≤ |B′| = δ, and likewise F ≥ 0. By Fact 0 and δ ≥ 2 the first term is ≥ 0.

## 2. Lemma A‴ (PROVED for all relevant specs)

**Theorem A.** Let x ≠ x′, w, u be M₂-bases with |x△x′| ≥ 4, w ∩ u = ∅, w ≠ x′, u ≠ x. Let p ∈ ΠΔ. Unless the
configuration is *exceptional* (defined in 2.3), s_x + s_{x′} ≥ (|w∖x|−1)m_w + (|u∖x′|−1)m_u. Consequently x capturing w
and x′ capturing u is impossible. For a relevant spec no configuration is exceptional, so **Lemma A‴ holds**.

### 2.1 Per-block form of E and F
In block j, |w_j| = a_j + b_j gives B′_{w,j} = A_{u,j} + A_{R,j} + b_j − B_{w,j} − C_{w,j}, so
e_j := b_j − B′_{w,j} + A_{u,j} = B_{w,j} + C_{w,j} − A_{R,j}, and likewise f_j := b_j − B_{u,j} + A_{w,j}
= B′_{u,j} + C_{u,j} − A_{R,j}. Each e_j, f_j ≥ 0 (as b_j ≥ B′_{w,j}, B_{u,j}), and E = Σe_j, F = Σf_j.
- e_j = 0 ⟺ B′_j ⊆ w and A_j ∩ u = ∅;  f_j = 0 ⟺ B_j ⊆ u and A_j ∩ w = ∅.

### 2.2 Easy cases: (★) is ≥ 0
(★) ≥ μ(E−1) + μ′(F−1) + MG, which is ≥ 0 if
- E ≥ 1 and F ≥ 1; or
- G ≥ 2 (2M ≥ μ + μ′); or
- G ≥ 1 and E ≥ 1 (then ≥ −μ′ + M ≥ 0), or G ≥ 1 and F ≥ 1 (symmetric).

Left over: (G = 0 and (E = 0 or F = 0)), or (G = 1 and E = F = 0).
- G = 0, F = 0: every block has B_j ⊆ u, A_j ∩ w = ∅ and A_j ∩ R = ∅, so A_j ⊆ u; hence x = A ∪ B ⊆ u and u = x
  (equal size). Excluded by hypothesis.
- G = 0, E = 0: symmetrically x′ = A ∪ B′ ⊆ w, so w = x′. Excluded.

### 2.3 The last case: G = 1, E = F = 0
Then A ∩ u = A ∩ w = ∅, so A = A∩R = {a}, a single element, in block j₀ say; and B ⊆ u, B′ ⊆ w.
- In every block j ≠ j₀: a_j = 0, x_j = B_j, x′_j = B′_j, and |w_j| = b_j with B′_j ⊆ w_j, so w_j = x′_j, u_j = x_j,
  and C_j ⊆ R.
- In block j₀: |w_{j₀}| = 1 + b₀ (b₀ := b_{j₀}), w misses A and B, contains B′_{j₀}, so C_{w,j₀} = 1; similarly C_{u,j₀} = 1.
- Hence d = |w∖x| = B′_w + C_w = δ + 1 and d′ = |u∖x′| = δ + 1.

Use (III) in block j₀ and (I) elsewhere: σ_{j₀} ≥ μ(b₀ + 2) + μ′(b₀ + 2) and σ_j ≥ b_j (j ≠ j₀). So
Σσ_j − 2 − δμ − δμ′ ≥ (δ − b₀) − 2 + (μ+μ′)(b₀ + 2 − δ) = (δ − b₀ − 2)·t.

δ − b₀ = Σ_{j≠j₀} b_j = Σ_{j≠j₀} c_j (since a_j = 0 there). Call the configuration **exceptional** if this case
occurs with Σ_{j≠j₀} c_j ≤ 1. Otherwise δ − b₀ ≥ 2, the bound is ≥ 0 by Fact 0, and the sum inequality holds.

**Relevant specs have no exceptional configuration.** All c_j ≥ 1, so Σ_{j≠j₀} c_j ≤ 1 forces m = 1, or m = 2 with
the other block of capacity 1. Relevant specs (m ≥ 2, some c_j ≥ 2, not (m = 2 with a capacity-1 block)) have either
m ≥ 3 (two other blocks, each c ≥ 1) or m = 2 with both capacities ≥ 2. ∎

### 2.4 Remarks (what the proof shows beyond C1)
- Never used: d ≥ 3, d′ ≥ 3, interiority of p, s_x, s_{x′} > 0, the rest of the code X, sparse paving, SBO,
  s_j ≥ 2c_j (beyond w ∩ u = ∅).
- **Exact characterisation of failures (EXACT, §4).** In every spec tested, including the non-relevant ones,
  "A‴ fails for the configuration" ⟺ "the configuration is exceptional". So the exceptional pattern is precisely
  the obstruction behind the known counterexamples (5:2,2:1), (5:2,3:1), (7:3,2:1), (7:3). Example (7:3,2:1):
  x = {0,1,2,7}, x′ = {0,3,4,8}, w = {3,4,5,8}, u = {1,2,6,7}. Here A = {0}, B = {1,2,7} ⊆ u, B′ = {3,4,8} ⊆ w, and the
  block other than j₀ has capacity 1.
- In the exceptional case the bound (δ − b₀ − 2)t is negative, and A‴ really fails there (z3-feasible).

## 3. Lemma B‴ (PROVED for every spec)

**Theorem B.** Let x₀ ≠ x be M₂-bases with |x₀△x| ≥ 4, w = x₀ − f + g (f ∈ x₀, g ∉ x₀, same block), u ∩ w = ∅, and
p ∈ ΠΔ. Then s_x + s_{x₀} ≥ (|w∖x| − 1)m_w + (|u∖x| − 1)m_u. Consequently, if s_{x₀} ≤ s_x, then x cannot capture both
w and u. This is **Lemma B‴**, for every spec.

*Proof.* Types relative to (x, y = x₀); apply (★) (B‴ version): the bound is (δ−2)t + μ(E−1) + μ′(F−1) + MG.
- u ∩ x₀ ⊆ {f}, because x₀ − f ⊆ w and u ∩ w = ∅. So B′_u ≤ 1 and F = δ − B′_u + A_w ≥ δ − 1 ≥ 1.
- x₀ − f ⊆ w, so B′_w ≥ δ − 1. Thus E = δ − B′_w + A_u ≥ 1 unless f ∉ B′ and A_u = 0. Then f ∈ A, f ∉ u, f ∉ w,
  so f ∈ A∩R and G ≥ 1.
- Hence either E ≥ 1, or (E = 0 and G ≥ 1), where μ(E−1) + MG ≥ M − μ ≥ 0. In all cases the bound is ≥ 0, using
  Fact 0 and δ ≥ 2. ∎

(Not used: d_w, d_u ≥ 3; u ∉ {x₀,x}; interiority; s_{x₀} > 0.)

## 4. Exact verification of the proof (EXACT)

**Type reduction (PROVED, standard).** Up to Π Sym(S_j) (and swaps of equal blocks), a configuration is given by the
12 counts per block of (A,B,B′,C) × (w,u,R). The system is linear, so it can be averaged over the stabiliser, and p
may be taken constant on each (block, type) class. `tc.py` enumerates the classes. Its labelled counts (`mult`)
reproduce every A‴/B‴ configuration count of caps_REPORT §5 and §5.1: for example (6:2,6:2) has 578,304 / 32,832,
(7:3,3:1,3:1) 784,096 / 36,096, (9:4,2:1,2:1) 688,765 / 28,160, and (5:2,3:1) has 24 failing configurations out of 126.

**`verify_proof.py` (exact, Fractions + z3).** For each type configuration:
- it checks the classification and evaluates the certificate exactly at the vertices (0,0), (1,0), (0,1), (½,½). The
  bound is linear on each half of the triangle {μ,μ′ ≥ 0, μ+μ′ ≤ 1} cut by μ = μ′. The certificate is (I) in every
  block, and (III) in block j₀ in case 2.3;
- independently, it decides the full strict A‴ / B‴ system with z3.

Result over all 215 relevant specs with n ≤ 14 (the 66 with n ≤ 12 and the 149 with n ∈ {13,14}): every
configuration is non-exceptional, its certificate is valid, and z3 finds the system infeasible. That is 269,074 A‴
type configurations (282,254,471 labelled) and 15,564 B‴ (9,101,288 labelled), with **0 problems**
(`logs/verify_all.log`).

Examples with n ∈ {13,14}: (7:3,7:3) 2,311 A‴ type configs (16,287,776 labelled) and 102 B‴ (312,960);
(9:4,2:1,2:1); (7:3,3:1,3:1); (5:2,2:1,2:1,2:1,2:1). All certified.

**Non-relevant specs (`nonrel.py`, EXACT).** Tested: (5:2,2:1), (5:2,3:1), (7:3,2:1), (7:3), (8:4), (9:4), (6:3,3:1),
(6:2,2:1), (8:3,2:1), (9:4,3:1), (10:5,2:1), (6:3,2:1), (10:4).
- In every one, the A‴ system is feasible **exactly** for the exceptional type configuration, of which there is at
  most one. Every other configuration is certified.
- Labelled exceptional counts are 12, 24, 36, 36 for (5:2,2:1), (5:2,3:1), (7:3,2:1), (7:3). These equal the failure
  counts in caps_REPORT §4.1.
- B‴ is certified everywhere.

**Sum relaxation (`run1.py`, `runB.py`, EXACT z3).** For all 66 relevant specs with n ≤ 12, "s_x + s_{x′} <
(d−1)μ + (d′−1)μ′" over the closed box is infeasible for every A‴ configuration (`logs/sumrelax_A.log`). For B‴ the
½–½ combination is infeasible in the specs tested (5:2,3:1,2:1), (4:2,3:1,3:1), (6:2,4:2), (5:2,5:2), while the
weights (0,½) and (⅓,½) are not. This is how the proof was found.

**Labelled sanity check (`rand_labelled.py`, float LP, no type reduction, no case split).** For 300 random A‴ and 300
random B‴ labelled configurations in each of (6:3,4:2,2:1,2:1), (9:4,5:2), (5:2,3:1,3:1,2:1,2:1) and (8:3,4:2,4:2)
(n = 14–15), min over p of s_x + s_y − (d−1)m_w − (d′−1)m_u is 0.0, never negative.

## 5. Consequences

- **Conjecture C1 is a theorem (PROVED, §2–3):** Lemmas A‴ and B‴ hold for every relevant spec and every |E|.
- **Lemma 5.1 + Theorem 5.2 (caps) + Theorems A, B:** for every relevant spec there is an uncaptured vertex at every
  interior point of every full-dimensional instance, hence a good pyramid apex. This needs no computation and no SBO.
- **Corollary 5.5 extends from |E| ≤ 12 to all |E|:** sparse paving SBO × ⊕U(c_j,S_j) (any capacities) has a WUC on
  every face, hence the affine ICP. The proof of 5.5 never used |E| ≤ 12 except through Theorem 5.4, which is now
  replaced by Theorems A and B.
  - This is PROVED modulo the earlier reports it cites, which I did not re-verify: pavpart §6.1 face reduction,
    Theorem W/W′ for all c_j = 1, lemmaSS for m = 1, Prop. 1.1 + split saturation for m = 2 with a capacity-1 block,
    and WUC ⇒ ICP.
  - SBO still enters only through (N′) in the all-capacity-1 case.

**Open.** Nothing remains open in C1. Not addressed here (out of scope): general paving M₁ with capacities (caps §8),
and general SBO pairs containing a non-gammoid.

## Files
`code/caps2/`:
- `tc.py`: type configurations and labelled counts;
- `lps.py`, `lpsB.py`: exact z3 systems;
- `verify_proof.py`: certificate plus z3, main check; `runv.sh` drives it;
- `nonrel.py`: characterisation of failures;
- `run1.py`, `runB.py`: sum relaxation;
- `rand_labelled.py`;
- `logs/`.
