# Changing the splitting event at three exceptional hubs

## Summary

- **PROVED, KA (§2).** A path of ordinary nodes with monotone literal totals can replace the common edge of JZ-A if its last implication forces the appropriate terminal. Separately, when ordinary counts are half the degrees and every varying edge has both totals at least the split mass (after removing fixed edges and adjusting counts), the two JZ-B comparisons hold regardless of the omitted pair imbalances.
- **PROVED, KB (§§3–5).** One can split on a whole two-end state. A minimum cut computes its maximum outside the chosen hub, allowing arbitrary other capped hubs in the connector. When the cut limits the state, the two sides can be solved separately and rejoined by forests. A cut separating the remaining exceptions removes the size restriction in the split step.
- **PROVED consequence.** With three exceptions it suffices that a retained cap at one exceptional hub be at most both other omitted caps. There is no ordering of free masses, balance condition, or restriction on the other hubs in this result. A stronger test uses two cut minima.
- **EXACT (§6).** A 45-element rank-18 SBO pair has a degree-32 target with three fractional caps. The selected state has local cap twelve but maximum four, certified by a cut charging two other hubs. An explicit saturated support has eleven distinct common bases. Separate checks exhaust small cut problems and test the literal comparisons.
- **OPEN.** Some displaced edges may survive all literal tests, and an unavailable cap can itself limit a state split. We do not know whether the union of the tests covers unrestricted q = 3. The general SBO question remains open.

[Exact checks and commands](../code/portsplit/README.md). These are internal research results.

## 1. Data and recovery goal (PROVED background)

Use [JU](junction_REPORT.md#2-the-orientation-problem-and-its-split) and [JZ §1](polygon_REPORT.md#1-statements-and-split-data-proved). One end of every edge is selected. Ordinary nodes prescribe counts and hubs select two of four ends. At positive real mass k let b denote the end totals. At a hub, states X and Xᶜ form a type i. The two state masses have the form
```
λ_X = e_X+t_i,       e_X = max(0,b(X)−k).
```
The three remainders sum to the free mass S, the smallest terminal or complementary total. Use 0 ≤ t_i ≤ C_i ≤ S with Σ C_i ≥ 2S. We seek a positive list meeting the margins and caps, with the following signed recovery. Integral signed mass, edge totals and signed remainders of tight caps below S must imply integral coefficients. Zero supplied data must imply zero coefficients. At most one type at each of three hubs A,B,C is omitted from the supplied data. Caps zero or S need no supply by absence of states at equality. With fewer exceptions use [JV](crossing_REPORT.md). Call the omitted caps α,β,γ respectively.

For a group of mass z and end totals w, write r = b−w, primes for the group and double primes for the rest. Use group balances and
```
max(0,b_l−k+z) ≤ w_l ≤ min(z,b_l),
d_X = w(X)−z ≤ p_X = e_X+C_i.                                     (1)
```
Use both rows of each type unless deleted. Their meaning is m_i ≤ C_i where
```
m_i = max(0,d_X−e_X,−d_X−e_{Xᶜ}),  S = S'+S''+Σ m_i,
t_i = m_i+t'_i+t''_i.                                                (2)
```
These are the JU excess identities. In particular removing a type's two rows has the same effect as giving it cap S. Also m_i ≤ z since |d_X| ≤ z. Signed recovery uses the branches of the excess formulas at the positive targets throughout.

## 2. Two literal choices (PROVED, KA)

### An implication along a path

At B choose an omitted state X with b(X) ≤ k. Call selection of an end in X, or nonselection of an end in Xᶜ, a favourable literal. In a group where this literal always holds, d_X ≥ 0. Thus the omitted loss there is the **nonnegative affine** function d_X. The other group need not fix that bit.

Take a simple path from A to B with ordinary internal nodes. On each edge take selection at the end nearer A, or on every edge take the complementary bit instead. Suppose the bit totals are nondecreasing along the path, the first bit varies and the last bit is favourable at B. Then the three-exception orientation conclusion holds.

In fact we can impose these implications in the network before splitting. At an intermediate node with incoming and outgoing path-end bits p,q, the first convention needs 1−p ≤ q and the second needs p ≤ 1−q. The totals allow us to require p+q in {l,l+1} with l = 1 or 0 respectively. Replace the node by one taking these two ends and a new edge, with count l+1, and its remainder of count decreased by l. The new bit on the remainder side is p+q−l. Its total is in [0,k], and both node equations hold. These new bits are recovered integrally and at zero by substitution. Do this at all internal nodes.

Split on the initial bit. In the first group the last bit is fixed by boxes and balances alone, including after dropping any pair rows. At A the omitted loss is affine since the first bit fixes an end in both groups. At B the preceding favourable sign suffices. Apply the [JZ simultaneous comparison](polygon_REPORT.md#2-a-simultaneous-comparison-lemma-proved) with these two affine losses. The comparison proof uses only their affine nonnegativity on the enlarged systems. It gives a face safe at A,B on which C is safe or its ideal interval is attained. [JZ §3](polygon_REPORT.md#3-crossing-one-interval-with-an-arbitrary-literal-proved) gives a vertex or one interior equation. Both children lose A, so JV applies, and the added path bits can be discarded. ∎

### Paired ends in even graphs

Remove fixed edges, adjusting node counts for their fixed selections. Hubs with a fixed end have S = 0 and may be treated as ordinary nodes. Suppose every remaining ordinary count is half its degree. Suppose a literal at A has mass z > 0 and every remaining edge has both totals at least z. Then the three-exception orientation conclusion holds, even if neither omitted pair at B,C is balanced.

Here are the two [JZ-B comparisons](polygon_REPORT.md#1-statements-and-split-data-proved). At B,C partition the four ends according to the omitted type, pairing the two ends of each state together. At each other hub choose a type i to pair with probability at least
```
max(0,1−C_i/z).
```
Such probabilities exist. At z = S this is the cap sum inequality, and decreasing z only decreases the requirements. At A use this same rule in the first comparison. In the second comparison always pair according to its omitted type. Pair ordinary ends arbitrarily. All choices of pairings can be combined, for example by product weights.

For each pairing, alternating the graph edges and the local pairs gives even cycles of ends. Select alternate ends, choosing the phase on the cycle of the split edge to realize the prescribed literal. These orientations meet all counts. A paired type has deviation zero in that orientation, since each of its two parts has one selection. On averaging with total mass z, the deviation in either sign of each required type is at most its cap. All boxes in (1) are [0,z]. Both B,C deviations vanish, and in the second comparison the A loss is zero too. This proves both tests. ∎

The same proof only needs, for each positive-weight choice of hub pairings, a count-feasible orientation selecting the split literal and one end in each paired part. The even graph condition supplies these orientations without searches. The averaged orientations certify the comparison points. JZ then constructs the support.

## 3. A cut formula with caps inside the connector (PROVED)

At A choose **any** type i, and its state X of smaller total, so q₀ = b(X) ≤ k. Use q₀ to distinguish this number from the number q of fractional caps. Open A into two nodes s,t on X,Xᶜ. In a single term let the selected counts be j at s and 2−j at t. We call j = 2,1,0 double, single, empty. In particular the double mass is the remainder of type i. A loop may be subdivided first.

Ignore all caps at A. Keep arbitrary caps as in §1 elsewhere. To prescribe mass z of doubles, impose (1) away from A, all edge boxes and balances, and counts 2z,0 at s,t. Thus every end at s is selected throughout the group and none at t. Let M be the maximum feasible z. The zero group is always feasible. The following formula extends the flow connector of [JT §3](lanes_REPORT.md#3-arbitrary-flow-connectors-proved).

### Cuts

Put s inside and t outside. Put each ordinary node on either side. Each other hub may be on one side or divided two ends to each side. For a divided hub let Y be its outside pair. Write E for the number of edges internal to the inside and N for the sum of the inside counts apart from s, counting one for each divided hub. For each crossing edge use its inside end l. Mark some crossing edges paid and the others unpaid. Retain the cuts with
```
E − N + number unpaid = 1.
```
Then
```
M = min ( Σ_paid b_l + Σ_divided p_Y ).                             (3)
```
When two rows of a type have been deleted, one may instead disallow that division of its hub. We will use this version to avoid recovering omitted rows.

Indeed the count at the inside half of a divided hub is 1−d_Y on a single term, where d_Y now denotes the number selected in Y minus one. Summing inside counts gives the identity
```
j = E−N + Σ_crossing l + Σ_divided d_Y                              (4)
```
with l denoting the selection bit. At mass z use the scaled constants and group deviations. In a double group each unpaid term contributes at most z, a paid end at most b_l and a divided pair at most p_Y. Thus every retained cut is an upper bound. The cut consisting of s alone with the smaller of its two ends paid bounds z by that end total. Subdivide loops at A before taking this cut.

### Why these cuts suffice

Suppose first that only one type of pair rows is used at each hub, or none. Split each constrained hub into two nodes of count one with a signed transfer between them. The transfer into one part in the count convention is its selected sum minus z, the opposite part having the negative transfer. For part Y this variable ranges over [−p_{Yᶜ},p_Y]. This is an ordinary bounded flow system. More explicitly, orient each original edge arbitrarily and use the selected bit at its tail as the flow. Net outflow at a node is its required count minus indegree, scaled by the mass, with the signed transfer added for a divided node. Moving the transfer to the other side gives an incidence column. All original arcs have the boxes (1).

The bounded-flow cut test follows by subtracting lower bounds and applying max-flow min-cut. In end counts it is exactly the inside total demand bounded by internal edges plus upper bounds at crossing ends and incoming transfers. Taking the two possible upper bounds z and b_l separately gives
```
m z ≤ g,       g = Σ_paid b_l + Σ_divided p_Y,
m = 2ε − E + N − number unpaid,
```
where here N excludes **both** s and t, and ε indicates inclusion of s. A divided hub contributes one to N when one part lies inside and two when both do. At the parent mass the analogous inside sum gives
```
g ≥ k m + (q₀−2k)(ε−η)
```
where η indicates inclusion of t. Indeed the parent counts at s,t are q₀,2k−q₀ and each transfer b(Y)−k is at most p_Y. For m ≤ 0 use g ≥ 0. For m > 0 and ε ≤ η use z ≤ k. For ε = 1, η = 0 and m ≥ 2 use g ≥ (m−2)k+q₀ and 2z ≤ q₀. The last inequality follows from the one-paid-edge cuts at s. Only m = 1 with s inside and t outside remains, exactly (3).

For simultaneous pair rows apply linear programming duality to maximization of z in (1) with the stated counts. The feasible set is compact and nonempty. An upper-bound certificate is a linear combination of balances and nonnegative multiples of inequalities. At a hub combine two positive multipliers on distinct types, say rows ab and ac with fourth end l. Equal amounts of these rows, modulo the hub balance, give
```
w_a−w_l ≤ e_ab + e_ac + C_ab + C_ac.
```
By the cap sum the right side is at least e_ab+e_ac+S = min(b_a,k−b_l), by the excess identity at a. The boxes give both bounds w_a−w_l ≤ b_a and ≤ k−b_l. Replace the smaller multiplier's worth of the two rows by this box proof, never weakening the certificate. Repeat until each hub uses at most one type. The certificate still bounds the optimum of the system with only these chosen types. That system contains the original one, so the two maxima agree. The preceding bounded-flow proof supplies a cut using only chosen types. This proves (3), including the deletion convention. ∎

### Attainment with actual orientations

For every 0 ≤ z ≤ M take feasible w, for example by scaling down a maximizer. In the first group fix the double ends. In the residual group forbid another double. This is possible on the end totals since the two residual s ends sum to q₀−2z between zero and k−z. Use a binary edge joining s,t, with count one at s and two at t, the bit at t equal to the s-end sum. The two equations give the prescribed counts after removing the new edge. The new bit distinguishes singles from empties and is recovered by the s sum.

Away from A give the first group caps min(S',C_i−m_i) and the residual group min(S'',C_i−m_i−t'_i) after realizing the first. They have the required sum by the [JU subtraction argument](junction_REPORT.md#spending-the-caps). JU real feasibility in both groups proves attainment. Thus (3) computes the actual maximum outside A. At the maximum every coupling of the two lane choices on singles with the given margins is possible, as the construction in §4 will show.

## 4. Joining the residual sides at equality (PROVED)

Use a minimizing cut and z = M, with all caps at hubs other than A imposed in (1). We first describe the construction without any recovery assumptions. Every inequality used for the cut bound on the double group is tight.

* Each paid end has w_l = b_l, and each unpaid end has w_l = z.
* At every divided hub d_Y = p_Y, so m_i = C_i for its divided type. Its first terms never use Yᶜ, and its residual terms must never use Y. The first caps enforce this on the first group since the remainder there is zero. In the residual group the deviation on Y is −p_{Yᶜ}. If Y is forbidden, the Yᶜ mass is therefore p_{Yᶜ}. These are exactly the desired two masses. The other caps there are automatic in the joined list since each is at least S−C_i.

Choose the first list as in §3. In the residual group a paid inside end is fixed to zero. An unpaid inside end can miss its selection, and a divided hub can use Yᶜ. By (4), with Y forbidden, these events together have total count 1−j per term. Thus a single has no such event and an empty has exactly one. Use one label for each possible event. The label masses are k−b_l at unpaid edges and p_{Yᶜ} at divided hubs. Their sum is k−q₀+z by (4) on the residual totals.

Here is a precise construction of two independent residual instances. On each side introduce a new ordinary node requiring **one** selection. Its incident bits are the event indicators and two single-lane indicators. Use selection of each s end on the inside and **nonselection** of each t end on the outside as the lane indicators. In each list the lane totals sum to q₀−2z. The event totals agree across sides and the sum of all these indicators is k−z on either side.

To implement these counts, cut the crossing wires and keep their local ends. At a paid crossing fix the two ends as above, retaining the incidence at each side by a new degree-one neighbour of the appropriate count. At an unpaid crossing the inside end is one minus the event bit and the outside end equals that bit. At a divided hub keep two ordinary half-nodes. The inside half needs 1 plus the event and the outside half 1 minus the event, since the event is Yᶜ. Equivalently give the inside half count two including a new end complementary to the event, and the outside half count one including a new end equal to the event.

On the inside all local event ends are complementary to the new node indicators, and the original s ends are those indicators. On the outside all local event ends are equal to the indicators, and the original t ends are their complements. Use the count-one node in place of s on the inside. On the outside use its **complement**, of count degree minus one, in place of t. These conventions give exactly one selected end on each new edge, including the two original lane edges at each side. If an original lane edge itself crosses the cut, one may first subdivide it by a count-one node on the same side as its boundary, moving the crossing to the other segment. This preserves totals, signs and (4).

The stated margins now meet all the side counts. Undivided hubs receive the usual residual caps. Each side can be realized separately. Join terms having the same empty label. For the singles, prescribe any nonnegative two-by-two table with the given lane margins. The two lane bits specify exactly the single state at A, since one t end is unselected. Join according to the prescribed table. The wires and divided hubs obey the original equations, and the cap check above is independent of these joins. This proves the claimed freedom at the maximum.

### Recovery on the two sides

Suppose the signed parent and group edge totals, group masses and signed state masses at the charged divisions are known. Then all new edge and lane totals are known integrally by the formulas above. If the single table is also recoverable, couple the two side lists using forests as follows. In each empty label match entries by exhausting the smaller remaining weight. For singles first match inside entries to table cells by inside lane, then attach outside entries by outside lane. Each matching has a forest as support since the first edge placed on any cycle exhausted an endpoint. Given the signed side coefficients and signed cell weights, leaf subtraction in these forests recovers all coefficients integrally and preserves zero. In particular no advance split on singles versus empties is needed inside a side. ∎

## 5. The three-exception state split (PROVED, KB)

Choose an exceptional hub A, a type i there and the state X with b(X) ≤ k as before. Let c be its cap. Compute two values by (3) on the outside network.

- M₀ uses only retained types for divisions, dropping the omitted rows at B,C.
- M₁ uses all types, with their actual caps.

Put z = min(c,M₀). Use the following conditions.

1. z ≤ M₁.
2. Either i is retained at A or z = M₀.
3. Either z ≤ max(β,γ), or z = M₀ and a minimizing cut for M₀ leaves **at most one undivided exceptional hub on each side**. A divided B or C in this cut has been charged at a retained type.

Then the orientation conclusion holds. In particular, if **any retained cap c at A is at most min(β,γ)**, all three conditions hold. Indeed (1) at mass z automatically respects both omitted bounds by m_i ≤ z. This last result requires no computation of the two minima to test the hypothesis. It includes arbitrarily many additional hubs with all tight rows supplied.

### Recovering the mass and the first split

Take the polytope of first totals at this fixed z with A forced double and the B,C omitted rows dropped. Some point respects both dropped bounds by condition 1 and §3. For z = M₀ fix a minimizing cut of the specified kind if the second alternative of condition 3 is needed. Its tight equations from §4 hold throughout this polytope. At a divided hub its other inequalities are redundant, including any omitted one, by (2). All crossing edge totals are fixed. Therefore the polytope is a product of the two side systems, with a prescribed pair sum at every division. There is a feasible choice respecting the omitted bounds in both factors.

When z ≤ max(β,γ) at most one omitted bound needs checking throughout the whole polytope. In the other alternative there is at most one per factor. In either situation use the following one-interval argument. If a vertex works, take it. Otherwise every vertex violates that interval and a point satisfies it. There must be opposite violations and hence adjacent opposite violations by connectivity. Apply [JZ §3](polygon_REPORT.md#3-crossing-one-interval-with-an-arbitrary-literal-proved) on that edge. The proof uses only the fixed mass, boxes, node counts and retained pair rows. Explicitly, with D = b(Y)−k ≥ 0 and omitted cap h at the varying hub, the edge goes from d_Y < −h to d_Y > D+h. At d_Y = 0 its simple cycle changes two ends oppositely. The two free masses there are at least h by the room on both sides, so m_g+S' ≤ S−h ≤ C_g for the other types g. Set the first cap of this omitted type to zero, forcing every first term to select one end in Y. This extra signed equation restores full rank. For an edge of one factor fix any vertex of the other to see the same cycle argument. Its local quantities do not depend on the other factor. Thus two such choices can be made simultaneously.

If z = M₀, equation (3) recovers the signed z. Indeed the paid mass is all in the double group, and each charged outside state Y is confined to that group with opposite state absent there. Thus on signed data z is the sum of the signed paid totals and the signed Y masses by (4). All charged types are retained and tight, supplying these masses by §1. If z < M₀, then z = c at a retained type, and all doubles are in the first group. The signed mass is the signed remainder at A since X has zero excess. At a tie one can designate X, or use the supplied opposite mass plus the signed difference of the two states. At a full cap S use absence of the two other designated states as usual.

Given signed z, all the chosen tight equations recover signed w and r integrally by [JU §3](junction_REPORT.md#why-there-is-no-division). Tight literal equations fix bits in one group. For a tight retained row the mass of its state is confined to the first group and the opposite state to the residual, so the pair sum follows from the tight signed parent remainder. Two different tight types reduce to one modulo tight literal equations. At an extra equation both retained types are slack. Splitting the nodes at the resulting pair sums leaves a forest by full rank. Its leaf equations use no division.

### The two lists and the cap at A

Use JV on the first group with the first caps of §3, including the indicated zero caps. A has fixed ends there. For z = 0 skip this group. Residual caps use the actual first table. When z < M₀ use the residual graph of §3 with the binary edge between the boundary nodes, and JV. The other two caps at A are automatic since the two remaining remainders sum to S_A−c. When z = M₀ use the construction of §4 and JV separately on each side. Each list problem in either branch has at most two omissions.

At equality choose the single table as follows. Among the two types at A other than i choose a retained one g. Give it remainder min(C_g,S_A−z) and the last type the balance. This is feasible because the two caps sum to at least S_A. The aggregate table on the four single states is given by their original excesses plus these remainders, since the empty and double masses have already been prescribed. Its margins are precisely the residual single-lane totals. In signed recovery either a retained cap is tight or the last designated state is absent. Thus the whole single table is recovered from the parent data and z.

Finally, any first-child demand for a tight remainder below its free mass comes from a retained parent type and forces parent equality and zero residual remainder by (2). Subtract the signed m_i. The first list then recovers its coefficients and all first remainders. For each undivided residual hub, a corresponding tight demand follows by subtracting both the signed m_i and the actual signed first remainder. The interfaces at divided hubs were recovered from tight retained rows. Thus the side lists and then the forests in §4 recover all coefficients integrally. All formulas preserve zero. This proves KB. ∎

### Scope for private choices

Apply [JV §4](crossing_REPORT.md#4-consequences-for-private-choices-networks-and-icp-proved) under the tagged JT hypotheses. At real targets omit the types with unavailable nonunit differences. KA or KB supplies a saturated simplex wherever the hypotheses hold. For integer targets use [JU-I](junction_REPORT.md#6-integer-targets-with-many-jt-hubs-proved) first. Rounding the one fractional cap per hub down preserves the cap sum, and a fractional cap with both other caps full can be set to zero. At q = 3 apply the tests with **rounded** caps. Tight positive demands are then integral, and unchanged tight rows still give zero at zero image. Tagged WUC and the forest attachments give affine ICP at that target. The transfer to common bases requires the lift and projection hypotheses in JU.

A state test can fail when M₁ < min(c,M₀). In this case an omitted outside row reduces the attainable split mass. Another issue is z > max(β,γ) without a separating cut, leaving two coupled intervals. The proof gives no general way to choose the anchor, state or literal avoiding both issues.

## 6. Verification and limits (EXACT with PROVED constructions)

### A two-hub cut inside the connector

Use three [JT gates](lanes_REPORT.md#4-a-six-state-certificate-and-a-fractional-maximum) at A,B,C. There are four ordinary nodes u₁,u₂,v₁,v₂. In the following order the binary arcs are
```
A→u₁  A→u₂  u₁→B  u₂→B  B→v₁  B→v₂  u₁→C  u₂→C  C→v₁  C→v₂  v₁→A  v₂→A.
```
An active arc selects its tail. Prescribe net outflows 1,0,−1,0 at the ordinary nodes, giving selected counts 2,1,1,2. The hubs conserve flow. For bits a,b,c,d,e,g,h,i,j,l,m,n of the twelve arcs use these local terminal bits in gate order
```
A  (1−a, m, n, 1−b),      B  (c, 1−e, 1−g, d),      C  (h, 1−j, 1−l, i).
```
At A the local encoding complements all physical hub ends, which preserves opposite types and their remainders. The six local terminal masks in tag order are 10,5,9,6,3,12. Types 0,1,2 are the consecutive opposite pairs, with only type 2 needing omission.

Use fifteen coordinates per gate as in [JY §2](residual_REPORT.md#2-a-simple-network-with-three-exceptional-hubs-exact-construction), namely the nine diagonal bits, four gate-active bits and the two incoming complements. The terminal bits p are given by the outgoing active bits in positions 0,2 and the incoming complements in positions 1,3. The left partner takes the first seed with parallel copies for the two outgoing active bits and two rank-one pairs for the incoming bits and their complements at each hub. The right partner takes the second seed with parallel copies for the incoming active bits at each hub. Its remaining four uniform blocks take the three corresponding p bits across hubs with counts 2,1,2,1 in gate order. These sums express exactly the prescribed net outflows, in node order u₁,v₁,v₂,u₂. Thus the common bases are precisely the compatible local choices. Both ranks are 18 on 45 elements. The [seed reruns](../code/routing/README.md) check SBO and the non-gammoid minors. Parallel copies lift strong orderings by matching representatives, uniform blocks pair differences arbitrarily and direct sums take unions. Each partner retains its seed as a minor. The displayed matroids have direct sums.

At mass 32 the [exact data](../code/portsplit/example.txt) give arc totals
```
16 16 24 8 26 6 24 8 22 10 16 16.
```

| Hub | Diagonal totals | Terminal totals | Caps |
|---|---|---|---|
| A | (4,12,15,5,32,27,1,0,0) | (16,16,16,16) | 16, 12, 9/2 |
| B | (7,1,5,8,32,24,1,0,0) | (24,6,26,8) | 6, 1, 11/2 |
| C | (5,3,9,6,32,26,1,0,0) | (24,10,22,8) | 8, 3, 11/2 |

The [checker](../code/portsplit/example.py) evaluates every one of the 97 tagged facets on these margins. For private coefficients a, tag coefficients b and opposite sums T, an inward row with a unique lower sum T_i gives the bound
```
(a·x + Σ b_X e_X + S max T)/(max T−T_i).
```
The three fractional caps count toward q, and all are smaller than the smallest free mass six. The log gives eleven distinct common bases as decimal masks in A,B,C order starting at the least significant bit, with their multiplicities. Direct membership, summation and gcd elimination on the homogenized support certify an independent saturated representation.

Choose A's two physical outgoing ends, type 1, as X. They have total 32. In a term let j_H be the throughput at hub H. The ordinary balances give
```
j_A = j_B+j_C−1.
```
Thus every double at A uses a double at B or C. This is (4) with s and both u nodes inside and B,C divided, their input halves inside. The two outside states are doubles, of zero excess and caps one and three. No crossing edge is needed. The cut gives M₀ ≤ 4 even with both omitted rows dropped. The witness has four doubles at A, so M₁ = M₀ = 4, below the chosen local cap twelve. The same holds after rounding. The first totals are (4,4,4,1,4,1,4,3,4,3,4,4). The twelve arc variables have active rank eleven from balances and literal bounds, twelve with the charged rows. Both empty labels occur, of masses one and three. This example tests a state split on a graph with no adjacent hubs. Other successful splits have not been excluded.

### What changes when a charged row is omitted

As a **separate abstract orientation test**, keep the rounded caps but move the omission at B to type 1. This change is not asserted to describe the gate's unavailable row. Now M₁ = 4 as before, but M₀ = 9. Indeed dropping that row allows the B double mass to reach six by the free mass bound. For attainment replace five copies of the pair
```
010101101001, 101010101010
```
by five copies of
```
000000101000, 111111101011.
```
Arc totals agree. The new type-1 remainders are 9,6,3 and the other caps are respected. This also reaches the upper bound six plus three. Hence even choosing a retained state at A need not give condition 1 in KB. This is a failure of that particular choice only.

### Finite checks

- [cuts.py](../code/portsplit/cuts.py) independently enumerates cuts and all flow multisets on the displayed connector through degree five and on a second connector with a bypass and a reverse arc through degree six. For each realized margin vector with q₀ ≤ k it uses all integer cap triples summing to twice the free mass at each internal hub. It verifies the whole double interval and every possible integer single table at its upper endpoint. Of 16,997 cases, 926 require a hub charge in every minimum cut. [Counts](../code/portsplit/cuts.txt).
- [literals.py](../code/portsplit/literals.py) tests the two comparisons on three hubs each joined to all four ordinary nodes, with extra ordinary edges 01 and 23 and count two throughout. At mass six it takes split mass two on the first wire, all margins with both totals at least two, all strict positive omissions and integer cap choices at A, and each choice of omitted type at B,C. The 26,730 comparison tests include 7,506 with both remaining pairs imbalanced. It also checks the local path replacement through mass ten. [Counts](../code/portsplit/literals.txt).

The finite checks supplement the hand proofs. They do not test all possible orientations of arbitrary graphs or the general SBO conjecture.
