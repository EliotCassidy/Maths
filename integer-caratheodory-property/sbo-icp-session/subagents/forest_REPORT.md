# Two stars and a bounded reduction for more stars

## Summary

- **PROVED with computer-assisted base cases, Theorem 31.** Allow two stars of [Theorem 30](star_REPORT.md), independently in either orientation, at one exceptional SBO node. The stars can overlap subject to compatibility across groups. Among Proposition 17 partners the presentations have WUC and affine ICP in every degree.
- **PROVED with the same base cases, Theorem 32.** For arbitrarily many such stars only three sizes of coordinate minors up to duality can require another step. They have (rank, corank) equal to (4,6), (5,5) or (5,6), with at least three special groups and one star with at least two leaves.
- **EXACT.** [Verification](../code/forest/README.md) includes the 192 additional nine-point types for the general reduction and a split-rigid example with a P7 minor and six indispensable special facets.
- **UPDATE.** [Theorem 52](multistar_REPORT.md) closes the listed induction steps for more groups. Incompatibilities across stars, unrestricted Conjecture N and the general SBO question remain open. These results are internal research proofs.

## 1. Statements

Use the [presentations of Theorem C](coning_REPORT.md#2-presentations), with one exceptional SBO node N of rank r, corank q and size n = r+q. All other nodes satisfy [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes). Suppose the box, rank equation and rows y(S) ≤ a_S describe B(N). Partition the rows into groups.

* An ordinary group is one r-set of capacity r−1.
* A special group is a **star**. In the forward orientation its center C has size r−1 and capacity r−2. Its leaves Hᵢ = C ∪ Mᵢ have capacity r−1, where the mark pairs Mᵢ are disjoint two-sets outside C. In the reverse orientation take the dual description, one size r+1 hyperplane with size r−1 circuits obtained by omitting disjoint pairs. Allow zero or one leaf too.
* Across groups require j(S,T) = a_S+a_T−r−|S ∩ T| ≥ 0. Ground sets of different stars need not be disjoint.

**Theorem 31.** With at most two special groups the common-base polytope has WUC and affine ICP in all degrees.

**Theorem 32.** The conclusion holds with any number of special groups if the following configuration is absent in the induced row lists of all coordinate minors, including the initial node.

1. Up to duality (r,q) belongs to {(4,6), (5,5), (5,6)}.
2. There are at least three special groups, and at least one has two or more leaves.

Take the coordinate minors by fixing entries on a nonempty face, removing those entries and subtracting the fixed ones from the rank and the respective capacities. Use the simplifications in [Theorem 30 §2](star_REPORT.md#2-reduction) separately in each group, dualizing for a reverse star. Ordinary rows stay ordinary or disappear. Cross gaps never decrease. A star reduces to at most one special group, possibly leaving just ordinary rows. On a tight exceptional row the other groups are automatic and the tight face reduces to gammoid factors by that same section. If every star has at most one leaf use [Theorem 29](groups_REPORT.md). Thus we can continue the induction on partner levels, exceptional size and common face dimension as in Theorem 30. Use §10 below through nine points. Assume n ≥ 10.

**A direct sufficient test for Theorem 32.** In each choice of three different stars select the center and two leaves of the first and one row from each of the other two. Write I and U for the intersection and union of the five selected rows. It suffices that for every selection there is no pair (r′,q′) on the list in either order satisfying

    0 ≤ r−r′ ≤ |I|,      0 ≤ q−q′ ≤ n−|U|.

In particular |U−I| ≥ 12 for every choice suffices. Indeed any row still special has retained its original kind, which requires all contractions inside it and all deletions outside it. A surviving branching star retains its original center and at least two original leaves. Thus the five surviving rows would give a selection with the displayed counts. This argument also applies if there are no such selections.

## 2. Blockers on a fixed center level

Use [Theorem 30 §2](star_REPORT.md#2-reduction) at the lifted target x with all exceptional coordinates fractional and all exceptional row slacks positive. The minimum positive literal value is s ≤ 1/2, attained by g. The traces at g = 1 after relaxing N are bases of a matroid P. Call a P-base **allowed** when it satisfies N. In a common-base representation of x the mass s at g = 1 uses allowed traces and the rest uses traces at most one exchange from P-bases. In particular every exceptional point has presence and absence at least s. Write

    f_S(y) = a_S−y(S),     δ_S = f_S(x),     p_S(v) = s f_S(v)−δ_S.

Assume all removal steps fail. Each allowed trace v has a blocker S with p_S(v) > 0 and height f_S(v) ≥ 2. All its blockers belong to one group, its **color**. Each forbidden r-set violates just one group, its **label**. Adjacent forbidden sets have the same label, and an ordinary violation is isolated. Adjacency is one exchange. These facts follow as before from the cross-group identity

    f_S(y)+f_T(y) = j(S,T)+(1−y)(S ∩ T)+y(E−(S ∪ T)).         (1)

In particular two tight rows of different groups at v have union containing v and intersection inside v. For blockers of heights b,d at differently colored traces, (1) at x gives

    b+d > n−4−ε₁−ε₂,                                         (2)

where ε is one for special and zero for ordinary. This counts the intersection and exterior as in [Theorems 23–24 §2](clusters_REPORT.md#2-induction-and-colors). Each blocker drops toward the other trace and **on each side some blocker drops by at least two**, by the two-vertex polygon there. Adjacent allowed traces therefore have the same color.

In the forward orientation of a star, put c = f_C(v). Then

    |v−C| = c+2,      f_Hᵢ(v) = c+1−|v ∩ Mᵢ|.                  (3)

When the center is safe, meaning p_C(v) ≤ 0, distinct leaves satisfy

    p_Hᵢ(v)+p_Hⱼ(v) = p_C(v)−(x−sv)(E−(Hᵢ ∪ Hⱼ)) ≤ 0.          (4)

Thus at traces of this color with safe center there is exactly one blocking leaf. Between two such traces with different leaves both drops are at least two, by the same polygon using (4) at both traces as in [Theorem 30 §5](star_REPORT.md#5-only-the-star-blocks). This conclusion only needs safety at the two traces being compared. We can complement the system for any local argument. Both heights and deficits are preserved, an exchange reverses and r,q interchange.

## 3. Choosing a trace

For each occurring color A make the following choice.

* For an ordinary row J minimize its height within A.
* For a star work in its forward orientation and minimize center slack c within A. If the center blocks at this level and c ≥ 2 take J = C. If it blocks and c = 1, some leaf blocks at height two by (3), so record height two only. If the center is safe, fix an occurring blocking leaf J on this level and minimize its height there among traces blocked by it.

Write v for the choice and b for the recorded blocking height. In the cases where J was chosen, call a P switch at v from outside J into J **improving**. Its single is forbidden. Indeed adjacency preserves A, and gaining on the center reduces c. For a leaf, improving without gaining on the center preserves the level and the blocking leaf by (4), contradicting minimality. By the [vertex cover estimate](mixedgap_REPORT.md#3-start-at-minimum-height) there is a matching of b improving switches. This uses x(J)−v(J) > b(1−s) and the one-switch property. Write v+i for performing switch i, and similarly for several switches.

We record a further consequence for b ≥ 3. Let e be a J-neutral exchange whose single is allowed. If v+e+i exists and is allowed for a disjoint improving switch i, it has color A. This is impossible for an ordinary J or J = C by minimality. For J a leaf the center slack of the double must **increase** over v. Indeed at the same minimum level a change of leaf is excluded by (4) since the J drop is just one, and retaining J contradicts its minimal height. Hence e moves from C to a mark of J and i adds the other mark, in the forward orientation of A. In particular **at most one** disjoint switch in a matching can give such an allowed double. The rule survives complementation.

If at least two colors occur, some recorded b is at least three by (2). If only one occurs it cannot be ordinary by averaging the height over the mass s. For a sole star the minimum c is over all allowed traces and sc ≤ δ_C by the same average. Thus J is a leaf. We handle the case of this sole color with b = 2 in §9.

## 4. Cubes and the second color

Assume b ≥ 3. No improving single violates A. For a star the chosen center level is at least two by (3), so every row there has positive slack at v. Two improving edges sharing an endpoint have the same label by adjacency. Each label occurs at most twice on a matching. To see the possibilities, orient the violated star D forward. For center slack at least two no row is tight. At slack one only one leaf can be tight, and violating it requires removing the unique selected point outside it. Thus **repetition** requires center slack zero. Both switches remove the two selected points outside C_D. At least one adds the missing mark of a tight leaf, since only one target can be the missing C_D point. That switch removes the exterior point of the leaf and the other source is its selected mark. There are two possibilities.

1. The other switch adds the missing C_D point.
2. Both switches add marks, each in the pair of the other source. Call this a swap. Together they preserve every count of D.

In either case a cross edge between the two marks of one pair is impossible. It would be improving and preserve D, yet be adjacent to a D violation. Thus every submatching is unique on its endpoints and gives a cube of P-bases by the [fundamental circuit argument](mixedgap_REPORT.md#72-a-further-independent-switch).

Two switches of distinct labels give an allowed double by adjacency. In any triple of matched switches the triple is allowed. For three distinct labels use the parity exclusion of [Theorem 30 §2](star_REPORT.md#2-reduction). With a repeated label D orient it forward. The third switch removes in C_D and adds outside C_D and every tight leaf of D by (1). The triple satisfies C_D since it removes a C_D point and adds at most one. A leaf violation would require all three targets in it. At least one target is a mark of a tight leaf, so only that leaf is possible, and it omits the third target. If the repeated-label double is forbidden it violates D by adjacency, so the triple is allowed. Otherwise use parity. This triple argument only needs a cube of forbidden singles with at least two labels, even if a switch is neutral.

The triples connect all different-label doubles by adjacency, giving them a common color B. It differs from A. For ordinary J or J = C this is minimality. For a leaf at least one matched switch enters the center, since only two marks exist, and a different-label double through it lowers c. A swap double is also allowed by preservation of D and adjacency, and has color B by the triple with a third switch.

Every additional improving edge occurs on a B double. If disjoint, enlarge the matching and repeat the argument. Otherwise pair it with a matched switch of another label. The double exists by absence of improving cross edges between labels, is allowed and is adjacent to the corresponding matched double. On every B double some blocker K of B drops by two toward v by §2. Call it a **witness**. Both switches lose one on K and its height is

    d = a_K−v(K)+2.                                           (5)

## 5. A size bound for any number of stars

If B is ordinary, all b sources lie in K and all b targets outside, so b+d ≤ min(r+1,q+1). By (2) we must have A special and r = q = 5.

Otherwise orient B forward. Now all targets miss C_B. First suppose all b sources lie in C_B. Write k = v(C_B) ≥ b. The q absent points include b targets and r−1−k missing center points. Thus for any witness

    b+d ≤ b+r+1−k ≤ min(r+1,q+2).

By (2), q ≤ 6 and r ≤ 7. At r = 7 equality with q+2 is forced. All absent points outside C_B must be matched targets and every witness must be a leaf with both its marks absent. A single such leaf cannot witness doubles through a target in its pair. With two such leaves some double using one target from each has distinct labels since each label occurs at most twice. It lacks a witness if these are the only two. Three would require at least six matched targets, impossible since b ≤ q−1 ≤ 5.

Next suppose a matched source lies outside C_B. Its switch i must remove a mark of a unique leaf H. Pairing with any switch of a different label forces H as witness. At least b−1 sources therefore lie in H and at least b−1 targets lie outside it, giving

    b+d ≤ min(r+2,q+1).

Thus r ≤ 6 and q ≤ 7. At q = 7 equality with r+2 is forced. Exactly b−1 points of v lie in H. The remaining matched source outside H belongs to a switch j of the same label as i. It removes a mark of another leaf L. Applying the same argument to j gives v(L) = b−1. Every other matched source lies in H ∩ L = C_B. Thus v(C_B) = b−2.

Take any third switch t. Both doubles i,t and j,t and the triple i,j,t have center height r+1−b because all targets miss C_B. The center is safe on all three by (2), since b+(r+1−b) = n−6. Yet the doubles have different blocking leaves H,L and are joined via the triple of color B. This contradicts (4) and adjacency. We have proved r,q ≤ 6 in every high case.

## 6. Excluding the twelve-point case

### A cancellation rule

Suppose i is a forbidden single of label D at v and e = c → u is disjoint. If c lies in every tight row of D and u is outside them all, the double e,i satisfies N. Indeed any violation has label D by adjacency. An ordinary violation is isolated. Otherwise orient D forward, reversing e and i as needed, which preserves the hypothesis. All tight rows of D are safe by cancellation. If C_D is tight, the source of e belongs to it, so e cannot increase any leaf count. If the center slack is one, there is just one tight leaf and it has both its marks selected. Switch i removes the unique selected point outside it. A different leaf of slack one must contain that same point, since it needs a selected mark outside the tight pair. Hence i cannot gain on that leaf. No other row can be violated by two switches.

### An extra exchange at a repeated label

Suppose the matching of §4 contains a repeated label D which is **not** a swap. We claim that no disjoint J-neutral exchange e extending the cube can have an allowed single. This claim works for arbitrary n in §4.

Orient D forward and name the repeated switches

    i = a → z,     p = h → y,

where h,z are the selected and missing marks of a tight leaf, and y is the missing C_D point. Thus C_D = (v−{a,h}) ∪ {y}. Write e = c → u. The source c belongs to C_D and u misses the tight leaf with marks h,z.

Suppose v+e is allowed. The double e,i is allowed. It is tight on that leaf, has slack one on C_D and meets no other leaf in more than r−1 points. By §3 every other double with e and one matched switch must be forbidden. In particular e,p violates D. The count on C_D returns to tightness, and the marks h,z are now both absent. A violation requires that a,u be the marks of a second leaf, tight at v. Consequently e,i,p is tight on C_D and both leaves and is allowed. Its color is A by adjacency to e,i.

Take any other matched switch t = f → w of label F. The triple e,i,t is forbidden by adjacency to doubles of colors A and B. It has label F since e,t is forbidden of label F. So too the four-switch set e,i,p,t must be forbidden, by adjacency to e,i,p and i,p,t, and must have label F by adjacency to e,i,t.

Write R = v−{a,h,c,f}. The sets at t and at e,i,p,t are

    R ∪ {a,h,c,w},      R ∪ {u,z,y,w}.

The first cannot violate a large row of F. Such a row would be tight at v and hence omit u,z,y by (1) with the tight D rows. The second set would have three points outside that large row. This is impossible for a violation of the same star, since each other large row differs by at most two points and any small row is contained in the large one. Nor is F ordinary. The first therefore violates a small row S of F. It is tight at v and contains w and all but one of the points of v−{f}. It contains a,h since C_D is tight and misses both. The second set must contain at least r−3 points of S, since other small rows of F differ from S by at most two points and every large row contains S. Thus

    S = R ∪ {a,h,w}.

The second set misses a,h and cannot be contained in a large row of F. It must contain another small row T, so F is reverse and T contains R ∪ {w} and two of u,z,y. It cannot contain y by (1) with C_D, since |R| = r−4. Therefore

    T = R ∪ {w,u,z},      H_F = S ∪ T.

In particular the center H_F has slack one at v, so F cannot repeat by §4. Also S omits c, so no other label can supply another switch t by (1). Thus b = 3. But |T ∩ J| = v(J)+2 = a_J−1, since e is neutral and i,t improve J, while a,h,f all lie outside J. This violates the cross bound a_J−2. This proves the claim.

### Rank and corank six

Suppose r = q = 6. The second color B is special by §5. Orient it forward. We have b+d ≥ 7, and b ≤ 4 if A is special. If A is ordinary we need b+d ≥ 8, already impossible by the bounds in §5. If all sources belong to C_B, then k = v(C_B) = b and only leaves with both marks absent can witness. There are b+1 ≤ 5 absent points outside C_B, of which just one is not targeted. At most two disjoint witnessing pairs fit. One pair alone cannot suffice as a target hits it. With two pairs some different-label double hits both, since at least three of their points are targeted and each label is used at most twice.

Thus a switch i removes a mark of a leaf H of B. Its different-label pairs force H. By (5), v(H) ≤ b. At least b−1 targets lie outside H so v(H) ≥ b, and exactly b−1 absent points are outside H. The switch j hitting H must have the same label D as i and must add the other mark, since no target lies in C_B. Hence v(C_B) = b−1. If j also starts outside C_B it must remove a mark of another leaf L. Every remaining matched switch starts inside C_B by pairing with both. As at q = 7 in §5, take a third switch t. Both doubles i,t and j,t and the triple i,j,t have center height 6−b and therefore safe center by (2). The distinct leaves H,L cannot be connected through that triple by (4). Thus j starts inside C_B. Also i,j cannot be a swap of D, since then their double would need a witness containing the source of i and missing the target of j.

All additional improving edges start inside H. Indeed one of different label from D pairs with i. If another D edge starts outside H, replace j by it when disjoint from i. It cannot share an endpoint with another label, and the same argument applies to the new matching since it has the same B color via i,t. We just proved that the partner of i must start in C_B. If instead it shares the target of i, replace i, retaining j. The new matching has color B via j,t. Its new exterior source must again be a mark whose other mark is the target of j. That forces the original source of i.

Apply the gain bound (6) below with K = H. The only possible positive gains are improving or J-neutral switches adding the target of j. Indeed an improving edge adds outside C_B, and a neutral exchange gaining H with target in C_B is disjoint and extends the matching cube. If its endpoints are outside J the source cannot reach any matched target, and if inside J the target cannot be reached from any matched source. Its single cannot be allowed by the repeated-label claim. A forbidden single would pair with a different matched label on a B double by §4 using a triple, impossible since every B row contains C_B.

Each positive gain is at most one. Count presence of the target of j, which belongs to both J and H. If the extra exchange removes this point it cannot gain, so the presence bound in (6) gives G ≤ 3(1−s). This contradicts b+d ≥ 7 and s ≤ 1/2.

## 7. Two stars, high case with ordinary B

For a witness K in any number of groups use the gain

    G = x(J)−v(J)+x(K)−v(K) > (b+d)(1−s)−2.                   (6)

Indeed the witnessing double has two fewer K points. As in [Theorems 23–24 §5](clusters_REPORT.md#5-a-gain-bound-and-the-twelve-point-case), if all P exchanges at v have nonpositive combined gain then G ≤ 2(1−s). Pair the differences to any P-base by exchanges at v and allow gain two on the extra exchange on mass 1−s. If all positive gains are at most one and add a single fixed point of J ∩ K, the paired gain is bounded by the indicator that this point is present. If the extra exchange removes it, that exchange gains at most zero, so we can count presence on the actual trace and use xₑ ≤ 1−s. This gives G ≤ 3(1−s).

Assume now at most two special groups. Let A be special with b ≥ 3 and B ordinary. By §5 and (2) we have r = q = 5, b+d = 6. Every improving edge loses K. For positive combined gain we need a J-neutral exchange e gaining K. It is disjoint from the matching and extends the cube. Its source cannot reach any matched target since it lies outside K. If its single were forbidden it would form a B double with a matched switch of another label. Indeed take that switch and a second matched switch of a different label from it, then use the triple argument of §4. This contradicts gaining K. Hence the single is allowed.

Only one star D other than A is available for violations. At least one matched violation is ordinary, and its double with e is allowed by isolation. By §3 there is exactly one such ordinary switch t, and the other two switches have the repeated label D. If it is not a swap, §6 gives the contradiction. In a swap both marks added by the matched switches belong to distinct tight leaves. Orient D forward. For either switch i of the swap, e,i must be forbidden by §3. Yet e removes a C_D point and cannot add the missing mark of the leaf violated by i, since that is the target of i. Thus to preserve either violation it must add the missing C_D point. In that case e preserves all D counts. Now e,i,t is forbidden by adjacency to doubles of colors A and B and must violate D by adjacency to e,i. This is impossible since i,t is allowed and e preserves D. The bound G ≤ 2(1−s) contradicts (6) for b+d = 6.

## 8. Two stars, high case with special B

Again take A special with b ≥ 3. Now orient B forward. A switch with a B violation which also loses a B row must remove a mark of one pair and add a mark of another. It cannot gain C_B or lose C_B by nesting. The gained leaf is tight, with a missing mark, so (3) forces center slack zero. Both exterior selected points are marks of different pairs, one from each, since otherwise the switch could not lose a leaf. There are just two possible such switches, forming a swap. They cannot both be matched, since the swap double would have color B by §4 yet no B row could witness it. Thus at least b−1 matched violations are ordinary.

**Every J-neutral exchange has a forbidden single.** Suppose instead that e is neutral with an allowed single. It is disjoint from all but at most one matched edge because the improving sources lie outside J and the targets inside. It forms an allowed double with each disjoint ordinary switch. Indeed one cross edge would be improving and cannot touch an isolated violation, and isolation also gives allowedness. By §3 even one such double requires e to move from the center to a mark of the blocking leaf in the forward orientation of A. In that case e can overlap a matched edge only at a mark target. There are at least two ordinary switches and only one other mark, so some ordinary switch adds in the center. This switch is disjoint and its double is impossible by §3.

Consider the b matched switches and, if there is another improving or neutral switch e, include just one such extra switch. We claim the resulting m = b or b+1 switches are disjoint and **every pair** gives a B double.

* Among the original switches this follows from at most one B violation and ordinary isolation. Any extra switch is forbidden, is not an A violation since no A row is tight, and is disjoint from all matched ordinary violations. It forms a B double with each of them by the triple with another matched ordinary switch. Indeed a cross edge between e and an ordinary switch in at least one direction would be improving and is excluded by isolation. For the triple, the excluded direction is the same for both ordinary switches, so there is no alternating cycle.
* Hence e also loses a B row. If both e and a matched switch have B violations they are the two disjoint switches of a swap. The swap and a matched ordinary switch give a cube. Between the swap edges the improving cross edge preserving the star is impossible as in §4, and the ordinary switch cannot participate in an alternating cycle since there is no cross edge in either direction between it and the other improving switch. The triple is allowed by §4 and the swap double is allowed by preservation of B. This again forces the impossible witness for the swap double.
* If only the matched switch has a B violation, the ordinary e also pairs with it. For the triple with another matched ordinary switch the improving cross edges incident with e are excluded by isolation, again in a uniform direction. This gives the cube and hence the B double.

**Counting witnesses.** All m targets are outside C_B. If a source lies outside C_B, pairing its switch with each other forces a single leaf witness lost by every switch. If any witness K is lost by all m, counting the m sources inside and m targets outside gives

    m+d ≤ min(r,q+1) for C_B,       m+d ≤ min(r+1,q) for a leaf.

If m = b+1 these contradict b+d ≥ n−5, since the first requires q ≤ 4 and r ≤ 5, the second q ≤ 5 and r ≤ 4. Thus in this common case there is no extra improving or neutral exchange. All other exchanges worsen J, giving G ≤ 2(1−s) in (6). Since b+d ≥ 5 this requires s > 1/3.

Suppose there is no common witness. All m sources are inside C_B and only leaves witness. Write k = v(C_B) ≥ m. For each witnessing pair of marks let l be its selected count. By (5) and (2),

    d = r+1−k−l,       k+l ≤ b+6−q.                            (7)

Every witnessing mark pair must be hit by a target, or the leaf would be common. At least three pairs are needed since a double hitting two different pairs needs a third witness. Hence q+1 ≥ 6, and (7) gives q ≤ 6. At q = 6 all marks of witnesses would be absent, impossible since C_B also has a missing point. Thus q = 5 and the three pairs partition the exterior of C_B. Some pair has l = 1, since v has points outside C_B and each witnessing pair has an absent mark. By (7), k = m = b. Again no extra improving or neutral exchange exists.

We can choose a witnessing leaf K with just one matched target in it and b+d ≥ 6. For n ≥ 11 take a pair with l = 1 and use (2). For n = 10 we have r = 5 and b = k = 3 since k ≤ r−2. Each of the three pairs is hit once and one has l = 0, giving d = 3. The only possible positive gain on J,K uses the single matched target in K. This target lies in both J and K, giving G ≤ 3(1−s) by the presence bound. By (6), s > 1/3.

**Final contradiction in both cases.** The b improving edges are the only P exchanges at v that do not worsen J. Unmatched selected points outside J are coloops and unmatched absent points inside J are loops by the fundamental circuit criterion. There are r−a_J of the former and |J|−a_J of the latter. One number is two, since J is special. Two loops need total mass at least 2s and can receive at most 1−s by the one-switch property. For two coloops count absence. This contradicts s > 1/3.

**If only an ordinary minimum is high.** Suppose at least two colors occur and no special minimum was assigned height at least three. At most one recorded special height can be two by (2). If only ordinary colors occur, §5 excludes ordinary B and no other B is possible. Otherwise comparing an ordinary minimum with the special height two gives b+2 > n−5. Since b ≤ min(r−1,q−1), necessarily r = q = 5 and b = 4. The doubles have special B. Orient B forward. Four targets outside C_B force v(C_B) = 3, so every switch whose violation label differs from B removes inside C_B by tightness. There is at most one B violation by the swap argument at the start of this section. Consequently one source lies outside C_B, and pairing with every other switch forces a common leaf witness. This gives b+d ≤ q = 5, contrary to (2).

## 9. A sole color at height two, any number of stars

We are left with one occurring color A, a star, with safe center on its minimum level and J a blocking leaf of height b = 2 as in §3. Orient A forward. Both improving singles of a matching of size two are forbidden.

**The matched double is allowed.** For different labels this follows by adjacency and for a swap by §4. In any other repetition orient the repeated label D forward. It differs from A, since among improving singles only a star with center slack zero could repeat in the orientation of A if A itself were the label, and c ≥ 1 by (3). Both sources are then outside C_D and one target is the missing point of C_D. In (1) for J,C_D the two sources count in the exterior and this target counts as absent in the intersection. This gives 2 = f_J(v)+f_C_D(v) ≥ 3, impossible. Here J and both improving exchanges are complemented too if orientation changes.

Return to the forward orientation of A. Neither switch can enter C_A since the allowed double would lower the minimum c. Both add the two missing marks of J, so c = 1. By (4) the double has another blocking leaf L, and the drop of at least two on L forces the two sources to be its marks. Both blocking heights are two. In particular L is tight at v, and neither single violates A.

No improving edge can enter C_A. If a matched label differs from its label, their double exists by absence of cross edges between improving switches of distinct labels. It is allowed and lowers c. Otherwise the matching is a swap of label D. If D is forward, a D violation must add the missing center point or a missing mark of one of the two tight leaves. Adding the missing center point is excluded by (1) for J,C_D as above, and both marks are already the matched targets outside C_A. If D is reverse, complement. Both possible sources outside its now tight center are the reversals of the matched targets. Neither corresponds to a new target in C_A.

**The two missing center points have at most one possible source between them.** Let e = p → u be a P exchange to either missing point of C_A. It must start in C_A since it cannot improve J and v misses the marks of J. It gives a P double with each matched switch i by the absence of an improving cross edge into C_A. Both doubles must be forbidden. They would have center slack one and J height one, so they cannot retain the blocking leaf or change leaf by (4).

Now u is outside every tight row of both matched labels by (1) with L. For different labels, p lies in all tight rows of at least one label since the union of any two across labels contains v. The cancellation rule of §6 gives a contradiction. For a repeated forward label p lies in its center since both exterior points are the matched sources, again impossible. For a repeated reverse label, complement to view its swap. In that orientation the two selected exterior points are the reversed matched targets and the two missing marks of the tight leaves are the reversed matched sources. The only remaining point in any tight row outside the complemented base is the unique missing center point. Thus in the original orientation only that one p could escape the cancellation rule.

If no source exists the two points are loops. Otherwise the two points together with their only possible source have P-rank one by fundamental circuits. In the first case their combined x mass is at most 1−s. In the second the three points together have mass at most 1+(1−s). Counting absence on these points and at least s on all remaining center points yields in either case

    δ_C_A = (1−x)(C_A)−1 ≥ (r−3)s.

But the slack sum for J,L is the center slack plus exterior mass as in [Theorem 30 (5)](star_REPORT.md#5-only-the-star-blocks). Hence

    4s > δ_J+δ_L ≥ (r−3)s+(q−3)s = (n−6)s,

impossible at n ≥ 10. This finishes both proofs subject to the base cases. ∎

## 10. Finite cases and example

**COMPUTER-ASSISTED.** Use the [Theorem 30 replay](../code/star/README.md) including the earlier cases through eight points, rank or corank three on nine, and the lists already covered on nine by Theorems 29 and 30. At rank four on nine use the [KF census](nine_REPORT.md) for all remaining lists, with at least two special groups and some star having at least two leaves.

The triples all of whose one-point extensions are nonbases are exactly the small rows. The five-sets all of whose four-subsets are nonbases are exactly the large rows. Indeed each such family is a clique of forbidden sets and must violate just one group. An ordinary row cannot suffice. In a forward star a different candidate small row is contained in at most one leaf. Extend it outside that leaf, avoiding a possible point completing the center. For a candidate large row containing the center but different from the leaves, omit a center point. If it misses part of the center each leaf covers at most one four-subset, and there are at most three leaves. These arguments of [Theorem 30 §6](star_REPORT.md#6-exact-base-cases-and-example) work at rank five too, so complementation handles reverse stars. Remaining nonbases give the ordinary rows.

Two detected triples meet in at most one point. Two detected five-sets meet in at most three. It follows as in Theorem 30 that every pair is independent, every six-set spans, and every four-set has rank at least three, giving 3-connectivity. The [filter](../code/forest/filter.py) reconstructs the groups as the components of negative gaps, which are cliques of the indicated star forms. Of 52,092 types it retains 192. All passed the independent integer proof-tree checker of [Theorem 12](onenode_REPORT.md), with 435,234 tree nodes in the recorded run. This gives the single-ray step for the indicated partners, as in Theorem 21.

**EXACT example.** On 0 through 9 take rank five. Use the forward center 0139 with leaves 013679 and 012389, and the reverse center 234569 with leaves 4569 and 2345. The ordinary rows are

    01478 02578 13578 12678 34678.

The listed bounds give the base polytope since the tight faces in §1 are integral and every vertex off those faces is a vertex of the rank slice of the box. The [checks](../code/forest/README.md) give 219 bases and two programs verify strong orderability for all 23,871 pairs of distinct bases. Connectivity satisfies λ(X) ≥ min(3,|X|,10−|X|). Adjacent base differences span dimension eight on each special face. Thus the six special rows are indispensable facets with unique oriented subset normals on the rank slice. Neither Theorem 29 nor Theorem 30 allows this facet pattern. There is no product cut at every level. Both programs exclude an SBO split at each of twelve interior product levels by failure on at least one half, giving [split rigidity](onesided_REPORT.md#2-splitting-base-polytopes-any-partner-m2). Contracting 7,8 and deleting 9 gives P7, excluding a gammoid cover by the [P7 obstruction](gcnine_REPORT.md).

**Controls and scope.** M(K₄) against opposite pairs fails IDP at the parity step in §4. C10P fails the projection condition of [Lemma H](alln_REPORT.md). The [paired reduction](nodecube_REPORT.md#1-theorem-15) does not give a star description. The bound in Theorem 32 concerns a minor at an induction step, not the size of an arbitrary counterexample.
