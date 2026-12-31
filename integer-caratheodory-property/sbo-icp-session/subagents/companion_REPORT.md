# Companion proof and publication audit

[Paper](../../papers/common-bases.pdf) · [LaTeX](../../theory/overlap.tex) · [Pre-audit text](https://github.com/EliotCassidy/Maths/blob/c492e35/integer-caratheodory-property/theory/overlap.tex) · [All replay instructions](../../VERIFICATION.md)

**Assessment.** I checked the mathematical implications in the three source files and rebuilt the finite calculation in a separate implementation. I found no unresolved gap in the revised arguments. Theorem B and Corollary 12.1 are computer-assisted. The other results have hand proofs. This is an internal AI-assisted review. Independent human review and a priority assessment remain outstanding.

## Numbering and proof dependencies

| Earlier number | Revised number | Conclusion or use |
|---|---|---|
| 1 | Theorem A | Regular unimodular triangulation for at most three shared elements |
| 2, 3 | Lemmas 2.1, 2.2 | Layer integrality and a common lifting |
| 4 | Theorem 3.1 | Universal completion with a prescribed distribution |
| 5, 6 | Lemmas 4.1, 5.1 | Simultaneous rounding and five-symbol integrality |
| 7 | Theorem 6.1 | Two shared elements per block with a global size constraint |
| 8 | Lemma 8.1 | Integral recovery from tight equations |
| 9 | Theorem 8.2 | Two-element states with individual bounds on each side |
| 10 | Theorem B | Four shared elements with minor exclusion or SBO partners |
| 11 | Lemma 9.1 | At most one essential pairing per side |
| 12, 13 | Lemmas 11.1, 11.2 | Blocking constraints and the finite calculation |
| 14 | Corollary 12.1 | Three shared elements per block with arbitrary local tests |

## PROVED — arguments checked without enumeration

**Scope and integrality.** The partners use the same full ground set. The size of the intersection of the two test domains is measured before the outer truncations and duality. Integrality of the intersection identifies its vertices with common bases. For the background decomposition result, restricting to the positive support and replacing elements by their specified number of parallel copies preserves rank and SBO. Rank is preserved because a positive-mass combination of bases spans on its support. Apply the [Davies–McDiarmid theorem](https://doi.org/10.1112/jlms/s2-14.1.55) to the two partitions of the copies. This step gives no independence guarantee on the distinct bases. Theorem A and Theorem B supply it in their respective classes.

**Tools.** In each tight-set family any set splitting a maximal chain difference would refine the chain. Differencing and signing leave at most one entry of each sign per column once tight coordinate rows are removed. Splitting a base set on an element uses the already determined membership mass. At an integral incidence the recursive right sides are integral. For regularity, a common perturbation works on a representative of every optimal support. A direction contradicting optimality elsewhere scales to a feasible direction at that representative. To test the full relative lattice one may add a large integral multiple of the sum of the generators and then subtract it. These steps justify both uniqueness and saturation.

**Prescriptions.** For $X$ the intersection of the prescribed closures, each prescribed element outside $X$ is separated by some hyperplane in another layer. The pairwise test makes it independent from $X$ and the remaining prescribed elements. This gives the residual contraction rank identity, with equality on the whole ground set. Conversely, when the test fails, remove a redundant prescribed element $e$ from a basis attaining the first layer’s maximum on the hyperplane. If no element of the hyperplane could replace it, its closure together with the other prescriptions would already contain $e$, contradicting independence of the basis. The second layer supplies $e$ and still covers its own prescription. The resulting total uses one more hyperplane element than both prescribed layers together can supply. This rules out even real completion at that integral total.

**Rounding and Theorem A.** The two count intervals are caps on separate direct summands, expressed using complements on one side. The current fractional point certifies both required outer ranks. The square objective therefore attains the sum of the separate integer minima. Integer means force a single count. Positive state weights require independence on the contracted sets and enough private rank. Their private choices combine by the rank inequalities for a Minkowski sum. On five symbols a single parallel class or its complement has size at most two. The mass and degree identity converts each nonconstant rank bound to a unit edge bound. Removing fixed edges and stripping leaves leaves at most one odd cycle. Its total excludes the strictly half-integral solution. The objectives use actual counts, so the list is fixed independently of the target.

**Blocks and connectivity.** Local total rows can be differenced against the disjoint rows of one family while preserving integrality. The fractional parts of block sizes lie in a uniform base polytope. At each prefix of actual sizes the remaining totals must be preserved *within that prefix*. The revised argument explains how these totals pass to both children by the labelled-layer lemma. Matching within each size class is unrestricted. In the example of §7 the coextension rank formula follows by duality. Both tested restrictions survive outer truncation. For $u\ge5$ both tested sets have size at most five after any single exchange, giving the full zero-sum direction space. A binary coordinate depending on two independent factors would take three values on a rectangle of vertices. The fixed total then precludes a positive-dimensional product.

**Recovery and odd cycles.** Every selected tight inequality holds as an equality on each positive column. On signed combinations the original floors remain fixed in the homogenised formulas. This recovers integral state masses and then the original coefficients. The individual upper bounds in Theorem 8.2 must describe each side on its own. A switch on one side can use an edge that the other side forbids. Each retained upper bound must come from an actual side test modulo integral combinations of known equations. The revised definition emphasises these requirements. Strong ordering gives a crossing by trading one matched pair or two matched pairs with private mates, holding the ignored symbol fixed.

When a cycle edge reaches a bound during a move, at most one joining edge is free and the free graph loses a cycle. If every corner avoids a hit, the decrease of each cycle weight at a suitable corner yields a strict lower bound. On a single side, matching portions of two incident edges against a monochromatic opposite edge forces the combined capacity inequality. The strict lower bound prevents two rows from using the same edge. Symmetry gives bijections, and summing contradicts the total joining capacity. The argument permits arbitrarily many symbols, subject to the stated edge hypothesis.

## COMPUTER-ASSISTED — reduction to the finite lemma

**Private rank rows.** On the full slice, evaluating the inequalities at the empty and whole private sets forces every positive state to be available, including on the complementary side. Capping the monotone rank expression preserves submodularity even at unavailable states. This matters when an uncrossing creates coordinate multipliers at zero weights.

**Pairing exclusion.** Two different essential pairings force shared rank one after contracting the union, with zero submodularity defect on the two private sets. After contracting the intersection, the two private bases consequently join independently. Retaining one element of each fundamental circuit as in Lemma 9.1 gives two different pairings on contraction and survival after contracting both. The forced triangles determine the $M(K_4)$ minor. For a discarded pairing, the affine cases have constant nonnegative slack on the slice. In the remaining cases the loss is at most half the number of selected shared elements. At tightness the nonnegative coordinate terms must be zero.

**Positive bases.** The dropped degree is recovered from the mass and the other degrees. Differences on single-symbol exchanges show that integral affine rows have integral coefficients in these six forms. Thus changing a representative preserves determinants, signs of derivatives and integral recovery. Along a chain at most four strict rank drops can occur while the cap is ineffective. Repetitions give nine levels including the four lower caps. Uncrossing dual multipliers is justified by maximising the sum of squared set sizes with their totals fixed on each side. Genericity of the polynomial objective excludes any lower-dimensional span. For each template pair, the common coordinate start and the strictly improving simplex path to any chosen feasible basis justify the pivot-closure completeness check.

**Repairs.** The released inverse row fixes all retained equations. A negative derivative is necessary at the endpoint, including a zero-length step. If zero coordinates have nonnegative derivatives, submodular uncrossing of a tight blocker preserves a negative derivative in one of the two new sets. This keeps every previously established comparability. A discarded pairing cannot block in this case. The finite recursion therefore includes every necessary possibility. It requires one successful release against all possible blockers at that release, retaining each entering side. The determinant identity applies even at degenerate points.

**Block extension.** The added size marker is a coloop in each shared restriction after every private contraction. Thus no pairing occurs even if the private matroids have forbidden minors. The extra coordinate and every high-size indicator are integral affine functions after homogenisation. The chosen coupling tables have forest supports, so integral signed margins recover every entry by leaf elimination. This proves Corollary 12.1 without assuming the cover is a triangulation.

## EXACT — reproducibility

The [independent calculation](../code/companion/README.md) imports no project code and consumes no generated tables, vectors or certificates from the [original proof](../code/shared6/README.md). Both computations use the manuscript’s finite reduction. The original verifier recomputes full inverses and checks pivot closure. The independent computation constructs ranks from subset-lattice squares and traverses positive bases by exact inverse updates with unbounded Python integers.

| State size | Pairings | Positive bases | Directed pivots | Nonunit bases | Depth 1 | Depth 2 |
|---|---|---:|---:|---:|---:|---:|
| 2 | Same | 3,982 | 42,702 | 13 | 22 | 0 |
| 2 | Different | 4,185 | 44,774 | 10 | 11 | 0 |
| 3 | Same | 80,717 | 1,024,060 | 1,493 | 2,178 | 4 |
| 3 | Different | 83,099 | 1,054,476 | 1,643 | 1,649 | 25 |
| **Total** | | **171,983** | **2,166,012** | **3,159** | **3,860** | **29** |

The depth columns count compatible side assignments on nonunit bases. These are sufficient-test budgets. They are not lower bounds on the number of geometric steps for a particular target. The separate six-element check found exactly one matroid in 16 candidate patterns and verified its isomorphism to the cycle matroid of $K_4$. All 900 pairing-loss checks passed. All seven [verification transcripts](../../VERIFICATION.md) matched.

## OPEN — mathematical and editorial limits

The general SBO case, the treatment of coupled edge bounds at arbitrary size, and a single regular unimodular triangulation for the four-element class remain open here. The finite argument certifies a cover. It allows target-specific choices of bases and moves.

The publication format follows the [main paper](../../papers/branchings.pdf) and the [recognition](../../../box-perfect-graphs/recognition/recognition.pdf) and [extension](../../../box-perfect-graphs/extensions/extensions.pdf) preprints. The [JCTB guidance](https://www.sciencedirect.com/journal/journal-of-combinatorial-theory-series-b/publish/guide-for-authors) and [SIAM Discrete Mathematics instructions](https://epubs.siam.org/journal/sidma/instructions-for-authors) inform the journal-neutral front matter and disclosures. The author should personally check the proofs and references, confirm the contact details and complete all applicable authorship, AI, funding and interest declarations for the chosen venue. No submission or external review is implied.
