# Laminar rounding fails, and the cube without isolated vertices

**Status.** Question 1 remains open.

- **COUNTEREXAMPLE, exact.** [Conjecture 2](rounding_REPORT.md) is false. So is a weaker form with one laminar family. This refutes the method, not ICP or WUC.
- **PROVED, Theorem 2, a second proof.** WUC when one matroid is a partition into pairs and the other is a sparse paving matroid whose nonbases contain no tetrahedron. Splitting in degree two gives this condition.

**CORRECTION.** An earlier version called Theorem 2 new. It is not. [Conjecture P](conjP_REPORT.md) was proved before under the same condition, called (N), without SBO and without finite cases. That IDP implies (N) is Proposition 7(b) of [ssproof](ssproof_REPORT.md). The proof below is different and is kept as a check. Either proof gives (N) implies IDP, which ssproof had checked for $r\le5$.

## 1. The counterexample

Let $E=\{0,\dots,6\}$, $r=3$ and $x=(\frac37,\dots,\frac37)$.

- $M_1$ is $P_7$, with nonbases 024, 135, 016, 236, 456.
- $M_2$ has nonbases 014, 124, 134, 015, 025, 035, 045, 145, 126, 036, 146, 246, 056, 356. Its parallel pairs are $\{1,4\}$ and $\{0,5\}$. It is a gammoid.

Both are SBO. They have 16 common bases, and $x$ satisfies every proper rank bound strictly in both matroids.

**EXACT, two programs without shared code.** For every two laminar families some joint rounding of $x$ is not a common base. It is enough to test the pairs of the 945 binary trees. So Conjecture 2 is false.

**EXACT.** The point is in a saturated simplex of common bases, with weights $\frac17(1,1,1,1,1,2)$ on 012, 023, 034, 245, 346, 156. The whole polytope has a WUC by [Theorem 12](onenode_REPORT.md), as $P_7$ and gammoids are allowed there.

**One family.** Let $M$ have rank $r$ on $2r$ elements, partitioned into pairs, and let $x$ be a convex combination of bases that are transversals of the pairs. Conjecture S said that, for $M$ SBO, there is one laminar family for which every transversal rounding $x$ is a base. For $M=M_1\oplus M_2^*$ with pairs $\{e,e'\}$ the transversal bases are the common bases, by $B\mapsto B\cup(E\setminus B)'$. So Conjecture S also implies Question 1. This is the reduction of [Theorem 15](nodecube_REPORT.md). It allows sets that mix elements and copies, and follows from Conjecture 2 for such sums.

**EXACT, two programs without shared code.** Conjecture S is false for the same pair, with $x_e=\frac37$ and $x_{e'}=\frac47$. Exhaustive search over compatible families of the 7,680 useful splits finds none.

**How common is it?** One program enumerated the full-dimensional cells of the arrangement $x(S)\in\mathbb Z$ and tested every labelled SBO pair at each.

| Elements, rank | Cells up to symmetry | Cells with a failure |
|---|---|---|
| 6, 2 and 3 | 20 and 38 | 0 |
| 7, 2 | 134 | 0 |
| 7, 3 | 513 | 106, always with $P_7$ on one side |

Ten of the failures were decided again by a second program. Lower-dimensional cells were not enumerated. This sweep is not replayed here.

**Why the earlier searches missed it.** The partner has parallel elements, so it is not paving. The earlier samples were almost all paving matroids.

## 2. Sparse paving against pairs

Identify transversals with vertices of $\{0,1\}^r$. In a sparse paving matroid two nonbases of size $r$ differ in at least two exchanges. So the forbidden vertices are pairwise non-adjacent. A **tetrahedron** is one parity class of a three-dimensional face of the cube.

**Theorem 2.** Let $X\subset\{0,1\}^r$ be pairwise non-adjacent, let $G$ be its complement, nonempty, and $P=\operatorname{conv}G$. The following are equivalent.

1. $X$ contains no tetrahedron.
2. Every lattice point of $2P$ is a sum of two points of $G$.
3. $P$ has a WUC by simplices of $G$. In particular it has ICP in every degree.

Hence for a sparse paving matroid and a partition into pairs, splitting in degree two implies ICP in every degree.

*Proof.* (3) implies (2), since a lattice point of $2P$ is an integer combination of one simplex of the cover. For (2) implies (1), suppose the even class of a 3-face is in $X$. Its centre is the mean of the four odd vertices. If twice the centre is a sum of two points of $G$, they lie in the face and are antipodal. One of them is even, a contradiction.

For (1) implies (3) use induction on $r$. The cases $r\le3$ are finite (**EXACT**, §3). The condition passes to faces of the cube. For $r\ge2$, deleting pairwise non-adjacent vertices cuts off disjoint corners, so $P$ is the cube with the inequalities
$$\delta_z(p):=|p-z|_1-1\ge0\qquad(z\in X).$$

Let $p\in P$ be interior to the cube and $r\ge4$. Let $s$ be the smallest of all $p_i,1-p_i$. By symmetry $p_1=s$. Then $s\le\frac12$ and all coordinates are in $[s,1-s]$. Let $F$ be the facet where the first coordinate is 0. For $v\in G$ with $v_1=1$ put $q=(p-sv)/(1-s)$. It is in $F$. It is in $\operatorname{conv}(G\cap F)$ if and only if
$$\delta_z(p)\ge s\,(d(v,z)-1)\qquad\text{for all }z\in X\cap F, \tag{1}$$
where $d$ is the Hamming distance. If this fails say that $z$ **blocks** $v$. If some $v$ is not blocked we finish by induction. Indeed $q$ is in a saturated simplex of $G\cap F$, and adding $v$ keeps it saturated, since the first coordinate is 1 at $v$ and 0 on the others.

If $X\cap F$ is empty, any $v\in G$ with $v_1=1$ works. Otherwise use
$$\delta_z+\delta_w\ge d-2+2s(r-d),\qquad d=d(z,w), \tag{2}$$
for distinct $z,w\in X\cap F$. It holds because a coordinate where they differ contributes 1 and any other at least $2s$. Let $x\in X\cap F$ have the smallest $\delta$. Write $e_i$ for the flip of coordinate $i$.

*First choice,* $v=x+e_1$. It is in $G$, and $x$ does not block it. Suppose $y$ does, and $d=d(x,y)$. Then $\delta_x\le\delta_y<sd$, so (2) gives $2s(2d-r)>d-2$. As $2s\le1$, $d\ge r-1$. So $y$ is the vertex of $F$ opposite to $x$, and $\delta_y<s(r-1)$.

*Second choice.* Assume this. At most one $z\in X\cap F$ has $\delta_z<s(r-2)$. For two of them (2) would give $d-2<2s(d-2)$. So every $z\ne x$ has $\delta_z\ge s(r-2)$ and can only block $v$ with $d(v,z)=r$, its antipode in the cube. Also $\delta_x+\delta_y=r-3+2s$, so
$$\delta_x>r-3+2s-s(r-1)=(1-s)(r-3)\ge s(r-3).$$
So $x$ does not block $v$ when $d(v,x)-1\le r-3$. Hence such a $v$, with $v_1=1$, is good unless $v\in X$ or its antipode $\bar v\in X$.

Take $v=x+e_1+e_i$ with $i\ge2$. Its antipode is $y+e_i$, which is adjacent to $y\in X$ and so is not in $X$. If no such $v$ is good, then all $x+e_1+e_i$ are in $X$. If $r\ge5$, take next $v=x+e_1+e_i+e_j$. It is adjacent to a vertex of $X$, so it is not in $X$. Its antipode is $y+e_i+e_j$. If none of these is good, then $y$, $y+e_2+e_3$, $y+e_2+e_4$, $y+e_3+e_4$ are in $X$. That is a tetrahedron, a contradiction.

If $r=4$, we are left with $X\supseteq\{x,\ y,\ x+e_1+e_2,\ x+e_1+e_3,\ x+e_1+e_4\}$. Equality holds: every other vertex is adjacent to one of these or completes a tetrahedron with $x$ and two of the last three. This single set has a unimodular triangulation with 19 simplices (**EXACT**, §3). $\square$

**What this says about the hypotheses.** An SBO matroid satisfies (1), since a tetrahedron gives an $M(K_4)$ minor. But the proof uses only splitting. So the theorem is not a step that uses SBO.

## 3. Checks

[`code/onefamily/check.py`](../code/onefamily/README.md) uses integers and fractions.

- **EXACT.** All sets $X$ without tetrahedron for $r\le3$: each has a unimodular triangulation by $G$, or $P$ is a point or a diagonal of a square. The exceptional set for $r=4$ has one with 19 simplices, which fill the volume $4!-5$.
- **EXACT, at samples.** The choices in the proof were replayed for all 597 sets with $r=4$ and at random rational points for $r=5,6,7$. Each inequality used in the proof is asserted.
- **CONTROL.** With the four even vertices of the 3-cube deleted, the centre is a mean of four vertices but not of two. This is $M(K_4)$ with opposite pairs.

- **EXACT.** `refute.py` checks the counterexample to Conjecture 2 by both routes, and the saturated simplex. `onefamily.py` and `bb.cpp` each refute Conjecture S.

## 4. First unmet condition

Two laminar families are too rigid once $P_7$ appears. The proof of [Theorem 1](rounding_REPORT.md) needs only cells that are themselves covered. A replacement should allow cells from gammoids together with $P_7$-type nodes, as in [coning](coning_REPORT.md). **UPDATE.** No list of nodes of bounded size is enough, by the [cells report](cells_REPORT.md). Any candidate should be tested first at the point above, and with partners that have parallel elements. The cover by cells of one matroid at a time is limited by [AG(2,3)](ag23_REPORT.md).
