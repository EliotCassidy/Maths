# Three exceptional elements in every degree

**PROVED, Theorem 1.** Let $Q$ be the intersection of two matroid base polytopes. Suppose $Q$ has the integer decomposition property (IDP). For $k\ge1$ and integral $w\in kQ$, suppose
$$
\big|\{e:\min(w_e,k-w_e)>3\}\big|\le3 .
$$
Then $w$ is a sum of $k$ common bases whose distinct incidence vectors are affinely independent. In particular this holds for **all pairs of strongly base orderable matroids** by the [paired proof of IDP](defect_REPORT.md#balancing-while-retaining-a-witness). There is no restriction on the bases avoiding the chosen bits, rank, degree or face dimension.

This closes all three patterns left by [Theorem 2 of the reduction](uniformtail_REPORT.md). The key in the two-type cases is to use the failure of both exchanges between two zero bases to bound the degrees of two separate groups. A fixed-degree redistribution then permits a parity replacement that forces a forbidden base.

**EXACT.** [Replay](../code/threefree/README.md) · [Output](../code/threefree/results.txt). The proof is independent of computation.

**OPEN.** Four or more exceptional elements in general and Gijswijt–Regts Question 1. The conclusion is affine independence over the rationals. A weak unimodular cover is a stronger assertion.

## 1. Facts used from the reduction

For at most two exceptions [Theorem 68](descent_REPORT.md) suffices. Indeed, after fixing the low-count rows to zero, degree and the exceptional coordinates determine everything, and the base-size equation removes one parameter when there is an exception. Suppose there is a failure with three exceptions. Choose the less frequent bit at each other element. Work with the **reduced failure** of [Theorem 2](uniformtail_REPORT.md), denoting it by $b$ and its degree again by $k$. We recall the exact properties used below.

Use the cone $C$ on $Q$ and homogeneous columns $(1,\chi^B)$. The map $G$ records chosen bits, so its entries on $(d,u)$ are $u_e$ or $d-u_e$. Write $Gb=3\mathbf1_I$ with $I$ nonempty. A **partition** is an integral cone point with chosen counts $\mathbf1_I$, or $\mathbf1_{I_i}$ when a subset of rows is specified. We allow any number of columns with zero chosen counts in a partition. IDP decomposes every integral cone point into columns because every integral point of $Q$ is binary and hence is the incidence vector of a common base. All constituents of a feasible splitting of $b$ lie in its minimal face. To say a point can contain a column means that subtracting it leaves a cone point.

After the complementation in the reduction, write $x,y,t$ for the three formal zero columns, indexed by the exceptional element that each takes. We also use these letters to name their exceptional coordinates. Each avoids all chosen bits. They are a lattice basis of the kernel of $G$ subject to the base-size equation. Thus we identify a difference of partitions on the same rows with its three exceptional coordinates, in order $x,y,t$. Its degree is their sum. In the two-type cases $x,y$ are available in the face and $t$ is unavailable. Expressions involving the formal $t$ always require a feasibility check.

By [§§1 and 3 of the reduction](uniformtail_REPORT.md#3-removing-the-outside-columns) we have the following facts.

* No active column, meaning a column taking a chosen bit, can occur three times. The maximum total number of zero copies in a decomposition is three.
* Any decomposition covering each positive row by a double is optimal. In particular if $b=2A+B$ for partitions, any decompositions of $A$ and $B$, taking the former twice, give an optimum. **Every optimum uses at least two distinct zero types.** With two available types, both are compulsory.
* After separating the zero columns, the active support of an optimum consists of one or two groups. Each row joins a double to a singleton, and groups are connected components of these edges. In group $i$ let $A_i$ be the sum of doubles counted once and $F_i$ the sum of singletons. Both partition the same rows. Put $e_i=F_i-A_i$. In any linear relation on the distinct homogeneous columns the two coefficients across each edge are opposite. Thus with one group, a difference outside the span of the used zero columns gives independent support.

For every defining rank slack $g(d,u)=d\,r(S)-u(S)$ of either matroid, coordinate bound or degree, put
$$
c=(c_x,c_y,c_t)=(g(x),g(y),g(t)).
$$
The charges are integers of spread at most one, nonnegative on available types. Together with the base-size equation these tests suffice for membership. By [§4 of the reduction](uniformtail_REPORT.md#4-rounding-the-exceptional-counts), if $c\ne0$ then $g(b)\ge4$. Also $g(b)\ge3a$ for $a$ the minimum charge on available types, by the three possible copies in total.

### Blocking an active triple

Use a rounding vector $D$ in the three coordinates, writing $ZD=D_x x+D_y y+D_t t$. We take
$$
A=(b-ZD)/3,\qquad B=A+ZD,\qquad b=2A+B .
$$
If $D$ agrees modulo three with the exceptional counts then $A$ is integral by the base-size equation and the chosen counts. For the initial rounding in each case below
$$
-1\le c\cdot D\le a+2 .
$$
This suffices for feasibility. For $c\ne0$ we have $a+2<\max(4,3a)$, so $g(A)\ge1$ by integrality. Then $g(B)\ge0$. Both points are partitions.

For any active column $v$ of a decomposition of $A$ there is a defining slack with $g(b)<3g(v)$, since otherwise IDP would allow a triple. Thus
$$
c\cdot D=-1,\qquad g(A)=g(v).
\tag{1}
$$
Call this a blocking slack for $v$. It vanishes on all other columns of that decomposition of $A$. For any other group $l$ we have
$$
c\cdot e_l=g(F_l)-g(A_l)=g(F_l)\ge0 .
\tag{2}
$$
In particular, if all chosen blocking slacks have the same charge $c$ with $c\cdot\sum_l e_l<0$, there can be only one group. For two groups, apply (2) to each from the other.

## 2. Three available types, residues $(1,1,2)$

Take $D=(1,1,-1)$. The spread bound gives the stated range, and the only negative case has $c=(0,0,1)$.

We spell out the information from the [last pattern of the reduction](uniformtail_REPORT.md#three-zero-types). Every decomposition of $B=A+x+y-t$ must contain $t$. Indeed (1) prevents any occurrence of $t$ in $A$. If $B$ could also avoid it, the active differences would sum to a vector with $t$ coordinate $-1$. Then (2) forces a single group, independent of the used zero columns by that coordinate. From feasibility of $A+x+y-2t$ we get feasibility of $A+x-t$ and $A+y-t$. For instance twice the first equals $A+(A+x+y-2t)+x-y$, with even slack at least $-1$. Adding $y$ separately to the first partition completes $B$, so it too must contain $t$. Likewise for the other. Thus
$$
F=A+x-2t,\qquad A+y-2t
$$
are feasible. The point $A-t$ is infeasible since $3(A-t)+x+y+2t=b$ would allow an active triple. For a slack $g_0$ witnessing this, feasibility of both displayed points gives
$$
g_0(A)<c_t,\qquad g_0(A)+\min(c_x,c_y)\ge2c_t .
$$
Hence $c_x=c_y=c_t+1$, $c_t\ge1$, $g_0(A)=c_t-1$ and $g_0(F)=0$. Neither $A$ nor $F$ can contain a zero column.

Now take the optimum $2A+F+y+t$. The group differences sum to $x-2t$. All blocking charges are $(0,0,1)$, strictly negative on this sum. By (2) there is one group. Its difference is independent of $y,t$ because of the $x$ coordinate. This contradicts failure.

## 3. A common argument for the two remaining patterns

Here $x,y$ are available and $t$ is unavailable.

**Lemma.** In a reduced failure there cannot be partitions $U,F$ with
$$
b=2U+F+x+y,\qquad
F-U=(\lambda-2)x+y-\lambda t,\qquad \lambda\in\{1,2\},
\tag{3}
$$
and a defining slack $g_0$ with charges $(p,q,q-1)$ satisfying
$$
g_0(F)=0,\qquad 0<p\le q,\qquad g_0(U)<p .
\tag{4}
$$

**Proof.** Neither partition can contain a zero column by (4). In particular $F-U$ is the sum of the active differences. Its nonzero $t$ coordinate rules out a single group, so there are exactly two.

### Two impossible exchanges

Neither $F+x-y$ nor $F+y-x$ is feasible. Indeed, if $F+x-y$ were feasible, the optimum
$$
2U+(F+x-y)+2y
$$
would force $F+x-y$ to contain $x$. Subtracting that $x$ leaves $F-y$. This contradicts $g_0(F)=0$. Likewise $F+y-x$ with two copies of $x$ would force $F-x$.

Thus there is a defining slack tight at $F$ with $c_y>c_x$, and another with $c_x>c_y$. Indeed an exchange changes a slack by at most one, so infeasibility starting at an integral feasible point requires a tight inequality. We also have $g_0$ tight at $F$ with $c_y>c_t$. The three tests may overlap.

### Degrees of the two groups

Write $(X,Y,T)$ for either group difference $e_i$ and $d=X+Y+T$ for its degree. Write $U_i$ for the double parts counted once each. Every slack tight at $F$ vanishes on both singleton parts $F_i$, so $c\cdot e_i\le0$. When $d\ge0$, the three tight tests give
$$
\begin{array}{c|c}
\text{charge comparison}&\text{necessary alternative}\\ \hline
c_x>c_y&X\le0\ \text{or}\ X+T\le0\\
c_y>c_x&Y\le0\ \text{or}\ Y+T\le0\\
c_y>c_t&Y\le0\ \text{or}\ X+Y\le0 .
\end{array}
\tag{5}
$$
Indeed subtract the least charge times $d$. In each test the least charge is nonnegative, and the remaining coefficients are zero or one. If $Y>0$, the last two rows force $T,X\le-Y$, impossible. Thus $Y\le0$.

We also need a restriction from the double parts. For any active column $v$ of $U$, choose a slack with $g(b)<3g(v)$. As in (1), this gives
$$
c\cdot(\lambda-1,2,-\lambda)<0
$$
by (3). For $\lambda=1$ the only possibilities are $(0,0,1)$ and $(1,0,1)$. For $\lambda=2$ these two and $(1,1,2)$ are the only possibilities. Indeed $c_t$ must exceed $c_y$, so with $c_y=a$ the other charges are $c_t=a+1$ and $c_x=a$ or $a+1$. Substitution gives the lists. The negative values are $-1$ or $-2$, so integrality still forces $g(U)=g(v)$. Consequently (2) applies with $U$ on the double side. Choosing a blocker in the **other** group shows that every difference satisfies
$$
T\ge0\qquad\text{or}\qquad X+T\ge0\qquad\text{or}\qquad d+T\ge0 .
\tag{6}
$$

The degrees sum to $-1$. Name the group of nonnegative degree first. We have $Y_1\le0$, so $Y_2\ge1$. Since $d_2<0$ and $X_2+T_2=d_2-Y_2<0$, (6) requires $T_2\ge0$. Thus $T_1\le-\lambda$ and $X_1=d_1-Y_1-T_1>0$. By (5), $X_1+T_1\le0$. As $d_1\ge0$ and $Y_1\le0$, this forces $d_1=Y_1=0$. Writing $m=T_2\ge0$, we obtain
$$
e_1=(m+\lambda)(x-t),\qquad e_2=-(m+2)x+y+mt .
\tag{7}
$$

### Redistributing the exceptional counts

For fixed chosen counts and degree the feasible exceptional counts are a box intersected with one prescribed sum. All nonexceptional coordinates are fixed, and each rank bound involving two of the three exceptional positions becomes a bound on the third by the sum. Thus any point of the same sum coordinatewise between two feasible points is feasible.

Replace the double partitions $U_1,U_2$ by
$$
U'_1=U_1+m(x-t),\qquad U'_2=U_2+m(t-x).
$$
The first lies between $U_1$ and $F_1$ by (7). For the second use $U_2$ and $F_2+x$, both of the degree of $U_2$. Their difference is $-(m+1)x+y+mt$, which brackets the change $m(t-x)$ coordinatewise. Both replacements are integral and their sum is still $U$. Now $F_2-U'_2=-2x+y$, so
$$
L=(U'_2+F_2+y)/2=U'_2-x+y
$$
is integral and feasible. Use
$$
b=2U'_1+F_1+U'_2+2L+x .
$$
This is an optimum because the two sets of rows still have doubles. Neither $U'_1$ nor $U'_2$ can use a zero since their sum is $U$, and neither can $F_1$. Thus $L$ must contain $y$. But $L-y=U'_2-x$ would let $U$ contain $x$, contradicting (4). This proves the lemma. $\square$

## 4. Two available types, residues $(0,2,2)$

Take $D=(0,2,-1)$. Its dot product is between $a-1$ and $a+2$ by the spread condition. The only charges giving a negative dot product are $(0,0,1)$ and $(1,0,1)$. If $A$ could contain $x$, (1) would force every blocker in that decomposition to have charge $(0,0,1)$. The total active difference has $t$ coordinate $-1$ since $t$ is unavailable. Thus (2) would give one group and its difference would be independent of $x,y$. So $A-x$ is infeasible and $B$ must contain $x$.

The point $A+y-t$ is feasible. Indeed twice this point equals $A+(B-x)+x-t$ and each slack is even and at least $-1$. We can therefore decompose $B$ as $(A+y-t)+y$. Since $x$ is compulsory we get the feasible partition
$$
F=A+y-t-x .
$$
Choose a slack witnessing infeasibility of $A-x$. Then
$$
c_x>g_0(A)\ge c_x+c_t-c_y .
$$
Hence $c_y=c_t+1$, $g_0(A)=c_x-1$ and $g_0(F)=0$. Write $p=c_x$, $q=c_y$. We have $p\ge1$ and $q\ge p$ by the spread condition. Apply the lemma with $U=A$ and $\lambda=1$.

## 5. Two available types, residues $(1,2,1)$

Take $D=(1,-1,1)$. The dot product is between $a-1$ and $a+2$. Its only negative cases are $(0,1,0)$ and $(0,0,-1)$. If $A$ could contain $y$, all blockers in that decomposition would have charge $(0,0,-1)$ by (1). The total active difference has $t$ coordinate one. As before (2) gives one group and independence. Thus $A-y$ is infeasible and $B$ must contain $y$.

Consider the two partitions
$$
E=A+x-y,\qquad R=A+t-x .
$$
Indeed $2E=A+(B-y)+x-t$ has even slack at least $-1$, and $R$ is feasible by $g(A)\ge1$ for nonzero charges. Now $b=2E+y+R$. Since $E-x=A-y$ is infeasible, $R$ must contain $x$. This gives
$$
A+t-2x\in C .
\tag{8}
$$

In contrast $B-2x$ is infeasible. Otherwise $b=2A+2x+(B-2x)$ would force $y$ in the last term. Thus $A+t-x-2y$ would be feasible. For every charge with $c_y>0$ this gives
$$
g(A)\ge c_x+2c_y-c_t\ge c_y ,
$$
since $c_t\le c_x+c_y$ in that case. When $c_y=0$ we already have the same bound. This contradicts infeasibility of $A-y$.

It follows that $A-x$ is feasible. Otherwise both zero types must occur in any one decomposition of $B$, giving $B-x-y=A+t-2y$ feasible. Its midpoint with (8) is $A+t-x-y=B-2x$, a contradiction.

Take a slack $g_0$ witnessing infeasibility of $B-2x$. Then
$$
g_0(A)+c_t<c_x+c_y,\qquad
g_0(A)\ge c_x,\qquad g_0(A)+c_t\ge2c_x
$$
by $A-x$ and (8). Thus $c_y$ exceeds both other charges. They are $(a,a+1,a)$ and $g_0(A)=a$. Since $B-y=A+x+t-2y$ is feasible, $a\ge2$.

Finally put $U=A+t-y$. Twice this point is $A+(B-y)+t-x$, so it is feasible by evenness. We have $g_0(U)=a-1$, ruling out either zero column in $U$. The remaining partition is
$$
b-2U=A+x+y-t .
$$
It is feasible since $c_x+c_y-c_t\ge-1$ and $g(A)\ge1$ for nonzero charges. Both $x,y$ must occur together here. Removing them gives $F=A-t$ with $g_0(F)=0$. Now $F-U=y-2t$, and (4) holds with $p=a$, $q=a+1$. The lemma with $\lambda=2$ finishes the proof of Theorem 1. $\square$

## 6. Checks, scope and dependencies

The [supplementary calculation](../code/threefree/README.md) checks the linear implications by contradiction over unbounded integer variables. For example, it takes all alternatives in (5) for the first group and (6) for the second and checks both directions of the equalities in (7). It also checks the feasibility inequalities in the two different roundings of §5. In particular (8) alone does not justify removing both zero types from $B$. The proof uses a single decomposition containing both under the hypothesis that $A$ can contain neither.

**EXACT examples.** Let $H,J$ be disjoint sets of size $h$ with three further elements indexed by $x,y,t$. Take rank $h+1$ and counts $k-3$ on $H$, three on $J$. Choose absence on $H$ and presence on $J$. Each partner imposes at most one extra upper bound on a base. The following demands realize the three residue patterns and have a maximum of three zero copies.

| $h$ | $k$ | Exceptional counts | First bound | Second bound | Independent support size |
|---|---|---|---|---|---|
| 7 | 16 | $(6,5,5)$ | $H\cup\{t\}$ at most 7 | $J\cup\{t\}$ at most 2 | 15 |
| 5 | 13 | $(4,5,4)$ | $H\cup\{t\}$ at most 5 | $J\cup\{t\}$ at most 2 | 12 |
| 10 | 13 | $(4,4,5)$ | none | $J$ at most 3 | 13 |

Each partner is a truncation of a partition matroid. Fix common elements of two bases and match the remaining elements within each side of the cap as far as possible. All remaining matched pairs cross in one direction, so any subset switch keeps both counts between the original counts. This proves strong base orderability.

The first two rows have zero bases $H+x,H+y$, where $+$ means adjoining the indicated element. The last row has all three types. The second bound has total slack respectively $6,7,9$ and a zero copy costs respectively $2,2,3$, ruling out four copies. The [explicit witnesses](../code/threefree/replay.py) attain three, include every available type and have the indicated homogeneous ranks by integer elimination. The examples illustrate the parameters and do not claim to satisfy the hypothetical failure conditions, in particular the prohibition on active triples.

The proof uses the [reserved partition and three-coordinate slice](reserve_REPORT.md), the [small-kernel theorem](descent_REPORT.md) and the [reduction](uniformtail_REPORT.md). The opposite-pair example on $M(K_4)$ lacks IDP. The binary IDP example C10P fails the [matroid chart test](alln_REPORT.md). The charge bounds and the box interpolation are specific uses of the rank inequalities. With four exceptions, an inequality involving two of them can constrain a pair sum independently of single-coordinate bounds. The argument above gives no such interpolation in that setting.
