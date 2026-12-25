# Statement (I): every maximal bad face is simplicial (status report)

> This report uses the combined manuscript’s numbering. See the [current papers](../README.md) and [correspondence table](../audit/second-round.md).

Setting, as in `conjK_REPORT.md`:
* G is perfect and K4-free. F is a full-support face of STAB(G), and 𝒯 = 𝒯_F is its set of tight maximal cliques.
* W = span χ(𝒯) and L = W^⊥ = lin F; r = dim W.
* P_F = conv χ(𝒯), so dim P_F = r − 1 because all χ(K) lie on {y : x̄·y = 1} for x̄ ∈ relint F.
* F is *bad* if W is not regular.
* **Regular** means every elementary vector (minimal-support vector) of the subspace is a multiple of a {0,±1}
  vector. W is regular iff W^⊥ is regular.

**Statement (I).** Every maximal bad F is *simplicial*: χ(𝒯) is linearly independent, equivalently P_F is a simplex.

Labels: **[PROVED]** = proof here or in paper §8. **[COMPUTED]** = exact checks in §5. Some earlier exploratory scripts use floating-point filters. **[OPEN]**.

**[PROVED] Theorem K, (P_D), H1, (I) and (Q′).** The new argument in §4 compares
all facet normals, then uses a spanning odd cycle. The exact checks in §5 are separate.

## 0. The face lattice depends only on 𝒯 [PROVED]

Since STAB(G) = QSTAB(G), the tangent cone of STAB(G) at a relative-interior point of a full-support F is
{g : g(K) ≤ 0 for all K ∈ 𝒯}.

* Hence 𝒯′ ⊆ 𝒯 is the tight set of a face F′ ⊇ F iff some g has g = 0 on 𝒯′ and g < 0 on 𝒯 ∖ 𝒯′.
* Equivalently, the faces F′ ⊇ F correspond (order-reversed) to the faces of P_F.
* So closure, maximality and simpliciality depend only on the set system 𝒯.

Useful families of faces of P_F:
* For any vertex set U, the cliques avoiding U form a face (take g = −χ(U)).
* For any S with |S ∩ K| ≤ 1 for all K ∈ 𝒯, the cliques met by S form a face (take g = χ(S) − x̄). S need not be
  stable.

## 1. Lemma M1 (support of bad circuits) [PROVED, for arbitrary real vectors]

**Lemma M1.** Let 𝒯 ⊂ R^V be finite, all on an affine hyperplane {x̄·y = 1}, with P = conv 𝒯 and dim P ≥ 1.
Suppose every facet of P spans a regular subspace. Let d be a circuit of L = span(𝒯)^⊥ that is not a multiple of a
{0,±1} vector, and put D = supp d. Then:
* W ∩ R^{V∖D} = {0};
* |D| = r + 1;
* restriction y ↦ y|_D maps W isomorphically onto d^⊥ ∩ R^D.

*Proof.*
1. **Facets.** For a facet ℱ with outer normal g (g = 0 on ℱ, g > 0 on 𝒯 ∖ ℱ), span(ℱ)^⊥ = L + R g. Dimensions:
   aff ℱ misses 0, so dim span ℱ = r − 1.
2. **d stays a circuit unless g reaches D.** A vector ℓ + t g (ℓ ∈ L) supported in D has either:
   * t = 0, and then it is a multiple of d; or
   * g|_{V∖D} ∈ π_{V∖D}(L).

   So if g|_{V∖D} ∉ π_{V∖D}(L), then d is still a circuit of span(ℱ)^⊥, which is then non-regular. That contradicts
   the hypothesis.
3. **Hence every facet normal lies in L + R^D.**
4. **These normals fill R^V.** The dual cone {g : g·t ≥ 0 for all t ∈ 𝒯} equals L + cone(facet normals). It
   contains x̄ in its interior, so it spans R^V.
5. **Conclusion.** So R^V = L + R^D, i.e. π_{V∖D}(L) = R^{V∖D}. Equivalently W ∩ R^{V∖D} = 0.
   * Counting dimensions: n = (n − r) + |D| − dim(L ∩ R^D) = n − r + |D| − 1, so |D| = r + 1.
   * Restriction is therefore injective on W, with image in d^⊥ ∩ R^D, which has dimension |D| − 1 = r. ∎

**Corollary M2 (graph setting).** Let F be bad with all covers (faces F′ ⊋ F with dim F′ = dim F + 1) good; in
particular F maximal bad. Then for every bad circuit d of lin F:
* every tight clique meets D;
* |D| = rank(𝒯) + 1;
* P_F ≅ Q := conv{χ(K ∩ D) : K ∈ 𝒯} ⊂ d^⊥ ∩ R^D, with K ∩ D a zero-sum pair or triple (w.r.t. d);
* a face of Q whose span is non-regular in R^D gives a bad face of STAB(G) above F.

The last point holds because the elementary vectors of span(ℱ)^⊥ that are supported in D are exactly those of
(span(ℱ|_D))^⊥ ∩ R^D.

[COMPUTED, `I_M1check.py`] Over 23 maximal bad faces, 69 bad circuits were checked; every one has |supp d| = r + 1.

## 2. Lemma M3 (shape of a regular facet) [PROVED]

Let ℱ be a facet of Q with normal h, and let span(ℱ)^⊥ = span(d, h) be regular.

* Then the columns p_k = (d_k, h_k) lie in ±{α, β, α+β} for some basis α, β of R².
* Each nonempty class has constant |d_k|.
* Up to adding a multiple of d and rescaling, h can be taken in {0,±1}^D: vanishing on one class and equal to ±1 on
  the other two.

To see the line assertion, all nonzero two-column determinants agree in absolute value.
In a basis of two columns, Cramer’s rule gives coordinates in {0,±1}. The two diagonal
directions cannot coexist because their determinant would have magnitude 2. A basis sign
change makes the possible diagonal α+β. For the normal, use an elementary row vanishing
on one occupied line, oriented to agree with h up to positive scaling modulo d.

Vertices of Q relative to ℱ:
* **On ℱ:** pairs inside one class with opposite signs, and triples with one element from each class (α + β − γ = 0).
* **Off ℱ:** only two kinds exist:
  - (i) a pair taking two classes whose |d| are equal;
  - (ii) a triple {k, l, m} with p_k = p_l and |d_m| = 2|d_k|.

  All other combinations either give 0 (on the facet) or have nonzero first coordinate.

## 3. Lemma M4 (weights of d) [PROVED]

Under Corollary M2 with K4-freeness (|K ∩ D| ∈ {2,3}), the absolute values of d, after scaling, form {1,2} or
{1,2,3}.

*Proof.*
* Every facet has at least one vertex off it. Apply Lemma M3 to any facet: its classes partition D, so the set of
  values of |d| is the set of magnitudes of the occupied lines. With two lines they differ.
  With three, their sorted list is a, b, a+b since the representatives have a signed sum of zero.
* An off-facet vertex needs a coincidence: two equal magnitudes on different classes, or one magnitude twice
  another.
* Combined with d not being ±1-valued, the only possibilities are {t, 2t} and {t, 2t, 3t}. ∎

## 4. The zero-sum classification (P_D) [PROVED]

Let d have full support and nonconstant magnitude. The distinct zero-sum pairs and triples
in 𝒬 have incidence vectors spanning d^⊥ and lying on an affine hyperplane missing zero.
Suppose every facet of Q = conv χ(𝒬) has regular span.

**Conclusion.** After scaling there is a unique t of magnitude 2. Every other coordinate
has magnitude 1. Deleting t maps 𝒬 bijectively to the edges of a single odd cycle on
N = D ∖ {t}. Thus |𝒬| = |D| − 1 and Q is a simplex.

**Proof.**

1. **Every pair of indices separates somewhere.** For each facet choose one normal h
   vanishing on the facet and positive on all remaining vertices. Together with d these
   normals span ℝ^D. Indeed, the cone over Q is pointed since Q is on an affine hyperplane
   missing zero. In d^⊥ its facet halfspaces are exactly the homogenised facet inequalities
   of Q. A common annihilator in d^⊥ would belong to this cone together with its negative.
   Consequently for i ≠ j some facet has dᵢhⱼ − dⱼhᵢ ≠ 0, since otherwise the nonzero
   vector dᵢeⱼ − dⱼeᵢ would annihilate the whole spanning set.
2. **Count the lines simultaneously across facets.** M3 and M4 apply to this abstract
   setting. With three occupied lines their magnitudes, one per line in sorted order, are
   a, b, a+b, where 0 < a ≤ b. With magnitudes {1,2,3}, every facet therefore has precisely
   one line per magnitude. No two indices of the same magnitude can ever separate. Thus
   |D| = 3, which permits no pair and at most one triple, short of rank two.
   With {1,2}, a facet uses either two lines of different magnitudes or three of magnitudes
   1,1,2. Again the magnitude-2 indices cannot separate. There is exactly one, called t.
3. **Delete t.** A pair avoids t and a triple contains it. The projection of d^⊥ onto
   ℝ^N is an isomorphism, with missing coordinate −(d_N · u)/d_t for u ∈ ℝ^N.
   The projected rows are therefore distinct edges of a simple graph H and span ℝ^N.
   H has an odd cycle, since a bipartition otherwise supplies a nonzero sign vector in
   the kernel of the edge matrix.
4. **Every odd cycle visits every vertex.** If one misses v, its lifted rows are all
   in the face y_v = 0, which is proper by spanning. Take any facet containing this face.
   The alternating sum of the lifted rows in cyclic order starting at i, with first
   sign positive, projects to 2eᵢ. Hence it is 2eᵢ − (2dᵢ/d_t)e_t. Its magnitudes are
   2 and 1. It is elementary in d^⊥ because full support of d excludes singleton supports.
   It remains elementary in the facet span containing it, contradicting regularity.
   The face y_v = 0 itself need not be a facet.
5. An additional edge of a spanning odd cycle would be a chord, producing two shorter
   cycles, one odd. This contradicts step 4. Thus H consists of the cycle alone. ∎

**H1, (I), (Q′) and Theorem K [PROVED].** For a bad full-support face with good covers,
choose any bad elementary direction. M1 and M2 transport the problem to the setting above.
The projected rows are independent, and each original clique meets N precisely in the
corresponding cycle edge. Hence F is simplicial and its exact tight set is a clean odd
clique cycle by Theorem S. Contrapositively every non-simplicial bad full-support face has
a bad cover (H1). Maximal bad full-support faces have good covers, giving (I) and (Q′).
Apply Theorem Q in [the reduction report](conjK_REPORT.md) for K. The proof in
[paper §8](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf) includes the regularity and zero-coordinate arguments.

## 5. Checks of the proof [COMPUTED]

Run from the project directory with Python 3.10+ and assertions enabled.

    python3 code/I_PD_exact.py
    python3 code/I_PD_exact.py --random 300
    python3 code/I_K_exact.py

The first script uses integer Laplace expansions. It computes ranks by marking supersets
of independent row sets. Appending a column of ones after deleting the last column
tests the affine condition, since d has full support. For each rank |D|−2 flat,
cofactors give a normal, and the nonzero maximal minors test regularity. A family
meets that flat in a facet exactly when the intersection has rank |D|−2 and all
remaining rows lie on one side. Families are discarded on the first bad facet.
No use is made of the classification to prune the search.

| size | eligible | dependent | only regular facets |
|---|---:|---:|---:|
| 3 | 0 | 0 | 0 |
| 4 | 2 | 0 | 2 |
| 5 | 67 | 22 | 0 |
| 6 | 4,820 | 3,586 | 30 |
| 7 | 1,346,878 | 1,299,223 | 0 |
| 8–10 sampled | 15,221 | 6,303 | 2 |

Through seven, the test includes all subfamilies for each sorted d of magnitudes {1,2}
or {1,2,3}, up to global sign and re-sorting. Families related by permutations of equal
coordinates are counted separately. Smaller sizes cannot span. The last row counts
eligible subfamilies across 300 sampled pools with seed 20261218, allowing repeats.
All surviving families passed the single-heavy-coordinate and odd-cycle checks.

The graph test uses the existing full-support face enumerator with integer elimination,
recursive integer determinants and rational nullspaces. It counts nonempty proper
full-support faces. It checks covers by ranks, enumerates all bad elementary directions
on bad faces with good covers, and checks regularity after restricting each cover.

| sample | faces | bad | dependent bad | bad with good covers | directions |
|---|---:|---:|---:|---:|---:|
| 725 nonempty K₄-free perfect graphs from the NetworkX atlas through 7 vertices | 26,479 | 21 | 1 | 12 | 36 |
| 87 census obstructions | 29,241 | 87 | 0 | 87 | 263 |
| 100 random extensions, seed 239 | 67,812 | 836 | 51 | 142 | 461 |

All dependent bad faces had a bad cover. Every tested bad direction on the remaining
faces with good covers gave the predicted odd cycle. On the atlas, 93,988 embeddings
of proper full-support faces after deleting one coordinate preserved badness, including
11 bad embeddings. The samples overlap.

### Earlier experiments (historical)

| check | result |
|---|---|
| graph face lattices (`I_explore.py`), random K4-free perfect extensions of obstructions | 398 bad faces, 33 non-simplicial. Each has a **bad cover**, so (H1) has 0 failures. Every 4-element dependency is a "square" K_ij = Core ⊔ P_i ⊔ Q_j. |
| circuits of tight cliques (`I_circuits.py`) | sizes 4 (squares), 6 and 8 occur, also in bad faces, so a proof cannot assume squares |
| pure set systems, weight ≤ 3 (`I_pure3.py`) | 1,988 non-simplicial bad systems; every one has a bad proper face |
| pure, uniform weight 3 or 4, and integer vectors (`I_pure5.py`, `I_pure6.py`) | 864 non-simplicial bad systems: 0 counterexamples |
| parallelograms of arbitrary integer vectors (`I_square.py`) | 138,772 non-regular squares: some edge is always non-regular (rank-3 case; also proved by hand for 0/1 squares) |
| (P_D), weight ≤ 3, all proper faces (`I_PD.py`) | 8,771 instances: 0 counterexamples |
| (P_D), facets only (`I_PDf.py`) | 1,940 instances: 0 counterexamples |
| (P_D) analogue with weights up to 7 | **counterexample** d = (−1,−1,−1,1,1,2), 𝒬 = {23, 24, 04, 13, 01235, 01245} (not an antichain). The small-weight (K4-free) hypothesis is genuinely used. |
| (★): some coordinate face {K : u ∉ K} is a bad facet (`I_star*.py`) | true in all random tests with \|d\| ∈ {a, b, a+b}. **False** in exhaustive n = 6: 18 failures, e.g. d = (1,1,1,1,−2,−2), 𝒬 = 6 triples. There the bad facets are non-coordinate ones, so a proof must use general facets. |

## 6. Proof routes ruled out
* "Dependencies are squares": circuits of size 6 and 8 occur.
* "Some single-vertex face {K : u ∉ K} is bad", (★): exhaustive counterexamples at |D| = 6.
* Weight-free linear-algebra version of (P_D): counterexample with weight-5 vectors.

## Files
* New exact checks in `code/I_PD_exact.py` and `code/I_K_exact.py`.
* Earlier code: `code/I_explore.py`, `I_show.py`, `I_circuits.py`, `I_pure*.py`, `I_square.py`, `I_PD*.py`, `I_star*.py`,
  `I_chk*.py`, `I_M1check.py`.
