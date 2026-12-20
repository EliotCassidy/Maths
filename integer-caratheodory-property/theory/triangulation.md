# A fixed order yields a regular unimodular triangulation

This is a further consequence of [the branching packing argument](branchings.md). The ICP proof there is independent of this refinement.

Let $A_0$ denote the matrix of all original labelled columns $c(i,B)$ and assume there is at least one column. We show that their convex hull admits a regular unimodular triangulation in its relative lattice. Every column has total label coordinate one and is a 0–1 vector. In particular these columns are precisely the vertices. For a single root the label coordinate may be dropped.

## A decision tree independent of the right-hand side

For each original label build a finite binary tree, using an arbitrary fixed ordering of arcs. At each node record the current root set $R$ and the set of previously tested arcs. If $R=V$, stop. Otherwise take the first untested arc $a=uv$ with $u\in R$ and $v\notin R$. If none exists, mark the node dead. Test membership of $a$ in the branching.

* On the yes branch, enlarge $R$ by $v$ and regard $a$ as removed from the remaining branching.
* On the no branch, keep $R$ fixed.

Mark the tested arc on both branches. An actual branching always reaches a successful leaf. After each yes step, removing $a$ produces a branching rooted at the enlarged set. If $R\ne V$, reachability gives a remaining arc leaving $R$, which cannot have been tested before. On reaching $V$ no arcs remain, so the sequence of yes decisions identifies the original branching.

Order the test nodes in a fixed order in which parents precede children. For each node $t$ let $g_t$ be the 0–1 row on the original columns indicating passage through the yes branch of $t$. These rows constitute a fixed, finite list of linear objectives.

## Lexicographic maximization

For a fixed feasible real right-hand side $b=(q,w)$, consider the compact polytope
$$
    F_b=\{\lambda\ge0:A_0\lambda=b\}.
$$
Compactness follows from the fixed total label mass. Process the test nodes in the chosen order. Current labels correspond to nodes reached but not yet processed, including finished leaves. Their root sets and masses have exactly the meaning in the packing argument.

At a node of positive mass, use (2) of [the packing argument](branchings.md) for the prescribed test arc. Send $p$ units of mass to yes and the remainder to no, updating the residual arc vector as there. This includes $p=0$, when only the no branch is used and the data are unchanged except for the node name. Ignore zero-mass nodes.

There are two points about this execution to verify.

1. **Past no decisions remain valid.** When no receives positive mass, either the residual weight of $a$ is zero or a tight set entered by $a$ meets the old root set. This holds also for $p=0$. Zero weights and tight sets persist, and root sets only grow along descendants. Consequently the arc cannot be used later by any descendant of no. It either has weight zero or would give positive slack on a tight set in a branching whose roots meet that set. Equivalently, if tested again at a descendant as an arc leaving the current roots, (2) would give zero. Past yes arcs have heads within the current roots, so cannot be tested as frontier arcs again.
2. **No positive mass reaches a dead node.** Whenever a positive class has a proper root set, Section 1 of the packing argument supplies an arc leaving the roots with a strictly positive value in (2). By the preceding paragraph that arc is untested on this path. Since there are finitely many nodes, execution terminates successfully. Restoring all yes arcs yields a feasible original decomposition obeying every decision, and its positive columns admit an integer left inverse by Section 3 of the packing argument. Steps with $p=0$ merely rename a label.

We claim that this decomposition uniquely lexicographically maximizes $(g_t\lambda)_t$ over $F_b$. Consider any competing representation agreeing on the objective values before the current node. The two representations have the same masses at all current nodes, since a parent mass minus its yes mass gives its no mass. Removing earlier yes arcs from the competitor gives the same residual arc vector, as the total amount subtracted on each previous test is prescribed. At the current node the competitor's yes mass is at most the class mass and at most the residual weight of the arc. On each cut in (2), a current-class branching answering yes contributes at least one unit of slack because its root set meets the cut and it uses an entering arc. All other contributions are nonnegative. Thus the yes mass is at most (2), which the constructed decomposition attains. If all objective values agree, so do all leaf masses. Each successful leaf determines at most one column, proving uniqueness.

## One linear objective works for every right-hand side

For completeness the passage from lexicographic optimization to a fixed height function needs to be uniform in $b$. Write
$$
    g(\varepsilon)=\sum_{t=1}^N\varepsilon^{t-1}g_t.
$$
There are only finitely many supports $S$ of the lexicographic solutions as $b$ varies. For each such support choose one representative solution $\lambda^S$ and right-hand side $b^S$. It is a vertex of $F_{b^S}$ by column independence. Against any other vertex of that polytope, the first nonzero coefficient in the objective difference favoring $\lambda^S$ is positive. There are finitely many comparisons across all these representative polytopes. Thus one sufficiently small $\varepsilon>0$ makes every representative the unique maximizer for $g(\varepsilon)$.

This uniqueness transfers to every feasible point $\lambda$ of support $S$ in its own fiber. A distinct competitor $\mu$ doing at least as well would give a nonzero direction $d=\mu-\lambda$ in the kernel of $A_0$, nonnegative outside $S$. For small enough $\tau>0$, $\lambda^S+\tau d$ would be feasible in the representative fiber and do at least as well as $\lambda^S$, a contradiction.

Lift the original vertices to heights $-g(\varepsilon)$. For a point in their convex hull, its minimum achievable height is obtained by the unique maximizer just proved, since all representations have mass one. The lower faces therefore project to a regular triangulation. More explicitly, on any lower face the average of all its vertices is optimal with strictly positive coefficients on them. Its support is a greedy support by uniqueness, so those vertices are linearly independent in labelled coordinates and have an integer left inverse. Hence each projected cell is a simplex. Lower faces project face-to-face and cover the convex hull because the lower envelope is a single-valued piecewise affine function there. Finally, the left inverse makes the vertices a lattice basis of the integral vectors in their linear span. Taking differences from any one vertex gives a lattice basis for the translation space of the simplex, since the total label functional is one on each vertex. This proves relative unimodularity.

## Small independent check

Run `python3 integer-caratheodory-property/theory/check_triangulation.py` from the repository root. On the complete four-vertex digraph rooted at 0, the script enumerates all 16 trees and all 11,440 seven-element subsets. It uses exact integer elimination to test the lower faces directly, without running the packing recursion. There are 6,797 singular subsets and 4,609 nonsingular subsets off the lower hull. The remaining 34 are simplicial lower facets, each of normalized volume one. This finite check illustrates the lifting argument and does not establish it for other inputs.
