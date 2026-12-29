# One nested pair beyond compatibility

## Summary

- **PROVED with computer-assisted base cases, Theorem 22.** Among the partners of Proposition 17, one SBO node may have a circuit of size r−1 inside a hyperplane of size r+1, in addition to any number of compatible circuit-hyperplane rows. The circuit and hyperplane rows have gap −2. They can block the same trace. WUC and affine ICP hold in every degree.
- **EXACT.** A ten-element split-rigid SBO node with a P7 minor has these two indispensable facets. It admits no compatible description of the kind required by [Theorem 21](mixedgap_REPORT.md). See the [replay](../code/nested/README.md).
- **OPEN.** General incompatible families, including several interacting nested pairs. This does not settle [the paired reduction](nodecube_REPORT.md#1-theorem-15) or the general SBO conjecture. These are internal research results.

## 1. Statement

Use the [presentations of Theorem C](coning_REPORT.md#2-presentations) with all nodes except N as in [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes). N is SBO of rank r on n elements. Use the box, rank equation and rows y(S) ≤ a_S, with gap

    j(S,T) = a_S+a_T−r−|S ∩ T|.

**Theorem 22.** Suppose the following rows describe B(N) on the rank slice of the box.

* C ⊂ H, with |C| = r−1, a_C = r−2 and |H| = r+1, a_H = r−1.
* All remaining rows J have size r and capacity r−1. Each has nonnegative gap with every other row, including C and H.

Then the presentations have WUC and affine ICP in all degrees. In particular this holds against every gammoid. A row of the second kind will be called an ordinary row. Its only violating r-set is J itself.

**A distinction about negative gaps.** In a description with only one negative pair S,T of gap −1, with each row of size at least its capacity plus one and capacity below r, either the intersection I is empty or the union is the ground set. Indeed suppose I and the exterior O are nonempty. On the tight S face only T can impose an additional condition by the identity (1) below. Take an r-set tight on S containing I and one point of O, with all remaining points in the two exclusive parts. Take another tight on S omitting one point of I and using no point of O. Both are tight on T. There is room in both exclusive parts because a_S−|I| = r−1−a_T ≥ 0, and likewise for T, and the sizes exceed the capacities. But the tight S face of a matroid is a product on S and its complement. Combining the first S part with the second outside part would violate T. This proves the distinction. Gap −1 alone is possible, for example disjoint cap-one pairs in rank three on six points, obtained by truncating a partition matroid with two further singletons. Complementation gives the other orientation. The nested pair in Theorem 22 has gap −2.

## 2. Induction and two simultaneous blockers

Write f_S(y) = a_S−y(S). Recall the rank-slice identity

    f_S(y)+f_T(y) = j(S,T)+(1−y)(S ∩ T)+y(E−(S ∪ T)).       (1)

Use the induction, projections and notation of [Theorem 21 §§1–3](mixedgap_REPORT.md#2-reduction-to-a-colored-square). The statement is stable under duality, which exchanges the roles of the complements of H and C. We take n ≥ 2r. At each coordinate reduction, discard vacuous rows. Ordinary rows stay ordinary or disappear and gaps never decrease. Contraction in C or deletion outside H preserves the nested sizes. Deleting in C or contracting outside H leaves a compatible list. On deleting in H−C the H row follows from C since just one extra point remains. On contracting there the C row follows from the contracted H row. Use Theorem 21 whenever the remaining list is compatible.

On a tight ordinary row the node becomes two uniform nodes by (1). On a tight C row one has a uniform factor on C and a rank-two factor on the complement in which H−C has capacity one. This is a gammoid by partition and truncation. Duality handles a tight H row. The cases through eight points use exactly the [small base cases of Theorem 21](mixedgap_REPORT.md#8-exact-finite-part-and-scope), including disconnected nodes and small rank or corank. Hence assume n ≥ 9, all exceptional coordinates strictly fractional and all exceptional row slacks positive.

As before s is the minimum positive literal in the lift, g attains s, P is the matroid of relaxed g = 1 traces, and an allowed trace is a P-base satisfying N. The g = 1 mass in a representation of x by common bases is s, and each remaining trace is at most one exchange from a P-base. Write δ_S = f_S(x). A blocker of v has positive deficit p_S(v) = s f_S(v)−δ_S. We can assume every allowed trace has a blocker and the first limiting height on its ray is at least two, by single-vertex recovery. In particular each **sole** blocker has height at least two. Group C,H together as one color, giving each ordinary row its own color. Every trace has just one color, since (1) gives

    δ_S+δ_T ≥ s(f_S(v)+f_T(v))       if j(S,T) ≥ 0.             (2)

Here and below trace statements about blockers concern allowed traces only. A compatible pair of blockers S at v and T at w satisfies

    0 < p_S(v)+p_T(w) ≤ s min(f_S(v)−f_S(w), f_T(w)−f_T(v)).   (3)

**Two-vertex step.** For differently colored v,w, let v have ordinary color J. The J drop f_J(v)−f_J(w) must be at least two. Also at least one of the blockers L at w must have drop f_L(w)−f_L(v) at least two. In particular adjacent allowed traces have the same color.

Here are the details for several blockers. Put b = f_J(v), d_L = f_L(w), p = p_J(v), q = max p_L(w) over the blockers at w. If the asserted step fails, the J drop is one or all the other drops are one, by (3). Use the polygon

    α,β ≥ 0,   α+β ≤ s,
    bα+(b−1)β ≤ δ_J,   (d_L−1)α+d_L β ≤ δ_L for all these L.

The last two types of inequalities can only strengthen the true ones. The polygon reaches total s since p+q ≤ s by (3). Its axis intercepts are δ_J/b and the least δ_L/d_L, since all deficits are at most s. Every other exceptional row is safe throughout. Either the one-ray argument has finished or these intercepts are feasible, and a limiting L on the second axis has d_L ≥ 2. Thus the partner facet comparison of [Theorem 19 §3](pavingnode_REPORT.md#3-a-unit-change-in-just-one-of-the-two-rows-suffices) holds using this limiting L on that axis. In particular a smaller partner height at most one is at most half the larger one for unequal positive heights. Equal heights one give caps on the total. If the J drop is one take the largest-α endpoint whenever a second equation is needed. If all L drops are one take the largest-β endpoint. On that side of a fixed-total slice all possible active row equations are true equations with coefficient difference one. As in that proof a contact with a higher partner facet imposes cell thresholds α ≥ A, β ≥ B, α+β ≥ D. Use (A,B) if A+B ≥ D and otherwise the designated endpoint at D respecting the two individual thresholds. The whole slice is feasible before imposing those thresholds. Any positive individual threshold used for recovery is a true cell equation. This gives integral recovery and induction exactly as there.

**Some ordinary color occurs.** Otherwise there are only the two potential blockers C,H. Neither alone can block all eligible mass, since averaging its height over that mass gives at most δ_S/s. Take a trace safe on C and one safe on H. Unless one is safe on both, the H and C heights respectively decrease and increase by at least one between the traces. But

    f_H(v)−f_C(v) = 1−v(H−C) ∈ {−1,0,1}.

Thus both changes are one. The two traces have height pairs (d,d−1) and (d−1,d) in H,C order with d ≥ 2. Both δ values are at least (d−1)s and below ds. Every eligible trace therefore has height sum at least 2d−1, since one height must be at least d. Averaging gives δ_H+δ_C ≥ (2d−1)s. This supplies the same deficit bound p+q ≤ s and the preceding true unit-drop polygon works without compatibility.

## 3. The improving switches

Among ordinary-colored traces take v of minimum such height b and let J be its color. A P switch from v−J to J−v is improving. Each improving single is forbidden by adjacency and minimality. By the [vertex cover estimate of Theorem 21 §3](mixedgap_REPORT.md#3-start-at-minimum-height), there is a matching of b improving switches. This part uses only the one-switch property and x(J)−v(J) > b(1−s).

A forbidden single violating an ordinary row will be called ordinary. No other forbidden neighbor can be adjacent to it, since every other row is compatible with its violated row by (1), and only one r-set violates that row. Thus its improving edge shares neither endpoint with any other improving edge. The nonordinary singles violate C or H or both. Among matched switches at most one can violate C since it must add the unique missing C point at a tight v. At most one can violate H since it must remove the unique point outside H at a tight v.

We use the following bounds directly from (1), using 0 < s ≤ 1/2. For a blocker L distinct from J, of height d at another trace,

    (b+d)s > δ_J+δ_L ≥ j(J,L)(1−2s) + m_L s,                (4)
    m_L = n−4 for L ordinary,   n−5 for L = C or H.

Indeed the number of intersection and exterior points is n−|J|−|L|+2(a_J+a_L−r−j). Some different color must occur by averaging J over the eligible mass.

The maximum heights for ordinary rows, C and H are at most r−1, r−2 and min(r−1,n−r−2) respectively. Hence r ≥ 4. For r ≥ 5 we have b ≥ 3. In fact b = 2 against another ordinary color would require 2+r−1 > n−4. Against the nested color it would require 2+r−2 > n−5 at n = 2r or 2+r−1 > n−5 at n ≥ 2r+1. All fail for r ≥ 5. At r = 4, b = 2 is possible only for n = 9 and only against H of height three.

## 4. At least three matching edges

Assume b ≥ 3. At least one matched single is ordinary. On the b matched pairs the only possible additional fundamental edges of P are between two nonordinary switches. If there are two such switches, v is tight on C and H. One switch takes the selected point of H−C to the missing C point, and the other takes the unique selected point outside H to the missing point of H−C. Indeed the violating C switch needs the missing C point and the violating H switch needs the unique outside removal. The remaining cross edge within H−C cannot occur. It would be improving but could violate neither C nor H, and an ordinary violation cannot share an endpoint with another improving edge. Thus there is at most one extra edge. The matching is unique on any subcollection of its pairs, so all b switches form a P-cube by the fundamental circuit argument in [Theorem 21 §7.2](mixedgap_REPORT.md#72-a-further-independent-switch).

Every matched double using an ordinary single is allowed since it is adjacent to two distinct violations, one ordinary. Its J slack is b−2, so it has a different color. **All these doubles have the same color.** For a triple with at least two ordinary singles all doubles are allowed. The triple must be allowed too by the three-pair parity exclusion of Theorem 21 §2, so the doubles are joined by adjacency. For a triple with two nonordinary singles the remaining ordinary edge removes a C point and adds a point outside H, by the description just given. The triple is tight on C and H and hence allowed. Again it joins both required doubles. These triangles link all doubles involving an ordinary edge, since each such double can be linked to one using a fixed ordinary edge.

An ordinary common color L is impossible. By §2, each double has drop two on L against v. Every matched edge occurs in such a double, so all b removed points belong to L. Its height d at a double is at most r−1−b+2. This gives b+d ≤ r+1 ≤ n−4 for r ≥ 5 or for r = 4 and n ≥ 9, contrary to (4).

The common color must therefore be the nested one. On each double some blocking row C or H has drop two. In particular both removals belong to H and both additions lie outside C. Thus **all** matched singles are ordinary. Every pair of switches has both removals in C or both additions outside H. If any removal lies outside C then its pairs with all other switches force every addition outside H. Otherwise all removals lie in C.

If a double uses drop two on C and all removals lie in C, then b+d ≤ b+(r−2−b+2) = r ≤ n−5, impossible. In all remaining cases every addition lies outside H and some double uses drop two on H. Indeed if all removals lie in C and no double uses C, all use H. In this case at least b points outside H are absent from v, so v(H) ≥ 2r+1+b−n. Hence

    b+d ≤ b+r−1−v(H)+2 ≤ n−r.

For r ≥ 5 this also contradicts (4).

## 5. The remaining rank-four configurations

First suppose b ≥ 3. Now r = 4, b = 3 and v is disjoint from J. From (4) and d ≤ 3 we have n ≤ 10. On H, v contains all three removals, so v(H) = 3 and d = 2. Hence n = 9. There is one selected exterior point o and the three additions are all remaining exterior points. J consists of these additions and one point of H. Thus j(J,H) = 1. By (4), 5s > 1+2s, giving s > 1/3.

In fact v contains exactly one point of C. It contains at least one since |H−C| = 2. If it contained two, one ordinary single would retain both, violating compatibility of its ordinary row with C. Thus both points of H−v are in C. We show that both are loops of P.

Write the three matched edges as aᵢ → zᵢ. Let u be in H−v. If o → u were possible in P and u ∈ J, take this improving edge together with two matched edges. It violates H, contradicting §4, which proved that every matching of b improving edges has only ordinary singles. If o → u were possible with u ∉ J, make it together with any matched edge. This works since o cannot be the source for zᵢ by isolation among improving edges. Contracting the unchanged base points makes zᵢ parallel to aᵢ. The single o → u violates H. The double is allowed by its adjacency to two different violations. Its J height is two, so it cannot have color J by minimality. Nor can it have a different color since the J drop from v is only one, contradicting §2.

Suppose aᵢ → u is possible. If u ∈ J this contradicts isolation of the matched edge. Otherwise the resulting neighbor is allowed. It retains three H points, has at most two C points and is adjacent to the ordinary violation on i. Its color is J. Switch also a distinct matched edge j. This is possible by the same parallel argument. The resulting trace is adjacent to the ordinary violation on j, hence allowed. It must still have color J but its height is now two. This contradicts minimality.

It follows that neither point of H−v can replace a base point, as claimed. But two P-loops have combined x mass at most 1−s, less than 2s. This excludes the case.

Now suppose b = 2. By §3, n = 9 and r = 4. Every blocker distinct from J must be H of height three. There must be a trace w of that color, necessarily E−H. Also δ_J ≥ 5s−1 since J has five exterior points. Thus δ_J < 2s forces s < 1/3. By (4) this implies j(J,H) = 0, so w contains exactly two J points.

At w every P exchange improves H and must be forbidden. An allowed neighbor would retain the H color at height two. Such a single can violate neither H nor C since it contains just one H point. The same matching bound at w gives three disjoint switches, isolated as above. All their doubles are allowed and must be colored J. H is the sole blocker at w, so the drop on J is two on every double by §2. All three removed points must be in J, contradicting |w ∩ J| = 2. ∎

## 6. Example and checks

**EXACT.** In rank five on 0 through 9 take C = 1239, H = 012349 and the ordinary rows

    01478 02578 13578 12678 34678 02456 04679
    04589 14568 23458 02367 01569 35679.

These bounds give the full base polytope. At a tight row the product descriptions of §2 are integral, and with no tight row a vertex is a vertex of the rank slice of the box. The [checks](../code/nested/README.md) give 229 bases, all 26,106 unordered distinct pairs strongly orderable by two programs. The connectivity function is at least min(3,|X|,10−|X|) on each cut. The differences of adjacent bases on each of the two indicated faces span dimension eight, so both inequalities are facets. A connected rank slice determines the supporting normal of a facet up to positive scaling and addition of a constant vector. A proper subset indicator is therefore unique in its orientation. The gap −2 cannot be avoided by a compatible description.

There is no nontrivial product cut. At each of the twelve interior product levels at least one half fails strong orderability by both programs, giving split rigidity by the [level criterion](onesided_REPORT.md#2-splitting-base-polytopes-any-partner-m2). Contracting 7,8 and deleting 9 gives P7, so this node has no gammoid cover by the [P7 obstruction](gcnine_REPORT.md). The M(K₄) control is excluded by the parity step and C10P by the facet projection test of [Lemma H](alln_REPORT.md).
