# Arbitrarily many nested pairs at one SBO node

## Summary

- **PROVED with computer-assisted base cases, Theorem 29.** Remove the minor exclusions of [Theorem 24](clusters_REPORT.md). One exceptional SBO node can have arbitrarily many nested pairs and singleton groups of the specified sizes, with nonnegative gaps across groups. Among Proposition 17 partners the presentations have WUC and affine ICP in every degree.
- **PROVED by hand.** Both remaining rank-five induction steps, on ten and eleven elements up to duality. In the last case two forced single exchanges contradict strong orderability on a pair of bases that survives every compatible completion.
- **EXACT.** [Replay](../code/groups/README.md) for the local calculations and the inherited base cases through nine elements. No census on ten or eleven elements is assumed.
- **OPEN.** Other incompatible groups, unrestricted Conjecture N and the general SBO question. This is an internal research proof.

## 1. Statement and reduction

**Theorem 29.** In the [presentations of Theorem C](coning_REPORT.md#2-presentations) allow one SBO node N of rank r on n elements, with the other nodes as in [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes). Suppose the box, rank equation and rows y(S) ≤ a_S describe B(N). Partition the rows into any number of groups of the following kinds.

* One ordinary row of size r and capacity r−1.
* A special group with a C row of size r−1 and capacity r−2, an H row of size r+1 and capacity r−1, or both with C ⊂ H.

For rows S,T of different groups require |S ∩ T| ≤ a_S+a_T−r. Then the common-base polytope has WUC and affine ICP in every degree.

We continue the **induction** in [Theorems 23–24 §§2–5,7–8](clusters_REPORT.md), using the same reductions on partner levels, coordinate minors and tight faces. We give the missing interior steps. Recall the following notation and facts from that proof.

* At the lifted target x choose the minimum positive literal s, so 0 < s ≤ 1/2. Every N coordinate lies in [s,1−s]. The relaxed traces setting the chosen literal to one form the bases of P. A P-base satisfying N is **allowed**. In the common-base average, mass s uses P-bases and the rest uses traces at most one exchange away. Thus if s > 1/3, P has at most one loop and at most one coloop. Two loops would have combined weight at least 2s but at most 1−s. Use absence for coloops.
* Assume the removal steps all fail. Put f_S(y) = a_S−y(S). Each allowed trace v has a color, the group of all its blockers S with s f_S(v) > f_S(x), including one of height f_S(v) ≥ 2. Adjacent allowed traces have the same color. For blockers of heights b,d in different colors,

      b+d > n−4−ε₁−ε₂,                                        (1)

  where ε is one for a special group and zero otherwise. For two differently colored traces at exchange distance two, each has some blocker whose height drops by two at the other trace.
* A forbidden set violates just one group, its **label**. Adjacent forbidden sets have the same label. If S is tight, every row of another group is satisfied. If two rows of different groups are tight at v, their union contains v and their intersection lies in v. This follows by adding the slacks as in [equation (1) there](clusters_REPORT.md#2-induction-and-colors).

In each occurring color choose an allowed v minimizing the sum of its group slacks. By §§4–5,7 of that proof there are at least two colors and we need consider only r = 5, n = 10 or 11. We may choose a special color A whose minimum has a blocker J of height b = 3. Indeed only ordinary colors are impossible by §4. If every special minimum has maximum blocking height two, (1) permits only one special color and forces an ordinary minimum of height four at n = 10. Its cross doubles cannot have ordinary color. In §4 a common special witness gives b+d ≤ 5, contrary to (1), and opposite choices require b−2 ≤ r−4. This uses no limit on inactive groups. Height four in a special color is excluded by the size bounds at ten and §5 at eleven. At ten, dualize if necessary to take J = C. Thus either v misses J = C or n = 11 and v meets J = H in one point.

## 2. Three switches

Call an exchange at v in P **improving** if it moves into J from outside. Write i for a switch aᵢ → zᵢ and v+i for the resulting set. By [§§3–4](clusters_REPORT.md#3-minimizing-within-a-color) all improving singles are forbidden, and there is a matching of three improving switches. They give a cube of P-bases. Singles with different labels cannot share an endpoint. A repeated label D has both rows tight, with switches

    selected mark → missing C_D point,     exterior point → missing mark.     (2)

The marks of a nested group are the two points in H−C. In (2) the mark-to-mark cross edge is impossible. The other matched switch removes from C_D and adds outside H_D. Only the two displayed targets can occur on any edge with label D, since H_D−v consists of these targets.

All doubles using two matched switches of different labels are allowed of one color B distinct from A. Each improving edge, even an additional one, occurs on such a B double with a matched edge of another label. On each double a blocker K of B has drop two toward v, so both switches **lose** one point of K. We call such a K a witness, of height d = f_K(v)+2. All improving edges remove inside the largest B row and add outside the smallest. No improving single has label A or B.

Here are all possibilities, using (1) and the counts in §4 of the earlier proof.

1. **Common tight witness.** A witness K lost by all three matched edges has d = 2. Then n = 10 and K is special. All improving edges lose K, since their violated rows are tight at v in other groups.
2. **Opposite choices.** No witness is lost by all three. Two switches with repeated label D lose respectively only C_B and only H_B, and the third loses both. One B mark is added and the other removed, so v meets C_B and H_B in counts differing by one. Both rows witness and have the same d. They cannot be tight since each improving switch would lose both. At least two sources are in C_B, hence d = 3. Exactly two sources are in C_B and all three are in H_B. The remaining two points of v are outside H_B. Of the three targets just one is in H_B, a mark. Both points of C_B−v are unused targets, meaning points outside v distinct from the three matched targets.
3. **Common witness of height three.** K is ordinary at ten or H_B at eleven. Indeed a common C gives d ≤ 2 by counting sources. A common H at ten gives d ≤ 2 by counting targets outside H. The ordinary and H rows have d ≤ 3 by counting sources, and (1) excludes ordinary B at eleven. Here v ∩ K consists of the three sources and K−v consists of all unused targets.

In case 3 all additional improving exchanges lose K too. For H_B, otherwise an improving edge adds a mark, necessarily an unused target, and must lose C_B. On its cross double C_B witnesses with d ≥ 3 by (1), hence v(C_B) ≤ 2. Some matched source is outside C_B. Its switch must have the same label as the new edge since they cannot lose a common row. The new edge starts at a different matched source, since it removes from C_B and all selected H_B points are matched. Thus its label repeats on the matching, impossible for an unused target by (2).

## 3. Tools for extra exchanges

For a witness K let G = x(J)−v(J)+x(K)−v(K). As in [§5](clusters_REPORT.md#5-a-gain-bound-and-the-twelve-point-case),

    G > (3+d)(1−s)−2.                                          (3)

When every P exchange at v has nonpositive total gain on J,K, pairing differences to P-bases gives G ≤ 2(1−s), allowing two for the extra switch on mass 1−s. This excludes d = 3 and forces s > 1/3 for d = 2.

We spell out the local rules used below. Write e = c → u for an extra P exchange. A matching unique on its endpoints gives a cube in P by the [fundamental circuit argument](mixedgap_REPORT.md#72-a-further-independent-switch). In particular an extra disjoint switch extends the cube if its source cannot reach any matched target or its target cannot be reached from any matched source.

* If a disjoint e extends the cube and v+e is forbidden, e loses some B row. This is fact 2 of the earlier §5. It holds even if e worsens J. Choose a matched i of a different label from e and a matched j of a different label from i. The triple is allowed by the three-pair parity argument for distinct labels or by (2) for a repeated label. Thus v+e+i is connected to v+i+j and has color B. Use drop two against v.
* Suppose e is J-neutral and v+e allowed. Whenever v+e+i exists and is allowed it has color A. By minimality J must have a mate, e must worsen it and i must fail to improve it. Call such an i **partial**. For J = C, e removes a mark and a partial i removes a different mark. For J = H use the added marks instead. Thus at most one disjoint matched switch can give such an allowed double.
* Suppose v+e+i exists and for every row violated by v+i, c is inside that row and u outside. Then v+e+i is allowed. Indeed e cancels the violation and cannot increase the count on a nested mate, by inclusion. A violation in another group is impossible by adjacency to v+i. In particular for a repeated label D and e disjoint from both its switches, c belongs to C_D and u is outside H_D by (2), so both doubles are allowed when they exist.

## 4. A common tight witness

Here J = C and v misses J. No J-neutral e can gain K. Such an e would violate K, be disjoint from the matching and extend its cube since its source outside K cannot start an improving exchange. But e could not lose any B row, by nesting. Thus (3) gives s > 1/3.

**K = C_B.** Both points c of v−K are coloops. Indeed any switch e from c must be J-neutral, extend the cube as above and have an allowed single. A violation would require a tight row missing c, necessarily in B by tightness of K. Yet the first rule of §3 forces e to lose a B row and so precludes such a violation.

For every row violated by a matched single, c is inside by tightness of K. The target u lies in such tight rows of at most one label, since intersections across groups are inside v. Nor can it lie in a tight row of a repeated label by (2). Thus at least two doubles with e are allowed by the last rule of §3, impossible by the second. This proves the coloop claim and contradicts s > 1/3.

**K = H_B.** We show both points u of K−v are loops. A switch e to u must be J-neutral and remove inside K. Its single is allowed since a violated row would be tight and contain u, hence in B. Neither K nor a tight C_B can be violated in this way. For the latter, if c is outside C_B and u inside it, a violation of C_B would require v(C_B) = 3. In this situation all three matched sources lie in C_B by tightness. Thus c would be unmatched and could not reach a matched target, as every improving switch loses the tight C_B. The cube would extend, forcing e to lose a B row, impossible.

If c is unmatched and no matched source reaches u, the cube extends. All matched violated rows omit u by tightness of K. At most one matched label can have such a row missing c, and a repeated label cannot. Again two allowed doubles are impossible.

It remains to exclude e from a matched source aᵢ. For each j of different label, e and j give a P double, since aᵢ cannot reach zⱼ by the label rule. Every row violated on j contains aᵢ by tightness against the row violated on i, and omits u by tightness against K. Thus the double is allowed. Consequently aᵢ must be an A mark and every such j partial. There is only one such j. Write k for the other switch with the label D of i. The two A marks are aᵢ,aⱼ, so k improves both A rows.

If aᵢ is the selected D mark, e and k give a P double by the missing mark-to-mark cross edge in (2). The double is allowed since k violates only H_D, which contains aᵢ and omits u. This contradicts k improving both A rows. Therefore aᵢ is exterior to H_D and k removes the selected D mark. Neither aₖ nor aⱼ can reach u, since the argument for any matched source reaching u requires an A mark and a repeated label. Thus e,k,j form a P triple by uniqueness on their endpoints. It is tight on C_D and allowed, since e is neutral there, k gains one and j loses one. But it is adjacent to v+e+j of color A and v+k+j of color B. This contradiction proves the loop claim.

## 5. Opposite choices

Use K = C_B, with d = 3. We first obtain s > 1/3. Let p be the selected B mark. All improving exchanges lose K except possibly those removing p, since every improving edge removes from H_B and adds outside C_B. A neutral switch gaining K from a source c other than p must remove outside H_B and add in C_B−v. It is disjoint from the matching and extends the cube. If both endpoints are outside J the source cannot reach a matched target, and if both are inside J the target cannot be reached from a matched source. Its single cannot be forbidden by §3 since it loses no B row. But both doubles with the repeated label D would be allowed, impossible.

Thus positive total gains are at most one and require removing p. Pairing to a P-base bounds the gain by the indicator of absence of p. On the extra exchange for mass 1−s allow two more. If that exchange restores p, it gains at most zero since p is a matched source outside J and K, so the bound still holds with absence measured on the actual trace. Hence G ≤ 3(1−s) and (3) gives s > 1/3.

Each point of v−H_B outside J is a coloop. It cannot start an improving exchange. Any neutral exchange there extends the cube and cannot lose a B row. Its single is therefore allowed and both doubles with D are allowed, impossible. There are two points in v−H_B. We are done unless n = 11, J = H and one of these points, say h, is the unique point of v in J. The other point is a coloop.

Of the three unused targets, two are in J and two in C_B. Every point in their intersection is a loop. Indeed it can only replace h, since an improving switch cannot add in C_B. Such a neutral switch would extend the cube by its target, lose no B row and give the same contradiction with D. Thus there is exactly one such point ℓ. Write u for the unused target in C_B outside J and t for the remaining one in J outside C_B.

Let j be the matched switch outside D. Since t cannot also be a loop it must receive an improving exchange. Otherwise only h could reach it and again the neutral switch would extend the cube, lose no B row and give the contradiction with D. Only aⱼ can start this improving exchange, by (2) and the label rule. The label F of j must have a tight H_F containing zⱼ and t. Indeed a single C or ordinary row cannot account for two different targets from the same source. If one violation uses C_F its missing point is also in H_F. Thus H_F contains v−aⱼ and both targets.

No matched source aᵢ can reach u. A switch from there to u would have an allowed single, since any violation must have the label of i by adjacency, and H_D and H_F both omit u. Combine it with a switch of another label. The double exists by absence of an improving cross edge, and is allowed by the tight-row rule of §3, as aᵢ belongs to every row violated by the other switch and u is outside. But both endpoints of aᵢ → u are outside J = H, so it cannot worsen the mate.

As ℓ is a loop, u must therefore receive e = h → u. This extends the matching cube by its target. The single is allowed since e loses no B row. Both doubles with D are allowed. The triple with the two D switches is tight on both D rows by (2), since e loses both. Thus it too is allowed and of color A by adjacency. Its J height is two, which cannot block against the B witness of height three by (1). Therefore C_A exists and blocks at height at least three, so the triple misses C_A. The two D targets in J must be the marks of A. This forces

    C_A = {h, zⱼ, ℓ, t}.

But h,zⱼ,t all belong to H_F. This exceeds the intersection bound of two.

## 6. A common witness of height three

By (3) and §2 there must be a J-neutral exchange e = c → u gaining K. Both endpoints are unmatched. It extends the cube since c cannot start an improving exchange. It loses no B row, so v+e is allowed.

At most one of the three doubles with e can be allowed. On the other hand, for a double to be forbidden some row violated by the matched single must omit c or contain u by §3. Each of these exceptions occurs in at most one label by tightness, and neither is possible for a repeated label. Hence the three labels are distinct and exactly one double is allowed. Its switch is partial and e worsens the mate.

Name the sources 0,1,2 with targets 5,6,7 respectively, writing i,k,j for the switches in that order. Take v = 01234, c = 3, u = 8. On i a violated row omits c, on k one contains u, and j is partial. Here and below strings denote sets, with a denoting the eleventh point. A tight H on i already omits 0 and a tight ordinary row violated on i contains v−0. Thus the first exception forces Cᵢ = 1245. A tight C on k has only one missing point, namely 6 if violated, and the same is true of an ordinary violation. Thus the second forces Hₖ = 023468.

Both triples with e,j and one of i,k must be forbidden, since each is adjacent to an A and a B double. The first is adjacent to the forbidden v+e+i, hence has the label of i. It is 14578 and misses part of Cᵢ, so it must be contained in Hᵢ. Similarly the second, 04678, has the label of k and lies partly outside Hₖ, so contains Cₖ. This forces

    Cᵢ = 1245 ⊂ 124578 = Hᵢ,       Cₖ = 0468 ⊂ 023468 = Hₖ.

The remaining required rows, up to naming unused points, are

| n | J | C_A | H_A | K |
|---|---|---|---|---|
| 10 | C | 5679 | 235679 | 01289 |
| 11 | C | 5679 | 235679 | 01289a |
| 11 | H | 3569 | 356789 | 01289a |

Indeed for J = C the selected marks are 2,3. For J = H the added marks are 7,8 and 3 belongs to C_A. In either case K consists of the three sources and all unused targets.

Now take

    X = 12369,     Y = 02458.

These are bases of N in every completion. X satisfies both A rows with one tight, and Y satisfies both rows of i with one tight. All other groups follow by compatibility. Any strong ordering fixes 2.

**A rank-four obstruction independent of the row description.** In any matroid, it suffices to find a rank-four minor with bases 1369 and 0458 and the following six nonbases to exclude SBO. The right column gives the certificates in our instance after contracting 2 and restricting to the union of the two bases.

| Nonbase | Exchange ruled out | Row violated after adjoining 2 |
|---|---|---|
| 1458 | 1 ↔ 0 | Cᵢ |
| 3569 | 1 ↔ 5 | H_A if J = C, otherwise C_A |
| 0145 | 1 ↔ 8 | Cᵢ |
| 0348 | 3 ↔ 5 | Hₖ |
| 0468 | 6 ↔ 5 | Cₖ |
| 0189 | {1,9} ↔ {4,5} | K |

Indeed the first three exclusions force 1 to go to 4, and the next two then force 9 to go to 5. Exchanging these two together changes 0458 to 0189. This contradicts strong orderability, which passes to minors. In our instance this also follows directly by adjoining 2 throughout. No assumption on the status of the other four-sets is needed. This finishes the induction. ∎

## 7. Scope and controls

The only computer-assisted part is inherited from [§8 of the previous report](clusters_REPORT.md#8-exact-base-cases-and-example). The [new local checks](../code/groups/README.md) audit the proof independently of those proof trees. The parity step in §3 uses IDP for two SBO matroids on the three pairs, excluding the opposite-pairs M(K₄) control. C10P fails the projection condition of [Lemma H](alln_REPORT.md). The last obstruction needs the subset condition in strong orderability, beyond single exchanges. It rules out a pattern in a failed induction, not an ICP counterexample. The [paired construction of Theorem 15](nodecube_REPORT.md#1-theorem-15) gives no guarantee of the row sizes or the compatibility between groups used here.
