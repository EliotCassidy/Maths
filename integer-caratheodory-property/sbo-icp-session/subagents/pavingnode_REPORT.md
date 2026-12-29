# A paving node in every rank, and compatible rank bounds beyond paving

## Summary

- **PROVED with computer-assisted base cases, Theorem 18.** In [Theorem 16 and Proposition 17](nodecube_REPORT.md), replace the one sparse paving SBO node by **any paving SBO matroid or its dual**, of any size. The other nodes may be gammoid-covered, P7, P7*, or any nodes meeting the recursive test of Proposition 17. The conclusion is WUC and affine ICP in every degree, for every labelling. In particular every paving SBO matroid works against every gammoid.
- **PROVED with computer-assisted base cases, Theorem 19.** The exceptional SBO node can more generally have the compatible rank bounds of §1, allowing short circuits and large hyperplanes simultaneously. For bounds satisfying (1) alone, §§2–4 still force a square with two different forbidden rows if both removal steps fail.
- **EXACT.** A ten-element, rank-five, split-rigid example has a P7 minor and no product separation. Neither it nor its dual is paving. It is handled separately by Theorem 20. Two SBO checks and the paired encoding are in [the replay](../code/pavingnode/README.md).
- **OPEN.** Arbitrary SBO nodes and hence, by [Theorem 15](nodecube_REPORT.md#1-theorem-15), WUC for all SBO pairs. The argument does not prove general ICP or give a counterexample. These results have internal checks only.

## 1. Statement and reduction

Use the [presentations and projection lemma](coning_REPORT.md#2-presentations) of Theorem C. Throughout, the other nodes are those allowed in Proposition 17. Only their SBO property, their single-vertex recovery step and the two-base cell condition are used.

**Theorem 19.** Suppose the exceptional node N is SBO of rank r on E and B(N) is given by the unit box, y(E) = r and a list of rank bounds y(S) ≤ a_S. Discard vacuous rows. Require for all distinct rows S,T that

    j(S,T) := a_S + a_T − r − |S ∩ T| ≥ 0.                    (1)

Give each row one of three labels.

- H requires a_S = r−1.
- C requires |S| = a_S+1.
- D has no size condition, but j(S,T) ≥ 2 for every other row T.

For a pair labelled H and C require j(S,T) ≥ 2. A row eligible for both labels may use either, consistently throughout the list. Under these assumptions the pair in the two presentations has WUC and affine ICP in every degree.

**Theorem 18 follows from Theorem 19.** In a paving matroid all sets of size below r are independent. Every larger nonspanning set is contained in a hyperplane. Distinct hyperplanes intersect in at most r−2 elements, so one uses only H rows. Duality exchanges H and C by passing to complements with new capacities |E−S|−r+a_S and leaves j unchanged. Complementary pairs move a dual node across a presentation.

**Why these bounds are useful.** Write f_S(y) = a_S−y(S). For any y in the rank slice of the box and any two rows,

    f_S(y)+f_T(y) = j(S,T) + (1−y)(S ∩ T) + y(E−(S ∪ T)).     (2)

So a tight row makes all others automatic, and its face is a product of two uniform base polytopes. Also two adjacent r-sets (one exchange apart) violating rows must violate the same row. Indeed a violation is by at least one, whereas a single switch changes a row by at most one. At any violating r-set every other slack is at least one by (2).

The description survives coordinate faces. On deletion remove the deleted point from all sets. On contraction also lower the rank by one and lower a capacity by one just when the point belonged to the row. The numbers j never decrease. An H row disappears if contracting outside it, and a C row disappears if deleting inside it. In particular a surviving mixed H,C pair keeps its j, since the deleted point was outside C or the contracted point was inside H. Keep D labels unchanged. A row that is no longer needed may be dropped. Tight rows can always be handled first, including any that become equations. Loops and coloops are fixed coordinates.

As in Proposition 17 induct on the multiset of positive partner levels, then exceptional size and then dimension of the minimal common face F at the target x. Expand level-zero nodes using gammoid cells and projection. If a node is substituted, take a vertex of the projection fibre. All new common bases project to valid old ones. An exceptional row tight at x is dealt with by (2). For a fixed exceptional coordinate use the smaller minor and a loop or coloop. Thus assume x is interior on N with all its coordinates strictly between zero and one and all row slacks positive. With no exceptional node use the one-vertex argument of Proposition 17. Rank or corank at most two is a gammoid and needs no exceptional node. Small cases used below are detailed in §6.

## 2. A unique obstruction at each trace

Let s be the smallest positive literal among x_e and 1−x_e in the entire lifted system. Fix a literal g attaining s, so 0 < s ≤ 1/2. Restrict both node sums to their faces at x. Temporarily replace N by the uniform rank-r matroid. Traces on E of the resulting common bases with g = 1 are the bases of a matroid P. Call a P-base **allowed** when it is a base of N. These are exactly the traces of eligible vertices of F (those with g = 1).

Here we use [the path argument of §3 of Theorem 16](nodecube_REPORT.md#3-exchange-with-the-exceptional-node-omitted). For two lifts, pair differences by strong orderings on the opposite side and on all other summands on the same side. The resulting paths pair opposite trace differences. Switching any set of paths preserves the relaxed conditions, and preserves g if both lifts have g = 1. This gives a cube of P-bases between any two, in particular basis exchange. For g = 1 and g = 0 omit the path through the literal, if any. Thus every g = 0 trace is at most one exchange from a P-base. These statements allow g to lie outside E.

Put δ_S = f_S(x). A row S blocks a trace v if s f_S(v) > δ_S. There is at most one blocker. In fact (2) and the literal bounds give, for every r-set v,

    δ_S + δ_T ≥ s(f_S(v)+f_T(v)).                              (3)

If there is no blocker, remove an eligible lift with weight s. If the unique blocker has height one, stop earlier at that row. Both operations preserve all exceptional bounds up to the stated weight. Other nodes can stop us sooner, in which case use the single-vertex argument of Proposition 17. In every case a binding integral height-one equation recovers the removed coefficient and vanishes on the inductive support.

Hence assume every allowed trace has a blocker of height at least two. Color it by this row. There are at least two colors. In any convex representation of x by vertices of F the total weight with g = 1 is s. If all these vertices were blocked by S, their contribution alone to f_S(x) would exceed δ_S.

For differently colored v,w of colors H,K (here letters for sets are independent of the labels in §1), put

    b = f_H(v),   d = f_K(w),   p = bs−δ_H,   q = ds−δ_K.

Both deficits are positive. Applying (3) at v and w gives

    0 < p+q ≤ s min{ f_H(v)−f_H(w), f_K(w)−f_K(v) }.          (4)

## 3. A unit change in just one of the two rows suffices

Suppose f_H(v)−f_H(w) = 1, interchanging v,w if necessary. Lift both traces to eligible vertices, denoted by the same letters. Write α,β for their removed weights and use the polygon

    α,β ≥ 0,    α+β ≤ s,
    bα+(b−1)β ≤ δ_H,    (d−1)α+dβ ≤ δ_K.                    (5)

The last inequality may be stronger than the true one, since f_K(v) ≤ d−1. Every other exceptional row is safe throughout by uniqueness of the blockers. Equation (4) ensures the point (s−p,p) belongs to (5). The intercepts on the axes are δ_H/b and δ_K/d, since p,q ≤ s and b,d ≥ 2. Up to both intercepts use the single-ray argument, so either induction has applied or both intercepts are feasible in the full system.

Here is the detail needed for [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes). At all totals t ≤ s use the endpoint with **largest α** when a second recovery row is needed. It is the true H row or the axis β = 0. This avoids ever using the strengthened K row as an equation.

For a partner facet with heights h_v > h_w and h_w ≤ 1, the ratio h_w/h_v ≤ 1/2 ≤ (b−1)/b. Thus (5) and feasibility on the v axis ensure the facet throughout the polygon. Reverse the roles using d for h_w > h_v. Equal heights one give caps on the total, and zero heights impose nothing. Take the smallest of these caps and s. If the polygon up to this total is feasible, use its largest-α endpoint at that total. The sum row is a real tight partner row or the literal g. Together with H it has determinant of absolute value one, and on an axis only the sum is needed.

Otherwise increase the total up to the last c for which the entire polygon up to c is feasible. A facet with both heights at least two is tight at some point of total c, by continuity and finiteness. Rows originally tight have both heights zero since the vertices lie in F. At this contact use the cell of Proposition 17. In the feasible region its extra inequalities require just α ≥ A, β ≥ B, α+β ≥ C for nonnegative thresholds. Indeed the excesses at v,w are zero or one and the contact belongs to the cell. If A+B ≥ C, decrease to (A,B) and use the tight individual equations for positive weights. Otherwise decrease to total C respecting A,B and take the largest-α endpoint there. This is feasible because the whole slice of (5) at C is feasible before imposing the cell bounds. The tight sum row is a cell row and the other equation is H or β = B, or a zero weight may be omitted. Again recovery is integral. Substitute the smaller cell, or pass to the smaller face when using an original sum row. All equations used for recovery vanish on the residual support. This proves the step for arbitrary height drops in the second row.

## 4. A square and its fixed elements

Suppose the previous steps all fail. Choose differently colored allowed traces v,w at minimum distance |v−w|. In a path cube between them every intermediate vertex is forbidden by minimality. At distance at least three these intermediate vertices are connected by cube edges, so they all violate the same row. That is impossible. The single switches from v all increase the count on this row by one from a tight value, so the opposite vertex would violate it too. Distance one was covered by §3. Hence

    v = R + a₁ + a₂,   w = R + b₁ + b₂,   |R| = r−2,

with switches aᵢ ↔ bᵢ. The mixed corners R+b₁+a₂ and R+a₁+b₂ violate distinct rows S,T respectively. Both rows are tight at both v and w. By (2), j(S,T) = 0, S ∩ T ⊆ R and R ⊆ S ∪ T. Also S contains b₁,a₂ but neither a₁ nor b₂, and T has the reverse pattern. Both S,T have labels H or C.

For **any** two differently colored allowed traces at distance two, each drop in (4) must be two by §3. In particular a₁,a₂ lie in K−H and b₁,b₂ in H−K. Call points in I = H ∩ K or O = E−(H ∪ K) neutral.

**Fixed-element lemma.** Every neutral point has constant membership across the bases of P.

*Proof.* First, in P contracted by R the pairs aᵢ,bᵢ are parallel. Indeed R+aᵢ+bᵢ would be adjacent to v and w, so cannot be allowed. Nor can it violate a row, being adjacent to both forbidden mixed corners of distinct rows. This proves the assertion since each individual element occurs.

Suppose z outside v ∪ w is neutral and occurs in some P-base. If it is a nonloop in P/R, it is independent with both members of at least one parallel pair, say the second. Then R+z+a₂ and R+z+b₂ are P-bases. If the first is allowed it has the color of v. Comparing it with w at least one drop would be one, since z is neutral. Likewise the second cannot be allowed. But they are adjacent and each is adjacent to a different forbidden mixed corner, impossible.

If z is a loop in P/R, it is spanned by the independent R. The fundamental circuit in R+z gives c ∈ R such that R−c+z has the same span as R. Thus c ↔ z extends the square to a three-cube of P-bases. For a neutral c ∈ R missing from some P-base the same alternatives apply in the dual P* with the square complemented. The nonloop argument uses only adjacency, distinct forbidden rows and the unit-drop test, all preserved by complementation (complement the row sets and adjust their capacities). The other alternative again gives such a cube. Consequently it suffices to rule out an extending switch c ↔ z with **either** endpoint neutral.

Consider the translated square, writing primes for its vertices. Its two mixed corners cannot both be forbidden. They would have to violate S,T respectively by adjacency. Since j(S,T) = 0, the rows have the same label. If both are labelled H, both contain R and their intersection is exactly R. Losing c requires gaining z in both, impossible. If both are labelled C, neither contains z (each forbidden corner is a base-sized set containing the entire circuit). Then c would have to belong to neither, contrary to R ⊆ S ∪ T.

If v′,w′ are both allowed, an allowed translated mixed corner joins them, contradicting their different colors inherited from v,w. If both are forbidden, neither translated mixed corner can be forbidden. For example, a forbidden translation of the S corner would make v′ and w′ violate S too. For label H, S already contains c, and for label C, S does not contain z. In either case v′ cannot violate S starting at the tight v. The resulting alternation of allowed and forbidden vertices on a three-cube is impossible. Contract the common points and restrict to the six varying points. The rank-three SBO minor against the three exchange pairs would have the all-halves point, by averaging the four allowed transversals, but no complementary bases. This contradicts IDP for SBO pairs.

Thus exactly one of v′,w′ is allowed, say w′. An allowed translated mixed corner has the color K of w′. Its distance from v is two. Comparing it with v, the first switch goes from K−H to H−K. Both drops must be two, so the second switch also has c ∈ K−H and z ∈ H−K. Neither endpoint is neutral. The other case is symmetric. This proves the lemma. ∎

## 5. Counting the neutral points

Write

    i = |I−R|,    o = |O ∩ R|,    l = |I ∩ R| + |O−R|,    j = j(H,K).

The four differing points are outside I ∪ O. By (2) and the two-unit changes,

    b+d = j+i+o+2,      δ_H+δ_K = j + (1−x)(I) + x(O).

All P-bases miss I−R and contain O ∩ R. In a convex representation of x the traces with g = 0 can change at most one element of each of these two groups. Thus x(I−R) ≤ 1−s and (1−x)(O ∩ R) ≤ 1−s. Combining these bounds with the individual literal bounds gives

    δ_H+δ_K ≥ j + (l+i+o)s + [(i−1)₊+(o−1)₊](1−s),

where t₊ = max(t,0). For example when i ≥ 1 the contribution of I−R is at least i−1+s. Since δ_H+δ_K < (b+d)s,

    [j+(i−1)₊+(o−1)₊](1−s) < (2−l)s.                       (6)

The bracket is a nonnegative integer at most one. Also j+i+o ≥ 2 because b,d ≥ 2. If the bracket vanishes then j = 0, i = o = 1 and b = d = 2. Switch c ∈ O ∩ R to z ∈ I−R in the original square. This cube need only be tested in N. The translated v,w now violate K,H respectively, from height zero. Both translated mixed corners must be allowed, being adjacent to forbidden vertices of different rows. This is again the impossible parity cube.

The bracket is therefore one, l = 0 and s > 1/3. Neither i nor o can exceed one since 2s > 1−s. We conclude

    j(H,K) = 1,   |I| = i ≤ 1,    |O| = o ≤ 1,    i+o ≥ 1.   (7)

This is the second use of the labels. H,K must both be hyperplane rows or both circuit rows. In the latter case complement the system, so we may assume both are hyperplane rows. Complementation preserves the slack values on the corresponding points, exchanges I,O and interchanges fixed absence with fixed presence. Then r = i+3 and

    s |E−H| ≤ x(E−H) = 1+δ_H < 1+bs,

so |E−H| ≤ b+2, and likewise |E−K| ≤ d+2. Adding gives n−i+o ≤ b+d+4 = 7+i+o, hence **n ≤ 7+2i ≤ 9**.

In this orientation every remaining row is a hyperplane row. A D row distinct from H needs capacity at least three by (1) with gap at least two against H. Since r ≤ 4 it too has capacity r−1. A C row L would need |L−H|, |L−K| ≥ 4, impossible since |L| ≤ 4 and |O| ≤ 1. Thus the small obstruction is paving. Indeed every (r−1)-set is in at most one of the listed hyperplanes and can be extended outside it to a base. The rank-three and rank-four checks below finish both theorems.

## 6. The finite part

**COMPUTER-ASSISTED.** Use the interior test of [Theorem 12](onenode_REPORT.md). Its proof trees give a vertex reaching a height-one event by the time any higher row stops removal. This is enough for the single-ray step of Proposition 17, including a possible earlier partner event. The test only uses SBO exchange outside the exceptional node. This application does not require the other nodes to have a separate classification.

Through eight elements we replayed every connected SBO type in ranks three (six, seven and eight points) and four (eight points), 14, 46, 153 and 449 types. Complementation covers rank four on seven points. Ranks or coranks at most two are gammoids. A disconnected paving matroid of rank at least three is a gammoid since a component with a circuit has rank at least r−1, leaving at most one coloop and a uniform component. Equivalently, if there is a coloop the remainder of rank r−1 is uniform.

At n = 9 necessarily r = 4, i = 1. Relabel v,w so d = 2 and b = 2+o. Equality in the size bounds forces |K| = 5, |H| = 5−o. The two points of R are one point of K−H and either a point of H−K if o = 0 or the unique outside point if o = 1. In the resulting paving description the two other hyperplanes S,T both contain R and each contains a further point on each exclusive side. They are distinct from H,K since H,K block and S,T are tight. Any other hyperplane has at most five points by its intersections of size at most two with H,K and at most one outside point. Every large hyperplane is listed. An r-set in an unlisted one would violate a listed bound, but its rank is r−1 so its closure is unique.

Such a matroid is 3-connected. A side of size at most three is independent with spanning complement. On a four-five cut the two ranks are at least three each. Apply the [nine-element census](nine_REPORT.md) and filter the 52,092 types for the necessary incidences above. Recover the hyperplane on a triple by adding its nonbasis extensions. We keep a superset of the required configurations, without imposing the entire obstruction. The filter keeps 2,131 types. All passed the independent integer proof-tree checker, in four parts of 533, 533, 533 and 532 types. The [replay and controls](../code/pavingnode/README.md) include all counts. ∎

## 7. A further mixed example

**Theorem 20 (COMPUTER-ASSISTED).** The following exceptional node and its dual also give the conclusion of Theorem 18. On elements 0 through 9 take all five-sets subject to the cap three on 0246 and cap four on each of

    014789 02578 13578 12678 34678 25679 01259
    23457 01237 03568 13456 45689 12369.

**EXACT.** There are 228 bases. Two checks verify strong orderings on all 25,878 unordered distinct base pairs. The rank function satisfies λ(X) ≥ min(3,|X|,10−|X|). No nontrivial cut has product levels throughout. At the eleven interior levels that are products, at least one of the two halves fails SBO, by two checks. Thus it is split-rigid by [the level criterion](onesided_REPORT.md#2-splitting-base-polytopes-any-partner-m2). The four-circuit 0246 and four-cocircuit 2356 exclude paving and dual paving respectively. Contracting 7,8 and deleting 9 gives P7, so this is not a gammoid and has no gammoid cover by [the P7 obstruction](gcnine_REPORT.md).

*Proof of the WUC statement.* The rows satisfy (1). The box, rank equation and listed bounds give the full base polytope. Indeed at any tight row all the others are automatic by (2), and the product of two uniform polytopes has integral vertices. A vertex with no tight row is a vertex of the rank slice of the box. In particular a non-coordinate tight row reduces to gammoids. Apply the one-node proof-tree test to this node (11,379 tree nodes) and to all twenty one-element deletions and contractions, complementing the deletions (21,958 tree nodes total). Smaller coordinate faces use the checks through eight elements above, with loops, coloops and disconnected nodes handled by direct sums. In a disconnected node of size at most eight, at most one component can have rank and corank both at least three. In all these steps use the same single-vertex induction as in §6. ∎

The example has j = 0 between 014789 and 0246, so we did not use Theorem 19 to prove Theorem 20.

## 8. The open case and the paired reduction

[Theorem 15](nodecube_REPORT.md#1-theorem-15) represents M,L by M ⊕ L* against one rank-one pair per element. Thus overcoming the restriction on the exceptional node still matters even with that fixed kind of partner. The new argument uses the relaxed trace matroid P before imposing the exceptional bounds. For arbitrary nodes the disjointness in (3) can fail, allowing more than one blocker. Even for bounds satisfying (1), a hyperplane row S and a circuit row T with j(S,T) = 0 can both stay violated on their respective mixed corners when a switch moves within S−T. The exclusion of two persisting forbidden corners in §4 would then need a different argument. Gap one between unlike labels also leaves the size deduction after (7) open.

The parity control M(K₄) against opposite pairs fails IDP and is explicitly excluded in §§4–5. The C10P control has a projected facet normal impossible for a matroid intersection by [Lemma H](alln_REPORT.md). The need for a suitable condition on the node is also visible from the [R14 examples](convt_REPORT.md) and the paired image of [KF-P](nine_REPORT.md). A failure of one-vertex recovery does not disprove WUC or ICP.
