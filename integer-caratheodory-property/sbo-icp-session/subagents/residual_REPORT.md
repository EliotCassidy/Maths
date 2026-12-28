# Which group should supply a split equation?

## Summary

- **PROVED, JY (§1).** The simultaneous test of [JW §2](sequence_REPORT.md#2-simultaneous-equations-proved-with-exact-tests) can use equations from **either child** of a split. The choices can differ across hubs. With three exceptional hubs a successful split suffices. The two child problems then satisfy [JV](crossing_REPORT.md).
- **PROVED obstruction with EXACT inputs (§§2–4).** At a degree-28 target with q = 3 from the original JT gates, fixing the unique smallest literal makes JW's first-group test impossible. Every vertex of the relaxed split polytope violates an omitted cap and **no first-group equation can be added anywhere in the feasible region**. The graph is simple, with distinct ordinary neighbours at each hub. The two SBO matroids have rank 36 on 81 elements. Each has a non-gammoid minor.
- **PROVED with EXACT inputs (§5).** Residual equations work at the same literal. A different literal also works without extra equations. The point has an explicit saturated representation on 28 common bases, verified by coprime maximal minors. The obstruction is to a choice of proof procedure only.
- **PROVED, JY-P (§6).** Any number of hubs with a pair of edges to a common ordinary neighbour can be removed under the original local tests, without a cap ordering. This gives another sufficient condition for arbitrary q.
- **OPEN.** There is no proof here that some literal and choice of groups always work at q = 3. General overlapping caps and the SBO conjecture remain open.

[Exact verification, data and reproduction commands](../code/residual/README.md). These are internal research results.

## 1. Two choices of group (PROVED)

We use the [JU model](junction_REPORT.md#1-statement-and-local-coordinates-proved). Each edge selects one end. Ordinary nodes prescribe a count of selected ends, hubs select two of four and may have private choices. For positive real mass k and end totals b, a hub state X is a pair of ends, with opposite state Xᶜ. For its type j the state total is
```
λ_X = e_X + t_j,       e_X = max(0,b(X)−k).
```
The three remainders t_j sum to the free mass S, the minimum of all terminal and complementary totals. They have caps 0 ≤ C_j ≤ S with Σ C_j ≥ 2S. The last property follows by pairing opposite masses, each piece offering two possible types by local replacement. See [JU §§1–2](junction_REPORT.md). For signed recovery one fixes the branches of the excess formulas at the positive target and uses the resulting linear identities. Tight caps below S normally supply signed remainders. At most one type per hub is omitted from this requirement.

Split at a varying end bit or its complement, putting all terms with that literal in the first group of mass z. Write w for its end totals, r = b−w for the other group, and use primes and double primes respectively. Keep the node, edge and literal equations, the bounds
```
max(0,b_i−k+z) ≤ w_i ≤ min(z,b_i),
```
and, for states of nonomitted types, the rows w(X)−z ≤ e_X+C_j. This is the relaxed split polytope. At a candidate point require also the omitted bounds. Equivalently for every type require
```
m_j = e'_X+e''_X−e_X = max(0,w(X)−z−e_X,z−w(X)−e_{Xᶜ}) ≤ C_j.
```
Then S = S'+S''+Σ m_j and t_j = m_j+t'_j+t''_j.

**Theorem JY.** Assume the orientation conclusion of [JV §1](crossing_REPORT.md#1-orientation-data-and-the-two-missing-equations-proved) will hold for the two children with their surviving omissions. At a candidate point add at most one equation per hub, only at omitted types j. Either of the following rules is sufficient, for both other types g at that hub.

| Group | Equation | Free mass | Sufficient cap test |
|---|---|---|---|
| First | w(X) = z | S' > 0 | m_g + S' ≤ C_g |
| Residual | r(X) = k−z | S'' > 0 | m_g + S' + S'' ≤ C_g |

If the added equations and the tight equations of the relaxed polytope have full rank, the orientation conclusion holds for the parent. With at most three omissions at distinct hubs and the split literal at one such hub, the child hypothesis is automatic. No minimum-literal assumption is needed.

**Proof.** Use the [JU recursion](junction_REPORT.md#spending-the-caps). The first caps are min(S', C_i−m_i), the residual caps min(S'', C_i−m_i−t'_i) after realizing the first group. These triples each have sum at least twice their free mass by JU's deficit calculation, which uses only the actual first table respecting the bounds.

At a first-group equation set the first cap of type j to zero. The other first caps are full by the test. At a residual equation keep the first caps unchanged. Since t'_g ≤ S', both other residual caps are full whatever the first group does. Set the residual cap of type j to zero. Thus in either case the modified triple still has the required sum. The two excesses of type j vanish in the designated group by its equation. That group uses neither X nor Xᶜ. Every one of its terms selects exactly one end in X.

For signed coefficients the actual split literal gives the signed z. The designated group's pointwise property gives its signed pair sum from its mass, so the added equation is available. For a residual equation recover the first sum by subtracting the residual sum from the original pair total. Both operations preserve integrality and send zero to zero.

At each added equation the retained pair inequalities there are strictly slack by the positive free mass and the test. Elsewhere two tight retained types force two tight literal bounds and only one pair equation is needed, by [JU §3](junction_REPORT.md#why-there-is-no-division). Split the corresponding nodes along their pair equations, including the added ones. Full rank forces the free edges to form a forest since any cycle would give a kernel direction. The usual leaf recovery therefore gives integral signed w,r. A retained tight pair uses the signed parent remainder, since the opposite state is absent in the first group and the given state absent in the residual. A cap equal to S at equality is recovered by the other two zero remainders.

First-child tight demands strictly below its free mass come from retained types. By the sum identity each forces a tight parent cap and zero residual remainder. First-child recovery supplies all its coefficients and hence all its remainders. The second recovery then uses the actual first remainders and the retained tight parent caps. This is [JV §3](crossing_REPORT.md#3-completing-the-orientation-proof-proved). No modified cap above is requested, since it is at an omitted type. A fixed end at the split hub gives zero free mass there in both children. At most two remaining omissions therefore need JV in the three-hub case. ∎

With the original tagged JT tests, attach the private lists by the forest couplings of [JV §4](crossing_REPORT.md#4-consequences-for-private-choices-networks-and-icp-proved). At a real target omit the types needing nonunit differences. A successful test gives a saturated simplex there. For integral data one can instead round as in [JU-I](junction_REPORT.md#6-integer-targets-with-many-jt-hubs-proved). With one possibly nonintegral cap at each hub, rounding down preserves the lower bound on the sum. The added equations use no rounded row. Positive tight totals are integral, unchanged tight rows still give zero at zero image, and omitting the rounded types gives affine ICP at that target.

## 2. A simple network with three exceptional hubs (EXACT construction)

Use the [JT rank-four gate system](lanes_REPORT.md#4-a-six-state-certificate-and-a-fractional-maximum) at each of U,V,W. We recall the construction in detail. A diagonal mask d on nine symbols and active outgoing gates O ⊆ {0,2} and incoming gates I ⊆ {1,3} must be disjoint, with d ∪ O a base of seed A and d ∪ I a base of seed B. A terminal bit p is the active bit on outgoing gates and its complement on incoming gates. Use terminal order 0,1,2,3. The state order and masks of p are

| Tag index | State | Selected ends | Mask |
|---:|---|---|---:|
| 0 | empty | 1,3 | 10 |
| 1 | double | 0,2 | 5 |
| 2 | 01 | 0,3 | 9 |
| 3 | 23 | 1,2 | 6 |
| 4 | 03 | 0,1 | 3 |
| 5 | 21 | 2,3 | 12 |

Types 0,1,2 are consecutive opposite pairs. Only type 2 can have a nonunit difference. The [reruns](../code/residual/README.md) include all 198 tagged choices, the 97 facets, both cover orders, both negative controls and the seed checks.

Number the twelve hub terminals from zero, in U,V,W order. Partition them into
```
D = {1,6,7,10,11},     E = {0,2,3,4,5,8,9}.
```
Give each terminal its own ordinary neighbour, called a leaf here. Join each leaf to all three centres of its part, with separate centres for D and E. Every leaf requires two selected ends. The centres require (3,3,2) on D and (3,3,4) on E. Write c for the bit selected at the centre of each leaf-centre edge. At leaf i the end equation is
```
p_i + Σ c_{il} = 2.
```
In particular p(D) = 2 and p(E) = 4 on every orientation.

### The two SBO matroids

Use 45 local coordinates and 36 centre bits. At each hub the 15 local coordinates are the nine diagonals, four active gate bits y and two additional bits p_1,p_3. The latter are complements of the incoming active bits. The outgoing p bits are the corresponding y bits.

* The left matroid takes a copy of A at each hub with parallel copies for y_0,y_2 of their diagonal symbols. At each incoming gate it takes a rank-one pair on y_i,p_i. It also takes one uniform matroid on the incident centre bits at each centre with the indicated rank.
* The right matroid takes B at each hub with parallel copies for y_1,y_3. It takes a rank-two uniform matroid at every leaf on its p_i and three centre bits.

All indicated sums within a partner are direct. Both ranks are 36, respectively 12+6+18 and 12+24. Uniform matroids are SBO by pairing the two differences arbitrarily. Parallel extensions lift strong bijections by matching representatives, and direct sums take the union of the bijections. Both seeds are checked SBO and have non-gammoid minors by [JR](routing_REPORT.md#5-which-matroids-could-represent-the-same-common-bases-proved-with-exact-inputs). Both occur as minors of the corresponding partners. These particular partners have direct sums. We make no split-rigidity claim.

Common bases are exactly the stated choices. Each y bit in use excludes its diagonal in the corresponding parallel class, the left rank-one pairs impose the complements and the uniform blocks impose precisely the node equations. The two coordinate descriptions are integrally affinely equivalent.

## 3. Target and explicit witness (EXACT)

At k = 28 the target has the following local totals.

| Hub | Diagonal totals | Terminal totals | Free mass | Caps in type order |
|---|---|---|---:|---|
| U | (5,7,11,6,28,22,1,0,0) | (16,8,16,16) | 8 | 8, 7, 3/2 |
| V,W each | (1,11,15,2,28,26,1,0,0) | (16,16,12,12) | 12 | 12, 11, 3/2 |

The centre totals, grouped by leaves in increasing order and then centres, are
```
D    (18,18,12) (17,16,11) (17,16,11) (16,17,11) (16,17,11)
E    (12,12,16) at each of seven leaves.
```
All three fractional caps count towards q. At each hub a different cap is strictly below S. JW's ordering fails even before rounding. The [exact program](../code/residual/example.py) evaluates every facet at these margins. For a row with opposite sums B_j and unique lower sum B_i it subtracts the forced excesses by substitution, obtaining the upper bound
```
(a·x + Σ b_X e_X + S max_j B_j) / (max_j B_j − B_i).
```
Constant rows are checked as well. This gives the table by the complete JT description.

[The log](../code/residual/example.txt) contains all 81 target entries and the 28 common bases as decimal masks, least significant bit first in the order of §2. The program checks the bases directly against both direct sums and checks their sum. For the 28 homogenized rows, numbering the mass column zero, take columns
```
0 1 2 3 4 6 11 16 17 18 19 21 46 47 49 50 52 53 55 56 61 62
```
and append respectively (76,65,67,68,70,71) and (64,65,67,68,70,74). The two absolute determinants are 2 and 335 by fraction-free elimination. Their gcd is one. Thus the rows are independent and every signed combination with integral image has integral coefficients, by applying the two adjugates. This certificate alone proves affine ICP at the point. The split results below explain what happens to the proposed general method.

## 4. Why the first-group test fails (PROVED with EXACT inputs)

Choose the unique smallest literal among hub terminals, selection of terminal 1 at U. Its mass is z = 8. The complementary end of the edge gives the equivalent split. Omit type 2 at all three hubs. We prove failure even with the original caps 3/2, hence also for the rounded caps one. This statement concerns the split with the smaller group first.

Write l_V,l_W for the respective sums of w at terminals 2,3. Since p(D) = 2 and the U end in D contributes eight,
```
l_V + l_W = 8.
```
At V,W the exceptional state 23 in **terminal indices** (tag 5) has excess zero, so l_i ≤ 8+3/2 by its own upper bound. The complementary pair 01 has excess four, giving 16−l_i ≤ 8+4+3/2. Hence
```
5/2 ≤ l_V,l_W ≤ 11/2.                                               (1)
```
In particular **neither first-group pair equation** l_i = 8 can occur. At U the first free mass is zero. Its fixed terminal and literal bounds already imply any zero-imbalance pair equation there.

It remains to exclude a vertex of the relaxed polytope. At z = 8 every end box for w is [0,8], since each original literal total lies between 8 and 20. The retained pair inequalities at V,W are redundant, with caps greater than eight. At U, fixing end 1 selected throughout leaves the other three end totals summing to eight. They are the masses of the three states containing 1, all having zero excess. Type 0 has cap eight. The only possible extra bound is seven on end 2 from type 1.

Thus the relaxed system is a flow system with all node and edge totals multiples of eight and interval endpoints multiples of eight, apart from **one** upper bound seven (or its complementary lower bound one). The edges not fixed at bounds form a forest at any vertex by the cycle perturbation argument. Every free edge value follows by summing balances on one side of its tree after cutting that edge. The exceptional bounded edge contributes at most once with sign, since if both ends are on that side their contributions sum to eight. Thus every end value lies in {0,1,7,8}. No sum of two such values lies in (1). This proves the impossibility over the reals, including all possible choices of a relaxed vertex. ∎

## 5. Two ways to recover the split (PROVED with EXACT inputs)

### At the same literal

Use these first totals, with the original order of terminals.
```
z = 8       U (0,8,0,8)      V,W (8,4,4,0).
```
The losses m in type order are (8,0,0) at U and (4,0,0) at V,W. At the latter hubs S' = 0 and S'' = 8. The residual totals are (8,12,8,12), so the two ends of tag 5 sum to 20, the residual mass. The other caps give 4+8 ≤ 12 and 0+8 ≤ 11. Thus both **residual** equations are justified by §1.

At U all bits in the first group are fixed. At V,W literal bounds give ends 0 and 3. The residual equations give end 1 at both by subtraction on the pair 01, then end 2 by the hub sum. Conditional on the terminals, choose a vertex for the centre bits. Feasibility is witnessed by the two mass-eight arrays in [the log](../code/residual/example.txt). The matrices have prescribed row and column sums and interval bounds. Leaf subtraction on free edges gives the conditional vertex recovery. The implementation uses the lexicographically first integer solution, which is a vertex because the box transportation polytope has integral vertices. The direct rank check gives 47 before adding residual equations and 48 afterwards in the 48 terminal and centre variables. Only one extra independent row is needed, since the two sums are related through D.

### At another literal

Instead split on the complement of end 2 at U. Use
```
z = 12      U (10,2,0,12)    V,W (1,12,11,0).
```
Now the losses are (2,6,0) and (0,11,0), respectively. Ends 1 and 3 at V,W are fixed by literals, and the retained type 1 inequality is tight there. It gives the sum of ends 1,2 equal to 23, since that state has excess zero. The remaining totals follow by node equations. At U ends 2 and 3 are fixed, D gives end 1 and the hub sum gives end 0. The mass-twelve arrays witness feasibility. All 48 ranks are obtained **without** extra equations.

Both splits respect even the rounded exceptional caps. With the original caps the two children have at most two omissions and hence JV applies. These computations give two separate structural certificates in addition to the direct determinant check. In particular failure in §4 is not an obstruction to adaptive splitting, WUC at the point, or affine ICP.

## 6. Eliminating a hub with two edges to the same ordinary node (PROVED)

**Theorem JY-P.** In the orientation lemma one can remove any hub H whose two ends a,b are joined to the same ordinary node N, with at most one omitted type at H. It suffices to have the orientation conclusion for the reduced instance below. This applies repeatedly and in any graph. In particular the JT local tests suffice for WUC with any number of such hubs and at most two remaining exceptional hubs. The example in §2 has no such parallel edges.

Let c,d be the other two ends. Write h for the total selection of a,b and choose l in {0,1} so lk ≤ h ≤ (l+1)k. Use only terms selecting l or l+1 of these ends. This is equivalent to taking zero remainder at the type ab,cd, forbidding ab when l = 0 or cd when l = 1. At a tie either convention is allowed.

Of the other two types choose one with available recovery, taking its remainder equal to its cap. Give the last type the remaining free mass. The two caps sum to at least S by the deficit condition, so this is feasible. Thus all table entries at H can be recovered integrally from the original end totals and the one tight remainder. At a full cap S the other two remainders vanish. At the zero remainder the designated state is absent. This also proves zero recovery. For private JT choices use a unit-difference type for the chosen cap.

Keep c,d, replace H by an ordinary node and replace the two edges by one to N. At the new node give the edge total h−lk and prescribe count 2−l. At N decrease the prescribed count by 1−l. This preserves the equations, since the original contribution at N in each term is 2−l minus the new bit. All other nodes are unchanged. The new edge bit is recovered by the sum of the two removed bits minus l per term.

In any representation of this reduced instance, the joint distribution of c,d is already determined by their margins and mass. Their sum belongs to two consecutive levels in {0,1,2}, excluding one of 00 and 11. The three remaining weights are fixed by the two margins and mass. This is exactly the joint distribution in the chosen table at H. Match the lists within each value of c,d by forests, restoring a,b and their edge partners. The contribution at N agrees term by term. For integral signed image first recover the reduced data and the table totals from the original data. The reduced recovery and the coupling forests now recover all coefficients integrally and preserve zero. This proves the theorem, with the usual private tagged assembly as in JV. ∎

This argument also works after suppressing degree-two ordinary nodes of count one, since they transmit a bit or its complement by integral affine formulas. It makes no claim about two edges ending at another hub where their individual values affect private choices.

**EXACT check.** [local.py](../code/residual/local.py) checks 14,546 local reductions through mass nine over all integer margins and cap triples, using the first two terminals as the parallel pair and both choices of the type to maximize. It verifies the full tag table and its projection onto the other two terminals.

## 7. A limitation even with both groups (PROVED for abstract caps)

Use the same incidence sets D and E as in §2 but join all terminals in each set directly to a single ordinary node. Those nodes require three selected ends apiece, again giving p(D) = 2 and p(E) = 4. Consider the following **abstract orientation data**, in the same terminal and type order.

| Hub | Mass | Margins | Caps |
|---|---:|---|---|
| U | 42 | (24,12,24,24) | (12,11,1) |
| V,W each | 42 | (24,24,18,18) | (17,17,2) |

Omit type 2 at each hub. The free masses are 12,18,18, all deficit tests hold and the node totals agree. These caps are not asserted to come from JT private lists. The orientation conclusion already follows by §6 since every hub has parallel edges. Nevertheless, for the smallest literal the test of §1 cannot have full rank.

Split on end 1 of U at z = 12. The two low-pair sums l_V,l_W on terminals 2,3 add to twelve. Each lies between four and eight, since the complementary state has excess six and cap two. No first-group equation is possible. At U the split has fixed an end and no equation can be added. If no equation is used at V,W then the only extra possible tight bound beyond the boxes and balances is eleven at U. The same forest calculation as in §4 would put all end values in {0,1,11,12}, impossible for these sums.

A residual equation at either of V,W forces both low-pair sums to six and high-pair sums to eighteen. At that hub the retained types are strictly slack since their caps exceed z. Within each of its two pairs at least one end must be at a literal bound, since otherwise exchanging a small amount within the pair preserves all active equations, including any added equation. This uses the shared ordinary neighbour of the two ends. All literal boxes are [0,12]. Thus the high ends are 6,12 in some order, and the low ends 0,6. The four patterns have S' = 0, S'' = 12, with retained losses 0 and 6 in some order, also checked in [the log](../code/residual/local.txt). But 6+12 > 17, violating the residual test. ∎

This example separates the two sufficient methods. It does not exclude other literals, other rules for choosing child caps, or the possibility of exploiting further structure of genuine JT lists. In particular it does not refute an unrestricted q = 3 theorem.
