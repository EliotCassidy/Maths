# Complementary maxima and the six-symbol proof

**PROVED, research draft.** The [companion, §§9–11](../../papers/common-bases.pdf#page=12) now proves Theorem B without computation. For size-$k$ sets passing selected and omitted matroid independence tests covering the ground set, four shared elements suffice for a weak unimodular cover under exclusion of $M(K_4)$ in both inputs, or strong base orderability of both final partners. This replaces the [earlier finite argument](https://github.com/EliotCassidy/Maths/blob/f652a71/integer-caratheodory-property/theory/shared6.tex) under the same hypotheses. Corollary 12.1 for arbitrarily many blocks with at most three shared elements per block and a global size constraint also has a hand proof.

**PROVED.** Lemma 9.2 gives an exact simultaneous removal test in arbitrary rank, overlap and state size. In the six-symbol proof the simultaneous step shows that one kind of doubled coefficient forces two complementary maxima at the same distribution. The other kind is handled by switching two columns on one side at a time. The induction then removes one state with integral recovery. No assertion that a pair of arbitrary maxima can be attained together is needed.

**EXACT.** [Replay](../code/joint/README.md) checks 261,120 local rank inequalities and screens 659,344 ordered pairs of candidate projections. All checks are supplementary. The [full verification guide](../../VERIFICATION.md) retains the separate finite proof and its independent calculation.

**OPEN.** Gijswijt–Regts Question 1 for arbitrary SBO pairs, arbitrary overlap under the same minor exclusion, and regular unimodular triangulability at four remain open here. The proof below and the [complete LaTeX argument](../../theory/shared6.tex) have been checked internally. They await independent review.

## 1. The induction and its lattice condition

Use the [previous report](whole_REPORT.md), §§1–4, for notation, the reduction to states and the edge case. We give the simultaneous version and the new middle argument here. A state consists of the real labels selected from $C$ and two extra indicators $\alpha,\beta$ for the lower omitted and higher selected private counts, respectively. Their degrees are integral linear expressions in the original homogenised coordinates, with the original count intervals kept fixed. Write $q$ for mass, $b$ for degrees. Locally one side uses $N=\operatorname{Tr}_{t+d}(L\oplus\mathsf F_\alpha)$ with private set $U$, private incidence $y$ and active symbols $D'=C+\alpha$. Each state $J$ uses $J'=J\cap D'$ and a private set to make a basis. Use complementary incidences and states and interchange the two marker names on the other side. The two scaled base conditions, the total $b(D)=dq$ and the symbol boxes are exact by the two truncations in Lemma 4.1.

To remove amounts $\lambda_J$ on possible states require nonnegative residual mass $p$ and symbol degrees $b'=b-\sum\lambda_J\chi^J$ in $[0,p]$. For every private $S$ and active $W$ require on each side

$$
 \sigma=q r(S\cup W)-y(S)-b(W)\ \ge\ \sum_J\lambda_J\Delta(J),
 \qquad
 \Delta(J)=r(S\cup W)-r(S\cup J')+|J'\setminus W|.
$$

Indeed $\Delta$ is the least rank slack on a state. Conversely put $h_J(S)=r(S\cup J')-|J'|$ and $g(S)=\min_W\{p r(S\cup W)-b'(W)\}$. Intersection and union of minimisers give submodularity of $g$. The tests give $y(S)\le g(S)+\sum\lambda_J h_J(S)$, with equality at the empty and full sets by the totals. Greedy optimisation gives $y\in B(g)+\sum\lambda_J B(h_J)$. The first summand is exactly the private slice of the remainder. The two sides can split independently and the removed states have direct sums of private matroids.

Select a vertex of each split. Difference maximal chains of tight sets in every summand. Together with aggregate equations these rows have full column rank, and after row signs they are bipartite incidence rows, so have a unit full-column minor. Each tight $g$ row uses a fixed attaining $W$ and is a termwise rank equality on residual columns. The other tight rows are termwise equalities on the removed columns. Hence signed integral images recover every private vector integrally once the amounts are recovered. Use the single-matroid result on the removed parts and induction on the remainder.

For each possible state consider a maximal removal and fix the vertex splits and a saturated residual representation by induction. This is legitimate since at maximum that state cannot recur and no new state can occur. It suffices to recover the mass on this support. Suppose all such choices fail. Then no box is tight after any maximum, and no active bound with coefficient one limits it. A fixed symbol before removal already reduces to the edge or three-shared-element proof by shifting the corresponding count interval or fixing the real label. Hence we need only six strictly fractional symbols with state size three.

## 2. Why a doubled coefficient constrains the complement

Write $S_i=\alpha\beta i$, $T_i=C-i$, $P_e=\alpha+e$, $Q_e=\beta+e$. The latter two are mixed. For real edge $e$ write $f=C-e$. We use the following local classification from [Lemma 11.1](../../papers/common-bases.pdf#page=16).

* In case (i) $\Delta(J)=2$ and $\Delta(I)\ge |I\cap J|-1$ on every triple.
* In case (ii) $J$ is mixed on $e$, private contraction gives the pairing $e|f$, and $\Delta(I)>0$ when $I$ uses more of $e$ than of $f$. Moreover $q r_L(S)-y(S)<b(C)/2$ on the blocking side. Hence only one such matching per side is available, by the hand pairing lemma.

For the classification include all contracted loops $O$ in $W$ and close among nonloops. Write $V=W-O$, $a=|J'-O|$, $j=r_{N/S}(J')$, $c=r_{N/S}(V)$ and $l=|J'\cap V|$. The coefficient is $c+a-j-l$. The empty-$V$ bound plus boxes handles independent $V$ and $c\ge3$. At full rank $c=h=t+3-r_N(S)$ take all active symbols. For $c<h$ drop $\alpha$ from $V$, using its box. The remaining possibilities are as follows.

- Empty $V$ needs three parallel selected nonloops for a nonunit coefficient. This gives (i) for $T_i$. For $P_e$ it needs $h=1$ and both opposite labels loops, since with at most one loop the private total gives $\delta\ge2q-b_\beta-b(O)\ge2\lambda$ after subtracting loop degrees.
- At full rank at most two, only $h=2,j=0$ can matter. A dependent set of at least three nonloops requires $Q_e$, both endpoints loops, with $\alpha$ and the two opposite labels outside. If the opposite pair is parallel, its rank-one test and the marker box suffice. Otherwise this is (i).
- At $c=2<h$ a dependent real set has size at least three. For $S_i$ a nonunit test must use the opposite real triple and gives (i). For mixed states one selected label lies in the set and a nonunit coefficient requires two parallel endpoints, so close by both. For $T_i$ at least two lie in the set and nullity two again allows closure.
- At $c=1<h$ only mixed states can require a new test, with the whole opposite pair in $V$ and both chosen real endpoints outside its closure. If the cap itself causes the loss for $P_e$ at $h=2$, this is (i). Otherwise there are two parallel pairs. The tight equality gives $q r_L(S)-y(S)=2\lambda+b(f)-q<\min(q,b(C)-q)$ by strict residual boxes. This gives (ii).

For mixed states of kind (i), $P_e$ has a tight flat bound on $F=S\cup f$ of rank $t+2$ spanning neither endpoint, and $Q_e$ has a tight full bound with $S$ of rank $t+1$ spanning $e$ and leaving $f$ independent modulo $S$. The three selected symbols in the former case are outside the hyperplane. In the latter the quotient rank is bounded by the number of symbols outside $Q_e$. These give the asserted overlap inequality.

Now put $\bar J=D-J$. We have

$$
 b(J)-q=2m_J-m_{\bar J}+\sum_{|I\cap J|=2}m_I .
$$

In (i) the rank bound gives $m_{\bar J}\le \sigma-b(J)+q$. At maximum of $J$, every remaining column has zero slack on this row and meets $J$ at most once. Thus equality holds and both maxima occur together. If $\bar J$ is possible and has (i), every further triple would meet each half at most once, impossible. If it has (ii), $J$ is mixed and the two tight rows allow only crossings of the other type apart from the complementary pair. The extra symbol of $J$ recovers its mass. Hence $\bar J$ is impossible, and every residual triple meets $J$ exactly once.

## 3. Projecting the faces

Let $N_0$ be the matroid of the minimal face on one side. Greedy optimisation gives a direct sum of minors along weight levels. In the summand containing $\alpha$, that symbol is free because of the original truncation. Add $\beta$ freely in the span of $U$, obtaining $N^+$. On $D$ use rank

$$
 \rho(X)=\min\{r_{N^+}(X),r_{N^+}(X\cup U)-t\}.
$$

Submodularity for mixed terms follows by applying it to $X,Y\cup U$ and using monotonicity on the intersection. The empty rank is zero and full rank three by the two positive marker choices. A triple is a basis exactly when its active part is independent in $N_0$ and spans $N_0/U$. Take this matroid on the first side and the renamed dual on the second. Their common bases are exactly the possible states, since any two such face bases can be subtracted simultaneously in small positive mass.

In (i), $\bar J$ is a circuit-hyperplane on the obstructing side. The bound excluding it applies to that side alone. Indeed a face extension could be used in positive mass there by subtracting a small part and imposing the private count interval by partition caps. Every pair of $\bar J$ occurs in the remainder since each member is omitted somewhere. Each outside label appears with a pair, so none is on the line. This property dualises with complementation.

Two facts will be useful.

1. If one side has both circuit-hyperplanes $T_i,S_j$ with $i\ne j$, it admits all mixed states. Use local orientation and write $T_i=jkl$. In $N_0$ this is a circuit since every pair spans the quotient, by extending with $\beta$. All real pairs are independent. The pair $\alpha,j$ is independent but fails to span the quotient, while $\alpha,z$ and $j,z$ span for every other real $z$. In quotient rank two, $\alpha,j$ are parallel nonloops in one summand. The circuit puts $k,l$ there too, contradicting freeness of $\alpha$ after contraction, since it has a parallel mate but spans rank two with $k$. In quotient rank one, $\alpha,j$ are loops. The private set spans the summand of $\alpha$, so $i,k,l$ are outside it and $j$ is outside by the circuit. Every real pair spans the quotient and is independent with $\alpha$.
2. At a maximum with (ii), if only mixed states on two matchings occur, both edges of the second matching have positive mass. Otherwise an endpoint recovers the chosen amount, since the rank test excludes the other type on the same edge. On the obstructing side switch equal portions of these two edges by [Lemma 10.1](../../papers/common-bases.pdf#page=15), treating the local $\alpha$ as private. This keeps both marker totals. The switched columns must still attain the residual rank, excluding the matching of $e$. Thus this side admits both edges of the third matching in some types.

## 4. Excluding unmixed states

At a maximum of $S_i$, some $T_j$ with $j\ne i$ must still contain $i$. The reverse holds by complementation. The two index sets are disjoint. Two lines of the same kind cannot occur on one side because they would share an independent pair. Two possible $S_i$ thus force the remaining two $T_j$ on both sides, and conversely. Two of each kind require both kinds of lines on each side, hence all mixed states by fact 1. Each has a possible complement, forcing (ii) on three matchings although there are only two sides.

In the one-of-each case write $S_i,T_j$ for the two states and $k,l$ for the remaining labels. The line $T_i$ forces $T_k,T_l$ on its side. On the other side $ijk,ijl$ are dependent but $ikl$ is independent, so $j$ is parallel to $i$. The line $S_j$ must therefore be on the first side too. This gives all mixed states on that side. The other side lacks $S_k,S_l$, so $k,l$ lie on the line of $\alpha,\beta$, with $i,j$ parallel outside. The possible real edges are exactly $ik,il,jk,jl$ in at least one type each. For $ik$ and $il$ the complementary triples are possible on the first side and cannot be flats on the second, since they contain $j$ without $i$. Thus each needs (ii), necessarily on different sides. At either maximum the two unmixed states are excluded by (ii). Fact 2 would force the side with $i,j$ parallel to admit the missing matching, impossible.

## 5. Mixed states

Suppose (i) holds on the first side for a mixed state on $e=uv$, with $f=wx$. Orient locally on that side. In the remainder the same type must occur on $f$ and the other type on crossing edges covering all four labels, by the strict boxes and the one-symbol intersection rule. The complementary line on the first side forces $T_u,T_v,S_w,S_x$. All are therefore absent on the second. There $w,x$ span $u,v$ and the markers are parallel, since if independent their line would contain $w,x$ despite a marker extending that pair. Thus this second projection is a rank-two matroid on $C$ plus parallel markers.

That side cannot give a tight obstruction at any maximum. In its own orientation every real triple contains an extendable pair, since two disjoint pairs occur. This pair spans the quotient as it extends with the local $\beta$. Hence the real restriction of the face has rank two, since an independent triple would itself be feasible. Private choices depend only on type. Any distribution on its rank-two bases with the required degrees can take the prescribed type totals freely. At a maximum, on this side alone the state mass could increase unless a box or a rank-two class bound stops it. A stopping class is disjoint from the chosen pair, so subtracting its degree from $q$ recovers the amount. Thus no test on this side can be tight with positive coefficient under the failure assumption.

On the first side both crosses of $e,f$ in the original type are available.

* For $P_e$, the removed and residual private sets $I,J$ of this type lie in $S$ by tightness. In the span of $F$ redistribute $I,J+wx$ into independent sets of size $t+1$ with one label each. Move $w$ if possible. Otherwise extend $I$ to a basis of that span and symmetrically exchange $w$ with a member of $I$, using its fundamental circuit in $I+w$. Augment by a private element from the larger set, since at least two elements augment and only one is a label. Append $u,v$ in either order and restore $\alpha$.
* For $Q_e$ the two bases have inside parts spanning $S$ and outside pairs forming bases modulo $S$, by the tight full test. The removed inside basis contains $u,v$, and the residual outside basis is $w,x$. Symmetrically exchange one label inside and one outside with private elements. Recombine the inside and outside bases either way.

The second side allows both types on any allowed edge. The crossing edges of the other type cover both parts of a two-by-two bipartite graph, hence contain a perfect matching. Both types on this crossing matching are now possible jointly. Their complements are possible so they need (ii) on the first side. This rules out (ii) there on $e|f$.

For $P_e$, the tight equality reads $2\lambda=b(P_e)-q+y(U-S)$. Its left side equals $b(P_e)-q$ by absence of the complement and of neighbours at maximum. All positive private elements are in $S$, so a private contraction cannot make an endpoint outside the span of $F$ parallel to one inside. For $Q_e$, the possible $Q_f$ must also have (i) on the first side. The two triples $\alpha+e,\alpha+f$ are therefore circuit-hyperplanes. Each is a circuit in $N_0$ since its real pair spans the quotient and every pair in the triple is independent. Freeness puts both circuits in a rank-two summand containing $\alpha$, excluding the required crosses with $\alpha$.

## 6. The last two matchings

All remaining states require (ii). One matching alone gives recovery from an endpoint. With two matchings, distinct sides supply the two obstructions, and fact 2 forces both sides to allow a switch onto the missing matching $14|23$. Since no type is common on either missing edge, the sides allow exactly opposite types there. All real pairs are independent in each projection.

If a switch uses the same type twice, one local side allows both $Q$ states of that matching but neither $P$. Both real pairs span the quotient, hence adjoining $\alpha$ makes each dependent in $N_0$. The resulting circuits through the free symbol force rank one or two in its summand. Rank one contradicts independence of real pairs, and rank two excludes every $P$.

Otherwise both local sides allow $P_{14},Q_{23}$ and exclude $Q_{14},P_{23}$ after relabelling. In each projection $C$ has rank three since $\alpha$ is spanned by $23$ and extends $14$. At least three $T_i$ are bases, as any two real triples share an independent pair. The markers are independent and their line contains at most one element of each of $14,23$. Thus at least two $S_i$ are bases. A local $S_i$ meets a local $T_i$ across the two sides, giving a possible unmixed state. This contradiction proves the induction.

The only use of minor exclusion is the pairing lemma, also used in the one-sided switch. The extra free shared element in the block corollary prevents any pairing, including after adjoining the private marker. The opposite-pair control has an $M(K_4)$ partner and fails the required switch condition. The C10P control has no such matroid presentation in this argument. Neither illustrates a counterexample to the SBO question.
