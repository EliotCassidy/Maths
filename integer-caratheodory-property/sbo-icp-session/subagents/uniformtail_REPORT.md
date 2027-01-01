# Three exceptional elements: reduction to counts of three

**PROVED, Theorem 1.** Let $Q$ be an intersection of two matroid base polytopes and assume $Q$ has IDP. This includes all pairs of strongly base orderable matroids. Fix three exceptional elements. For each other element choose a bit whose prescribed count at the integral demand $b=(k,w)$ is at most three. Call a common base taking none of the chosen bits a **zero base**. If no integral decomposition of $b$ uses at least three zero-base copies, counting repetitions, then $b$ has a nonnegative integral decomposition with affinely independent support. This permits two distinct zero bases to occur together.

**PROVED, Theorem 2.** For the same class, the full assertion with three exceptions reduces to the following demands. Every chosen count is zero or three. No decomposition uses three copies of any base taking a chosen bit. Some decomposition uses two distinct zero bases. The **maximum total number of zero-base copies** over all decompositions is exactly three. After simultaneous complementation if needed so that a zero base takes one exceptional element, the exceptional counts modulo three are as follows up to relabeling.

| Zero bases in the minimal face | Residues of the exceptional counts |
|---|---|
| Two, missing the third choice | $(0,2,2)$ or $(1,2,1)$, allowing interchange of the first two positions |
| Three | $(1,1,2)$ up to permutation |

In particular the reduced degree is **one modulo three**. The reduction can decrease degree. These restrictions apply to the reduced demand, not necessarily to the input.

**PROVED, §2.** In a failure with multiple zero bases the columns outside the closed groups and the zero bases are independent even modulo two after projection to the chosen counts. This makes it possible to put those columns back after solving a smaller demand.

**EXACT.** [Replay](../code/uniformtail/README.md) · [Results](../code/uniformtail/results.txt). The proofs are independent of computation.

**UPDATE.** The [three-exception theorem](threefree_REPORT.md) closes the reduced demands. **OPEN.** Four or more exceptions in general and the SBO conjecture. The conclusion concerns rational affine independence.

## 1. Setup and the two types of motion

We give details using the [reserved-layer proof](reserve_REPORT.md), especially its §§1–3. Write $C$ for the cone on $Q$, $v=(1,\chi^B)$ for a column and $G$ for the rows recording the chosen bits. IDP decomposes any integral cone point into columns. Every constituent of $b$ belongs to the cone over its minimal face. Call a column active if $Gv\ne0$.

Assume failure. By Theorem 4 of the reserved-layer proof at least two zero bases are in the face. They agree on all nonexceptional coordinates. By simultaneous complementation if necessary we may assume that a zero base takes one of the three exceptional elements. Complementing is an integral linear isomorphism in homogeneous coordinates and takes bases to dual bases. Write $z_1,z_2,z_3$ for the three formal columns with these choices. At least two are available. When one is unavailable its actual multiplicity is always zero. The kernel of $G$ subject to the base-size equation has these three columns as a lattice basis, since the exceptional coordinates give their coefficients and degree is their sum.

As in the previous proof, maximize first the number of chosen rows covered by triples on active columns and then the number covered by multiplicity at least two. Call a decomposition attaining these maxima optimal. A real feasible representation retaining all old active triples cannot create a new active triple on another row, since reserving the triples leaves an integral cone point.

Use the graph of rows meeting just a double and a singleton. Mark active columns touched by any other kind of row. Its unmarked components, meaning components without a mark, are the closed groups. Write $A_i,B_i$ for the sums of doubles once each and singletons in group $i$. They are partitions of its rows, with value one on these and zero on all other chosen rows. Write
$$
e_i=B_i-A_i,\quad r=(r_j)_{j=1}^3,\quad Zr=\sum_j r_j z_j,
\quad W=\sum_i(2A_i+B_i)+Zr,\quad X=\sum_i A_i+Z\lfloor r/2\rfloor ,
$$
where $r_j$ are the zero-base multiplicities. Denote the union of closed rows by $I$, the remaining **active** support by $O$, and its span by $U$. Put
$$
H=\operatorname{span}(\{e_i\}_i\cup\{z_j:r_j>0\}).
$$

We record the needed facts.

1. A parity relation on distinct columns selects whole groups and possibly zero bases, never a member of $O$. Indeed replace the selected sum by twice a decomposition of its integral half. Every touched row has selected sum two, is now covered by a double, and was already so covered by optimality. Its budget forces both a double and a singleton in the selection and no other positive column. Thus $O$ is independent modulo two. In any rational dependence the coefficients on a closed edge are opposite. A failure always has a parity relation, by reducing a primitive integral dependence, and the zero columns alone admit none.
2. The $e_i$ are independent and their span contains no nonzero nonnegative combination of available $z_j$. Otherwise change the weights on opposite sides of each group oppositely, adding zero columns when necessary. At the first zero on one side the other reaches three. Thus there are at most two groups and each $e_i$ list stays independent upon adjoining any **one** available zero column.
3. For a parity step selecting groups $J$ and zero columns with indicator vector $\epsilon\le r$, decompose the half-sum into an active partition and $Za$ with $a\ge0$ integral. The old selected doubles become singletons. The new active doubles cannot meet those singletons as identical columns, by the triple prohibition. The same rows again form closed groups $J'$, potentially regrouped. The outside list, $I$ and $W$ stay fixed. With $r'=r-\epsilon+2a$ the step $v=X'-X$ satisfies
$$
\begin{aligned}
v&=\tfrac12\sum_{i\in J}e_i+
 Z\big(\epsilon/2+\lfloor(r-\epsilon)/2\rfloor-\lfloor r/2\rfloor\big),\\
v&=-\sum_{i\in J'}e'_i+
 Z\big(\lfloor r'/2\rfloor-\lfloor r/2\rfloor\big).
\end{aligned}
$$
In particular the step lies in both successive spaces $H$, since $r'_j=0$ implies $r_j\le1$. These identities follow by adding the selected columns before and after the replacement. No active group can disappear without at least one group on its rows.

## 2. The outside columns survive projection

**Lemma.** In a failure $GO$ has independent columns modulo two at every optimum.

Suppose otherwise. Fix a nonempty subset of $O$ with sum $T$ and even $GT$. The assumption persists under the parity steps above. It also persists when we reallocate $W$ so that every row in $I$ is still covered by a double, with all outside columns untouched. Such an allocation is optimal and a new active triple is impossible.

Consider the region
$$
P=\{Y\in C: W-Y\in C,\ GY=\mathbf1_I\}.
$$
By [Lemma 2](reserve_REPORT.md#2-the-reserved-layer) it misses the parity $W+T$. Indeed a point of that parity would let us insert $Y$ once and $(W+T-Y)/2$ twice in place of $W+T$, forcing the selected outside columns into closed groups. Any zero bases in the new decompositions do not affect the coverage argument. In the coordinates of degree and the three exceptional counts this region has the form of [Lemma 3](reserve_REPORT.md#3-a-lattice-calculation-with-three-free-elements), with three individual intervals having integer affine bounds in the degree and a prescribed sum. It contains the zonotope
$$
\sum_i A_i+\sum_i [0,1]e_i+\sum_{j:r_j>0}[0,r_j]z_j .
$$

### Full dimension

If $\dim H=3$, every independent triple of the displayed generators (using $r_j z_j$) has absolute degree increments $1,1,0$ by Lemma 3. The whole zonotope has degree width exactly two. To see the extra assertion, orient all generators upwards. At width at least three, an interior integer degree of the missing parity exists, and the slice is two-dimensional. As in Lemma 3 it must be a translated signed unit triangle. Negate if necessary and subtract the three supporting integer affine lower bounds. The transformed coordinates are nonnegative on $P$ with sum $1+a(d-d_0)$, where $d_0$ is the chosen degree. If $a=0$, the zonotope projects onto a two-dimensional centrally symmetric lattice polygon inside a unit triangle, impossible. Otherwise at the nearer extreme the sum must be zero by integrality. The entire extreme slice of the zonotope is then a point, impossible since one generator has degree zero.

We will also use that if $P$ contains such a full-dimensional zonotope, the degrees of **all** its integral points have width at most four. Otherwise choose a degree of the missing parity at distance at least two from both ends of a span of at least five. Its slice is two-dimensional by convexity and full dimension. The same triangle argument forces $a=0$ by nonnegativity at the two ends and gives the same contradiction.

With two groups, both differences and any one used zero generator are independent by fact 2. Thus their absolute degree increments must be zero and one for the groups and one for that generator. This exhausts the width. With one group at least two used zero types are necessary, again exhausting the width. Consequently the only full-dimensional possibilities are

* two groups of degree changes $0,\pm1$ and one zero copy,
* one group of degree change zero and two distinct zero copies.

In the second case the two zero columns and the difference are independent. In both cases $\deg W-3\deg X$ equals zero or two. In particular every full-dimensional visit has the same degree of $X$, determined by $\deg W$ modulo three.

If the value is zero, use the [two-collection allocation of §4](reserve_REPORT.md#4-opposite-changes-in-degree). In detail, add the zero copy to the singleton side of the group of degree change $-1$. There are now two collections with equal double and singleton degrees within each. In each collection the feasible exceptional counts for a partition at that degree form an integer box with fixed sum. Allocate the exceptional total of $W$ between three times the two boxes at a vertex. Eliminating one box gives an integral vertex. Neither share divided by three is integral, or we could triple a partition containing an active vertex. Thus each has at least two fractional entries after division, and the two sets of fractional entries cannot share two positions by extremality. Rounding each share divided by three on its fractional pair gives two integral partitions, the nearer used twice and the farther once. Their differences are distinct unit exchanges independent modulo two. Both collections still have active rows so each yields one group. If no zero is used, these differences exclude a parity relation. If a zero is used then $H$ again has dimension three by fact 2, so there is only one zero copy. It belongs to a singleton partition. Adding that column to the two exchanges preserves binary independence by degree, and undoing its addition on one singleton side preserves it as well. This contradicts failure.

If the value is two, first halve the degree-zero difference whenever it is even by selecting just that group. All zero copies remain. With two groups there can be no split and no additional zero copies by the full-dimension classification. With one group the two distinct zero copies stay, so a split would give dimension three with two groups and two zero copies. If a third type is introduced, the zero columns already span dimension three. Otherwise the new difference stays independent of the two zero columns since modulo their span it is minus half the old one. Again no extra zero copy is possible. Thus the difference simply halves up to sign until it is nonzero modulo two.

Now a parity selection in the two-group case must take the degree-one group and the zero copy, possibly also the other group. In the one-group case it must take the group and both zero copies. In either case the step has degree one. The next state cannot have full dimension. If its list of differences and used zero types is independent, its span meets $U$ nontrivially by failure, since $O$ is independent. Modulo $U$ this span has dimension at most one. The [midpoint argument in §1](reserve_REPORT.md#1-the-reduction-to-three-independent-signed-directions) makes the incoming and next steps parallel. Here the midpoint test applies to $X$ in $\{x\in C:W-2x\in C,\ Gx=\mathbf1_I\}$ exactly as before, since a difference congruent to a nonempty outside sum would allow doubling the integral half-sum and force a closed outside group. The two formulas for the steps, reduced modulo the currently used zero columns, force the next selection to use the very same rows and the step to be $-1/2$ times the preceding step. Its degree could not be integral.

The only dependent list of dimension at most two has one group and two distinct zero types with difference in their span. All incoming zero copies were consumed by the step, so the two new multiplicities are even with sum $2m\ge4$. At this visit $\deg W-3\deg X=-1$, hence the single difference has degree $m-1$. The zonotope now has degree width $2m+(m-1)\ge5$ inside the same $P$. This contradicts the preceding width bound. This excludes every full-dimensional visit.

### Lower dimension and a descent for whole selections

Take parity steps indefinitely. At a state with two groups no zero column can occur, as it would give full dimension. The difference list is independent. As above, the incoming step and next step are parallel and the latter is minus half the former. A step selecting a proper nonempty subset could only select one of two groups. It would leave two groups, because the other group stays and a split into three is forbidden. Thus the same selection would have to repeat and the nonzero integral step would halve forever. All steps therefore select all groups. Choose a cycle of such steps by finiteness of the decompositions. Some state on the cycle has just one group, since otherwise the same halving argument applies.

For a full selection write $u$ for the three coordinates of $\sum_i e_i$ in the basis $z_1,z_2,z_3$. Coordinate by coordinate the update is
$$
u'=-(u+\epsilon)/2+a,\qquad r'=r-\epsilon+2a.
$$
Here we use scalar notation on each coordinate, $\epsilon$ is $u$ modulo two in $\{0,1\}$, and $r\ge\epsilon$. For a type unavailable in the face both $r$ and $a$ are zero, hence $u=0$ throughout a cycle. For a type available put
$$
P_+=\max(0,2u-r),\qquad P_-=\max(0,-u-r).
$$
Then $P'_+=P_-$ and
$$
P'_-=\max(0,(u+3\epsilon)/2-r-3a)\le P_+ .
$$
For $u\le0$ the expression gives zero by $r\ge\epsilon$. For $u>0$ use $\epsilon\le u$, with strict inequality for $u>1$. On a cycle equality holds in the displayed bound. Hence $2u-r>0$ requires $u=r=1$.

At the one-group state we have $W=2A+B+Zr$ and $B-A=Zu$. Some coordinate satisfies $2u-r>0$ since otherwise $3B$ fits with the remaining zero columns. Also $r-u\ge0$ everywhere by the equality test. Replace the state by
$$
A+2B+Z(r-u).
$$
This remains optimal and the group stays connected. At the coordinate where $u=r=1$ the corresponding zero column is gone, while the reversed difference has an odd coordinate there. No parity relation can use the group. No relation can use $O$ or consist of zero columns alone. This contradicts failure and finishes the lemma. $\square$

## 3. Removing the outside columns

Assume a failure and choose an optimum. By the lemma $GO$ is independent. Every constituent of $W$ vanishes on rows outside $I$, while every member of $O$ vanishes on $I$. If $W$ has independent support in some decomposition, adjoining the original outside multiplicities preserves independence. Indeed apply $G$ on the rows outside $I$ to any relation. This first kills the outside coefficients. Thus $W$ fails too.

At $W$ all chosen counts are zero or three. No decomposition of $W$ uses an active triple, by the first optimum at $b$. There is a decomposition covering every positive row by a double, inherited from the closed groups. Hence **every** optimal decomposition of $W$ has only closed groups and zero bases. In each such decomposition at least two distinct zero bases must occur, since the differences with at most one zero column are independent. In particular at least two types lie in the minimal face of $W$.

**At least three zero copies are possible.** Suppose instead the maximum were two. Fix an optimal decomposition of $W$ and call the zero copies $p,q$. They are distinct. Every parity step must leave them both untouched. Indeed consuming one or both leaves at most one, and any inserted zero columns come in pairs. Having exactly two distinct copies again is impossible after such a change. Nor can a step add any zero copies. As the active differences are independent upon adjoining either zero, there are at most two groups. A dependence now requires the difference span to meet $\operatorname{span}(p,q)$ nontrivially.

For clarity, the midpoint argument still works with $p,q$ taking the role of the outside list. Put $W_0=W-p-q$. No decomposition of $W_0$ contains a zero base. For any two integral points $x,y$ of
$$
\{x\in C: W_0-2x\in C,\ Gx=\mathbf1_I\}
$$
a difference congruent to a nonempty subsum $T$ of $p,q$ would give the decomposition
$$
(W_0-x-y)+2\big((x+y+T)/2\big)+(p+q-T)
$$
of $W$, decomposing each parenthesized cone point separately. The first term cannot use a zero base as it is part of $W_0$. The doubled term can add zero bases only in pairs. This optimum would again lack exactly two distinct zero copies. Thus the midpoint test applies. At every state the projected difference span has dimension at most one, so consecutive steps are parallel and halve up to sign as in §2. This is impossible. The lower bound follows. Since every decomposition of $W$ extends to one of $b$, this proves Theorem 1. $\square$

## 4. Rounding the exceptional counts

Write $b$ now for the reduced failure $W$, and $w_j$ for its three exceptional counts. The following facts will be used for rounding.

* Every integral nonnegative slack $g$ on the cone varying nontrivially on the three-dimensional space spanned by the $z_j$ has $g(b)\ge4$. Indeed the kernel of $G$ on the span of the minimal face must have dimension three by [Theorem 68](descent_REPORT.md), or affine ICP already holds. Thus it equals that whole space. Adding a slack with $g(b)\le3$ nonzero there would reduce the dimension to at most two and again give ICP. This invokes only the hand proof of Theorem 68.
* For every defining rank slack $g(d,x)=d\,r(S)-x(S)$ of either matroid, for either coordinate bound, and for degree, the charges $c_i=g(z_i)$ are integers differing by at most one. They are nonnegative on available zero columns. The base-size equality holds identically on the three columns. Thus checking these slacks suffices for cone membership.
* If $s$ zero copies occur in a decomposition and $a$ is the least charge on available types, then $g(b)\ge sa$. Also $g(b)\equiv c\cdot D\pmod3$ whenever $D_j\equiv w_j\pmod3$. Indeed $b-ZD$ has every coordinate divisible by three, by the chosen counts and the base-size equation.

Hereafter $s$ denotes the maximum number of zero copies. We know $s\ge3$. When just two types $p,q$ are available, $a>0$ and $c_p\ne c_q$, we even have
$$
g(b)\ge sa+1 .
$$
Indeed equality at $sa$ forces all $s$ copies in a maximizing decomposition to be of the cheaper type. Removing them leaves a demand on $g=0$, so no zero base is in its minimal face. Theorem 1 of the [reserved-layer proof](reserve_REPORT.md) gives independent support there, and the removed column is independent of it by $g$.

### A forced zero in a rounded partition

Choose an integral $D$ congruent to the exceptional counts modulo three. If for every defining slack
$$
-2\le c\cdot D\le g(b)+2 ,
$$
then
$$
A=(b-ZD)/3,\qquad B=A+ZD
$$
are integral cone points partitioning $I$. Indeed congruence gives $g(A)\ge0$, and $3g(B)=g(b)+2c\cdot D\ge0$ by the slack bound of four for nonzero charges. Decompose $A,B$ by IDP. The representation $2A+B$ is optimal, since every row in $I$ has a double and no active triple is possible.

**Forcing rule.** Suppose every defining charge with $c\cdot D<0$ is supported on just one specified position $t$, meaning $c_p=c_q=0$ on the other two. Then every decomposition of $B$ must contain $z_t$. This is impossible when that type is unavailable.

Indeed for each active column $v$ of $A$ some defining slack satisfies $g(b)<3g(v)$, or IDP would allow three copies. Since $g(A)\ge g(v)$, necessarily $c\cdot D<0$, and $g(A)=g(v)$ by integrality and the lower bound of $-2$. In particular $D_t\ne0$, $c_t$ has opposite sign to $D_t$, and $g$ vanishes on all other columns of $A$. Thus $A$ cannot contain $z_t$.

Suppose $B$ also avoids $z_t$. For each closed group $i$ choose such a $v$ on its double side and its corresponding $g$. For each other group $l$, $g(e_l)=g(B_l)\ge0$. Since on the kernel of $G$ this slack is just $c_t$ times the $t$ coordinate, $D_t(e_l)_t\le0$. But $\sum_l D_t(e_l)_t=D_t^2>0$ since neither partition uses $z_t$. If there were two or more groups, applying the bound from another group to each would contradict this sum. With just one group its difference has nonzero $t$ coordinate and is independent of the two remaining zero columns. This gives affine independence, also impossible.

### Two zero types

Let $p,q$ be the available types and $t$ the missing one. Write $R=(R_p,R_q,R_t)$ for the residues in $\{0,1,2\}$ ordered with $R_p\le R_q$.

First suppose $R_t=0$. Take $D=R$ except that for $(2,2,0)$ take $(-1,2,0)$. For the nonnegative choices the dot product is at most $3a+2$ since only one available charge can exceed $a$. In the signed case it lies between $a-1$ and $a+2$. Thus we have an optimum $2A+B$ with $\sum_i(e_i)_t=0$.

At any such optimum both available zero types occur. Hence we can select **all** groups for a parity step, adding one copy of each zero type with odd coordinate in the sum of differences. The $t$ coordinate stays zero by the update of §2. Repeat to a cycle. The scalar descent in §2 now applies even with two groups. In detail let $A_*,B_*$ be the sums of all active doubles once each and all active singletons, so $B_*-A_*=Zu$. Some $2u_j-r_j>0$ since otherwise we can triple $B_*$. The cycle test forces $u_j=r_j=1$ there and $r-u\ge0$ everywhere. Switching to $A_*+2B_*+Z(r-u)$ preserves optimality and removes a zero type. This contradicts §3.

For $R_t\ne0$ the table gives the required $D$ and the threshold $s_0$ for the forcing rule. The last column bounds $c\cdot D$ from above, with $h=1$ if $c_p\ne c_q$ and $0$ otherwise.

| $R$ | $D$ | $s_0$ | Upper bound |
|---|---|---|---|
| $(0,0,1),(0,0,2),(0,1,1),(1,1,1)$ | $R$ | 3 | $3a+2$ |
| $(0,1,2),(0,2,1)$ | $R$ | 3 | $3a+2+h$ |
| $(1,1,2),(1,2,2),(2,2,2)$ | $(R_p,R_q,-1)$ | 3 | $3a+2$ |
| $(2,2,1)$ | $(2,2,-2)$ | 3 | $2a+2$ |
| $(0,2,2)$ | $(3,2,-1)$ | 4 | $4a+2+h$ |
| $(1,2,1)$ | $R$ | 4 | $4a+2+h$ |

For the bounds, unequal available charges are $a,a+1$ and $c_t$ is one of these. Equal charges give $c_t$ between $a-1$ and $a+1$. Substitution gives the table. For a positive last entry a negative dot product requires $c_t=-1$, hence both available charges vanish. For a negative last entry both other coefficients are at least its absolute value, and $c_t\le c_p+c_q$ unless both vanish. In all cases a negative dot product is at least $-2$. When $s\ge s_0$ the upper bound is at most $g(b)+2$ by the strengthened bound for unequal charges if $a>0$, and by the bound of four for nonzero charges if $a=0$. The forcing rule contradicts the missing type. Thus only the last two rows with $s=3$ remain.

### Three zero types

Let $R$ be the three nonnegative residues. We cannot have $(b-ZR)/3$ feasible, or we could triple its decomposition. Consequently some defining charge satisfies
$$
sa\le g(b)\le c\cdot R-3 . \tag{1}
$$
It has $a\ge1$ since for $a=0$ the dot product is at most four. The residue sum must be at least four. Otherwise $c\cdot R\le3a+2$ if the sum on positions above the minimum is at most two. The only other possibility has residue pattern $(2,1,0)$ with both positive positions above the minimum. Then (1) forces $s=3$, $g(b)=3a$, and all three zero copies in a maximizing decomposition of the unique cheapest type. Removing these copies and adjoining that type back gives independence by the same face argument as above.

**Two residues equal to two.** Name the positions $t,p,q$ with residues $2,2,j$ for $0\le j\le2$. Consider both partitions
$$
A_t=(b-ZR)/3+z_t,\qquad A_p=(b-ZR)/3+z_p .
$$
For $A_t$ the rounding vector has entries $(-1,2,j)$ in this order. The dot product is at least $-1$ and at most $(1+j)a+2+j$. For $j=0,1$ this is at most $g(b)+2$ by $s\ge3$ and the bound of four for nonzero charges. For $j=2$ choose $t,p$ to be the two least frequent types in one fixed maximum packing, possible because all residues are two. A violation would require $c_t=a$, $c_p=c_q=a+1$ and $g(b)\le3a+1$. But at least two copies in the packing have types other than $t$, giving $g(b)\ge sa+2$. The same bounds apply with $t,p$ interchanged.

Thus both partitions are feasible and
$$
b=2A_t+A_p+z_p+jz_q=2A_p+A_t+z_t+jz_q .
$$
Neither $A_i$ can use $z_i$, since that would make $(b-ZR)/3$ feasible. Nor can $A_t$ use $z_p$ and $A_p$ use $z_t$ together, since the average of the two remainders would give the same forbidden point.

For $j\ge1$, the only possible negative dot products for $(-1,2,j)$ have $c_p=c_q=0$. The forcing rule requires $z_t$ in $A_p$, and symmetrically $z_p$ in $A_t$, a contradiction.

For $j=0$, (1) gives $g(b)\le4a+1$. If either partition uses $z_q$, call it $A_t$ by symmetry. A blocking slack for each active column of $A_t$, as in the forcing rule, has $c_q=0$ because the slack vanishes on every other column of $A_t$. Negativity then forces $c_p=0$ and $c_t=1$. The same proof forces $A_p$ to use $z_t$. Hence $b$ has at least the four zero copies $2z_q+z_p+z_t$. But (1) would require
$$
2c_q+c_p+c_t\le 2c_p+2c_t-3 ,
$$
impossible since $c_p+c_t-2c_q\le2$. So neither partition uses $z_q$. Each of the two optima must use two types, forcing both cross occurrences and again a contradiction.

**Remaining pattern.** Write $R_t=2$, $R_p=R_q=1$ and set $A=(b-ZR)/3+z_t$. The rounding vector $(-1,1,1)$ has dot product between $a-1$ and $a+2$. Negativity forces the charge to be supported on $t$. Hence $A+z_p+z_q-z_t$ must contain $z_t$, so $A+z_p+z_q-2z_t$ is feasible. This implies feasibility of both $A+z_p-z_t$ and $A+z_q-z_t$. For instance twice the first has slack at least $g(A)+c_p-c_q\ge-1$ for every defining slack, so its even slack is nonnegative. By the same forcing rule each must contain $z_t$ since the other zero column can be added separately to complete $B$.

Now use a slack satisfying (1). We have $g(A)<c_t$ and
$$
g(A)+c_p\ge2c_t,\qquad g(A)+c_q\ge2c_t .
$$
Thus $c_t=a$, $c_p=c_q=a+1$, and $g(A)=a-1$. Consequently $g(b)=4a-1$, giving $s=3$. In fact $b$ admits three copies of $z_t$ by adding $A$, $A+z_p-2z_t$ and $A+z_q-2z_t$ and restoring those three copies.

All remaining residue sums equal four. Since $b-ZR$ is divisible by three, the reduced degree is one modulo three. This proves Theorem 2. $\square$

## 5. Scope and a test example

Theorem 1 can be checked directly on the original demand by testing whether any multiset of three zero bases can be subtracted while keeping all rank inequalities, by IDP. Theorem 2 gives necessary conditions for a failure **after** removing the outside columns. It does not assert that a demand satisfying the residue and multiplicity conditions fails, or that degree one modulo three is necessary before that removal.

**EXACT.** Take $H=\{0,\ldots,5\}$, $J=\{6,\ldots,11\}$ and exceptions $p,q,t=12,13,14$. Both matroids have rank seven. The first caps $H\cup\{t\}$ at six and the second caps $J\cup\{t\}$ at two. Each is a truncation of a partition matroid. To see the strong ordering directly, fix the shared elements of two bases. Match the rest within the capped set and within its complement as far as possible. All remaining pairs cross in one direction, so any subset switch keeps both counts between the original counts.

In degree thirteen take counts ten on $H$, three on $J$ and $(4,5,4)$ on the exceptions. Choose absence on $H$ and presence on $J$. The only zero bases are $H+p$ and $H+q$, writing $+$ for adjoining one element. The slack on $J\cup\{t\}$ is $26-18-4=4$, and each zero base spends two. Both occur together in the following independent decomposition, given by masks with bit $i$ for element $i$.

~~~text
4159 8255 4711 5291 4540 24755 10812 9325 24883 3103 16479 2622 16671
~~~

The [replay](../code/uniformtail/README.md) checks all common bases, the sum, homogeneous rank thirteen and all proper nonempty rank inequalities. The only sets attaining slack at most three are the six singletons in $H$ and the six complements of singletons in $J$, all with slack three. This illustrates simultaneous occurrence and the multiplicity test. It makes no claim about which decompositions attain the earlier two coverage maxima.

The opposite-pair example on $M(K_4)$ lacks IDP. C10P has IDP but lacks the two matroid rank systems needed for the slice argument and the charges, as witnessed by the [projected facet test](alln_REPORT.md). Neither control supplies a counterexample to these conclusions. The general SBO question remains open.
