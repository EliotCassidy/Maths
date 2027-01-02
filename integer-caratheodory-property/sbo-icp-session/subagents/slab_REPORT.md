# The slab around an uncovered point

**Status.** The extra base of the [previous report](extra_REPORT.md) is **not** removed. Theorem 1 is PROVED, in every dimension. It puts a smallest failure in a slab of a rank inequality. Three simple rules for choosing the bases are REFUTED. Dimension seven is reduced to 806,915 explicit cases. The prover written for them is too weak. Question 1 remains open.

**Checked first.** The [report on dimension six](alln_REPORT.md) estimated 1.5 million classes for dimension seven and did not run them. [Peel 2*](peel_REPORT.md) and the [wall rule](twowall_REPORT.md) ask for two bases in the same spirit. The choice of the least ratio below was not in the repository.

## 1. The least ratio

Let $Q$ be a lattice polytope with IDP whose facets have WUC, and $C$ the cone over it. Facet forms are primitive on the lattice of integral points. Let $x\in Q$ be in no unimodular simplex. Put
$$\lambda=\min\frac{g(x)}{g(v)}$$
over all facet forms $g$ and all vertices $v$ with $g(v)>0$. Let $(g,v)$ attain it, let $\Phi$ be the facet $g=0$, and $h=g(v)$.

**Theorem 1 (PROVED).**

1. $h$ is the largest value of $g$ on $Q$, and $h\ge2$. So $Q$ lies in the slab $0\le g\le h$.
2. $x-\lambda q\in C$ for **every** $q\in Q$.
3. Let $v'$ be any vertex with $g(v')=h$, and $\tau$ any saturated simplex of $\Phi$ with $x-\lambda v'$ in its cone. Then $x$ is in the simplex $\tau\cup\{v'\}$, which has index $h$. At least one $\tau$ exists.

*Proof.* For fixed $g$ the ratio is least at the vertices with the largest value. This gives the first part except $h\ge2$. For a facet form $f$ and a vertex $q$ we have $f(x)\ge\lambda f(q)$. So $f(x-\lambda q)\ge0$ for all $f$, which is the second part for vertices, and it follows for all of $Q$. For $v'$ we get $g(x-\lambda v')=g(x)-\lambda h=0$. So $x-\lambda v'$ is in the cone over $\Phi$, which has WUC. The index is $h$ since $\tau$ spans a saturated lattice. If $h=1$, $x$ would be in a unimodular simplex. $\square$

**Corollary 2 (PROVED).** Let $Q$ come from an SBO pair without WUC and have least dimension, and let $x$ be uncovered. Then $g$ is a rank inequality and not a bound on a coordinate. Every element $e$ that is not constant on $Q$ has $\lambda\le x_e\le1-\lambda$.

*Proof.* A coordinate has values 0 and 1, so height one. Use part 2 with a base that contains $e$, and with one that does not. $\square$

## 2. Dimension seven

Take coordinates as in the [chart](alln_REPORT.md#1-theorem-d6). There the form of a facet has entries in $\{0,\pm1\}$. After exchanging 0 and 1 in some coordinates it is $g=\sum_{i\in I}x_i-b$ with $|I|=m$, $b\ge1$ and $b+h\le m$. So all common bases have between $b$ and $b+h$ ones in $I$.

**Corollary 3 (PROVED, using Theorem D6).** WUC for all IDP intersections of two matroid base polytopes of dimension seven follows from finitely many cases. In each case $\tau$ is a unimodular simplex in the layer $b$, and $v$ is in the layer $b+h$. One has to show that $\tau\cup\{v\}$ is covered in every $Q$ in that slab.

**COMPUTER-ASSISTED, one program.** Up to symmetry there are

| Dimension | 5 | 6 | 7 |
|---|---|---|---|
| Cases | 110 | 5,504 | 806,915 |

By part 3 of Theorem 1 the cases can be used for each other: a proved case covers every simplex of its form with the same $m$, $b$ and $h$.

**The prover fails.** [`slab.cpp`](../code/extra/slab.cpp) splits lattice points by IDP, uses the facet rule and reuses proved cases. In dimension five it leaves 9 of 110 cases open, and in dimension six 3,574 of 5,504 after one minute. Both are true by [Theorem D6](alln_REPORT.md). So it was **not** run in dimension seven. The older prover of Theorem D6 succeeds since it also proves simplices that are not of this form. It did not finish dimension six in 65 seconds on this machine. Dimension seven has about 400 times as many classes for it, and each takes longer.

## 3. Rules for the choice, refuted

By [Corollary 7 there](extra_REPORT.md#4-what-an-uncovered-point-looks-like) it suffices to find a vertex $v$, a simplex $\tau$ and a point $u$ of height one so that $u$ enters with index one. We say that $\tau$ is good for $v$ then. I tried to fix the choice. All points below are covered in another way, so none is a counterexample to WUC.

| Rule for SBO matroids against pairs | Status |
|---|---|
| Every $\tau$ is good, for every $v$ | **REFUTED (EXACT)** in rank five |
| Every $v$ has a good $\tau$ or height one | **REFUTED (EXACT)** in rank five |
| Some pair $(g,v)$ of least ratio has a good $\tau$ or height one | **REFUTED (EXACT)** in rank five |
| Some $v$ has a good $\tau$ or height one | No failure at 5,340 annealed points (SAMPLING) |

The counterexamples come from the SBO matroid whose common bases are 0, 1, 5, 7, 10, 11, 15, 17, 19, 20, 21, 23, 27, 30 as bit masks. At the first point the base 0 is the only one of least ratio. It has height 3 and one simplex $\tau$, which is not good. In the samples the third rule failed at 449 of 4,680 points that were annealed against it, over 780 matroids of rank five.

The last rule is close to [Peel 2*](peel_REPORT.md). One base of height one does not always exist, by [earlier examples](convt_REPORT.md) on 12 elements.

**CONTROL.** At the uncovered point of C10P the least ratio is $\frac3{10}$. All ten vertices attain it, each with height 3, and no $\tau$ is good.

**EXACT.** [`slab.py`](../code/extra/slab.py) checks parts 1 to 3 of Theorem 1 at 588 points of 147 SBO matroids. At 90 least pairs the height is above one.

## 4. What strong orderings give, and the first unmet condition

**Lemma 4 (PROVED).** Let $v$ have height $h$ and $t\in\Phi$, both common bases of an SBO pair. Choose strong orderings for both matroids. Each of the resulting exchange cycles between $v$ and $t$ lowers $g$ by some $a_C\ge0$, and $\sum_Ca_C=h$.

*Proof.* Exchanging any set $X$ of cycles in $v$, or the same cycles in $t$, gives a common base. Changing $v$ by $X$ gives height $h-\sum_{C\in X}a_C$ and changing $t$ gives $\sum_{C\in X}a_C$. With one cycle the second is at least 0. All cycles together lead from $v$ to $t$. $\square$

So if two cycles have $a_C>0$, there are common bases of height strictly between 0 and $h$. If there is only one such cycle, strong orderings of $v$ and $t$ say nothing new. This happens: an edge of $Q$ can join height 0 and height 3. **First unmet condition:** produce a good $u$ when every strong ordering between $v$ and $\tau$ has one cycle with $a_C>0$. Then three or more bases must be exchanged together, and I know only IDP for that.

See [`code/extra`](../code/extra/README.md).
