# Using a limiting cut without recovering its missing charge

## Summary

- **PROVED, KC (§§1–4).** With three omitted types at distinct hubs, the orientation conclusion holds if a retained cap at one exceptional hub is at most the **larger** omitted cap at the other two. [KB](portsplit_REPORT.md) gave this unconditional test with the smaller one. No free-mass ordering, balance assumption or graph restriction is needed.
- **PROVED, cut criteria (§§3–4).** A cheap cut charging one omitted type can bound the motion of the corresponding pair sum in a different split. The proof never asks for the signed mass of that charge. If the literal at the original anchor is too large, a second anchor supplies the required test. A separate test allows two omitted charges at a smallest hub.
- **PROVED, reductions (§5).** We give necessary conditions on a minimal failure of the three-exception orientation statement, including restrictions on ordinary subset sums and on hubs without omissions. These concern the orientation model only.
- **EXACT (§6).** At a degree-44 target of a 45-element rank-18 SBO pair, all nine anchor/type choices of KB §5 fail both before and after rounding. KC applies. A literal split has full rank using one retained pair equation, and a direct saturated representation has twelve distinct common bases. Separate checks cover 373,741 polygon sections.
- **OPEN.** We have not proved unrestricted q = 3. In particular all retained caps at each exceptional hub could exceed both other omitted caps. The general SBO question remains open.

[Reproduction commands and logs](../code/barrier/README.md). These are internal research results.

## 1. Statement and ingredients (PROVED background)

Use the [JU network](junction_REPORT.md#2-the-orientation-problem-and-its-split-proved). Each edge selects one of its ends. Ordinary nodes prescribe counts and four-terminal hubs select two ends. Let k be positive real mass, b the end totals satisfying the edge and node equations and boxes. For a state X (a pair of ends at one hub) put
```
D_X = b(X)−k,      e_X = max(0,D_X),      λ_X = e_X+t_i,
```
where λ is its aggregate state mass and i denotes the type X,Xᶜ. The three nonnegative remainders sum to the free mass S, the smallest terminal or complementary total. Give them caps C_i in [0,S] with Σ C_i ≥ 2S.

Seek a positive list respecting these data with [JV signed recovery](crossing_REPORT.md#1-orientation-data-and-the-two-missing-equations-proved). For arbitrary signed coefficients supply the signed mass, edge totals and signed remainders of tight caps below S, except at omitted types. Integral supplied data must force integral coefficients and zero data must force zero coefficients. The linear branches of the excess formulas are frozen at the positive targets. At most one type is omitted at each of three hubs A,B,C. Write α,β,γ for their omitted caps, and L_H for the **smaller retained cap** at exceptional hub H. The cap sum gives
```
S_A ≤ L_A+α,    S_B ≤ L_B+β,    S_C ≤ L_C+γ.
```
Omissions at zero or S need no data by absence of states at equality. If fewer than three strict omissions remain, use JV.

**Theorem KC.** If the hubs can be named so that L_A ≤ γ, the orientation conclusion holds. In particular this covers the whole range min(β,γ) < L_A ≤ max(β,γ) after naming the other two appropriately. We first prove the geometric assertion needed when KB cannot recover the mass of its double group.

### A literal split

Choose a varying terminal bit or its complement at A. Let z be its mass and w the end totals in the first group, in which the literal always holds. Let r = b−w, K = k−z. Put primes and double primes on the respective group quantities. In the relaxed polytope P require balances at mass z, the literal equation and
```
max(0,b_l−K) ≤ w_l ≤ min(z,b_l),
d_X = w(X)−z ≤ e_X+C_i             at all retained states X.
```
At any type the two rows say m_i ≤ C_i where
```
I_X = [−e_{Xᶜ},e_X],    m_i = dist(d_X,I_X),
S = S'+S''+Σ m_i,       t_i = m_i+t'_i+t''_i.                       (1)
```
These are the JU excess identities. Call a face safe at a hub if its omitted bound holds throughout the face. At B,C denote the omitted coordinates by u,v, their ideal intervals by I,J. The signs can be chosen by choosing either opposite state.

We record the exact parts of JZ used below.

1. [JZ §2](polygon_REPORT.md#2-a-simultaneous-comparison-lemma-proved) gives a face F of P safe at A, with a point where every unsafe hub among B,C has its coordinate in its ideal interval. The omitted loss at A is nonnegative affine because its split bit is fixed in each child. No size hypothesis is needed here.
2. If every hub is safe, take a vertex. With just one unsafe hub and an ideal point, use [JZ §3](polygon_REPORT.md#3-crossing-one-interval-with-an-arbitrary-literal-proved). A successful vertex or edge on any face is enough. An edge joining opposite violations of one bound gives the equation d_X = 0 if the other omitted bounds hold there.
3. More precisely, [JY §1](residual_REPORT.md#1-two-choices-of-group-proved) permits adding the equation d_X = 0 at an omitted type when
   ```
   S' > 0,          m_g+S' ≤ C_g for both retained types g.          (2)
   ```
   Call this a pin. It suffices that the tight equations of P and the added pins have full rank at a point satisfying all omitted bounds. At a pin set the first omitted cap to zero. The other first caps are full by (2). Both first excesses of that type vanish, so the pair sum equals one on every first term. This supplies the signed equation. Tight retained pairs use the signed tight parent remainder, and tight literals fix a bit in one group. After splitting nodes on their pair equations, full rank gives a forest and hence integral recovery by leaf subtraction. The first caps before pinning are min(S',C_i−m_i), and residual caps use min(S'',C_i−m_i−t'_i) with the actual first table. The JU subtraction argument applies. The two children each have at most two omissions since A is fixed, so JV supplies both lists and (1) gives their signed inputs.

In the edge argument the precise room needed for a pin of cap h is the interval [−e_{Xᶜ}−h,e_X+h] along that edge. Opposite violations provide it. At a hub with a violation on a face no retained pair row can be tight in its relative interior, since a tight retained type g would force m_i ≤ S−C_g ≤ h throughout. After splitting nodes at tight rows, the directions on an edge form the one-dimensional space of balanced flows on the free edges. A simple cycle generates it and visits an unsplit hub at most once. Thus a varying pair sum at such a hub changes by one cycle unit, with one moving end in each part. At d_X = 0, room as above gives S',S'' ≥ h by the moving ends and their partners, as in JZ §3. Hence (1) gives (2). We use the cycle speed only at hubs known to be unsplit.

## 2. A one-sided bound in the relaxed split (PROVED)

**Lemma.** For the literal at A suppose that throughout P
```
u ≥ −ρ,        ρ ≥ 0,        ρ+e+β ≤ γ,       z ≤ L_C+γ,            (3)
```
where I = [−f,e], so e and f are the two excesses of the chosen type at B. Then a first-group split with full recovery exists. In particular z need not be at most S_B or S_C.

Take F as in §1. It suffices to treat the case where both B,C are unsafe and F meets the rectangle I × J in the (u,v) coordinates. Intersect F with that rectangle and take a vertex of the section. Its minimal face L in P maps injectively to (u,v) since any kernel direction there would perturb the section vertex both ways. Thus L has dimension at most two and is safe at A. It contains a point with both coordinates ideal. Again dispose of the cases with at most one unsafe hub. Assume every vertex of L violates some omitted bound.

### When B can fail on just one side

Suppose B can violate only above e+β. Minimize u on L restricted by v ∈ J and take a minimizing vertex of that section. Its u is at most e by the ideal point. It is safe at both hubs, so lies inside an edge of L, since the section uses just one coordinate. If B is safe on the edge then §1 applies to C. Otherwise one endpoint has u > e+β and the other, with smaller u, must violate C. Both hubs are unsplit on the edge. Both coordinates vary, hence |Δu| = |Δv|. From the section point to the latter endpoint the change exceeds γ. This gives u < e−γ ≤ −ρ, impossible.

If B can violate only below −f−β, maximize u on the same section. This gives u ≥ −ρ, and also u ≥ −f by the ideal point. Now an endpoint violating B below must be opposed by an endpoint violating C with larger u. Its value exceeds −ρ+γ ≥ e+β, impossible. The other alternatives are as before.

### When B can fail on both sides

In this case ρ > f+β and therefore
```
γ−β ≥ ρ+e > f+e+β.                                                 (4)
```

**Edge observation.** An edge of L containing a point with u ∈ I and v ∈ J gives a solution. In fact the same holds at u = 0 with dist(v,J) ≤ β. The specified point is safe. If just one hub is unsafe on the edge, both endpoints must violate that hub in opposite directions, and its pin works. Otherwise both hubs are unsplit and both coordinates vary. Any endpoint violating C is more than γ−β away in v from the specified point. By equal speeds and (4) it also violates B. Consequently the endpoints violate B in opposite directions. Pin u = 0. For a point initially in I × J the change in v to get there is at most max(e,f) < γ, and in the second case we already have u = 0. Thus the other bound is respected.

Dimension one is settled. In dimension two regard L as a polygon using the injective projection. From the ideal point move horizontally toward u = 0. Meeting the boundary inside the ideal rectangle settles the problem by the edge observation or a vertex. Otherwise the line u = 0 meets the interior at a value of v in J. Its two boundary points must each be more than β from J, again by the edge observation. Thus the entire segment u = 0, v ∈ J lies in the interior, with more than β of room at either end. In particular O = (0,0) is interior.

### The pin at B works at O

At a varying coordinate's interior zero, S' is positive. Otherwise a first terminal is fixed to zero or z throughout the face and the coordinate has a constant weak sign, impossible at an interior zero. If the B pin fails, (1) and the cap sum give S''_B < β. Some residual terminal total at B is then below β or above K−β.

On the line u = 0 the direction is a simple cycle after splitting B at its omitted pair. Indeed adding that pair sum to the active equations reduces dimension to one. The cycle speed is one in v, since C remains unsplit and v varies. All terminal speeds are zero or ±1. With more than β of room on either side of O, the indicated residual terminal must be constant on this line. Its partner in the same part is constant there too. Their residual totals thus depend only on u on L.

Choose the sign temporarily so this part has residual sum K+D−u, with D its signed parent difference. On v = 0 the cycle now leaves B unsplit, so one of these two residual entries is constant and the other has slope −1 in u. Both violations at B occur somewhere on L, so the pair is feasible for u ranging past both −max(0,−D)−β and max(0,D)+β. This uses only their dependence on u, not the length of the horizontal section. At zero the moving entry therefore lies in
```
[max(0,D)+β, K−max(0,−D)−β].
```
Its partner lies there too by the sum K+D. This contradicts the small residual literal. Restore the original signs.

### Completing the polygon

If the C pin also works at O, the two equations give full rank. Otherwise, in each part of the C omitted pair one first total is above z−γ and the other below γ. Indeed a failing retained test gives m_g+S' > C_g ≥ L_C ≥ z−γ. If m_g = 0 use the definition of S'. Otherwise choose the state ij of g whose first deviation accounts for the positive loss. Then
```
z−γ < m_g+S' ≤ w_i+w_j−z+S' ≤ min(w_i,w_j).
```
These two ends come from opposite parts, each with first sum z at O.

If any C terminal is constant on L, one sign of v is bounded strictly below γ in that direction throughout L. For a fixed value l the pair deviation lies in [l−z,l], up to sign. Take the boundary point on u = 0 in the restricted direction. It is safe, so lies inside an edge. If just one hub is unsafe on the edge, use §1. Otherwise a C violation can occur only in the other direction, at distance more than γ from this point. Equal speeds and (4) imply that endpoint also violates B. Both endpoints therefore violate B, on opposite sides since the point has u = 0. Use the B pin here.

If all four C terminals vary on L, the two cycles of the free graph meet only at C. To check this, remove C from its component, subdividing loops first. Every edge at C lies on a cycle. Each of the t remaining components touching C has at least two links to C. The original component has cycle rank 4−t plus the sum of their cycle ranks, at most two. Hence t = 2 and both are trees. B lies on one of the two cycles. Along u = 0 this cycle is fixed since u varies on L and only this cycle can change it. Thus the B pin stays valid along the line. If its two boundary points both violate C, they give the full crossing room at C for the cycle varying v, hence a C pin at O. Otherwise a safe boundary point works with the unchanged B pin. In each boundary argument the edge is transverse to u = 0 since that line meets the polygon interior. This proves the lemma. ∎

## 3. Using a cut in a different split (PROVED)

Take **any** type at A, with X the state for which b(X) ≤ k. At equality either choice works. Use the cuts of [KB §3](portsplit_REPORT.md#cuts). Put X inside and Xᶜ outside. Other hubs can be divided into two pairs with Y outside. For crossing edges mark the inside ends paid or unpaid. The number of internal edges minus the sum of inside counts away from A (one per divided hub) plus the number unpaid must equal one. Thus by summing inside counts at mass z,
```
d_X = Σ_paid w_l − Σ_unpaid (z−w_l) + Σ_divided d_Y.                (5)
```
The cut costs Σ_paid b_l + Σ_divided (e_Y+C_type(Y)). KB uses (5) with d_X = z. Here we use it with **d_X ≥ 0**, including splits that allow singles and doubles together.

There is always a literal at A of mass z = S_A forcing this inequality. Select an end in X or deselect an end in Xᶜ. The minimum of these four literal totals is S_A. Indeed if an end in Xᶜ has total S_A, its partner there has total at least k−S_A and hence exactly that much. Similarly if an end in X has total k−S_A, its partner there has total S_A. The literal is varying since the omission is strict.

**One omitted charge.** Suppose a cut divides B at its omitted type, with outside state Y, and all other divisions are retained. Write its cost as ρ+e_Y+β. For this literal throughout P, (5) gives
```
0 ≤ d_X ≤ ρ+u,       u = d_Y.
```
Thus whenever the cost is at most γ and S_A ≤ L_C+γ, §2 gives the orientation conclusion. The state at A need not be retained. No recovery of the signed Y mass is involved.

**One or two omitted charges at a smallest hub.** Suppose S_A ≤ min(S_B,S_C). Also allow a division at the omitted type of C. Write e_B,e_C for the excesses of the charged omitted states, using e_C = 0 if C has no such charge. Let ρ be the sum of all other costs, excluding both omitted charges. If B is charged, a further sufficient condition is
```
R + max(0,S_A−L_B) ≤ γ,       R = max(e_B,ρ+e_C).                  (6)
```
For a double charge one can exchange B,C as well. This test can use cuts of cost above γ.

Indeed suppose first-group splitting fails. By [JZ-R §5](polygon_REPORT.md#5-what-can-still-go-wrong-proved-reduction-jz-r) an edge safe at A meets I × J at some (u₀,v₀), with both coordinates varying at equal absolute speed and neither endpoint satisfying both enlarged intervals. Keep the signs of the charged states. By (5), u₀ ≥ −ρ−e_C since the other omitted contribution, if present, is at most e_C there. Also u₀ ≤ e_B. Hence |u₀| ≤ R. In the u parameter the intersection of the enlarged intervals lies strictly inside the edge range by convexity and the endpoint violations. It contains zero with room at least
```
h = min(β,γ−R)
```
on each side, since zero belongs to I and the distance in v from J at zero is at most R. As in §2, S'_B > 0 there. The two moving ends and their partners give S'_B ≥ h. Every original end total lies between S_B and k−S_B, so S''_B ≥ S_B−z+S'_B. Since S_B−L_B ≤ β and z = S_A ≤ S_B, (6) gives S''_B ≥ S_B−L_B. Now (1) gives (2) at B. Its pin solves the edge, a contradiction. ∎

## 4. Changing anchors and proving KC (PROVED)

Start with L_A ≤ γ. We may also assume S_A ≤ L_C+γ. Otherwise
```
L_C < S_A−γ ≤ α,           S_C ≤ L_C+γ < S_A ≤ L_A+α.
```
Exchange A,C once to get both inequalities with the new names.

Use a retained type at A of cap c = L_A. Let M₁ be the minimum cut cost and M₀ the minimum disallowing omitted divisions at B,C. If min(c,M₀) ≤ M₁, [KB §5](portsplit_REPORT.md#5-the-three-exception-state-split-proved-kb) applies since the mass is at most γ and the type is retained. Otherwise
```
M₁ < min(c,M₀) ≤ γ.
```
Every minimizing cut uses an omitted division since M₁ < M₀. It cannot charge C since that alone costs at least γ. Thus §3 applies with the omitted charge at B. This proves KC. ∎

More generally even when c > γ the same proof at this anchor works for a retained type with M₁ ≤ γ and S_A ≤ L_C+γ. Indeed if M₁ = M₀ use KB, otherwise use §3. For the [abstract change of omission in KB](portsplit_REPORT.md#what-changes-when-a-charged-row-is-omitted), the original anchor has S_A = 16 and L_C+γ = 8. Use C instead, since L_C = 3 ≤ α = 4 and S_C = 8 ≤ L_A+α.

**Transfer.** Under the [JV §4 tagged hypotheses](crossing_REPORT.md#4-consequences-for-private-choices-networks-and-icp-proved), take the unavailable nonunit differences as omissions at real targets. The orientation conclusion and tagged covers give a saturated simplex wherever the tests apply. At integral targets use [JU-I](junction_REPORT.md#6-integer-targets-with-many-jt-hubs-proved). Round the one fractional cap per hub down, setting it to zero if both other caps are full. Apply KC or §3 at q = 3 with these rounded caps. The sum condition survives, positive tight demands are integral and unchanged tight rows still give zero for zero image. Forest attachment gives affine ICP at that target. The common-base transfer requires JU's lift and local hypotheses. The argument does not assert them for arbitrary matroids or arbitrary IDP polytopes.

## 5. Restrictions on a minimal failure (PROVED)

Consider **all** real orientation instances of §1 with at most three omissions, allowing arbitrary caps satisfying the sum condition. If there are failures, minimize lexicographically

1. the number of hubs,
2. the dimension of balanced directions on the varying edges (the cycle rank),
3. the sum of squared degrees of ordinary nodes.

Delete fixed edges and adjust ordinary counts. A hub with a fixed end has S = 0 and can be made ordinary, so minimality excludes it. Isolated ordinary nodes can be ignored. By JV there are three strict omissions. Write a ≤ b₀ ≤ c₀ for their sorted caps.

**Hub restrictions.** Each exceptional hub has both retained caps strictly above both other omitted caps by KC. At a smallest exceptional hub every retained type has M₁ strictly above the larger of the other omitted caps by §4, since S_A ≤ S_C ≤ L_C+γ with γ that larger cap.

At every hub **without** an omission all caps exceed a. Otherwise apply the KB split at that hub with cap c ≤ a and with M₀ disallowing all three omitted divisions. Set z = min(c,M₀). Throughout the relaxed double polytope every omitted loss is at most z, so a vertex works. When z < M₀, use the tight retained cap and the binary residual edge of KB. At z = M₀, use the tight cut, the two residual sides and the single table of KB. All charged divisions are retained. The recovery proof in [KB §§4–5](portsplit_REPORT.md#4-joining-the-residual-sides-at-equality-proved) applies word for word to the interfaces. Specifically the double mass comes from the cap or from the paid ends and charged states, and a retained single remainder can be filled to its cap or to exhaustion. Each child has lost the anchor hub, has at most three omissions and obeys the cap sum, so minimality supplies its list in place of JV. Skip a zero double group. This contradicts failure.

**Ordinary nodes and edges.** For every nonempty proper subset of the ends at an ordinary node of positive degree, the sum of its totals has distance **strictly greater than b₀** from kℤ. Every varying edge also has both totals above b₀.

First, a subset with sum ℓk could be separated as an ordinary node with count ℓ, leaving the complementary count at the other node. All new orientations are old orientations and all supplied data stay the same. The dimension cannot increase, and the sum of squared degrees decreases, a contradiction.

Otherwise write the sum as ℓk+x, 0 < x < k. Split the node of count n into two ordinary nodes with counts ℓ+1 and n−ℓ, joining them by a new edge with total x on the complementary side. Its bit on that side is the subset count minus ℓ, hence recovered on signed data. Contracting this edge identifies the new balance space with the old one, since its value is determined by the old edges and conversely every balanced perturbation extends. The edge varies in that space. A bridge would have total divisible by k by summing counts on one side, and every nonbridge admits a cycle perturbation.

If z = min(x,k−x) ≤ b₀, split on this literal of the new edge. Throughout the relaxed polytope at most one omitted bound needs checking. A feasible point respecting all three exists by grouping a JU list by the literal. Take a vertex if possible. Otherwise the remaining interval has opposite violations at adjacent vertices by connectivity, and use §1 on that edge. Both children have all previously fixed edges fixed and the new edge fixed as well. Thus their dimensions have strictly decreased, and no new hubs are needed. Minimality supplies the lists. As in §1 tight demands pass by subtraction at retained types, and at most the same three omissions remain in each child. The signed split mass is known from the original subset sum. This proves the contradiction. For a varying original edge the same literal argument applies directly.

In particular every ordinary degree d satisfies d b₀ < k. In any order of its ends the d partial sums, starting at zero and stopping before the full sum, are pairwise separated by more than b₀ on the circle of circumference k. Sum the circular gaps. Degrees one cannot occur after deletion of fixed edges.

These restrictions apply to minimal failures in the enlarged orientation class. A split can change the order and sizes of caps in its children. We have not shown that any one of these reductions alone solves all instances with a small edge or subset sum.

## 6. Exact checks and limitations (EXACT with PROVED constructions)

### A target missing all nine KB choices

Use three [JT gates](lanes_REPORT.md) on the [KB connector](portsplit_REPORT.md#6-verification-and-limits-exact-with-proved-constructions). In order the arcs are
```
A→u₁  A→u₂  u₁→B  u₂→B  B→v₁  B→v₂  u₁→C  u₂→C  C→v₁  C→v₂  v₁→A  v₂→A.
```
An active bit selects the tail. Require net outflows 1,0,−1,0 at u₁,u₂,v₁,v₂ and conservation at the hubs. For bits a,b,c,d,e,g,h,i,j,l,m,n take the following terminal vectors p in gate order, changing the order at B relative to KB.
```
A  (1−a,m,n,1−b),         B  (c,d,1−g,1−e),         C  (h,1−j,1−l,i).
```
These are the selections at the ordinary sites, complementary to the physical hub selections. Complementation preserves the three remainders. The local tags are masks 10,5,9,6,3,12 with bit zero first. Types 0,1,2 are the consecutive opposite pairs, with omission at type 2.

As in [JY §2](residual_REPORT.md#2-a-simple-network-with-three-exceptional-hubs-exact-construction), use nine diagonal bits, four gate bits y (p XOR mask 10) and the two bits p₁,p₃ per gate. Take the first seed with parallel copies y₀,y₂ of elements 0,2 and two rank-one pairs (y₁,p₁),(y₃,p₃) on the left. On the right take the second seed with parallel copies y₁,y₃ of elements 1,3 and four uniform blocks on p across the gates. In site order u₁,v₁,v₂,u₂ take indices (0,1,2,3) at A,C and (0,3,2,1) at B. Block counts (2,1,2,1) enforce exactly the ordinary balances. These direct sums have rank 18 on 45 elements. The [seed checks](../code/routing/README.md) verify SBO and non-gammoid minors. Strong bijections lift by matching representatives in parallel classes, pairing uniform differences arbitrarily and taking unions across direct sums. The seeds remain minors.

At mass 44 the [direct certificate](../code/barrier/example.txt) gives the following data.

| Hub | Diagonal totals | p totals | Caps |
|---|---|---|---|
| A | (1,7,21,2,44,42,1,0,0) | (36,10,22,20) | 8, 7, 3/2 |
| B | (13,11,11,14,44,30,1,0,0) | (20,12,32,24) | 12, 11, 3/2 |
| C | (9,3,9,10,44,34,1,0,0) | (32,10,34,12) | 10, 3, 15/2 |

[example.py](../code/barrier/example.py) computes the 97 tagged facets on 198 columns and substitutes the totals as in KB §6. All three fractional caps count toward q. It checks every base against both direct sums, gives the target as the sum of the displayed masks with multiplicity and verifies affine independence and lattice index one by integer column operations. The twelve distinct masks start with gate A in the least significant bits.

[choices.py](../code/barrier/choices.py) enumerates the KB cuts for all three types at each hub, testing both ways to break a tie. For fixed sides and divisions the number of paid edges is fixed, so the cheapest such edges suffice. Every choice fails at least one of the three sufficient conditions of KB §5, both with the real caps and after rounding. [All costs and failed conditions](../code/barrier/choices.txt). The JW ordering also fails as all omitted caps are below eight. At the unique smallest hub A the two other omitted imbalances have magnitudes 12 and 2, each larger than the other omitted cap, so the numerical test of JZ-R fails in both orders.

Take X to be the two outgoing ends at A, type 1, of total 32. Here c = 7 and M₀ = 8. The throughputs obey
```
j_A = j_B+j_C−1.
```
This cut puts both u sites inside, both v sites outside and divides B,C with their outgoing ends outside. Both outside excesses vanish. At B the charged type is omitted, at C it is retained with cap three. Hence M₁ is at most 9/2 before rounding and four afterwards, with equality by enumeration. In the split a = 1 of mass eight, the first throughput at A is at least eight, so u ≥ −3. The cut costs at most γ and 8 ≤ L_C+γ even after rounding. This is the one-charge case of §3. Independently the exhibited first arc totals
```
8 3 8 0 8 0 8 3 8 3 8 3
```
have active rank eleven from balances and boxes. The retained C equation on arcs h,i with sum eleven raises the rank to twelve. This example separates sufficient tests. It does not exclude other successful methods at this target.

### Polygon sections

[sections.py](../code/barrier/sections.py) tests the two-dimensional geometry independently of the global wiring. At mass k = 2z take
```
b_B = (z,z,z+p,z−p),           w_B = (z−x,x,y,z−y),
b_C = (z−p,z+p,z+q,z−q),       w_C = (z−y,y,t,z−t).
```
Here q is a local offset. The omitted pair 02 gives u = y−x ≥ −x and v = t−y. Give 01 full cap at both hubs, 03 caps S_B−β and g respectively. The ranges in the script have p negative, x+β ≤ γ and g ≥ z−γ, giving (3) with e = 0. Both free masses are below z. Boxes and retained rows bound y, t and y+t. Keep sections with (y,t) = (x,x) interior. The tests enumerate corners, then try both pins at that point, then seek a single valid pin on a boundary edge. Of 373,741 sections, 297,453 passed at a corner, another 64,042 at the joint pins and the remaining 12,246 on the boundary. For example (z,x,p,q,β,γ,g) = (24,6,−2,2,2,12,13) works at (6,5) using the B pin. [Counts and corners](../code/barrier/sections.txt).

These computations test finite data. The open case includes large retained caps at all three exceptional hubs and cuts too costly for the bounds in §3. We have neither a proof nor a counterexample for unrestricted q = 3 or the general SBO question.
