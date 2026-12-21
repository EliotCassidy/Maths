# Coordinate projections and a lifting criterion for all degrees

Let $P$ be an intersection of two matroid base polytopes. The following arguments use the [two tight partitions and their bipartite graph](dimension_five.md#a-restriction-on-facets-in-any-dimension). They apply to any face $F$ of $P$.

## Integral fibers

Fix any subset of coordinates of $kF$ to integer values, where $k$ is a positive integer. Every vertex $z$ of the resulting nonempty fiber is integral.

Indeed, take the smallest face $G$ of $F$ containing $z/k$. In the graph for $G$ the edges corresponding to unfixed coordinates form a forest. Any cycle, including a parallel pair, would give a nonzero circulation zero on fixed coordinates, and small steps in both directions would contradict extremality. At each node the sum of incident coordinates is prescribed by a difference of two tight ranks multiplied by $k$. Subtract the fixed integer values and solve on the forest by leaf removal. This proves integrality. The coordinate projection is also injective on the affine hull of $G$, since a circulation supported on a forest vanishes.

**Consequence.** If $F$ has ICP at degree $k$, every coordinate projection of $F$ has ICP at that degree. Lift the integral projected target to a vertex of its fiber. Apply ICP there. All vertices used lie in $G$, where the projection preserves affine independence. The same proof gives inheritance of IDP.

More locally, if $P$ has IDP, a projected target whose smallest projected face has dimension at most five satisfies ICP at every degree. Take the preimage in $F$ of that face, which is itself a face, and apply the fiber argument there. The injective projection on $G$ bounds its dimension by five, so the [dimension-five theorem](dimension_five.md) applies. In particular this covers projections to any five coordinates even when the original dimension is arbitrarily large.

## Lifting along one coordinate

Choose $d=\dim F$ coordinates giving an injective chart of $F$. This chart preserves the lattice in both directions by the fiber argument. Denote the image by $Q$, drop one more coordinate $t$ and denote this last projection by $\pi$. Write a target of $kQ$ as $(y,h)$. The fiber over $y$ is a segment with integer endpoints $(y,l),(y,u)$ by the same argument. Let $A,B$ be the minimal faces of $Q$ containing the two endpoints divided by $k$. Projection is injective on each, by extremality in the fiber. For an interior target with $d>0$, both are proper faces and $l<h<u$.

**Lifting criterion.** Suppose $\pi A\subseteq\pi B$ and the lower endpoint has an ICP decomposition in $A$. Then $(y,h)$ has one in $Q$. The reversed inclusion with the upper endpoint works symmetrically.

To prove this, project the independent lower decomposition. Each projected vertex is binary, hence is a vertex of $\pi B$ as well. It has a unique lift in each face. The lift in $B$ has last bit at least that in $A$. Indeed, an inequality active at the upper endpoint with positive coefficient on $t$ exists by boundedness and maximality, and is tight on all of $B$. The analogous lower bound is tight on $A$.

Use the same projected multiplicities with the upper lifts. They give the upper endpoint by injectivity on $B$. Each change of lift adds zero or one to the last coordinate. To add $h-l$, change whole multiplicity groups in order, splitting at most one group. In any affine dependence the coefficients in each projected group sum to zero, by projected independence. The last coordinate forces the two coefficients of a split group to vanish as well. This proves the criterion.

## What an obstruction would require

Choose a failing face of smallest dimension at a fixed degree for an IDP common-base intersection. Its dimension is at least six. For **every** injective coordinate chart and every subsequent one-coordinate deletion the two projected endpoint faces must be incomparable under inclusion. Otherwise the smaller-dimensional endpoint problem is solved and the criterion applies. Only the two endpoint faces must have smaller dimension than the failing face. They need not differ in dimension from each other.

A useful sufficient condition is that one boundary of the chart along the deleted coordinate is the graph of a single affine function over the entire projection. For an interior target the endpoint on that graph then lies in its relative interior, so its projected minimal face is the entire projection. The criterion applies from the other endpoint. This gives an all-degree induction whenever every face above dimension five admits such a chart. The proof does not show that arbitrary strongly base orderable pairs admit these charts. In particular, integrality of a projected fiber alone does not ensure the required nesting.
