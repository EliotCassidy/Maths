# Several nested circuit and hyperplane bounds

## Summary

- **PROVED with computer-assisted base cases, Theorem 23.** Allow **two** nested pairs of the kind in [Theorem 22](nested_REPORT.md) in one exceptional SBO node, in any rank and size. Allow any number of compatible circuit-hyperplane rows. The pairs can overlap, with the compatibility condition between groups stated below. Among [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes) partners this gives WUC and affine ICP in every degree.
- **PROVED with the same base cases, Theorem 24.** For arbitrarily many such groups it suffices to exclude a short list of coordinate minors. Only rank five on ten or eleven points, up to duality, can require a new interior step, and at least three groups other than circuit-hyperplanes must survive there.
- **EXACT.** A split-rigid ten-point example has two pairs of indispensable facets of gap −2 and a P7 minor. Two programs check all 24,976 distinct base pairs. The [replay](../code/clusters/README.md) includes the 450 nine-point types used below.
- **OPEN.** The residual small cases for several groups, more general negative gaps and the general SBO question. The [paired reduction](nodecube_REPORT.md#1-theorem-15) does not give the row hypotheses here. These are internal research results.

## 1. Statements

Use the presentations of [Theorem C](coning_REPORT.md#2-presentations) with one exceptional SBO node N of rank r on n elements and the other nodes as in Proposition 17. Suppose B(N) is given on the unit box with y(E) = r by integral bounds y(S) ≤ a_S in the following groups.

* An **ordinary** group is a single r-set of capacity r−1.
* A **special** group may have a row C of size r−1 and capacity r−2, a row H of size r+1 and capacity r−1, or both. When both occur require C ⊂ H.
* For rows S,T from different groups require j(S,T) = a_S+a_T−r−|S ∩ T| ≥ 0. No condition of disjoint ground sets is imposed.

**Theorem 23.** With at most two special groups the presentations have WUC and affine ICP in every degree.

**Theorem 24.** With any number of groups the same conclusion holds if the following configuration never occurs in the induced row lists on coordinate minors, including the original node.

1. Up to duality (n,r) is (10,5) or (11,5).
2. At least three special groups remain, and at least one still has both rows.

Take coordinate minors by fixing entries to zero or one in a nonempty face. Delete those entries, subtract the number of fixed ones from the rank and subtract the number of such ones inside each row from its capacity. Apply the simplifications below. Thus Theorem 24 is a sufficient condition on a single matroid. The short list concerns the **minor at the induction step**, not an upper bound on the size of an original counterexample.

**A direct sufficient test for arbitrarily many groups.** For each triple of special groups with one designated two-row group, take both rows of that group and one special row from each other group, in all choices. If the union minus the intersection always has size at least twelve, Theorem 24 applies. Indeed, to survive as special rows each must retain its size relative to the rank. Every contraction is inside every chosen row and every deletion outside all of them. So all points in the union minus the intersection must survive. This test can be used without constructing minors.

## 2. Induction and colors

Use the induction on partner levels, exceptional size and common face dimension from [Theorem 21](mixedgap_REPORT.md#2-reduction-to-a-colored-square). Write f_S(y) = a_S−y(S). Recall

    f_S(y)+f_T(y) = j(S,T)+(1−y)(S ∩ T)+y(E−(S ∪ T)).        (1)

At a tight row all other groups are automatic. The tight face is a product of uniforms or has a rank-two factor with a capacity-one pair, up to duality, as in [Theorem 22 §2](nested_REPORT.md#2-induction-and-two-simultaneous-blockers). These nodes are gammoids. Each group evolves independently under coordinate restrictions. An ordinary row stays ordinary or disappears. A C row survives unchanged in kind on contraction inside or deletion outside, becomes vacuous on deletion inside and becomes ordinary on contraction outside. Duality handles H. If deleting in H−C the resulting H row follows from C, and on contracting there the resulting C row follows from H. Drop vacuous rows. Cross gaps never decrease. Duality preserves gaps and swaps the two kinds of special row. Lists with no two-row groups use Theorem 21.

Use §8 below through nine points. Assume n ≥ 10 and by duality n ≥ 2r. Suppose all coordinates of N are fractional and all its row slacks are positive at the lifted point x. As in Theorem 21, take the least positive literal value s in the entire system, attained by g. Thus 0 < s ≤ 1/2. With the exceptional constraint relaxed to the rank slice, traces with g = 1 are bases of a matroid P. Call a P-base allowed if it satisfies N. In a representation of x by common bases the g = 1 mass is s. Every remaining trace is at most one exchange from a P-base.

A blocker J of v has positive deficit p_J(v) = s f_J(v)−δ_J where δ_J = f_J(x). Unless single-ray induction applies, every allowed trace has a blocker of height f_J(v) ≥ 2. All its blockers lie in one group, its **color**, by (1) and the literal bounds. Also any violating r-set violates just one group. Adjacent violating sets violate the same group, since at a violation all other groups have slack at least one. Adjacency means a single exchange.

For differently colored v,w and any blockers J at v and L at w, (1) gives

    0 < p_J(v)+p_L(w) ≤ s min(f_J(v)−f_J(w), f_L(w)−f_L(v)).    (2)

**Unless induction applies, on each side some blocker has drop at least two.** Indeed if all drops on the v side are one, take the polygon of removed weights α,β ≥ 0, α+β ≤ s with

    b_J α+(b_J−1)β ≤ δ_J,     (d_L−1)α+d_L β ≤ δ_L

for all blockers on the respective sides, where b_J = f_J(v), d_L = f_L(w). By (2) the two maximum deficits sum to at most s, so the polygon reaches total s. The first set uses the actual heights and the second may be stronger than the true constraints. Every other exceptional row is safe throughout by the definition of a blocker. Its intercepts are the first blocking weights on the axes. Either induction has applied or a limiting row on each axis has height at least two and both intercepts are feasible. Use the [partner comparison and cell step of Theorem 19 §3](pavingnode_REPORT.md#3-a-unit-change-in-just-one-of-the-two-rows-suffices) with these limiting rows. In detail the smaller partner height, when at most one and strictly below the larger, is at most half the larger one. The corresponding limiting row and axis bound then imply the partner bound throughout. Equal heights one give total caps. At first contact with a higher partner facet use the cell thresholds α ≥ A, β ≥ B, α+β ≥ D. Use (A,B) if A+B ≥ D and otherwise the largest-α endpoint at D respecting the thresholds. The whole slice before cell thresholds is feasible by first contact. The same largest-α convention applies at a total cap or at s. Only genuine first-side row equations, individual thresholds or an axis are used with the total equation, giving integral recovery. Interchange the sides for the reverse case. In particular adjacent allowed traces have the same color.

There are at least two colors. For a single row this follows by averaging over the eligible mass s. For a sole nested group use the [last paragraph of Theorem 22 §2](nested_REPORT.md#2-induction-and-two-simultaneous-blockers). The difference of the two slacks is 1−v(H−C), so traces safe on opposite rows have reversed height pairs (d,d−1), (d−1,d), and averaging gives the unit-drop polygon.

For later use put e_J = 0 for an ordinary row and 1 for a special row. If blockers J,L in different colors have heights b,d, then (1) gives

    (b+d)s > δ_J+δ_L ≥ (n−4−e_J−e_L)s + j(J,L)(1−2s).        (3)

Indeed the intersection and exterior together have size n−4−e_J−e_L−2j(J,L). Maximum heights for ordinary, C and H rows are at most r−1, r−2 and min(r−1,n−r−2), respectively.

## 3. Minimizing within a color

Choose an occurring color A. Among traces of that color choose v minimizing **the sum of the slacks of its rows**, whether or not both block. Fix a blocker J there of height b ≥ 2. Each improving exchange at v in P, meaning one from outside J into J, is forbidden. It decreases that sum, because an exchange improving a nested row cannot worsen its mate. Adjacency would preserve the color. This handles a possible change of blocker within A.

There is a matching of b improving edges by the [vertex cover estimate of Theorem 21 §3](mixedgap_REPORT.md#3-start-at-minimum-height). In brief, pair the differences from v to any P-base by exchanges at v. A vertex cover of the improving edges bounds the gain on J by the number of changed cover points. For a trace one switch away there is at most one extra pair after repairing the pairing. Thus a cover of size k gives b(1−s) < x(J)−v(J) ≤ (k+1)(1−s). Apply bipartite matching duality.

Label improving singles by the group they violate. Two edges sharing an endpoint have the same label by adjacency. An ordinary label occurs on just one edge. In a matching each special label occurs at most twice. Indeed a C violation must add the unique missing C point, and an H violation must remove the unique selected point outside H. When a label occurs twice the two switches are

    selected mark → missing C point,     exterior point → missing mark,       (4)

where the marks are the two points of H−C for that label. Both rows are tight at v. The possible cross edge between the two marks cannot occur. It would improve J while violating neither of the rows, yet share an endpoint with a violation of the group. Thus between the matched endpoints the fundamental exchange graph has no other edges except possibly one cross edge per repeated label. Every submatching is unique on its endpoints and hence the switches form a P-cube, by the [fundamental circuit argument of Theorem 21 §7.2](mixedgap_REPORT.md#72-a-further-independent-switch).

## 4. A common color for the doubles

Suppose b ≥ 3. Call two switches from distinct labels a cross pair. Every cross pair gives an allowed double, by adjacency to violations of different groups. Its color differs from A by the decrease of the sum in §3.

All such doubles on the matching have the same color B. For three distinct labels, the triple must be allowed, since otherwise the four alternate allowed transversals average to all halves in the six-element minor of N against three pairs but have no complementary pair. This violates IDP for two SBO matroids. For a repeated label as in (4), any third matched switch removes a C point and adds a point outside H. Indeed its own violated row is tight at v, so (1) with each of C and H forces this membership. Thus the triple is tight on C and H and allowed. These triples connect cross doubles by adjacency, since the graph on matched edges joining distinct labels is connected.

The same color B occurs on a double involving **any** additional improving edge paired with a matched edge of another label. If disjoint from the matching, apply the preceding argument on the enlarged matching. Otherwise it shares an endpoint with an edge of its own label and replacing that edge gives an adjacent double. In particular each improving edge occurs on a B double.

By §2 on every cross double some blocking row L in B has drop two from the double to v. This means both removed points belong to L and both added points are outside L. Say the two edges support L. The following consequences will be used.

* If B is ordinary, all improving edges lose a unit on its row K. At a matched double of height d on K, b+d ≤ r+1 since v(K) ≥ b and d = r−1−v(K)+2.
* If B is special, every improving edge removes from H when present (otherwise from C) and adds outside C when present (otherwise outside H). In particular none can violate B. Nor can it violate A, since J has height at least two and any mate has height at least one.
* If all matched edges support one special row K in B which blocks with drop two on a matched double, then b+d ≤ r for K = C, or b+d ≤ n−r for K = H. The first uses v(C) ≥ b. The second uses v(H) ≥ 2r+1+b−n since b exterior points are absent. For H we also have b+d ≤ r+1 from v(H) ≥ b.
* If no such common special row works, some edge supports only C and another only H. Indeed if all support one row but it never witnesses a drop two as a blocker, every cross pair uses the other row. Opposite single choices must have the same violating label D. They are the two edges in (4) for D, and every remaining matched edge supports both rows of B. Each of C and H in B blocks with drop two on some cross double. The C-only edge adds a B mark, and the H-only edge removes the other B mark. In particular v(C) ≥ b−1, so b+d_C ≤ r+1. Also the other b−2 removals are in the intersection of the C rows of B and D, so b−2 ≤ r−4. Here D differs from B, and the intersection bound is cross compatibility.

Combining with (3), a step with b ≥ 3 requires n ≤ r+6, hence r ≤ 6 and n ≤ 12. If B is ordinary or A is ordinary it requires n ≤ r+5. If both are ordinary then n ≤ r+4, impossible for n ≥ 10 and n ≥ 2r. At n = 12 necessarily r = 6, both colors are special, and the last (opposite choices) case is required.

## 5. A gain bound and the twelve-point case

For J at v and a blocker K of B witnessing drop two at a double, put

    G = x(J)−v(J)+x(K)−v(K) > (b+d)(1−s)−2.                  (5)

This follows by adding the two strict blocking inequalities and using that the double has two fewer K points than v. If every P exchange at v has nonpositive total gain on J and K, then G ≤ 2(1−s). Indeed pair differences to any P-base and allow a gain of two on the one extra exchange for g = 0. If positive gains at v are at most one and all use the same removed point, the bound is 3(1−s), since the paired gain is bounded by the indicator of absence of that point. Here the indicator is measured on the P-base. To use it on the actual trace, if the point is restored by the extra exchange we need the extra gain to be at most one. We verify this below.

Here are two useful facts for an extra switch e in P at v that is neutral on J.

1. If its single is allowed, its color is A by adjacency. Any allowed double with a matched switch i then also has color A. This is impossible if i improves the mate of J or e does not worsen the mate, since the sum of A slacks would decrease. With no mate the decrease is automatic. At most two matched switches can fail to improve a mate. If e worsens the mate and is disjoint from the matching, at most **one** can fail. For J = C these failures remove selected marks, and e itself must remove one. For J = H use the dual argument on added marks.
2. Suppose e is disjoint from the matching and extends the matching cube. If its single is forbidden, give it its violated label. With any matched switch of a different label it gives an allowed double of color B. Indeed take that matched switch and another of a different label from it. The triple with e is allowed by the same parity or repeated-label argument of §4. That argument only uses the three forbidden singles, the cube and compatibility between labels. The double involving e is therefore connected to the original cross double and has color B. Consequently e must remove from and add outside some row of B, by the drop-two test at this double against v.

At n = 12 choose K = C of B in the opposite choices case. Let p be the B mark removed by the H-only edge. All improving edges, including any extra ones, add outside K and remove from the large row of B. The only possible removal outside K is p, since the other mark is absent from v. Thus improving edges have nonpositive total gain except for a possible gain of one removing p. Any exchange worsening J has nonpositive gain too.

Consider a J-neutral exchange c → z gaining on K with c ≠ p. Since all b matched additions are outside K and all their removals except p are inside K, it is disjoint from all matched edges. It extends the entire matching cube. Indeed if c,z are both outside J, c cannot replace a matched source since this would be improving with source outside K different from p. If both are inside J, z cannot replace a matched target since it belongs to K. In either case no alternating cycle can use the new edge and the enlarged matching is unique. Moreover c belongs to the C row of D and z is outside its H by (4). Both doubles are allowed.

If the extra single is allowed, at least one of the two D switches improves the mate when needed, contradicting fact 1. If forbidden, fact 2 is impossible since c is outside both B rows and z inside both. This leaves only gains of one removing p. Restoring p cannot raise the sum since p belongs to neither J nor K. The bound G ≤ 3(1−s) applies. But b+d ≥ 7 by (3), contradicting (5) for s ≤ 1/2.

### A tight second row

We can also exclude rank four at n ≥ 10. Sections 3–4 apply whenever b ≥ 3. Since b+d ≤ r+1 on some witness and (3) is strict, n = 10, both colors are special, b = 3 and d = 2. Necessarily J is H of A and v is disjoint from J. Opposite choices are impossible since b−2 > r−4. A common C witness would give b+d ≤ r. Thus K is H of B and v(K) = 3. In particular K is tight at v, and all three matched sources lie in K.

Every improving edge loses a unit on K. It removes from K by §4, and its violated row is tight at v in a different group from K, so by (1) it cannot add a point of K. A neutral switch gaining on K would have to remove the unique point outside K and add a K point. Its single violates K, and it extends the matched cube since its source cannot be the source of any improving edge. This contradicts fact 2 since the source belongs to no row of B. Hence (5) gives 3(1−s) < 2 and s > 1/3.

In fact both points of K−v are loops of P. A switch adding one of these points u cannot improve J or gain on K as just shown, and v misses J. It would have to replace a matched source aᵢ and be J-neutral. Its single must be allowed. Otherwise its violation would have the same label as matched edge i by adjacency, yet no tight row of that label contains u by (1) with K. Choose a matched edge j of a different label from i. The two switches can be made together since aᵢ cannot replace the source on j (an improving cross edge would have both labels). For a row violated on j, the original v is tight, aᵢ lies inside the row by (1) with the tight row violated on i, and u lies outside by (1) with K. Thus the double is tight on that row. It is allowed, since its only possible violations by adjacency are in the group of j, and that group is unchanged or improved by replacing aᵢ with u. More explicitly, on a C violation the removal is inside C and thus inside H if present. On an H violation the addition is outside H and thus outside C if present. Fact 1 now contradicts minimality, since neutrality on J here means both endpoints outside H of A, so the mate is unchanged. Thus neither point in K−v can replace a base point. They are loops by the fundamental circuit criterion. The two loops have combined mass at most 1−s, contradicting 2s > 1−s.

The same gain argument before the loop count also excludes b = 4 at (n,r) = (11,5). Here (3) and §4 force b+d = 6 with both colors special, and the only common witness possible is K = H of B. Opposite choices would require b−2 ≤ r−4. Again v(K) = 4 is tight with all its selected points matched sources, and the unique point outside K cannot start an improving edge. The identical argument gives G ≤ 2(1−s), contradicting (5).

## 6. Two special groups

Now assume at most two special groups. We show that no minimum v chosen in a special color A can have a blocker J of height b ≥ 3.

**First suppose B is special too.** Every improving single is ordinary, since neither A nor B can be violated. All improving edges are therefore isolated among the improving edges. All pairs give B doubles by §4, including on a larger matching if there are additional edges. The opposite choices case is impossible. Choose a B row K supported by all improving edges and witnessing drop two as a blocker on a double. Write m for the full number of improving edges.

There is no J-neutral exchange e with an allowed single. Indeed it can be combined with any disjoint improving edge i. If both endpoints of e are outside J, the source of e cannot replace the source on i by isolation. If both are inside J, the target of e cannot replace the target on i. Thus there is no alternating cycle on the two pairs. The double is allowed by adjacency to the ordinary violation on i. If e does not worsen the mate, take any disjoint i in fact 1. Otherwise take an i improving both rows, which exists since m ≥ 3. It is disjoint from e since for J = C the latter removes a mark whereas i removes from outside H, and dually for J = H.

If a J-neutral exchange e has a forbidden single, it is disjoint from all improving edges by isolation of ordinary violations. It extends their cube by the same absence of cross edges in one direction. By fact 2 every double with e has color B. Its single cannot violate B since e loses a unit on some B row and therefore cannot gain on a nested mate. Nor can it violate A by the heights at v. So it too is an ordinary violation. The common-row argument of §4 now applies to the m+1 switches, since every pair gives a B double. For the common witnessing row of height d we obtain

    b+d ≤ r−1   if it is C,     b+d ≤ n−r−1   if it is H.

These estimates use at least b+1 removals inside C or additions outside H. The C bound contradicts (3) since n−r ≥ 5. The H bound contradicts (3) for r ≥ 5. For r ≤ 4 it is impossible to have at least b+1 ≥ 4 removals inside H at v. This excludes every neutral exchange.

All improving edges lose a unit on K, and a switch worsening J cannot give positive combined gain. Hence (5) gives

    (b+d−2)(1−s) < 2.

As b+d > n−6, we must have n = 10, b+d = 5, s > 1/3 and b = 3 (a drop of two requires d ≥ 2). Also m = b by the same b+1 argument. By the rank-four exclusion we are in rank five. After dualizing if needed J is a C row of height three, so v is disjoint from J. There are no switches worsening J, so the three matching edges are the whole fundamental exchange graph. At least two outside points are loops of P. Their total mass is at most 1−s by the one-switch property, less than 2s. This is impossible.

**Now suppose B is ordinary**, with row K. From (3) and b+d ≤ r+1 we get n = 10, r = 5 and b+d = 6. Thus b = 3 and d = 3. By duality we can take J to be C, so v is disjoint from J. All three matched removals are in K, and v(K) = 3. All improving edges lose on K.

Suppose a J-neutral exchange c → z gains on K. It is disjoint from the matching and extends its cube since c cannot be the source of any improving edge. By fact 2 its single cannot be forbidden. At most one other special group is available for violations, so at least one matched single is ordinary. With that switch the double is allowed. Fact 1 suffices unless the extra exchange worsens the mate and no ordinary matched switch improves it. In this last case at most one matched edge fails to improve the mate. Thus the remaining two switches have the same special label D. As in §5 the extra exchange removes from its C and adds outside its H, so both doubles are allowed. Fact 1 gives the contradiction. Therefore G ≤ 2(1−s), impossible in (5) with b+d = 6.

## 7. Lower heights and conclusion

For any number of groups, take one minimizing trace and a blocker of height at least two for each occurring color. There are at least two colors. Two of these heights cannot both equal two by (3) and n ≥ 10. Thus at least one is at least three. Sections 4–5 imply n ≤ 11 and exclude rank four. The rank-three maximum is two, so r = 5. If only ordinary colors occur then §4 already gives a contradiction.

With at most two special groups, §6 leaves exactly one occurring special color with chosen height two, and there must be an ordinary color. Against the height two, (3) forces n = 10, r = 5 and ordinary height four. Apply §4 to the ordinary minimum. Its doubles must have special color since an ordinary second color is impossible. A common witnessing C or H would give b+d ≤ 5, contradicting (3). Opposite choices would give b−2 ≤ r−4, impossible with b = 4 and r = 5.

This proves Theorem 23. With more groups this same argument applies when only two special groups remain in the row list. A list without a two-row group uses Theorem 21. Together with the reduction to n ≤ 11 this proves Theorem 24, subject to the following finite cases. ∎

## 8. Exact base cases and example

**COMPUTER-ASSISTED.** Through eight elements use [Theorem 21 §8](mixedgap_REPORT.md#8-exact-finite-part-and-scope). For rank three on nine points the same single-element extension generator and the independent integer proof-tree checker of [Theorem 12](onenode_REPORT.md) cover all 623 connected SBO types (14,607 tree nodes here). The generator uses only 84 basis bits and at most 28 hyperplanes before the final extension. Disconnected nodes reduce to smaller connected components with at most one having rank and corank both at least three. Rank or corank at most two gives a gammoid.

For rank four on nine points use the [KF census](nine_REPORT.md) and the following filter. The triples extending only to nonbases are exactly the C rows. The five-sets containing only nonbases are exactly the H rows. Indeed each such family of four-sets is connected by exchanges and so violates just one group. For the triple, an extension outside the H of that group, avoiding any missing C point, disproves coverage unless the triple is C. For the five-set, keep a point outside the H if possible and omit a C point. Such a choice avoids both violations unless the five-set is H. These arguments also work for one-row groups, and a single ordinary violation cannot cover either family. Remaining nonbases give precisely the ordinary rows. Each ordinary violation is isolated by (1).

The node is 3-connected. Every pair is independent, since otherwise all triples through it would be C rows, violating cross compatibility. Every six-set spans, since otherwise all five-sets in it would be H rows. On a four-five cut both ranks are at least three, since a rank-two four-set would contain several C rows. These facts give the required connectivity bounds on every cut. Thus the census applies. Check that the only negative gaps are disjoint pairs of rows in the list, each a C inside an H. If there are no such pairs use Theorem 21. If there are just the two special rows in one pair use Theorem 22. Of the 52,092 types, the filter retains 450. All passed the independent integer checker (555,486 tree nodes). Complementation handles the other ranks. As in Theorem 21 the checked interior test needs only the SBO exchange argument on the other nodes, with the single-ray step of Proposition 17.

**EXACT example.** On 0 through 9 take rank five with the nested pairs

    0679 ⊂ 015679,      2389 ⊂ 234589

and ordinary rows

    01478 02578 13578 12678 34678 01346 01235 12456.

These inequalities give the base polytope, since at a tight row the product descriptions are integral and otherwise a vertex is a vertex of the rank slice of the box. The C rows intersect in {9}, giving cross gap zero. The H rows intersect in {5,9}, giving cross gap one. The [checks](../code/clusters/README.md) give 224 bases, verify strong orderability by two programs and verify connectivity λ(X) ≥ min(3,|X|,10−|X|). Adjacent bases on each of the four special faces span dimension eight by exchange differences. Thus all four rows are facets and their indicator normals are unique in their orientation on the rank slice. Neither incompatible pair can be omitted from a description by subset bounds. No nontrivial cut is a product at every level. At each of the fourteen interior product levels at least one half fails strong orderability by both programs, giving [split rigidity](onesided_REPORT.md#2-splitting-base-polytopes-any-partner-m2). Contracting 7,8 and deleting 9 gives P7, excluding a gammoid cover by the [P7 obstruction](gcnine_REPORT.md).

The M(K₄) control is excluded at the parity step in §4. C10P fails the projection condition of [Lemma H](alln_REPORT.md). The argument uses more than single-vertex recovery and does not infer a counterexample from its failure.
