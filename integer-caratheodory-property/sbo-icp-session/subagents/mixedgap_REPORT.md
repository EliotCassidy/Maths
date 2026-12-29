# Compatible bounds without the mixed gap conditions

## Summary

- **PROVED with computer-assisted base cases, Theorem 21.** Remove all extra gap and labelling hypotheses of [Theorem 19](pavingnode_REPORT.md). One exceptional SBO node with any compatible list of rank bounds works among Proposition 17 partners, in arbitrary rank and size. This includes mixed gap zero, deep rows and the example of Theorem 20 without its individual tree.
- **OPEN.** Arbitrary SBO nodes need not have compatible bounds. The [paired reduction](nodecube_REPORT.md#1-theorem-15) still leaves the general SBO question open. These are internal research results.

## 1. Statement

Use the presentations of [Theorem C](coning_REPORT.md#2-presentations), with one exceptional SBO node N and all other nodes as in [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes). As in Theorem 19 suppose B(N) is given on E by the rank-r slice of the unit box and integral rows (discard vacuous rows)

    y(J) ≤ a_J,    j(J,L) = a_J+a_L−r−|J ∩ L| ≥ 0   (J ≠ L).

**Theorem 21.** Under just these assumptions the presentations have WUC and affine ICP in every degree. In particular such a node works against any gammoid. We do not require a positive gap for any pair of rows, even when both rank deficits and both size excesses are at least two.

On deletion remove the point from each row, and on contraction also reduce rank by one and reduce capacities of containing rows by one. Neither deficit nor excess increases and gaps never decrease. Complementation sends each J to E−J with capacity |E−J|−r+a_J and preserves slacks on complementary points. The proof uses complementation locally, without requiring any new hypothesis on the partners.

## 2. Reduction to a colored square

We use [§§1–3 of the previous proof](pavingnode_REPORT.md#1-statement-and-reduction), which require only compatibility after the statement of the old sufficient condition. Here are the details of the reduction relevant below. Write f_J(y) = a_J−y(J). On the rank slice

    f_J(y)+f_L(y) = j(J,L)+(1−y)(J ∩ L)+y(E−(J ∪ L)).       (1)

Consequently at a tight row the remaining rows are automatic. A violating r-set violates just one row, and adjacent violating sets violate the same row. Adjacency means a single exchange.

Induct as there on the positive partner levels, exceptional size and common face dimension. A tight exceptional row becomes two uniform nodes, a fixed coordinate gives a minor, and level-zero substitutions use projection from a vertex of the fibre. Use §8 below for size at most eight. We can assume all exceptional coordinates and rows are interior. Write x for the lifted target, s for its smallest positive literal and g for a literal attaining it. Thus 0 < s ≤ 1/2. Replace N by a uniform node, retaining the other face constraints. The traces on E with g = 1 are bases of a matroid P by the strong-ordering path argument of the previous proof. A trace with g = 0 differs by at most one exchange from a P-base. In a convex representation of x by common bases the g = 1 mass is s.

Call a P-base allowed if it satisfies N. Put δ_J = f_J(x). By (1), δ_J+δ_L ≥ s(f_J(v)+f_L(v)) for every r-set v. Unless single-vertex recovery applies, each allowed v has a unique color H with

    δ_H < s f_H(v),   f_H(v) ≥ 2.

By the [asymmetric two-vertex argument](pavingnode_REPORT.md#3-a-unit-change-in-just-one-of-the-two-rows-suffices), unless recovery applies, differently colored traces of colors H,K satisfy

    f_H(v)−f_H(w) ≥ 2,    f_K(w)−f_K(v) ≥ 2.                 (2)

In particular adjacent allowed bases have the same color. At distance two both drops in (2) are exactly two.

We will use the following parity exclusion even on cubes lying only in the rank slice. Four alternate allowed N-transversals of three switches with all four others forbidden are impossible. Contract the common part and delete unused elements. The four bases average to all halves, also in the partition matroid on the three pairs, but no complementary transversals are bases. This contradicts IDP for two SBO matroids, since the minor and the partition matroid are SBO.

## 3. Start at minimum height

Choose an allowed v of minimum blocking height b, with color H. A switch c → z at v in P is improving if c ∉ H and z ∈ H. All improving singles are forbidden, since an allowed neighbor would still be colored H with smaller height. Group the improving edges by the violated row S, tight at v. For each group its two endpoint sets lie respectively in

    A_S = v−(H ∪ S),      B_S = (H ∩ S)−v,
    |A_S|+|B_S| = b−j(H,S).                                 (3)

For distinct groups the left sets are disjoint, as are the right sets, by (1) at two tight rows. No P exchange crosses between groups on these endpoints, since it would be improving and could belong to no group.

**There is a matching of at least b improving edges.** By the bipartite matching theorem take a vertex cover C of size equal to the maximum matching. For any P-base D, use the strong path cube to pair v−D with D−v by exchanges at v. Its gain on H over v is at most the number of cover coordinates differing from v. For a trace one switch away, the same bound holds with an extra one, measured on the trace itself. Indeed discard the paired exchanges whose removed or added endpoints were undone. The remaining pairs still have their endpoints changed. If two pairs were broken, their two remaining endpoints make just one additional pair. If no pair was broken there is just the new exchange, and if one was broken there is at most one replacement pair. Averaging gives

    b(1−s) < x(H)−v(H) ≤ (|C|+1)(1−s).

This proves the claim. Each group matches at most b/2 edges by (3), so there are at least two.

One edge from each of any number of distinct groups can be switched independently in P. Indeed on these endpoints the fundamental exchange graph is a matching. After contracting the unchanged part, each added point is parallel to its mate by its fundamental circuit. Every double from distinct groups is allowed by adjacency to two different violations. Its color differs from H by minimality of b.

Among **all** differently colored distance-two pairs with first height b choose one with second height d as small as possible. Denote it again by v,w with colors H,K. The two switches are improving by (2), and their singles must violate distinct rows (otherwise the double also violates that row). Write

    v = R+a₁+a₂,    w = R+b₁+b₂.

Here and below + adjoins a point. Use the switches of a P-cube. The singles violate S,T respectively. Both rows are tight at v,w, with j(S,T) = 0. S contains b₁,a₂ but neither a₁ nor b₂, and T has the reverse pattern. Both containments R ⊆ S ∪ T and S ∩ T ⊆ R follow from (1). The a's are in K−H and b's in H−K.

## 4. Translating the square

Write I = H ∩ K and O = E−(H ∪ K). Consider any third switch c → z with c in R and z outside v ∪ w extending this square to a P-cube. Use primes for translated corners.

1. If both translated singles are forbidden, they still violate S,T respectively. Then v′,w′ are allowed and inherit H,K. Their height sum cannot decrease. Indeed the changes in the two heights are each at least −1, the first cannot decrease, and if it stays constant the second cannot decrease by choice of d. Thus one cannot enter I from outside I or leave O for outside O.
2. If a translated single is allowed, at most one of v′,w′ is allowed, by adjacency. If only w′ is allowed, the allowed single upstairs has color K. Comparing it with v by (2) forces c in K−H and z in H−K. If only v′ is allowed the reverse holds.
3. It remains to consider both diagonals upstairs forbidden. If both singles upstairs are allowed, parity excludes the cube. Otherwise just one single stays forbidden, say the S single. Both diagonals upstairs then violate S, so c ∉ S and z ∈ S. In particular this is an improving switch for H if either endpoint is in I or O. To see this, the allowed translated T single cannot have color H or K in that event, by comparison with the opposite bottom diagonal as in case 2. Comparing it with both diagonals now forces c in O and z in I. The new improving edge belongs to group S.

Suppose this last possibility with a neutral endpoint (in I or O) occurs. The cube has three allowed corners, namely v,w and the translated T single. Regard the bottom T single as origin. The three allowed corners are the three unit vectors, all doubles violate S, and the triple violates S by two. For each unit vector its color has height at least four there. Indeed the two comparisons (2) force a drop of three to the opposite corner, which violates S and therefore has slack at least one on that color by (1).

There can be no third improving group in this case. With one edge from each of S,T and a third group, all three doubles have the same color. The triple must be allowed by parity and joins them. Repeat with the new S edge in place of the old one. The two triples share the double from T and the third group, forcing w and the translated T single to have the same color, a contradiction.

We next show that this last possibility with a neutral endpoint is necessary.

## 5. Counting when the third color is absent

Assume no cube of case 3 with a neutral endpoint. We claim

    rank_P(I) = |I ∩ R|,      |D ∩ O| ≥ |O ∩ R| for every P-base D.

In P/R the two pairs aᵢ,bᵢ are parallel. A base R+aᵢ+bᵢ would be adjacent to both diagonals, so could not be allowed, yet also adjacent to both different violations. If z in I−R were a nonloop of P/R, it would be independent with one parallel pair, say the second. The two P-bases R+z+a₂ and R+z+b₂ cannot be allowed. The first would inherit H from v but fail the H drop against w, and similarly for the second. Yet they are adjacent and each touches a different forbidden single. Thus z is spanned by R. Every c other than z in its fundamental circuit gives a replacement preserving the span of R and so extending the square. By §4 we must have c in I. This proves the rank assertion including loops. Apply it in the complement to get the O assertion. Complementing the square and the rows preserves all height comparisons and the selection rule.

Write i = |I−R|, o = |O ∩ R| and j = j(H,K). Then

    b+d = j+i+o+2,      δ_H+δ_K = j+(1−x)(I)+x(O).

In particular x(I) ≤ |I ∩ R|+1−s and x(O) ≥ o−1+s by the one-switch property. Thus (1−x)(I) is at least both is and i−1+s, and likewise x(O) is at least both os and o−1+s. Consequently

    [j+(i−1)₊+(o−1)₊](1−s) < 2s.                             (4)

The bracket is zero or one. If zero then i = o = 1, j = 0 and b = d = 2. In N alone switch the point of O ∩ R to the point of I−R. The translated v,w violate K,H respectively, so both translated singles are allowed by adjacency. This violates parity.

Thus s > 1/3 and b+d ≤ 5. Since b ≤ d, b = 2. Interchange the names of the two ends for the rest of this paragraph and the next, so **K has height two at w**. Then K is tight at v, as are S,T. Every c in R−K belongs to both S,T by (1). No switch of such c can extend the square. Both singles cannot stay forbidden since z is outside S ∩ T. Neither diagonal upstairs can violate S or T, so two forbidden diagonals would force parity. In case 2, w′ allowed would require c in K. The other direction requires z in K, which would make v′ violate K.

In fact every such c is fixed present in P. In the complemented square it is exterior and lies in neither complemented S nor complemented T. If a nonloop after contracting the common part, it could replace one parallel pair as in the first paragraph. Both resulting bases must be allowed, since each touches a forbidden single but adding c to a tight diagonal cannot violate that single's row. They would connect different colors. Thus it is spanned by the dual common part, and any nontrivial fundamental circuit would give a forbidden extending switch. This proves fixed presence. By complementation K−(v ∪ w) is fixed absent. The two fixed sets have sizes r−a_K and |K|−a_K. Each size is at most one since every point deviates with mass at least s and the total deviation on either set is at most 1−s. Hence |K| = r and a_K = r−1. Now

    r−1−2s < x(K) ≤ r(1−s)

implies r ≤ 4, and dually the corank is at most four. This is covered by §8. This part of the proof does not need fixed membership for every neutral point.

## 6. The two groups

Return to the original minimum-height orientation. By §§4–5 there are exactly two improving groups S,T and b ≥ 4. By (3) and the matching bound, b is even. Each of A_S,B_S,A_T,B_T has size b/2, both gaps with H are zero, and we can fix a perfect matching within each group. Write A for the combined left sets, B for the combined right sets. For now the group graphs could have additional edges. Partition the remaining points into

    V₀ = (v−H)−A,    U₀ = (H−v)−B,    F₀ = v ∩ H,    G₀ = E−(v ∪ H).

V₀ lies in S ∩ T and U₀ outside S ∪ T. On every matching pair S and T have opposite orientations, by tightness and (1).

**Every point of V₀ is fixed present and every point of U₀ fixed absent in P.** Indeed a P exchange c → z removing c in V₀ must have z outside H. It extends the square of any one improving edge per group. To see the simultaneous exchanges, contract the common part outside these three switches. Neither improving right endpoint can replace c, so the two are parallel to their respective mates in the contraction. The replacement by z therefore works with either choice on both pairs. At least one translated single is allowed since c belongs to S ∩ T and z does not. Two forbidden translated diagonals are impossible as in §5. Exactly one is impossible by §4 case 2 since H is unchanged. This argument uses no minimization of d. Duality handles U₀.

Let t = (1−x)(V₀), u = x(U₀), h = (1−x)(F₀), k = x(G₀). Then

    t,u ≤ 1−s,     t > k,     u > h.                          (5)

Indeed the gain on H exceeds b(1−s), and it can be written either as losses on A plus t−k or gains on B plus u−h. In particular V₀,U₀ are nonempty.

**Consider any matched double**, with one edge of each group. Reuse w,K,d for that double, its color and height, without minimizing d. The two chosen edges are reversed for K, meaning that K takes the left endpoint instead of the right. On every other matching edge K takes exactly one endpoint. Indeed replace the chosen edge in its group by this other edge. If the new double has the same color K, comparison with v forces reversal on the new edge. Otherwise comparison with w forces K to take the right endpoint on the new edge. Let m ≥ 2 count reversed pairs.

For any block of coordinates measure the gain for row J from a base D by half the sum of the changes x−D on J minus half the sum of those changes off J, restricted to the block. This is additive over blocks and equals x(J)−D(J) on the whole ground set since both points have equal total. Write e_J for this contribution outside the matched pairs. It is the same from v and w. By (5)

    e_H = (t+u−h−k)/2 > 0,    e_K ≤ (t+u+h+k)/2,
    e_H+e_K ≤ 2(1−s).                                         (6)

On a matched pair, when the row takes the endpoint absent from the base, the contribution is at most 1−s. When it takes the endpoint present it is at most −s.

Summing the gains for H from v and K from w, each of the two switched pairs contributes exactly one (opposite choices of both row and base). Each of the m−2 other reversed pairs contributes zero. The rest contribute at most 2(1−s) apiece. Strict blocking therefore gives

    2(1−s) ≥ e_H+e_K > (d−b)(1−s)+2(1−2s)+2(m−2)(1−s).       (7)

Thus m = 2 and d is b or b+1. In the latter case s > 1/3. There are no extra edges within either group. For example a cross edge between two matched edges, used with a fixed edge of the other group, gives a double adjacent to both corresponding matched doubles. These would have the same color, contradicting m = 2. Therefore all b matching switches are independent in P by the fundamental circuit argument of §3.

**There must be a step of height b+1**, possibly after changing the initial minimum vertex. For if all these doubles have height b, then at each such double the same b switches, reoriented there, are improving for its color since m = 2. The two groups on these switches still come from S,T since the double is tight at both and half its choices lie on each side. The entire reasoning of this section applies again, using this matching. In detail the b improving edges already fill the endpoint bounds in (3) for S,T, and any third group would contradict §4 as follows. The double and its predecessor are both of minimum height, so they minimize both heights for §§4–5. Those sections force exactly two groups there. Continue on the graph of balanced choices (b/2 in S), connected by interchanging a choice in S with a choice in T.

Every balanced choice is allowed, since it is tight on S and T. If no higher step occurs, every balanced choice has a blocking row of height b taking precisely the opposite matched endpoints. Compare two complementary balanced choices. Summing the gains as in (7), the active pairs contribute b, and each outside gain is at most 1−s by (5) for its own minimum vertex. Thus b(1−2s) < 2(1−s), forcing s > 1/3. By fixed membership and the one-switch bound there can now be just one fixed present and one fixed absent point in P. So V₀ = {V}, U₀ = {U} are the same for every balanced choice.

Contract F₀ and delete G₀ in N. Use the b pairs and the pair V,U. The all-halves point is in this minor. To see it, first average two opposite balanced choices retaining V. Both S,T are tight. Any row that can gain when moving half a unit from V to U already has slack at least 1/2. Otherwise it is tight at both choices by integrality. By (1) with S and T it then contains no matched endpoint (the intersections must be present at both choices), yet must contain the selected endpoints outside S. This is impossible. The all-halves point is also in the pair partition matroid. IDP would give complementary transversals. The one containing V has to be balanced by S,T. Its opposite violates the blocking row of that balanced choice, by b gains on the matching and one more on V → U. This contradiction proves the assertion.

Finally at a higher step s > 1/3, and (5) gives one V, one U and at most one point in each of F₀,G₀. Since the matched contribution for K from w is at most b(1−s), its outside gain exceeds 1−s. Here one must also use the **ordinary** gain and the loss expressions separately. The b active additions contribute at most b(1−s), as do the b active losses. Hence K must contain both U and a point G of G₀, and exclude both V and a point F of F₀. We have obtained the following necessary pattern, relabelling at this step.

* For some even b ≥ 4, rank and corank are both b+2. The ground set consists of b pairs and four more points V,U,F,G. Choose one point of each pair, forming A, and denote their mates by B.
* Two rows S,T of gap zero contain V, omit U and on every pair select opposite members. Exactly b/2 members of A are in each row. Both rows are tight at v = A ∪ {V,F}. In particular both have rank deficit and size excess at least b/2.
* A row H of capacity b+1 equals B ∪ {U,F}. Switch one pair of each orientation from v to get w. A row K of capacity b+1 equals E−w. In particular j(H,K) = 1. Neither S nor T can contain G without containing F.

Indeed the rank and corank follow from the four singleton sets. On each matched pair K takes the endpoint absent from w by m = 2. H has height b at v and K height b+1 at w. The capacities follow from their memberships. Compatibility of K with S,T gives the condition on G, since for either J = S,T the gap j(K,J) equals the indicator of F in J minus the indicator of G in J.

## 7. The higher step cannot occur

We retain the higher step and the notation at the end of §6. Rank and corank are b+2, s > 1/3 and b ≥ 4. In P the only fixed points are V (present) and U (absent), since the combined deviation of all fixed points of either kind is at most 1−s.

### 7.1 Every minimum trace has two groups

Take **any** minimum trace D of color L. If there are three or more improving groups, all doubles from distinct groups have the same color. Indeed any triangle of three different groups gives three doubles joined through the allowed triple, as in §4. These triangles link all doubles, even when changing the chosen edge within a group (use the same two other groups).

Take b disjoint improving edges by §3. Choose two of them in different groups to get a double with color J. By (2) and the common color of doubles, J takes the left endpoint and L the right on all b edges. In the sum of the gains for L from D and J from the double, these b pairs contribute just two by the signed count of §6. Each of the four other points contributes at most 1−s to the sum. This would give

    2b(1−s) < 2+4(1−s),

impossible for b ≥ 4 and s ≤ 1/2. So there are exactly two groups. Equations (3) and (5) and the fixed membership argument of §6 apply without any secondary minimization. The two fixed sets there must be {V} and {U}. Consequently |D ∩ L| = 1 and |(E−D)−L| = 1, since rank and corank are b+2.

**Two minimum traces cannot have distance at least b.** For each, the ordinary gain on its color satisfies

    b(1−s) < x(L)−D(L) ≤ x(E−D)−2s.

Indeed one omitted outside point and one included inside point each cost at least s. For two such traces D,D′ at distance at least b, their intersection and the complement of their union have equal size at most two. Thus the sum of the gains is at most

    b+2+2(1−2s)−4s = b+4(1−2s) ≤ 2b(1−s),

a contradiction.

### 7.2 A further independent switch

Index the active pairs by aᵢ in A and bᵢ in B. In the fundamental exchange graph of P at v the only possible edges other than the b matched ones are

    F → bᵢ,     aᵢ → G,     F → G.

In the first two kinds the exchanged points have **identical membership in S,T**. To prove this, choose a square with one edge of each group avoiding index i (each has size at least two). The exchange extends it to a P-cube. For F → bᵢ, after contracting the unchanged part, bᵢ is parallel to F since aᵢ was contracted. For aᵢ → G the two square mates are parallel to their left endpoints since neither can replace aᵢ. These facts give all the required bases.

If a translated single were allowed, its H slack would be b−1, since the extending switch preserves the H count. It cannot have color H by minimality or any other color by (2) against v. Hence both translated singles stay forbidden and the translated diagonals are allowed. Since S,T are tight on the bottom diagonals, both row counts are unchanged by this switch. This proves identical membership.

In particular no index i supports both kinds of edge. Indeed F would have the membership of bᵢ and G that of aᵢ, violating the containment condition at the end of §6.

**The edge F → G exists.** Otherwise take the block C consisting of F and both endpoints of all pairs indexed by edges F → bᵢ. There is no fundamental edge across this cut. Thus every P-base has exactly |C ∩ v| points in C, since on either side all points are spanned by the v points there. Adding the fixed point V gives the same constancy on C ∪ {V}. The one-switch bound now gives, with I₀ the indices used in C,

    h+t + Σ_{i in I₀} (1−x(aᵢ)−x(bᵢ)) ≤ 1−s.

So the sum over I₀ of the nonnegative deficiencies (1−s)−(1−x(aᵢ)) is at least h+t−(1−s), using x(bᵢ) ≤ 1−s. But their sum over **all** indices is strictly less than t−k by the ordinary loss expression for the gain on H. Hence h+k < 1−s, impossible since h,k ≥ s > 1/3.

This new switch can be made simultaneously with any subset of the b switches. Here is the elementary matroid fact being used. If the fundamental exchange graph on chosen left and right endpoints has a unique perfect matching, switching them all gives a base. Contract all other base points. A right vertex of degree one is parallel to its mate, and we can contract that mate and proceed on the reduced matching. Such a vertex exists because otherwise following nonmatching edges and matching edges alternately produces an alternating cycle. The restricted fundamental supports after contraction are obtained by dropping contracted base points. In our case an alternating cycle would require both F → bᵢ and aᵢ → G for the same index, already excluded.

### 7.3 The two possible row changes

Write primes for F → G. It never increases the count on S or T.

If it preserves both counts, switch **all b** matched pairs at v. Both this trace and its prime are tight on S,T and hence allowed. Being adjacent they have the same color. Their heights are at most b+1, the largest nonvacuous capacity. They cannot both have height b+1. That would require a row of size at least b+2 disjoint from their union of size b+3 in a ground set of size 2b+4. Thus one is minimum and is at distance at least b from v, contradicting §7.1.

Otherwise suppose the count on S decreases. Choose any improving edge i of group S. Its translated single Y is tight on S, so is allowed. Its H slack is b (one gain and one loss). By (2) against v its color is H. Thus Y is minimum.

For every edge j of group T, the double on i,j is allowed and has color different from H. Its prime is adjacent to both that double and Y, hence is forbidden. If T were unchanged the prime would be tight on T. Thus T decreases too. In particular F belongs to both S,T and G to neither.

The forbidden primes of these doubles violate **distinct** rows as j varies. Indeed such a row is tight on the unprimed double, omits F and contains G. By (1) with S and T it must contain every selected active endpoint of the double (each lies outside one of S,T) and no unselected active endpoint (each lies in one of S,T). The selected sets differ for different j. None of these rows is S. At Y the switch back from G to F is improving and violates S. Each switch j is also improving and leads to its own forbidden prime. This gives at least 1+b/2 ≥ 3 improving groups at a minimum trace, contradicting §7.1.

The higher step is impossible in both cases. This finishes the induction subject to the small cases below. ∎

## 8. Exact finite part and scope

**COMPUTER-ASSISTED.** Use the interior test and single-ray implication in [Theorem 12](onenode_REPORT.md) as in [Theorem 18 §6](pavingnode_REPORT.md#6-the-finite-part). The [replay](../code/mixedgap/README.md) regenerates all connected SBO types in (size,rank) = (6,3), (7,3), (8,3), (8,4). The independent integer checker accepted respectively 14, 46, 153, 449 types with 20, 196, 1,967, 94,767 proof-tree nodes. Duality covers the other orientations. Rank or corank at most two gives a gammoid. A disconnected node of size at most eight has at most one component of rank and corank both at least three. Split off the other components as gammoids and use the same test on the remaining connected component. No nine-point enumeration is used here.

**Limits.** The proof uses the SBO pair IDP theorem twice, including to exclude the six-element parity configuration of M(K₄) against opposite pairs. C10P is excluded by the projected facet obstruction of [Lemma H](alln_REPORT.md). For general exceptional nodes the uniqueness of the blocking row and the disjoint endpoint sets in (3) can both fail. The proof does not give a single removable vertex in all cases. It uses two-vertex recovery in (2).
