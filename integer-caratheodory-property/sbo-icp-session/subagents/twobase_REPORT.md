# Two annihilated bases: removing the outside columns

This continues the [pair equation with one annihilated base](onebase_REPORT.md) and uses its notation. Let $Q$ be the intersection of two matroid base polytopes with the integer decomposition property (IDP), and let $b=(k,w)$ be an integral demand with four exceptional elements. Suppose the restrictions of the rank slacks of value at most three span a single pair equation $u_1+u_2=ad$. A common base is annihilated if every row of $G$ vanishes on it. A column is active otherwise.

**PROVED, computer-assisted, Theorem 1.** Suppose affine ICP fails at $b$ in the pair case. Then:

* **(a)** At every optimal decomposition, the active columns $O$ outside the closed groups stay independent modulo two after applying $G$.
* **(b)** Let $W$ be the part of an optimal decomposition made of closed groups and annihilated bases. Then affine ICP fails at $W$ too. Every row of $G$ has value zero or three at $W$. Every rank slack, coordinate bound or degree that does not vanish on $K$ has value at least four at $W$.
* **(c)** Every optimal decomposition of $W$ consists of closed groups and annihilated bases, with at least two distinct annihilated bases. Some decomposition of $W$ uses at least **three** copies of annihilated bases, counting repetitions.

**PROVED, Corollary 2.** In the pair case, affine ICP holds at $b$ if no decomposition of $b$ uses three copies of annihilated bases, counting repetitions. Two distinct ones may occur together. By IDP this can be tested by subtracting each multiset of three.

The finite parts are the enumeration in [Lemma 1 of the first step](diamond_REPORT.md#2-regions-that-miss-a-parity-class) and a small one in Lemma 3 below. The rest is a hand proof, checked line by line by its author only. The enumeration in Lemma 3 was repeated with [separate code](../code/twobase/audit.py).

**EXACT.** [Replay](../code/twobase/README.md) · [Output](../code/twobase/results.txt).

**SBO or IDP.** As before, only IDP and the two matroid rank systems are used. Strong base orderability enters only as a source of IDP.

**UPDATE.** The [next step](adjacent_REPORT.md) solves the reduced demands when no two opposite annihilated bases are in the face. **OPEN.** The remaining reduced demands $W$ in (b) and (c), the case of zero restriction rank, and [Gijswijt–Regts Question 1](https://arxiv.org/abs/1004.4552). The conclusion is affine independence over the rationals, not a weak unimodular cover.

This is the analogue of the [outside projection lemma](uniformtail_REPORT.md#2-the-outside-columns-survive-projection) for three exceptions. That proof uses that the slices are triangles. Here they are diamonds, and the argument is different.

## 1. Setup

By [Theorem 68](descent_REPORT.md) we have $\dim K=3$, and by [the one-base theorem](onebase_REPORT.md) at least two annihilated bases lie in the minimal face. They are integral points of $K$ of degree one. In coordinates $(d;x,y)$ they are corners of a unit square, so any three are a lattice basis of $K$. We call two of them **adjacent** or **opposite** accordingly.

In a state with groups $e_i=B_i-A_i$ and annihilated bases $z_j$ of multiplicity $r_j>0$, put
$$
W=\sum_i(2A_i+B_i)+\sum_jr_jz_j,\quad X=\sum_iA_i+\sum_j\lfloor r_j/2\rfloor z_j,\quad R=W-3X,\quad H=\operatorname{span}\{e_i,z_j\}.
$$
The following facts hold as in [§1 of the three-exception reduction](uniformtail_REPORT.md#1-setup-and-the-two-types-of-motion) and [§1 of the previous step](onebase_REPORT.md#1-setup).

* **(a)** The $e_i$ are independent together with any **one** annihilated base of the face, used or not. So there are one or two groups. A parity relation uses at least one group and no column of $O$. In a failure every state has a parity relation.
* **(b)** A parity step selects groups $J$ and $\varepsilon_j\in\{0,1\}$ copies of $z_j$, with $\varepsilon_j\le r_j$, and inserts $2a_j$ copies. So $r'_j=r_j-\varepsilon_j+2a_j$. Base types absent before the step get an even number of copies. With $v=X'-X$,
$$
v=\tfrac12\sum_Je_i+\sum_j\theta_jz_j=-\sum_{J'}e'_i+\sum_j\big(\lfloor r'_j/2\rfloor-\lfloor r_j/2\rfloor\big)z_j,
\tag{1}
$$
where $\theta_j=0$ if $\varepsilon_j=0$, and $\theta_j=\frac12$ or $-\frac12$ if $\varepsilon_j=1$, according as $r_j$ is odd or even. The old doubles of the selected groups become the new active singletons.
* **(c)** If $v$ leads to a state where the listed $e_i,z_j$ are independent and $\dim H\le2$, the next step is $-v/2$ and selects exactly the rows just replaced. So $v$ is not odd, meaning that $v\in2K$.
* **(d)** Reallocation, where two sides of a collection with active rows cannot be equal.
* **(e)** No decomposition contains three copies of a partition with active rows. We call this the **triple rule**.

**Assume from now on that (a) of Theorem 1 fails.** So at some optimum a nonempty subset of $O$ has sum $T$ with $GT$ even. The list $O$ and $W$ do not change under steps and reallocations. By the [reserved layer](reserve_REPORT.md#2-the-reserved-layer) the region
$$
P=\{Y\in C:\ W-Y\in C,\ GY=\mathbf1_I\}
$$
misses the parity class $m=W+T$ at every later optimum. It contains $\sum A_i+\sum[0,1]e_i+\sum[0,r_j]z_j$ for every later state.

By [Lemma 4 of the previous step](onebase_REPORT.md#4-several-annihilated-bases), at most two distinct annihilated bases occur in a state. If two occur and some $e_i$ is outside their span, they are opposite, and one has multiplicity one. We say that a state **ends** if every continuation reaches an independent support.

## 2. Planar states

A state is **planar** if it has one group and two distinct annihilated bases $z_1,z_2$, and $e$ lies in their span.

**Lemma 2.** In a planar state, after interchanging $z_1,z_2$ if needed,
$$
e=u\,z_1-d\,z_2,\qquad 2u\ge r_1+1,\qquad d\ge r_2+1 .
\tag{2}
$$
If $u=d$ then $r_1+r_2\ge3$.

**Proof.** Write $e=u_1z_1+u_2z_2$. Then $W=3B+\sum(r_j-2u_j)z_j=3A+\sum(r_j+u_j)z_j$. By the triple rule some $2u_j>r_j$ and some $u_j<-r_j$. The indices differ. If $u=d$ and $r_1=r_2=1$, choose an integer $i$ with $\frac{u-1}3\le i\le\frac{u+1}3$. The point $\alpha=A+i(z_1-z_2)$ lies between $A$ and $B$, and $W-3\alpha=(u+1-3i)z_1+(1-u+3i)z_2$ is a nonnegative combination. This contradicts the triple rule. $\square$

**Lemma 4.** If $P$ has dimension three and a planar state occurs, then $z_1,z_2$ are adjacent and $u=r_1=1$.

(Lemma 3 is in §3.)

**Proof.** Write $(i,j)$ for the point $A+iz_1+jz_2$, of degree $i+j$ relative to $A$. By (2), $P$ contains the hull $\mathcal H$ of $\{0,z_1,z_2,z_1+z_2\}+\{0,e\}$. Let $t$ be a degree of the parity of $m$ strictly between the extreme degrees of $P$. Then the slice of $P$ has dimension two, so it lies in one closed diamond with a centre of class $m+(0;1,1)$. We use the chord of $\mathcal H$ in degree $t$ and measure it by $j$.

* If $z_1,z_2$ are opposite, the chord is parallel to a side of the diamond, so its length is at most one.
* If they are adjacent, the chord is parallel to an axis. The centre has integral height over the plane of $\mathcal H$, so a chord of positive length lies on that axis. It is contained in $[c-1,c+1]$ with $c$ integral. The parity of $c$ is the same for all these $t$.

*Case $d=u$.* By Lemma 2 we have $r_1+r_2\ge3$, so degrees one and two are interior. In degree one the chord contains $j=1$ and, from $e+z_1$, $j=-d$. In degree two it contains a chord of the same length: use $z_1+z_2$ and $e+2z_1$ if $r_1\ge2$, and $2z_2$ and $e+z_1+z_2$ otherwise. This length is $d+1\ge3$, a contradiction.

*Case $d>u$.* Put $N=d-u$ and $s=u/N$, so $d/N=1+s$. The degrees of $\mathcal H$ run from $-N$ to $2$, so degrees $0$ and $1$ are interior.

If $N=1$, the chord in degree $0$ joins $0$ to $e+z_1$ and the chord in degree $1$ joins $z_2$ to $e+z_1+z_2$. Both have length $d\ge2$. So the bases are adjacent and $d=2$, $u=1$.

Let $N\ge2$. The segments from $0$ to $e$ and from $z_1+z_2$ to $e+z_1+z_2$ show that the chord contains
$$
\begin{array}{ll}
[-s,\,1]&\text{in degree }1,\\
[\,1-(2-t)(1+s),\ t(1+s)\,]&\text{in degrees }2-N\le t\le0 .
\end{array}
$$
The lengths are $1+s$ and $1+2s$, both greater than one. So the bases are adjacent.

Suppose $m$ has odd degree relative to $A$. In degree $1$ we get $c=0$ and $s\le1$, so $c$ is always even. We claim $s\le\frac1{2l+1}$ for all $l\ge0$ with $2l+1\le N$. This holds for $l=0$. For $l\ge1$ use $t=1-2l$, where the chord contains $[-2l-(2l+1)s,\ -(2l-1)(1+s)]$. By induction $s\le\frac1{2l-1}$. If this is strict, $-2l$ is interior to the chord, so $c=-2l$ and the lower end gives the claim. If it is an equality, the upper end is $-2l$, so $c\ge-2l$ as $c$ is even. But the lower end is less than $-2l-1$, a contradiction. For $N\ge3$ take the largest such odd number, which is at least $N-1$. Then $u=sN\le\frac N{N-1}<2$. For $N=2$ we have $u\le2$. If $u=2$ then $d=4$, and in degree $-1$ the chord contains $(1,-2)$ and $e+z_1=(3,-4)$. So $c=-3$ is odd, a contradiction.

Suppose $m$ has even degree relative to $A$. In degree $0$ the chord contains $[-1-2s,0]$, so $c=-1$ and $s\le\frac12$, and $c$ is always odd. In the same way, $t=-2l$ with $2l+2\le N$ has a chord containing $[-2l-1-(2l+2)s,\ -2l(1+s)]$, and $s\le\frac1{2l}$ implies $s\le\frac1{2l+2}$. For equality the upper end is $-2l-1$, so $c\ge-2l-1$, while the lower end is below $-2l-2$. Hence $u\le\frac N{N-1}<2$ for $N\ge3$, and $u\le1$ for $N=2$.

So $u=1$, and $r_1=1$ by (2).

*Case $d<u$.* The set $\mathcal H$ is also $B+\{0,z_1,z_2,z_1+z_2\}+\{0,-e\}$ with $-e=dz_2-uz_1$. The previous case, which used only $u\ge1$ and $d\ge2$, applies with the two bases and the numbers $u,d$ interchanged. It gives $d=1$, contrary to (2). $\square$

**Lemma 5.** No planar state occurs.

**Proof.** Suppose one occurs, with $z_1,z_2$ and (2).

*Dimension two.* Suppose $P$ has dimension two. Its direction space is the span $\Pi$ of $z_1,z_2$. All later states lie in $\Pi$. They use no third annihilated base, since three are independent. They have one group, since two differences would span $\Pi$ and be dependent together with $z_1$. So every step selects the whole group. Write $e=\sum u_jz_j$ and allow $r_j=0$. By (1) the step is
$$
u'_j=-\tfrac12(u_j+\varepsilon_j)+a_j,\qquad r'_j=r_j-\varepsilon_j+2a_j,\qquad \varepsilon_j\equiv u_j .
$$
Use the quantities of the [three-exception descent](uniformtail_REPORT.md#lower-dimension-and-a-descent-for-whole-selections), $P^+_j=\max(0,2u_j-r_j)$ and $P^-_j=\max(0,-u_j-r_j)$. They satisfy $P^{+\prime}_j=P^-_j$, and $P^{-\prime}_j\le P^+_j$ where equality with $P^+_j>0$ forces $u_j=r_j=1$ and $a_j=0$. At every state some $P^+_j>0$ by the triple rule. So the nonnegative integer $\sum_j(P^+_j+P^-_j)$ drops, unless every $j$ with $P^+_j>0$ has $u_j=r_j=1$, $a_j=0$. In that case $u'_j=-1$ and $r'_j=0$, so the next step would need a copy of $z_j$ that is not there. So the process ends.

*Dimension three.* By Lemma 4, $z_1,z_2$ are adjacent and $u=r_1=1$, so $B=A+z_1-dz_2$ with $d\ge2$. A step uses the group and $z_1$, and possibly $z_2$.

We first show that the step inserts no third base $z_3$. Otherwise $W$ contains two copies of $z_3$ and, as active singletons, $A$. So $A+2z_3\in P$. We find all eight classes in $P$. The points $A,A+z_1,A+z_2,A+z_1+z_2$ and $A+z_3$ are in $P$. It remains to check
$$
A+z_1+z_3,\qquad A+z_2+z_3,\qquad A+z_1-z_2+z_3 .
$$
Let $g$ be a defining slack of the cone and $g_j=g(z_j)\ge0$. Since $z_1,z_2$ are adjacent, $|g_1-g_2|\le1$. From $A+2z_3$ and $A+z_1+z_2$ we have
$$
g(W)-g(A)\ge\max(2g_3,\ g_1+g_2).
$$
The first two points are in $C$. If $g$ excludes $W-A-z_1-z_3$, then $g_1+g_3>2g_3$ and $g_1+g_3>g_1+g_2$. So $g_1>g_3>g_2$, which is impossible. The second point is symmetric. If $g$ excludes $W-A-z_1+z_2-z_3$, then $g_1>g_2+g_3$ and $g_3>2g_2$. The first gives $g_3=0$, contrary to the second. If $g$ excludes $A+z_1-z_2+z_3$ from $C$, then $g(A)+g_1+g_3<g_2\le g_1+1$. So $g(A)=g_3=0$ and $g_2=g_1+1$. Then $g(B)=g_1-d(g_1+1)<0$, which is impossible. So all classes occur, a contradiction.

Thus the next state uses only $z_1,z_2$. Its differences have sum $S'=u'_1z_1+u'_2z_2$ with $u'_1=-1+a_1$, and $r'_1=2a_1$.

If $a_1\ge1$, then $u'_1+r'_1\ge0$ and $r'_1-2u'_1\ge0$. One of $u'_2+r'_2$ and $r'_2-2u'_2$ is also nonnegative. So $W$ contains three copies of $\sum A'_i$ or of $\sum B'_i$, contrary to the triple rule.

If $a_1=0$, then $z_1$ is absent and $S'=-z_1+u'_2z_2$. With one group there is no parity relation, because of the coefficient of $z_1$. With two groups and $z_2$ present, the state has full dimension and the spatial part of $S'$ relative to $z_2$ is a unit vector. This contradicts [Lemma 3 of the previous step](onebase_REPORT.md#2-the-four-types). With two groups and no annihilated base, (c) requires a step that selects both groups, but $S'$ is odd. So the process ends. $\square$

## 3. Full-dimensional states

**Lemma 3.** A state with $\dim H=3$ is one of the following, up to symmetry.

* **One base, two groups.** Types 1 to 4 of [the previous step](onebase_REPORT.md#2-the-four-types).
* **Two opposite bases, one group.** Write $\omega$ for the spatial part of $z_2$ relative to $z_1$, and $\omega^\perp$ for a perpendicular diagonal.
  * *Tube.* $r_2=1$, $r_1\ge1$ and $e=(\cdot\,;\pm\omega^\perp)$ relative to $z_1$.
  * *Flat.* $r_1=r_2=1$ and $e=(0;g\omega^\perp)$ with $g\ne0$.
  * *Rigid.* $r_1=r_2=1$, $e$ has degree $\pm2$, and the only nonempty subset of $\{e,z_1,z_2\}$ with even sum is the whole set.
* **Two opposite bases, two groups.** $r_1=r_2=1$, and relative to $z_1$, with $z_2=(1;1,1)$,
$$
e_1=\sigma_1(1;1,-1),\qquad e_2=\sigma_2(1;2,0),\qquad \sigma_1,\sigma_2=\pm1 .
$$

**Proof.** The case of one base is known. Two bases with one group is [Lemma 4 of the previous step](onebase_REPORT.md#4-several-annihilated-bases) and its proof. Consider two groups and two bases. The $e_i$ cannot both lie in $\operatorname{span}(z_1,z_2)$, as they are independent together with $z_1$. So $z_1,z_2$ are opposite. Let $z_1=(1;0,0)$, $z_2=(1;1,1)$, and let $L$ be the total degree of the four generators $e_1,e_2,r_1z_1,r_2z_2$ after orienting them upwards.

If $L\ge7$, the large-degree part of [Lemma 1 of the first step](diamond_REPORT.md#2-regions-that-miss-a-parity-class) applies to the whole zonotope. After a shear, two generators have spatial parts $\pm(1,1)$ and $\pm(1,-1)$, and all others have spatial part zero. So two of the four generators are parallel, contrary to (a).

Let $L\le6$. We show that all entries are at most five. Let $e_1\notin\operatorname{span}(z_1,z_2)$. In the tube case its spatial part is a diagonal relative to $z_1$ or $z_2$, and its degree is at most four. In the rigid case the entries are at most three, by the program. In the flat case we use that $L\ge3$ unless $e_2$ has degree zero. For $L\ge3$ there is an interior degree of the missing parity. Its slice contains a translate of $e_1$, so $|g|=1$. If $L=2$, the degrees of $e_1,e_2,z_1$ are $0,0,1$, which is a tube with entries one. The same arguments apply to $e_2$ if it is outside $\operatorname{span}(z_1,z_2)$. If it is inside, use the four types for $e_1,e_2,z_1$. Types 1 and 2 have entries at most five and type 4 at most three. In type 3, a difference of degree zero has entries at most two by the slice argument. If instead $e_2=\pm(1;q)$ with $q=(h,h)$, then $r_1=1$, and $L\ge3$. An interior slice of the missing parity contains translates of $z_1,z_2$ and $(1;q)$. So $|2h|\le2$ and $|2h-2|\le2$, and $e_2$ is parallel to $z_1$ or $z_2$, contrary to (a).

***Computer-assisted:*** [cone.cpp](../code/twobase/cone.cpp) lists all rigid shapes with degrees $1,1,2$ and checks the bound three. It then runs over all pairs $e_1,e_2$ with $L\le6$ and entries at most six. Exactly the stated states miss a class, up to the reflection that fixes both bases. $\square$

**Lemma 6.** Every state with $\dim H=3$ ends.

**Proof.** By Lemma 5 no planar state follows. So by (c), after a step with odd $v$ the next state has full dimension or the process ends. If it has two bases, one has multiplicity one, and both have if there are two groups. New types come in even numbers.

*Type 1.* The only relation uses both groups, and the spatial part of $v$ relative to $z$ is a unit vector. So $v$ is odd. Consider the next state.

* If $z$ is its only base, the spatial part of $\sum e'_i$ is a unit vector, contrary to [Lemma 3 of the previous step](onebase_REPORT.md#2-the-four-types).
* If its only base is another one, $z$ was consumed and the new state has type 1 with at least two copies.
* If it has two bases, at most one is old, and a new one has even multiplicity. So $z$ remains with multiplicity one, the new base $z'$ has multiplicity $2a\ge2$, and there is one group. By Lemma 3, $e'$ has spatial part $\pm\omega^\perp$ relative to $z'$. By (1) the spatial part of $v$ relative to $z$ is then an integer combination of $\omega$ and $\omega^\perp$, with even coordinate sum. This contradicts the unit vector.

In the second case the base of the new state survives its next step, so only the first and third cases are left there. So type 1 ends.

*Type 2.* Reallocate the first group as in [the previous step](onebase_REPORT.md#3-every-type-ends) to get $c=\pm1$. There are still two groups, and $z$ is still present. If a second base appears, we have the last state of Lemma 3, treated below. If $r\ge2$ we have type 1. Otherwise every relation consumes $z$ and has odd $v$. The next state has only new or even multiplicities, so it has one base and type 1.

*Type 3.* If $\delta=1$, shorten the second group to $g=\pm1$ and argue in the same way. If $\delta=-1$, use the two collections of [the previous step](onebase_REPORT.md#3-every-type-ends), which have differences of degree zero. After the reallocation there are two groups, one in each collection. If two bases appear, we have the last state of Lemma 3. Otherwise the previous argument shows that there is no relation, or that we have type 1, or that there is no base and $v=(0;U)$ with a unit vector $U$. In the last case all bases of the next state have even multiplicity, so it has one base and type 1. But the spatial part of $\sum e'_i$ is $-U$, a contradiction.

*Type 4 and the rigid state.* The only relation uses everything, and $R=2v\ne0$. All bases are consumed, so a next state of full dimension has type 1. Otherwise, by (c), the steps are $-v/2,v/4,\dots$ until the next state of full dimension, and $R$ is multiplied by $-\frac12$ each time. This cannot go on for ever, so another kind of state is reached.

*Tube state.* Modulo two, $e\equiv(b;1,1)$, $z_2\equiv(1;1,1)$ and $z_1=(1;0,0)$. So the only relation uses $e$ and $z_2$, and also $z_1$ if $b$ is even. The spatial part of $v$ relative to $z_1$ is $\frac12(\omega\pm\omega^\perp)$, a unit vector. So $v$ is odd. The multiplicity $r'_2$ is even. Consider the next state.

* *Only $z_1$.* The spatial part of $\sum e'_i$ relative to $z_1$ is a unit vector, a contradiction.
* *Only $z_2$.* Then $r'_2\ge2$, so the state has type 1 and both coordinates of the spatial part of $\sum e'_i$ relative to $z_2$ are even. By (1) this part is $-U+v_0\omega$, where $U$ is the unit vector and $v_0$ the degree of $v$. Its coordinate sum is odd, a contradiction.
* *Only another base.* Its multiplicity is even, so the state has type 1.
* *Two bases.* Only $z_1$ can have odd multiplicity, so $r'_1=1$ and there is one group. The other base is opposite to $z_1$, so it is $z_2$ with $r'_2\ge2$. By Lemma 3, $e'$ has spatial part $\pm\omega^\perp$ relative to $z_2$. By (1) the spatial part of $v$ relative to $z_1$ has even coordinate sum, a contradiction.

*Flat state.* Reallocate the group to get $g=\pm1$. Both bases remain and no third appears. If there are now two groups, we have the last state. Otherwise $e'$ is still outside the span of the bases, and the state is a tube state.

*Two groups and two bases.* If $\sigma_2=1$, select $e_2$ and $z_1$. Then $v=(1;1,0)$ is odd. The group $e_1$ and the base $z_2$ stay, so the next state has two groups, and its bases other than $z_2$ have even multiplicity. So $z_2$ is its only base. Relative to $z_2$ the spatial part of $e_1$ is $\sigma_1(0,-2)$, and by (1) that of the other difference is $(0,1)$. So these differences and $z_2$ are dependent, contrary to (a). If $\sigma_1=1$, select $e_1$ and $z_2$. Again $v=(1;1,0)$. Relative to the remaining base $z_1$ the spatial parts are $\sigma_2(2,0)$ and $(-1,0)$, a contradiction in the same way. If $\sigma_1=\sigma_2=-1$, select everything. The sum is $(0;-2,2)$, so $v=(0;-1,1)$ is odd. All bases are consumed, so the next state has type 1. $\square$

## 4. Proof of Theorem 1

**(a)** Assume it is false. Take parity steps from the optimum with $GT$ even. By Lemmas 5 and 6 no planar and no full-dimensional state occurs. In all other states the listed vectors are independent and $\dim H\le2$. By (c) each step is $-\frac12$ times the one before. This is impossible for nonzero integral vectors.

**(b)** Every constituent of $W$ vanishes on the rows outside the closed rows $I$, and every column of $O$ vanishes on $I$. Suppose a decomposition of $W$ has independent support. Add the columns of $O$ with their multiplicities. Applying the rows outside $I$ to a relation first removes the coefficients of $O$ by (a), and then the rest vanish. So $b$ would have an independent support. Hence $W$ fails. Its $G$ values are three on $I$ and zero elsewhere. Every row of $G$ is still at most three at $W$, so the kernel used at $W$ is contained in $K$. It has dimension three by Theorem 68, so it equals $K$. Adding a slack of value at most three that does not vanish on $K$ would give dimension at most two.

**(c)** No decomposition of $W$ has an active triple, by the first maximum at $b$. Some decomposition covers every positive row of $G$ by a double. So every optimal one does, and it has only closed groups and annihilated bases. With at most one distinct annihilated base its support is independent, by fact (a). So there are at least two.

Suppose no decomposition of $W$ has three copies. Then each optimal one uses exactly two, $p\ne q$, once each. A step that consumes some of them leaves at most one, and inserted copies come in pairs. So the next state would have three copies or only one type. Hence every step leaves $p,q$ alone and inserts none. The differences span a space of dimension at most two. By dependence this space meets $\operatorname{span}(p,q)$, so its image modulo that span has dimension at most one. The [midpoint argument with $p,q$ in the role of the outside columns](uniformtail_REPORT.md#3-removing-the-outside-columns) uses only the cone and the triple rule. It makes consecutive steps parallel, so each is $-\frac12$ times the one before, which is impossible. $\square$

**Proof of Corollary 2.** A decomposition of $W$ with three copies extends to one of $b$ by adding the columns of $O$. $\square$

## 5. Example, controls and the next step

**EXACT.** Take degree 10 and rank 6 on 11 elements. Five elements have count 7, and absence is chosen on them. The four exceptional counts are $(6,6,5,4)$ and the other two elements have count 2. Both partners are transversal matroids, hence strongly base orderable. Their presentations are in the [replay](../code/twobase/replay.py). There are 286 common bases. The low restrictions span exactly $u_1+u_2$. Exactly two common bases in the minimal face are annihilated. They occur together in one decomposition, and no three copies fit. Both splits $13|24$ and $14|23$ are needed. So neither [Corollary 2 of the previous step](onebase_REPORT.md) nor [Corollary 3 of the first report](fourplane_REPORT.md#5-a-pair-equation-with-only-one-further-pair-split) applies, while Corollary 2 above does. We have not checked whether an optimal decomposition uses both bases. The replay also gives an independent decomposition with ten distinct bases.

The opposite-pair control on $M(K_4)$ lacks IDP, which is used in every step. C10P has IDP but lacks the [matroid chart](alln_REPORT.md), so its slacks need not have the four normals used here.

**Next step.** Solve the reduced demands. Here $W=3A+D$ with $D\in K$, and the residues of $D$ modulo three are fixed. One looks for $D$ with
$$
-2\le g(D)\le g(W)+2
$$
for every defining slack, as in the [rounding argument for three exceptions](uniformtail_REPORT.md#4-rounding-the-exceptional-counts). The **first unmet condition** is the spread of the charges. For three exceptions, a slack takes values on the annihilated bases that differ by at most one. Here they can differ by two on opposite bases. So start with the case where the annihilated bases in the face are two adjacent ones. This covers $a\ne1$ and $r-|H|-a\ne1$.
