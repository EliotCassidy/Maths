# Editorial review of revision 78c505e

This note records how the supplied AI report was checked. The comments refer
to the earlier [43-page manuscript](https://github.com/EliotCassidy/Maths/blob/78c505ea2b63b7d36529e3e7ebe2f2c11717fa5b/box-perfect-graphs/paper/main.pdf).
The [revision](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf) keeps the theorem numbers.

## Main recommendations

* **M1.** The abstract describes certificates of failure. Section 1 states
  the two-sided certificate consequence of coNP-completeness separately.
  The historical question is attributed via [Ding, Zang and Zhao](https://doi.org/10.1016/j.jctb.2017.07.001).
  The comparison with [Chervet and Grappe, Theorem 2](https://doi.org/10.1016/j.jctb.2024.07.006)
  uses a 3-sun with isolated vertices to separate the two certificate formats.
* **M2.** [Cook, Theorem 4.6 and Corollary 2.5](https://www.math.uwaterloo.ca/~bico/papers/boxtdi.pdf)
  give coNP membership and the passage to TDI descriptions. The reduction
  behind [Chervet et al., Corollary 17](https://doi.org/10.1016/j.disopt.2023.100810)
  uses edge-cover relaxations. It does not imply the graph restrictions
  of Section 10. The priority statement about the chordal extension is
  qualified because a literature search cannot establish priority conclusively.
* **M3.** Appendix A collects extension proofs and enumeration details.
  Theorem A now supplies the comparison of covers for Theorem 9.4,
  the unpruned certificate for Theorem 9.6 and the normalised certificate
  for Theorem 9.9. The proof of Theorem A uses Lemma 9.3, proved by
  flags independently of these applications.
* **M4.** The previous PDF included a repository hyperlink. The revision
  adds a visible address, a [fixed snapshot](https://github.com/EliotCassidy/Maths/tree/7c70cdab3d8f37275ba7182e422de7efdfed1a85/box-perfect-graphs)
  and [replication instructions](../REPLICATION.md). A separate DOI deposit
  has not been made. The exact chordal rerun regenerated all parents.
  The general and K₄-free checks used the archived census lists.
* **M5.** The [proposal](https://www.lamsade.dauphine.fr/fileadmin/mediatheque/lamsade/documents/proposition_sujet_theses_2026/sujet_these_box-perfect_VO2026_Denis.pdf)
  was accessible. The paper states the extension problem directly and
  gives credit for its origin. Corollary 7.5 now stands on its own.
* **M6.** The DZZ class has a subscript. The verification space is Δ,
  the matching host is Γ(X₀,M), the active edges are E₊, the variable
  length is ℓ and the two chain parts are V₀ and V₁. Earlier research
  reports retain local notation.
* **M7.** The closing declaration follows the section placement in the
  [journal guide](https://www.sciencedirect.com/journal/journal-of-combinatorial-theory-series-b/publish/guide-for-authors).
  It records the roles of the AI tools. Personal verification of every
  proof can be attested only by the author.

## Specific checks

| Items | Action |
|---|---|
| 1–2, 11 | Joined the broken sentences and explained Cook's implication in the introduction. |
| 3–4 | Added basis graph connectivity, the subspace identity, heredity of perfection and the role of the normalisations. |
| 5–7 | Supplied the scaling and integrality argument, the strict clique-number case and the actual two maximal core cliques. |
| 8–9 | Restricted the three-unit count to the indicated table entries and verified the three graph6 correspondences by isomorphism. |
| 10 | Named the two rows in the subtraction. Full support does not follow from a clique basis. The triangle example explains why. |
| 12–14 | Unified regularity arguments, identified the face defined by its tight family and explained the two mark counts. |
| 15–18 | Clarified the exponential formula, negative weights, the host promise and the perfect-graph hypothesis. |
| 19–20 | Distinguished arrays from equivalence classes. The [arXiv record](https://arxiv.org/abs/2411.10593) dates v1 to 2024 and v3 to September 2026. No journal version was located. |
