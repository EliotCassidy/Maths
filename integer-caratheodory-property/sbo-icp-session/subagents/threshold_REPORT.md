# Three unavailable cap equations in arbitrary orientation networks

## Summary

- **PROVED, KD (§§1–6).** The JU orientation conclusion holds for three omitted types at distinct hubs with arbitrary wiring and caps satisfying the local sum condition. There is no retained-cap restriction. For three strict omissions one may choose **any** literal of minimum mass at a smallest exceptional hub, allowing the new child constructions below.
- **PROVED, KD-I (§7).** Under the original tagged JT hypotheses this gives affine ICP at **every q = 3 target** of JU-I, including arbitrary further hubs with integral caps. More generally the dependence bound becomes max(0,q−3). At real targets three hubs requiring nonunit differences are allowed for signed lattice recovery and hence for a saturated simplex.
- **EXACT (§8).** A degree-42 target on a 53-element rank-22 SBO pair tests the positive threshold. A separate certificate repairs the fixed split in JY §7. Integer tests include 16,933 local threshold crossings. [Scripts, commands and full outputs](../code/threshold/README.md).
- **OPEN.** This does not establish the local representations for arbitrary SBO pairs. Unrestricted q ≥ 4, unrestricted two-return networks and the general SBO question remain open.

These are internal proof drafts. The proof of KD uses no finite classification. Its main step is to solve one child first with the omitted remainder set to zero there. A cut **in that child** measures how much of a competing retained type is attainable. If the cut is too cheap, move along the parent edge until the demand meets the cut. At first contact the cut has slope zero and the demand has slope minus one, supplying the missing integer equation.

## 1. Statement and conventions (PROVED background)

Use the [JU model](junction_REPORT.md#2-the-orientation-problem-and-its-split-proved). Each edge selects one of its ends. Ordinary nodes prescribe a count, and four-end hubs select two. At positive real mass k the end totals b satisfy these balances and boxes. For a state X (a pair of ends at a hub), let i denote the type consisting of X and its complement. The six masses λ have the form
```
D_X = b(X)−k,      e_X = max(0,D_X),      λ_X = e_X+t_i,
Σ t_i = S,         S = min_l min(b_l,k−b_l).
```
Use arbitrary caps 0 ≤ t_i ≤ C_i ≤ S with Σ C_i ≥ 2S. Equivalently the deficits δ_i = S−C_i sum to at most S. Any two caps sum to at least S.

**Theorem KD.** Omit at most one type at each of at most three hubs. There exists a positive weighted list of orientations realizing b and respecting the caps, with the following property for **arbitrary signed coefficients on the list**. Supply the signed mass, edge totals and signed remainders for retained caps tight strictly below S. Integral supplies force integral coefficients. Zero supplies force zero coefficients.

For signed data use the linear branches of the excesses at the given positive totals. At a tie designate one opposite state to have zero excess, so its mass is the remainder. The other state's mass differs by the signed pair deviation. This permits either designation even for signed recovery. Compute signed S by subtracting incident excesses from one end total. A zero remainder means its designated state is absent. At t_i = S the other two designated states are absent, so the signed remainder is the signed S. Thus only strict omissions matter. With at most two use [JV](crossing_REPORT.md). Denote the three remaining hubs by A,B,C and their omitted caps by α,β,γ. Pick A of smallest S.

### Splitting and spending caps

Split on any literal of mass z = S_A at A, taking the terms satisfying it as one group. For group end totals w impose the edge and node equations at mass z, the literal fixed true and
```
max(0,b_l−k+z) ≤ w_l ≤ min(z,b_l),     w(X)−z ≤ e_X+C_i             (retained types only).
```
Call this polytope P. Write G,H for the groups **in either order**, superscripting their quantities. Set
```
m_i = e_X^G+e_X^H−e_X = dist(w(X)−z,[min(0,D_X),max(0,D_X)]).
S = S_G+S_H+Σ m_i,             t_i = m_i+t_i^G+t_i^H.               (1)
```
These are the [JU identities](junction_REPORT.md#splitting-one-edge). The two retained rows of a type impose m_i ≤ C_i. We will satisfy the omitted bounds as well. A has a fixed bit and free mass zero in both groups.

Construct G first, using caps min(S_G,C_i−m_i), then H with min(S_H,C_i−m_i−t_i^G). The [JU subtraction lemma](junction_REPORT.md#spending-the-caps) gives the cap sums in both groups, needing only feasibility of the actual first table for the second step. In particular this still works when we impose additional restrictions at B in G. A demand for a tight retained remainder strictly below S_G forces parent tightness and zero H remainder. Recover it by subtracting the signed m_i. After recovering G, subtract also its actual signed remainder for any corresponding demand in H. A demand at a cap changed to zero needs no supply.

### Recovering a split on an edge

The signed z is known from the original literal. Tight boxes fix bits in one group. A tight retained pair row fixes the signed pair total because
```
w(X)−z = λ_X^first−λ_{Xᶜ}^first ≤ λ_X ≤ e_X+C_i
```
has equality throughout. The opposite state is absent in the literal group and X absent in its complement. Two distinct tight types at one hub reduce to one modulo balances and tight boxes by [JU §3](junction_REPORT.md#why-there-is-no-division). Split each constrained node along its tight pair and delete fixed edges. At a vertex there is a forest, and leaf subtraction recovers all signed totals integrally. On an edge the kernel is a single simple cycle with entries 0, ±1. Fixing one cycle entry leaves a forest. Thus all signed totals are integral linear expressions in the supplies and **one unknown scalar**, with coefficients of that scalar given by the unit cycle direction. The chosen parameter may be any pair deviation changing at speed one. A signed linear equation valid on the final support with coefficient ±1 in this parameter suffices. The construction of the support uses positive totals only. The signed equations can be solved afterwards.

## 2. Selecting the interval to follow (PROVED)

We use [JZ-R §5](polygon_REPORT.md#5-what-can-still-go-wrong-proved-reduction-jz-r). To recall the reduction, the simultaneous comparison of JZ §2 gives a face of P safe at A, where each remaining unsafe omitted pair can simultaneously have zero loss. Safety means its bound holds on the whole face. A vertex satisfying all bounds works by §1 and JV. With only one unsafe hub use the one-interval argument of JZ §3. Otherwise intersect the face with the two ideal intervals (the intervals of zero loss in (1)) and take a vertex. Its minimal face has dimension at most two and maps injectively to the two deviations. If it contains their joint zero, JZ §4 works since z ≤ min(S_B,S_C). Otherwise move from the ideal point towards the joint zero to reach the boundary in the ideal rectangle, or use the edge already obtained in dimension one.

Thus it remains to solve an edge safe at A with both B,C unsafe, meeting both ideal intervals simultaneously, and neither endpoint satisfying both enlarged intervals. Both coordinates vary. Neither hub has a tight retained row on the relative interior, since m_g = C_g would force every other loss there to be at most S−C_g throughout the edge. The cycle therefore visits each unsplit hub once. At each it changes one end in each part of the omitted pair, with opposite signs. The two pair deviations have equal absolute speed one.

Call the ideal intervals in a common unit parameter I_B,I_C. They meet. Enlarge them on both sides by β,γ respectively. Their enlarged intersection is **strictly inside** the parameter range of the edge, by the endpoint failures and the ideal point. If one enlarged interval is contained in the other, take the point of zero first-group deviation for the contained one. It has room at least its cap in both directions. The moving ends and their partners give first free mass at least that cap. At this hub residual free mass is at least first free mass since every original end total is between z and k−z. Thus (1) leaves both retained first caps full. Set the first omitted remainder to zero. Both states of that type are absent there, giving the signed pair equation. This is the pin of [JZ §4](polygon_REPORT.md#4-two-simultaneous-zero-coordinates-proved).

Otherwise name B,C so β ≤ γ and orient the parameter so **B has the strictly smaller enlarged right endpoint**. This is possible since neither enlarged interval contains the other. Put the origin at the right endpoint of I_B. Then
```
[−β,β] lies strictly inside the edge,       m_B(x) = x  for 0 ≤ x ≤ β,
γ−m_C(x) > β−x  for 0 < x ≤ β.                                  (2)
```
Here m_B,m_C mean the omitted losses. Indeed I_C starts at or before zero since it meets I_B. Its right endpoint plus γ is strictly above β. These facts give (2) whether x is inside I_C or to its right. At x = 0 choose for G the group whose omitted pair at B is balanced. Such a group exists because this is an endpoint of I_B. H is the other group. Keep this order throughout. The parameter x is the signed deviation of a suitable state in G at B.

We now solve somewhere on [0,β]. It is important that **G may be the larger group**.

## 3. Two demands and two maxima in G (PROVED)

At B call the omitted type o and the two retained types g,h. Use S_G,S_H without a hub index for B. Aim for t_o^G = 0. For the other two types we would need
```
t_g^G + t_h^G = S_G,        t_i^G ≤ C_i−m_i     (i = g,h).
```
Write the lower demand on g and the analogous demand on h as
```
L_g = S_G+m_h−C_h = δ_h−x−S_H−m_g ≤ β−x,                         (3)
L_h = S_G+m_g−C_g.
```
The second equality in (3) uses (1),(2), and δ_h ≤ β follows from the cap sum. Allow negative demands.

Let M_g be the maximum possible t_g^G when ignoring all caps at B, keeping all the other G caps min(S_G(node),C_i−m_i) from §1, including the omitted cap at C. Turn A into an ordinary node, legitimate since a bit is fixed. Define M_h similarly.

We use two properties of [KB §§3–4](portsplit_REPORT.md#3-a-cut-formula-with-caps-inside-the-connector-proved).

1. For the state X of g with smaller G total, open B into X and its complement. M_g is the minimum over the KB cuts. The cost of a cut is
   ```
   Σ_paid b_l^G + Σ_divided (C_i+e_Y−e_Y^H).                      (4)
   ```
   Indeed a division with outside pair Y has price e_Y^G+C_i−m_i. We can leave caps unclamped in this formula. For a cap above the G free mass delete the division, since this row is redundant by (1) applied to a further split of G. KB with deleted rows gives a minimizing cut using none of those divisions. Reinstating them with the higher prices cannot lower the maximum since all cuts still give upper bounds. At a tie either choice of X gives the same maximum, as the two opposite masses agree. Thus M_g is continuous piecewise linear, using finitely many cuts on each side of a tie.
2. At this maximum one may prescribe any remaining table at B compatible with its margins and the fixed g masses. In particular one may take t_o^G = 0 and t_h^G = S_G−M_g. To recall why, at equality the paid ends and charged states are used up in the double group X. In the rest every empty term carries exactly one missing unpaid selection or opposite divided state. The two sides can be realized separately and coupled within those labels. Single terms can be coupled with any two-by-two table of the prescribed lane margins. The remaining four state weights above form exactly such a table by the end identities. This argument also allows a zero maximum.

The same assertions hold with g,h exchanged. At this stage the assertions concern existence, with no promise of recovery of a cut price.

## 4. If both demands fit at zero (PROVED)

Suppose M_g ≥ L_g and M_h ≥ L_h at zero. Then we can meet both caps in G with t_o^G = 0. In fact the two choices of §3 with that remainder zero give the whole interval [S_G−M_h,M_g] for t_g^G by mixing. The left endpoint cannot exceed the right by maximality. This interval meets [L_g,C_g−m_g] by the two inequalities and C_g+C_h ≥ S ≥ S_G+m_g+m_h.

We need a recoverable list. At zero the two parts of o each have sum equal to the G mass, and t_o^G = 0 means every term selects one end from each part. This gives the signed equation x = 0. Split B into two ordinary nodes of count one. Choose a bit f at one node and l at the other. The four joint masses are determined by the two margins and the mass y of f = l = 1. The two retained caps impose an interval on y, each bound having coefficient ±1. The feasibility just proved includes the other G caps.

Here is a direct proof of recovery with that interval. The moving ends have room on both sides at zero, so f can be chosen varying. Split G on f. Now y is the first total at l. Impose its two bounds as box rows in the split, and drop only the omitted rows at C. A point satisfying the dropped bounds exists by grouping the feasible list. Use a vertex if possible. Otherwise all vertices violate the C interval, with both signs present, so an edge joins opposite violations by connectivity. Use [JZ §3](polygon_REPORT.md#3-crossing-one-interval-with-an-arbitrary-literal-proved). The additional bounds just fix an edge variable when tight. Thus the same cycle and room proof applies, giving a C equation on that edge. A tight overlap bound gives the corresponding signed y from the tight retained remainder in G, or from the margins if the bound is a nonnegativity row. Indeed the four cells are y, the two margins minus y and the remaining mass. All their formulas are integral. The ordinary split recovery and JV in its children now give the required list. No choice made inside a cell changes the table at B.

Use (1) to pass tight supplies to G. After recovering G construct and recover H as in §1 with JV. Thus this case works even when setting the omitted remainder to zero would fail the local cap sum test used in JY.

## 5. First contact away from zero (PROVED)

Otherwise choose the **first** x in [0,β] where both M_g ≥ L_g and M_h ≥ L_h. This exists by continuity since both demands are nonpositive at β. Denote it by a > 0. On a sufficiently short interval immediately to the left of a, one inequality fails throughout, say M_g < L_g. All functions are piecewise linear with finitely many pieces. Fix a minimizing cut, a smaller state X of g and all choices of branches there, continuing them to a by continuity. In particular
```
M_g(a) = L_g(a),                0 ≤ M_g(x) < L_g(x) ≤ β−x          (5)
```
where the inequalities after the comma refer to the open interval on the left. In particular S_G > 0 on that interval since m_h ≤ C_h.

### The cut price has slope zero

The cut cannot charge the omitted type at C. Even the cap without its G excess costs γ−m_C > β−x by (2), and all summands are nonnegative. Every paid end has an affine nonnegative price on the **whole relaxed edge**. Every remaining division has nonnegative concave price there, since (4) subtracts the positive part of an affine function, and m_i ≤ C_i for retained types on the whole edge. This statement concerns the individual price expressions even outside the range where this particular cut is minimizing. Their slopes are integers since the parameter follows a unit cycle.

At x in the left interval there is room strictly greater than β−x on both sides of the relaxed edge by (2). A nonnegative concave price below β−x cannot have slope of magnitude at least one on a linear piece there. Its supporting line would become negative in one of those directions. Each price is at most M_g(x), so every slope is zero. This also explains the use of unclamped prices.

### The demand has slope minus one on the final piece

On this same interval (3) gives S_H < β−x. Both moving terminals in H and their complements have totals greater than β−x by the edge room. Thus S_H comes from a constant literal. Among the two retained types at B, one pairs the moving ends together and has constant loss. If this is g, (3) gives slope −1 directly. If it is h, use L_g = S_G+m_h−C_h. The minimum S_G of literals with slopes 0, ±1 has slope in that set on each piece. Since L_g approaches the constant price from strictly above, its slope on the last piece must again be −1.

### Signed equation at contact

Construct G at a by maximizing g with the chosen cut, and prescribe
```
t_g^G = M_g,          t_o^G = 0,          t_h^G = S_G−M_g = C_h−m_h.
```
The g cap holds because C_g+C_h ≥ S. Construct H with the usual remaining caps. In particular t_h^H = 0. We justify below the recoverable realization of the maximizing list. First see why its signed equation determines x without division.

At the chosen maximum, the equality of the cut cost and the mass of X holds term by term in the sense of [KB §5](portsplit_REPORT.md#5-the-three-exception-state-split-proved-kb). All paid selections and all charged G states lie in the X group and the opposite charged states are absent there. This follows by equality in the cut bound on that group, including equality in each bound by a total G state mass. In fact the signed count identity is obtained by summing inside end counts on the X group. Internal edges contribute one each, unpaid ends are selected throughout, and the deviation of a charged outside pair counts exactly its state in that group. Every charged type therefore has t_i^G = C_i−m_i, forcing parent tightness and zero H remainder. All are retained. Write hats for the signed expressions on the resulting list. We have
```
Ŝ_G + m̂_h − Ĉ_h
   = t̂_g^G
   = Σ_paid b̂_l^G + Σ_divided (Ĉ_i + ê_Y − ê_Y^H).                  (6)
```
Here Ĉ denotes the signed tight **parent remainder**, never a numerical cap inserted into a signed calculation. The first equality uses absence of the designated o state in G and of the designated h state in H. The second uses the cut count on the X group with the above absences and (1). Even if the maximum is zero the same absences and equations hold.

All expressions use linear branches from the left piece, including the designation of X. These are valid at ties at contact since either designation is permitted and the table specifies the corresponding zero states. The coefficients of the single unknown in §1 are exactly the slopes just computed. Indeed the signed outer system has the same homogeneous kernel as the edge, and the parent supplies are fixed. The left side of (6) has coefficient −1 and the right side zero. Consequently (6) fixes the parameter integrally, and gives zero on zero data. Forest recovery determines the two groups' signed end totals. This argument uses the one-sided slopes of the chosen expressions, with no differentiation of a signed maximum or minimum.

## 6. Recovery within the maximizing group (PROVED)

For clarity we detail the nested use of KB at a. Only C can have an omission away from B in G. The construction of §5 does **not** apply the orientation theorem to a new cap triple at B whose sum might be too small.

Open B at X. Set the mass of its double group to M_g(a). With B forced double in that group, impose the G split equations, boxes and other retained pair rows. Drop the omitted type at C. The system has a point satisfying those omitted bounds as well, by attainment at the maximum with all caps. The cut fixed in §5 uses no dropped row, so equality in its bound holds throughout the relaxed system. Take a vertex respecting C if possible. Otherwise use the one-interval edge construction of JZ §3 as in §4 above. Its proof requires just a fixed mass, boxes, node counts and retained pair inequalities. Skip the double list if the mass is zero.

Realize the double group and the two residual sides by [KB §4](portsplit_REPORT.md#4-joining-the-residual-sides-at-equality-proved), applying JV to the smaller lists with at most one omission. In detail the divided nodes have the specified tight state on the double side and the opposite state as their residual event. If C is divided it is at a retained type and the remaining caps there follow from the cap sum. For undivided nodes use subtraction of actual double tables. Empty terms match by event, single terms by the prescribed single table of §5. This is feasible because the four single cells are exactly the remaining states with margins fixed by the double and empty masses. The construction of both G and then H only needs the original positive data.

For recovery, (6) first determines the outer parameter as proved above. It now also gives the signed double mass. The chosen tight equations of the double split and the possible extra C equation determine its signed end totals by the forest argument. At a charged division the state totals come from its retained tight G remainder. Paid and unpaid edge totals are already known. The whole table at B in G is recovered from the signed double mass, signed G margins and t̂_o^G = 0. Thus the event labels and single cells required by KB are supplied. JV recovers each smaller list, using subtraction for any tight retained demands. Coupling within each label and attaching the single lanes to the cells by exhausting one entry at each match gives forests. Leaf subtraction recovers the joined coefficients integrally and preserves zero. Finally the H caps are determined using the actual G remainders. JV applies to H with at most two omissions, and (1) passes the signed demands as in §1. This completes KD. ∎

## 7. Tagged blocks and integer targets (PROVED)

**Real targets.** Use the [JT local hypotheses in JV §4](crossing_REPORT.md#4-consequences-for-private-choices-networks-and-icp-proved). Private choices tagged by the six states have a weak unimodular cover (WUC), opposite replacement preserves the private sum, and the complete homogeneous integer rows have constant opposite sums or a unique smaller one. Apart from one possible type per hub the positive differences are one. At any target where at most three hubs need an unavailable signed remainder, KD gives a saturated simplex. In particular WUC holds throughout if at most three hubs need the nonunit allowance.

Indeed the deficit inequality follows by pairing opposite masses, each piece offering its original and a replacement type as in JU §1. Unit differences give the retained signed remainders at equality. KD recovers the orientation list and hence every tag total. Attach the tagged simplices by the usual matching forests within each state. Tagged saturation and leaf subtraction give integral recovery and zero recovery on the assembled support.

**KD-I.** At integral targets with the JT test at every hub, let q count hubs with a fractional cap and another cap strictly below S. There is an integer representation with homogenized support nullity at most max(0,q−3). Thus affine ICP holds for q ≤ 3 without restrictions on wiring, size, other integral caps or their number.

Follow [JU-I](junction_REPORT.md#6-integer-targets-with-many-jt-hubs-proved). There is at most one fractional cap at a hub. Round it down, preserving the cap sum since the other two and 2S are integral. If the others are full set that cap to zero instead. Omit the rounded types at up to three counted hubs. All required positive supplies to KD are integers, including any remaining tight rounded caps. The tagged lists and couplings therefore give integer coefficients. On a dependence, every unchanged tight remainder below S is zero by its original tight row, even if its positive difference is nonunit. Zero caps have absent designated states. The dependence thus injects into the at most max(0,q−3) remaining tight rounded remainders, by KD and the attachment recovery. This proves the bound.

For common bases the [JU transfer conditions](junction_REPORT.md#transfer-corollary) are still required, including the integral lifted target for KD-I, the JS local hypotheses for removed blocks and the matching fibre projection argument. Nothing here supplies such a model for an arbitrary SBO pair. Neither an arbitrary matroid intersection nor an IDP hypothesis alone supplies the tagged assumptions. In particular the two negative controls for the tagged covers remain failures.

## 8. Exact checks and limits (EXACT with PROVED constructions)

### A positive threshold with genuine fractional caps

Use three [JT gates](lanes_REPORT.md) in the order A,B,C. Write p for the four gate terminals, with zero-based indices. Include four further bits T,U,R,S₀ and their complements. Impose these counts on the terminals and wire ends:
```
A₁+B₂+C₂+T+U = 2,
B₁+B₃+(1−R)+S₀ = 2,
C₁+C₃ = 1,
A₀+A₂+A₃+B₀+C₀+(1−T)+(1−U)+R+(1−S₀) = 5.
```
Here terminal letters denote entries of p, the selected bits at the ordinary nodes, opposite to those at the physical hubs. Complementing the four ends preserves remainders. The two equivalent conventions give the same recovered signed data.

Use the 15 coordinates per gate of [JY §2](residual_REPORT.md#2-a-simple-network-with-three-exceptional-hubs-exact-construction), namely nine diagonal bits, four gate bits y equal to p XOR mask 10, and p₁,p₃. On the left take the first seed with copies y₀,y₂ parallel to elements 0,2, and the two rank-one pairs (y₁,p₁),(y₃,p₃) per gate. Take four more rank-one pairs for the extra wires. On the right take the second seed at each gate with parallel copies y₁,y₃ of 1,3, together with the four uniform blocks above on the remaining coordinates. These direct sums have rank 22 on 53 elements. Both seeds are checked SBO with non-gammoid minors in the [JR rerun](../code/routing/README.md). Parallel copies lift strong orderings by matching representatives, uniform blocks pair differences arbitrarily, and direct sums take unions. Each seed remains a minor. The example uses direct sums and is not claimed to be split-rigid.

At mass 42 the wire totals in order are 18,18,1,1. Types in order are 02,03,01 and their complements. The last is omitted.

| Hub | Diagonal totals | p totals | Caps |
|---|---|---|---|
| A | (7,11,17,8,42,34,1,0,0) | (24,12,24,24) | 12, 11, 3/2 |
| B,C each | (2,16,23,3,42,39,1,0,0) | (24,24,18,18) | 18, 16, 5/2 |

[example.py](../code/threshold/example.py) computes the caps from all 97 facets on the 198 tagged choices by substitution as in KC. Thus q = 3 and KC's retained-cap comparison fails. Use rounded caps. Split on A₁ with literal group H of mass 12. On the following edge take all four wire totals in H zero and use
```
A     (0,12,0,12)
B     (6+x,12,6−x,0)
C     (6−x,12,6+x,0).
```
Indeed the displayed boxes at bounds and the node counts leave exactly this one parameter. Boxes give [−6,6] and retained rows allow this whole range. The omitted losses at B,C are respectively the distances from x to [−6,0] and [0,6]. The enlarged intersection is [−2,2]. Neither first zero lies there. At zero the residual G is balanced at B,C, but at each the type 03 loss six plus G free mass twelve exceeds sixteen.

At B take g = 02, h = 03. For 0 ≤ x ≤ 2 the free mass in G is twelve and m_h = 6−x. Hence L_g = 2−x. State 13 has zero G excess. It needs R = 1 by the second count, so M_g ≤ 1. For this cut put the physical B ends 02 and everything except the physical B ends 13 and the second ordinary node inside. The two crossings have inside bits R and 1−S₀, with R paid. Equivalently the physical count on 02 is 1+R−S₀. The certificate at x = 1 has t_g^G = 1, t_h^G = 11 and t_o^G = 0 at B. Hence this is exactly the first contact. The other demand fits by the certificate. Equation (6) here comes from the tight 03 cap and the one paid wire. The [full log](../code/threshold/example.txt) gives the two groups, target, sixteen distinct base masks and multiplicities. Bits start with gate A at the least significant end. Direct membership and summation, and integer gcd elimination on the homogenized support, check the certificate independently of the threshold proof. The twelve distinct orientations also pass the lattice check using the two tight retained 03 rows.

### Contact at zero and the local slopes

[balanced.py](../code/threshold/balanced.py) uses the **same** mass-12 literal of [JY §7](residual_REPORT.md#7-a-limitation-even-with-both-groups-proved-for-abstract-caps). In the residual group each of the two remaining hubs has margins (12,18,12,18). The old test would require 6+12 ≤ 17. Taking remainders (11,1,0) instead permits the pair equations. The [eight-term certificate](../code/threshold/balanced.txt) checks all margins and saturation with just the two tight retained 02 rows. This is an abstract orientation example.

[slopes.py](../code/threshold/slopes.py) enumerates local integer data for G,H masses 3 through 9 with the origin balanced in G, the omitted pair 01, and the two moving terminals 0,2. It requires strictly more than β of room in the boxes at zero. It tries both competing demands and all positive integer deficits through β. Among 15,454 cases with positive demand somewhere, 195 of 17,128 steps starting positive were flat. Every one of 16,933 first contacts with a lower nonnegative constant integer price dropped by one on the last step. [Counts](../code/threshold/slopes.txt). These finite checks supplement the proof, which uses only the last linear piece.

### Remaining question

For four omissions one literal can leave three independent interval constraints. The reduction to an edge with a common ideal point used in §2 only handles two, and the nested overlap construction in §4 only needs to cross one. The argument does not resolve that next case or the general SBO conjecture.
