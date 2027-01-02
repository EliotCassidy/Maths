# Removing two bases onto any wall

**Status.** Theorem 1 is PROVED, for every lattice polytope. It weakens what is needed from [Conjecture Peel 2*](peel_REPORT.md), which remains open. So does Question 1.

## 1. The rule

Peel 2* asks for two bases whose removal makes two rank or coordinate inequalities tight, with determinant $\pm1$. The second inequality can be replaced by a wall between two simplices of a cover. For one base this is the wall case of the [coning report](coning_REPORT.md).

Let $P$ be a lattice polytope and $f\ge0$ an integral linear form on the cone over $P$. Let $F=P\cap\{f=0\}$, and let $p\in P$ have $0<s=f(p)<1$. Take vertices $u\ne v$ with $f(u)=f(v)=1$, and put
$$q(t)=\frac{p-s\,(tu+(1-t)v)}{1-s}.$$
As $t$ varies, $q(t)$ moves on a line in direction $v-u$, on which $f=0$.

Let $\sigma$ be a saturated simplex of vertices of $F$ with $q(t_0)\in\sigma$ for some $t_0\in[0,1]$, and suppose $u-v=\sum_{w\in\sigma}c_w w$ in homogeneous form. The $c_w$ are integers with sum 0. Let $[\alpha,\beta]$ be the set of $t\in[0,1]$ with $q(t)\in\sigma$.

**Theorem 1 (PROVED).**

1. If $\alpha=0$ or $\beta=1$, then $p$ lies in a saturated simplex.
2. Otherwise let $w$ be a vertex of $\sigma$ whose weight vanishes at $\alpha$ and not on all of $[\alpha,\beta]$, or the same at $\beta$. Then $p\in\operatorname{conv}(\{u,v\}\cup\sigma\setminus w)$. This is a simplex of index $|c_w|$.

So $p$ is covered if $|c_w|=1$ for some such $w$.

*Proof.* As $f(u)=1$ and $f=0$ on $\sigma$, the simplex $u\cup\sigma$ is saturated, and so is $v\cup\sigma$. At $t=1$ or $t=0$ only one of $u,v$ is used. This gives the first part.

Otherwise $0<\alpha$ or $\beta<1$ at the end in question, and $q(t)$ is in $\sigma\setminus w$ there. So $p$ is in the stated hull. The weight of $w$ in $q(t)$ has slope $-\frac{s}{1-s}c_w$ in $t$. It is not constant, so $c_w\ne0$. The vectors $u$ and $\sigma$ are a basis of the lattice points in their span. Replacing $w$ by $v=u-\sum c_i w_i$ changes the determinant to $\pm c_w$. $\square$

**Corollary 2 (PROVED).** Take a pair where WUC fails with $\dim Q$ smallest, an uncovered point $p$, and $f,u,v$ as above with some $q(t)\in Q$. Then every saturated simplex $\sigma$ of $F$ that meets the segment in more than one point has $c_w\ge2$ for some $w$ and $c_{w'}\le-2$ for some $w'$. So every wall that the segment crosses, in any cover of $F$, has lattice height at least two in direction $u-v$.

*Proof.* $F$ is covered as a proper face. The segment changes $\sigma$'s weights, so $u-v$ is in its span. By Theorem 1 both ends are of the second kind, and the weight that vanishes at $\beta$ decreases while the one at $\alpha$ increases. $\square$

It also follows that $p$ is in a simplex with $u,v$ whose index $k\ge2$ is $|c_w|$, and in which both facets opposite $u$ and $v$ are saturated.

## 2. Exact test

`wall.py` takes 186 points: the 163 [blocked points](deep_REPORT.md), where no single base can be removed, three near them, and the 20 points with the smallest blocking sums. It draws pairs $u,v$ and one simplex for each.

- **EXACT.** In all 5,096 crossings the index computed from the matrix equals $|c_w|$.
- **EXACT.** Of these, 3,328 have $|c_w|=1$. All 186 points are covered by this rule. They were known to be covered.
- At 2,392 of the 3,328 crossings the segment continues beyond the wall inside $F$. So these walls are not facets, and the rule goes beyond rank and coordinate inequalities. That it continues was tested in floating point.
- **CONTROL.** $M(K_4)$ with opposite pairs at the centre gives no crossing. There the remainder is in the facet only at $t=\frac12$, so the segment is a single point and $u-v$ is not in the span.

## 3. Equal weights do not help

[Earlier short runs](peel2_REPORT.md) found that two bases could always be removed with weight $m/2$ each, where $m$ is the least positive slack. A failure would have been a step against Peel 2*, through direct sums. So this was attacked directly.

**SAMPLING, floating point.** Among 25,375,363 points, on $P_7$ pairs, the 1,267 hard pairs and transversal matroids, the largest total for two equal weights was never below $1.259\,m$. The smallest ratios agree with $\frac1m-1$ near the centres, for example $\frac54$ at $(\frac49)^9$.

Two conclusions.

- The same property held at every sampled point for $M(K_4)$ with opposite pairs. So it does not separate SBO pairs from the known failure, and a proof through equal weights alone cannot work. What fails there is the determinant.
- The values suggested that the largest total is always at least $1-m$. That is **false**: for $U_{1,3}$ with itself at $(\frac12,\frac14,\frac14)$ it is $\frac12$, and $1-m=\frac34$.

## 4. First unmet condition

Two things are missing for a proof from Corollary 2.

1. A pair $u,v$ with $f=1$ must exist for which $q(t)\in Q$ on a segment of positive length. This was so at all 186 points. At $M(K_4)$ it fails. It is not proved for SBO pairs, and [F12](convt_REPORT.md) shows that it cannot be combined with a rank inequality as the second wall.
2. Some such segment must cross a wall of height one. The choice of $f$, $u$, $v$ and of the cover of $F$ is free. SBO should enter here, as exchanges give many relations $u+w=v+w'$. If $w,w'\in\sigma$, such a relation gives $c_w=-1$ and $c_{w'}=1$, so $p$ is covered.

## 5. Replay

See [`code/deep`](../code/deep/README.md).
