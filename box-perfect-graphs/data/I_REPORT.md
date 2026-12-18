# Statement (I): every maximal bad face is simplicial (status report)

Setting, as in `conjK_REPORT.md`:
* G is perfect and K4-free. F is a full-support face of STAB(G), and 𝒯 = 𝒯_F is its set of tight maximal cliques.
* W = span χ(𝒯) and L = W^⊥ = lin F; r = dim W.
* P_F = conv χ(𝒯), so dim P_F = r − 1 because all χ(K) lie on {y : x̄·y = 1} for x̄ ∈ relint F.
* F is *bad* if W is not regular.
* **Regular** means every elementary vector (minimal-support vector) of the subspace is a multiple of a {0,±1}
  vector. W is regular iff W^⊥ is regular.

**Statement (I).** Every maximal bad F is *simplicial*: χ(𝒯) is linearly independent, equivalently P_F is a simplex.

Labels: **[PROVED]** = complete proof below. **[COMPUTED]** = exact check, code `code/I_*.py`. **[OPEN]**.

**Bottom line.**
* (I) is **not yet proved**.
* (I) is reduced, by the proved lemmas M0 to M4, to a purely combinatorial statement **(P_D)** about families of
  zero-sum pairs and triples. Its only hypothesis is that facets are regular.
* (P_D) holds in every computed case.
* The reduction shows that (I) is a fact about the tight clique family alone, not about G.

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
* a face of Q whose span is non-regular in R^D gives a bad face of P_F.

The last point holds because the elementary vectors of span(ℱ)^⊥ that are supported in D are exactly those of
(span(ℱ|_D))^⊥ ∩ R^D.

[COMPUTED, `I_M1check.py`] Over 23 maximal bad faces, 69 bad circuits were checked; every one has |supp d| = r + 1.

## 2. Lemma M3 (shape of a regular facet) [PROVED]

Let ℱ be a facet of Q with normal h, and let span(ℱ)^⊥ = span(d, h) be regular.

* Then the columns p_k = (d_k, h_k) lie in ±{α, β, α+β} for some basis α, β of R².
* Each nonempty class has constant |d_k|.
* Up to adding a multiple of d and rescaling, h can be taken in {0,±1}^D: vanishing on one class and equal to ±1 on
  the other two.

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
  values of |d| is the set of class magnitudes {|x|, |y|, |x+y|}.
* An off-facet vertex needs a coincidence: two equal magnitudes on different classes, or one magnitude twice
  another.
* Combined with d not being ±1-valued, the only possibilities are {t, 2t} and {t, 2t, 3t}. ∎

## 4. The remaining statement

**(P_D) [OPEN; equivalent target].** Setting:
* d ∈ R^D has full support, and |d| takes the values {1,2} or {1,2,3};
* 𝒬 is a family of zero-sum 2- and 3-subsets of D whose indicator vectors span d^⊥ and lie on an affine hyperplane
  missing 0.

Claim: if every facet of Q = conv χ(𝒬) spans a regular subspace, then Q is a simplex (|𝒬| = |D| − 1).

**(P_D) ⇒ (I).**
* Let F be maximal bad. Every face above F is good, so the facets of P_F are good.
* Corollary M2 gives a configuration (d, 𝒬) of the above type, with d bad and weights restricted by Lemma M4.
* (P_D) then makes Q ≅ P_F a simplex. ∎

**Stronger form (H1)** suggested by the data: every non-simplicial bad face has a bad face directly above it.

## 5. Computations [COMPUTED]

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
* Code: `code/I_explore.py`, `I_show.py`, `I_circuits.py`, `I_pure*.py`, `I_square.py`, `I_PD*.py`, `I_star*.py`,
  `I_chk*.py`, `I_M1check.py`.
