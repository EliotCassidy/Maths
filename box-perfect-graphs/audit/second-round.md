# Revision of the combined preprint

This note refers to the [44-page version](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf). The supplied report was AI-generated. The revisions and tests are internal.

| Previous result | Current location |
|---|---|
| Theorem A and Theorem 9.4 | [Recognition](../recognition/recognition.pdf), Sections 1–2 and Theorem 2.3 |
| Completion and forced vertices | Recognition, Definition 3.1 and Theorem 3.5 |
| Chordal and clean-cycle characterisations | Recognition, Theorems 4.6 and 5.3 |
| Incidence graphs, verification and general hardness | Recognition, Theorems 6.1, 6.2 and 6.5 |
| Four-triangle threshold and bounded degree | Recognition, Theorem 7.1, Section 8 and Appendix A |
| Extension bounds and exact values | [Extensions](../extensions/extensions.pdf), Sections 1–5 and Appendix A |
| Splits, infinite families and failures of minimality | Extensions, Lemma 6.3, Theorem 6.4 and Proposition 6.5 |
| Former Conjecture 9.1 and graph J | Extensions, Conjecture 7.1 and Theorem 7.2 |
| Matrix enumeration and remaining questions | Extensions, Appendix A.3 and Section 8 |

## Mathematical and editorial decisions

* Theorem A answers the forbidden-configuration form of the Cameron–Edmonds question. It supplies short negative certificates. Polynomially verifiable certificates on both sides would imply NP = coNP by the recognition results. The minimality criterion quantifies over configurations.
* The 3-sun example demonstrates locality. Appending singleton stable sets of isolated vertices, as suggested in the report, would miss the selected cliques. The four transversals and three cliques already work in every induced host.
* Both papers distinguish Chvátal’s description of the stable-set polytope from the integral dual cover obtained by Lovász’s replication argument. Cook’s transfer result then applies to the clique description.
* The larger coordinate is indexed by τ, the projected cycle graph is Λ and the number of odd maximal cliques is indexed separately from the occurrence bound. The split example uses a tight nonmaximal edge of a triangle, as permitted by the lemma.
* The comparison of covers now precedes the projection proof. The abstract zero-sum theorem also follows from the comparison lemma applied to the orthogonal complements of facet spans. The alternative reverse implication for the four-triangle reduction is in Appendix A.
* The extension paper proves minimality of the chorded odd cycle with three ears directly. After a deletion, an odd-cycle submatrix would have to use every core vertex and both ears near the chord. Deleting the remaining ear forces a coordinate of the proposed submatrix to vanish. This replaces two appeals to the recognition paper.
* The order-eight counterexample stays in Section 5. The distribution and enumeration are in Appendix A.3. The [replication guide](../REPLICATION.md) records the supplementary experiments.

## Reproducibility and attribution

* The new exact search recovered the general counts through order nine and the $K_4$-free counts through order ten. The [census log](census.log) counts perfect hosts only. Comparisons with the stored representatives are by isomorphism. The code does not depend on archived obstructions to generate or filter candidates.
* The [verification archive](../replication/box-perfect-replication.zip) has a fixed commit, a checksum manifest, version information and a code-only MIT licence. It omits literature PDFs, working notes and internal reviews. No DOI has been issued for this bundle.
* Each paper distinguishes AI-assisted mathematical work from writing assistance. A statement that the author has personally verified every proof would require the author’s own confirmation.
