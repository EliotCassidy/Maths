# Parallelepipeds that miss a parity class

This supplies the first unmet condition of the [previous report](zerorank_REPORT.md): a list of the shapes with three or four generators that miss a parity class when $\dim K=4$.

Coordinates on $K$ are $(d;u)$ with $u\in\mathbb Z^4$, $\sum u_i=0$ after an integral shear. A **form** is $f=\pm u(S)$ with $S$ a nonempty proper subset of the four positions. There are 14. A **region** is given by inequalities $c+f+\lambda d\ge0$ and $c+\lambda d\ge0$ with integral $c,\lambda$. Let $Z=X+\sum_i[0,1]e_i$ with independent integral $e_i$. The symmetries are permutations of positions, $u\mapsto-u$, integral shears $u\mapsto u+dn$, a change of sign of an $e_i$ with the matching change of $X$, and reversal of $d$. We orient all $e_i$ to degree at least zero. The **total degree** $L$ is the sum of their degrees.

Write
$$
p=(1,-1,0,0),\quad q=(0,0,1,-1),\quad r=(1,1,-1,-1),\quad r'=(1,-1,1,-1),\quad r''=(1,-1,-1,1).
$$

**PROVED, computer-assisted, Theorem 1 (four generators).** Suppose some region contains $Z$ and misses a parity class. Then up to symmetry one of the following holds.

* **Box with axis.** The generators are $(a;p),(b;q),(c;r),(h;0)$ with $h\ne0$. Each such $Z$ misses a class.
* **Flat ends.** The degrees are $(1,1,0,0)$, the class has the parity of the two extreme degrees, and $Z$ is described in Proposition 3.
* **Exceptions.** One of 14 shapes, of total degree at most four.

**PROVED, computer-assisted, Theorem 2 (three generators).** Let $\Lambda$ be the lattice of integral points in the span of the $e_i$. Suppose some region $P$ of dimension four contains $Z$ and misses a class that meets $X+\Lambda$. Suppose each inequality of $P$ whose linear part is constant on $Z$ but not zero is strict on $Z$. Then up to symmetry one of the following holds.

* **Box.** The generators are $(a;p),(b;q),(c;r)$ with $a+b+c$ even.
* **Cross.** The generators are $(a;r'),(b;r''),(h;0)$ with $h\ne0$.
* **Flat ends.** The degrees are $(1,1,0)$, the class has the parity of the two extreme degrees, and Proposition 4 applies.
* **Exceptions.** One of 22 shapes, of total degree at most four.

All exceptions, with the classes they miss, are in the [output](../code/shapes/results.txt).

**Corollary.** For total degree at least five, only the box, the box with axis and the cross occur. In all three the sum of the generators is $(D;v)$ with $v$ even after a shear.

**Use for ICP.** Consider a failure in case (b) of [Theorem 1 of the previous report](zerorank_REPORT.md), at a state with three or four groups. The region $P$ there contains $Z=X+\sum[0,1]e_i$ and misses $m=W+T$. With four groups Theorem 1 applies. With three groups, $T$ is congruent to an integral vector in the span of the $e_i$, and every slack that is nonzero on $K$ is positive at $W/3=X+\frac13\sum e_i$. So Theorem 2 applies. **This does not yet show that parity steps end.**

**SBO or IDP.** The theorems concern regions only. Their use needs IDP and the two matroid rank systems, as before, and not strong base orderability.

**EXACT.** [Replay](../code/shapes/README.md) · [Output](../code/shapes/results.txt). The hand arguments are checked by their author only.

**OPEN.** Termination of parity steps for these shapes, hence the case of zero restriction rank. Also five or more exceptional elements, and [Gijswijt–Regts Question 1](https://arxiv.org/abs/1004.4552).

## 1. Slices and facets

Measure degrees from the lowest point of $Z$. In Theorem 1 replace $P$ by the smallest region containing $Z$. It still has dimension four. Let $t$ be an integer with $0<t<L$ and the parity of the missed class $m$. Then the slice $R$ of $P$ at $t$ has dimension three and misses a class. By [Lemma 2 of the previous report](zerorank_REPORT.md#3-slices-that-miss-a-class) one of the following holds.

* **Small.** All forms have width at most four on $R$.
* **Long.** $R$ lies in a unit prism, whose triangle $\Delta$ on positions $i,j$ has no corner in the class of $m$. All three sides of $\Delta$ are facets of $R$.

For this, let $R$ lie in a unit prism and let $w$ be the width of $u_k$ on $R$, with $k\ne i,j$. The forms on $i$, $j$, $\{i,j\}$ have width at most one. Every other form is, up to sign, $u_k$ plus one of $0,u_i,u_j,u_i+u_j$, so it differs from $u_k$ by a function with values in a unit interval. If $w\le2$, all widths are at most three. If $w>2$, then at the middle value of $u_k$ all bounds on those other forms are strict over the whole of $\Delta$. So only the bounds on $i$, $j$, $\{i,j\}$ remain there. They are integral and cut out a two-dimensional subset of $\Delta$, hence all of $\Delta$.

**Slopes.** A facet of $R$ comes from inequalities $c+f+\lambda(d-t)\ge0$ of $P$, with $c$ the tight bound. Let facets satisfy $\sum n_if_i=0$ with positive integers $n_i$, and put $s=\sum n_ic_i$. Then $s+(d-t)\sum n_i\lambda_i\ge0$ on $P$. If $t>s$ and $L-t>s$, then $\sum n_i\lambda_i=0$.

**Long slices.** Here the three sides give $s=1$. Suppose $2\le t\le L-2$. Then the slopes add up to zero, and an integral shear makes all three vanish. So $(u_i,u_j)$ maps $Z$ into $\Delta$. The image is an integral polygon that is a sum of segments. If its dimension is two, it contains an integral parallelogram, which does not fit into $\Delta$. This excludes Theorem 1. In Theorem 2 the image has dimension at least one, as the kernel of $(u_i,u_j)$ has dimension two. If it is a segment, it is a side of $\Delta$. Then the inequality of $P$ for this side is constant zero on $Z$, which is excluded. **So for $2\le t\le L-2$ the slice is small.**

## 2. Total degree at least thirteen

There is an integer $t$ of the parity of $m$ with $6\le t\le L-6$. So $R$ is small.

***Computer-assisted:*** [slopes.py](../code/shapes/slopes.py) goes through all regions of width at most seven from the previous report, 222 up to symmetry. In 116 of them three facets have a relation with $s=1$ as above, and the argument for long slices excludes them. In the other 106 the relations with $s\le5$ have full rank. So the slopes of the facets are those of a shear $u\mapsto u+(d-t)n$, where $n$ is rational and all $f\cdot n$ are integers for facets $f$.

In 102 regions the facet normals generate the whole lattice, and $n$ is integral. In the other four they have index two, and $2n$ may be $(1,1,1,-3)$ modulo even vectors. These four have $s\le2$. Here we look at degree $t+2$. The slice there lies in the copy of $R$ moved by $2n$, and misses the same class. All regions of this kind are single chambers, of width one. Their relations have $s\le1$ and their normals generate the lattice. Since $t+2\le L-4$, we can use them in place of $R$.

So after an integral shear $P$ lies in the cylinder over $R$, and the spatial parts of the $e_i$ span a parallelepiped inside $R$, possibly degenerate. Their rank is three in Theorem 1 and at least two in Theorem 2. The program lists all such configurations with integral corners in all these regions. In Theorem 2 it uses that facets constant on $Z$ have slack at least one. If the rank is two, $\Lambda$ contains $(1;0)$ and the class must meet the plane of the spatial parts. The result is $\{p,q,r\}$, where no fourth nonzero vector fits, and $\{r',r'',0\}$.

For the box with three generators and $a+b+c$ odd, the $e_i$ are independent modulo two. So every class of $X+\Lambda$ is represented by a corner of $Z$, and none is missed.

*The converse for the box with axis.* Shear so that the axis is $(1;0)$. The smallest spatial region around the parallelepiped on $p,q,r$ misses a class. The cylinder over it contains $Z$.

## 3. Total degree at most twelve

**Bounds.** Let $e$ be a generator of largest degree $D\ge1$, reduced by a shear to spatial entries $0\le u_1,u_2,u_3<D$. Let $v$ be another one, of degree $\delta$. Suppose the slice at degree $t$ is small. Consider a translate of the parallelogram on $e,v$ that is a face of $Z$. In its slice at degree $t$ the coefficient of $v$ runs through an interval of some length $\ell$, and $f$ changes by $\ell\,|f(v)-\frac{\delta}{D}f(e)|$. So
$$
|Df(v)-\delta f(e)|\le 4D/\ell \qquad\text{for all forms } f. \tag{1}
$$
The program uses the best face and the best $t$.

**Degrees $t=1$ and $t=L-1$.** These are needed when no $t$ of the right parity has $2\le t\le L-2$, so for $L\le4$. By reversal let $t=1$ and suppose that the slice is long. The sum of the three slacks is $1+\lambda(d-1)$ with $\lambda$ an integer. If $\lambda=0$, the argument of §1 applies. For $L\ge3$ only $\lambda=1$ remains, since the sum is nonnegative at $d=0$ and $d=L$. For $L=2$ we can reach $\lambda=1$ by reversal. So the sum is $d$. Each slack is zero on $Z$ at degree zero, hence is a linear function of the coefficients with nonnegative integral values on the $e_i$, and the three values on $e_i$ add up to its degree. In particular generators of degree zero have $u_i=u_j=0$, so there is at most one. Each slack is nonzero on some $e_i$: for three generators by the hypothesis on constant inequalities, for four because the image under $(d,u_i,u_j)$ has dimension three. So $L\ge3$.

* $L=3$. The values of the three slacks on the sum of all $e_i$ are $(1,1,1)$. Modulo two this is the class of $m$ for the triple of slacks, as the corners of $\Delta$ at $t=1$ are the unit vectors. If there is a generator of degree zero, the edge of $Z$ in its direction at $d=3$ has positive length in the direction of $u_k$, and contains points of both parities. So $m$ is met. Otherwise there are three generators of degree one with different unit vectors as slacks. They are independent modulo two, and the corners of $Z$ meet all classes of $X+\Lambda$.
* $L=4$. Then $m$ has odd parity, and $t=3$ is available too. If the slice at $t=3$ is small, (1) holds with the same $\ell$ by symmetry of $Z$. Suppose it is long, with the sum of slacks $4-d$. If the two prisms use different pairs of positions, then up to shear the forms on both pairs have values between $-\delta$ and $\delta$ on a generator of degree $\delta$. More exactly $|Df(v)-\delta f(e)|\le\delta D$ for these forms, and the other forms are sums of two of them. As $\delta\le2$ for $v\ne e$, the bound $2\delta D\le4D$ implies (1). If the pairs agree, let $x_A(v)\ge0$ be the values of the first slacks and $y_A(v)\ge0$ the decreases of the second ones, indexed by the same side up to sign. Both add up to $\delta$. Either $y_A=x_A+\kappa_A\delta$ with $\sum\kappa_A=0$, or $y_A=-x_A+\kappa_A\delta$ with $\sum\kappa_A=2$. In the second case all $\kappa_A\ge1$, since $x_A$ is not always zero, a contradiction. In the first case, if some $\kappa_A\le-1$, then $x_A=\delta$ for all generators, and the other two slacks vanish, a contradiction. So $x=y$. The values of $x$ on the sum of all $e_i$ are $(2,1,1)$ up to order. The corners of the second triangle, at degree three, have values $(2,1,1)$ minus a unit vector. One of them is $(1,1,1)$, which is the class of $m$. This is a contradiction.

**No interior degree of the parity of $m$.** Then $L\le2$.

* $L=0$, three generators. The slice at $t=0$ is three-dimensional as $P$ has dimension four. It contains $Z$, which does not fit into a unit prism. So all forms have width at most four on $Z$.
* Three generators of degree zero and one of degree $L\in\{1,2\}$. The same holds at an end.
* Degrees $(0,0,1)$ and $(0,0,2)$. Let $\Pi$ be the parallelogram of degree zero. The slice of the smallest region at an end is a translate of
$$
E(\Pi)=\{u:\ \min_\Pi f\le f(u)\le\max_\Pi f\ \text{ for all forms } f\},
$$
because large slopes are allowed. If no form is constant on $\Pi$, this has dimension three. It is small, since in a long slice $\Pi$ would map to a side of $\Delta$, where a form is constant. If $f$ is constant on $\Pi$, then $E(\Pi)$ is two-dimensional. For a suitable end, $m$ lies in the class of its plane modulo two. This uses that $m$ meets $X+\Lambda$. By Lemma 5 below, $\Pi$ has sides $r',r''$ up to symmetry. In all cases (1) holds with $\ell=1$.
* Degrees $(0,1,1)$ and $(0,0,1,1)$ are the flat ends.

***Computer-assisted:*** [shapes.cpp](../code/shapes/shapes.cpp) lists all shapes with $L\le12$ within the bounds and computes the smallest region exactly. For three generators it lowers by one each bound that is constant on $Z$. Integral slopes between the extreme differences suffice. [families.py](../code/shapes/families.py) checks that the list consists of the families, with all admissible degrees, and the exceptions. This proves the theorems. $\square$

## 4. Flat ends

**Lemma 5.** Let $\Pi$ be an integral parallelogram in a plane where the form $f$ is constant. If $E(\Pi)$ misses one of the four classes in this plane, then $f$ is a pair form and $\Pi$ has sides $r',r''$ up to symmetry.

**Proof.** If $f=\pm u_i$, the other forms cut the plane into unimodular triangles. $E(\Pi)$ contains two adjacent ones, whose corners represent all four classes. If $f=\pm(u_1+u_2)$, use $x=u_1$, $y=u_3$. The other forms are $\pm x,\pm y,\pm(x\pm y)$. By the [checkerboard observation](diamond_REPORT.md#2-regions-that-miss-a-parity-class) $E(\Pi)$ lies in one diamond, and $\Pi$ has sides $(1,1),(1,-1)$. $\square$

**Proposition 3.** Let the generators be $(0;a),(0;a'),(1;0),(1;b)$ after a shear, and let $\Pi$ be the parallelogram on $a,a'$. A class of even degree is missed if and only if one of these holds up to symmetry.

1. Some form $f$ is constant on $\Pi$ and $f(b)$ is even.
2. $\Pi$ has sides $r',r''$, and $b_1+b_2$ is odd.
3. $\Pi$ has sides $q,r$, and $b$ is congruent modulo two to zero or $(1,1,0,0)$.

**Proof.** The slices of the smallest region at degrees zero and two are $E(\Pi)$ and $E(\Pi)+b$. If $f$ is constant on $\Pi$ and $f(b)$ is even, both lie in planes where $f$ has the same parity. If $f(b)$ is odd, the two planes have different parities, and Lemma 5 applies to each. If no form is constant, $E(\Pi)$ has dimension three. If it misses a class, it is small as above. ***Computer-assisted:*** [families.py](../code/shapes/families.py) goes through all parallelograms of width at most four. Only the sides $q,r$ occur, up to symmetry. Here $E(\Pi)$ misses exactly two classes, which differ by $(1,1,0,0)$. They are both met by $E(\Pi)+b$ unless $b$ is as stated. $\square$

**Proposition 4.** Let the generators be $(0;a),(1;0),(1;b)$ after a shear. A class of even degree is missed by the smallest region if and only if it is met neither by $E([0,a])$ at degree zero nor by $E([0,a])+b$ at degree two. So this depends only on $a$ and on $b$ modulo two.

**Proof.** With large slopes, each bound at an end is the minimum of $f$ on that end of $Z$. $\square$

Flat ends are infinite families. For example, $b$ is arbitrary in part 1 except for one parity, and so is $\Pi$ in its plane. They play the part of the degrees $(1,1,0)$ in the [pair case](diamond_REPORT.md#2-regions-that-miss-a-parity-class), and the box and cross play the part of the tube.

## 5. Checks, controls and the next step

**EXACT.** [families.py](../code/shapes/families.py) recomputes the missed classes of every listed shape from the definition, without the code of the enumeration. It also searches small boxes of generators for seven degree patterns directly, and finds no shape that is not listed.

**Correction found by a check.** A draft of Proposition 3 had no part 3. The enumeration of parallelograms showed that it is needed.

**Controls.** The opposite-pair control on $M(K_4)$ lacks IDP, which is used in every replacement. C10P has IDP but lacks the [matroid chart](alln_REPORT.md), so its slacks need not restrict to the forms above, and the lists do not apply.

**Next step.** Redo the [step analysis of the pair case](diamond_REPORT.md#3-opposite-degrees) for the new list, first without annihilated bases. The signed degrees matter there, because flat ends with degrees $(1,-1,0,0)$ allow reallocations at fixed total degree. The **first unmet condition** is an analogue of [Lemma 3 there](diamond_REPORT.md#3-opposite-degrees), which excludes opposite degrees. After that, the box needs analogues of Lemmas 4 and 5. Each parity step from a box of total degree at least five leads to a state with at most two groups, a shape of total degree at most four, or a box or cross again.
