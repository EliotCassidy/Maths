# Positive feasibility and the odd-gap criterion

This revision follows an internal, AI-assisted review of
[the preceding manuscripts](https://github.com/EliotCassidy/Maths/tree/a9fef1cb697cdc5d7d294705103b3371e39e1602/box-perfect-graphs).
The two papers have a common origin and give the arguments each needs.
They await independent review.

## Unit extensions

[Theorem 5.9](../extensions/extensions.pdf#page=8) strengthens the
earlier interval theorem. For every nonempty set of distinct units,
the packing test, Interpretation I and realisability under Interpretation II
by a simplicial attachment are equivalent. Feasibility is upward closed.
The host can change. Zero units remain a separate case, and requiring the
column-intersection graph itself as host is a different restriction.

Theorem 5.10 handles the missing case of odd cycles. Full affine dimension
forces some packing to miss at least three edges. Successive misses have
odd cyclic distances, so at least three gaps in the selected set are odd.
Grouping the gaps gives a triple with three odd distances. Deleting its
edges leaves three even-length paths, possibly singletons. Joining their
endpoint sets pairwise gives a perfect core. The perturbation with
coefficient $1/(8m)$ changes each coordinate by at most $1/16$, leaving
every endpoint triangle strictly slack. This gives a witness for every
superset of the triple.

Corollary 5.11 tests a prescribed positive set by counting odd gaps or
solving a linear programme. Section 8 asks whether the minimum positive
size can be computed in polynomial time. It also retains the question
about unrestricted splits. The example $J$ concerns the version with a
bad-face condition.

The paper credits Ding, Zang and Zhao for the minimality assertion about
$H=\Sigma_5$ and Chervet, Grappe and Robert for the earlier refutation by
unfolding. Section 6 gives a uniform minimality proof. Section 3 compares
the determinant calculation with the result of Chervet, Grappe and Vallée
on total equimodularity. The notation distinguishes restrictions to rows
and columns throughout.

## Recognition

[Theorem 4.4](../recognition/recognition.pdf#page=13) now has a derivation
from Hoàng’s theorem on very strongly perfect graphs alongside the direct
tree proof. In Section 6 a zero final column invalidates the entire list.
Both papers credit Camion and Gomory for the classical matrix result,
provide correspondence details and identify the assistance with TikZ
code in the captions. The Cameron–Edmonds claim concerns the
forbidden-configuration formulation. The minimality test can require
exponentially many pairs.

## Verification

The [pinned archive](https://github.com/EliotCassidy/Maths/tree/33b48a8fab31cbb7b2ebf8d523b46edff7eeec2f/box-perfect-graphs/replication)
contains [eight checks](../replication/README.md) and a 55-entry
manifest. All eight ran from the extracted archive and the checksums
matched before and after the runs. The graph census compares classes up
to isomorphism. The construction tests retain the stored graph6 labels.

The [additional checks](final_checks.log) cover all 2,723 nonempty sets
at odd cycle lengths 3 to 11, and all 16,245 pairs of a qualifying triple
and a superset. They also find one bad face among the 13,263 nonempty
faces for $J$ and check the matching construction in the recognition
paper on 516 labelled instances. These finite tests supplement the proofs.

Both arXiv archives were rebuilt locally from empty directories using
Tectonic. The source files, bibliographies, extracted text and rendered
pages were compared with the distributed versions. This check covers
27 pages of the recognition paper and 23 of the extensions paper.
Server-side arXiv processing has not been tested.
