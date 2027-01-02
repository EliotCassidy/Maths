# Large coordinates: faces in place of simplices

**Status.** For a simplex, large coordinates are a real obstruction to two swaps (EXACT). For a pair of faces they are controlled by a facet lemma, PROVED in the [self-dual class](selfdual_REPORT.md). A theorem then covers every point of a cell of index two under three conditions on heights. About half of the sampled cells satisfy them. The self-dual class and Question 1 remain open.

**Checked first.** The [level report](level_REPORT.md#3-what-the-insertion-does-to-the-lattice) already has the determinant formulas for simplices and names large coordinates on light vertices as the obstacle. I found no published result on lowering an index of two in this setting.

**UPDATE.** The [next report](prime_REPORT.md) shows that every point of these cells is in a simplex of odd index.

## 1. Simplices: the case is a real obstruction

**REFUTED (EXACT).** Two swaps need not suffice for a half-sum of four vertices. The [known failure](swaps_REPORT.md) on six elements has such a half-sum. It has one decomposition into two bases, and its half-integral base has coordinates $\frac12,\frac12,2,1,-\frac12,-\frac32,-1$. So the bound in Lemma 1 there cannot be dropped.

## 2. Facets of a cell

Let $Q$ be a full-dimensional delta-matroid polytope with IDP and $e$ a coordinate. A **cell** is $C=\operatorname{cone}F_0\oplus\operatorname{cone}F_1$ for faces $F_i$ of $Q\cap\{x_e=i\}$ with $L_0\oplus L_1=\mathbb R^{V\setminus e}$, in homogeneous coordinates. Let $L=\mathbb Z^{V}\oplus\mathbb Z$ and let $L'$ be the lattice spanned by the vertices of $F_0$ and $F_1$. By [Lemma 2 there](selfdual_REPORT.md#2-where-the-factor-two-comes-from) the index of $L'$ is $2^c$, where $c$ counts components with a circuit.

**Lemma 1 (PROVED).** Each facet of $C$ is $h=0$ for a functional $h\ge0$ on $C$, integral on $L'$, whose part on $V\setminus e$ is of one of two kinds.

* **Kind A.** All entries are in $\{0,\pm1\}$. Then $h$ is integral on $L$.
* **Kind B.** The entries are $\pm\frac12$ on one component with a circuit and 0 elsewhere.

If $c=1$, then $h$ of kind B is half-integral exactly on $L\setminus L'$.

*Proof.* A facet of $C$ comes from a facet of one $F_i$, hence from a facet of one block $B$. Let $a$ be the part of $h$ on $V\setminus e$. It vanishes on the directions of all other blocks. So up to signs it is constant on every other balanced block and 0 on every other unbalanced block. Since the directions span, every component has exactly one circuit or exactly one unbalanced block.

If $B$ is unbalanced, $a$ restricted to $B$ is a facet normal of a full-dimensional delta-matroid polytope, with entries in $\{0,\pm1\}$. The rest of the component is a tree of blocks hanging off $B$, and the values are carried along it. If $B$ is balanced, reflect so that it is a connected matroid. Its facets are given by $x(S)$, and $a=\chi_S+t$ on $B$ for some number $t$, up to a sign. If the component has an unbalanced block, one element of $B$ leads to it and has value 0. So $t\in\{0,-1\}$. If $B$ is not on the circuit, one element leads to the circuit. Carrying a value around the circuit changes its sign, as the roots on it are independent. So this value is 0 and again $t\in\{0,-1\}$. If $B$ is on the circuit, two of its elements $u,u'$ are on it and $a_u=-a_{u'}$. If both or neither are in $S$, then $t\in\{0,-1\}$. If exactly one is in $S$, then $1+t=-t$ and $t=-\frac12$. Then $a=\pm\frac12$ on $B$, and on the whole component since nothing in it is unbalanced.

The entry at $e$ and the constant are fixed by $h=0$ at one vertex of each side. In kind A they are integers. In both kinds $h$ is integral on $L'$, since it is so on roots. For $c=1$ and kind B, $2h$ modulo 2 is a homomorphism on $L$ that vanishes on $L'$ and is not zero. Its kernel has index two and is $L'$. $\square$

So coordinates of arbitrary size come from the choice of a simplex inside a face. The functionals of the face have small entries.

## 3. Corners

Let $c=1$ and let $b,b'$ be common bases with $q=b+b'\in C\setminus L'$. One of them, say $b$, is not in $L'$. Write $s_h=h(b)$ and $t_h=h(b')$. Kind A has integral $s,t$. Kind B has $s$ half-integral and $t$ integral. For $p$ in the interior of $C$ let
$$R(p)=\{(x,y)\ge0:\ p-xb-yb'\in C\}=\{(x,y)\ge0:\ xs_h+yt_h\le h(p)\text{ for all }h\}.$$
This is a polygon. Each corner other than the origin is a cell for $p$. It is spanned by $b$, $b'$ or both, and by a face of $C$.

**Lemma 2 (PROVED).** Let $p$ be generic. The index of the lattice of a corner divides

* $2s_h$ at the end on the $x$-axis and $2t_h$ at the end on the $y$-axis, where $h$ is the edge there,
* $2|s_ht_{h'}-s_{h'}t_h|$ where the edges of $h$ and $h'$ meet.

*Proof.* At a corner $p-xb-yb'$ is in the relative interior of a face $H$ of $C$, of codimension one or two as $p$ is generic. Here $H=H_0\oplus H_1$ with faces $H_i$ of $F_i$. They have IDP, so their vertices span all lattice points of their linear spans, and together they span $L'\cap\operatorname{lin}H$. The functionals are integral on $L'/(L'\cap\operatorname{lin}H)$. So the index with respect to $L'$ divides the stated determinant without the factor 2, in the sense that the quotient is the index of the lattice of functionals. Since $L'$ has index two in $L$, the factor 2 follows. $\square$

**Theorem 3 (PROVED).** Suppose all heights satisfy $|s_h|,|t_h|\le1$, that $h(q)=0$ for kind A and that $h(q)=\frac12$ for kind B. If $F_0$ and $F_1$ have WUC, then every point of $C$ is in a unimodular simplex of common bases.

*Proof.* It suffices to treat generic $p$. Kind A has $(s,t)\in\{(1,-1),(-1,1),(0,0)\}$ and kind B has $(s,t)\in\{(\frac12,0),(-\frac12,1)\}$. Follow the boundary of $R(p)$ from the $x$-axis to the $y$-axis. The normals $(s,t)$ turn counterclockwise, in the order $(1,-1),(\frac12,0),(-\frac12,1),(-1,1)$. The diagonal leaves $R(p)$ through an edge with $s+t>0$, which is of kind B.

If there is an edge $(\frac12,0)$, its first end is on the $x$-axis or on an edge $(1,-1)$. Lemma 2 gives index 1 in both cases. Otherwise there is an edge $(-\frac12,1)$. It is not the first, since $s<0$. So the edge before it is $(1,-1)$, and the determinant is $\frac12$. So some corner has index 1. Its face $H$ is the join of faces of $F_0$ and $F_1$, which have WUC. A unimodular simplex of $H$ around $p-xb-yb'$ together with $b,b'$ is unimodular and contains $p$. $\square$

**Remark.** The same argument covers $p$ when kind A also has $h(q)=1$, that is $(1,0)$ or $(0,1)$, as long as $R(p)$ has an edge $(\frac12,0)$, or an edge $(-\frac12,1)$ not directly preceded by $(1,0)$. What is left are the points where all edges are of kind A, or where $(1,0)$ directly precedes $(-\frac12,1)$.

## 4. Tests

**EXACT.** [`cells.py`](../code/selfdual/cells.py) takes 1,000 cells of index two on five to seven elements. The facet lemma agrees with brute force in all 851 cells with at most nine vertices. In 999 cells some pair has all heights at most one. In 520 cells some pair satisfies all hypotheses of Theorem 3. At 3,537 random points of these a corner of index one was found each time.

**SAMPLING over cells.** The heights of the best pair, for cells from all types on five elements and the earlier lists on six and seven:

| Elements | Cells | All heights at most one |
|---|---|---|
| 5 | 4,000 | 3,999 |
| 6 | 4,000 | 3,999 |
| 7 | 1,000 | 1,000 |

The two exceptions have height $\frac32$ on kind B.

**SAMPLING, floating point, points annealed against the statement.** Is $p$ covered by simplices on $F_0$, $F_1$ and the two bases of one decomposed half-sum, or of all of them together?

| Elements | Cells | Points | One pair fails | All pairs together fail | All common bases fail |
|---|---|---|---|---|---|
| 4 | 26,721 | 80,162 | 0 | 0 | 0 |
| 5 | 76,623 | 229,864 | 1 | 1 | 0 |
| 6 | 48,181 | 144,540 | 45 | 21 | 0 |

So a cell and its half-sums nearly always suffice, but **not always**. The hypotheses of Theorem 3 cannot simply be dropped. SBO was not tested.

**CONTROL.** For $M(K_4)$ with opposite pairs the half-sum has no decomposition, so there is no pair $b,b'$.

## 5. First unmet condition

* Kind A facets with $h(q)=1$, at the points in the remark. There another half-sum or another coordinate is needed.
* A proof that a pair with heights at most one exists.
* Index $2^c$ with $c\ge2$.

See [`code/selfdual`](../code/selfdual/README.md).
