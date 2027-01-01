# The pair equation when no base annihilates the low rows

**PROVED, computer-assisted, Theorem 1.** Let $Q$ be the intersection of two matroid base polytopes and suppose $Q$ has the integer decomposition property (IDP). This includes every pair of strongly base orderable matroids. Let $b=(k,w)$ be an integral demand with $w\in kQ$ and at most four exceptional elements. Use the chosen bits and the list $G$ of rank slacks of value at most three from [the four-exception report](fourplane_REPORT.md). Suppose the restrictions of these slacks to $K_0$ span a single pair equation $u_1+u_2=ad$. If **no common base in the minimal face of $w/k$ makes every row of $G$ zero**, then $w$ is a sum of $k$ common bases whose distinct members are affinely independent. Any number of further pair splits is allowed, and there is no bound on degree, rank or face dimension.

The finite part is an exhaustive enumeration in [Lemma 1](#2-regions-that-miss-a-parity-class), for parallelepipeds of total degree at most six. The rest is a hand proof.

**PROVED, Corollary 2.** Write $r$ for the common rank. In the pair case, a failure of affine ICP requires $a\in\{0,1,2\}$ and $r-|H|-a\in\{0,1,2\}$. It also requires a common base in the minimal face annihilating $G$. By [Corollary 3 of the earlier report](fourplane_REPORT.md#5-a-pair-equation-with-only-one-further-pair-split), it further requires both other pair splits in every rank description, or four such bases.

**EXACT.** [Replay](../code/diamond/README.md) · [Output](../code/diamond/results.txt).

**UPDATE.** The [next step](onebase_REPORT.md) settles the pair case when no optimal decomposition uses two distinct annihilated bases. It also [rechecks Lemmas 1 and 5](onebase_REPORT.md#6-audit-of-the-previous-step) with separate code. **OPEN.** The pair case with two such bases in one decomposition, the case of zero restriction rank, and [Gijswijt–Regts Question 1](https://arxiv.org/abs/1004.4552). The conclusion is affine independence over the rationals. It does not give a weak unimodular cover.

**What is new in the method.** The normals $x+y$ and $x-y$ have determinant two, so slices can have half-integral vertices. Rounding is avoided as follows. In each degree of the missing parity, a slice must avoid the interiors of half the cells of a checkerboard of diamonds, so it lies in a single diamond. This confines a failure to a few shapes, and the parity replacements then terminate.

## 1. Setup

Let $C$ be the cone on $Q$ and $K$ the common kernel of $G$ on the span of the minimal face. If $\dim K\le2$, use [Theorem 68](descent_REPORT.md). Otherwise $K$ is the whole solution space of the pair equation in $K_0$, of dimension three. Coordinates are
$$
(d,x,y),\qquad x=u_1,\quad y=u_3,\quad u_2=ad-x,\quad u_4=a'd-y,\quad a'=r-|H|-a .
$$
They identify the integral points of $K$ with $\mathbb Z^3$. Let $\mathcal N$ consist of $0,\pm x,\pm y,\pm(x+y),\pm(x-y)$. On $K$ a rank slack equals $(r_i(S)-|S\cap H|)d-u(S\cap D)$. Each trace of $S$ on $D$ gives an integer multiple of $d$ plus a member of $\mathcal N$. The same holds for coordinate bounds.

A **region** is a set of points in a translate of $K$ by an integral point given by inequalities $g\ge0$, where $g$ has linear part $f+\lambda d$ with $f\in\mathcal N$, $\lambda\in\mathbb Z$, and $g$ is integral on integral points. Cone points with $G$ prescribed form a region, as do those whose complement in a fixed integral point is also in $C$. Integral shears $(x,y)\mapsto(x,y)+d(m,n)$, reversal of $d$, sign changes and interchange of $x,y$ preserve regions.

Assume affine ICP fails. Use the optimal decompositions, closed groups, outside list $O$ and notation of [§3 there](fourplane_REPORT.md#3-when-the-degree-is-fixed). Those arguments do not use that $d$ vanishes on $K$ until the parity test. With $A_i,B_i$ the sums of doubles taken once and of singletons, write
$$
e_i=B_i-A_i,\quad X=\sum A_i,\quad W=\sum(2A_i+B_i),\quad S=\sum e_i=W-3X .
$$

The facts needed are these.

* **(a)** The $e_i$ lie in $K$ and are independent, so there are at most three groups. Parity relations are exactly the nonempty sets $J$ of groups with $\sum_Je_i$ even. The support is independent if there is none.
* **(b)** A parity step on $J$ changes $X$ by $\frac12\sum_Je_i$. The new differences on those rows sum to $-\frac12\sum_Je_i$. The row set $I$, the list $O$ and $W$ are unchanged.
* **(c)** If all rows are replaced and at most two groups result, the next step must again replace all rows. In general, at a state with at most two groups, the next step replaces exactly the rows just replaced. This is the [midpoint argument](line_REPORT.md#2-a-convex-set-of-possible-sums-of-doubles). A failure makes the span of the $e_i$ meet $\operatorname{span}O$, consecutive steps are then parallel, and parallel nonempty selections of independent differences coincide.
* **(d)** Some state has three groups, by [Theorem 71](line_REPORT.md#3-why-two-components-cannot-sustain-a-failure). It supplies a nonempty subsum $T$ of $O$, congruent modulo two to an integral point of $K$, with $GT$ even. Fix this $T$. By the [reserved layer](reserve_REPORT.md#2-the-reserved-layer), at every later optimum the region
$$
P=\{Y\in C:\ W-Y\in C,\ GY=\mathbf 1_I\}
$$
contains no integral point congruent to $W+T$. Call this parity class $m$. Both $P$ and $m$ are fixed from now on. At every state $P$ contains the parallelepiped $Z=X+\sum_i[0,1]e_i$.
* **(e) Reallocation.** Divide the groups into collections. For a collection with sums $A,B$, let $\alpha,\beta$ be integral cone points with the same $G$ values as $A$. If the sum of all $2\alpha+\beta$ is still $W$, decompose each $\alpha$ twice and each $\beta$ once. The result is again optimal, and each collection yields at least one group. We cannot have $\alpha=\beta$, since this would give a new triple.

An integral point of $K$ is called spatially odd if $(x,y)$ is nonzero modulo two.

## 2. Regions that miss a parity class

**Checkerboard observation.** Fix a degree $d\equiv m$. The lines $x+y\in$ odd and $x-y\in$ odd, in coordinates centred at a point of class $m$, cut the plane into diamonds $|x-i|+|y-j|\le1$ with $i\equiv j$. They are centred alternately at points of class $m$ and of class $m+(0;1,1)$. An edge always separates the two kinds. Suppose a region misses $m$. Then its slice avoids every open $m$-diamond. Indeed some slack is at most $-1$ at the centre, and every $f\in\mathcal N$ has absolute value below one on the open diamond about its centre, so that slack is negative throughout. By convexity a two-dimensional slice therefore lies in **one** closed diamond centred at class $m+(0;1,1)$.

**Lemma 1.** Let a region contain $Z=X+\sum_{i=1}^3[0,1]e_i$ with independent integral $e_i$, and miss $m$. After the symmetries above, a relabeling and sign changes of individual $e_i$, one of the following holds.

1. **Tube.** $e_1=(a;1,1)$, $e_2=(b;1,-1)$, $e_3=(c;0,0)$ with $c\ne0$. The class $m$ has spatial part equal to that of the centre of $Z$ plus $(1,1)$, along the axis direction.
2. **Degrees $(1,1,0)$.** The degree of $m$ has the parity of the two extreme degrees of $Z$. Here $e_3=(0;gv)$ with $v$ one of $(1,0),(0,1),(1,1),(1,-1)$, and $e_1-e_2$ is congruent modulo two to zero or $(0;v)$.
3. **Rigid.** The degrees are $(0,0,2)$ or $(1,1,2)$. The $e_i$ are nonzero and distinct modulo two and their sum is even.

For a tube, the signed sum has the form $(D;\pm2,0)$ or $(D;0,\pm2)$ in the tube coordinates, so $S$ is even if $D$ is.

**Proof.** Orient the $e_i$ to nonnegative degree and let $L$ be their total degree. Measure degrees from the lowest point of $Z$.

*No interior degree.* Suppose no integer strictly between $0$ and $L$ has the parity of $m$. Then $L=1$, or $L=2$ and $m$ has the parity of the ends.

If the degrees are $(0,0,1)$ or $(0,0,2)$, an extreme slice contains an integral parallelogram, hence lies in one diamond. Its four integral corners force generators $(1,1),(1,-1)$ up to sign, the centre of the parallelogram being the centre of the diamond. If $L=2$ the same class $m$ is missed at the other end, so the third generator is spatially even. A shear makes its spatial part zero. This is the tube.

If the degrees are $(1,1,0)$, shear so that $e_1=(1;0)$, $e_2=(1;u)$, and write $e_3=(0;v')$. For each $f\in\mathcal N$ the bound $f\le\max(0,f(v'))+d\max(0,f(u))$ holds on $Z$. So at $d=0$ the smallest region around $Z$ has exactly the slice where each $f$ lies between $0$ and $f(v')$. The slice at $d=2$ is its translate by $u$. If $v'$ is on none of the four axes we may assume $0<v'_2<v'_1$ by symmetry. That slice then contains $(0,0),(1,0),(1,1),(2,1)$, which represent every class, a contradiction. So $v'=gv$. The slices at the ends contain the classes $0,v$ and $u,u+v$. One class is missing, so $u\in\{0,v\}$ modulo two.

*Large degree.* Suppose some interior degree $t=0$ of the parity of $m$ is at distance at least three from both ends. This always happens for $L\ge7$. Centre its diamond at the origin. The four points $(\pm1,\pm1)$ of class $m$ are blocked by slacks. For $(1,1)$, a slack that is nonnegative on a two-dimensional part of the diamond and at most $-1$ at $(1,1)$ must have one of the forms $1-x-y$, $-x$, $-y$, plus $\lambda t$. Smaller constants can be raised to these. The other corners are symmetric.

Suppose a form $-x$ or $-y$ occurs. By symmetry it is $-x$ at $(1,1)$. At $(-1,1)$ we have $1+x-y$ or $-y$, and at $(-1,-1)$ we have $1+x+y$ or $y$. The form $x$ at either of these corners, and the pair $-y,y$, would leave a slice of dimension at most one. In the other cases $-2x+(1+x-y)+(1+x+y)=2$, $-x-y+(1+x+y)=1$ or $-x+(1+x-y)+y=1$. With the slopes included this is an integral affine function of $t$, nonnegative at distance three on both sides and at most two at $t=0$, so its slope is zero. Hence a shear makes all three slacks independent of $t$. The spatial projection of $Z$ then contains a nondegenerate integral parallelogram inside a triangle whose integral points are its corners and at most one boundary midpoint. This is impossible.

Otherwise all four forms are diagonal. The sums of opposite slacks are $2+\lambda t$, so again $\lambda=0$. The region lies in $|x+y-\mu t|\le1$, $|x-y-\nu t|\le1$. If $\mu\not\equiv\nu$ modulo two, shear to $\mu=1,\nu=0$. At $t=2$ the point $(x+y,x-y)=(2,0)$ is the centre of the slice of this prism and has class $m$. The slice of $Z$ is two-dimensional there, so its interior meets the open $m$-diamond, a contradiction. If $\mu\equiv\nu$, shear to zero. Write $(p_i,q_i)$ for the values of $x+y,x-y$ on $e_i$, so $p_i\equiv q_i$, $\sum|p_i|\le2$ and $\sum|q_i|\le2$. Two of these vectors are independent. Either they are $(\pm2,0),(0,\pm2)$ and the third vanishes, which is the tube, or they are $(\pm1,\pm1),(\pm1,\mp1)$. In the latter case the projection is a parallelogram of full width two in both directions with a corner at $(\pm1,0)$ or $(0,\pm1)$ in the $(p,q)$ coordinates, violating $p\equiv q$ on integral points. In the tube the centre of $Z$ projects to the centre of the diamond, which gives the class of $m$.

***Computer-assisted:*** *interior degree and $L\le6$.* Order the degrees $d_1\le d_2\le d_3$ and reduce $e_3$ by a shear to a spatial part in $[0,d_3)^2$. At each interior degree of the parity of $m$ the slice lies in a diamond, so $x\pm y$ have width at most two on it. Apply this to the faces spanned by $e_i,e_3$ and its translate by the third generator $e_j$. Some interior degree $d_0$ or its translate $d_0-d_j$ meets the face in a segment, and in its whole first side if $d_i=0$. For $d_i\ge1$ the coefficient of $e_i$ varies by at least $1/d_i$ on it. This gives $|f(e_i)-\frac{d_i}{d_3}f(e_3)|\le2d_i\le6$ for $f=x\pm y$, and $|f(e_i)|\le2$ if $d_i=0$. Since $|f(e_3)|\le2(d_3-1)$, every entry is at most 12. The [program](../code/diamond/classify.cpp) enumerates entries through 40 and computes the smallest region exactly. Integer slopes between the extreme differences of the vertex values suffice. Every miss at interior degrees has shape 1, with the stated class, or shape 3. $\square$

## 3. Opposite degrees

**Lemma 3.** At no state are there three groups with degrees $(1,-1,0)$ up to order.

**Proof.** Let $e_3=(0;gv)$ be the group of degree zero. By Lemma 1, $v$ is an axis. In a tube $e_3$ is $\pm(0;1,1)$ or $\pm(0;1,-1)$, since $c\ne0$. Put the other two groups in one collection. Its difference is $(0;hs)$ with $s$ primitive and $h\ge1$, and $s$ is not parallel to $v$ by independence.

*Shortening.* In the second collection, $\alpha=A+i(0;v)$ and $\beta=B-2i(0;v)$ are feasible for integers $i$ between $0$ and $g/2$, by convexity. The new difference is $(g-3i)(0;v)$. It can be made $\pm v$, or zero if $3\mid g$. Zero is impossible by (e). Apply the same to the first collection. Hence we may assume the differences are $s$ (replacing $s$ by $-s$ if needed) and $\sigma v$, $\sigma=\pm1$, after possible regrouping.

*Two independent differences suffice.* Suppose the two collections have degree-zero differences that are independent modulo two. With two groups in all, there is no parity relation. With three, the total degree is zero and the total is odd. Since $S$ is even for a tube of total degree zero and for a rigid shape, pattern 2 of Lemma 1 applies, and exactly one group has degree zero. It must be a collection by itself. The other two groups have odd degree, so a parity relation uses both or neither. It would give a relation between the two collection differences, which is impossible. Hence there is no failure.

So $s\equiv v$ modulo two. We look for a reallocation with $2\alpha+\beta=\tau$ in the first collection, measured from its double sum. Here $\tau=s$, leaving the second collection alone, or $\tau=s-\sigma v$, interchanging the two ends in the second collection. That is, $A_2+\sigma v$ is used twice and $A_2$ once. In either case the second difference is $\pm v$. At fixed degree the partitions of the first collection contain all integral points where each $f\in\mathcal N$ lies between $0$ and $f(s)$, because all bounds are integral.

*Axis $v=(0,1)$.* By reflections $s=(p,q)$ with $p\ge2$ even and $q\ge1$ odd. We need the first coordinate of $\alpha$ to be odd. Then $\beta-\alpha=\tau-3\alpha$ has odd first coordinate. Take $\tau=s$ and
$$
\alpha=\begin{cases}(1,1)&q>p\ \text{ or }\ q=p-1\ge3,\\(1,0)&p-q\ge3.\end{cases}
$$
The remaining case is $s=(2,1)$. For $\sigma=1$ take $\tau=(2,0),\alpha=(1,0)$. For $\sigma=-1$ take $\tau=(2,2),\alpha=(1,1)$. In both $\beta=0$. Direct substitution checks $x,y,x\pm y$.

*Axis $v=(1,1)$.* Both entries of $s$ are odd. We need $\alpha$ with odd coordinate sum. Up to interchange and sign, either $s=(p,q)$ with $p\ge q+2$, $q\ge1$, or $s=(p,-q)$ with $p\ge q\ge1$. For $p\ge q+2$ take $\tau=s$, $\alpha=(1,0)$ in both cases. The only exception is $s=\pm(1,-1)$. The remaining axes follow by reflection.

*The exception.* Here $S=s+\sigma v$ is $\pm(2,0)$ or $\pm(0,2)$, which is even. Replace all groups. The new total $S'=-S/2$ is a unit vector, hence odd. If at most two groups result, (c) asks for a second replacement of all rows, which is impossible. If three result, $S'$ has degree zero and is odd, so Lemma 1 again gives degrees $(1,-1,0)$. Repeat the argument at this state. If it leads to the exception again, then before shortening the two collection differences were multiples of $(1,1)$ and $(1,-1)$ in some order. Their sum has congruent coordinates modulo two, unlike a unit vector. So this state gives a contradiction by one of the previous cases. $\square$

## 4. What a tube can lead to

Call a three-group state a **tube state** if it has shape 1 of Lemma 1 including the statement about $m$. Shorten the third group along the axis as above, so $c=\pm1$. This keeps $e_1,e_2$ and the tube, since there are at most three groups. In coordinates where $S=(D;2,0)$, $D=a+b+c$, the class $m$ has spatial part $X+(0,1)$.

**Lemma 4.** If $a+b$ is even, the next parity step ends the process.

**Proof.** The only even subsum is $e_1+e_2$. After the step the total is $S'=(D';-1,0)$, with $e_3$ kept. If the selected rows form one group, its difference has spatial part $(-1,0)$ and is independent of $e_3=(\pm1;0,0)$ modulo two. Suppose there are three groups. Since $S'$ is odd, a rigid shape is excluded, and so is a tube of even total degree. By Lemma 3 two cases remain.

*Degrees $(\delta,\delta,0)$.* By Lemma 1, $S'$ is congruent to $0$ or $v$ spatially, up to multiples of $v$. Thus $v=(1,0)$. The group $e_3$ has degree $\delta$, and the group of degree zero is a multiple of $v$. Both have $y=0$. So does the third group, as $S'$ does. This contradicts independence.

*A tube with $D'$ odd.* Let $(1;n_1,n_2)$ be its axis direction. Then
$$
S'=(D';D'n_1,D'n_2)+(0;2\epsilon),\qquad \epsilon\in\{\pm(1,0),\pm(0,1)\}. \tag{1}
$$
So $n_2$ is even and $n_1$ is odd. Now $e_3$ is not on the new axis as $n_1\ne0$. If it is one of the other two groups, its zero spatial part forces $n_2=\pm1$. This is a contradiction. $\square$

**Lemma 5.** If $a+b$ is odd, every parity step replaces all groups. The next state either has no parity relation or is a tube state with $D'$ odd and axis group of degree $\pm1$. In the latter case Lemma 4 applies to it.

**Proof.** The first assertion is immediate from $c=\pm1$ and the spatial parts. So $D$ is even. Write $D=2h$. After the step $S'=(-h;-1,0)$. This is odd, so by (c) there is no further relation if there are at most two groups. With three groups, a rigid shape and a tube of even total degree are excluded as before.

Measure all points from the new double sum $X'=X+S/2$, which is the centre of the old parallelepiped. The old tube contributes to $P$ the points
$$
\pm(h;1,0),\quad \pm(h-c;1,0),\quad \pm(E;0,1),\quad \pm(E+\eta;0,1), \tag{2}
$$
with $E=a-h$ and $\eta=c=\pm1$. The class $m$ has both spatial coordinates odd in these coordinates. Also $P$ contains $0$ and $S'$, and with any new difference $e'$ also $e'$ and $S'-e'$. We use repeatedly that an integral point missing from $P$ has a slack at most $-1$ there.

*Degrees $(\delta,\delta,0)$.* As $S'$ has degree $2\delta$ we may reverse degree and take $h=2$, $\delta=-1$. As in Lemma 4 the degree-zero group is $(0;g,0)$, and the other two are $(-1;p,j)$ and $(-1;p',-j)$ with $j\ge1$, $p+p'=-1-g$. Lemma 1 puts $m$ in even degree, and its spatial coordinates are odd. We show that one of the points $(0;\pm1,\pm1)$ lies in $P$. Points of $P$ with $y=0$ are $(0;0,0)$, $(0;g,0)$, $\pm(2;1,0)$ and $(-2;-1-g,0)$. A slack $-y+\lambda d$ cannot be nonnegative on $P$, since degrees of both signs occur at $y=0$ and $y=j>0$ also occurs.

Suppose $g\ge1$. Then $(0;1,0)\in P$. If $(0;1,1)\notin P$, its blocking slack vanishes at $(0;1,0)$ and has $y$ coefficient $-1$. The form $x-1-y+\lambda d$ is negative at $0$. So it is $1-x-y+\lambda d$. At $(0;2,0)$ this excludes $g\ge2$. For $g=1$ the points $\pm(2;1,0)$ give $\lambda\ge0$, and $(-1;p+1,j)$ gives $p\le-j-\lambda$. Likewise $(0;1,-1)$ gives $1-x+y+\lambda'd$ with $\lambda'\ge0$ and $p'\le-j-\lambda'$. Since $p+p'=-2$, we get $j=1$ and $\lambda=\lambda'=0$. Consider $(0;-1,1)$. A blocking slack $f+\kappa+\lambda d$ has $\kappa\ge0$ and $f(-1,1)\le-1-\kappa$. For $f=x$ we have $\kappa=0$, and $(-2;-2,0)$, $(2;1,0)$ give $\lambda\le-1$ and $2\lambda\ge-1$. The form $f=-y$ was excluded. So $f=x-y$ with $\kappa\le1$. The same two points give $\kappa\ge2+2\lambda$ and $1+\kappa+2\lambda\ge0$, hence $\kappa=1$, $\lambda=-1$. With the symmetric argument at $(0;-1,-1)$ we get $1+x-d-|y|\ge0$ on $P$. At (2) this gives $\mp E\ge0$ and $\mp(E+\eta)\ge0$. So $E=E+\eta=0$, a contradiction.

Suppose $g\le-1$. Then $(0;-1,0)\in P$. A slack blocking $(0;-1,\pm1)$ vanishes at this point. The form $-1-x\mp y$ is negative at $0$, so the slack is $1+x\mp y+\lambda_\pm d$. At $(0;-2,0)$ this excludes $g\le-2$. For $g=-1$ the points $\pm(2;1,0)$ give $\lambda_\pm\in\{0,-1\}$. The points $(-1;p-1,j),(-1;p'-1,-j)$ give $p\ge j+\lambda_+$ and $p'\ge j+\lambda_-$. Since $p+p'=0$, we get $j=1$ and $\lambda_\pm=-1$. Again $1+x-d-|y|\ge0$ on $P$, with the same contradiction.

*A tube with $D'=-h$ odd.* The total degree increment of the new parallelepiped is odd, so Lemma 1 makes this a tube state. Its axis group is $c'(1;n_1,n_2)$ with $n_1$ odd and $n_2$ even as in (1). The missing class there is $\epsilon+(1,1)$ modulo two, plus a multiple of the axis direction. If $\epsilon=\pm(0,1)$, it has even $y$, contradicting the old tube. Thus $\epsilon=\pm(1,0)$. Then $n_2=0$, the degree of $m$ is odd, and (1) gives $D'n_1\in\{1,-3\}$. Suppose $|c'|\ge2$. Up to reversal of degree, $P$ contains the following points for $i=1,2$ or for $i=-1,-2$,
$$
i(1;n_1,0),\qquad -(h;1,0)-i(1;n_1,0),
$$
with $(h,n_1)=(1,-1),(1,3)$ or $(3,1)$. We exhibit a point of class $m$ in $P$. For $i<0$ apply $(d,x)\mapsto(-d,-x)$ to all points. This preserves $m$ and the pair $\pm(h;1,0)\in P$ and turns the first list into the one for $i>0$, so assume $i>0$. Every blocking slack below vanishes at a point of degree one with $y=0$. It cannot be $\pm y+\lambda(d-1)$, since $P$ has points with $y=0$ on both sides of degree one and points with $y=1$ and $y=-1$.

* $(h,n_1)=(1,-1)$. The points $(1;-1,0),(2;-2,0),\pm(1;1,0)$ are in $P$. If $(1;-1,-1)$ is missing, the slack vanishes at $(1;-1,0)$. It is $1+x+y+\lambda(d-1)$, excluded by $(2;-2,0)$ and $(-1;-1,0)$, or $-1-x+y+\lambda(d-1)$, negative at $(1;1,0)$.
* $(h,n_1)=(1,3)$. The points $(1;3,0),(2;6,0),0,\pm(1;1,0)$ are in $P$. If $(1;3,1)$ is missing, the slack is $x-3-y+\lambda(d-1)$, negative at $(1;1,0)$, or $3-x-y+\lambda(d-1)$. The points $(2;6,0)$ and $0$ force $\lambda=3$ in the latter, and $(-1;-1,0)$ gives $-2$.
* $(h,n_1)=(3,1)$. The points $(1;1,0),(2;2,0),0,\pm(3;1,0)$ are in $P$. If $(1;1,1)$ is missing, the slack is $x-1-y+\lambda(d-1)$, excluded by $0$ and $(3;1,0)$, or $1-x-y+\lambda(d-1)$. The points $(2;2,0)$ and $0$ force $\lambda=1$ in the latter, and $(-3;-1,0)$ gives $-2$.

Hence $c'=\pm1$. Since $D'$ is odd, the other two degrees have even sum, which is the hypothesis of Lemma 4. $\square$

## 5. End of the proof

Start at a three-group state. We show that parity steps, with the reallocations above, always end. At each three-group state use the first applicable case.

1. **Tube state.** Lemmas 4 and 5 finish.
2. **Degrees $(1,-1,0)$.** Excluded by Lemma 3.
3. **Degrees $(\delta,\delta,0)$, $\delta=\pm1$.** Shorten the group of degree zero to $\pm v$, which is odd. A parity relation must use both other groups by degree. The new total has odd degree. If the relation uses just those two and they merge, the two differences have odd degree and $\pm v$, so they are independent modulo two. If it uses all groups and at most two result, (c) and the odd degree rule out another step. If there are three groups, the odd total degree excludes cases 2 and 3 and rigid shapes. So we have a tube of odd total degree, which is a tube state by Lemma 1.
4. **Rigid.** The only relation uses all groups, and the total is replaced by $-S/2$. By (c) the following steps also use all groups until three groups occur again. At a rigid state the same is true. The nonzero integral total cannot be halved indefinitely. So either the process ends or case 1, 2 or 3 is reached.

Each case ends with no parity relation or a contradiction. So the support is affinely independent at some optimum, contrary to the assumed failure. This proves Theorem 1. $\square$

**Proof of Corollary 2.** A base annihilating $G$ lies in $K$ and has degree one. So $u_1+u_2=a$ and $u_3+u_4=a'$ with binary entries. The rest combines Theorem 1 with Corollary 3 of the earlier report. $\square$

## 6. Examples, scope and the next step

**EXACT.** Let $H$ have $h$ elements, each with prescribed count $k-3$, so absence is chosen there. Let the first partner have the single cap that a base has at most $h-1$ elements in $H\cup\{1,2\}$. It is a truncation of a partition matroid, hence strongly base orderable. The second partner is a transversal matroid with the presentation in the [data file](../code/diamond/data.py). Transversal matroids are gammoids, hence strongly base orderable.

| Example | $h$ | Degree | Counts on $D$ | Other counts | Rank | Independent support |
|---|---|---|---|---|---|---|
| A | 6 | 8 | $(4,4,4,4)$ | 2 | 6 | 8 |
| B | 8 | 14 | $(4,4,6,6)$ | 2, 2 | 8 | 13 |

In both, the low restrictions span exactly $u_1+u_2+d$. Here $a=-1$, so no common base annihilates them. On the demand itself $w_1+w_2+k$ is not zero. The splits $13|24$ and $14|23$ are both needed. Dropping all rank tests of either split from the second partner admits a set that is not a common base. So Corollary 3 of the earlier report does not apply. The displayed independent decompositions illustrate the hypotheses and are not used in the proof.

**Where the hypotheses enter.** The opposite-pair control on $M(K_4)$ lacks IDP, which is used in every replacement. C10P has IDP but lacks the [matroid chart](alln_REPORT.md). Its facets need not restrict to $\mathcal N$ with integer slopes, so the checkerboard observation does not apply.

**Next step.** In the pair case a failure now contains a base annihilating $G$. If each optimum uses at most one such base $z$, then together with $z$ there are at most two groups, and $Z$ has generators $e_1,e_2,\rho z$ where $\rho$ is the multiplicity of $z$. Lemma 1 applies to this parallelepiped as it stands. The step analysis in §§3–5 must be redone with the extra column, following [Theorem 4 of the reserved-layer report](reserve_REPORT.md#5-one-base-avoiding-all-chosen-bits). Several such bases in one optimum need an analogue of the [outside projection lemma](uniformtail_REPORT.md#2-the-outside-columns-survive-projection). For zero restriction rank there are three spatial coordinates and seven normals up to sign, and Lemma 1 has no analogue yet.
