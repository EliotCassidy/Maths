# Several hyperplanes through a common circuit

## Summary

- **PROVED with computer-assisted base cases, Theorem 30.** At one exceptional SBO node allow arbitrarily many size r+1 hyperplanes through a single size r−1 circuit, with disjoint pairs of extra points and compatible circuit-hyperplanes. This also works dually. Among Proposition 17 partners the result is WUC and affine ICP in every degree.
- The new negative gaps occur **between** the hyperplanes. At a minimum of the circuit slack a residual slack identity separates their blockers. A change of blocking hyperplane forces two loops of the relaxed trace matroid.
- **EXACT.** [Replay](../code/star/README.md) includes the finite base cases and a ten-point split-rigid example with a P7 minor and three indispensable mutually incompatible facets.
- **OPEN.** Several such families together, general incompatible rows, unrestricted Conjecture N and the general SBO question. These are internal research results.

## 1. Statement

**Theorem 30.** Use the [presentations of Theorem C](coning_REPORT.md#2-presentations) with one exceptional SBO node N of rank r on n elements, and the other nodes as in [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes). Suppose the box, rank equation and the following rows y(S) ≤ a_S describe B(N).

* One row C of size r−1 and capacity r−2.
* Any number of rows Hᵢ = C ∪ Mᵢ of capacity r−1, where the Mᵢ are pairwise disjoint two-element sets outside C.
* Ordinary rows of size r and capacity r−1. For each ordinary row S and every other row T require j(S,T) = a_S+a_T−r−|S ∩ T| ≥ 0.

Then the presentations have WUC and affine ICP in every degree. The same holds for the dual description, with several size r−1 circuits in one size r+1 hyperplane and disjoint omitted pairs.

Call C and its Hᵢ together the star. The gaps j(C,Hᵢ) and j(Hᵢ,Hⱼ) for distinct indices are −2 and −1 respectively. This differs from [Theorem 29](groups_REPORT.md), where each special row could have at most one incompatible neighbor. We assume at least two Hᵢ since otherwise that theorem applies.

**Intrinsic criterion.** In particular suppose r ≥ 3, N is SBO, there is exactly one circuit C of size below r, it has size r−1, and every hyperplane has at most r+1 points with every size r+1 hyperplane containing C. Then the theorem applies. Indeed C is closed, since adjoining a point in its closure to a basis of C would give a second short circuit. Two hyperplanes through C intersect precisely in C, since a further common point raises its rank to r−1. For a set of rank at most r−2, dependence requires containing C and being contained in its closure, hence only C needs a row. At rank r−1 it suffices to use hyperplanes. Sizes at most r−1 are automatic and a size r hyperplane containing C follows from C. Every remaining size r hyperplane is a circuit-hyperplane. It meets C in at most r−3 points since any r−2 points of C span C. It meets any other hyperplane in at most r−2 points since any r−1 of its points span it. This proves the claimed description and gaps.

## 2. Reduction

Use the induction on partner levels, exceptional size and face dimension of [Theorems 23–24 §2](clusters_REPORT.md#2-induction-and-colors). Complementation gives the dual version. Write q = n−r. We **do not** assume r ≤ q in the star orientation. Rank or corank at most two gives a gammoid.

Ordinary rows stay ordinary or disappear under coordinate restrictions. Cross gaps with them never decrease. Contracting in C preserves the shape. Deleting in C removes its row and makes the Hᵢ ordinary, with pairwise intersection of size r−2. Deletion outside C preserves C and makes any affected Hᵢ redundant. Contracting outside C makes C ordinary and leaves at most the Hᵢ containing the contracted point, in which case that row implies the new C bound. Use [Theorem 21](mixedgap_REPORT.md) for a compatible list.

At a tight ordinary row the other rows are automatic. At a tight C the factors are uniform on C and rank two on its complement with the pairs Mᵢ of capacity one. At a tight Hᵢ the other Hⱼ follow from C since only one unit lies outside Hᵢ. Inside Hᵢ one has rank r−1 and the C bound, and outside one has rank one. The inside factor is dually rank two with Mᵢ of capacity one. All these factors are gammoids by partition and truncation. These descriptions also prove integrality of the polytope specified by such a list, since a vertex where no row is tight is a vertex of the rank slice of the box.

Use §6 through nine elements. Assume n ≥ 10, and all N coordinates fractional and all row slacks positive at the lifted point x. We recall the ingredients from [Theorems 23–24 §§2–4](clusters_REPORT.md#2-induction-and-colors).

* Let s be the smallest positive literal value in the lift, attained by g. Thus 0 < s ≤ 1/2 and s ≤ xₑ ≤ 1−s on N. The relaxed traces at g = 1 are bases of a matroid P. Call a P-base **allowed** when it satisfies N. In a common-base representation of x, mass s uses allowed traces and the rest uses traces at most one switch from P-bases.
* Write f_S(y) = a_S−y(S), δ_S = f_S(x) and p_S(v) = s f_S(v)−δ_S. A blocker has p_S(v) > 0. Assuming all removals fail, each allowed v has a blocker of height f_S(v) ≥ 2. For any compatible rows,

      f_S(y)+f_T(y) = j(S,T)+(1−y)(S ∩ T)+y(E−(S ∪ T)).        (1)

  Thus p_S(v)+p_T(v) ≤ 0. The blockers of a trace form one color, either a single ordinary row or the star. Adjacent forbidden sets have the same color of violation by (1). An ordinary violation is isolated, since only the ordinary row itself violates that bound.
* At differently colored allowed traces v,w, each blocker drops in height toward the other trace and on **each** side some blocker drops by at least two. This is the two-vertex polygon of §2 there, which only needs compatibility across the two blocker lists. Indeed for any blockers S,T at v,w respectively,

      p_S(v)+p_T(w) ≤ s min(f_S(v)−f_S(w), f_T(w)−f_T(v)).      (2)

  If every drop on one side is one, the maximum deficits sum to at most s. The removal polygon reaches total s with unit coefficient differences on that side. The partner comparison and integral recovery in the cited proof apply verbatim, including when several rows block on the other side. Thus adjacent allowed traces have the same color.
* For any blocker J at v of height b, there is a matching of b P switches from outside J into J by the [vertex cover estimate](mixedgap_REPORT.md#3-start-at-minimum-height). Call these improving switches. A matching unique on its endpoints gives a cube of P-bases by the [fundamental circuit argument](mixedgap_REPORT.md#72-a-further-independent-switch). On a three-switch cube the four alternate corners cannot be allowed with all four others forbidden. Contract and delete to the six points, then apply IDP for two SBO matroids against the three pairs at all halves.

## 3. Start at an ordinary blocker

Suppose an ordinary color J occurs. Take an allowed v of that color of minimum J height b. There must be a different color, since averaging over the mass s would otherwise give δ_J > δ_J. For any blocker of height d in a different color, (1) at x gives

    b+d > n−4 for another ordinary row,     b+d > n−5 for a star row.    (3)

Indeed the intersection and exterior in (1) together have size n−4−2j or n−5−2j respectively, and j(1−2s) ≥ 0. Maximum heights on ordinary, C and H rows are respectively at most min(r−1,q−1), min(r−2,q−1), min(r−1,q−2). Hence b ≥ 3. For b ≤ 2 the ordinary comparison requires max(r,q) ≤ 4, and the two special comparisons require respectively r ≤ 5, q ≤ 4 or r ≤ 4, q ≤ 5.

All improving singles are forbidden by minimality and adjacency. Fix a matching of b. Write c = f_C(v), so

    |v−C| = c+2,      f_Hᵢ(v) = c+1−|v ∩ Mᵢ|.                  (4)

There are at most two star violations in the matching. For c ≥ 2 no star row is tight. For c = 1 only one Hᵢ can be tight, and violating it requires removing the unique selected point outside it. For c = 0 every star violation removes one of the two points outside C. Thus some matched violation is ordinary. Such a switch shares no endpoint with another improving edge by isolation.

**The matching gives a cube.** Only two star switches could give an alternating cycle. In that case c = 0. At most one target is the missing C point, so one switch violates a tight Hᵢ by adding a point of Mᵢ. Its source is exterior to Hᵢ and the other source is the selected point in Mᵢ. Exchanging the latter for the missing mark of Mᵢ preserves every star count. This cross edge cannot occur since it would be improving and adjacent to a star violation.

Every double involving an ordinary switch is allowed by isolation and has a color different from J by minimality. These doubles have the same color B. For triples with at least two ordinary switches this follows by parity and adjacency. For a triple with two star switches and one ordinary, again c = 0. The ordinary switch removes inside C and adds outside C and all tight Hᵢ by (1) at v. The resulting triple satisfies C, since it removes a C point and adds at most one. A violation of Hᵢ would require all three targets to be in Hᵢ. At least one star target is outside C and is a mark of a tight H, so by disjointness this could only be that tight H, which omits the ordinary target. Thus the triple satisfies the entire star. If the star double is forbidden the triple cannot violate an ordinary row by isolation, and if allowed use parity. These triples connect the doubles since the pairs involving an ordinary switch form a connected graph on the matching.

On each of these doubles some B blocker K drops by two toward v. Thus both switches remove in K and add outside it. Call K a witness of height d = a_K−v(K)+2. If B is ordinary, all b sources are in K and all b targets outside K. Hence b+d ≤ min(r+1,q+1) ≤ n−4, impossible by (3). So B is the star and all targets miss C.

## 4. No star can witness these doubles

If any one Hᵢ witnesses and all b switches lose it, then b+d ≤ min(r+1,q), by counting sources inside Hᵢ and absent points outside it. This contradicts (3) since max(r,q−1) ≥ 5 for n ≥ 10.

Suppose some source lies outside C. It belongs to exactly one mark pair since it participates in a witnessed double. If its switch is ordinary, pairing with every other switch forces that same Hᵢ throughout these pairs, just excluded. If its switch is a star violation and is the only one, the same argument applies. With two star violations, both remove outside C, and both must add marks since no target lies in C. By (4) they remove the two selected marks of distinct tight Hᵢ,Hⱼ and each adds the missing mark of the other pair. Their double preserves all star counts and is allowed by isolation of ordinary violations. By the triple with an ordinary switch it also has color B. Yet no star row contains both sources. This is impossible.

Thus all b sources lie in C and all singles are ordinary. Every pair needs a witness. For a C witness, v(C) ≥ b, and the q absent points include b targets outside C as well as C−v. Hence

    b+d ≤ min(r,q+1) ≤ n−5.

For an Hᵢ witness the same counts, using v(Hᵢ) ≥ v(C), give

    b+d ≤ min(r+1,q+2).

Thus (3) requires q ≤ 5 and r ≤ 6. At q = 4, n ≥ 10 implies r = 6, but b ≤ q−1 and d ≤ q−2 give b+d ≤ 5. We are left with q = 5 and r = 5 or 6. Now b+d ≥ r+1 forces v(Hᵢ) = v(C) = b for every witness. All witnessing mark pairs lie in the absent points outside C, of which there are

    q−(r−1−b) = 6−r+b ≤ 4

since b ≤ r−2. At most two disjoint pairs fit. One witnessing pair cannot suffice by the common H bound. With two, they occupy all four points. Three or more distinct targets among these points hit both pairs, so a double using one target from each has no witness. This excludes every ordinary color.

## 5. Only the star blocks

Choose an allowed v minimizing c = f_C(v) over **all** allowed traces. Since the eligible mass s contributes at least sc to δ_C, the center does not block anywhere at this minimum.

For distinct leaves put O = E−(Hᵢ ∪ Hⱼ). On the rank slice

    f_Hᵢ(y)+f_Hⱼ(y) = f_C(y)+y(O),
    p_Hᵢ(v)+p_Hⱼ(v) = p_C(v)−(x−sv)(O) ≤ 0.                    (5)

This substitutes for compatibility on the minimum level. Every allowed trace there has exactly one blocking leaf. For two traces at this level with different leaves, (5) at both traces gives precisely (2). Thus the unit-drop argument applies and both drops are at least two. In particular adjacent allowed traces at this level have the same leaf.

**General form of the comparison.** For arbitrary matroid rank rows, let I = S ∩ T, U = S ∪ T and Δ = r(S)+r(T)−r(I)−r(U). Direct expansion gives

    p_S(v)+p_T(v) = p_I(v)+p_U(v)−(1−s)Δ.

Thus on any set of allowed traces where the right side is nonpositive for each pair of distinct possible blockers, there is a unique blocker at each trace and (2) holds there. In particular this works for a family with a common pairwise intersection I and spanning pairwise unions on the minimum-I-slack level, provided all blockers on that level come from the family. Averaging over the full eligible mass makes I safe at its minimum, and every spanning U is safe because its slack is exterior mass. Submodularity gives Δ ≥ 0. Dually one can use independent intersections and a fixed union at minimum union slack. In general the simultaneous safety of these intersections and unions is unresolved.

Fix one occurring leaf Hᵢ and among the minima with that leaf choose v minimizing b = f_Hᵢ(v) ≥ 2. By (4), c ≥ 1. Every Hᵢ-improving single is forbidden. Entering C contradicts minimality of c and entering Mᵢ preserves c and would preserve the leaf while lowering b.

Take a matching of b such switches. As c ≥ 1 at most one can violate the star. Hence this is a cube by ordinary isolation and every double is allowed. No matched target belongs to C, since a double through it would lower c. Thus both available marks of Mᵢ must be targets, b = 2 and c = 1. In fact **no** improving edge can enter C. Such an edge would be disjoint from at least one of the matched ordinary violations, since sharing an endpoint with an ordinary violation is impossible for another forbidden single. They give a double by the same isolation, again lowering c.

At the matched double w, the leaf must change since the Hᵢ height becomes zero. Write Hⱼ for the new blocker. Its drop toward v must be at least two and c is unchanged, so both sources were in Mⱼ and f_Hⱼ(w) = 2.

**The two points of C−v are loops of P.** Suppose u there can replace a selected point. Its source must lie in Hᵢ by exclusion of improving edges entering C, and hence lies in C since v misses Mᵢ. Combine this switch with a matched ordinary switch. Here the matched source cannot reach u since that would be improving into C. Thus the matching on the four endpoints is unique. The double is allowed by isolation of the matched violation. It has center slack one and Hᵢ height one. It cannot retain leaf i, yet its drop of just one from v precludes a different leaf by (5) and the polygon. This proves the loop claim by the fundamental circuit criterion.

The loops together have x mass at most 1−s by the one-switch property. Each of the r−3 selected C points has absence at least s. Hence

    δ_C = (1−x)(C)−1 ≥ (r−2)s.

Since |O| = q−3, (5) implies

    4s > δ_Hᵢ + δ_Hⱼ = δ_C + x(O) ≥ (n−5)s,

impossible at n ≥ 10. This finishes the induction subject to the following base cases. ∎

## 6. Exact base cases and example

**COMPUTER-ASSISTED.** Through eight elements and at rank or corank three on nine, use the same cases as [Theorems 23–24 §8](clusters_REPORT.md#8-exact-base-cases-and-example). At rank four on nine use the [KF census](nine_REPORT.md) in both orientations. Here are details justifying the filter for the new shapes.

In the star orientation r = 4 or 5. A size r−1 set all of whose one-point extensions are nonbases must be C. Those extensions form a clique under adjacency, so none can be an isolated ordinary violation. A different set of that size belongs to at most one Hᵢ, since the intersection of two is C. Extend outside that Hᵢ if present, avoiding the one possible point completing C. This gives a contradiction. Similarly a size r+1 set all of whose r-subsets are nonbases must be an Hᵢ. If it contains C but is not such a leaf, omit one C point to avoid all violations. If it misses part of C, every leaf covers at most one r-subset unless it is the set itself, and there are at most three leaves. Ordinary violations are again impossible by adjacency. Thus the center and leaves are recovered exactly. The remaining nonbases are exactly the ordinary rows.

In rank four, allowing the dual orientation, the detected triples are either just one triple or triples meeting pairwise in one point. The detected five-sets are either just one set or sets meeting pairwise in three points. Consequently every pair is independent, every six-set spans, and every four-set has rank at least three. Otherwise all triples through a pair, all five-sets of a six-set or all triples of a four-set would be detected, respectively. These bounds imply 3-connectivity on all cuts. Thus the census applies. Of 52,092 types the [filter](../code/star/filter.py) retains 1,610. All passed the independent integer proof-tree checker of [Theorem 12](onenode_REPORT.md), with 2,609,238 nodes in the recorded run. The tree criterion gives the single-ray step with Proposition 17 partners as in Theorem 21.

**EXACT example.** On 0 through 9 take rank five, C = 0123 and H₁,H₂ = 012345,012369. Take ordinary rows

    01478 02578 13578 12678 34678 03579 12489 35689 02479 04689 04567 45789.

The [checks](../code/star/README.md) give 226 bases and two programs verify strong orderability on all 25,425 distinct base pairs. Connectivity satisfies λ(X) ≥ min(3,|X|,10−|X|). On each special face, differences of adjacent bases span dimension eight. Thus each is a facet with its indicated subset normal unique in that orientation on the rank slice. No description by subset bounds as in Theorem 29 can omit one or group all three. No nontrivial cut gives a product on all levels. At each of the fourteen interior product levels at least one half fails strong orderability by both programs, giving [split rigidity](onesided_REPORT.md#2-splitting-base-polytopes-any-partner-m2). Contracting 7,8 and deleting 9 gives P7, so the [P7 obstruction](gcnine_REPORT.md) rules out a gammoid cover.

**Controls.** M(K₄) against opposite pairs fails the parity step in §2. C10P fails the projection condition of [Lemma H](alln_REPORT.md). The argument uses more than IDP and does not settle [the arbitrary paired reduction](nodecube_REPORT.md#1-theorem-15).
