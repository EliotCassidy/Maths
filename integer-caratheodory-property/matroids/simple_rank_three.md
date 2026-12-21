# Two simple strongly base orderable matroids of rank three

**Theorem (proof draft).** If both matroids are simple, strongly base orderable (SBO) and of rank three, their common-base polytope has affine ICP in every degree, on arbitrarily many elements. By complementation this also covers two cosimple SBO matroids of corank three.

The [matching theorem](rank_three_network.md) handles a gammoid partner even when the other matroid has parallel elements. Here neither matroid needs to be a gammoid. Simplicity is used throughout, especially when bounding the intersection of two different lines by one **element**. A line is a rank-two flat. A long line has at least three points. We use the [forbidden incidence pattern](rank_three_network.md#a-forbidden-incidence-pattern) that four lines of one matroid cannot have six distinct pairwise intersections.

## Preliminary reductions

Choose a failure first minimizing the number $n$ of elements, then the degree $k$. Write $w$ for the target. Neither matroid can be a gammoid. A zero coordinate permits deletion, preserving simplicity and rank because the corresponding face is nonempty. A coordinate equal to $k$ permits contraction to rank two in both matroids, covered even with parallel elements by the slack-zero-or-one argument in the [matching proof](rank_three_network.md#reductions-on-the-port-matroid). Thus $0<w_i<k$ throughout.

Two useful facts hold separately for each matroid in this failure.

1. If there are at most three long lines, with no three concurrent, the matroid is transversal and hence a gammoid. To see this, give each of three slots its own forbidden line, using empty sets to pad the list. A triple can be matched to the slots precisely when it is on no forbidden line. Indeed every point can take at least one slot, two points together see at least two slots because distinct lines meet in at most one point, and the final Hall condition is exactly the triple test. Direct arcs to the allowed slots give the linkage representation.
2. Every line omits at least four points. Otherwise for a long line $H$ every other long line must use at least two of the at most three outside points. A line using all three precludes any further one. Three different additional lines would have to use the three distinct pairs and meet $H$ at three distinct points, giving the forbidden incidence pattern. Two additional lines already meet outside $H$, so the three lines are not concurrent. In every case fact 1 applies. For a line of size two the only issue is $n\le5$, already covered by the [seven-element theorem](seven_elements.md).

We may take $n\ge8$ by the same seven-element theorem. Alternatively, once long lines have size at most $n-4$, the cases $n\le7$ follow from the [sparse paving proof](extension.md).

## The amount to remove

Let $m=\min_i\{w_i,k-w_i\}$. Choose an element $e$ attaining it. Require the bases to be removed to **contain** $e$ if $w_e=m$, and to **omit** $e$ if $k-w_e=m$. Call common bases of the prescribed type eligible. In any scaled convex decomposition of $w$ the eligible mass is $m$.

For each long line $H$ of either matroid put
$$
 s_H=2k-w(H),\qquad d_H=2m-s_H.
$$
Call $H$ critical if $d_H>0$. We can remove any $m$ eligible copies provided their total number of incidences on each critical line is at least $d_H$. Indeed the residual box holds by the choice of $m$, and the long-line bounds together with the total and box describe the intersection. These demands are fractionally feasible by the eligible mass just identified.

If one eligible base repeated $m$ times suffices, the residual has the opposite bit at $e$, so lower-degree ICP extends independently. We may also use two distinct eligible bases with positive integral multiplicities totaling $m$ if a line on which their counts differ becomes tight in the residual. In any affine dependence the two coefficients sum to zero by the chosen bit, and both vanish by the line slack. This works even if the original target lies on a proper face.

## At most one critical line in each matroid

With at most one demand, maximize its count over eligible bases. With two demands, consider their count vectors in $\{0,1,2\}^2$. The upper boundary of their convex hull contains a point dominating $(d_A/m,d_B/m)$. A feasible vertex suffices. Otherwise take a decreasing boundary edge containing such a point. If one count changes by one, choose the endpoint of the feasible subinterval where **that** demand is tight. The coefficient after scaling by $m$ is an integer. The other demand stays satisfied. The same argument applies to a segment inside a boundary edge if a further count vector lies on that edge.

The only potentially problematic segment joins $(2,0)$ and $(0,2)$. It suffices to find a count vector with both coordinates positive. If the segment really is an upper boundary edge, this vector must be $(1,1)$, dividing it into two unit steps.

Let $a,a'\in A-B$ occur in the first base and $b,b'\in B-A$ in the second. In the omission case at least one of $aa'b,aa'b'$ works. Both are bases of the first matroid, and the second matroid's line through $a,a'$ cannot contain both $b,b'$. In the containment case $e$ is outside both lines. Choose $u\in A$ outside the first matroid's lines through $e,b$ and $e,b'$, possible since each meets $A$ at most once. At least one of $eub,eub'$ is independent also in the second matroid, since its line through $e,u$ cannot contain both $b,b'$. This finishes the two-demand case.

## Structure when one matroid has several critical lines

For two of its critical lines $A,B$ put $O=E-(A\cup B)$. Then
$$
 s_A+s_B=k+w(O)-w(A\cap B)<4m.
$$
Disjoint lines would have to cover $E$. Indeed if $k\ge3m$ then $w(O)<m$. If $k<3m$, the total $3k\ge nm$ forces $n=8$ and any triple has weight at most $3k-5m<2k-2m$, so both critical lines have size at least four. Two disjoint lines covering $E$ leave no third long line, which is impossible by fact 1.

Write $A\cap B=\{p\}$, $X=A-p$ and $Y=B-p$. We have $|O|\le2$. For any $o\in O$ there is at most one pair $(x,y)\in X\times Y$ with $x,y,o$ collinear. Two distinct such lines through $o$ would give the forbidden incidence pattern together with $A,B$. A single such line meets each of $X,Y$ only once. If $|O|\le1$, there is thus at most one other long line, which cannot contain $p$. Fact 1 again gives a contradiction. Hence $|O|=2$.

There cannot be three critical lines in this matroid. Each pair would give the same union size $n-2$, hence all three would have size $h=(n-1)/2\ge4$. Their union has size at least $3h-3$, so $h=4$, $n=9$ and the three lines form a nonconcurrent triangle covering $E$. The third line contains both points of $O$ and meets both $X,Y$. A fourth long line could use at most one point of $O$, and would have to give a second collinear cross pair at that point. Thus fact 1 applies.

We have proved there are exactly two critical lines on this side. The following bounds will be used repeatedly.
$$
 s_A+s_B\ge3m,\qquad m<s_A,s_B<2m,\qquad
 w_p>k-2m,\qquad k-m<w(X),w(Y)<k,\qquad w(O)<3m.
$$
Indeed $s_A+s_B=k-w_p+w(O)$, with $k-w_p\ge m$ and $w(O)\ge2m$. In particular $s_A>k-w_p$ and similarly for $B$, yielding the strict upper bounds on the two arms. The lower bounds follow from $w_p\le k-m$. Also $k\ge3m$, since for $k<3m$ both lines would need size at least four on eight elements, and their union would exceed six.

Every line of this matroid through $p$ has weight **less than $k$ off $p$**, since its other points lie in $X$, $Y$ or $O$. Every line joining $x\in X$ and $y\in Y$ has size at most four, since the only other possible points lie in $O$. It now suffices to meet $A,B$ once each.

## Using the intersection point

Call the matroid with $A,B$ the first one. If both have two critical lines, put the one with greater or equal weight of its intersection point first. Then $p$ belongs to at least one of the second matroid's two critical lines. Otherwise it lies in that matroid's outside pair with another point of weight at least $m$. For its intersection point $q$ we would have $k-w_q+w_p+m<4m$, contradicting $w_p\ge w_q$ and $k\ge3m$.

Call a demand **strong** if $d_C>m$. Such a line requires two points to use a single repeated base. It must be the second matroid's only critical line. Moreover $p\in C$, since $w(E-C)=k+s_C<k+m$, whereas $p$ and three other points weigh more than $k+m$. In the omission case $e\in C$ too, since $w_e=k-m$ and the line omits at least four points.

**Containment case.** Here $e\ne p$ by $w_p>k-2m\ge m$. Start with $e,p$. If there is a strong demand and $e\notin C$, take the third point in $C-p$ outside the first line through $e,p$. This is possible since $w(C-p)>k$, and the second line through $e,p$ meets $C$ only at $p$. If $e\in C$, take it outside $C$ and outside the first line through $e,p$, using $w(E-C)\ge k$.

Otherwise at most one critical line $C$ is still unhit. If present, choose a point of $C$ off both lines through $e,p$. The first line covers weight less than $k-m$ in $C$ after excluding $e,p$. The second covers at most $k-m$, yet $w(C)>2k-2m$. If there is no unmet demand the two lines through $e,p$ cannot cover $E$. Their total union weight is less than $(w_p+k)+2k-w_p-m=3k-m$. This gives the desired base.

**Omission case with $p\ne e$.** For a strong demand choose $j\in C-\{p,e\}$ and $t\notin C$ on different first-matroid lines through $p$. Such a pair exists, since otherwise one line contains all of $E-e$. Then $pjt$ works.

Without a strong demand use $p$ and require a second point from the sole unhit line $C$ if present. At least two choices in $C-e$ are on distinct second-matroid lines through $p$. If a pair of them is also on distinct first-matroid lines through $p$, we are done. Otherwise they lie on the same first line through $p$. Choose a point outside that first line avoiding $e$. It pairs with at least one of the two in the second matroid. With no unhit line, the same argument starts with any two points on distinct second lines through $p$ avoiding $e$, possible by fact 2.

## When the omitted point is $p$

We need a triple avoiding $p$ and using points of both $X$ and $Y$. Two elementary choices will be useful.

* For any $x\in X,y\in Y$, a third point avoiding $p$ exists to form a common base. The first line through $x,y$ has size at most four, the second has size at most $n-4$, and they overlap in at least two points.
* For any fixed $o\in O$, some $x\in X,y\in Y$ make $oxy$ a common base. Color $X\cup Y$ by the second matroid's lines through $o$. These colors are not all the same by fact 2, since $|X\cup Y|=n-3$. As both parts have at least two points, at least two cross pairs have different colors. At most one is blocked in the first matroid by the collinearity bound at $o$.

If there is a strong demand $C$, it contains $p$. It meets at least one of $X,Y$, since $w_p+w(O)<k+2m\le2k-m$. If it meets both, take $x,y$ on $C$ and the third point outside $C$ avoiding their first line. At least four points are outside $C$ and at most two of those are on that line. If it meets only $X$, it must also meet $O$ since $w(C-p)>k>w(X)$. Take $x,o$ on $C$ and a point of $Y$ off their first line, which meets $Y$ in at most one point. The case with $Y$ alone is symmetric.

If the second matroid has at most one critical line and no strong demand, the two elementary choices suffice. Use the first choice if a point of the line can be chosen in $X$ or $Y$, or if there is no demand. Otherwise use the second choice at a point of the line in $O$.

Finally suppose the second matroid has two critical lines with intersection point $q$. If $q\ne p$, apply one of the elementary choices including $q$. If $q=p$, write $X',Y',O'$ for the analogous parts in the second matroid. If two points can be selected in distinct parts of $X,Y$ and also in distinct parts of $X',Y'$, extend this cross pair by the first choice.

Otherwise the bipartite graph of nonempty intersections between the two pairs of parts has no perfect matching. A two-by-two bipartite graph without a perfect matching has an isolated vertex. Interchanging sides and parts if necessary, $X\subseteq O'$, hence $X=O'$ because $|X|\ge2$. Then $X'\cup Y'=Y\cup O$. Consider triples from $X\times X'\times Y'$ using at least one point of $Y$. There are at least $2(2\cdot2-1)=6$, since at most one pair from $X'\times Y'$ lies entirely in $O$. In the second matroid at most one triple is blocked per point of $X=O'$. In the first matroid a blocked triple must use a point of $O$, and there is at most one blocked triple per such point. At most four triples are blocked, finishing the proof.

## Scope

All choices either peel a single common base or use the two-count argument. The proof does not cover simplification of the two matroids independently. If two parallel classes on opposite sides overlap without agreeing, replacing each class by one element loses the correspondence between the two choices. The [matching formulation](two_networks.md) retains that information, but a desired pair of triples need not lift to a matching with the prescribed bit.

## Parallel elements and a restriction on a remaining failure

The restrictions in this section are used in the [proof for arbitrary parallel classes](rank_three.md).

The conclusion extends to rank-three SBO pairs having the **same parallel classes** after deletion of all elements which are loops in either matroid. If deletion lowers rank the original common-base problem was empty. To see the extension, simplify a common parallel class to one bit, recorded by the sum of its coordinates. Undo this operation by gluing the bit to the choice of either no member or one member of the class. The latter polytope is a simplex on zero and the unit vectors. Its bit is the sum of its coordinates. Integral multiplicities in the two factors can be matched on each bit value with forest support, preserving independence by the [binary gluing argument](../higher/dimension_five.md#larger-systems-joined-along-a-binary-coordinate). Repeating gives the assertion.

For arbitrary rank-three SBO pairs suppose instead there is a failure, minimizing ground-set size and then degree. No element has zero weight, and no pair of elements is parallel in both matroids, by the same gluing argument. Neither matroid is a gammoid.

Every nonempty proper flat of positive rank in either matroid has strict slack at the normalized target. Indeed the face of the individual base polytope where such a flat is tight is the base polytope of the direct sum of its restriction and contraction. The ranks are one and two in some order. Both are gammoids, so their direct sum is a gammoid by disjoint linkage presentations. Intersection with the other matroid is handled by the [matching theorem](rank_three_network.md). Thus even a failure on a proper face is ruled out after zero coordinates have been removed.

Now take $m$ to be the minimum of all element counts and all unused parallel class capacities $k-w(C)$ in both matroids, including singleton classes. Then
$$
 2\le m\le k/3.
$$
The lower bound follows because an integer slack of one gives one off-face copy in an IDP decomposition and lower-degree ICP on the remaining face. The upper bound follows since a nonsingleton parallel class must exist by the simple theorem, and it has weight at least $2m$ and at most $k-m$.

## At least three competing lines are necessary with parallel elements

For this minimal rank-three failure take the bit of count $m$ just defined. The eligible bases either contain the attaining element or avoid the attaining parallel class, according to which type of count was used. A long line now refers to the union of the parallel classes on a long line of the simplification. Its demand is still $2m-s_H$. After removing $m$ eligible copies all nonnegativity and parallel class bounds hold, so the fractional feasibility and the two distinguishing equations apply as before.

**All critical lines on one side.** Each simplification is a nongammoid. Indeed parallel copies of gammoid elements can be added as sources leading only to the original point. It also has at least seven points by fact 2 and the following observation. A simple rank-three SBO matroid on at most six points with a long line omitting at most three points is a gammoid by the proof of fact 2. Without such a line it is uniform. Rank-three SBO on seven points can have more than two critical lines, so we use the pairwise argument here.

Give each simplified point the total weight of its class, between $m$ and $k-m$. For any two critical lines the same slack computation applies since $k\ge3m$. They must meet in one point and omit exactly two simplified points together. Each demand is less than $m$ and each pair of demands sums to at most $m$. No base misses two of them.

If no eligible base meets every critical line, label each by its unique missed line. Fractional feasibility gives two eligible bases $U,V$ with different labels. We can apply the [single-flip argument](rank_three_network.md#several-critical-lines) on the first simplification with the following replacement for the matching paths. Choose a strong exchange bijection from $U$ to $V$ in the second matroid. Direct each matched pair from the first parallel class of its source to the first parallel class of its destination. Here “first” means the matroid containing the critical lines. Each class has indegree and outdegree at most one. Paths pair the classes used only in $U$ with those used only in $V$. Exchanging all sources on one path retains a base in the second matroid and effects exactly the endpoint exchange in the first simplification. Any required common element is fixed and any excluded class remains excluded. Thus the same two-label argument yields a feasible independent peel. This excludes every case with just one contributing matroid.

**One critical line on each side.** The count-vector argument still works unless both $(2,0)$ and $(0,2)$ occur on the upper boundary with no vector positive in both coordinates. Write $A,B$ for the two lines and choose eligible bases $U,V$ giving these counts respectively. Pick $a,a'\in U\cap A$ and $b,b'\in V\cap B$.

If the bit prescribes omission, either $aa'b$ or $aa'b'$ works. Both are bases of the first matroid, since $b,b'$ are outside the flat $A$. The pair $a,a'$ is independent in the second matroid because it occurs in $U$. Its closure cannot contain both $b,b'$ since they span $B$ and $a,a'$ are outside $B$. Either candidate avoids the excluded class.

If the bit prescribes inclusion of $e$, then $e$ belongs to neither line. The intersection $A\cap B$ is nonempty. Otherwise $s_A+s_B=k+w(E-(A\cup B))\ge k+m\ge4m$. Choose $z\in A\cap B$. The elements $a,a',b,b',z$ are nonloops in both contractions by $e$. For $z$ this follows because each relevant line is a flat avoiding $e$. Color each element by the pair of its parallel classes in the two contractions. A pair extends $e$ to a common base exactly when its colors differ in both coordinates.

Normalize the colors of $a,a'$ to $(0,0),(1,1)$. If any cross pair from $aa'$ and $bb'$ works, it meets both lines. Otherwise the colors of $b,b'$ must each agree in at least one coordinate with both $(0,0)$ and $(1,1)$. They therefore are $(0,1)$ and $(1,0)$ in some order, since they differ in both coordinates. Whatever its color, $z$ differs in both coordinates from some member of this four-point grid. That pair extends $e$ and meets both lines.

This excludes the large diagonal. Hence a minimal failure among arbitrary rank-three SBO pairs must have at least three critical lines, with contributions from both sides. By the structure argument, a simplification on at least eight points contributes at most two. The [paired-port check](paired_ports.md) separately bounds the smallest weight in a minimal two-sided matching instance.

## Checks

[The check script](paired_ports.py) enumerates the decreasing upper segments on the two-count grid, tests the contraction colors including a fresh label for the intersection witness, and checks the omitted-center counting argument on ground sets of size eight through eleven. These tests supplement the proof. The same script performs the finite check used in the separate matching result. See [the recorded output](paired_ports.txt).
