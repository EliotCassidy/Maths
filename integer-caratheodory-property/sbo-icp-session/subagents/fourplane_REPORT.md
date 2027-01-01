# Four exceptional elements and the parity of pair sums

**PROVED, Theorem 1.** Let $Q$ be the intersection of two matroid base polytopes and suppose $Q$ has the integer decomposition property (IDP). This includes any pair of strongly base orderable matroids. Let $b=(k,w)$ be an integral demand, $k\ge1$, $w\in kQ$. Allow four exceptional elements $D$. On every other element choose a bit prescribed at most three times. Write $H$ for the nonexceptional elements on which the chosen bit is absence. For a set $S$ in either partner, put
$$
g_S(d,u)=d\,r(S)-u(S).
$$
Write $r$ without an argument for the common rank. On the space
$$
K_0=\{(d,u): u_e=d\ (e\in H),\quad u_e=0\ (e\notin H\cup D),\quad
u(D)=(r-|H|)d\}
$$
use **all** the restrictions of rank slacks with $g_S(b)\le3$. If their span

* has dimension at least two, or
* contains a nonzero multiple of degree, or
* contains $u_i-a d$ for some $i\in D$ and integer $a$,

then $w$ is a sum of $k$ common bases with affinely independent distinct members.

In particular, there are only two possibilities for a failure in any degree. All the above restrictions vanish, or the nonzero ones are proportional to a single equation
$$
u_i+u_j-a d=0,\qquad i,j\in D,\quad i\ne j,\quad a\in\mathbb Z .
$$
This classification is on the kernel of the chosen bits. The equations need not hold on the demand itself.

**PROVED, Lemma 2.** In a fixed-degree slice with four free coordinates, a full integral parallelepiped forces every compatible parity in the enclosing subset-sum intervals unless its center is integral. An integral center suffices for a simultaneous replacement. The lemma permits *all three* complementary pair splits.

**EXACT.** [Replay](../code/fourplane/README.md) · [Output](../code/fourplane/results.txt). The proof does not depend on these calculations.

**PROVED, [Corollary 3](#5-a-pair-equation-with-only-one-further-pair-split).** The pair case also follows when at most one further pair split is needed in a rank description and at most three bases annihilate all low rows.

**PROVED, [Lemma 4 and Theorem 5](#6-a-second-approach-via-coordinate-splits).** A relative form of the three-exception proof gives a parity criterion for coordinate splits, including splits without integral vertices. In particular a unique integral split on an exceptional element suffices in every dimension. The proof combines two relative independence tests by reducing the directions shared by the children to a quotient of dimension at most two.

**UPDATE.** The [pair-equation theorem](diamond_REPORT.md) settles the pair case when no common base in the minimal face annihilates the low rows, with any number of further splits. The [next step](onebase_REPORT.md) allows one such base at a time, and a [further step](twobase_REPORT.md) allows two unless three copies fit in one decomposition. A [third step](adjacent_REPORT.md) leaves only faces with two such bases that differ in both pairs. The [theorem for the whole pair case](square_REPORT.md) settles these too. **OPEN.** The case where all restrictions vanish, without additional hypotheses, hence the unrestricted four-exception problem and general Gijswijt–Regts Question 1.

## 1. Low slacks and the dimension test

Let $C$ be the cone on $Q$. Use the homogeneous columns $(1,\chi^B)$ and work over the minimal face of the demand. IDP gives decompositions of all integral points of $C$, since integral points of $Q$ are binary. For SBO pairs one can use the [paired proof](defect_REPORT.md#balancing-while-retaining-a-witness).

Use the list $G$ of chosen bit forms $u_e$ or $d-u_e$, and all the rank slacks above. A row is nonnegative and integral on integral cone points and has value at most three at $b$. The common kernel on the homogeneous span of the minimal face is
$$
K=K_0\cap\bigcap_{S:\ g_S(b)\le3}\ker g_S .
$$
Indeed the span is defined by the base-size equation and the tight rank equations, which are already included. Coordinate bounds follow from rank bounds and base size. We may include them as well. If the restriction rank is at least two then $\dim K\le2$, so [Theorem 68](descent_REPORT.md) applies.

Each restriction has the form
$$
(r(S)-|S\cap H|)d-u(S\cap D).
$$
Replacing $S\cap D$ by its complement in $D$ reverses the sign of the sum and changes the integer degree coefficient. Thus at restriction rank one there are just the degree, singleton and pair cases. At restriction rank one in the degree case, $K$ is exactly the space of changes supported on $D$ with sum zero and degree zero.

## 2. The four-coordinate rounding lemma

**Lemma 2.** In the affine plane $\sum_{i=1}^4 u_i=s$ with integral $s$, take a three-dimensional parallelepiped
$$
Z=z+\sum_{j=1}^3[0,1]v_j
$$
with integral base point and generators. Let $P$ impose the sum equation and any lower and upper bounds on subset sums, and suppose $Z\subseteq P$. If the center $c=z+\frac12\sum_j v_j$ is nonintegral, then for every $p\in\{0,1\}^4$ with $\sum p_i\equiv s\pmod2$ there is an integral $u\in P$ of parity $p$.

**Proof.** Write $l(S)=\sum_j|v_j(S)|$. For each nonempty proper subset this is a positive integer by full dimension. On that subset the range of $Z$ is exactly
$$
[c(S)-l(S)/2,c(S)+l(S)/2].
$$
The endpoints are integral. We need only find changes $\delta$ with zero sum and $c+\delta$ of the required parity, satisfying $2|\delta(S)|\le l(S)$ on the singletons and the three pairs up to complementation. A half-integral center entry on a subset gives odd width at least one, an integral one even width at least two. There are two or four nonintegral singleton entries.

**Four half-integers.** Start by moving each coordinate by $1/2$ in the unique direction giving the prescribed parity. The total change is even, so is zero or $\pm2$. In the latter case the signs agree. Some singleton has width at least three, since each nonzero sum-zero integral generator contributes at least two to the total of singleton widths. Change the rounding there by two in the opposite direction. Now every pair changes by at most one, as required.

**Two half-integers.** Label these $1,2$ and use the same nearest rounding on them. At each of $3,4$ use zero change if the parity is right, otherwise choose between $-1$ and $1$. If neither needs a change, the half steps cancel. If just one does, the half steps agree and we take the opposite unit step. In both cases each mixed pair changes by at most $1/2$.

Suppose both integral entries need a change. The two half steps cancel. With opposite unit changes one of the two mixed splits has absolute change $3/2$, the other $1/2$. Either split can be made the larger one. Hence only $l(13)=l(14)=1$ needs attention.

The two forms $u_1+u_3,u_1+u_4$ are independent on the sum-zero space. Each evaluates to $\pm1$ on just one generator and zero on the others, with different generators for the two forms. The remaining generator is $(m,m,-m,-m)$ with $m\ne0$. On each of the first two generators, $v(12)$ is odd, since $v(12)+v(13)+v(14)=2v_1$. Thus $l(12)\ge4$. At least one of $1,2$ has width at least three. Otherwise the remaining generator alone uses both widths, forcing the other two generators to vanish on $1,2$ and hence be dependent.

At a wide half-integer change the rounding by two against its initial sign. The new steps there and at the other half-integer now have magnitudes $3/2,1/2$ with the same sign. Give both integral entries the opposite unit change. Every mixed pair changes by only $1/2$ and pair $12$ by two. This completes the proof. $\square$

The integral-center alternative cannot simply be discarded. Take $z=(1,1,1,1)$ and generators $(0,0,1,-1),(1,-1,0,0),(1,1,-1,-1)$. All proper subset widths are two. Relative to the integral center, parity requiring four odd changes is impossible. The changes would have to be two $+1$ and two $-1$, violating a pair bound.

## 3. When the degree is fixed

Assume $\dim K=3$ and degree vanishes on $K$. No column vanishes on every row of $G$. Suppose affine ICP fails. We give the replacement details, since the argument must still work when a rank slack takes values larger than one on columns.

Maximize the number of rows covered by a triple, then the number covered by a double or triple. Coverage means that a positive column on the row has at least that multiplicity. A real feasible representation keeping the old triples cannot give weight at least three to a column touching an untripled row. Otherwise reserve the triples and use IDP on the integral remainder to improve the first maximum.

A parity relation is a nonempty selection of distinct support columns with even sum. There is one by reducing a primitive integral dependence. Replace the selected copies once each by twice a decomposition of their integral half. Every touched row has selected sum two and now has double coverage. By optimality it already had double coverage. The budget of three forces one selected double of row value one and one selected singleton of row value one, and no other positive column. In particular a single selected value two cannot occur. Join the ends of each such double-singleton row, and mark the columns meeting any other kind of row. The components without a mark are the closed groups. Parity relations use whole closed groups only. In particular the list $O$ outside the groups is independent modulo two.

Write $A_i,B_i$ for the sums of doubles once each and singletons in group $i$. They partition its rows, with value one on these and zero on the others. Let
$$
e_i=B_i-A_i,\quad X=\sum_i A_i,\quad W=\sum_i(2A_i+B_i),\quad S=W-3X=\sum_i e_i .
$$
The $e_i$ lie in $K$ and are independent. Any dependence would let us change the two weights $2,1$ oppositely in each group until one side reaches zero and the other reaches three. Thus there are at most three groups. Let $I$ be the union of their rows and $U=\operatorname{span}O$. In every support dependence the coefficients across each closed edge are opposite. Hence the span of the $e_i$ meets $U$ nontrivially. In a parity replacement the chosen doubles remain as singletons, and the new doubles cannot coincide with them by the triple prohibition. The same row set stays closed, possibly regrouped. The outside list, $I$ and $W$ stay fixed.

By [Theorem 71](line_REPORT.md#3-why-two-components-cannot-sustain-a-failure) a failure must reach a state with three groups. That theorem uses precisely these coverage properties. Its optional intermediate tie breaker on rows of budget two can also be used here, since every replacement preserves their previous double coverage.

### A missing parity forces a whole replacement

At any three-group visit the differences span $K$. Thus $U\cap K$ contains a primitive integral vector $j$. It reduces modulo two to a nonempty subsum $T$ of $O$. Indeed an odd full column minor of $O$ gives coefficients with odd common denominator by Cramer's rule, and $j$ is primitive. In particular $GT$ is even.

There is no integral point $Y$ satisfying
$$
Y,W-Y\in C,\qquad GY=\mathbf1_I,\qquad Y\equiv W+j\pmod2 .
$$
Otherwise remove $W$ and one copy of each term of $T$, insert $Y$ once and $(W+T-Y)/2$ twice, using IDP. The latter cone point is integral. The closed rows keep their double coverage. Outside rows touching $T$ have selected sum two and acquire double coverage. As above, each would already join a double to a singleton, with both ends selected. This puts the selected outside columns in closed groups, impossible. This is the [reserved layer argument](reserve_REPORT.md#2-the-reserved-layer).

Fix the degree and all coordinates outside $D$ of $Y$ at those of $X$. All changes supported on $D$ of sum zero are in $K$. The constraints on the four remaining coordinates are bounds on subset sums from the two cone tests. The required parity agrees off $D$ because $W-3X=S\in K$ and $j\in K$, and it respects the sum equation. The region contains the full parallelepiped $X+\sum_i[0,1]e_i$, by taking a mixture of the two partitions of each group. Lemma 2 forces its center to be integral. Thus $S$ is even and selecting **all** groups for replacement is possible. This sends $S$ to $-S/2$.

### Why regrouping cannot break the descent

Continue with whole replacements. At three groups the argument repeats. At one group any parity relation already selects the whole group. At two groups, the [midpoint argument](line_REPORT.md#2-a-convex-set-of-possible-sums-of-doubles) applies to their plane, whose image modulo $U$ has dimension at most one. For clarity, $X$ stays in the convex set
$$
\{x\in C: W-2x\in C,\ Gx=\mathbf1_I\}.
$$
If two integral points in this set differ modulo two by a nonempty subsum of $O$, add that subsum to their sum, halve and use twice, leaving $W$ minus the two points once. This gives the same impossible outside coverage. Thus within a translate of the plane, color the lattice by parity of the one direction modulo $U$ (one color suffices if none). Equal colors give integral midpoints by the odd minor argument. A noncollinear triangle would allow indefinite bisection of a positive integral area minor. So incoming and outgoing steps are parallel. The incoming whole step is the negative sum of the current differences and an outgoing step is half a nonempty subset sum. By independence the outgoing selection must again be whole.

The nonzero integral vector $S$ therefore halves up to sign indefinitely, a contradiction. This proves the degree case.

## 4. When one exceptional coordinate is determined by the low rows and degree

Suppose now that the restriction rank is one and $K$ is given inside $K_0$ by $u_i=a d$. Keep all four exceptional elements in the matroids. We check the use of the [three-exception argument](threefree_REPORT.md) with $G$ in place of its original list of chosen rows. This step does not assert that a projection of the two matroids is a new pair with IDP.

There is a rank row of $G$ whose exceptional part is $i$ alone or the other three elements. On each prescribed fibre of $G$ the coordinates outside $D$ are integral affine functions of the degree. Substituting these into that rank row, using base size if necessary, gives
$$
u_i=a d+c,\qquad
\sum_{j\in D-\{i\}}u_j=(r-|H|-a)d+c'
$$
with integer constants for integral right sides. The remaining rows of $G$ add no restrictions on a nonempty fibre beyond these equations, since the direction space already equals $K$. Degree and two of the remaining coordinates give integral parameters. Every rank inequality on a fibre now bounds degree alone or a single remaining coordinate by an integer affine function of degree. This includes the reversed inequalities for a remainder.

Here are the details of the transfer, in proof order.

1. **Coverage.** The argument of §3 applies to all positive columns, keeping columns annihilated by $G$ separate. A row of total at most three that meets a parity selection positively must have the two unit ends proved there. In a closed group both sides are partitions, even for these general rows. A partition decomposes with active multiplicities one, since a positive entry is integral and the row total is one. The triple prohibition, independence by varying the group weights, and the reserved layer and midpoint tests use only these properties. In particular reserving one layer with $G$ prescribed still makes sense for the entire list.
2. **No zero column.** The proof of [Theorem 1 of the reserved layer report](reserve_REPORT.md) now applies. Its lattice lemma needs precisely the integer affine bounds above and the one sum. Its required parity $W+T$ respects all equations modulo two, since $GT$ is even and the elimination used unit coefficients. Its two-collection allocation fixes degree on each collection and uses boxes cut by the sum. The two rounded exchanges have all eliminated coordinates unchanged. The same proof of [Theorem 4](reserve_REPORT.md#5-one-base-avoiding-all-chosen-bits) applies if no optimum uses two distinct zero columns together.
3. **Several zero columns.** A column annihilated by $G$ has the majority bits off $D$ and value $a$ at $i$, so $a$ must be zero or one. If there are two distinct such columns the remaining three positions have common size one or two. Complement all coordinates and use the dual matroids in the latter case, carrying the linear forms along. The three formal choices of one position now form a lattice basis of $K$. Indeed, their exceptional entries on those three positions give the coefficients, their sum gives degree, and every other coordinate is prescribed. Every defining slack has charges differing by at most one on the three choices. They differ only by a unit exchange, regardless of which rank row was used in the elimination.
4. **Reduction and rounding.** The [outside projection lemma](uniformtail_REPORT.md#2-the-outside-columns-survive-projection) uses the coverage tests, the three integral parameters, the interval geometry and the formal basis from steps 1–3. The projection proof and [removal of outside columns](uniformtail_REPORT.md#3-removing-the-outside-columns) thus give a reduced failure with $G$ counts zero or three. In particular a dependence on reattaching outside columns can still be tested by applying the outside rows of $G$. On the reduced demand, the kernel on the new face is still all of $K$, since otherwise Theorem 68 applies. The bound of four on each nontrivial defining slack follows by adjoining that slack to $G$ as in the original proof. The divisibility check for rounding also persists. After subtracting the formal choices matching the three residues, the three remaining counts vanish modulo three. All $G$ values vanish modulo three. The two displayed equations then give degree zero modulo three (the coefficient in the second equation is now one) and all eliminated counts vanish modulo three as well. The [rounding argument](uniformtail_REPORT.md#4-rounding-the-exceptional-counts) and [three final cases](threefree_REPORT.md#2-three-available-types-residues-112) use only these charge bounds, partitions, and interpolation in a fixed-degree box with one sum. Thus all three contradictions still hold.

This proves Theorem 1. $\square$

## 5. A pair equation with only one further pair split

**PROVED, Corollary 3.** Suppose the nonzero restrictions span $u_1+u_2-a d$ on $K_0$, numbering the four exceptions $1,2,3,4$. Suppose a description of the cone by rank and coordinate inequalities needs at most one of the two further splits $13|24$ and $14|23$. A split here is the trace of the rank set on $D$, up to complementation. Suppose fewer than four common bases in the minimal face avoid all the chosen bits and make the low rank slacks zero. Then affine ICP holds at $b$.

**Proof.** On each nonempty fibre of $G$ the two pair sums are integral affine functions of degree. Use as free coordinates $u=u_1$, $v=u_3$, interchanging the last two labels if needed so that only bounds on $u,v,u+v$ and degree are needed. Indeed the coordinates not chosen from the pairs are obtained by subtracting the chosen coordinate from its pair sum. These substitutions are integral in both directions. Use three formal coordinates
$$
(u,v,d-u-v).
$$
They have sum $d$, and every inequality on the fibre bounds just one of these by an integer affine function of degree or bounds degree alone. The three unit vectors give a lattice basis on $K$, and every defining charge has spread at most one. For the latter assertion substitute into the original rank slacks. Each retained trace gives degree alone or a single coordinate with coefficient $+1$ or $-1$, plus a degree term.

At degree one on the zero fibre, the only possible pairs $(u,v)$ are the four binary pairs. If $00$ and $11$ are feasible, so are $01,10$ by the interval description. They are integral degree-one cone points in the face since the tight equations belong to $G$. Thus at least one of $00,11$ is missing. Simultaneously replacing $u,v$ by $d-u,d-v$ if necessary, take $11$ missing. The new parameters have the same interval and charge properties. Every available zero column is now one of the three formal units. The argument in §4 applies in these parameters. In particular with two or more zero columns, the residue calculation works because the three parameters sum to degree and recover every original coordinate integrally together with $G$. None of the three-parameter arguments requires an unavailable formal unit to belong to the cone. $\square$

## 6. A second approach via coordinate splits

A split often has an integral vertex, in which case it suffices to solve the two children. We give an alternative criterion that can work even with **no integral vertex**. It uses a relative form of the three-exception proof.

**PROVED, Lemma 4 (relative independence).** In the setting of the [three-exception theorem](threefree_REPORT.md), let $G$ consist of the low chosen bits with at most three exceptions. Let $D_1,\ldots,D_m$ be integral vectors satisfying the homogeneous base-size equation and independent modulo two, with $g(D_i)=0$ whenever $g$ is a row of $G$ with $g(b)=3$. The vectors need not be feasible columns. Independence of two lists together always means independence of their concatenation, including any repeats. At least one of the following holds.

* There is a decomposition whose distinct support columns, together with the appended vectors, are rationally independent.
* Some decomposition has a subset of its columns summing modulo two to a **nonzero** member of the binary span of the appended vectors.

**Proof.** Enlarge the exceptions to three if necessary when there are at least three elements. For a smaller ground set the fixed-size binary columns are affinely independent modulo two, so the assertion follows directly. Assume neither conclusion holds. Append the vectors only in independence tests and include them in the outside list $O$ of the [reserved layer](reserve_REPORT.md) and [reduction](uniformtail_REPORT.md). They have no multiplicities. We detail why the proofs still apply.

1. Optimize over actual decompositions exactly as before. A primitive integral dependence of the enlarged list gives a binary relation. It cannot involve appended vectors by the assumed failure of the second conclusion. All coverage and parity replacements therefore use actual columns. The enlarged outside list is independent modulo two. Every row of a closed group has budget three, so the appended vectors vanish on it. Thus the opposite-coefficient equations on a group and the tests of intersection with the span of $O$ are unchanged. The bounds on the number of groups use the triple prohibition on real representations of actual columns alone.
2. There are two places where an outside subsum $T$ of prescribed parity enters a replacement. If it contains no appended vector, use the original argument. Otherwise do **not** put $T$ into the cone. In the reserved layer test, $Y\equiv W+T$ gives $W-Y\equiv T$. Use decompositions of $Y$ and $W-Y$ for the closed contribution, retaining the actual outside part. Select the decomposition of $W-Y$ and the real columns of $T$. Their parity is precisely the nonempty appended subsum, a contradiction. In the midpoint test $x-y\equiv T$, use $x,y,W-x-y$ for the closed contribution. The last point is feasible by averaging $W-2x,W-2y$. Selecting the first two parts and the real columns of $T$ gives the same contradiction. Repeated copies in a selection can be canceled in pairs. These tests are valid even if the resulting decompositions are not optimal, since the assumed exclusion concerns every decomposition.
3. All other uses of the outside list in the [no-zero and single-zero arguments](reserve_REPORT.md) and the [outside projection lemma](uniformtail_REPORT.md#2-the-outside-columns-survive-projection) are linear algebra. The odd minor argument still works. Every enlarged subsum respects the base-size equation. Thus if its chosen counts are even, the parameter parity in the reserved layer argument is still consistent. When no optimum uses two zero types together, the reserved-layer proof therefore gives the first conclusion. Otherwise the projection lemma gives independence of the enlarged $GO$ modulo two. Its proof keeps the closed row set fixed, including in the scalar descent. There is no need to prescribe the appended vectors on any additional rows.
4. Take the closed contribution $W$, including any used zero columns. The ordinary three-exception theorem applies to $W$, since its chosen counts are zero or three. Attach the actual outside part to that independent decomposition. On the rows outside the closed set every constituent of $W$ vanishes. The enlarged $GO$ vanishes on the closed rows and is independent on the others, so applying these rows kills every outside and appended coefficient. This gives the first conclusion, a contradiction. $\square$

**PROVED, Theorem 5 (a split parity test).** Return to four exceptional elements. Split on one exceptional element $f$ with $0<w_f<k$. Write $k_1=w_f$, $k_0=k-k_1$. Let
$$
P_f=\{y\in k_1Q:y_f=k_1,\ w-y\in k_0Q\}.
$$
At an integral $y\in P_f$, put $J$ equal to the direction space of its minimal face in $P_f$. Let $\bar J$ be the reduction modulo two of $J\cap\mathbb Z^E$. Assume
$$
\{(y'-y)\bmod2:y'\in P_f\cap\mathbb Z^E\}\cap\bar J=\{0\}. \tag{9}
$$
Then affine ICP holds at $b$. There is **no restriction on the dimension of $J$ or the child degrees**. In particular a unique integral split suffices. The test only needs to exclude differences in the local space $\bar J$.

**Proof.** We give the reduction in detail. A bar on a rational subspace denotes reduction of its full lattice of integer points. This preserves dimension, since that lattice is saturated. All spans without a bar are rational unless indicated otherwise.

### Matching parities

In each child the coordinate $f$ is constant. Include its unused bit among the chosen rows $G_i$ of child $i=0,1$. Exempt the other three exceptional elements and keep the original low bits elsewhere. A low row of child count three has count zero on the other child. All vectors of $J$ vanish on that coordinate, since the other child is at a coordinate bound. This also holds for $f$.

Two child decompositions cannot both have selections of the same parity $(0,\delta)$ for any nonzero $\delta\in\bar J$. Indeed remove the two selections from their combined decomposition. The half-sum of the selections is an integral cone point. Insert its IDP decomposition twice. Splitting the new list on $f$ gives an integral $y'$ with $y'-y\equiv\delta$ modulo two, since the inserted terms occur twice and the removed $f$-side selection has parity $(0,\delta)$. This contradicts (9).

### Fixing some columns in each child

Use the following iteration of the [slack-two argument](seven_REPORT.md#2-transfer-to-a-proper-face) separately in each child. In the current demand consider all chosen rows with total one or two. If there are none, stop. Maximize the number of these rows covered by a repeated column. Freeze all copies of all columns touching any of these rows, subtract them and repeat. Every later decomposition of the remainder preserves the coverage at this stage, since all the rows in question are now zero.

Write $O_i$ for the matrix of distinct frozen columns in child $i$, and $W_i$ for its final remainder. Frozen columns cannot recur later. In **any** completion of this child by decomposing $W_i$, no binary relation among distinct support columns can use a frozen column. Otherwise take the first stage touched. In the demand at that stage replace the selected columns by twice a decomposition of their integral half. Every touched row of total at most two has selected sum two and gains double coverage. It could not already have a double, since only one copy of each distinct column was selected. Untouched rows lose no coverage. This contradicts the stage maximum.

Every chosen row at $W_i$ has count zero or three. In the latter case the row has original child count three and vanishes on all frozen columns. Put
$$
K_i=\{(d,u)\in M_i:G_i(d,u)=0\},
$$
where $M_i$ is the homogeneous span of the minimal cone face at $W_i$, taken to be zero for zero remainder. Each $K_i$ has dimension at most three by base size and the three exceptions.

In fact **at least one of the two dimensions is at most two**. If both equal three, both spaces contain every degree-zero change supported on the three exceptions with sum zero. Take a unit exchange $v$ between two of these positions. Every rank or coordinate inequality tight at a child is also tight at its remainder, by additivity and nonnegativity. Thus it is unchanged by $v$. Every other such inequality has integral slack at least one and changes by at most one. It follows that $y\pm v$ both belong to $P_f$, so $v\in J$, contrary to (9).

### The space of possible relations

In any dependence of a combined support the coefficient sum on each side vanishes separately by degree and $f$. The contributions are opposite, of the form $\pm(0,h)$ with $h\in J$. Indeed changing the positive weights by sufficiently small multiples of either sign gives two-sided motion in the split polytope. The contribution from the unfrozen columns of each child belongs to $K_i$. On a row zero at $W_i$ this is automatic. On a row of count three it follows from the vanishing of the frozen columns and of $J$ on that row.

Accordingly take the rational space $L$ of tuples $(a_0,a_1,t_0,t_1,h)$ satisfying
$$
O_i a_i+t_i=(-1)^i(0,h),\qquad t_i\in K_i,\qquad h\in J .
$$
Here $a_i$ gives one coefficient per distinct frozen column. Let $p_i:L\to K_i$ be projection to $t_i$. For each $i$ let $B_i\subseteq\bar L$ consist of the classes whose $t_i$ parity is a selection from some decomposition of $W_i$, allowing the empty selection. We have
$$
B_0\cap B_1=\{0\}.
$$
In fact, for a class in both sets add the frozen columns with odd coefficients to the two selections. If $h$ is nonzero modulo two we have forbidden matching parities. If it is zero modulo two, neither selection can involve frozen columns by the stage maximum. Hence both $a_i$ are even, forcing both $t_i$ even as well.

For each choice of independent support $S_i$ of $W_i$ define
$$
R_i(S_i)=\{v\in L:p_i(v)\in\operatorname{span} S_i\}.
$$
Use the empty support at zero. Our goal is to make the two $R_i$ intersect trivially. This suffices by the relation test and independence inside each $S_i$.

### A quotient of dimension at most two

Put $P_i=\ker p_i$ in $L$. The set $B_i$ is invariant under translation by $\bar P_i$ and contains it. Thus the two $\bar P_i$ meet trivially, as do the rational spaces $P_i$. Take a rational complement $F$ of $P_0+P_1$ in $L$ by extending the two reduced lattice bases together to a basis of $\bar L$ and lifting the added vectors to integral points of $L$. This gives direct sums both rationally and modulo two. In particular
$$
\dim F\le\dim L-\dim P_i=\dim p_i(L)\le3 .
$$
Using the smaller $K_i$ gives $\dim F\le2$. Let $A_i$ be the projection of $B_i$ to $\bar F$ along the two summands $\bar P_0,\bar P_1$ of this direct sum. Then $A_0\cap A_1=\{0\}$. Indeed two representatives of the same projection differ by a sum of two kernel vectors. Translating each by its own kernel vector gives a common representative.

Call a choice of $S_i$ admissible if $R_i(S_i)\cap P_{1-i}=0$. For such a choice let $U_i$ be the projection of $R_i(S_i)$ to $F$ along $P_0+P_1$. We use the following property.

> For every rational subspace $T\subseteq F$ with $\bar T\cap A_i=\{0\}$, there is an admissible choice with $U_i\cap T=0$.

To prove this, take a lattice basis of $P_{1-i}$ and a lattice basis of $T$, and apply $p_i$ to their concatenation. The images are independent modulo two. Indeed a combination mapping to zero modulo two belongs before mapping to $B_i$, so its $T$ part vanishes by projection. Its remaining part lies in $\bar P_{1-i}\cap B_i=\{0\}$. The same argument excludes every nonempty combination mapping to an attainable selection parity of $W_i$. Lemma 4 at $W_i$ with these images appended now gives an independent support whose span meets $p_i(P_{1-i}+T)$ trivially. The images lie in $K_i$, so all row hypotheses hold. For zero remainder the conclusion is immediate. Consequently $R_i(S_i)$ avoids $P_{1-i}+T$ except at zero. Since $P_i\subseteq R_i(S_i)$, this proves the property.

### The last two dimensions

Admissible choices exist by taking $T=0$. It suffices to find two with $U_0\cap U_1=0$. Indeed a common vector of the two $R_i$ would then lie in $P_0+P_1$, where admissibility restricts it to each $P_i$ separately.

Suppose this is impossible. No $U_i$ can be zero. If either $A_i$ is zero, use $T=F$ on that side to obtain $U_i=0$. Thus both sets have nonzero elements, and their disjointness away from zero forces $\dim F=2$. On each side take for $T$ a rational line lifting a nonzero class of the opposite set. The property gives a choice of $U_i$ of dimension at most one, hence a line. The two chosen lines must coincide. But then every choice on either side must contain this same line to meet the fixed opposite line. Using the property with this line as $T$ forces its nonzero binary class into both $A_i$, a contradiction. This proves Theorem 5. $\square$

**Variant.** One can also split on an arbitrary element if one child has a support independent modulo two and the other satisfies Lemma 4 with all its budget-three rows vanishing on $\{0\}\times J$. Retain (9). Fix the binary independent support and intersect its span with $\{0\}\times J$. Append a lattice basis of the intersection on the opposite side. Such a basis is independent modulo two by saturation. Each vector reduces into the binary span of the fixed support by an odd full column minor. Thus the second conclusion of Lemma 4 would supply forbidden matching parities, and the first gives joint independence by the relation test. Binary independent support is automatic through child degree seven by [Corollary 67](seven_REPORT.md).


**PROVED, Corollary 6.** If the split on one of the four exceptions is a segment, any failure must have exactly two integral splits, both interior. At least one nonexceptional coordinate varies. Every varying nonexceptional coordinate has chosen count three, split as one and two in one order at one point and in the opposite order at the other.

**Proof.** There is an integral point by IDP. An integral endpoint suffices by Theorem 5 with $J=0$, and a unique integral point suffices by (9). Thus there must be at least two interior lattice points and no integral endpoint.

If only the other three exceptions can vary, fix all constant coordinates at their integral values. The remaining sum is fixed, and each rank inequality in either child becomes a bound on a single coordinate or a constant. A box with integral bounds cut by an integral sum has integral vertices, a contradiction. So some nonexceptional coordinate varies. At every interior lattice point its chosen count in the first child is a strictly intermediate integer between zero and the total chosen count. It takes different values at different points of the segment. Since the total is at most three, the only possibility is precisely the one claimed. $\square$

If exactly four coordinates of the segment vary, the direction and endpoints are determined further. On these four the sum is fixed. Any tight subset equation in the relative interior that is nonconstant on the sum plane must use a pair, since a singleton or its complement would fix a varying coordinate. Two independent such pairs are needed. Their equations force the primitive direction to have two $+1$ and two $-1$ entries. Each endpoint therefore has parameter in $\tfrac12\mathbb Z$ starting from an integral point, by the integral subset bounds. The unresolved segment then has endpoints half a step beyond the two lattice points, and each bound cutting it off uses the third pair split.


## 7. Exact examples and scope

### The rank tests

Use positions $0,\ldots,12$, with six counts of 12, three of 3, and the four exceptional counts $(5,7,6,6)$, all in degree 15. Both partners have rank seven. The table gives a cap set by decimal mask, with bit $i$ for position $i$, and its capacity. Each matroid has only the displayed cap in addition to the size and binary bounds.

| First cap | Second cap | Span of restrictions | Independent support size |
|---|---|---|---|
| $(63,5)$ | $(1607,4)$ | degree | 10 |
| $(1031,3)$ | $(1607,4)$ | $u_{10}$ | 9 |
| $(1991,4)$ | $(2631,4)$ | $d-u_9-u_{10}$ | 6 |
| none | $(1607,4)$ | zero | 7 |

These are truncations of partition matroids. Fix common elements of two bases and match the remaining elements on each side of the cap separately as far as possible. The unmatched pairs all cross in one direction, so a subset switch keeps counts between the original counts. This gives a strong ordering. The rank on $S$ with cap $(M,h)$ is $\min(7,|S|,h+|S\setminus M|)$. The replay checks every proper nonempty set on both sides, the restrictions on $K_0$, the given decompositions and the homogeneous ranks. On $K_0$ the exceptional sum is $d$, so an output row $(1,15)$ in exceptional mask notation is identically zero.

In the third row the two caps use splits $12|34$ and $13|24$ in local numbering. The bases annihilating $G$ have masks 575 and 1087. The fourth row illustrates why Theorem 1 alone is insufficient. Its displayed demand has an independent decomposition.

### A split without an integral vertex

Use the [seven-element pair from the block-split example](proof_REPORT.md#3-block-splits-proposition-b) on $a,b,c,d,e,p,q$. The first matroid has all triples except $eab,ecd,pad,qbc$, and the second takes one element from each of $ac,bd,epq$. The replay checks basis exchange and strong orderings on every base pair. For every integer $\ell\ge6$ take
$$
k=\ell+2,\qquad w=(4,\ell-2,\ell-2,4,\ell,1,1).
$$
The four exceptions are $a,b,c,d$. We may work with real combinations of common bases, since IDP gives such combinations at all rational points by clearing denominators and the polytope is rational. Split on $e$. Its child uses only $ead,ebc$ with weights $s,\ell-s$. In the residual child the $p$ and $q$ weights are one each. The $p$ bases have at most one element of $ad$, the $q$ bases at least one, so $1\le 8-2s\le3$. The interval of feasible $s$ is precisely $[5/2,7/2]$. At the lower end use half each of $pab,pcd$ and one $qad$. At the upper end use one $pbc$ and half each of $qab,qcd$. The split therefore has just one integral point, internal to a segment with fractional endpoints.

The $e$ side has binary independent support. The other side has degree two and has no budget-three row, so the variant of Theorem 5 applies. In this example one can also see independence directly using $3$ copies of $ead$, $\ell-3$ of $ebc$, and one each of $pab,qcd$. The point of the example is the distinction between the split test and an integral vertex requirement.

### Limits

The [opposite-pair control](../code/peel2/k4.in) lacks IDP. C10P has IDP but fails the [matroid chart test](alln_REPORT.md). The proofs use the rank inequalities in the four-coordinate rounding and three-parameter reductions. The split argument also uses the three-exception theorem. These tests do not establish a weak unimodular cover or solve the unrestricted conjecture.
