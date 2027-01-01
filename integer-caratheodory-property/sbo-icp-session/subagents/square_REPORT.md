# The pair equation with four exceptional elements

**PROVED, computer-assisted, Theorem 1.** Let $Q$ be the intersection of two matroid base polytopes with the integer decomposition property (IDP). Let $b=(k,w)$ be an integral demand, $w\in kQ$, with at most four exceptional elements, meaning elements with $\min(w_e,k-w_e)>3$. Suppose the restrictions to $K_0$ of the rank slacks of value at most three span a single pair equation $u_i+u_j=ad$, in the notation of [the four-exception criteria](fourplane_REPORT.md). Then $w$ is a sum of $k$ common bases whose distinct members are affinely independent. There is no condition on degree, rank, the number of annihilated bases or their position.

**PROVED, computer-assisted, Corollary 2.** With at most four exceptional elements, affine ICP holds unless **all** those restrictions vanish. In particular this applies to every pair of strongly base orderable matroids.

This removes the last restriction from the [previous step](adjacent_REPORT.md), which left faces with two opposite annihilated bases. The proof reduces each of 1,026 cases to a few applications of three rules. A [search](../code/square/search.py) found these derivations. A [separate checker](../code/square/check.cpp) verifies them in integer arithmetic for all slacks, without a bound on their size. The rules and the reduction are hand proofs, checked by their author only. The case of exactly two opposite bases also has the hand proof in §4.

**EXACT.** [Certificates and replay](../code/square/README.md) · [Output](../code/square/results.txt).

**SBO or IDP.** Only IDP and the two matroid rank systems are used. Strong base orderability enters only as a source of IDP.

**UPDATE.** The rules and certificates were [audited](#6-audit). The [next report](zerorank_REPORT.md) starts the case where all restrictions vanish. **OPEN.** Four exceptional elements when all restrictions vanish, five or more exceptional elements, and [Gijswijt–Regts Question 1](https://arxiv.org/abs/1004.4552). The conclusion is affine independence over the rationals, not a weak unimodular cover.

## 1. Setup

For at most three exceptional elements use [the earlier theorem](threefree_REPORT.md). Otherwise assume a failure and pass to the reduced failure $W$ of [Theorem 1 of the two-base report](twobase_REPORT.md). Let $K$ be the three-dimensional common kernel with coordinates $(d;x,y)$. A common base is **annihilated** if it lies in $K$. The annihilated bases in the minimal face of $W$ are called **available**. They are among the corners
$$
c_0=(1;0,0),\quad c_1=(1;1,0),\quad c_2=(1;0,1),\quad c_3=(1;1,1)
$$
of a unit square, and at least two are available. Up to symmetries of the square the available set is
$$
\{c_0,c_3\},\quad\{c_0,c_1\},\quad\{c_0,c_1,c_2\},\quad\{c_0,c_1,c_2,c_3\}.
$$

Partitions, closed groups $U_i,V_i$, $e_i=V_i-U_i$ and facts (a) to (d) are as in [§1 of the previous step](adjacent_REPORT.md#1-setup). In particular:

* If $W=2U+V+\sum n_iz_i$ with partitions $U,V$ and available $z_i$, then any decomposition of $U$ and $V$ gives an optimal decomposition of $W$ with one or two groups. The $e_i$ are independent together with any one $z_j$. Some row of $G$ is positive at $W$, since otherwise $W$ is a sum of annihilated bases, and a triangulation of the square gives independent support. So $U$ has an active column.
* No active column occurs three times in a decomposition of $W$.
* A defining slack restricts to $K$ as $g=\ell d+ax+by$ with integral $\ell$ and $a,b\in\{0,\pm1\}$. It is nonnegative on available bases. If $g\ne0$ on $K$ then $g(W)\ge4$.

Write $W=3J+R$ with $R=r_0c_0+r_1c_1+r_2c_2$ and $r_i\in\{0,1,2\}$. Here $J$ is integral, and $J+p$ is a partition for $p\in K$ exactly when it is in the cone $C$. Slacks that vanish on $K$ are nonnegative at all $J+p$. So a slack matters only through $(\ell,a,b)$ and its value $\kappa=g(J)$.

**Bounds on $\kappa$.** Some decomposition of $W$ has three copies of available bases, with sum $t$ say. We treat each choice separately. So $g(W)\ge g(t)$. Equality is impossible if the three copies are equal to one $z$ with $g(z)>0$. Also $g(W)\ge3m$ for $m$ the least charge on available bases, with strict inequality if $m>0$ is attained at just one available base. Indeed equality in either case means that $g$ vanishes on the other columns. Then $W-3z$ has independent support by [Theorem 68](descent_REPORT.md), as its rows $G$ and $g$ leave a kernel of dimension at most two. Adding $z$ keeps independence because $g(z)>0$.

All these facts, and each statement $J+p\in C$, are lower bounds on $\kappa=(g(W)-g(R))/3$ that depend on $(\ell,a,b)$.

## 2. Three rules

Suppose a set of points $J+p$ is known to be in $C$, and another set is known not to be. A point is **known to be in** $C$ if every slack allowed by the lower bounds is nonnegative there. A point $q$ is **known not to be in** $C$ if there is such a point $o$ outside $C$ for which every allowed slack that is negative at $J+o$ is negative at $J+q$.

**Rule T.** Let $U$ and $V=W-2U-\sum n_iz_i$ be known partitions, where at most one $n_i$ is positive. Then the decompositions of $U$ and $V$ use a second type of annihilated base, or two types if all $n_i=0$.

*Proof.* With at most one type the support is independent by the facts above. $\square$

So one of the corresponding points $U-z_j$, $V-z_j$, or $U-z_i-z_j$, $V-z_i-z_j$, $(U-z_i,V-z_j)$, is in $C$.

**Rule B.** Let $U$ be a partition such that $U-z_A\in C$, where $z_A$ is a sum of available bases. Then some allowed slack has $g(W-3U)+3g(z_A)<0$.

*Proof.* Decompose $U$ with the bases in $z_A$, and let $v$ be an active column. As $W-3v\notin C$, some defining slack has $g(W)<3g(v)\le3(g(U)-g(z_A))$. It does not vanish on $K$, since otherwise $g(v)\le g(U)=g(W)/3$. $\square$

**Rule F.** In the situation of Rule B, suppose $g(W-3U)\ge-2$ for all allowed slacks, and the slacks in Rule B all have the same restriction $c$ to $K$. Let $V=W-2U-\sum n_iz_i$ be a partition with $c(z_i)=0$ whenever $n_i>0$. Then every decomposition of $V$ contains an available $z_j$ with $c(z_j)>0$.

*Proof.* As before $3g(v)>g(W)=3g(U)+g(W-3U)\ge3g(U)-2$, so $g(v)=g(U)$. So $g$ vanishes on all other columns of $U$. If there were two groups, this would give $c(e_i)=g(V_i)\ge0$ for both, taking $v$ in the other group. But $c$ vanishes on the annihilated bases in $U$, so $c(e_1+e_2)\le c(W-3U)<0$. So there is one group and $c(e_1)<0$. If $c$ vanished on all annihilated bases in use, $e_1$ would be outside their span. At most two corners satisfy $c=0$, so those in use are independent. The support would be independent, a contradiction. So some base in use has $c(z_j)>0$. It is not in $U$ and not among the $z_i$ with $n_i>0$, so it is in $V$. $\square$

## 3. The case proofs

There are 27 residues $R$. The number of multisets of three available bases is 4, 4, 10 and 20 for the four available sets. This gives $27\cdot38=1026$ cases.

***Computer-assisted.*** For every case the [certificate](../code/square/certificates.txt) derives a contradiction. It may split on whether a point $J+p$ is in $C$. Otherwise each step applies one rule and removes the alternatives that are known to be impossible. Either none is left, or exactly one is left and its points are added. The checker recomputes the alternatives itself. It uses 4,080 steps in total.

**No bound on slacks.** Since $c_0$ is available in all four sets, $\ell=g(c_0)\ge0$. For fixed $(a,b)$ every lower bound on $\kappa$ has the form $\lceil(A\ell+B)/C\rceil$ with $C\in\{1,3\}$. Every test compares two such bounds or the sign of a linear form. Within a class of $\ell$ modulo three the difference of two bounds is an affine function of $\ell$. Its slope is zero or at least $\frac13$ in absolute value, and $|B|\le10$ throughout. So no comparison changes once $\ell>66$. The checker tests all $\ell\le400$ and asserts that this is sufficient.

So every case is impossible. This proves Theorem 1. By [Theorem 1 of the four-exception criteria](fourplane_REPORT.md) the only other case is that all restrictions vanish. This proves Corollary 2. $\square$

## 4. A hand proof for exactly two opposite bases

This is independent of the certificates. Write $z_1=c_0$, $z_2=c_3$, $z_3=c_1$, $z_4=c_2$, where $z_3,z_4$ are not available, and $\nu=z_2-z_1=(0;1,1)$. Put $\tau=y-x$. It vanishes on $z_1,z_2$. A slack has charges $c_1,c_2\ge0$ on them with $|c_2-c_1|\le2$. We call it pure if $c_1=c_2=0$, and then $g=\pm\tau$. Let $m=\min(c_1,c_2)$. We use the rounding and the forcing statement of [§1 of the previous step](adjacent_REPORT.md#rounding): if $-2\le g(D)\le g(W)+2$ for all slacks and $D\equiv R$ modulo three, then $U=(W-D)/3$ and $U+D$ are partitions, and if $\tau(D)\ne0$ not all blocking slacks for $U$ are pure. Both hold here with the same proof.

**$\tau(R)\equiv0$.** Write $D=\alpha z_1+\beta z_2$ with $\alpha,\beta\in\{0,1,2\}$, replacing $(1,2),(2,1),(2,2)$ by $(1,-1),(-1,1),(2,-1)$. Then the rounding conditions hold, and the [descent for $\gamma=0$](adjacent_REPORT.md#2-residue-gamma0) applies without change.

**$\tau(R)\not\equiv0$.** Reflections in the two diagonals leave six residues.

| $D$ | Reason |
|---|---|
| $z_4$, $\ z_2+z_4$, $\ z_1+z_2+z_4$, $\ 2z_3$ | The rounding conditions hold and $g(D)<0$ only for pure slacks |
| $2z_2+z_4\equiv z_1+2z_3$ | As above for one of the two forms |
| $(1;-1,0)\equiv(1;2,0)$ | See below |

In the second row, the first form fails only if some slack has $c_2=c_1+2$, $c_1\ge1$ and $g(W)=3c_1+2$. The second fails only if some slack has $c'_1=c'_2+2$, $c'_2\ge1$ and $g'(W)=3c'_2+1$. Consider a decomposition with three copies of annihilated bases. By $g'$ all three are $z_2$. Then $g(W)\ge3c_1+6$, a contradiction.

**The last residue.** Write $\xi=(0;1,0)$ and $W=3A+z_1-\xi$. Both $D=z_1-\xi$ and $D''=z_1+2\xi$ satisfy the rounding conditions, so
$$
W=2A+(A-\xi)+z_1=2(A-\xi)+(A+\xi)+z_1,
$$
where $A$ and $A-\xi$ are partitions, and $A+\xi+z_1$ is one too.

* Blocking slacks for $A$ have $g(D)<0$. They are $x$, $x+y$ and $x-y$. Only $x-y$ vanishes on $z_2$. So $A-z_2\notin C$, by the forcing statement.
* By the first display $z_2$ must occur in $A-\xi$. So $M=A-\xi-z_2\in C$.
* Blocking slacks for $A-\xi$ are $y-x$, $d-x$ and $d-x+y$. Only $y-x$ vanishes on both $z_1$ and $z_2$. So $M-z_1\notin C$.
* In $W=2(A-\xi)+(A+\xi+z_1)$ decompose $A-\xi$ as $z_2$ together with a decomposition of $M$. This does not contain $z_1$, so $z_1$ must occur in the last term. So $F=A+\xi\in C$.
* $F-z_2\notin C$, since $A-z_2$ is the midpoint of $F-z_2$ and $M$.

Now $W=2M+F+z_1+2z_2$ and $F=M+2\xi+z_2$. We show $F-\nu\in C$. A slack negative there has $c_2>c_1$, since $g(F)\ge0$. Then $a+b>0$, so $a\ge0$, and
$$
g(F-\nu)=g(M)+2a+c_2-(c_2-c_1)=g(M)+2a+c_1\ge0,
$$
a contradiction. So $W=2M+(F-\nu)+3z_2$ is a decomposition into partitions and copies of $z_2$. By Rule T the base $z_1$ occurs in $M$ or $F-\nu$. But $M-z_1\notin C$ and $F-\nu-z_1=F-z_2\notin C$. This contradiction finishes the case. $\square$

## 5. Example, checks and the next step

**EXACT.** Take degree 14 and rank 4 on 9 elements. Two elements have count 11, and absence is chosen on them. The exceptional counts are $(9,8,6,5)$ and the other three elements have count 2. Both partners are transversal matroids, hence strongly base orderable, with presentations in the [replay](../code/square/replay.py). There are 107 common bases and the low restrictions span exactly $u_1+u_2-d$. Exactly two annihilated bases lie in the minimal face, and they are opposite. All four multisets of three copies fit. Both splits $13|24$ and $14|23$ are needed. So none of the earlier criteria that can be tested on the demand applies, and Theorem 1 does. The replay gives an independent decomposition with seven distinct bases.

**Checks.** The checker shares no code with the search. Files with a missing case or a false claim were rejected, as were most files with a missing step. A file that lacks only a redundant step is still a valid proof. The certificates also cover the [adjacent case](adjacent_REPORT.md), which has a separate hand proof.

**Controls.** The opposite-pair control on $M(K_4)$ lacks IDP, which every rule uses. C10P has IDP but lacks the [matroid chart](alln_REPORT.md), so its slacks need not have the form $\ell d+ax+by$ with $a,b\in\{0,\pm1\}$.

**Next step.** Four exceptional elements when all low restrictions vanish. Then $K=K_0$ has dimension four, with coordinates $d$ and four counts $u_1,\dots,u_4$ of sum $(r-|H|)d$. The annihilated bases are vertices of a hypersimplex. The same three rules apply once there is a reduction to low counts zero and three. The **first unmet condition** is the analogue of the [outside projection lemma](twobase_REPORT.md) in dimension four. It is stated so far only for $\dim K=3$.

## 6. Audit

This was done by the same author after publication, before building on the result. No error was found.

* **Rules (hand check).** Rules T, B and F, the bounds on $\kappa$ and the list of cases were rederived. In Rule F the base $z_A$ automatically has $c(z_A)=0$, since $c(W-3U)\ge-2$ and $c(W-3U)+3c(z_A)<0$. All multisets of three available bases and all 27 residues are listed, and the four available sets cover all sets of at least two corners up to symmetry.
* **Certificates (EXACT).** A [second checker](../code/square/audit.py) was written from §2 and shares no code with the first. It treats all large $\ell$ symbolically, so it does not use the estimate in §3. It accepts all 1,026 cases.
* **Dropped steps (EXACT).** The first test removed 12 random lines, and two of the damaged files were accepted. Both lacked only a redundant application of Rule F. All 4,080 single lines were then removed in turn. The two checkers agree on every damaged case. They accept 689 of them, always after removal of a derived step and never of a split or a closing line. Each accepted file is a complete proof for the second checker too, so the search had recorded more steps than needed.
