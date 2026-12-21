# Splitting a target on one coordinate, in every degree

Let $P$ be an intersection of two matroid base polytopes with IDP. Consider a first failure of affine ICP, of least degree $k$, and let $F$ be the minimal face containing $w/k$. The following tests do not require a bound on dimension. They apply in particular to strongly base orderable pairs.

## An integer vertex suffices

For a coordinate $e$ varying on $F$, put $F_i=F\cap\{x_e=i\}$ for $i=0,1$, and $m=w_e$. Both $m$ and $k-m$ are positive. Consider
$$
 D_e=mF_1\cap\big(w-(k-m)F_0\big).
$$
IDP gives an integer point by grouping the summands according to membership of $e$. **No vertex of $D_e$ can be integral in a first failure.**

Indeed let $y$ be such a vertex. Write $A$ and $B$ for the minimal faces of $F_1,F_0$ containing $y/m,(w-y)/(k-m)$ respectively. Their direction spaces $L(A),L(B)$ meet only at zero, since otherwise small opposite moves preserve both memberships and contradict extremality. Conversely this condition implies extremality, by considering a segment through $y$. Apply lower-degree ICP to both groups. In an affine dependence the two coefficient sums separately vanish by the $e$-coordinate and the total. The weighted sums therefore lie in the two direction spaces and are opposite, so both vanish. Independence within each group finishes the proof.

The [eleven-element example](../matroids/split_obstruction.md) shows that even the unique smallest count among coordinates and their complements can give a split with no integer vertex. The [rank-three network proof](../matroids/rank_three_network.md) instead allows the choice of a bit in a lifted matching graph.

## A test on any decomposition

Take **any** IDP decomposition of $w$ and one of the two groups above, say the one containing $e$. Fix all coordinates constant on that group to their common bits, including $e$. Let $C$ be the intersection of this coordinate box with $\operatorname{aff} F$ and $[0,1]^E$. If every binary point of $C$ belongs to $F$, the target admits ICP.

To see this, the [tight partitions](dimension_five.md#a-restriction-on-facets-in-any-dimension) describe $\operatorname{aff} F$ by prescribed integer node sums in a bipartite graph. At a vertex of $C$ the edges with non-bound values form a forest, since a cycle permits a two-sided perturbation. Leaf elimination gives integral values, so $C\subseteq F_1$. Consider the nonempty set
$$
 Z=(k-m)F_0\cap (w-mC).
$$
For $z\in(k-m)F_0$, the affine condition $(w-z)/m\in\operatorname{aff} F$ is automatic. Thus $Z$ is just a slice of $(k-m)F_0$ by integer coordinate bounds. Its vertices are integral by the [fiber argument](projections.md#integral-fibers), fixing all active bounds. Moreover $w-Z$ is a face of $D_e$, since its only extra conditions fix some coordinates of $y$ to $0$ or $m$. Hence $D_e$ has an integer vertex. The argument for the other group interchanges the roles of the two faces.

Consequently, in a first failure **both groups of every decomposition at every varying coordinate must admit a missing binary completion**. This means a binary vector in the affine hull agreeing with every constant bit of the group but failing at least one matroid rank inequality. In particular:

* Each group must contain two bases differing by at least two exchanges. Indeed a family of pairwise adjacent distinct $r$-sets is contained in the extensions of one $(r-1)$-set or the $r$-subsets of one $(r+1)$-set. To see this, start with $S+a,S+b$. Any further member either contains $S$ or omits one element of $S$ and contains both $a,b$. The second possibility rules out every $S+c$ for $c$ outside their union. In either family every binary completion with the fixed bits and total $r$ is already a group member. The singleton case is immediate.
* Even for bases far apart, the subgraph of the tight partitions of $F$ on the varying coordinates of either group must have cycle-space dimension at least two. Otherwise $C$ is a point or a segment and the distinct binary group members already exhaust its vertices.

## One additional inequality is allowed

In fact suppose the feasible group in $C$ is cut out by **one** further inequality,
$$
 F_1\cap C=\{x\in C:a\cdot x\le b\}.
$$
Choose a vertex $z$ of the same box slice $Z$ minimizing $a\cdot(w-z)$. The original grouping witnesses an objective value at most $mb$. Thus $y=w-z$ belongs to $mF_1$ and is integral. It is extreme in $D_e$ because any segment through $y$ in $D_e$ must respect its fixed bits, hence give a segment through $z$ in $Z$. This proves the claim without requiring integrality after imposing the extra inequality.

The test works even with a **fractional** grouping obtained from a convex combination. In particular take $C$ fixing only $e$ and use the whole polytope in place of $F$. If the two coordinate faces have ICP in every degree, and one face is described within the affine hull and coordinate box by at most one more inequality, the whole polytope has ICP. This version does not require IDP in advance. If $m=0$ or $k$, just use the corresponding face.

### An application to paving pairs

Let two rank-$r$ paving matroids on $E$ be given. In a paving matroid all sets of size below $r$ are independent. For $r\ge2$ collect the distinct hyperplanes $H$ of size at least $r$ of both matroids in a single list. The common-base polytope is
$$
 0\le x\le1,\qquad x(E)=r,\qquad x(H)\le r-1\quad(H\text{ listed}).
$$
Indeed any proper nonspanning set of size at least $r$ has rank $r-1$ and is contained in such a hyperplane. This also follows directly by extending an independent $(r-1)$-subset to its closure.

**Sufficient condition.** Suppose the elements can be deleted in an order such that at every step the element being deleted lies in at most one distinct current listed set. After each deletion intersect sets with the remaining ground set, merge duplicates and discard sets of size below $r$. Then the common-base polytope has ICP in all degrees.

Use induction on the ground-set size. Empty polytopes need no proof, and rank zero or one is immediate. At $x_e=0$ for the next element, the same description on the remaining elements applies. When this face is nonempty both deletions preserve rank, hence remain paving, and the order continues. At $x_e=1$ all listed sets avoiding $e$ are redundant by the total, leaving at most one inequality besides the box and total. This face has ICP directly. Indeed, after removing $e$, a fixed-size subset polytope with one integer bound on the number chosen from a specified subset is an intersection of a uniform and a truncated partition matroid base polytope (when nonempty). Splitting on any further coordinate preserves this one-bound form on both faces, so induction by the preceding test proves ICP. Now apply the test to the original split at $e$.

For example, the condition holds when each listed $H$ has at least $|H|-r+1$ elements in no other listed set. Delete those private elements first. This permits hyperplanes larger than $r$, whereas the [sparse paving proof](../matroids/extension.md) allows unrestricted overlap subject to the sparse paving axioms.

## Moving an integer split without fixing a decomposition

Among the integer points $y$ of $D_e$ minimize $\dim A+\dim B$, with $A,B$ as above. In a first failure
$$
 L(A)\cap L(B)\ne\{0\},\qquad
 L(A)\cap L(B)\text{ contains no signed simple cycle of the tight graph of }F.
$$
Here parallel edges count as a two-edge cycle. To prove the second assertion, let $g$ be such an alternating cycle vector. Extend the cycle with one edge removed to a spanning forest of the graph of $F$. The nonforest coordinates give an injective chart of $F$ in which $g$ becomes a signed unit vector. By the [facet restriction](dimension_five.md#a-restriction-on-facets-in-any-dimension), every primitive facet inequality of the chart has slope $0,1$ or $-1$ on this line. Its right-hand side is integral since the vertices are binary. Thus the largest $a$ with $y+ag\in mF$ and $w-y-ag\in(k-m)F$ is an integer. It is positive by membership in both direction spaces. Membership in the two coordinate faces is automatic since $g_e=0$. Every initially active equality stays tight, and at least one new one is attained. This contradicts minimality.

This gives a finite sufficient condition in every degree. For each positive-dimensional face $F$ it suffices to find one varying $e$ such that for every pair of nonempty faces $A\subseteq F_1,B\subseteq F_0$, their direction spaces either intersect trivially or share a signed simple cycle of the graph of $F$. Faces already known to have ICP, for example those of dimension at most five, can be skipped. The test only needs the face structure and linear algebra. The argument does not establish that all strongly base orderable pairs pass it.

## Two copies outside a supporting hyperplane

Here is a further restriction on the largest possible minimum support, in any degree. Continue to consider a first failure and suppose its minimum support is $s=d+2$, where $d=\dim F$. For any valid inequality $a\cdot x\le b$ integral on vertices (integer slacks), suppose
$$
 kb-a\cdot w=2.
$$
Write $H$ for its equality face in $F$. Form a graph on the vertices of slack one. Join two when their difference is a signed simple cycle of the tight graph of $F$. This includes every single-element exchange between these vertices. **The two summands outside $H$ must lie in different components of this graph, and $H$ must be a facet.**

Indeed there is at least one summand outside $H$. If there is only one, or all outside copies use one vertex, lower-degree ICP on $H$ plus that vertex gives support at most $d+1$. Thus there are two distinct outside vertices $u,v$ of slack one. Put $z=w-u-v$. The minimal face of $z/(k-2)$ has dimension at least $d-1$, since otherwise a lower-degree independent decomposition there would give total support at most $d+1$. Consequently $H$ is a facet and the normalized residual is in its relative interior.

Take a neighbor $u'$ of $u$. In a chart making $u'-u$ a signed unit vector, every facet slack changes by at most one, as proved above. The scaled residual $z$ has integral slack at least one on every facet other than $H$, and the change preserves equality on $H$. Hence $z+u-u'\in(k-2)H$. This gives another decomposition with outside pair $u',v$. The same dimension argument applies anew after every move. A path from $u$ to $v$ would eventually give two equal outside vertices, a contradiction.

More strongly, form the graph on **sums of two slack-one vertices**, allowing repeats. Join sums differing by a signed simple cycle of the graph of $F$. The whole connected component of $u+v$ must avoid every double $2p$. Indeed the proof only uses the change in the sum of the outside pair. It permits both vertices to change at once, including choosing a different pair with exactly the same sum.

For example, at degree twelve with minimum support nine in dimension seven, any coordinate of weight two requires disconnection among the common bases in $F$ containing the element. Weight ten gives the analogous statement for bases omitting it. This conclusion needs no enumeration of the primitive relation. It does use $s=d+2$, so does not by itself settle higher-dimensional instances.
