# Three exceptional hubs and the geometry of a split

## Summary

- **PROVED, JZ-A (§§1–3).** Three arbitrary exceptions work if two hubs share an edge. Split on that edge. Its literal can have any varying mass. This gives WUC under the tagged JT hypotheses with the three exceptions in those positions.
- **PROVED, JZ-B (§§1–4).** No adjacency or cap ordering is needed if a smallest-free-mass exceptional hub can be chosen so that the other two omitted pairs are balanced. Balanced means the two end totals of the pair sum to the mass. More generally, two linear feasibility tests suffice, even for unbalanced pairs. They certify existence of a split with the required signed recovery.
- **PROVED, JZ-R (§5).** For unrestricted three-hub data, failure of the first-group method at a smallest literal requires a particular edge of the relaxed polytope. Two omitted pair sums vary at the same speed there, their ideal intervals overlap, and their first-group equations occur at different parameter values. This reduction gives an additional numerical criterion for unbalanced data. It uses a simultaneous comparison lemma for any number of hubs.
- **EXACT (§6).** Both JY examples pass JZ-B at a different literal. A new rank-28 SBO pair on 65 elements has a degree-24 target with three fractional caps. On a specified polygon all five corners fail, the simultaneous equations at the origin fail a cap test, and a boundary equation works. A separate certificate verifies the target on ten distinct common bases.
- **OPEN.** We have no proof that an appropriate literal or combination of the two groups always exists. Unrestricted q = 3, unrestricted two-return networks and the general SBO conjecture remain open.

[Verification and reproducible logs](../code/polygon/README.md). These are internal research results.

## 1. Statements and split data (PROVED)

Use the [JU orientation problem](junction_REPORT.md#2-the-orientation-problem-and-its-split). Each edge selects one end, ordinary nodes prescribe counts and four-terminal hubs select two ends. Let k be positive real mass, b the end totals satisfying the boxes and balances. For either state X of an opposite pair j at a hub, write
```
D_X = b(X)−k,    e_X = max(0,D_X),    λ_X = e_X+t_j.
```
Here λ is the aggregate table. The three nonnegative remainders sum to the free mass S, the minimum of all terminal and complementary totals at the hub. Require t_j ≤ C_j with 0 ≤ C_j ≤ S and Σ C_j ≥ 2S.

The goal is the [JV orientation conclusion](crossing_REPORT.md#1-orientation-data-and-the-two-missing-equations-proved). Find a positive list respecting these data on which integral signed mass, edge totals and signed remainders at tight caps below S imply integral coefficients. Zero supplied data must force zero coefficients. At most one type per hub can be omitted from the supplied data. Use the fixed linear branches of the excesses on signed coefficients as in JU. An omission at zero or S is unnecessary, by absence of the designated zero-excess state or of the two other such states at equality. With two or fewer remaining omissions use JV. Assume henceforth that the three omitted caps are strictly between zero and S at hubs A,B,C.

Choose a varying end bit or its complement at A. Let z be the mass with this literal true, w the end totals in that group, r = b−w the residual totals. Use primes and double primes for the two groups. Let P be the bounded polytope of w satisfying the node and edge balances at mass z, the literal equation and
```
max(0,b_i−k+z) ≤ w_i ≤ min(z,b_i),
w(X)−z ≤ e_X+C_j                   for every nonomitted state X.
```
For a type j write
```
d = w(X)−z,   I = [min(0,D_X), max(0,D_X)],   m_j = dist(d,I).
```
The two rows of the type are equivalent to m_j ≤ C_j. Call I its ideal interval. As in [JV §1](crossing_REPORT.md), m_j is the increase in excess on splitting, and
```
S = S'+S''+Σ m_j,                 t_j = m_j+t'_j+t''_j.             (1)
```
The first identity holds on the boxes and balances alone. P is nonempty by JU's colour construction and grouping by the literal.

At A let a be the omitted loss. This is nonnegative affine throughout P, even after deleting the other pair rows at A. Both children have a fixed end and zero free mass there. For the state containing that end and another end i the aggregate mass is w_i or r_i according to the polarity of the literal. Subtract its excess. At B,C denote the omitted coordinates d by u,v and their caps by β,γ. A hub is safe on a face if its omitted bound holds throughout the face.

**JZ-A.** If the literal fixes an end in both groups at B as well, the orientation conclusion holds. In particular a common edge suffices, including an edge obtained by suppressing ordinary degree-two nodes of count one. In the latter case the intermediate bits are recovered integrally by substitution. For the fixed-end condition we require the fixation to follow from the boxes, balances and split literal alone.

**JZ-B.** Suppose z ≤ min(S_B,S_C). Make both of these tests.

1. Delete the remaining pair rows at B,C from P. Require a point with u = v = 0.
2. Delete the remaining pair rows at A,B,C from P. Require a point with a = u = v = 0.

Then the orientation conclusion holds. In particular if D_X = 0 for each of the two omitted types at B,C, both tests are automatic by §2. One may choose z = S_A at a smallest exceptional hub in this case. No test requires the comparison points themselves to have full active rank.

### How to certify a split

We recall the sufficient part of [JY §1](residual_REPORT.md#1-two-choices-of-group-proved). Find w in P satisfying the omitted bounds. In addition to its active equations in P allow a first-group equation d = 0 at an omitted type when
```
S' > 0,          m_g + S' ≤ C_g for each other type g.              (2)
```
We call such an equation a pin. Full rank suffices. Indeed the first caps are min(S', C_j−m_j). At a pin both others are full, so one may set the omitted cap to zero. Since d = 0 this forbids both states in the first group and recovers the signed pair sum from the group mass. After the first table use residual caps min(S'', C_j−m_j−t'_j). The deficit argument in JU preserves the required cap sums. Each child has at most two omissions since A is fixed, so JV supplies both lists.

For clarity, tight literal bounds fix bits, and tight retained pair rows give the signed pair sum from the tight parent table by absence of the two opposing contributions. Two distinct tight types at one hub reduce to one modulo tight literals and balances by [JU §3](junction_REPORT.md#why-there-is-no-division). At a pin all retained rows there are slack by (2). Split each node with a pair equation into its two parts and delete the fixed edges. Full rank forces a forest, since a cycle gives a balanced perturbation. Leaf subtraction recovers signed group totals integrally. By (1) a tight first demand below the child free mass forces a tight parent cap with zero residual remainder. After first recovery the actual first table answers the analogous residual demands by subtraction from the tight parent. This proves the claimed signed recovery, including zero data.

## 2. A simultaneous comparison lemma (PROVED)

The following works for any finite number of omitted types at distinct hubs. At each omitted hub H let p_H(w) be the minimum slack of its retained pair rows in P. This is continuous and nonnegative. Let F(w) be the minimal face containing w, obtained by imposing all its tight rows.

* If p_H(w) = 0, H is safe throughout F(w). A retained type g there has m_g = C_g. By (1) the omitted loss is at most S−C_g, at most its cap by the cap sum.
* For **any subset** T of omitted hubs, delete their remaining pair rows. There is a point in the enlarged polytope with omitted loss zero at all hubs in T. Replace the three caps there by zero at the omitted type and S at the other two. JU's real feasibility proof applies since the new triples sum to 2S. Group a feasible list by the same literal. At each changed hub (1) forces zero omitted loss. The other hubs kept their original caps.

For each omitted type with affine nonnegative loss a_H from a fixed end use the vector p_H ∇a_H. For every other omitted type use
```
p_H (d_H−proj_I(d_H)) ∇d_H,
```
where projection clamps to its ideal interval. Let G be the sum. In JZ-B add
```
p_B p_C (u ∇u + v ∇v).                                             (3)
```
Here B,C use interval vectors, even if an end there happens to be fixed. The extra term is used only under the two comparison tests.

By the Brouwer fixed point theorem the continuous self-map w ↦ proj_P(w−G(w)) of the nonempty compact convex polytope P has a fixed point w. Euclidean projection is continuous, and the first-order inequality for squared distance gives
```
G(w)·(y−w) ≥ 0                   for all y in P.
```
The inequality still holds after removing the remaining pair rows at all hubs T with p_H(w) > 0. Otherwise a sufficiently short step toward an improving point preserves the removed rows by strict slack and contradicts the inequality.

Use the zero-loss comparison for this T. If (3) has positive prefactor, use instead test 1 or 2 according as A is outside or inside T. These points have zero omitted losses at every hub of T because zero belongs to each interval. Each affine contribution to the inner product is −p_H a_H(w). Each interval contribution is at most minus p_H times the squared distance to its interval. The extra contribution when present is −p_B p_C (u²+v²). All must vanish.

Consequently on F = F(w) each affine hub is safe. Indeed a nonnegative affine function zero in the relative interior vanishes on the face. Every interval hub unsafe on F has its coordinate in its ideal interval at w. In JZ-B if both B,C are unsafe then **u = v = 0** at w. This argument needs no genericity and uses no signed equation from a deleted row. ∎

## 3. Crossing one interval with an arbitrary literal (PROVED)

If all hubs are safe on F, take any vertex. If just one is unsafe, a vertex works unless every vertex violates its bound. In that case the interval assertion of §2 gives violations of both signs. The edge graph of a polytope is connected, so an edge joins opposite violations. For example, connectivity follows by descending a linear objective uniquely minimized at a chosen vertex, since incident edges generate the tangent cone.

Write the varying coordinate as d and the cap as c. Select X with D = D_X ≥ 0. The endpoints have d < −c and d > D+c respectively. Take the point d = 0. All retained rows at this hub are slack in the edge interior by (1) and the endpoint violations. The free graph of §1 has a one-dimensional cycle space there. Its direction is a simple cycle, visiting the unsplit hub once. Two ends, one in each part, vary oppositely by the change in d.

At zero there is room for c in each direction. Both moving w totals lie in [c,z−c] and their partners do too since each part sums to z. Put K = k−z. The moving residual total in X lies in [D+c,K−c], since increasing d by D+c decreases that total by D+c and decreasing d by c increases it by c. Its partner has the same bounds because their sum is K+D. In the complement the two residual totals lie in [c,K−D−c] by the reversed argument. Thus **both** free masses are at least c, without any condition on z relative to S. Now m_g+S' ≤ S−S'' ≤ S−c ≤ C_g. The pin gives full rank since d varies on the edge. This proves JZ-A and the one-unsafe case of JZ-B. ∎

## 4. Two simultaneous zero coordinates (PROVED)

Suppose z ≤ min(S_B,S_C) and a face F safe at A contains a point with u = v = 0. We prove that a vertex or up to two pins suffice. This will finish JZ-B by §2. The argument also applies if either omitted pair is unbalanced.

Take a vertex of the section of F by u = v = 0 and let L be its minimal face in P. Call the point O. The map to (u,v) is injective on L, since a kernel direction would allow a two-sided perturbation at O. Thus dim L ≤ 2. If a vertex of L works, finish. If one hub is safe throughout L use §3, since zero belongs to the other ideal interval. Assume henceforth both are unsafe and every vertex fails. All retained pair rows at B,C are slack in the relative interior of L by §2.

### Two local observations

At either hub, write d for its coordinate and c for its cap. Every original terminal total lies in [z,k−z]. Hence r_i ≥ z−w_i and k−z−r_i ≥ w_i, so S'' ≥ S'. On an edge crossing d = 0 with room at least c in each direction of d, the cycle argument of §3 gives S' ≥ c and (2) follows. This only uses room c, even when D is large.

At d = 0 in the relative interior of a face where d varies, S' is positive. Otherwise a first terminal is fixed to zero or z throughout the face, so d has a constant weak sign there, impossible at an interior zero. If (2) fails there, **each of the two parts of the omitted pair has one terminal above z−c and one below c**. Indeed m_g+S' > C_g ≥ S−c ≥ z−c for some retained g. If m_g = 0, then S' > z−c, which gives the claim since the two members of each part sum to z. Otherwise take the state ij of g whose excess in the first group gives the positive loss. Then
```
z−c < m_g+S' ≤ w_i+w_j−z+S' ≤ min(w_i,w_j).
```
The two terminals belong to different parts. Their partners are below c. In particular, if **any terminal is constant on the face**, one sign of d is bounded strictly below c throughout that face. For a fixed value l the pair deviation lies in [l−z,l], up to sign, and l < c or l > z−c.

### An edge or a polygon

In dimension one both coordinates vary. The single cycle changes them at equal absolute speed. Since both vanish at O and each endpoint violates some bound, there is room at least min(β,γ) in both directions. Pin the smaller-cap coordinate. Dimension zero would already give a suitable vertex.

In dimension two identify L with its polygon in the (u,v) plane. O is interior. If both pins pass (2) there, they give full rank. Otherwise choose a failing hub, say B after relabelling.

**Case 1. A failing hub has a constant terminal on L.** Take B to be such a hub. Reverse u if needed so u < β on L. Follow v = 0 from O in the positive u direction to the boundary, at (x,0) with 0 < x < β. This is safe at both hubs, so it lies inside an edge by the assumption on vertices. The edge crosses v = 0 transversely.

At least one endpoint violates C. Otherwise both would have u < −β, impossible at x. Consequently C is unsplit in the edge interior, since a tight retained row there would make C safe throughout the edge. If both endpoints violate C there is room γ in both directions of v. If only one violates C, the other violates B with u < −β. Now **both** hubs are unsplit along this edge, and u varies. The simple cycle gives slope ±1. The endpoint violating B has |v| > β+x. The endpoint in the increasing u direction has |v| > γ but u = x+|v| < β. Hence γ < β−x and again there is room γ both ways. By the first observation the v pin works at (x,0) and gives full rank.

**Case 2. Every failing hub has all four terminals varying on L.** Choose B failing. In the free graph of §1 at O the cycle space has dimension two. Every edge at B belongs to a cycle since all four totals vary. Remove B from its connected component after subdividing any loops. Each remaining component touching B has at least two links to B, or a link would be a bridge. With four links and t such components the cycle rank before removal is 4−t plus the sum of their cycle ranks. Hence t = 2 and both components are trees. The two cycles meet only at B and exhaust the balanced directions.

C has a varying coordinate, so lies on one of these cycles and has two constant terminals. Thus its pin works at O by the case assumption. Keeping v = 0 fixes the whole cycle through C, so all four C totals stay constant along this line. The other cycle must change u, by injectivity. It moves one end in each part at B by one unit per unit of u. If both directions along v = 0 had room β, the first observation would give a B pin at O, a contradiction. So one boundary point has |u| < β. It is safe and lies inside an edge transverse to v = 0. The unchanged C totals give exactly the same valid v pin as at O. This gives full rank.

In the last room argument one uses only the moving ends and the sums of their parts at O, just as on a crossing edge. At the final boundary point any tight retained row at C is excluded by (2). This completes the proof. ∎

## 5. What can still go wrong (PROVED reduction JZ-R)

Choose z = S_A at a smallest exceptional hub. Apply §2 **without** (3). Suppose no split passes the first-group test of §1 at this literal. Both B,C must be unsafe on F by §3. Their ideal intervals meet the image of F simultaneously. Take a vertex of the section of F by these two closed intervals. Its minimal face in P has dimension at most two and maps injectively to (u,v), by the same kernel argument as in §4. The image cannot contain (0,0) by §4.

In dimension two, travel from the chosen image point toward (0,0) until reaching the boundary. The whole segment up to there remains in the ideal rectangle by convexity. A vertex in that rectangle would solve the problem. Hence the boundary point is inside an edge. In dimension one we already have such an edge, and dimension zero is impossible. On this edge both hubs must be unsafe, or §3 applies with the ideal point. Neither coordinate is constant since each attains an ideal value and violates its cap somewhere. Both hubs are unsplit on the edge interior. Thus after choosing the signs of the two states and possibly exchanging the hubs the edge can be written
```
u = t,        v = t−h,       h > 0.
```
Indeed the cycle changes the coordinates at equal absolute speed, and h = 0 would put (0,0) on the line. In that last case if zero is outside the edge, a point in the ideal rectangle on the edge implies the endpoint nearer zero is also in the rectangle, again impossible.

Here is an explicit necessary pattern for failure. Let J_B be the interval with ends 0,D_B and J_C the interval with ends h,h+D_C, using the chosen signs. The edge parameter range [l,r] meets J_B ∩ J_C. Both endpoints lie outside
```
(J_B + [−β,β]) ∩ (J_C + [−γ,γ]).
```
At least one endpoint violates each hub, so they can be assigned distinct violations. For each of (s,c) = (0,β),(h,γ), either s misses that enlarged intersection or min(s−l,r−s) < c. Otherwise the crossing observation of §4 supplies the pin. The enlarged intersection lies strictly inside the edge range since both endpoints fail and the range meets the ideal intersection. These restrictions are necessary only. For failure even with either group taken first, neither residual equation at D_B or h+D_C can pass the following test inside the enlarged intersection. At the hub in question require S'' > 0 and m_g+S'' ≤ C_g for both retained types. Indeed reverse the order of the two groups there by splitting on the complementary literal globally. The relaxed polytopes correspond by w ↦ b−w, swapping the two opposite rows of each type, and the active ranks agree. Only one extra equation is needed on an edge, so (2) in the reversed order suffices. JY's stronger residual test allows mixing the two orders of equations at different hubs.

This leaves a concrete issue with displaced intervals. Showing the pattern on one edge would not exclude other faces or another literal. [JY §7](residual_REPORT.md#7-a-limitation-even-with-both-groups-proved-for-abstract-caps) already prevents an unrestricted fixed-literal argument.

### A numerical consequence for unbalanced pairs (PROVED)

Let Δ_B be the larger deficit S_B−C_g among the two retained types at B. With A as above the orientation conclusion holds if
```
|D_B| + max(0, Δ_B−(S_B−z)) ≤ γ,                                   (4)
```
or symmetrically with B,C exchanged. This can apply even when neither pair is balanced, with no comparison tests. For example, with S_A = S_B = S_C and |D_B| positive it suffices that |D_B|+Δ_B ≤ γ.

Indeed orient the parameter as in §5 with B at zero (the sign of h is immaterial here). Since J_B meets J_C, the distance from zero to J_C is at most |D_B|. Consequently zero belongs to the enlarged intersection, with room in each direction at least
```
ρ = min(β, γ−|D_B|).
```
The point is interior to the edge even if ρ = 0. At this point S'_B > 0 by §4, and the two moving terminals and their partners give S'_B ≥ ρ. In fact S''_B ≥ S'_B+S_B−z by the original literal bounds. Since Δ_B ≤ β by the cap sum, (4) gives S''_B ≥ Δ_B. By (1) the B pin passes (2), a contradiction. ∎

### From orientations to SBO targets

For real targets under the tagged tests of [JV §4](crossing_REPORT.md#4-consequences-for-private-choices-networks-and-icp-proved), omit the types requiring unavailable nonunit differences. The two theorems give saturated simplices wherever their hypotheses hold. In particular with at most three such hubs and two adjacent, WUC holds throughout. Opposite replacement gives the cap sum, tight unit rows recover signed remainders, and the tagged lists attach by forest couplings as in JV.

For integer targets under [JU-I](junction_REPORT.md#6-integer-targets-with-many-jt-hubs-proved) round the one fractional cap at each hub down. The sum condition survives by integrality. If both other caps are full the fractional one can instead be set to zero. At q = 3 apply JZ-A or JZ-B to the remaining omissions. All required positive tight totals are integral, and the unchanged tight rows recover zero at zero image even with nonunit differences. JV's coupling proof gives affine ICP at that target. The usual [JU transfer](junction_REPORT.md#transfer-corollary) also applies with its lift and local hypotheses. None of this supplies the local descriptions for arbitrary SBO pairs.

## 6. Exact examples (EXACT with PROVED constructions)

### Two displaced examples from JY

In both [JY §2](residual_REPORT.md#2-a-simple-network-with-three-exceptional-hubs-exact-construction) and [JY §7](residual_REPORT.md#7-a-limitation-even-with-both-groups-proved-for-abstract-caps) use the complement of end 3 at U, numbering from zero. The first mass z is respectively 12 and 18, equal to both remaining free masses. In terminal order take
```
U (z,0,z,0),    V and W each (z/2,z/2,z/2,z/2).
```
The omitted deviations vanish, the losses at U in tag-type order are (8,0,0) and (12,0,0) respectively, and the other losses vanish. Thus the same point serves both tests, even retaining all the ordinary cap rows. The [exact arrays](../code/polygon/comparison.txt) supply the centre totals in the first example. This handles the abstract example without using its parallel-edge reduction. It does not repair the prescribed smallest-literal split in JY.

### Three separated hubs on 65 elements

Use three copies of the [JT gate](lanes_REPORT.md#4-a-six-state-certificate-and-a-fractional-maximum), with [JY's local coordinates](residual_REPORT.md#2-a-simple-network-with-three-exceptional-hubs-exact-construction). In gate order the six selected-end masks are 10,5,9,6,3,12. Consecutive pairs of tags form types 0,1,2. Only type 2 can require omission.

Start with a doubled path P,A,B,C,Q with ordinary endpoints of count one. Subdivide each of its eight edges once by distinct ordinary vertices numbered 0 to 7, in path order and within each link in strand order. Add the eight edges of a cycle through the new vertices in numerical order, closing from 7 to 0. Each new vertex prescribes count two. At A the two left then two right strands have gate indices (0,1,2,3). At B,C the corresponding order is (0,2,1,3). No two hubs are adjacent and each hub has four distinct neighbours of degree four.

Here is a direct SBO realization. The local fifteen coordinates are nine diagonal bits, four active bits and two incoming complements, in that order. Write p for the selected terminal bits, the outgoing active bits and the incoming complements. Keep the four endpoint selections at P,Q and both **unselected** end bits of each cycle edge. This gives 45+4+16 coordinates.

* The left partner takes the first seed with parallel copies at the two outgoing gates and a rank-one pair on each incoming active bit and its complement, separately at each hub. Add rank-one pairs at P,Q and on each cycle edge.
* The right partner takes the second seed at each hub with parallel copies at the incoming gates. At each new vertex use a rank-two uniform block on the two neighbouring path selections and the two cycle bits there.

Both ranks are 28, from 3·6+2+8 and 3·4+8·2 respectively. The right uniform block counts the four unselected ends at the new vertex. The common bases therefore encode exactly the node balances and gate choices. The two seeds are verified SBO in the [JR rerun](../code/routing/README.md). Parallel extension lifts strong bijections by matching representatives, uniform blocks pair the two differences arbitrarily and direct sums take unions of the bijections. Both partners contain the corresponding non-gammoid seed as a minor. The displayed partners have direct sums.

Give every edge end total 12 at mass 24. In A,B,C order use the following private diagonal totals and caps from [all 97 facet rows](../code/polygon/gates.py).

| Hub | Diagonal totals | Caps in type order |
|---|---|---|
| A | (4,8,11,5,24,19,1,0,0) | 12, 8, 9/2 |
| B | (6,6,11,7,24,17,1,0,0) | 12, 6, 13/2 |
| C | (1,11,11,2,24,22,1,0,0) | 12, 11, 3/2 |

In fact the excesses at this target are all zero. For each inward row with private coefficients a and opposite tag sums T, the bound for a unique lower sum T_j is (a·x+12 max T)/(max T−T_j), clamped at 12 and minimized over rows. Each fractional cap counts toward q. The [certificate](../code/polygon/gates.txt) gives the full target, ten common bases as decimal masks and their positive multiplicities. Bits run from least significant upward in local block order A,B,C, then P,Q, then the cycle edges in order with the departing end first. Direct membership, summation and gcd elimination on the homogenized support give an independent saturated representation.

### A polygon where the boundary step matters

Omit type 2 throughout. Split on the first left bit at A. On the first group of mass 12 fix the cycle bits to (12,0) on each edge. Each intermediate vertex now transmits complementary path totals. Each doubled link has strand totals summing to twelve at either side, starting from P and using the hub sums. Write x,y,s for the first right totals at A,B,C. The first left totals are 12,12−x,12−y respectively. At A the losses are (x,12−x,0). Impose the tight retained row x = 4. We have specified a face by literal bounds and a retained equality.

At B,C the losses now read
```
B (0, |y−8|, |y−4|),            C (0, |y+s−12|, |s−y|).
```
Thus the relaxed face is exactly 2 ≤ y ≤ 12, 0 ≤ s ≤ 12, 1 ≤ y+s ≤ 23. Its corners (2,0), (2,12), (11,12), (12,0), (12,11) each violate one of the omitted bounds. At the simultaneous zero (4,4), the first free mass at B is four and 4+4 > 6, so the B pin fails. The C pin alone raises rank 30 to 31 in the 32 path and cycle variables.

At (2,2) the B retained loss six is tight and the omitted loss two is allowed. At C the retained losses are zero and eight, with S' = 2. Hence the C pin works and raises rank 31 to 32. The same calculation works after rounding down. The script checks the ranks and realizes this boundary split with the listed bases. This example concerns one face of one split. No necessity is asserted across other faces or literals.

### Nonminimal shared literals

[adjacent.py](../code/polygon/adjacent.py) tests the doubled triangle at masses five through seven. Take every integral feasible edge margin with both end totals at least two, restricted to selection of the first AB end at A having mass z > S_C. Use every positive strict omitted cap at each hub and every integer triple summing to twice the free mass with that cap. The search found 56,295 full-rank splits, one per case. In 3,405 the first certificate found uses a C equation with both free masses at least its omitted cap. These counts describe the search order and make no claim of necessity. [Output](../code/polygon/adjacent.txt).
