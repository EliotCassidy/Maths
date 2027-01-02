# Gap walls

**Status.** Theorem 1 and Lemmas 2 and 3 are PROVED. The lemmas use SBO itself and not only IDP. A local rule that would have finished the argument is **refuted**. Question 1 remains open.

## 1. An uncovered point forces a gap wall

Let $P$ be a lattice polytope. Let $\sigma=\tau\cup\{v\}$ be a saturated simplex of vertices with $\dim\sigma=\dim P$. The **height** $h$ is the integral form that is $0$ on $\tau$ and $-1$ at $v$. Call $\tau$ a **gap wall** if $h$ is positive at some vertex of $P$ but never equal to 1.

**Theorem 1 (PROVED).** Suppose $P$ has a saturated simplex of full dimension and an uncovered point. Then there are $\sigma$ and $\tau$ as above such that $\tau$ is a gap wall. Moreover some point in the relative interior of $\tau$ is in the interior of no saturated simplex, and the points just beyond it are uncovered by full-dimensional saturated simplices.

*Proof.* Let $C$ be the union of the saturated simplices of full dimension. It is closed. The uncovered set is open in $P$, so it meets the interior of $P$ outside $C$. Join it by a path in the interior of $P$ to an interior point of such a simplex. Choose the path polygonal, avoiding all faces of codimension two of these simplices and crossing their facets transversally. Follow it from $C$ and let $y$ be a point where it leaves $C$. Then $y$ is in the relative interior of a facet $\tau$ of some $\sigma$, and is interior to no saturated simplex. As $y$ is interior to $P$, some vertex has $h>0$. If $h(u)=1$, then $\tau\cup\{u\}$ is saturated and contains the points just beyond $y$. This is a contradiction. $\square$

**Corollary.** A pair without gap walls has WUC, if it has a saturated simplex of full dimension.

## 2. What SBO says at a wall

Let $u,v$ be common bases of an SBO pair. Take any strong exchange bijections between them in the two matroids. Their union splits into cycles. Swapping any set $X$ of cycles gives common bases $u_X,v_X$ with $u_X+v_X=u+v$. Write $h(X)=h(u)-h(u_X)$. This is additive over cycles, and $h(u)-h(v)$ is the value for all cycles.

**Lemma 2 (PROVED).** Let $\tau$ be a gap wall, $m\ge2$ the least positive height, $h(u)=m$ and $h(v)=-1$. Then no set $X$ of cycles has $1\le h(X)\le m$. In particular some cycle has $h\ge m+1$.

*Proof.* No base has a height strictly between $0$ and $m$. The heights of $u_X,v_X$ are $m-h(X)$ and $h(X)-1$. If $1\le h(X)\le m-1$, the first is strictly between. If $h(X)=m$, the second is $m-1$, which is. The cycles have total $m+1$. So some cycle is positive, and then it is at least $m+1$. $\square$

**Lemma 3 (PROVED, for any integral form $h$).** Among all pairs of common bases with $h(u)>0>h(v)$ take one with $|u\setminus v|$ least. For every choice of bijections there is either one cycle, or there are two cycles and $h(v)=-h(u)$. In the second case the two bases $u_X,v_X$ have height 0.

*Proof.* Let $X$ be a nonempty proper set of cycles. Then $u_X$ is closer than $v$ to $u$, and closer than $u$ to $v$. If $h(u_X)>0$, the pair $u_X,v$ is closer. If $h(u_X)<0$, the pair $u,u_X$ is closer. So $h(u_X)=0$ and $h(X)=h(u)$ for every such $X$. With three cycles this gives $h(u)=h(C_1)+h(C_2)=2h(u)$, which is false. With two cycles, $h(u)-h(v)=2h(u)$. $\square$

Here $M(K_4)$ with opposite pairs shows what SBO excludes. There two bases can differ in two independent pairs with no way to change only one of them.

**EXACT.** `gapwall.py` checked Lemma 2 for 6,501 choices at 94 gap walls, and Lemma 3 for 770 choices. Two cycles occurred 37 times. In all 6,501 cases exactly one cycle was positive. Lemma 2 does not prove that.

## 3. A local rule, refuted

By Theorem 1, WUC would follow if every point $y$ in the interior of a gap wall were interior to some saturated simplex. The simplest way is to use one base on each side. Let $h(u)=a>0$ and $h(v)=-b<0$, and write $b\,u+a\,v=\sum_{w\in\tau}c_ww$. Let $y=\sum\lambda_ww$, and let $w$ maximise $c_w/\lambda_w$. Then $y$ is interior to the simplex on $u,v$ and $\tau\setminus w$, which has index $c_w$.

**Statement tried.** For SBO pairs, at every gap wall and generic $y$, some $u,v$ give $c_w=1$.

**REFUTED (EXACT).** `flipchk.py` checks 21 points, for gluings of $P_7$, $X_8$ and $AG(2,3)$ with their duals, in dimension six. At each one every pair $u,v$ has $c_w\ne1$, without ties. So more than two bases off the wall are needed. All 21 points are interior to a saturated simplex, so they are not counterexamples.

Random points do not show this. It took annealing of $\lambda$ to find them.

## 4. Search at gap walls

Theorem 1 says where to look for a counterexample.

**SAMPLING, floating point.** Random saturated simplices were tested for gap walls, and points just beyond these walls for a saturated simplex. The weights were annealed to make such simplices rare. Eight families were used: nine-element types against each other and against earlier types, $AG(2,3)$, hard pairs, and sums of up to four of $P_7$, $X_8$, $Y_8$ and their duals, of dimension up to 12.

- 190,592,943 walls gave 20,757 gap walls. Of these, 18,201 come from $AG(2,3)$ with its dual.
- All 32,132 points tested beyond them were covered.
- **CONTROL.** With $M(K_4)$ as an extra node, 4,610 gap walls gave five uncovered points.

Gap walls are rare. Among 40,885,787 walls of hard pairs there were 107.

## 5. First unmet condition

Show that for an SBO pair every point of a gap wall is interior to a saturated simplex. By Theorem 1 this would answer Question 1. The simplex of full dimension that the theorem needs exists in a smallest failure. Take a facet $F$ of $Q$. It is covered, so it has a saturated simplex of dimension $\dim F$. Its primitive form $g$ takes the value 1 at some integral point of a multiple of $Q$. By IDP that point is a sum of common bases, so $g=1$ at one of them. Add it to the simplex. Lemmas 2 and 3 describe the closest bases on the two sides, but one pair of bases is not enough by Section 3.

## 6. Replay

See [`code/deep`](../code/deep/README.md).
