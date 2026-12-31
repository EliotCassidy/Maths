# Removing a whole state in the common-base problem

**PROVED.** Theorem 1 below gives an exact formula for the largest removable mass of a prescribed state at **any** overlap and state size. A tight equation of coefficient one suffices for signed integral recovery, including both private vectors. Theorem 2 gives a size-independent sufficient condition for two-element states or complements. It allows inequalities coupling arbitrarily many edges, with no bound on the number of such inequalities. In particular it works for arbitrary matroids if no private contraction on either side exhibits two nonsingleton nonloop parallel classes in the indicated label minors.

**PROVED.** For the [companion](../../theory/overlap.tex), Theorem 2 gives a proof by hand of the two-element and complementary cases of Theorem B under its original hypotheses. Corollary 3 includes any four-element target with a fixed symbol. The new proof uses the hand pairing lemma of §9 and no enumeration. A three-coordinate argument replaces the determinant calculation after removal of the rounding symbols.

**EXACT.** [Replay and scope](../code/whole/README.md). The checks are supplementary. The examples below include a coupled constraint which no collection of individual edge bounds can express.

**PROVED.** Theorem 4 gives a hand proof for part of the six-symbol middle slice. It uses two lists of pairs from private contractions. It also settles every middle target admitting no mixed state, for arbitrary inputs.

**OPEN.** With four shared elements the remaining case for this approach has six strictly fractional symbol degrees and states of size three outside the criteria below. The full Theorem B still has its computer-assisted proof. For arbitrary overlap the graph condition below is sufficient only. Gijswijt–Regts Question 1 remains open.

## 1. Coordinates

We use the family and notation of [§§1, 4 of the companion](../../theory/overlap.tex). A set $F$ of size $k$ selects an independent set in $L$ on $B\cup C$ and omits an independent set in $K$ on $A\cup C$. The sets $A,B,C$ partition the ground set. Use mass $q>0$ and incidence total $x$. Restrict the selected count $i$ on $B$ to $t,t+1$ and the omitted count $j$ on $A$ to $s,s+1$. These intervals may be any adjacent integers bracketing the respective means. The truncations of Lemma 4.1 work also at interval endpoints, including a redundant lower bound of $-1$.

Write $D=C\cup\{\alpha,\beta\}$ and

$$
 J=(F\cap C)\cup\{\alpha:j=s\}\cup\{\beta:i=t+1\},
 \qquad d=|J|=k-|A|+s-t+1 .
$$

The degrees are $b_C=x_C$, $b_\alpha=(s+1-|A|)q+x(A)$, $b_\beta=x(B)-tq$. Both the original and the augmented homogenised coordinates determine each other by integer linear maps on these columns. A saturated support means that **every signed real combination** of the homogenised columns with integral image has integral coefficients. This implies affine independence by scaling a dependence. Covering each normalised target by such a support gives a weak unimodular cover (WUC), hence affine ICP.

The following two matroids use private sets $U_i$ and active symbols $D_i$.

$$
\begin{array}{c|c|c|l}
 i& U_i&D_i&N_i\\ \hline
 1&B&D-\beta&\operatorname{Tr}_{t+d}(L\oplus\mathsf F_\alpha)\\
 2&A&D-\alpha&(\operatorname{Tr}_{s+|D|-d}(K\oplus\mathsf F_\beta))^*
\end{array}
$$

Here $\mathsf F$ is free and $\operatorname{Tr}$ is truncation. The indicated ranks before dualising are attained by feasibility. Write $y_i=x|_{U_i}$. Both sides now use **selected** private elements. In a column the selected private set together with $J_i=J\cap D_i$ must be a basis of $N_i$. This is equivalent to the original conditions by counting, complementing the second basis before duality.

At fixed intervals the following continuous description is exact.

$$
 0\le b\le q,\quad b(D)=dq,\qquad
 (y_i,b|_{D_i})\in q B(N_i)\quad(i=1,2).                 \tag{1}
$$

Indeed the total equations give the displayed formulas for the two symbols and $x(E)=kq$. Undoing the dual gives the selected and omitted independence tests at scale $q$, and the symbol bounds impose the count intervals. Lemma 4.1 then gives a decomposition into columns. This use of that lemma is important. We make no general assertion about adding a cardinality row to arbitrary overlapping matroid constraints.

## 2. Simultaneous removal and recovery

**Theorem 1.** Suppose a state $J$ occurs with positive mass in some decomposition of (1). For $0\le\lambda\le q$ one can take out mass $\lambda$ entirely in state $J$ if and only if

$$
 \lambda\le b_e\ (e\in J),\qquad \lambda\le q-b_e\ (e\notin J)          \tag{2}
$$

and the following tests hold on **each** side. Drop side indices except on $J_i$. For $S\subseteq U$, $W\subseteq D_i$ and $r=r_N$ put

$$
\begin{split}
 \sigma(S,W)&=q r(S\cup W)-y(S)-b(W),\\
 \Delta(S,W)&=r(S\cup W)-r(S\cup J_i)+|J_i\setminus W|,\\
 \sigma(S,W)&\ge\lambda\Delta(S,W).                              \tag{3}
\end{split}
$$

If at maximum mass a bound in (2), the mass bound, or a test of (3) with $\Delta=1$ is tight, we can choose the split so that a saturated support for its remainder gives one for the original point.

*Proof.* The private choices in this state are bases of $H=(N/J_i)|U$, of rank $r(N)-|J_i|$ because the state occurs. Put $h(S)=r(S\cup J_i)-|J_i|$. Subtracting a private total $z\in\lambda B(H)$ leaves a vector satisfying the residual rank bound on $S\cup W$ only if (3) holds. The coefficient is nonnegative by the rank increment bound.

Conversely put $p=q-\lambda$, $b'=b-\lambda\mathbf1_J$, and

$$
 g(S)=\min_{W\subseteq D_i}\{p\,r(S\cup W)-b'(W)\}.
$$

This function is nondecreasing. Taking the intersection and union of two minimisers proves submodularity. Equations (3) say exactly $y(S)\le\lambda h(S)+g(S)$. The empty set gives $g(\varnothing)=0$, using $W=\varnothing$ for the reverse inequality. At $U$ equality follows by taking $W=D_i$ and using the total in (1). Thus

$$
 y\in B(\lambda h+g)=\lambda B(H)+B(g).
$$

Here the base polytope uses upper subset bounds and equality on the whole set. The equality of polytopes follows by maximising any linear functional greedily in one common coordinate order. The second summand is precisely the private slice with symbols $b'$ at mass $p$, by its defining rank bounds and total. Choose both splits independently. Now (1) gives a joint remainder and the two private parts in state $J$ combine by taking a direct sum. This proves sufficiency, also at $p=0$.

For recovery, take a vertex $z$ of the private split polytope $z\in\lambda B(H)$, $y-z\in B(g)$ on each side. In any representation of these parts, a tight test in (3) forces every removed column to attain $h(S)$ on its private set $S$, and every remaining column to attain $r(S\cup W)$ on $S\cup W$. Hence the equality persists under signed reweighting, with $\lambda$ now the new sum of removed coefficients. The same holds for a tight bound of (2) or the mass bound. A unit coefficient therefore recovers an integral removed mass from an integral image.

For each of the two systems defining $z$, tight sets are closed under union and intersection by submodularity. A maximal chain from the empty set to the whole spans all their indicators. Indeed a tight set splitting a chain difference would refine the chain by intersection followed by union. Take both chains and difference consecutive rows. The resulting matrix on $z$ has full column rank by extremality and is the incidence matrix of a bipartite graph up to row signs, hence has a unit full-column minor. For a tight $g$ row fix one minimising $W$ at the original split. Its equation is the actual rank equality on the remainder on $S\cup W$. The $h$ rows are actual rank equalities on the removed part. All persist term by term, with integral right sides under signed reweighting once the removed mass is recovered. No minimisation is repeated. Thus both removed private vectors, and by subtraction both residual vectors, are integral. The removed part has a saturated support by the single-matroid case of the companion's Lemma 2.1 applied to the direct sum. Saturation on each part recovers all coefficients. This proves the assertion. $\square$

The single-matroid saturation used here follows by appending the fixed lexicographic objectives of Lemma 2.1 as in Lemma 2.2. Equivalently, on the positive support any nonnegative reweighting is still optimal, since an improvement could be substituted in a small positive portion of the original optimum. For a signed integral image add sufficiently many copies of the sum of those columns, apply integrality and subtract the copies.

At a maximum with positive remainder, the state can no longer occur in the remainder, since an additional portion could be combined with the removed one. No state impossible at the old target can become possible in the remainder. Thus repeated maximal removals terminate, including for real data. We keep the original intervals throughout.

## 3. Two-element states

Suppose $d=2$. Define a graph on $C$ as follows. On each side and for each private set $S\subseteq U_i$ form

$$
 R_{i,S}=(N_i/S)|D_i.
$$

If it has at least two nonsingleton nonloop parallel classes, join all pairs **within** each such class. Take the union of the edges over both sides and all $S$. We do not join different classes. This graph depends only on the rounded presentation.

**Theorem 2.** Suppose each graph component has at most three vertices. Then the normalised target belongs to a saturated simplex, for arbitrary inputs. Components of size four are also allowed if both $L,K$ exclude $M(K_4)$ as a minor. The same results apply after complementing the family and interchanging the sides, for $|D|-d=2$.

*Proof, step 1. Which edges can fail the unit test?* Fix a possible edge $J$ and a side. For a fixed $S$, put $R=R_{i,S}$ and let $O$ be its loops. In (3) it suffices to test $W$ containing $O$. Adding a loop reduces the slack minus the required amount by $b'_e\ge0$. Write $V=W\setminus O$, $c=r_R(V)$, $T=J_i\setminus O$, $a=|T|$, $j=r_R(T)$, $l=|T\cap V|$ and $\delta=q r_N(S)-y(S)-b(O)$. The test becomes

$$
 \delta+qc-b(V)\ \ge\ \lambda(c+a-j-l).                     \tag{4}
$$

The test at $V=\varnothing$ gives $\delta\ge\lambda(a-j)$ with $a-j\le1$. For $c\ge2$,

$$
 qc-b(V)\ge(c-2)q+(2-l)\lambda\ge(c-l)\lambda
$$

by (2) and $b(D)=2q$. For $c=1$ the coefficient is at most one unless $a=2,j=1,l=0$. Even then a singleton $V$ gives $q-b(V)\ge\lambda$. For larger $V$, if it is in the same class as $T$, adding $T$ to $V$ strengthens the test by the nonnegative residual degrees and gives coefficient zero. Thus a nonunit bound can be needed only for two parallel nonloops in one class with another nonsingleton class present. Every redundancy used here holds throughout the interval specified by (2) and the unit tests. In particular a positive maximum for an edge outside this obstruction always has a unit witness.

Neither rounding symbol can be in this obstruction. On side 1, $\beta$ is ignored and $\alpha$ is free before truncation, so it can have a parallel mate only at remaining rank one. On side 2, $\alpha$ is ignored. The dual of $R_{2,S}$ is obtained by deleting $S$ before contracting the other private elements in the truncated second input. It is a truncation of a matroid with $\beta$ free, or has rank zero. Indeed contraction through a truncation subtracts the contracted rank from the cap until the cap is exhausted. If the truncation lowers rank by $u$, duality gives rank $\min(|X|,r_0^*(X)+u)$ with $\beta$ a loop of the untruncated dual. At $u=0$ it stays a loop, at $u=1$ only old loops can be parallel and they form a single class, and at $u\ge2$ there are no parallel pairs. Rank zero before duality gives a free matroid. This proves the assertion.

Remove possible edges containing a rounding symbol until the remainder has both symbol degrees zero or is empty. Continue removing possible edges joining different graph components until there are none. Each step uses Theorem 1. If there is a positive remainder let $H\subseteq C$ be its positive labels. Every remaining column selects exactly two labels of $H$, $t$ private elements on $B$ and omits $s+1$ private elements on $A$.

*Step 2. If the possible graph is disconnected.* Here the **possible graph** on $H$ consists of edges occurring in some representation of the current target. We show that if this graph is disconnected we can finish regardless of its size.

On each side delete all degree-zero symbols from $N_i$ and pass to the face matroid $N$ at the current normalised side point. This face consists of the bases satisfying all tight rank equations. It is a matroid base polytope since a supporting weight exposes it and greedy optimisation gives a direct sum of minors along the weight levels. A basis on this face can be subtracted in a sufficiently small positive amount while preserving the original base constraints, by tightness and finiteness. Consequently the possible graph is exactly the intersection of the two graphs of label pairs extendable to bases of the respective face matroids using only private elements. For sufficiency subtract one such column simultaneously on both sides, taking the amount small enough to preserve (2), and apply (1). Here all positive degrees are strictly below the mass, since otherwise all possible edges contain a common label and the graph is already connected.

Each one-sided graph is complete multipartite. Indeed set $h=r(N)-r_N(U)$, which lies between zero and two. A pair must be independent and span $N/U$ on the labels. For $h=0$ take the parallel classes in $N$. For $h=2$ take those of $N/U$. For $h=1$ put all loops of $N/U$ into one part and partition the remaining labels by parallelism in $N$. A loop of $N/U$ cannot be parallel in $N$ to a nonloop of $N/U$. Positive degrees exclude isolated labels throughout.

If the intersection is disconnected, choose an edge in one component. Its endpoint part indices on the two sides can be written $(1,1),(2,2)$. Every vertex outside that component must have indices $(1,2)$ or $(2,1)$ to avoid both endpoints. Since every vertex has positive degree, both types occur and are adjacent. Applying the same argument back shows that the first component uses only $(1,1),(2,2)$. Thus both sides have exactly two parts.

On such a side **every** distribution on possible edges with the prescribed degrees preserves private feasibility. For $h=0$ each part consists of parallel copies, so the private choices are identical for all crossing pairs. For $h=2$ every basis of the private restriction extends by any basis of the contraction. For $h=1$, if there are no quotient loops then both parts are parallel classes in $N$. Otherwise the nonloops form one parallel class in $N$, so private choices depend only on the endpoint in the loop part. Its total is fixed by the degrees. In each case we can redistribute the existing private choices, splitting masses freely. The two sides can then be combined independently within each state.

Take a vertex of the nonnegative edge weights of the prescribed degrees on this bipartite graph. Its positive support is a forest by alternating perturbation, and leaves recover all weights integrally. [Lemma 8.1](../../theory/oddcycles.tex) now gives saturation.

*Step 3. At most four positive labels.* If the possible graph is connected, $H$ lies in one component of the original graph. On at most three labels the edge masses are recovered from degrees and total alone (a pair on three labels has mass $q$ minus the opposite degree). For four labels delete $C\setminus H$ from $L$ and contract it in $K$, since those elements are always omitted. This preserves minor exclusion. We give the four-label argument next. $\square$

## 4. The four-label calculation by hand

Use the current mass $q$. On either side, in its own orientation, columns use two labels and a fixed number $u$ of private elements. Write $N$ for the input truncated to $u+2$, $y$ for its private vector and $b$ for its four degrees. On the omitted side complement each pair, the private vector and the degrees. Complementation exchanges opposite edges and preserves the three perfect matchings.

Here are the exact one-sided constraints at fixed edge weights $m$. For a private subset $S$ let $O$ be the loops and $\mathcal P$ the nonloop parallel classes on the four labels after contracting $S$ in $N$. Then

$$
 \sum_{P\in\mathcal P} m[P]\le q r_N(S)-y(S)-b(O),          \tag{5}
$$

where $m[P]$ counts internal edge weight. This follows by summing $r_N(S\cup e)-2$ over edges with their weights. At the empty and full private sets the bounds require independence and extendability for each positive edge. The remaining bounds suffice by the greedy sum formula for the private base polytopes. This includes real weights.

Index the perfect matchings by $i=1,2,3$. For opposite edges $e,f$ we have $m_e-m_f=b(e)-q$. Choose the smaller edge in each matching once and for all, breaking ties arbitrarily. Its weight is $z_i$ and the other weight is $z_i$ plus the fixed nonnegative difference. Thus $z_i\ge0$ and $\sum z_i=T$ for a fixed $T$. For clarity, $T$ is integral affine in the chosen degrees and mass on this region. Indeed the three smaller edges form either a star (then $T$ is the centre degree) or a triangle (then $T$ is the mass minus the opposite degree). Conversely these conditions give all degree solutions, since changes constant on opposite edges with sum zero preserve all degrees.

A class of size at least three has constant internal weight. A single class of size two gives an upper bound of coefficient one on one $z_i$. Two such classes give coefficient two on one $z_i$. In the last case the contraction has two parallel pairs, of total rank two. The cap after contracting $S$ is at least two, so the pairs already occur in the untruncated input. A bound cutting below the trivial maximum requires $q r_N(S)-y(S)<q$. By the [pairing lemma, Lemma 9.1](../../theory/shared6.tex), at most one matching on this side can supply such a double bound. Its threshold is $b(H)/2=q$. The lemma applies directly to the **input** before truncation, since the rank of $S$ is unchanged and the four labels still have rank two after contraction there.

We need one more fact about a single side.

**Switch lemma.** Given two realised columns with disjoint label edges, the same aggregate on this side permits at least one of the other two matchings with unit masses.

*Proof.* Apply (5) at mass two with each label degree one to the two columns. Its right side is a nonnegative integer. A matching can fail only at a single pair with right side zero or at two pairs with right side at most one. Classes of size at least three give constants. If only two-pair rows obstruct, Lemma 9.1 confines them to one matching and the assertion follows.

Otherwise let $a,b$ be the single pair in a zero row. The original columns must separate $a,b$. Each column attains rank on $S\cup O$ because the right side is zero. Its elements there therefore span $S\cup O$. Modulo this flat's span, $a,b$ are parallel nonloops. Exchanging them between the columns preserves both bases and yields a different matching. This proves the switch lemma. $\square$

Write $c_i$ for the maximum permitted by the bounds on $z_i$ on **one side**, capped at $T$. Then for distinct $i,j$,

$$
 c_i+c_j\ge T.                                               \tag{6}
$$

Indeed if the sum were smaller, set $z_i=c_i,z_j=c_j$ and put the positive remainder in the third matching. This is feasible because the side is nonempty and the constraints are just the three caps. Both edges of the third matching have positive mass. Choose a positive portion of each with specified private choices. Switching equal portions by the lemma increases one of the two saturated coordinates, a contradiction.

Now take the smaller cap of the two sides at each coordinate, assigning ties to either minimising side. Two coordinates are assigned to the same side. Their caps sum to at least $T$ by (6), and at most one needs a double bound. Set the third coordinate to zero, fill a unit-bound coordinate of the chosen two to its cap, and put the remainder on the other. If that first cap is $T$ we simply put all mass $T$ there. This is feasible on both sides. A zero smaller edge and a tight unit bound, or two zero smaller edges, recover all weights integrally for consistent signed integral data. In this recovery the smaller edges are kept fixed. No absolute value or division by two is needed. Lemma 8.1 proves saturation and completes Theorem 2.

**Corollary 3.** With at most four shared elements, under the hypotheses of Theorem B, every target with $\min(d,|D|-d)\le2$ or a fixed symbol (degree zero or $q$) has a saturated support by hand.

*Proof.* For the variant with both final partners SBO use the restrictions of the partners as in the opening of [§9](../../theory/shared6.tex). This preserves the family and excludes $M(K_4)$ minors. States of size at most one are immediate by degrees and Lemma 8.1. Theorem 2 handles size two. The only other case is $|C|=4,d=3$. A fixed real symbol reduces to three shared elements by deletion in one test and contraction in the other, adjusting $k$ when selected. A fixed rounding symbol makes one private mean integral. Keeping the same columns, shift that count interval by one so that the symbol flips its constant value. This changes $d$ to two or four. Complementing if necessary gives the result. $\square$

## 5. Scope and examples

The graph condition allows several large coupled rows. For example take $A=\varnothing$, $k=3$, $B=\{p,h\}$, $K$ free, and require one selected private element on average. Use $t=1,s=-1$ so $d=2$ and both symbols vanish. In $L$ take the vector $p=(0,0,1)$, a set $X$ of points $(1,0,i)$ and a set $Y$ of points $(0,1,i)$ for distinct positive integers $i$ within each set. Freely extend this rank-three configuration by $h$ and any further shared points in general position (avoid all existing lines). The only lines of size at least three are $X+p,Y+p$ when both groups have size at least two. Contracting $p$ creates the classes $X,Y$. Contracting $h$ gives only singletons and contracting both leaves rank one. The second side supplies no competing classes, as is also immediate from dualising the truncated free matroid. With one private element per column the only extra condition is

$$
 m[X]+m[Y]\le q-x_p .
$$

Indeed $h$ works for any pair and $p$ works exactly outside those two classes of edges. For $|X|=|Y|=2$ and four further shared points the graph has components of size at most two. At unit degrees, mass four and $x_p=3$, every single edge extends to a feasible perfect matching. For an internal edge match the other group to two spare points and pair the remaining spares. For an edge between groups or incident to spares, complete by matching remaining group points to spares and using cross-group pairs as needed. Yet the matching using both internal edges is forbidden. Thus even arbitrary individual upper bounds cannot encode the condition.

For an unbounded class in one row keep just the line $X+p$, adding arbitrarily many shared points in general position away from it. The graph is empty regardless of $|X|$. More generally whenever every indicated contraction has at most one nonsingleton class on each side, all rows may be handled without a restriction on the size of that class or its complement.

The [two standard controls](../code/line/README.md) are outside the conclusion. The opposite-pair example on $M(K_4)$ in the full-overlap presentation requires three selected and three omitted real labels, already beyond the two-element theorem, and fails the minor hypothesis. The ten-point control C10P has no asserted presentation meeting these matroid hypotheses. Its IDP without ICP precludes such a WUC argument. The checks do not infer an ICP counterexample from a failed removal.

Section 6 investigates the six-symbol middle case. A remaining test is whether one can recover several masses jointly when individual maxima fail. The end of the recursion is now known as soon as one degree hits a box boundary. For larger sets even the pure edge problem with a connected graph of competing pairs on five or more labels is unresolved here.

## 6. The middle slice without competing pairs

There is a further reduction for $|C|=4,d=3$. Call a state **mixed** if it uses exactly one rounding symbol, so its real part is a pair. Use $P_e=\alpha+e$, $Q_e=\beta+e$ in the selected orientation. Complementing and interchanging symbols preserves each type and replaces $e$ by its opposite pair. The other states are $S_i=\alpha+\beta+i$ and $T_i=C-i$, $i\in C$.

Make a list $\mathcal B$ of pairs as follows. In $L$ consider every private subset of rank $t+1$ whose contraction on $C$ has two loops and two independent elements. List the loop pair. In $K$ perform the same test with rank $s+1$ and list the **complement** of the loop pair. For a second list $\mathcal A$ use instead private rank $t+2$ on the first side and $s+2$ on the second. Require exactly two loops in the contraction on $C$, with no independence requirement on the other two labels. This time list the **complement** of the loop pair for $L$ and the loop pair for $K$. Also use private rank $t+1$ or $s+1$ for $\mathcal A$ when there are no loops and a parallel class of exactly two labels. List the complement of that class for $L$ and the class itself for $K$. Repetitions have no effect.

**Theorem 4.** Suppose on neither side does contracting a subset of its private elements in the input and restricting to $C$ give two parallel pairs of total rank two. Suppose also that one of $\mathcal A,\mathcal B$ is empty and the other contains at most one perfect matching. Then on the middle slice every normalised target has a saturated support. The inputs may otherwise be arbitrary. Even without the hypothesis, a target admitting no mixed state has a saturated support.

Here and below “possible” refers to occurrence with positive weight in at least one representation at the current target. We prove the assertion without invoking the finite proof. For this section use each side in its **own** orientation before dualising, replacing $(x,b,J)$ by the complementary quantities on the omitted side. Theorem 1 works unchanged in these coordinates, since the two splits are independent and complementation preserves signed integral recovery.

### 6.1. The tests on a mixed state

On a side with lower private count $t$ write $N=\operatorname{Tr}_{t+3}(L\oplus\mathsf F_\alpha)$ with its own local letters. For a private subset $S$ put $h=t+3-r_N(S)$. The notation of (4) still applies, now with total symbol weight $3q$. The bound for $c\ge3$ follows from the empty-$V$ bound and

$$
 qc-b(V)\ge(c-3)q+(3-l)\lambda.
$$

At $h=0$ there is nothing to prove since all active symbols are loops. At $h>0$ the extra symbol $\alpha$ is a nonloop. At $c=h$ we can enlarge $W$ to all active symbols since this only strengthens the test, with final coefficient $h-j$. In particular for $1\le c=h\le2$ this coefficient is at most one if $j\ge1$. If $j=0$ the state must be of type $Q$ with both real endpoints loops. For $c=h=2$ there may then be three nonloops outside the state, namely $\alpha$ and the other two labels. This special case is addressed below.

For $c<h$, if $\alpha\in V$ we can remove it and lower $c$ by one. The slack decreases by $q-b_\alpha$ and the coefficient decreases by $1-\mathbf1_{\alpha\in J}$, so (2) makes the smaller test sufficient. We are left with real labels in $V$. If $V$ is independent then $qc-b(V)\ge(c-l)\lambda$ by (2). For $h\ge2$ the nullity $a-j$ of the active nonloops in the state is at most one. For $c=2<h$, dependence of $V$ requires at least three real nonloops, hence $l\ge1$. The only possible coefficient above one now requires $l=1$ and $a-j=1$, in which case the two real endpoints are parallel. Close $V$ by the second endpoint to reduce the coefficient to one. For $c=1<h$ a nonunit coefficient requires $a-j=1$ and $l=0$. Unless the cap itself lowers the rank of the state, the two real endpoints must be parallel. A competing nonsingleton class would be exactly the excluded pairing. A set from the same class can again be enlarged by the endpoints.

There is one cap exception here. At $h=2$ a $P$ state with two independent real endpoints still has $a-j=1$, since it also selects $\alpha$. A dependent rank-one $V$ disjoint from the state now consists of the opposite pair. If its closure meets a selected nonloop, enlarge $V$ by that element to obtain a unit test. Otherwise the opposite pair is an entire parallel class, with neither endpoint of the chosen edge in it. All four labels are nonloops. This is the additional rank-$t+1$ entry of $\mathcal A$.

At $h=2,j=0$ both endpoints of a $Q$ state are loops. For the full test to be needed, the other two labels must be independent in the contraction on the real labels. Indeed otherwise take their nonloops as $V$ without $\alpha$, giving rank at most one, and use $q-b_\alpha\ge\lambda$. If there are no such nonloops the bound follows from (2) directly. Thus this exception puts the edge in $\mathcal B$.

It remains to examine the empty-$V$ bound when $h=1$. The only nonunit case selects three active nonloops, necessarily a $P$ state. Its right side is $2\lambda$. We have

$$
 \delta=(t+2)q-y(S)-b(O)\ge 2q-b_\beta-b(O)
$$

since $y(U)=tq+b_\beta$. If there is at most one loop, (2) suffices. Otherwise the loops are exactly the opposite two real labels and the edge belongs to $\mathcal A$.

We have thus proved that a mixed state with no unit witness at its positive maximum has a tight exceptional test of the indicated type on some side. We use both the matching and the rank of the private set in that test.

### 6.2. Removing a mixed state

Remove all possible states of the type with empty list, using Theorem 1 and §6.1. In the remainder the total mass $M$ of the other mixed type is fixed. Indeed the two totals always satisfy $M_P-M_Q=b_\alpha-b_\beta$, and one is now zero. This also holds under signed reweighting on the remaining support.

Suppose $M>0$. If some possible mixed state has a unit witness, remove it. If its maximum is $M$, remove it using the same split proof with the last degree identity to recover the mass, since it is then the only mixed state used. Suppose neither option works for any possible mixed state. We will force two perfect matchings in its list.

Take a possible mixed edge $e=uv$, writing $f=wx$ for the opposite pair. Orient the problem on the side supplying a tight exceptional test. At a maximum split the residual mixed mass is positive. We claim it uses only $f$, and on this side **both** ways of crossing $e,f$ are possible at the original target.

* For $P_e$, put $F=S+wx$. In both exceptions of type $\mathcal A$ it has rank $t+2$ and spans neither $u$ nor $v$. Indeed $w,x$ are loops after contracting $S$ at $h=1$ and form a separate parallel class at $h=2$. The residual saturates $F$ in the truncated matroid. It has room for only one element outside that set per column, so any residual mixed column uses $\alpha+wx$, with its $t$ private elements in $S$. A removed column uses $\alpha+uv$ and $t$ private elements in $S$ by equality in the private rank bound at $S$. Write the private sets as $I,J$ respectively for removed and residual columns. In the original input, $I$ and $J+wx$ are independent in the closure of $F$. They can be redistributed into two independent sets of size $t+1$ each containing one of $w,x$. If $I+w$ is independent just move $w$. Otherwise extend $I$ to a basis of that closure and symmetrically exchange $w$ from the basis $J+wx$ with a member of $I$. Indeed the fundamental circuit of $w$ is contained in $I+w$, and one member other than $w$ lies outside the span of $(J+wx)-w$, giving the exchange. Now augment the smaller set by a private element from the larger. There are at least two possible augmenting elements by the size difference, and only one label in the larger set. Append $u,v$ in either order since each is outside the closure, and include $\alpha$ in both columns.
* For $Q_e$, the exceptional set $S$ has rank $t+1$, spans $u,v$ and leaves $w,x$ independent modulo $S$. The tight full test forces the residual to use no private elements outside $S$ and each removed column to use exactly two outside. Thus residual mixed columns use $\beta+wx$ since their $t+1$ private elements form a basis of $S$. In the removed column the inside elements, including $u,v$, form another basis of the closure of $S$. Its two outside private elements form a basis modulo that closure in the truncation. Symmetrically exchange $u$ with a private element of the residual inside basis, and separately exchange $w$ with one of the removed outside elements in the contraction. Symmetric exchange follows by the same fundamental circuit argument. We now have two inside bases each containing one of $u,v$, and two outside bases each containing one of $w,x$. Combine them in either order, keeping $\beta$ on both states.

These redistributions use equal small portions of actual columns. The opposite side permits at least one crossed **edge**. Indeed take its face matroid as in §3, contracting the extra active symbol when present and deleting it otherwise. The possible pairs extendable with private elements form a complete multipartite graph on these four labels by the argument of Step 2. It contains $e,f$ in its own orientation, hence a crossing edge. Pick the corresponding cross on the first side. The two face bases can be subtracted simultaneously in small positive mass by (1). The real degrees are strictly between zero and the mass since $e,f$ occur, and the marker pattern has not changed. Hence a crossed edge is possible in the joint problem.

Every possible mixed edge therefore has its opposite possible, and some cross is possible as well. Applying the same reasoning to that cross gives a second perfect matching, contradicting the list condition. This proves that removal can continue to a remainder with no mixed state.

### 6.3. No mixed state

This last step does not use either restriction in Theorem 4. Write $a_i,m_i$ for the weights of $S_i,T_i$. We have

$$
 \sum a_i=b_\alpha=b_\beta,\qquad
 \sum m_i=q-b_\alpha,\qquad
 a_i-m_i=b_i-(q-b_\alpha).
$$

As in §4 choose the smaller weight $z_i$ of each pair, fixing the sign of the difference. Their sum is determined integrally by the first equation after subtracting the fixed offsets.

At least one state is impossible. Otherwise all eight states are possible and all six degrees are strictly fractional. On each side take its face matroid $N$ in its own orientation, with private set $U$ and active extra symbol $\alpha$. Every real triple and every $\alpha+i$ extends to a basis with private elements. Thus every real pair is independent in $N$, and the quotient by $U$ has rank at most two. To realise a $Q$ state on that side the real pair need only span the quotient. In rank two every real label is a nonloop there since $\alpha+i$ spans, and no three are parallel since every triple spans. The forbidden pairs are therefore a matching. In rank one at most two real labels are loops since every triple spans, again excluding at most a matching. Rank zero excludes none. Complement the forbidden pairs on the second side. Two matchings cannot cover all six edges, so a common $Q$ state can be subtracted in small positive mass by (1), a contradiction. This proves that at least one $z_i$ is zero.

It remains to check the private rank bounds. For each private $S$ the coefficient of $z_i$ in the summed private rank, up to constants independent of $i$, is

$$
 r_R(\alpha+i)+r_R(C-i),\qquad R=(N_{\rm input}/S)|_{C+\alpha},
$$

where $N_{\rm input}$ is the truncated matroid on that side before passing to any face and before duality. This follows by adding the two contracted ranks for $S_i,T_i$ with the private totals fixed. On the omitted side the same two terms exchange roles. For remaining cap at least two the first rank is two minus the indicator of a real loop, and the second is $r_R(C)$ minus the indicator of a coloop of $R|C$. These exceptions are disjoint. At cap one the first rank is constant and at cap zero both are constant. Consequently after the total equation every rank row is a subset bound with coefficient one up to sign.

Take a vertex with impossible states fixed to zero. At most three $z_i$ remain. Every nonconstant subset bound becomes an individual upper or lower bound using the sum. Tight bounds and the sum recover all weights integrally, keeping the originally chosen signs. Lemma 8.1 concludes the proof. $\square$

The conditions on the two lists are sufficient for this proof. A nonempty list records possible nonunit tests, not an obstruction to WUC. The argument does not assume separate fixed masses of $P$ and $Q$ while both occur. Removing one type first is what makes the signed recovery in §6.2 possible.
