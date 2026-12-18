# Theorem K and the reduction to simplicial bad faces

**[PROVED]** The reduction below is now unconditional via [the proof of (P_D)](I_REPORT.md).
All local statements about maximal bad faces in this report assume full support.

Labels: **[PROVED]** = complete proof here, using only CGR Thm 1.4, Camion's theorem, standard polyhedral facts
(normal cones) and the Odd Cycle Face Lemma of `k4free_REPORT.md` §2. **[COMPUTED]** = exact computer check
(code `code/conjK_*.py`, output `data/conjK_*.txt`). **[CONJ]** = open.

Notation. G is perfect and K4-free. F is a face of STAB(G) with *full support* (no x_v ≡ 0 on F). 𝒯 = 𝒯_F is the set of
maximal cliques tight on F, and W = W_F = span{χ(K) : K ∈ 𝒯}. F is *bad* if W is not regular (no equimodular
face-defining matrix). For 𝒜 ⊆ 𝒯, F_𝒜 = STAB ∩ {x(K)=1, K∈𝒜} ⊇ F and cl(𝒜) = 𝒯(F_𝒜) ⊆ 𝒯.
A bad face with zero set Z is a full-support bad face of STAB(G−Z) (`special_fastbp.py`), so restricting to full
support loses nothing.

## 1. Main results

**Theorem S (simplicial faces) [PROVED; holds for any perfect G].** Let F be a full-support face whose tight clique
vectors {χ(K) : K ∈ 𝒯} are linearly independent. Then cl(𝒜) = 𝒜 for every 𝒜 ⊆ 𝒯. In particular, every odd clique
cycle C with all K_i ∈ 𝒯 is clean.

*Proof.*
1. Put c = Σ_{K∈𝒜} χ(K). On STAB we have c·x ≤ |𝒜|, with equality exactly on F_𝒜. So F_𝒜 = argmax c.
2. Hence c lies in the relative interior of the normal cone N(F_𝒜).
3. F_𝒜 ⊇ F has full support, so N(F_𝒜) = cone{χ(K) : K ∈ 𝒯'}, where 𝒯' = cl(𝒜) ⊆ 𝒯.
4. 𝒯' is linearly independent, so cone(𝒯') is simplicial. Its relative interior is the set of combinations with
   every coefficient strictly positive.
5. By independence, c = Σ_{K∈𝒜} 1·χ(K) is the only way to write c in terms of 𝒯'. So 𝒯' = 𝒜.
6. For an odd cycle C ⊆ 𝒯, the three cleanness conditions follow:
   * (a) F_C ⊇ F ≠ ∅;
   * (b) F_C has full support;
   * (c) 𝒯(F_C) = C. ∎

**Lemma B (Berge for rows of weight ≤ 3) [PROVED].** Let M be a 0/1 matrix whose rows have at most 3 ones. If M is
not TU, then M has an odd-cycle submatrix.

*Proof.*
1. By Camion, a non-TU M has an Eulerian square submatrix N whose entry sum is ≡ 2 (mod 4).
2. Each row of N has even weight ≤ 3, so weight 0 or 2. So N is the incidence matrix of a multigraph on its columns,
   and that multigraph has all degrees even.
3. The entry sum ≡ 2 (mod 4) means it has an odd number of edges. So some cycle in its cycle decomposition is odd.
4. A shortest odd cycle is simple and has length ≥ 3. Its rows, restricted to its columns, form an odd-cycle
   submatrix of M. ∎

This replaces the black-box citation in `k4free_REPORT.md`.

**Corollary 1 [PROVED].** If F is a bad face (full support) with linearly independent tight cliques, then G has a
clean odd clique cycle.
* M_F is TU ⇒ F is equimodular. So a bad F has M_F non-TU, and Lemma B gives an odd cycle C ⊆ 𝒯.
* Theorem S then makes C clean.

**Theorem E (equivalent forms of Conjecture K) [PROVED].** For K4-free perfect graphs the following are equivalent:
* **(K)** G is not box-perfect ⇒ some induced subgraph has a clean odd clique cycle.
* **(I′)** G is not box-perfect ⇒ some induced subgraph H has a full-support bad face whose tight cliques are
  linearly independent (a *simplicial* bad face).

*Proof.*
* (I′) ⇒ (K) is Corollary 1.
* (K) ⇒ (I′): let C be clean in H. Then F_C is bad (Odd Cycle Face Lemma). It has full support and tight set C. The
  rows of C are independent, because the odd-cycle submatrix has determinant ±2.
  To justify full support, start at a relative-interior point of F_C, positive on X by
  cleanness. All other maximal clique inequalities are strict. Give each zero coordinate
  a small value ε > 0 and solve the cycle equalities for the X coordinates using the
  invertible cycle submatrix. By continuity positivity on X and strict inequalities
  persist, so perfection gives a positive point in F_C. ∎

**Lemma R (maximal bad faces) [PROVED].** Let F be a maximal bad face (every face strictly containing F is good). Let y
be a bad elementary vector of W, and suppose y ∈ span{χ(K) : K ∈ 𝒜} for some 𝒜 ⊆ 𝒯. Then cl(𝒜) = 𝒯.

*Proof.*
1. F_𝒜 ⊇ F has full support, and y ∈ W(cl 𝒜) ⊆ W.
2. y is elementary in W, so it is elementary in the subspace W(cl 𝒜).
3. Hence F_𝒜 is bad, so F_𝒜 = F by maximality. ∎

**Theorem Q (local reformulation) [PROVED].** Consider the statements:
* **(Q′)** every maximal bad face F of a K4-free perfect graph has 𝒯_F equal to an odd clique cycle C, so F = F_C
  with C clean;
* **(I)** every maximal bad face is simplicial.

Then (Q′) ⇔ (I), and (Q′) ⇒ Conjecture K.

*Proof.*
* **(Q′) ⇒ (I):** odd-cycle rows are independent.
* **(I) ⇒ (Q′):**
  1. Lemma B gives an odd cycle C ⊆ 𝒯.
  2. By Theorem S, cl(C) = C. So W_{F_C} = span(C).
  3. In span(C) the cycle vector v′ = Σ(−1)^i χ(K_i) is elementary: step 3 of the Lemma proof uses only the rows of
     C. It is also bad: it has entry ±2 at x₁ and v′·χ(S) = ±1 for every vertex S of F.
  4. So F_C ⊇ F is bad. By maximality F_C = F, so 𝒯 = C.
* **(Q′) ⇒ K:**
  1. Take a bad face, delete its zero set Z, and move up to a maximal bad face of STAB(G−Z).
  2. Faces above a full-support face again have full support.
  3. (Q′) gives a clean cycle in G − Z. ∎

**Lemma D (bad directions) [PROVED].** Let d be an elementary vector of lin(F) = ker M_F. Then d is a multiple of a
0/±1 vector iff no tight triangle lies inside supp d.

*Proof.*
1. Every tight clique meets D = supp d in 0, 2 or 3 vertices, since its d-sum is 0.
2. If some tight triangle lies inside D, its three nonzero entries sum to 0. So |d| is not constant on D.
3. Otherwise every tight clique meets D in 0 or 2 vertices, and each such pair forces d_a = −d_b.
4. By minimality of D, the graph of these pairs is connected: d restricted to one component is again in lin(F).
5. Hence |d| is constant on D. ∎

**Closure is cone geometry [PROVED, standard].**
* cl(𝒜) is the set of K ∈ 𝒯 such that χ(K) lies in the smallest face of N_F = cone(χ(𝒯)) that contains χ(𝒜).
* Every χ(K) is an extreme ray, because maximal cliques form an antichain.
* Consequently, if Σ_{𝒟⁺} α_K χ(K) = Σ_{𝒟⁻} β_K χ(K) with α, β > 0, then cl(𝒟⁺) ⊇ 𝒟⁻. Linear dependences among tight
  cliques are exactly what make extra cliques tight.
* Example: in the 3-sun plus an edge w₁w₂, K₁ + K₂ = X + {x₂, w₁, w₂}. This forces X tight on F_C and makes F_C
  good.
* In both kinds of example below, the dependence comes from a C₄ inside the neighbourhood N(v) of a single vertex v.

## 2. Computations [COMPUTED]

| check | data | result |
|---|---|---|
| 87 minimal obstructions (`conjK_minimal_scan.py`) | n = 6, 8, 10 | each has exactly 1 full-support bad face. It is maximal and simplicial, and 𝒯_F is exactly a clean odd cycle: k = 3 (1 graph), 5 (7), 7 (79). Each has ≥ 3 triangles. |
| (Q′) (`conjK_testQ.py`) | 300 random K4-free perfect extensions (+1 to 3 vertices) of the obstructions, n ≤ 12; 62 random non-TU graphs with 7 to 11 vertices | every maximal bad face: 0 failures (323 graphs had bad faces) |
| Theorem S sanity (`conjK_testS.py`) | 120 graphs: 31,868 full-support faces, of which 28,739 are simplicial, containing 745 odd cycles | all 745 cycles clean |
| (A): every bad face has an odd cycle C ⊆ 𝒯_F with v′_C elementary in W_F (`conjK_testAB.py`) | 2,699 bad faces | 0 failures |
| (V5): every bad face contains a clean cycle C ⊆ 𝒯_F, which is equivalent to (Q′) (`conjK_testMin.py`) | 3,042 bad faces | 0 failures |
| (V4): every minimum-length odd cycle in 𝒯_F is clean | 3,042 bad faces | **fails** for 49. Smallest is H@hP~ws, also J@YP}wCN?_?. These have false twins, e.g. 6 and 9 with N = {2,3,4,5}. |
| (B′): F_C bad ⇒ C clean | 980 cycle faces | **fails** for 39, e.g. IK@_oh]{W with X = (2,3,5,8,9) |
| (B″): non-clean bad F_C has a strictly shorter bad cycle inside cl(C) | — | **fails** for 3 graphs, e.g. J@hP~w_G@o_ |
| (U): if F_C is bad and not clean, some odd cycle C₀ ⊆ cl(C) with \|C₀\| ≤ \|C\| has F_{C₀} bad and cl(C₀) ⊊ cl(C) (`conjK_testU.py`) | 51 non-clean bad cycle faces in 700 graphs | 0 failures |

The perfection test (`conjK_lib.is_perfect`, odd hole/antihole search) was validated against brute force on 300
random graphs.

## 3. Conclusion [PROVED]

For a face of STAB(G−Z), the zero extension into STAB(G) is a face since it lies
in the face x_Z = 0 and faces of faces are faces. Its direction space is the old
direction space extended by zero. Its orthogonal complement is therefore the old
tight row space plus a disjoint coordinate summand ℝ^Z, preserving regularity in
both directions. Thus any bad face yields a full-support one after deleting its
zeros, and a bad face in an induced subgraph also gives one in G.

Theorem E gives K ⇔ (I′). Theorem Q gives (I) ⇔ (Q′) ⇒ K. The earlier reduction
alone did not establish K ⇒ (I). Now (I) and (Q′) follow directly from the stronger
classification in [I_REPORT.md §4](I_REPORT.md). This proves Theorem K together
with the Odd Cycle Face Lemma. The older attempts (A) and (U) are unnecessary.

## Files
* Code: `code/conjK_lib.py`, `conjK_minimal_scan.py`, `conjK_testQ.py`, `conjK_testAB.py`, `conjK_testMin.py`,
  `conjK_testB2.py`, `conjK_testU.py`, `conjK_testS.py`.
* Data: `data/conjK_minimal_scan.txt`, `conjK_testQ_{ext,rand}.txt`, `conjK_testAB_{ext,rand}.txt`,
  `conjK_testMin_{ext,rand}.txt`, `conjK_testB2_{ext,rand}.txt`, `conjK_testU_{ext,rand}.txt`, `conjK_testS.txt`.
