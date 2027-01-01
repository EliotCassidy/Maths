# Reserving one layer before a parity replacement

**PROVED, Theorem 1.** Let $Q$ be the intersection of two matroid base polytopes, and suppose $Q$ has the integer decomposition property (IDP). In particular the partners may be any two strongly base orderable matroids. Let $w\in kQ$ be integral. Exempt three elements. On every other element choose a bit occurring at most three times in the prescribed counts, so the chosen counts are $w_e$ or $k-w_e$. If **every common base in the minimal face at $w/k$ takes at least one of the chosen bits**, then $w$ has an integral decomposition into $k$ common bases whose distinct members are affinely independent. There is no bound on degree, rank or face dimension.

This removes the degree and dimension bounds of [Corollary 76](orbit_REPORT.md) for matroid intersections with IDP. The proof is by hand and does not use that finite search. In particular it handles changes of the groups during replacement. The more general [Lemma 2](#2-the-reserved-layer) converts a parity condition into a nonnegative replacement in any dimension.

**PROVED, [Theorem 4](#5-one-base-avoiding-all-chosen-bits).** The same conclusion holds if no two distinct bases avoiding all chosen bits occur together in an optimal decomposition as defined below. In particular one such base is allowed in the face, with any multiplicity.

**EXACT.** [Replay](../code/reserve/README.md) · [Output](../code/reserve/results.txt). The computations supplement the argument.

**UPDATE.** The [three-exception theorem](threefree_REPORT.md) removes the restriction on simultaneous zero bases. **OPEN.** Unrestricted numbers of exceptions and [Gijswijt–Regts Question 1](https://arxiv.org/abs/1004.4552). We prove affine independence over the rationals. A weak unimodular cover is a stronger goal.

## 1. The reduction to three independent signed directions

Use columns $v=(1,\chi^B)$ and demand $b=(k,w)$. Let $C$ be the cone on $Q$. Its integer points decompose into columns by IDP and binarity. For SBO pairs the paired path argument in [Theorem 1 of the exchange report](defect_REPORT.md) gives IDP. Each chosen literal is a linear form $g(q,x)=x_e$ or $q-x_e$. Use $G$ for their list. All representations of $b$ in $C$ use only the cone over its minimal face, so every column used has a positive entry of $G$. On the span of that face set $K=\ker G$. On $K$ the degree and two of the three exceptional coordinates determine all the rest by the base-size equation. Thus $\dim K\le3$.

Here are the facts about optimal decompositions we use, with the reduction included for clarity. They follow the [midpoint argument of Theorem 71](line_REPORT.md). Call a row covered at level $j$ if it is positive on a column with multiplicity at least $j$. Maximize first the number of rows covered at level three and then the number covered at level two. There are finitely many decompositions. A triple is a column of multiplicity three. No multiplicity exceeds three.

* No nonnegative real representation retaining the old triples can put weight at least three on a column touching a previously untripled row. Otherwise reserve the old triples and the new three copies and use IDP on the integral remainder.
* A parity relation selects distinct support columns with even sum. Replace them once each by two copies of a decomposition of their half-sum. Each row touched by the selection has selected sum two and is now covered at level two. It cannot have had a triple, and no existing coverage is lost. By optimality every touched row already had a double. Necessarily its entire support consists of this double and one singleton, both selected, since the total is at most three.
* Join a double to a singleton for each such two-column row. Mark every column meeting any other kind of row. The connected components containing no marked vertex are called closed groups. Every column meets a row. A parity relation selects a union of closed groups. All columns outside them, denoted by $O$, are independent modulo two and therefore over the rationals.

In group $i$ let $A_i$ be the sum of its doubles once each and $B_i$ the sum of its singletons. Both are **partitions** of its rows, meaning integral cone points with count one there and zero on all other rows. Set
$$
e_i=B_i-A_i,\quad X=\sum_i A_i,\quad W=\sum_i(2A_i+B_i),\quad S=W-3X=\sum_i e_i.
$$
Write $I$ for the union of the closed rows and $U$ for the rational span of $O$. The $e_i$ are independent in $K$. A real relation would let us change the two multiplicities $2,1$ oppositely in each group until one becomes zero, giving a triple on the opposite side. In any dependence of the support, the coefficients at the two ends of each closed edge are opposite. Thus a dependence requires a nonzero intersection of $\operatorname{span}\{e_i\}$ with $U$, since both lists are separately independent.

A parity step on a nonempty selection $J$ with even $\sum_{i\in J}e_i$ leaves the old selected doubles as singletons and inserts the half-sum of the selected partitions twice. The latter partitions the selected rows, and its columns cannot collide with the new singletons by the triple prohibition. The selected rows again form closed groups, possibly regrouped. The outside list, $I$ and $W$ are fixed. The change in $X$ is $\sum_{i\in J}e_i/2$ and the new sum of differences on those rows is the negative of that change.

We recall why a failure must admit an optimum with three groups. Let $\pi$ denote projection modulo $U$. The vector $\pi S$ cannot vanish in a state with groups. Indeed, any integer vector in $U$ reduces modulo two into the binary span of $O$, by an odd full column minor and Cramer's rule. If $S\in U$, its parity, the sum of all closed columns modulo two, must be zero since parity relations cannot involve $O$. Replacing all closed groups sends $S$ to $-S/2$ and keeps it in $U$, impossible indefinitely for a nonzero integral vector.

In a failure, take parity steps indefinitely by reducing primitive integral dependences. If there are always at most two groups then $\pi e_i$ span the line of $\pi S$ by the nonzero intersection above. This line stays fixed since the step is a combination of the $e_i$. All $X$ lie in one translate of the inverse image of that line and in the convex set
$$
\mathcal M=\{x\in C: W-2x\in C,\ Gx=\mathbf1_I\}.
$$
Here and below $\mathbf1_I$ is indexed by the chosen rows. Any two integral points $x,y$ of this set whose difference reduces into the binary span of $O$ have even difference. Otherwise take a nonempty subset of $O$ with sum $T$ of that parity. Use $W-x-y$ once and $(x+y+T)/2$ twice in place of $W+T$. The former is feasible by averaging, and the same coverage argument as above would put the selected outside columns in closed groups. Details of the coverage argument appear in §2.

Color the lattice points of the translate by parity in the one direction modulo $U$. This is possible since the lattice in the rational inverse image modulo its intersection with $U$ is free of rank one. Same-color points then have integral midpoint by the odd minor observation and the preceding test. Three noncollinear lattice points would allow repeated midpoint subdivision within their triangle, halving a positive absolute two-row area minor indefinitely. Thus the successive $X$ are collinear. Each step is nonzero and the previous step is minus a subset sum of the current independent differences. A parallel next step must therefore select exactly the same rows, as proportional nonempty zero-one selectors coincide. The step would halve up to sign forever. This proves that a failure reaches three groups.

In that state the differences form a basis of $K$. The outside columns have a nontrivial rational dependence **after applying $G$**, by the intersection with $U$. Reduce a primitive integral such relation modulo two. It gives a nonempty subset of $O$ with sum $T$ satisfying $GT\equiv0\pmod2$. No selected column touches a tripled row. Keep this $T$ for the next step.

## 2. The reserved layer

**Lemma 2.** In the optimal setting above, for any nonempty subset of $O$ with sum $T$ and even $GT$, there is no integral $Y$ satisfying
$$
GY=\mathbf1_I,\qquad Y\in C,\qquad W-Y\in C,\qquad Y\equiv W+T\pmod2 .
\tag{1}
$$
This test uses no bound on $\dim K$ or on the number of groups.

**Proof.** Remove $W$ and one copy of each selected outside vertex. Insert one decomposition of $Y$ and two copies of a decomposition of $(W+T-Y)/2$. Both inputs are integral and feasible. On $I$ the doubled input has count one. Each outside row meeting $T$ has selected sum two so also has count one on the doubled input. Triples remain and no other row loses coverage. Every outside row touched was therefore already covered at level two. Its selected sum two must consist of a selected double and a selected singleton, each contributing one. A double outside the selection would give total at least four. Thus all rows meeting the selected outside columns join two selected ends and give no marks. These vertices already formed closed groups, a contradiction. $\square$

The same argument works if $W-Y\in C$ is weakened to $W+T-Y\in C$. We use the stated version so the geometry does not depend on $T$.

The feasible region for $Y$ before imposing parity contains the whole parallelepiped
$$
\mathcal Z=X+\sum_i [0,1]e_i .
$$
Each point uses one convex mixture per group and leaves a nonnegative remainder. The target parity is consistent with $GY=\mathbf1_I$, since $GW=3\mathbf1_I$, and with the base-size equation. Thus only the degree parity and the three exceptional bit parities have to be prescribed. In the three-group state $\mathcal Z$ has dimension three in these coordinates.

## 3. A lattice calculation with three free elements

Let $d$ denote degree and $x_1,x_2,x_3$ the exceptional counts for $Y$. After fixing $GY=\mathbf1_I$ the base-size equation has the form $\sum_jx_j=Rd+c$ with integers $R,c$. All other counts are integer affine functions of $d$. Every rank or coordinate bound on $Y$ or $W-Y$ is either a restriction on $d$ alone or a lower or upper bound on one $x_j$ by an integer affine function of $d$. Indeed a sum on two of the three elements is their prescribed total minus the third. We use the matroid base inequalities on both sides, including the coordinate boxes. These describe the cone exactly. Membership in the original face is automatic by adding back the remaining terms.

**Lemma 3.** Suppose a region of this form contains a full-dimensional integral parallelepiped with three independent generators, and misses a prescribed parity class consistent with the sum equation. Orient the generators toward nondecreasing degree. Their degree increments must be $1,1,0$ up to order, and the prescribed degree parity must be that of the two ends of the degree interval of the parallelepiped.

**Proof.** At fixed integral degree the slice is a box with integer endpoints cut by one sum. A two-dimensional slice realizes every consistent parity unless it is a translate of the unit triangle or its negative. Indeed translate by the lower bounds to get $0\le z_j\le u_j$, $\sum z_j=s$, with each $u_j\ge1$. Rounding each endpoint inward to the requested parity loses at most three units on each side in total. If $s$ and $\sum u_j-s$ are at least two, parity makes both rounded bounds compatible with the total. The rounded intervals realize every intervening sum of the right parity by steps of two. At distance one from either end the slice is the asserted triangle.

Let $L$ be the sum of the three nonnegative degree increments. Whenever an integer $d_0$ of the requested parity lies strictly between the extreme degrees, its slice is two-dimensional. In the missing case negate all three coordinates if necessary and subtract the three lower bounds active at $d_0$, extending each as its defining integer affine function of degree. The transformed coordinates $z_j$ are nonnegative throughout the region and satisfy
$$
\sum z_j=1+a(d-d_0),\qquad a\in\mathbb Z .
$$
If $a=0$, the three-dimensional parallelepiped projects to a two-dimensional set inside the unit triangle. This is impossible. The projected corners are integral, so a two-dimensional image would contain all three triangle vertices and equal the triangle, violating central symmetry. Otherwise nonnegativity at the two ends forces $|a|=1$ and the nearer end in the decreasing direction is one degree away. Reverse the degree axis if needed and measure degree from that end. Now $\sum z_j=d$ in the new coordinates. These changes and their inverses preserve the integer lattice and transform the specified parity accordingly.

The corner of minimum degree has $z=0$. Each generator therefore gives a nonnegative integral column in these three coordinates. They are independent since degree is their sum, so each degree increment is positive. The specified degree is odd in these coordinates. At degree one the only missing consistent class has all three entries odd. For $L\ge5$ there is an interior degree of the prescribed parity at distance at least two from both ends, already impossible. Thus $L=3$ or $4$. For $L=3$ the columns are the three unit vectors. For $L=4$ two are distinct unit vectors and the third has sum two and positive remaining coordinate. In either case the parallelepiped contains $(1,1,1)$, by using enough of the third column to give one on the remaining coordinate and filling the other two with the units. This is precisely the missing parity at the unit triangle of degree one, a contradiction.

There is consequently no interior degree of the required parity. Full dimension gives $L>0$. At $L=1$ either endpoint has two independent degree-zero generators. At $L=2$ with increments $2,0,0$ the same holds. The desired endpoint slice contains an integral parallelogram and cannot be a unit triangle by the same symmetry argument applied to that parallelogram. The only remaining case is $1,1,0$ with endpoint parity. $\square$

## 4. Opposite changes in degree

Apply Lemmas 2 and 3. In **every** optimal state with three groups in a failure, two differences have degree of absolute value one and the other has degree zero. The same outside list is retained during the following parity operations.

First, the degree-zero difference may be assumed nonzero modulo two. If even, replace just this group by the parity step. It cannot split since that would give more than three independent differences in $K$. Its difference is negated and halved. Repeat until odd in some coordinate.

A parity relation exists by reducing a primitive integral dependence. By the degree coordinate and the nonzero reduction of the third difference, it now has to select both degree-changing groups, with or without the third. If the two signs agree, the sum on the selected rows after replacement has odd degree. With three resulting groups the sum of **all** differences would have odd degree, contrary to Lemma 3 since the unselected contribution has degree zero. With two resulting groups and the third group left untouched, the untouched difference is nonzero modulo two of degree zero and the other has odd degree, precluding a parity relation. If all three were selected and only two result, the previous step is minus the sum of both new differences. The following argument handles this last possibility.

At a two-group state in a failure, the current difference plane intersects $U$ nontrivially. Its image modulo $U$ has dimension at most one. The preceding and following steps both lie in this plane. The midpoint argument of §1 on the translate of this plane forces the three successive double sums to be collinear. Thus the next selection must use exactly the preceding rows. Their current difference sum has odd degree, making that impossible. A single group with odd degree cannot have a parity relation either. This rules out equal signs.

We are left with degrees $+1,-1,0$. Combine the first two groups into one collection and take the third as a second collection. In each collection the original double sum and singleton sum have the same degree, say $d_1,d_2$. Write $I_1,I_2$ for the respective row sets.

For $j=1,2$ let $P_j$ consist of the three exceptional coordinates of a partition on $I_j$ of degree $d_j$, allowing real cone points. Each $P_j$ is a box with integer bounds and a fixed integer sum by §3. Choose a vertex of the system
$$
u\in 3P_1,\qquad v\in 3P_2,\qquad u+v=W_{\rm exc},
$$
where $W_{\rm exc}$ is the exceptional part of $W$. The original allocation proves feasibility. Eliminating $v$ gives another integer box with one sum, so both $u,v$ are integral. The other coordinates and degrees of these two contributions add to those of $W$ by construction.

Neither $u/3$ nor $v/3$ can be integral. Otherwise that partition decomposes by IDP and three copies fit, contradicting the triple prohibition. On each side at least two coordinates are nonintegral after division by three, by the sum equation. They lie strictly between their bounds. If the two sides shared two such coordinates, an opposite small exchange between those coordinates on the two sides would contradict extremality. Hence there are exactly two fractional coordinates on each side and the two pairs are different.

Each of $u/3,v/3$ now lies one third or two thirds along an elementary unit exchange between **integral** partitions. Round the two fractional entries in opposite ways, leaving the other entries fixed. Use the nearer endpoint twice and the farther once. Decompose each endpoint by IDP. This gives a genuine nonnegative integral realization of $W$. All closed rows remain covered by doubles and no new triple can occur. The resulting decomposition is optimal. Within each collection the difference of the singleton and double sums is a unit exchange, and these two exchanges are independent modulo two since the coordinate pairs differ.

Each collection gives at least one closed group and there are at most three in total. With two groups the two exchanges already preclude a parity relation. With three groups, Lemma 3 gives one degree-zero difference and two of odd degree. The latter must lie in the same collection since each collection's total difference has degree zero. A parity relation selects both or neither, so it would give a nonempty binary relation on the two unit exchanges. This is impossible. The contradiction proves Theorem 1. $\square$

## 5. One base avoiding all chosen bits

**Theorem 4.** The conclusion of Theorem 1 still holds if each optimal decomposition uses at most one distinct column with $Gz=0$. The column may vary between decompositions. In particular this holds if at most one such base lies in the target face, or if no two distinct such bases can co-occur at this demand. For IDP pairs co-occurrence of $z_1,z_2$ is equivalent to $b-z_1-z_2\in C$.

Assume there is at least one such column in the face, as otherwise Theorem 1 applies. In each state write $z$ for the column of this kind used, choosing any one in the face if none occurs.

Assume failure and optimize as before. Keep $z$ separate from the outside columns $O$, with multiplicity $r\ge0$. Every nonzero row of $G$ is accounted for on the other columns. All the coverage and marking arguments apply to them, including the exclusion of $O$ from every parity relation. A parity relation must use some closed group as $z$ alone has odd degree.

The $e_i$ together with $z$ are independent even if $r=0$. Otherwise a nonzero combination of the $e_i$ is zero or a positive multiple of $z$, after a possible sign change. Subtract this combination by adjusting the two weights in each group oppositely, adding the resulting nonnegative amount of $z$. Continue to the first zero on a group, forcing a triple. Thus there are at most two groups.

Now use
$$
W=\sum_i(2A_i+B_i)+rz,\qquad
X=\sum_i A_i+\lfloor r/2\rfloor z,\qquad
H=\operatorname{span}\big(\{e_i\}\cup\{z:r>0\}\big).
$$
First consider a step in which the choice of $z$ can stay fixed. A parity step on a nonempty selection $J$ uses $\epsilon=0$ or $1$ copies of $z$, necessarily $\epsilon\le r$. Write the decomposition of the half-sum as an active partition $D$ and $a$ copies of $z$. Its new multiplicity is $r'=r-\epsilon+2a$. As before, selected active doubles become singletons. The outside list, $I$ and $W$ stay fixed. For $v=X'-X$ the two descriptions are
$$
\begin{aligned}
v&=\tfrac12\sum_{i\in J}e_i+
  \left(\tfrac{\epsilon}{2}+\lfloor(r-\epsilon)/2\rfloor-\lfloor r/2\rfloor\right)z,\\
v&=-\sum_{i\in J'}e'_i+
  \left(\lfloor r'/2\rfloor-\lfloor r/2\rfloor\right)z ,
\end{aligned}
$$
where $J'$ indexes the new groups on the chosen rows. These follow from $2D+2az=\sum_{i\in J}(A_i+B_i)+\epsilon z$ and $\sum_{i\in J'}B'_i=\sum_{i\in J}A_i$. In particular $v$ belongs to both the old and new $H$. If $r'=0$ then $r\le1$ and the second correction vanishes. If the column changes, the same computation uses the old $z$ for the first formula and the new one for the second. Indeed a disappearing column has $r=\epsilon=1$, so its old floor is zero. The inserted $a$ copies are now of the new column, and their contribution to $X'$ cancels in the first formula. If one endpoint has no such column, its correction is zero. Thus both descriptions still hold with the choice local to each endpoint. Each step is nonzero modulo the corresponding line at each endpoint.

Whenever $\dim H\le2$, dependence forces $H\cap U\ne0$ by separate independence, so $\dim\pi H\le1$. The points $X$ still belong to $\mathcal M$ of §1 with the new $W$. Its midpoint argument remains valid, since $z$ touches no row. Thus consecutive steps meeting at this state are parallel. By the two displayed identities and independence modulo $z$, the next step reselects exactly the same rows and is $-1/2$ times the preceding step modulo $z$, hence also before projection by parallelism. This cannot continue forever. We reach $\dim H=3$, and will return to dimension three after any departure if failure persists.

There must then be two groups and $r\ge1$. Since the three directions in $H$ are independent, a dependence still gives an outside subset $T$ as in §1. Lemma 2 applies with the new $W$. The region for $Y$ contains the parallelepiped based at $A_1+A_2$ with generators $e_1,e_2,rz$. Lemma 3 forces $r=1$, one degree change $\pm1$ and one zero. In particular
$$
\deg W-3\deg X=1+\deg(e_1+e_2)\in\{0,2\}.
$$
For fixed $W$ the residue modulo three determines which alternative occurs, so **all dimension-three states have the same degree of $X$**.

If the degree change is $-1$, put the single copy of $z$ with the singleton partition of the degree-changing group. This gives two collections of equal double and singleton degrees within each, both with nonempty active rows. Apply the box allocation of §4. The prohibition on three copies of an integral partition still holds since it would contain at least one active column. After allocation we have two independent unit exchanges modulo two, each of degree zero. Each exchange includes any zero-column contributions of its collection. Each collection has at least one active group, hence exactly one since there are at most two. If no $z$ occurs the two exchanges already preclude a parity relation. Otherwise the dimension-three conclusion gives exactly one copy, necessarily in a singleton partition. Modulo two the active differences are therefore the two exchanges with $z$ added to one of them. These together with $z$ are independent by degree and the independence of the exchanges. Again there is no parity relation.

Suppose the degree change is $+1$. While the degree-zero difference is even, select that group alone, leaving the other and $z$ intact. There cannot be a split, and $r'=1$ by the dimension-three conclusion. Thus this halves and negates the difference until nonzero modulo two. A parity relation must now use the degree-changing group and $z$ together. Its step has degree one by the first displayed formula for $v$. The next state cannot have dimension three. Until the first return to dimension three the steps therefore form a geometric progression of ratio $-1/2$. Their total degree is nonzero, contradicting equality of degrees at the two visits. This proves Theorem 4. $\square$

## 6. Scope and controls

For fewer than three exceptional coordinates, [Theorem 68](descent_REPORT.md) already needs no assumption on zero vertices. At three, a counterexample would require two distinct common bases agreeing with all the prescribed majority choices in the same optimal decomposition. There are at most three such bases by the fixed base size. The extra columns can destroy independence of the active differences modulo their span. The geometric progression in §5 relies on that independence.

The main conversion here is to choose a whole partition of the low-count rows and leave the remaining incidence vector even. Signed directions alone do not ensure (1). In higher dimensions the sum on a subset of the free coordinates need not be a bound on one coordinate, so both the triangle argument and the allocation require further work.

The opposite-pair example on $M(K_4)$ fails IDP and does not have the strong ordering needed in the paired proof. C10P has IDP but lacks the two rank systems used in §3. Its primitive facet violates the [matroid chart condition](alln_REPORT.md). The [replay](../code/reserve/README.md) includes both controls. The new proofs do not use an algorithm for finding triangulations or bounds for simplicial cones. The [literature notes](../../LITERATURE.md) describe the method search.
