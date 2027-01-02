# The homology conjecture is false, the binary cover survives

**Status.** The [conjecture that saturated sets have no lower homology](comparable_REPORT.md#2-homology-of-saturated-sets) for SBO matroids against pairs is **REFUTED (EXACT)**. The weaker statement that is needed for Question 1, a unimodular binary cover, survived all attacks here. It is PROVED only when a pair is comparable, by induction from the facets. Question 1 remains open.

Notation is as in the reports on [primes](prime_REPORT.md) and [comparable pairs](comparable_REPORT.md). The repository had no earlier test of this kind. A web search found nothing on the homology of such complexes for strongly base orderable matroids.

## 1. The counterexample

**REFUTED (EXACT).** There is an SBO matroid of rank 5 on 10 elements, with 122 bases, whose common bases with five pairs are the twelve sets 1, 4, 5, 7, 11, 13, 14, 16, 21, 22, 25, 26 (bit masks). The complex of sets that span saturated lattices has one reduced homology class in degree 4, over $\mathbb F_2$, $\mathbb F_3$ and $\mathbb Q$. The top degree is 5.

[`sboclass.py`](../code/prime/sboclass.py) checks the matroid axioms, a strong bijection for all 14,884 ordered pairs of bases, the list of common bases and the homology. It shares no code with the search. The matroid was found by [`real.py`](../code/prime/real.py), which asks a SAT solver for a matroid with given common bases and adds clauses for strong orderability when needed.

This is **not** a counterexample to covering. The polytope has a unimodular binary cover. So the class is not the class of the boundary.

**CONJECTURE (corrected).** For an SBO matroid against pairs, $Q$ has a unimodular binary cover. This implies WUC, and so answers Question 1 by [Theorem 15](nodecube_REPORT.md).

## 2. Attacks on the corrected statement

**COMPUTER-ASSISTED.**

| Test | Number | Result |
|---|---|---|
| Rank 4: all 0/1 polytopes of dimension four with IDP, up to symmetry | 303 | no lower homology |
| Random 0/1 polytopes of dimension five with IDP and lower homology | 627 | none comes from a matroid |
| Random 0/1 polytopes of dimension five with IDP | 67,992 | one has no binary cover, and it does not come from a matroid |
| SBO matroids of rank 5 against pairs, made by the solver | 1,141 | all have a binary cover |
| The same, at most 13 common bases | 780 | no lower homology |
| SBO matroids of rank 6 against pairs, made by the solver | 56 | all have a binary cover |

"From a matroid" means that some matroid on five pairs has exactly these common bases. SBO is not used there, since plain basis exchange already excludes them. IDP was tested exactly in all degrees that matter. The solver's matroids have random requirements, so they are a sample of SBO matroids and not only transversal ones. I did not test which of them are gammoids. Each row was done by one program. C10P is the **CONTROL**: it has no binary cover and comes from no matroid on five pairs.

The [earlier result](alln_REPORT.md) that common base polytopes with IDP have WUC up to dimension six means that no failure of covering can occur in these ranks. What is new here is the evidence for binary covers.

## 3. What can be proved

**Theorem 1 (PROVED).** Suppose $Q$ has IDP, a pair $i$ is comparable, and every facet of $Q$ has a unimodular binary cover. Then $Q$ has one.

*Proof.* Use the notation of the [proof for WUC](comparable_REPORT.md#1-comparable-pairs), so that every common base with $i'$ can be raised by $e_i$. Call a facet lower if $y-\varepsilon e_i\notin Q$ for its interior points $y$. The projections of the lower facets subdivide $\pi(Q)$. Take a binary cover of each lower facet. For a simplex $T$ in it raise its vertices with $i'$ one at a time. The unimodular simplices of that proof fill, without overlap, the column between $T$ and the height $x_i=1$. Let $x$ be a generic point of $Q$. Its projection is in $\pi(\Phi)$ for exactly one lower facet $\Phi$, and the lowest point $y$ below $x$ is in an odd number of simplices $T$ of its cover. So $x$ is in an odd number of columns and in one simplex of each. $\square$

**Corollary 2 (PROVED).** A counterexample of least dimension to the corrected conjecture has no comparable pair.

Of the 1,141 matroids of rank five 495 have a comparable pair, and 12 of the 58 polytopes of rank six. So this leaves most cases.

## 4. Why the proof stops

The plan was to show that the homology vanishes, which would give binary covers for all faces at once. By Section 1 that cannot work. A proof has to follow the class of the boundary itself. In the projection this means: the columns over the lower facets and the columns under the upper facets cover $Q$ except for a region between two sheets. For comparable pairs the region is empty. In general its sheets are bounded by bases that cannot be raised and bases that cannot be lowered. I have no argument that fills it, and SBO has not been used beyond IDP. This is the first unmet condition.

See [`code/prime`](../code/prime/README.md).
