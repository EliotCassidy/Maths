# Zero restriction rank with four exceptional elements

This starts the last open case for four exceptional elements, after the [pair equation](square_REPORT.md). Let $Q$ be the intersection of two matroid base polytopes with the integer decomposition property (IDP). Let $b=(k,w)$ be an integral demand with at most four exceptional elements $D$. We assume that **every** restriction to $K_0$ of a rank slack of value at most three vanishes, in the notation of [the four-exception criteria](fourplane_REPORT.md).

**PROVED, computer-assisted, Theorem 1.** Suppose affine ICP fails at $b$. At any optimal decomposition let $O$ be the list of distinct active columns outside the closed groups, and let $W$ be the contribution of the closed groups and annihilated bases. Then every slack that is nonzero on $K$ is **positive at $W$**, and one of the following holds.

* **(a)** $GO$ has independent columns over the rationals. Then affine ICP fails at $W$. All rows of $G$ are zero or three at $W$, and every slack that is nonzero on $K$ is at least four there.
* **(b)** $GO$ has dependent columns. Then the region $P$ of §1 has dimension four and misses a parity class.

So the outside columns can be removed in case (a) as in dimension three. Case (b) is what is left of the [outside projection lemma](twobase_REPORT.md) in dimension four. The assistance enters only through the solved cases.

**PROVED, computer-assisted, Lemma 2.** In case (b), consider a degree strictly between the extreme degrees of $P$ and of the parity of the missing class. The slice of $P$ there has dimension three. It lies in an unbounded **unit triangular prism**, or in one of four bounded polytopes of width at most four.

**The obstruction.** In dimension three each such slice lies in a single diamond of width two. Every later step of that proof depends on this. In dimension four it is false, and the prisms are an exact counterexample. So the earlier proof does not extend as it stands. This is an obstruction to the method, not a counterexample to ICP.

**SAMPLING.** A search for local obstructions in case (b) found none. See §4.

**SBO or IDP.** Only IDP and the two matroid rank systems are used. Strong base orderability enters only as a source of IDP.

**EXACT.** [Replay](../code/zerorank/README.md) · [Output](../code/zerorank/results.txt). The hand proofs are checked by their author only.

**UPDATE.** The [next report](shapes_REPORT.md) supplies the list of shapes with three or four generators. **OPEN.** Cases (a) and (b), hence the case of zero restriction rank. Also five or more exceptional elements, and [Gijswijt–Regts Question 1](https://arxiv.org/abs/1004.4552).

## 1. Setup

Let $C$ be the cone on $Q$ and $K$ the common kernel of $G$ on the span of the minimal face of $b$. If $K\ne K_0$ then some tight slack has a nonzero restriction, which is excluded. So $\dim K=4$, with coordinates the degree $d$ and $u_1,\dots,u_4$ subject to $\sum u_i=sd$, where $s=r-|H|$. By the [chart](fourplane_REPORT.md#1-low-slacks-and-the-dimension-test) a slack restricts to $K$ as $\lambda d+\epsilon u(S)$ with integral $\lambda$, $\epsilon=\pm1$ and $S\subseteq D$. Every slack that is nonzero on $K$ has value at least four at $b$.

We use optimal decompositions, closed groups with sums $A_i,B_i$ and differences $e_i=B_i-A_i$, annihilated bases $z_j$ with multiplicities $r_j$, parity steps and the triple rule as in [§1 of the two-base report](twobase_REPORT.md#1-setup). These facts do not depend on $\dim K$. In particular the $e_i$ are independent together with any one available $z_j$. Let $I$ be the set of closed rows. Then
$$
W=\sum_i(2A_i+B_i)+\sum_jr_jz_j,\qquad P=\{Y\in C:\ W-Y\in C,\ GY=\mathbf1_I\}.
$$
The list $O$, the rows $I$ and $W$ do not change under parity steps. If $T$ is the sum of a nonempty subset of $O$ and $GT$ is even, then $P$ contains no integral point congruent to $W+T$ modulo two, by the [reserved layer](reserve_REPORT.md#2-the-reserved-layer).

## 2. Proof of Theorem 1

A failure has at least one group, since otherwise there is no parity relation and the support is independent.

**Positive slacks.** Let $G_0$ be the set of slacks that vanish at $W$ but not on $K$. Suppose that it is not empty. Write $G'=G\cup G_0$ and $K'=K\cap\ker G_0$, so $\dim K'\le3$. Every column in a decomposition of $W$ vanishes on $G_0$.

*If $G'O$ has independent columns.* At $W$ the rows of $G'$ have value at most three and nonzero restrictions occur. So $W$ has a decomposition with independent support by [Corollary 2 of the pair report](square_REPORT.md). Add the columns of $O$ with their multiplicities. In a linear relation apply the rows of $G'$ outside $I$. They vanish on all columns of $W$, and the rows in $I$ vanish on $O$. So the coefficients of $O$ are zero, and then the others are. So $b$ has an independent support, a contradiction.

*If $G'O$ has dependent columns.* Since $O$ is independent, $\operatorname{span}O$ contains a nonzero vector of $K'$. A primitive integral one reduces modulo two to the sum $T$ of a nonempty subset of $O$, by the [odd minor argument](line_REPORT.md#2-a-convex-set-of-possible-sums-of-doubles). So $P$ misses the class $W+T$ and lies in a translate of $K'$. All $e_i$, all $z_j$ in use and all steps lie in $K'$. In a failure every state has a dependent support. So we have the situation of the solved cases, with $K'$ in place of the kernel. Those proofs use only the facts of §1, the restrictions of slacks to the kernel and the missing class. They show that parity steps and reallocations end, as follows.

* $\dim K'=3$. Then $K'$ is given by one equation, and there are three cases. If it is $d=0$, use [§3 of the criteria](fourplane_REPORT.md#3-when-the-degree-is-fixed). No annihilated base lies in $K'$. If it is $u_i=ad$, use the [reserved-layer theorems](reserve_REPORT.md) when at most one annihilated base lies in $K'$, and the [projection lemma](uniformtail_REPORT.md#2-the-outside-columns-survive-projection) otherwise, with the [transfer](fourplane_REPORT.md#4-when-one-exceptional-coordinate-is-determined-by-the-low-rows-and-degree). If it is a pair equation, use the reports for [no](diamond_REPORT.md), [one](onebase_REPORT.md) and [several](twobase_REPORT.md) annihilated bases in $K'$. In the last one this is part (a) of Theorem 1.
* $\dim K'\le2$. If at most one annihilated base lies in $K'$, all lists $\{e_i,z_j\}$ are independent. They meet $\operatorname{span}O$, so by the midpoint argument each step is $-\frac12$ times the one before. This is impossible for nonzero integral vectors. Three bases in $K'$ would be collinear, which is impossible for binary vectors. If there are two, they span $K'$. Two groups would be dependent together with one of them, so there is always exactly one group. Every step selects it, and the [planar descent](twobase_REPORT.md#2-planar-states) in the first part of the proof of Lemma 5 applies.

Both cases contradict the failure, so $G_0$ is empty.

**(a)** Suppose $GO$ has independent columns. If $W$ had an independent support, so would $b$, by the argument above with $G$ in place of $G'$. So $W$ fails. Its $G$ values are three on $I$ and zero elsewhere. If a slack nonzero on $K$ were at most three at $W$, then $W$ would have a nonzero restriction and Corollary 2 would apply.

**(b)** Suppose $GO$ has dependent columns. As above, $P$ misses a class $W+T$. The point $W/3$ lies in $P$. Every slack that is nonzero on $K$ is positive at $W/3$ and at $2W/3$. So $P$ contains a neighbourhood of $W/3$ in its translate of $K$. $\square$

## 3. Slices that miss a class

At a fixed integral degree the slice of $P$ is given by integral bounds on the sums $u(S)$. We may shift so that $\sum u_i=0$ and the missing class is that of zero. Call a full-dimensional set $\{a_S\le u(S)\le b_S\}$ with integral bounds a **region**. The planes $u(S)=n$ with $n$ integral divide the space into bounded **chambers**, and a region is a union of chambers.

A **unit prism** is a set where $(u_i,u_j)$ lies in a triangle cut out by $u_i\in[a,a+1]$, $u_j\in[b,b+1]$ and $u_i+u_j\in[c,c+1]$, for two of the four positions, such that the triangle has no corner with both entries even. It is unbounded in the direction that exchanges the two other positions. All its integral points have $(u_i,u_j)$ at a corner of the triangle, so it misses the class of zero.

**Lemma 2, second form.** A region that misses the class of zero lies in a unit prism, or in one of four bounded polytopes up to permutation of positions, sign and even translation. Those not in a unit prism have width at most four in every $u(S)$.

**Proof.** Two chambers in a region are joined by a path of neighbouring chambers in it. So each region in a given one arises by adding neighbouring chambers and taking the smallest region around the result each time. All regions on the way miss the class too. The vertices of regions are half-integral, since the minors of the normals are at most two, so these smallest regions can be computed exactly.

***Computer-assisted:*** [slices.cpp](../code/zerorank/slices.cpp) lists all regions of width at most seven that arise in this way from all chambers. Those outside the unit prisms have width at most four. Adding a neighbouring chamber to any region in the list gives a region that is in the list, lies in a unit prism or contains a point of the class.

It remains to treat regions of larger width outside the unit prisms. Such a region contains a minimal region $R$ that misses the class and is in no unit prism. We show that the width of $R$ is at most four. Suppose $u(S)$ runs from $\alpha$ to $\beta$ on $R$ with $\beta-\alpha\ge5$. By minimality, the regions $R\cap\{u(S)\le\beta-1\}$ and $R\cap\{u(S)\ge\alpha+1\}$ lie in unit prisms. Their intersection is a region where $u(S)$ has width at least three. In a unit prism on positions $i,j$ the sums over $i$, $j$, $\{i,j\}$ have width at most one. If the two prisms used different pairs of positions, every sum would have width at most two on the intersection. So they use the same pair. They also have the same triangle, since the intersection is full-dimensional. Then $R$ lies in this prism, a contradiction.

So $R$ is in the list. Adding chambers to $R$ inside the given region never leads to a unit prism. So by the computation every region on the way has width at most four. This contradicts the larger width. $\square$

The four maximal bounded types contain 10, 10, 13 and 13 integral points. Their bounds are in the [output](../code/zerorank/results.txt). For the first form of the lemma, note that $P$ is convex of dimension four, so its slices strictly between the extreme degrees have dimension three.

## 4. The exact obstruction and a search

**What fails.** In the [pair case](diamond_REPORT.md#2-regions-that-miss-a-parity-class) every two-dimensional slice at the missing parity lies in one diamond. This bounds all group differences of small total degree and leaves a short list of states. Here take the unit prism
$$
u_3\ge0,\quad u_4\ge0,\quad u_3+u_4\le1 .
$$
It misses every point with $u_3$ and $u_4$ odd, and contains $(n,-n,0,0)$ for all $n$. So a missing class no longer bounds the slices. The bounded types are also wider than a diamond. A list of states has to allow for both.

**A search for local obstructions.** A **trap** is a set of states with the same $W$ and a common region $P$ that misses a class, such that every parity step and every reallocation from a state of the set can lead back into the set. Each state must have independent differences, a parity relation, no forbidden triple and $W/3$ in the interior of $P$. In a failure the differences and annihilated bases in use must also be dependent or meet $\operatorname{span}O$. The states reachable from a failure would contain a trap. Since $P$ contains all states, the programs take random maximal regions in a box and compute the largest trap in each.

| Setting | Regions | Traps |
|---|---|---|
| No annihilated base, $\operatorname{span}O\cap K$ of dimension one | 60 | 0 |
| No annihilated base, dimension two | 2000 | 0 |
| One to three annihilated bases available | 380 | 0 |
| Control: dependence on $\operatorname{span}O$ not required | 3 | 2 |

This is **SAMPLING** in bounded boxes, and it proves nothing. If $\operatorname{span}O\cap K$ has dimension three or more and no base is annihilated, the midpoint argument already ends the process. The control shows that the missing class alone is not enough. A proof of case (b) must use that the differences meet $\operatorname{span}O$. In all samples with annihilated bases no state survived the parity steps, so that part may be the easier one.

**Controls.** The opposite-pair control on $M(K_4)$ lacks IDP, which is used in every replacement. C10P has IDP but lacks the [matroid chart](alln_REPORT.md), so its slacks need not restrict to $\lambda d+\epsilon u(S)$.

**Next step.** Case (b) without annihilated bases. By the [midpoint argument](line_REPORT.md#3-why-two-components-cannot-sustain-a-failure) a failure reaches a state with at least three groups there. The **first unmet condition** is an analogue of [Lemma 1 of the pair case](diamond_REPORT.md#2-regions-that-miss-a-parity-class), which lists the zonotopes with three or four generators that miss a class. Lemma 2 gives their slices. For case (a), the [rules T, B, F](square_REPORT.md#2-three-rules) apply once some decomposition of $W$ has three annihilated bases. That part of the earlier reduction has not been extended either.
