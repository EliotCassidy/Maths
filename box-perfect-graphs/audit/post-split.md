# Revision of the two box-perfect graph preprints

This note records the response to an AI-assisted internal referee review
of [the split manuscripts](https://github.com/EliotCassidy/Maths/tree/336e56990424b27ea210836377b13b35f3fb5e10/box-perfect-graphs).
Both papers disclose their common origin, cite one another and include
the preliminary arguments each needs. They await independent review.

## [Characterisation and recognition](../recognition/recognition.pdf)

- Theorem A answers a forbidden-configuration formulation of the question
  attributed to Cameron and Edmonds in 1982. The introduction credits the
  earlier face-defining-pair criterion. Theorem 3.5 tests induced minimality
  over all admissible pairs. Their number can be exponential. Proposition 3.7
  rules out a characterisation by ordinary forbidden induced minors.
- Corollary 3.3 specifies the direction of its first implication. Section 4
  cites Blair and Peyton for clique trees and linear-time enumeration
  and points back to the polyhedral criterion in Section 2. Theorem 5.2
  identifies all six vertices of the induced 3-sun.
- Section 6 separates verification of a given pair from the decision
  problem of existence. The forced-set test deletes the candidate vertex
  before every oracle call in that test, keeping the row indices.
- In Theorem 7.1 the edge joining the terminals cannot occur on the
  marked path because its only maximal extension has three marks.
  The SAT encoding allows disconnected even-degree multigraphs and
  is satisfiable exactly on non-box-perfect inputs under the promise.
  Section 8 retains the bounded-degree problem.

## [Unit extensions and minimal obstructions](../extensions/extensions.pdf)

- Theorem 3.4 proves that a feasible set of four distinct units always
  contains a feasible triple. A spanning parity subset of the four-cube
  spans a coordinate facet. The inverse entries of the original matrix
  exclude the facet at one, so one unit can be deleted. Neither minimum
  can equal four.
- Theorem 5.9 proves that every positive size from the positive minimum
  through the matrix order occurs. For perfect column-intersection graphs
  of order at least four, perturbing a positive point permits adding
  any remaining units. For an odd hole the proof enlarges one specified
  triple in a chorded core. Section 8 removes both settled questions.
- Sections 1–5 make the feasibility convention and clique relaxation
  explicit, require binary core points in the lifting argument, exclude
  sizes one and two even when zero is attainable, give the four choices
  for the 3-sun and delimit the positive constructions in Remark 5.6.
- Lemma 6.3 uses the actual defining row basis. A split at a good vertex
  face of the 3-sun can give a box-perfect graph. Section 7 requires a
  bad face for preservation and gives all eight zigzags by path position.
  Five of the twelve additional examples also occur in the sample of 86.
  The three order-nine complement cases have distinct coordinate signatures
  on their respective unique bad faces. The unrestricted split question
  remains open.
- Appendix A.3 distinguishes the ordering convention, the enumeration
  of labelled arrays and the classification under row and column
  permutations. The size test may stop at the first witness for a size.

## Checks

The [replication bundle](https://github.com/EliotCassidy/Maths/tree/013b637f77ba5224fdb1acbef2c4e7a9262d6ba4/box-perfect-graphs/replication)
contains both new tests and the earlier suites. The
[unit checks](feasible_sets.log) cover 65 full-dimensional subsets
per parity class and 2,606 supplied arrays through order eight. On the
specified cores, 42,335 row sets were feasible. All 5,323 four-row
cases contained a feasible triple. These counts include multiplicities
of arrays. The [graph checks](split_examples.log) include the splits,
complement parents, overlap and the ten-vertex example.

The [replication guide](../REPLICATION.md) describes the regenerated
censuses. Both arXiv archives compiled locally in clean directories
using the offline Tectonic cache. The extracted sources matched the
distributed files, and the rebuilt PDFs matched the distributed copies
in text and rendered pixels. Server processing by arXiv remains untested.

## Follow-up to the two manuscript reviews

The follow-up concerns the [26- and 21-page preprints](https://github.com/EliotCassidy/Maths/tree/debd128371886c6a90f2b5a24e22b88aef037b7e/box-perfect-graphs).
Both papers now print the companion and verification URLs, identify
the shared preliminaries and describe the checksum manifest and code
licence. The declarations record the author's personal check of the
proofs. The repository links provide access pending any formal deposit.

- **Recognition.** Lemma 2.2 derives the plane dimension explicitly.
  The forced set now uses $\Phi$ throughout. Corollary 5.6 takes an
  arbitrary bad direction, and Theorem 6.2 explains why deleting an
  unmarked vertex leaves every row nonempty. Section 8 cites the
  companion's Theorem 5.9 and Proposition 6.5. The citation to
  [Caoduro, Neuwohner and Paat](https://arxiv.org/abs/2411.10593v3)
  retains the version containing the quoted Theorem 1.1.
- **Extensions.** Question 1 of the public
  [LAMSADE proposal](https://www.lamsade.dauphine.fr/fileadmin/mediatheque/lamsade/documents/proposition_sujet_theses_2026/sujet_these_box-perfect_VO2026_Denis.pdf)
  motivates the binary problem. The paper formulates its own generation
  rule in Section 7. Theorems 3.4, 5.9 and 6.4 now spell out the
  coordinate flip and row deletion, the scope of the odd-hole
  construction, and the cycle and triangle exclusions. The odd-order
  equality in Section 8 has been tested through order seven.
- **Computations.** The text distinguishes the nauty 2.9.3 rerun from
  the original generation and explains the lower cutoff of six. Both
  twelve-vertex zigzags occur in the [larger sample](../data/cens9_bigcheck_out.txt).
  All seven commands in the [bundle guide](../replication/README.md)
  ran from a fresh extraction. All 53 manifest entries verified before
  and after the checks. The two clean archive builds again matched the
  text and rendered pages of the accompanying PDFs.
