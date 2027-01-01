# The pair equation with one annihilated base at a time

**PROVED, computer-assisted, Theorem 1.** Let $Q$ be the intersection of two matroid base polytopes and suppose $Q$ has the integer decomposition property (IDP). Let $b=(k,w)$ be an integral demand with $w\in kQ$ and at most four exceptional elements. Suppose the restrictions to $K_0$ of the rank slacks of value at most three span a single pair equation $u_1+u_2=ad$, in the notation of [the previous step](diamond_REPORT.md). Call a common base **annihilated** if every row of $G$ vanishes on it. If **no optimal decomposition uses two distinct annihilated bases**, then $w$ is a sum of $k$ common bases whose distinct members are affinely independent. The annihilated base may have any multiplicity and may change from one decomposition to another. There is no bound on degree, rank, face dimension or the number of further pair splits.

Optimal means that the number of rows of $G$ covered by a triple, and then the number covered by a double or triple, are maximal. The finite part is the enumeration in [Lemma 1 of the previous step](diamond_REPORT.md#2-regions-that-miss-a-parity-class). The rest is a hand proof.

**PROVED, Corollary 2.** In the pair case, a failure of affine ICP requires two distinct annihilated bases $z,z'$ in the minimal face with $b-z-z'$ in the cone. In particular $a=1$ or $r-|H|-a=1$, where $r$ is the common rank. So affine ICP holds in the pair case when the minimal face contains at most one annihilated base.

**PROVED, computer-assisted, Lemma 4.** This restricts how several annihilated bases can occur when the outside columns become dependent after applying $G$. Three distinct ones cannot occur.

**EXACT.** [Replay](../code/onebase/README.md) · [Output](../code/onebase/results.txt).

**SBO or IDP.** The proof uses IDP and the two matroid rank systems only. Strong base orderability enters just as a [known source of IDP](defect_REPORT.md#balancing-while-retaining-a-witness). See [§5](#5-where-each-hypothesis-is-used).

**UPDATE.** The [next step](twobase_REPORT.md) settles the pair case with two such bases unless three copies fit in one decomposition. **OPEN.** The rest of the pair case with two distinct annihilated bases in one optimal decomposition, the case of zero restriction rank, and [Gijswijt–Regts Question 1](https://arxiv.org/abs/1004.4552). The conclusion is affine independence over the rationals, not a weak unimodular cover.

## 1. Setup

If $\dim K\le2$ use [Theorem 68](descent_REPORT.md). If the face contains no annihilated base use [the previous theorem](diamond_REPORT.md). So let $\dim K=3$ and let some annihilated base lie in the face. Assume affine ICP fails.

Use the coordinates $(d;x,y)$ on $K$, the normals $\mathcal N$ and regions of [§1 there](diamond_REPORT.md#1-setup). An annihilated base $z$ lies in $K$ and has degree one. An integral shear makes $z=(1;0,0)$. We call the last two entries of a vector, after this shear, its **spatial part relative to $z$**. For vectors of degree zero it does not depend on $z$. An integral vector is odd if it is not in $2K$.

We use the setting of [Theorem 4 of the reserved-layer report](reserve_REPORT.md#5-one-base-avoiding-all-chosen-bits). Its first part, before the classification of full-dimensional states, uses only coverage, independence and the midpoint argument. It holds for the rows $G$ by [step 1 of the transfer](fourplane_REPORT.md#4-when-one-exceptional-coordinate-is-determined-by-the-low-rows-and-degree). Columns on which $G$ is not zero are called active. We keep the annihilated column $z$ of the current state, with multiplicity $\rho\ge0$, apart from the closed groups and from the list $O$ of other active columns. With group differences $e_i=B_i-A_i$ put
$$
W=\sum_i(2A_i+B_i)+\rho z,\qquad X=\sum_iA_i+\lfloor\rho/2\rfloor z,\qquad R=W-3X,\qquad
H=\operatorname{span}(\{e_i\}\cup\{z:\rho>0\}).
$$

* **(a)** The $e_i$ are independent together with any annihilated base of the face, whether used or not. So there are at most two groups. Every parity relation uses at least one group and no column of $O$. Without a parity relation the support is independent.
* **(b)** A parity step selects a nonempty set $J$ of groups and $\varepsilon\in\{0,1\}$ copies of $z$, with $\varepsilon\le\rho$, and inserts $c\ge0$ pairs of an annihilated column $z'$. If $z$ is still present then $z'=z$, by the hypothesis, and $\rho'=\rho-\varepsilon+2c$. Otherwise $\rho=\varepsilon\le1$ and $\rho'=2c$. The new groups are indexed by $J'$ on the rows of $J$, and the change $v=X'-X$ satisfies
$$
v=\tfrac12\sum_Je_i+\theta z=-\sum_{J'}e'_i+\lfloor\rho'/2\rfloor z'-\lfloor\rho/2\rfloor z,
\tag{1}
$$
where $\theta=0$ for $\varepsilon=0$, and $\theta=\frac12$ or $-\frac12$ for $\varepsilon=1$ according as $\rho$ is odd or even.
* **(c)** If a step $v$ leads to a state with $\dim H\le2$, the next step is $-v/2$. So if $v$ is odd, there is no next step and the support is independent. Steps cannot continue for ever through states with $\dim H\le2$.
* **(d)** So a failure reaches a state with $\dim H=3$. It has two groups and $\rho\ge1$. It supplies a nonempty subsum $T$ of $O$ with $GT$ even. The list $O$, the rows and $W$ never change. By the [reserved layer](reserve_REPORT.md#2-the-reserved-layer) the region $\{Y\in C:W-Y\in C,\ GY=\mathbf 1_I\}$ misses the class $W+T$ at every later optimum. It contains $\sum A_i+[0,1]e_1+[0,1]e_2+[0,\rho]z$.
* **(e)** Reallocation, as in [(e) there](diamond_REPORT.md#1-setup), with the copies of $z$ assigned to collections as we like. Two sides $\alpha,\beta$ of a collection with active rows cannot be equal.

We say that a state **ends** if every continuation from it reaches an independent support. Every ending state contradicts the failure.

## 2. The four types

**Lemma 3.** A state with $\dim H=3$ has one of the following types, up to interchange of the groups. Spatial parts are relative to $z$.

1. $e_1=(\cdot\,;\pm(1,1))$ and $e_2=(\cdot\,;\pm(1,-1))$, with any $\rho\ge1$.
2. $\rho=1$, $e_1=c(1;n)$ with $c\ne0$, $n=(\pm1,\pm1)$, and $e_2=(b;bn+\eta)$, where $\eta=(\pm1,\pm1)$ is perpendicular to $n$.
3. $\rho=1$, $e_1=(\delta;q)$ with $\delta=\pm1$, and $e_2=(0;gv)$ with $g\neq0$ and $v$ one of $(1,0),(0,1),(1,1),(1,-1)$. Here $q$ is congruent modulo two to $0$ or $v$.
4. $\rho=1$, $\{|\deg e_1|,|\deg e_2|\}=\{1,2\}$, and the only nonempty subset of $\{e_1,e_2,z\}$ with even sum is the whole set.

In particular $\rho\ge2$ forces type 1. In **no** state with $\dim H=3$ is the spatial part of $e_1+e_2$ a unit vector $\pm(1,0)$ or $\pm(0,1)$.

**Proof.** Apply [Lemma 1](diamond_REPORT.md#2-regions-that-miss-a-parity-class) to the generators $e_1,e_2,\rho z$. In a tube with axis $\rho z$ we get type 1. If the axis is $e_1=c(1;n)$, then $\rho z$ has spatial part $-\rho n$ after the shear that straightens the axis. This is one of $(\pm1,\pm1)$, so $\rho=1$ and $n$ is diagonal. The third generator has the perpendicular diagonal, which is type 2. For degrees $(1,1,0)$ the generator $\rho z$ has positive degree, so $\rho=1$, and orienting $e_1$ upwards gives $\delta e_1-z=(0;\delta q)$. This is type 3. In a rigid shape no generator is even, so $\rho=1$ and the degrees are $(1,1,2)$. This is type 4.

For the last assertion, the spatial part of $e_1+e_2$ has even coordinate sum in types 1, 2 and 4. In type 2 it is $(c+b)n+\eta$. In type 4 the total $e_1+e_2+z$ is even. In type 3 it is $q+gv$. If $v$ is diagonal, its coordinate sum is even. If $v$ is a unit vector and $q+gv$ is one too, then $q+gv$ is a multiple of $v$ modulo two, so it is $\pm v$. Then $q$ is a multiple of $v$, and $e_1,e_2,z$ are dependent, contrary to $\dim H=3$. $\square$

## 3. Every type ends

**Consumption.** Suppose a step uses the only copy of $z$, so $\rho=\varepsilon=1$. Then $\rho'$ is even. If the next state has $\dim H=3$, then $\rho'\ge2$ and it has type 1.

**Type 1 ends.** Modulo two both spatial parts are $(1,1)$, so a parity relation uses both groups. By (1) the spatial part of $v$ relative to $z$ is half of $\pm(1,1)\pm(1,-1)$, a unit vector. So $v$ is odd, and by (c) the next state has $\dim H=3$ or the process ends. If $z$ is the annihilated column of the next state, (1) shows that the spatial part of $\sum e'_i$ is minus that unit vector. This contradicts Lemma 3. Otherwise $z$ was consumed, and the next state has type 1 with $\rho'\ge2$. Its column survives the following step, so the same argument ends it.

**Type 2 ends.** Reallocate the first group alone, with sides $A_1+i(1;n)$ and $B_1-2i(1;n)$ for $i$ between $0$ and $c/2$. This changes $c$ to $c-3i$, which can be made $\pm1$ or zero. Zero is impossible by (e). The collection still forms one group, since there are at most two. Decomposing the sides may create further copies of $z$, and then $\rho\ge2$. The space $H$ still has dimension three, so this is type 1. Otherwise $c=\pm1$ and $\rho=1$. Modulo two,
$$
e_1\equiv(1;1,1),\qquad e_2\equiv(b;b+1,b+1),\qquad z=(1;0,0).
$$
The only relation is $e_2+z$ for odd $b$ and $e_1+e_2+z$ for even $b$. It consumes $z$. The spatial part of $v$ is $\frac12(sn+\eta)$ with $s=b$ or $s=b+c$, which is odd in both cases. Its entries are, up to sign, $(s+1)/2$ and $(s-1)/2$ in some order, and these have different parity. So $v$ is odd. The next state has $\dim H\le2$ and the process ends by (c), or it has type 1.

**Type 3 with $\delta=1$ ends.** Reallocate the second group alone to make $g=\pm1$, as above. If this creates copies of $z$ we have type 1. Otherwise $e_2$ is odd of degree zero, so by degree every relation uses $e_1$ and $z$. It consumes $z$, and $v$ has degree one, so it is odd. Again the process ends or gives type 1.

**Type 3 with $\delta=-1$ ends.** Use two collections. The first has double sum $A_1$ and singleton sum $B_1+z$, with difference $(0;q)$. The second is the second group, with difference $(0;gv)$. Both have active rows. By independence $q=hs$ with $h\geq1$ and $s$ primitive, not parallel to $v$. After any reallocation each collection contains exactly one group.

Suppose a reallocation has collection differences $D_1,D_2$ of degree zero that are independent modulo two. The new state may use an annihilated column $z^*$. Its group differences are $D_1,D_2$ plus integer multiples of $z^*$. If $z^*$ occurs, they are independent modulo two together with $z^*$, since $z^*$ has degree one. So there is no parity relation in either case, and the support is independent.

The shortening and the allocation in [Lemma 3 of the previous step](diamond_REPORT.md#3-opposite-degrees) use only partitions of a collection at a fixed degree and (e). They apply here and give such a reallocation, except when the collection differences become $\pm(1,-1)$ and $\pm(1,1)$ in some order. In that case consider the state obtained. If it uses an annihilated column $z^*$, its group differences have spatial parts $\pm(1,1)$ and $\pm(1,-1)$ relative to $z^*$. This is type 1, which ends. If it uses none, the only relation selects both groups, and $v=(0;U)$ with a unit vector $U$. This is odd. If the next state has $\dim H=3$, then $\rho'\ge2$ and it has type 1. But by (1) its $\sum e'_i$ has spatial part $-U$ relative to its annihilated column, which contradicts Lemma 3. So the process ends by (c).

**Type 4.** The only relation uses both groups and $z$, so $z$ is consumed. If the next state has $\dim H=3$, it has type 1 and ends. Otherwise the steps continue by (c) through states with $\dim H\le2$ until $\dim H=3$ again. In this state $R=e_1+e_2+z=2v$, which is not zero. Each step sends $R$ to $R-3v=-R/2$, and the next step is $-v/2$, so this persists. At the next state with $\dim H=3$ we have type 1, 2 or 3, which ends, or type 4 with a smaller nonzero integral $R$. This cannot go on for ever.

So every state ends, contrary to the assumed failure. This proves Theorem 1. $\square$

**Proof of Corollary 2.** By Theorem 1 a failure has an optimal decomposition with two distinct annihilated bases. Removing one copy of each leaves a cone point, and both lie in the minimal face. Annihilated bases have the same entries off $D$ and satisfy $u_1+u_2=a$, $u_3+u_4=r-|H|-a$. If neither number is one, there is at most one solution. $\square$

## 4. Several annihilated bases

The next lemma concerns an optimum with any number of annihilated bases, when some nonempty subset of $O$ has sum $T$ with $GT$ even. Here $O$ is the list of active columns outside the closed groups.

**Lemma 4.** In this situation:

* **(a)** No three distinct annihilated bases occur.
* **(b)** Suppose $z_1\ne z_2$ occur and some $e_i$ is not in their span. Then $z_1$ and $z_2$ differ in both pairs $\{1,2\}$ and $\{3,4\}$.
* **(c)** If in (b) one of the two multiplicities exceeds one, then the other is one. In that case $e_i$ has spatial part $\pm(1,1)$ or $\pm(1,-1)$ relative to the column of larger multiplicity, and it is perpendicular to the spatial part of the other.

**Proof.** The [reserved layer](reserve_REPORT.md#2-the-reserved-layer) gives a region containing $\sum A_i+\sum[0,1]e_i+\sum[0,r_j]z_j$ and missing a class, where $r_j$ are the multiplicities. Apply Lemma 1 to three of these generators. Relative to one annihilated base, each other one has a nonzero spatial part with entries in $\{0,\pm1\}$.

For (a), three distinct annihilated bases take three of the four binary values of $(u_1,u_3)$, so they are independent. All three generators have positive degree, which excludes degrees $(1,1,0)$ and $(0,0,2)$. Degrees $(1,1,2)$ require an even generator $2z_j$, which is not allowed in a rigid shape. In a tube with axis $r_3z_3$ the other two have perpendicular diagonal spatial parts relative to $z_3$. But two corners of a unit square are not both diagonal to a third.

For (b) and (c) use the generators $r_1z_1,r_2z_2,e$ and write $z_2=(1;\omega)$ relative to $z_1$. In a tube with axis $r_1z_1$ we get $r_2=1$, diagonal $\omega$ and $e$ on the other diagonal. The axis $r_2z_2$ is symmetric. If the axis is $e=c(1;n)$, then $r_1=r_2=1$ and $-n,\ \omega-n$ are perpendicular diagonals. Then $\omega$ is $(\pm2,0)$ or $(0,\pm2)$, which is impossible. For degrees $(1,1,0)$ we get $r_1=r_2=1$ and $e=(0;gv)$ with $\omega\equiv v$ modulo two. If $\omega$ is a unit vector then $v=\pm\omega$, and $e$ is a multiple of $z_2-z_1$. So $\omega$ is diagonal. In a rigid shape $r_1=r_2=1$ and $e$ has degree $\pm2$. The enumeration with total degree four is exhaustive up to shears and orientation. In every rigid shape it finds with degrees $(1,1,2)$ the two generators of degree one differ by a diagonal vector. This is asserted in [audit_regions.cpp](../code/onebase/audit_regions.cpp). $\square$

## 5. Where each hypothesis is used

| Hypothesis | Use |
|---|---|
| IDP of $Q$ | Decomposing half-sums, reserved layers and reallocated partitions into common bases |
| Two matroid rank systems | Every slack restricts to $K$ as a member of $\mathcal N$ plus an integer multiple of degree |
| Pair equation | Coordinates $(d;x,y)$ on $K$, and annihilated bases at corners of a unit square |
| Strong base orderability | **Not used**, apart from the known implication that such pairs have IDP |

So through this step everything in the four-exception pair case holds for all IDP intersections of two matroid base polytopes. The same is true of the [three-exception theorem](threefree_REPORT.md). Whether the remaining case needs strong base orderability is unknown.

The opposite-pair control on $M(K_4)$ lacks IDP, so the first row fails. C10P has IDP but lacks the [matroid chart](alln_REPORT.md), so the second row fails.

## 6. Audit of the previous step

[Lemma 1](diamond_REPORT.md#2-regions-that-miss-a-parity-class) and [Lemma 5](diamond_REPORT.md#4-what-a-tube-can-lead-to) of the previous step were rechecked before building on them. This was done by the same author, with separate code. No error was found.

* **Half-integral vertices.** The argument never rounds a vertex. If an integral point of the missing class lies outside the region, integrality of the slacks on integral points gives one of value at most $-1$ there. Each member of $\mathcal N$ is below one in absolute value on the open diamond about that point, so the region avoids the open diamond. Two closed diamonds of the other colour meet in at most a point. So a two-dimensional convex slice lies in one of them, wherever its vertices are.
* **Bound 12 (EXACT).** The proof bounds every entry by 12. A new program with no width test and a different membership test ran over all 34,003,523 independent triples in that range. Counted once per degree parity, it found 357 tubes with the stated class and 5 rigid shapes, the same as the original program.
* **Lemma 5 (EXACT).** For degrees $(\delta,\delta,0)$, each target point has at most two possible blocking slacks. Every combination was refuted by exact elimination with $g,p,j,E$ unbounded. For a tube with a longer axis group, the target points used in the proof have no blocking slack for any $E$.

## 7. Examples and the next step

**EXACT.** Let $H$ have $h$ elements, each with prescribed count $k-3$, so absence is chosen there. The first partner has the single cap that a base has at most $h$ elements in $H\cup\{1,2\}$. It is a truncation of a partition matroid, hence strongly base orderable. The second is a transversal matroid with the presentation in the [data file](../code/onebase/data.py), hence also strongly base orderable.

| Example | $h$ | Degree | Counts on $D$ | Other counts | Rank | Independent support |
|---|---|---|---|---|---|---|
| A | 3 | 8 | $(4,4,4,4)$ | 3, 3, 3 | 5 | 7 |
| B | 4 | 9 | $(4,5,5,5)$ | 3, 3, 3, 2 | 6 | 9 |

In both, the low restrictions span exactly $u_1+u_2$, and $H\cup\{3,4\}$ is the only annihilated base in the minimal face. It can occur up to four times. Both splits $13|24$ and $14|23$ are needed in the description of the second partner. So neither the previous theorem nor [Corollary 3 of the first report](fourplane_REPORT.md#5-a-pair-equation-with-only-one-further-pair-split) applies. The decompositions illustrate the hypotheses and are not used in the proof.

**Next step.** Two distinct annihilated bases in one optimum. Lemma 4 is the start of an analogue of the [outside projection lemma](uniformtail_REPORT.md#2-the-outside-columns-survive-projection), which would say that $GO$ has independent columns modulo two in a failure. The **first unmet condition** is the case where all group differences lie in the span of the two annihilated bases. There the region has dimension two and Lemma 1 gives nothing. Once the projection holds, the demand reduces to counts zero and three, and an analogue of the [three residue cases](threefree_REPORT.md) is needed, with pair sums in both diagonal directions.
