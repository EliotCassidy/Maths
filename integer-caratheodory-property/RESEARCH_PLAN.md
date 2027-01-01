# Integer Carathéodory research plan

This is the original investigation log. The list below follows the order of investigation. For the published question numbering and current proof status, see the [project guide](README.md). For new work, use the [agent handoff](sbo-icp-session/HANDOFF_PROMPT.md).

## Questions and conventions

1. For a finite digraph with distinguished root r, let P be the convex hull of incidence vectors of spanning out-arborescences rooted at r. Does P have ICP?
2. For two matroids on one ground set, let Q be the intersection of their independent-set polytopes. Does Q have ICP? Check the source wording, the common-base face and any normality hypothesis separately.

Use the affine version of ICP. For every integer k ≥ 1 and integer w in kP, seek distinct vertices v_i with positive integer multiplicities m_i summing to k, sum m_i v_i = w, and linearly independent columns (1,v_i). Track IDP (drop independence) and the dimension-plus-one support bound separately. Verify whether the historical questions use different conventions.

## Work sequence

- [x] **Sources.** Trace the questions to their original formulations. Search arXiv, journal records including JCTB and Mathematical Programming, and forward citations for solutions and related obstructions. Record stable links, dates, exact scope and gaps. Look for recent AI-assisted proofs with a transferable, verifiable method.
- [x] **Exact search, in parallel.** Enumerate tiny matroid intersections, rooted trees and their faces. Form the integer system A m = (k,w), m ≥ 0, A_v = (1,v). Enumerate integer fibers by exact recursion or dynamic programming. Compare with lattice points in the cone to locate low-degree Hilbert-basis holes. For IDP fibers retain independent supports, prune supersets of dependent supports, and check rank exactly. Prioritize small faces with nonunimodular circuits. Record search limits, counts and commands.
- [x] **Theory, in parallel.** Test the IDP prerequisite first. Analyze minimal supports, exchanges, tight cuts, contractions, and affine circuits. Seek an inductive split that preserves affine independence or a face forcing a dependent support. Prove restricted cases if the general statement resists.
- [x] **Verification.** Recheck witnesses independently of discovery code. A hole needs a rational membership certificate and an integer impossibility proof. An ICP-only failure needs a proof covering every decomposition. Audit any positive proof for quantifiers, lattice issues, and circular uses of ICP.
- [x] **Synthesis.** Report status by formulation, distinguish literature from new deductions and finite evidence, preserve reproducible code and outputs, and identify the first unresolved step.

## Decision rules

A verified counterexample settles its stated universal claim. If a source already resolves one question, reconstruct its proof or witness and focus further work on the remaining question. Treat failed heuristics as inconclusive. Keep each finite test explicitly bounded. Update this plan with outcomes and deviations.

## Execution record

The original questions above preceded the searches. [Source checking](LITERATURE.md) added the strongly base orderable common-base formulation and separated the older support question. The parallel work produced two proofs for arborescences, a reconstructed unrestricted obstruction, and partial results for the restricted matroid question. See [the report](README.md) for precise scopes.

The exact searches used degree-two integer fibers, a binary parent-choice search with cut bounds, and exact independent-support certificates. Once the branching proof emerged, the computational work shifted from looking for full counterexamples to testing its integer left inverse and the proposed triangulation. For matroids, all-degree triangulation certificates replaced a bounded scan of sparse paving examples. A fresh run reproduced the saved numerical results. Completion of these tracks does not mean the general strongly base orderable question was solved.

## Continuation from degree nine

- [x] Prove an all-degree support restriction by maximizing Hamming distance, and settle the six-column case using exact four-dimensional projections.
- [x] Test degree ten by tracking rank and compatible coordinate rows through forced IDP replacements. Rerun with a different elimination order and rank implementation.
- [x] Record intermediate degree-eleven seven-column patterns and restrictions for the eight-column case in the [higher-degree proof](higher/README.md).
- [x] Apply [iterated IDP splits](higher/eleven/README.md) to exclude seven-vertex supports and check both possible zero counts in the rank-six eight-vertex calculation.
- [x] Verify the [all-degree theorem for short affine circuits](higher/short_circuits.md).
- [x] Retain [rank-seven candidates](higher/eleven/triples.txt) compatible with parity, block replacements and repeated pair tests. Test [triple splits](higher/eleven/triples.py) on profiles with at most eight allowed row types.
- [x] [Eliminate all 63 profiles](higher/eleven/finish.md) using maximizing replacements, simultaneous pair splits and matched triple splits. Reproduce the final computation at a second prime.
- [x] Derive a restriction on projected facet normals and [prove the all-degree result in dimension five](higher/dimension_five.md). Check its scope on a [binary IDP obstruction](higher/binary_obstruction.py).
- [x] [Verify the seven-element reduction](matroids/seven_elements.md) and derive an [all-degree lifting criterion](higher/projections.md) using integral coordinate fibers.
- [x] Prove [degrees twelve and thirteen in dimension six](higher/dimension_six.md) by enumerating minimum supports, enforcing fractional endpoints and branching over forced IDP splits.
- [x] [Restrict degree twelve in arbitrary dimension](higher/twelve/README.md) to two seven-vertex profiles, rank seven on eight vertices and rank eight on nine vertices for a mixed-coordinate maximizer.
- [x] Give a [finite sufficient criterion](higher/projections.md#dimension-six-reduces-to-a-finite-test-on-five-dimensional-cells) for all degrees using intersections of projected facets.
- [x] [Exclude profiles 17 and 25](higher/twelve/README.md#reusing-a-triple-twice) by reusing the split of an integral half-sum. Filter eight-vertex maximizers by compatibility and repeated pair splits.
- [x] Prove [degrees fourteen and fifteen in dimension six](higher/dimension_six.md) by testing compatibility among auxiliary vertices.
- [x] Extend the [sparse paving proof](matroids/extension.md) to all ranks and coranks by splitting a multiplicity between two adjacent bases.
- [x] Derive an [all-degree coordinate splitting criterion](higher/splitting.md) and apply it to paving pairs admitting a deletion order.
- [x] Prove [the rank-three case with a gammoid partner](matroids/rank_three_network.md) by working with prescribed matching edge counts. Verify the local line and exchange argument and the [failure of the lightest-coordinate test](matroids/split_obstruction.md).
- [x] [Reduce two port matroids](matroids/two_networks.md) by principal extensions, duality and removal of gammoid summands or 2-sum factors.
- [x] Prove [the simple rank-three case](matroids/simple_rank_three.md) in all degrees and exclude two-demand failures with different parallel classes.
- [x] Check [paired paths in the rank-three matching problem](matroids/paired_ports.md) when every varying bit and its complement have counts greater than a third of the degree.
- [x] Prove [all rank-three pairs](matroids/rank_three.md) with unrelated parallel classes, and by duality all corank-three pairs. Reread every case after writing and run an [independent bounded test](matroids/rank_three_search.txt). The draft still needs outside review.
- [x] Search for [points outside every unimodular simplex](cover/README.md) on 7 to 11 elements, with separate runs in rank and corank at least four. None found.
- [ ] Resolve the eight- and nine-vertex cases at degree twelve in dimension seven and above. Test simultaneous splits on the 1,091 remaining eight-vertex profiles.
- [x] Prove [ICP on at most eight elements](matroids/eight_elements.md) in every degree, as the base case for rank four.
- [x] [Classify two critical flats in rank four](matroids/rank_four.md). They meet modularly on at least 20 elements.
- [x] Prove [ICP for a rank-three matroid plus a two-element class](matroids/twin_classes.md) on each side, for every ground set. Eleven or more elements reduce to a relaxation with two named elements.
- [x] [Test the weakest splitting statement](splitting_search/README.md) on random and adversarial SBO targets, including the 165 SBO extensions of Vámos on nine elements. No failure was found. Outside direct sums, no target had two failing coordinates. Two transversal matroids on six elements fall outside the Gijswijt–Regts box-integrality class, and gammoid covers fail for $AG(2,3)$.
- [x] Extend the relaxation to [disjoint classes of any size](matroids/large_classes.md). A smallest failure has at most twelve elements outside the classes. Sides with three heavy lines needed a coarser model and the normalization of tight flats.
- [ ] Settle classes of any size when at most twelve elements lie outside them, and classes that meet. The lemma on heavy lines fails there.
- [ ] Extend peeling to rank four. See the next steps below.
- [ ] Prove the unrestricted result or construct a realizable counterexample. A first failure in dimension six requires degree at least sixteen. Test projected facet intersections for fractional vertices or failures of IDP by degree five.


## State on 22 December 2026

**Open.** Affine ICP for all pairs of strongly base orderable (SBO) matroids. A smallest-degree counterexample has $k\ge12$, rank and corank at least four, at least nine elements and a target face of dimension at least six.

**Dependencies of the rank-three theorem.** [Matching theorem for a gammoid partner](matroids/rank_three_network.md), then the [simple case](matroids/simple_rank_three.md) and [seven elements](matroids/seven_elements.md), then [unrelated parallel classes](matroids/rank_three.md). The last step also needs the exact run of [`rank_three_finite.py`](matroids/rank_three_finite.txt). An error in an earlier draft would affect the later ones.

**Approaches that failed.**

* One base repeated $m$ times does not always suffice in rank three. A strong line together with three critical lines can need two bases.
* A bound of two critical lines per matroid is false with seven classes. Triangles, stars and stars with a transversal occur.
* Replacing each matroid by a transversal matroid with fewer bases fails already for [$AG(2,3)$](cover/README.md#why-reduction-to-gammoids-is-not-enough), and so does [any gammoid](splitting_search/README.md#2-gammoid-covers-fail-at-ag23).
* Box-integrality of $rP\cap(w-(k-r)P)$, the hypothesis of Gijswijt–Regts Theorem 1, [fails for two transversal matroids](splitting_search/README.md#1-strongly-base-orderable-pairs-are-not-in-the-gijswijtregts-class) on six elements.
* Removing a single base does not suffice in general. It works for all irreducible pairs on eight elements in ranks three and four, but fails on [seven and nine elements](matroids/rank_four.md#which-targets-need-more-than-one-base).
* A bounded integer search over all shapes, weights and degrees did not finish for several shapes, so it could not serve as a proof.
* For classes of any size, the full region model of a side with three heavy lines was too slow for the solver. A coarser model that blocks more bases, with certificates for the bases it lets through, [replaced it](matroids/large_classes.md#sides-with-three-critical-lines).

**Next steps, in order.**

1. Rank four. Treat families of critical flats that meet modularly, where the number of elements is unbounded. Then reduce the nonmodular cases on 9 to 19 elements. See the [table of positions](matroids/rank_four.md#two-critical-flats-in-rank-four).
2. Look for a rule choosing two bases with a tight flat between them that does not depend on rank. The mixtures in the rank-three proof are the test cases, together with the [five exceptional pairs of grids](matroids/twin_classes.md#where-two-bases-are-needed) on nine elements.
3. Extend the cover search in rank and corank at least four to climbs that keep both matroids nongammoids. The current runs do not enforce this.
4. Finish degree twelve on eight and nine vertices, and dimension six in all degrees.
5. Decide whether two coordinates of one SBO target can both fail the [integer vertex test](splitting_search/README.md#assessment) when the minimal face is not a product. Direct sums show that two can fail on product faces.
