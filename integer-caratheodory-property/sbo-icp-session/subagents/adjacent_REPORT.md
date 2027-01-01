# Two adjacent annihilated bases

This solves the [reduced demands of the previous step](twobase_REPORT.md) when exactly two annihilated bases are available and they are adjacent. Let $Q$ be the intersection of two matroid base polytopes with the integer decomposition property (IDP), and let $b=(k,w)$ be an integral demand with four exceptional elements. Suppose the restrictions of the rank slacks of value at most three span a single pair equation $u_1+u_2=ad$. A common base is **annihilated** if all low rows vanish on it. Annihilated bases are corners of a unit square in $(u_1,u_3)$. Two of them are **opposite** if they differ in both coordinates and **adjacent** if they differ in one.

**PROVED, computer-assisted, Theorem 1.** In the pair case, affine ICP holds at $b$ unless the minimal face contains two **opposite** annihilated bases.

**PROVED, Corollary 2.** A failure in the pair case needs $u_1+u_2=d$ and $u_3+u_4=d$ on the kernel $K$. So affine ICP holds in the pair case, in every degree, whenever $a\ne1$ or $r-|H|-a\ne1$. Here $r$ is the common rank and $H$ is the set of other elements where absence is the chosen bit.

The argument below is a hand proof, checked by its author only. Computer assistance enters through the [reduction](twobase_REPORT.md) and the [lattice lemma](diamond_REPORT.md#2-regions-that-miss-a-parity-class) behind it.

**EXACT.** [Checks](../code/adjacent/README.md) · [Output](../code/adjacent/results.txt).

**SBO or IDP.** Only IDP and the two matroid rank systems are used. Strong base orderability enters only as a source of IDP.

**UPDATE.** The [next step](square_REPORT.md) settles the pair case with opposite annihilated bases, hence the whole pair case. **OPEN.** The case of zero restriction rank, and [Gijswijt–Regts Question 1](https://arxiv.org/abs/1004.4552). The conclusion is affine independence over the rationals, not a weak unimodular cover.

## 1. Setup

Assume affine ICP fails and no two opposite annihilated bases are in the face. Pass to the reduced failure $W$ of [Theorem 1 of the previous step](twobase_REPORT.md). Its annihilated bases form a subset of the earlier ones, and at least two are needed. Three corners of a square include an opposite pair. So there are exactly two, $z_1$ and $z_2$, and they are adjacent. After symmetries of the square and a shear, coordinates $(d;x,y)$ on $K$ are such that
$$
z_1=(1;0,0),\qquad z_2=(1;1,0),\qquad \omega=(0;0,1),\qquad \nu=z_2-z_1 .
$$
The vectors $z_1,z_2,\omega$ are a lattice basis of $K$. We write $y(\cdot)$ for the last coordinate. It vanishes on $z_1,z_2$.

A **partition** is an integral cone point on which every row of $G$ has the value it has at $W/3$, which is zero or one. A column is active if some row of $G$ is nonzero on it. We use the following facts.

* **(a)** No active column occurs three times in a decomposition of $W$. If $W=2U+V+mz_1+nz_2$ with partitions $U,V$ and $m,n\ge0$, then decomposing $U$ and $V$ gives an optimal decomposition. Its active columns form one or two closed groups, with sums $U_i$ of doubles taken once and $V_i$ of singletons, and $e_i=V_i-U_i$. The $e_i$ are independent together with any one $z_j$.
* **(b)** **Every decomposition as in (a) uses both $z_1$ and $z_2$.** Otherwise its support is independent by (a).
* **(c)** If $y(V-U)\ne0$ there are exactly two groups. Indeed with one group $y(e_1)=y(V-U)\ne0$, so $e_1,z_1,z_2$ are independent.
* **(d)** A defining slack $g$ has charges $(c_1,c_2,f)=(g(z_1),g(z_2),g(\omega))$ with $c_1,c_2\ge0$, $|c_2-c_1|\le1$ and $|f|\le1$. If $g\ne0$ on $K$ then $g(W)\ge4$. Put $m_g=\min(c_1,c_2)$. Then $g(W)\ge3m_g$, and $g(W)\ge3m_g+1$ if $c_1\ne c_2$ and $m_g>0$.

For the last bound, some decomposition has three copies of annihilated bases. If $g(W)=3m_g$, these are exactly three copies of the cheaper one, say $z$, and $g$ vanishes on the other columns. At $W-3z$ the rows $G$ and $g$ are at most three, and their common kernel is a proper subspace of $K$. By [Theorem 68](descent_REPORT.md) $W-3z$ has an independent support. The slack $g$ vanishes on it and not on $z$, so adding $z$ keeps independence. This is a contradiction.

### Rounding

Let $D\in K$ with $W-D\in3L$, where $L$ is the lattice, and suppose
$$
-2\le g(D)\le g(W)+2\qquad\text{for every defining slack}.
\tag{1}
$$
Then $U=(W-D)/3$ and $V=U+D$ are partitions with $W=2U+V$. Indeed $g(U)\ge-\frac23$ and $3g(V)=g(W)+2g(D)\ge0$.

**Blocking.** Let $W=3U+D$ with $g(D)\ge-2$ for all $g$, and decompose $U$. For every active column $v$ of $U$ some defining slack has $g(W)<3g(v)$, since otherwise IDP would give three copies of $v$. As $g(U)\ge g(v)$, this forces
$$
g(D)<0,\qquad g(U)=g(v).
$$
So $g$ vanishes on all other columns of this decomposition of $U$, including its annihilated bases. If $v$ is in one group and $l$ is another group, then $g(e_l)=g(V_l)\ge0$.

**Forcing.** Suppose there are two groups, and choose a blocking slack for one column of $U$ in each. If both have the same charges $c$, then $c\cdot(e_1+e_2)\ge0$. We call a blocking slack **pure** if its charges are $(0,0,\pm1)$. If all are pure, the sign is opposite to that of $y(D)$, and $y(e_1)+y(e_2)=y(D)$. This is a contradiction. So by (c), **if $y(D)\ne0$, not all blocking slacks of a decomposition of $U$ are pure.**

**Exchange.** Since $|c_2-c_1|\le1$, if $U\in C$ and $U+\nu\notin C$ then some defining slack has $g(U)=0$ and $c_1=c_2+1$. If $U-\nu\notin C$ then some defining slack has $g(U)=0$ and $c_2=c_1+1$.

Write the residue of $W$ as $D\equiv\alpha z_1+\beta z_2+\gamma\omega$ modulo three. Reflection in $y$ and interchange of $z_1,z_2$ preserve the setting. So we may take $\gamma\in\{0,1\}$.

## 2. Residue $\gamma=0$

Take $D=\alpha z_1+\beta z_2$ with $\alpha,\beta\in\{0,1,2\}$, but $D=-z_1+2z_2$ for $(2,2)$. Then (1) holds. For nonnegative coefficients $g(D)\le3m_g+2$, and $g(D)\leq 3$ if $m_g=0$. In the signed case $m_g-1\le g(D)\le m_g+2$.

If $D=0$ the partition $U$ can be used three times, contrary to (a). Otherwise start from $W=2U+V$ and always select all groups and one copy of each $z_j$ whose coordinate in $\sum e_i$ is odd. This is a parity step, because both $z_j$ are present by (b) and $y(\sum e_i)=0$ throughout. Write $\sum e_i=\sum u_jz_j$ and let $r_j\ge1$ be the multiplicities. By the [scalar descent](uniformtail_REPORT.md#lower-dimension-and-a-descent-for-whole-selections) the integer $\sum_j\big(\max(0,2u_j-r_j)+\max(0,-u_j-r_j)\big)$ does not increase. It drops unless every $j$ with $2u_j>r_j$ has $u_j=r_j=1$ and no new copy of $z_j$ is inserted. Some $2u_j>r_j$, since otherwise the singletons $\sum V_i$ could be used three times. In the exceptional case $z_j$ is absent at the next state, contrary to (b). So the integer drops for ever, a contradiction.

## 3. Residue $\gamma=1$ with the easier $(\alpha,\beta)$

**$\alpha,\beta\ge1$, not both two.** Take $D=\alpha z_1+\beta z_2+\omega$. We have $g(D)\ge-1$ and $g(D)\le3m_g+2+h$, where $h=1$ if $c_1\ne c_2$ and $h=0$ otherwise, and $g(D)\le3$ if $m_g=0$. So (1) holds. If $g(D)<0$ then $c_1=c_2=0$. So every blocking slack is pure, a contradiction.

**$(\alpha,\beta)=(0,2)$, and $(2,0)$ by symmetry.** Take $D=2z_2+\omega$ and $A=(W-D)/3$. Also take $D''=2z_2-2\omega$, for which $(W-D'')/3=A+\omega$. Both satisfy (1), since $g(D)\le2m_g+3$ and $g(D'')\le2m_g+4$. Now
$$
W=2A+(A+\omega)+2z_2=2(A+\omega)+(A-\omega+2z_2).
$$
Decompose $A$ and $A+\omega$. By (b), $z_1$ occurs in one of them. If it occurs in $A$, every blocking slack for $A$ has $c_1=0$ and $2c_2+f<0$, so it is pure. If it occurs in $A+\omega$, every blocking slack there has $c_1=0$ and $2c_2-2f<0$, so it is pure. Both are contradictions.

Three residues are left: $\omega$, $z_2+\omega$ (with $z_1+\omega$ by symmetry) and $2z_1+2z_2+\omega$.

## 4. Residue $z_2+\omega$

Let $W=3A+z_2+\omega$. As before (1) holds for $z_2+\omega$ and for $z_2-2\omega$, so $A$, $A+\omega$ and $A-\omega+z_2$ are partitions, and
$$
W=2A+(A+\omega)+z_2=2(A+\omega)+(A-\omega+z_2).
$$
**$A-z_1\notin C$.** Otherwise decompose $A$ with $z_1$. Blocking slacks have $c_1=0$ and $c_2+f<0$, so they are pure.

By (b) every decomposition of $A+\omega$ therefore contains $z_1$. Put $M=A+\omega-z_1\in C$. If $M-z_2\in C$, decompose $A+\omega$ with both $z_j$. Its blocking slacks have $c_1=c_2=0$ and are pure, a contradiction. So $M-z_2\notin C$, and in the second display $z_2$ occurs in $A-\omega+z_2$. So $F=A-\omega\in C$, and
$$
W=2M+F+2z_1+z_2,\qquad F-M=z_1-2\omega .
$$

* **Slack $g$.** If $F+\nu\in C$, then $W=2M+(F+\nu)+3z_1$. By (b), $z_2$ occurs in $F+\nu$, as $M-z_2\notin C$. Then $F-z_1\in C$. But $A-z_1$ is the midpoint of $F-z_1$ and $M$, a contradiction. So some slack has $g(F)=0$ and charges $(a+1,a,f)$. Now $g(A)=f\ge0$ and $g(M)=2f-a-1\ge0$. So $f=1$ and $a\le1$.
* **Slack $g'$.** We have $W=2A+M+z_1+z_2$. If $M-\nu\in C$, then $W=2A+(M-\nu)+2z_2$, so $z_1$ occurs in $M-\nu$ and $M-z_2\in C$, a contradiction. So some slack has $g'(M)=0$ and charges $(b,b+1,f')$. Then $g'(F)=b-2f'\ge0$.

By $A-z_1\notin C$ some slack has $g''(A)<c''_1$, and $g''(M)\ge0$ and $g''(F)\ge0$ give $f''=1$, $g''(M)=0$ and $c''_1\ge2$. So $M$ does not contain $z_1$. It does not contain $z_2$ either. Since $F-z_1\notin C$, only $z_2$ can occur in $F$, say $m\ge0$ times. The groups of $2M+F+2z_1+z_2$ satisfy
$$
e_1+e_2=z_1-2\omega-mz_2=(1-m;-m,-2).
$$
There are two by (c). Here $W=3M+3z_1+z_2-2\omega$, so blocking slacks for $M$ have $3c_1+c_2-2f<0$. Their charges are $(0,0,1)$ or $(0,1,1)$, that is, $y$ or $x+y$. Each is negative on $e_1+e_2$, so both occur, and we may number the groups with
$$
y_1\ge0,\qquad x_2+y_2\ge0 .
$$
So $y_2\le-2$, $x_2\ge2$ and $x_1=-m-x_2\le-2$. Since $g$ vanishes on $F$ and $g'$ on $M$, we have $g(e_1)\le0\le g'(e_1)$. That is,
$$
(a+1)d_1\le x_1-y_1,\qquad bd_1+x_1+f'y_1\ge0 .
$$
The first gives $d_1<0$. The second then forces $f'=1$, so $b\ge2$ and $y_1\ge|x_1|+b|d_1|$. Returning to the first, $(a+1)|d_1|\ge2|x_1|+b|d_1|$. As $a+1\le2\le b$, this gives $x_1=0$, a contradiction.

## 5. Residue $\omega$

Let $W=3A+\omega$. Then (1) holds for $\omega$ and $-2\omega$. So $A$, $A+\omega$, $A-\omega$ are partitions, and
$$
W=2A+(A+\omega)=2(A+\omega)+(A-\omega).
$$
If a decomposition of $A$ contains both $z_j$, its blocking slacks have $c_1=c_2=0$ and are pure. The same holds for $A+\omega$. Both are contradictions. So by (b) one $z_j$ occurs in $A$ and the other in $A+\omega$. By symmetry let
$$
P=A-z_1\in C,\qquad M=A+\omega-z_2\in C,\qquad P-z_2\notin C,\qquad M-z_1\notin C .
$$
In $W=2M+2z_2+(A-\omega)$ the base $z_1$ must occur in $A-\omega$. So $R=A-\omega-z_1=P-\omega\in C$, and
$$
W=2P+M+2z_1+z_2=2M+R+z_1+2z_2 .
$$
**Slack $g$.** If $M+\nu\in C$, then $W=2P+(M+\nu)+3z_1$ forces $z_2$ in $M+\nu$, so $M-z_1\in C$, a contradiction. So some slack has $g(M)=0$ and charges $(a+1,a,f)$. Since $P=M+\nu-\omega$, we get $g(P)=-1-f\ge0$. So
$$
f=-1,\qquad g(P)=g(M)=0,\qquad g(R)=1 .
$$

**Case 1: $R-z_2\notin C$.** If $R-\nu\in C$, then $W=2M+(R-\nu)+3z_2$ forces $z_1$ in $R-\nu$, so $R-z_2\in C$, a contradiction. So some slack has $g_2(R)=0$ and charges $(b,b+1,f_2)$. Then $g_2(P)=f_2$ and $g_2(M)=2f_2-1$. So $f_2=1$ and $g_2(P)=g_2(M)=1$.

Use $W=2P+M+2z_1+z_2$. Since $g(z_1)>0$, neither $P$ nor $M$ contains $z_1$, and $P$ does not contain $z_2$. Let $M$ contain $m$ copies of $z_2$. Then $e_1+e_2=(-m;-1-m,1)$, and there are two groups. Since $W=3P+3z_1+\omega$, blocking slacks for $P$ have $3c_1+f<0$. Their charges are $(0,0,-1)$ or $(0,1,-1)$, that is, $-y$ or $x-y$. Each is negative on the sum, so both occur, and we may assume
$$
y_1\le0,\qquad x_2\ge y_2\ge1 .
$$
The slack $g$ vanishes on all columns of $P$ and $M$. So $(a+1)d_i=x_i+y_i$, and $d_2\geq1$. Then $g_2(e_1)=(a+1+b)d_1$ with $d_1=-m-d_2<0$. Since $g_2(P_1)\le g_2(P)=1$ and $g_2(M_1)\ge0$, we get $(a+1+b)(m+d_2)\le1$. So $a=0$ and $d_2=1$. But then $x_2+y_2=1$, a contradiction.

**Case 2: $N=R-z_2\in C$.** Then $g(N)=1-a\ge0$, so $a\le1$. We have
$$
W=2M+N+z_1+3z_2,\qquad N-M=-z_1-2\omega .
$$
Let $g'$ be a slack with $g'(P)<c'_2$, from $P-z_2\notin C$. Then $g'(N)=g'(P)-f'-c'_2\ge0$ gives $f'=-1$, $g'(N)=0$ and $g'(P)=c'_2-1$. Also $g'(M)=g'(P)+c'_1-c'_2-1\ge0$ gives $c'_1\ge2$. So $c'_2\ge1$ and $N$ contains no $z_j$. Also $M-z_1\notin C$. If $N-\nu\in C$, then $W=2M+(N-\nu)+4z_2$ forces $z_1$ in $N-\nu$, so $N-z_2\in C$, contrary to $g'(N)=0$. So some slack has $g_2(N)=0$ and charges $(b,b+1,f_2)$.

Let $M$ contain $m$ copies of $z_2$. Then $e_1+e_2=(m-1;m,-2)$ and there are two groups. Since $W=3M+3z_2-2\omega$, blocking slacks for $M$ have $3c_2-2f<0$. Their charges are $(0,0,1)$ or $(1,0,1)$, that is, $y$ or $d-x+y$. The sums are $-2$ and $-3$, so both occur, and we may assume
$$
y_1\ge0,\qquad d_2-x_2+y_2\ge0 .
$$
So $y_2\le-2$, $x_2\le d_2-2$ and $x_1=m-x_2\ge m+2-d_2=d_1+3$. Since $g$ vanishes on $M$ and $g_2$ on $N$, we have $g(e_1)\ge0\ge g_2(e_1)$. That is,
$$
(a+1)d_1\ge x_1+y_1\ge d_1+3+y_1,\qquad bd_1+x_1+f_2y_1\le0 .
$$
The first gives $a=1$ and $d_1\ge3+y_1>0$. The second then forces $f_2=-1$ and $y_1\ge x_1\ge d_1+3$. Together $d_1\ge6+d_1$, a contradiction.

## 6. Residue $2z_1+2z_2+\omega$

Let $W=3J+2z_1+2z_2+\omega$. Here $J$ is integral, perhaps outside $C$. Put $A_1=J+z_1$ and $A_2=J+z_2$. The rounding vectors $-z_1+2z_2+\omega$ and $2z_1-z_2+\omega$ have values between $-2$ and $m_g+3$, so (1) holds and
$$
W=2A_1+B_1=2A_2+B_2,\qquad B_1=J+2z_2+\omega,\quad B_2=J+2z_1+\omega
$$
with partitions $A_i,B_i$.

**$J\notin C$.** Otherwise $D=2z_1+2z_2+\omega$ has values at least $-1$, $J+D\in C$ since $g(W)+2g(D)\ge0$, and $W=2J+(J+D)$. Its blocking slacks are pure, a contradiction.

So $A_1$ does not contain $z_1$ and $A_2$ does not contain $z_2$. Not both $J-\nu=A_1-z_2$ and $J+\nu=A_2-z_1$ are in $C$, since $J$ is their midpoint. Let $g$ be a slack with $g(J)=-j<0$. As $A_1,A_2\in C$, we have $c_1,c_2\ge j\ge1$.

**Neither is in $C$.** By (b), $B_1$ contains both $z_j$ in one decomposition, and so does $B_2$. So $J+\nu+\omega$ and $J-\nu+\omega$ are in $C$, and so is their midpoint $J+\omega$. Now $W=2A_1+(J+\omega)+2z_2$ forces $z_1$ in $J+\omega$. But $g(J+\omega-z_1)=-j+f-c_1<0$, a contradiction.

**Exactly one is in $C$.** By symmetry let $N=J+\nu\in C$ and $J-\nu\notin C$. Then $g(N)=-j+c_2-c_1\ge0$ gives $c_2=c_1+1$, $j=1$ and $g(N)=0$. So $N$ contains no $z_j$. As $A_2$ does not contain $z_2$, $B_2$ does. Put $S=B_2-z_2\in C$. Then
$$
W=2N+S+2z_1+z_2,\qquad S-N=z_1-2\nu+\omega .
$$
The point $S+\nu$ is in $C$. Otherwise some slack has $\bar g(S)=0$ and $\bar c_1=\bar c_2+1$, but then $\bar g(S)=\bar g(N)+\bar c_1+2+\bar f\ge2$. So $W=2N+(S+\nu)+3z_1$, and $z_2$ must occur in $S+\nu$. Then $S-z_1\in C$. But $g(S-z_1)=g(N)-2+f<0$, a contradiction.

All residues are excluded. This proves Theorem 1. $\square$

**Proof of Corollary 2.** Two opposite annihilated bases differ in both $u_1$ and $u_3$. Both satisfy $u_1+u_2=a$ and $u_3+u_4=r-|H|-a$ with binary entries, so both numbers are one. $\square$

## 7. Example, controls and the next step

**EXACT.** Take degree 11 and rank 6 on 11 elements. Five elements have count 8, and absence is chosen on them. The exceptional counts are $(6,6,5,5)$ and the other two elements have count 2. Both partners are transversal matroids, hence strongly base orderable, with presentations in the [replay](../code/adjacent/replay.py). There are 287 common bases and the low restrictions span exactly $u_1+u_2$, with $a=0$. Exactly two common bases in the minimal face are annihilated, and they are adjacent. All four multisets of three copies fit, so [Corollary 2 of the previous step](twobase_REPORT.md) does not apply. Both splits $13|24$ and $14|23$ are needed. Theorem 1 applies. The replay also gives an independent decomposition with ten distinct bases.

The [check](../code/adjacent/check.py) confirms the identities, ranges, lists of blocking charges and final contradictions for charges below 14 and group differences with entries at most 9. It is not part of the proof.

The opposite-pair control on $M(K_4)$ lacks IDP. C10P has IDP but lacks the [matroid chart](alln_REPORT.md), so (d) can fail.

**Next step.** Now $u_1+u_2=u_3+u_4=d$ on $K$. Start with exactly two opposite annihilated bases $z_1=(1;0,0)$ and $z_2=(1;1,1)$ in the face. Everything in §1 carries over except (d). The **first unmet condition** is the exchange step: a slack can now change by two between $z_1$ and $z_2$, so an infeasible exchange no longer gives a slack that is zero. Then treat three and four available bases.
