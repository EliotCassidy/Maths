# A reduction to two smaller port matroids

This argument gives a necessary condition in **all ranks** and an all-degree family with unbounded rank and corank. It uses the [rank-three matching theorem](rank_three_network.md) only for the final corollary.

## Two sides of the matching graph

Take a bipartite multigraph. Each vertex is either required or a port. There is one matroid on the left ports and another on the right ports. Require nonnegative edge values, degree one at each required vertex, and port degrees on each side in the corresponding base polytope. The two sides must prescribe the same total. The empty port set is allowed.

As in the one-sided proof this is an intersection of two base polytopes on the edges, obtained by parallel extension and direct sum with rank-one blocks. In a feasible system any isolated port can first be deleted. In particular SBO on both port matroids implies SBO of the two edge matroids. Exchange bijections combine on direct sums and lift to the chosen copies on parallel extensions. Every original common-base instance occurs by taking just one isolated edge per element between its two port copies. Thus the all-degree SBO problem is **equivalent** to this matching version.

We can impose any fixed edge bits by restricting to a face. We can also recover ICP on any coordinate projection of the edge polytope by the [integral fiber argument](../higher/projections.md#integral-fibers). In particular we may use the complement of an edge as a recovered bit, subtracting its count from the degree.

### Reversing a summand

For a direct summand $C$ of either port matroid, attach a new leaf to each of its ports, make the old ports required, and put $C^*$ on the new leaves on the opposite side by direct sum. The new port vector is the complement of the old one. This is an integral affine isomorphism onto the new matching polytope, with inverse given by forgetting the leaf edges. Thus one may also use any of the reductions below on a dual summand. In particular a single nontrivial port matroid of corank at most three can be turned into one of rank at most three if the other side is empty.

Reversing one entire side of the initial isolated-edge construction gives another precise formulation. **It suffices to prove ICP for the intersection of one SBO matroid and a partition matroid with blocks of size two and capacity one.** The SBO matroid is the direct sum of the unchanged side and the dual of the reversed side. The chosen edges encode $(v,\mathbf1-v)$ for a common base vector $v$. An integer target and affine independence transfer both ways.

## Removing a point by routing its use to a flat

Let $i$ be a noncoloop in a port matroid $M$. Suppose there is a subset $S$ of the other points such that for every $(r-1)$-set $J$ avoiding $i$,
$$
 J+i\text{ is a base of }M
 \quad\Longleftrightarrow\quad
 J+j\text{ is a base of }M\setminus i\text{ for some }j\in S-J.
$$
This includes a principal extension on a flat spanned by $S$. Indeed in a principal extension the new point is in the closure of $J$ exactly when the old closure contains the specified flat. Dependent $J$ cannot be completed on either side.

Make all the ports of that side required. Add a vertex on the other side for each old port, required and adjacent to it. Create a fresh port for each remaining point with matroid $M\setminus i$. A new vertex indexed by $j\ne i$ can also match its fresh port. The one indexed by $i$ can also match any fresh port in $S$. The completion equivalence says exactly that the old matching polytope is the projection onto old edges of the new one. The other port matroid does not change. Hence ICP in the new system implies ICP in the old one.

A port whose prescribed count is zero or the whole degree can instead be deleted or made required and contracted, respectively. In the zero case set all incident edges to zero and discard them. Feasibility guarantees the correct ranks after these operations.

## Moving gammoids into the graph

The following operations eliminate structured parts without requiring identical decompositions on the two sides.

* **Gammoid summand.** Present its bases by a matching graph as in the [one-sided proof](rank_three_network.md#a-stronger-statement-with-prescribed-matching-edges). Orient its ports opposite to the old ports of the summand. Join corresponding ports by single edges and make both sets required. A joining edge is used exactly when neither of its endpoints is used in its own graph. Thus the two covered sets agree. Delete this summand from the port matroid.
* **Gammoid factor of a 2-sum.** Suppose a port matroid is $C\oplus_2 G$ with $G$ a gammoid and glue point $g$. Use the same construction at the ports belonging to $G-g$. Make the matching port for $g$ on the gammoid side required and add an edge from it to a new port $g$ on the original side. Use $C$ as the port matroid there. Now the new port is covered precisely when the gammoid base omits $g$, which is the opposite-membership rule of the 2-sum. The other ports of $C$ keep their old incident edges.

In both constructions, the stated equivalence holds for individual matchings in both directions. Taking hulls and projecting proves the assertion for polytopes, and coordinate projection gives the implication for ICP. The ranks match whenever the old instance is feasible. A whole gammoid can be removed by the first construction.

## Consequences

Suppose these reductions leave one port matroid empty and the other SBO of rank at most three. Then the original instance has ICP in every degree by the [one-sided theorem](rank_three_network.md). For example start with a rank-three SBO matroid and attach gammoids by successive 2-sums. Its intersection with **any** gammoid on the same set has ICP. The other gammoid need not respect any of those 2-sums. This permits unbounded ranks and coranks, for example by attaching copies of $U_{2,4}$ at nonloop noncoloop elements. The same conclusion holds after simultaneous duality.

More generally, if there is an SBO failure, choose a failing matching instance minimizing the total number of ports. Its port matroids have no fixed ports at the target, no removable principal extensions on either a summand or its dual (in particular no parallel or series pairs), and no nonempty gammoid summands. Nor can there be a gammoid 2-sum factor with at least three elements when the other factor is SBO, since removing it strictly decreases the port count. For rank three every remaining point is on at least two long lines. If both ranks are at most three, both sides must be nonempty and have rank three, since rank at most two is a gammoid (route parallel classes through distinct unit-capacity vertices to the sinks).

The outstanding step is to handle simultaneous constraints on the two port sets. A path flip that fixes one side's failed line constraint can violate a line on the other side. The one-sided proof does not rule this out.
