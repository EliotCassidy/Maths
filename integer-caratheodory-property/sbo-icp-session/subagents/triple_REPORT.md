# Four omissions and three simultaneous intervals

## Summary

- **PROVED, KE (§§1–3).** The moving cut of KD extends to an edge with three simultaneous interval constraints. Under the room and cap bounds of §2 a positive first contact works even with both other rows unavailable. At contact zero we give separate tests for the overlap problem in the balanced child.
- **PROVED, KE-L (§4).** In arbitrary wiring with four strict omissions choose A of smallest free mass. Name the others B,C,D with omitted caps β ≤ γ and η at D. The orientation conclusion holds if η ≥ S_A + S_B. No comparison of the other three caps with the free masses is needed.
- **PROVED, KE-Z (§5).** If the unsafe coordinates can vanish together, three simultaneous equations work at integral data when the retained caps at the three remaining hubs are at least S_A−1. KE-W extends this bound to unbalanced pairs satisfying a sum test even when the joint zero is impossible. For real data we also prove a test requiring the stronger bound S_A at just one of the three hubs.
- **EXACT (§6).** At a degree-20 target on a 60-element SBO pair all three extra equations are necessary for the specified first-group test. A degree-42 target on a 70-element SBO pair has a positive cut threshold with three unsafe intervals. At degree 50 a third example passes KE-W although the three first deviations sum to twelve. All three have q = 4. A separate **PROVED obstruction with EXACT data** excludes every feasible edge and every JY solution at one fixed split in the abstract model. Sweeps cover 85,617 four-omission instances. [Scripts and certificates](../code/triple/README.md).
- **OPEN.** We have not proved unrestricted q = 4, unrestricted two-return networks or the general SBO conjecture. The results are internal drafts.

## 1. Orientation data and the three intervals (PROVED background)

Use [KD §1](threshold_REPORT.md#1-statement-and-conventions-proved-background). Each edge selects one end. Ordinary nodes prescribe counts and four-terminal hubs select two ends. Give positive real mass k and compatible end totals b in the boxes. At a hub put
```
D_X = b(X)−k,     e_X = max(0,D_X),     λ_X = e_X+t_i,
Σ t_i = S,        S = min_l min(b_l,k−b_l).
```
Here X is a pair of ends, i is its type (X and its opposite), and λ_X is its state mass. Require 0 ≤ t_i ≤ C_i ≤ S and Σ C_i ≥ 2S. Omit at most one type at each of four hubs. The **orientation conclusion** is existence of a positive list respecting the data on which integral signed mass, end totals and signed remainders for retained caps tight below S imply integral coefficients. Zero supplies must force zero coefficients. As usual the excess branches are fixed at the positive data, with one designated zero-excess state per type at a tie. A cap at zero or S needs no supply by absence of designated states at equality. With at most three remaining omissions use KD.

Split at a varying literal at A of mass z, writing w for the totals of the terms satisfying it. In the relaxed polytope P impose the literal, balances at mass z and
```
max(0,b_l−k+z) ≤ w_l ≤ min(z,b_l),     w(X)−z ≤ e_X+C_i  for retained types.
```
Write G,H for the two groups in either order. The loss of type i is
```
m_i = e_X^G+e_X^H−e_X = dist(w(X)−z,[min(0,D_X),max(0,D_X)]),
S = S_G+S_H+Σ m_i,             t_i = m_i+t_i^G+t_i^H.               (1)
```
The interval of zero loss is called ideal. Enlarge it by the cap on both sides for feasibility. A hub is safe on a face when its omitted bound holds throughout. By [JZ §2](polygon_REPORT.md#2-a-simultaneous-comparison-lemma-proved) there is a face safe at A containing a point simultaneously ideal at every unsafe hub. A has a fixed bit in both groups. Once the split and signed equations have been obtained, both child problems with the usual caps have at most three omissions, so KD applies. The first caps are min(S_G,C_i−m_i), the second min(S_H,C_i−m_i−t_i^G), using the actual first table. [JU subtraction](junction_REPORT.md#spending-the-caps) gives the cap sums. A retained tight demand below the child free mass forces parent tightness and is answered by subtraction in this order.

For orientation, take a vertex of the section of this face by the ideal intervals of the unsafe hubs. Its minimal face maps injectively to those coordinates since a kernel direction would perturb the section vertex both ways. So dimension at most three suffices. If the dimension equals the number of unsafe coordinates and their joint zero is missing, moving towards zero in their image reaches a smaller face still meeting the ideal intervals. In dimension two with three coordinates the image can be a plane missing zero. This argument alone gives no reduction of that plane to an edge.

## 2. KE on an edge (PROVED)

Take an edge of P safe at A, with neither endpoint feasible, where the three other omitted bounds are to be met. At hub B call the omitted type o, of cap β, and the retained types g,h. Assume B is unsafe on the edge. Assume the following conditions in a unit edge parameter x.

1. The closed interval [−r,r], with 0 < r ≤ β, is in the relative interior of the edge. At zero the pair o is balanced in group G. Orient x so that m_o(x) = x for 0 ≤ x ≤ r.
2. On [0,r] both other omitted caps have unused amounts at least r−x. That is, C_i−m_i ≥ r−x at the omissions of C and D.
3. Both retained deficits at B are at most r. This is automatic for r = β by the cap sum.

Work at B unless indicated otherwise. As in [KD §3](threshold_REPORT.md#3-two-demands-and-two-maxima-in-g-proved) write
```
L_g = S_G + m_h − C_h = S−C_h−x−S_H−m_g,      L_h = S_G + m_g − C_g.
```
Let M_g be the maximum t_g^G attainable ignoring all caps at B, keeping all other first caps including both omitted ones. Define M_h similarly. We want t_o^G = 0. At x = 0, if both demands fit (M_g ≥ L_g and M_h ≥ L_h), use a test of §3. **If either demand fails at zero, no additional test is needed.**

### Proof for positive first contact

By [KB §§3–4](portsplit_REPORT.md#3-a-cut-formula-with-caps-inside-the-connector-proved), M_g is the minimum cut cost when the smaller g state is forced double. At the maximum every compatible single table at B is permitted. With A made ordinary, each cost is
```
Σ_paid b_l^G + Σ_divided (C_i + e_Y − e_Y^H),                     (2)
```
where Y is the outside pair of a divided hub. These are the unclamped prices of KD, valid because a row exceeding the G free mass can be deleted. In particular these maxima are continuous piecewise linear, even at a change of smaller state since the opposite masses agree there.

At r both demands are nonpositive. Take the first a > 0 where both fit. On the final open linear piece before contact, say M_g < L_g. Fix the minimizing cut there and extend its expressions to a. We have
```
M_g < L_g ≤ r−x,           M_g(a) = L_g(a).
```
**Neither missing equation can enter the cut.** Each such division would cost at least r−x by condition 2 and nonnegative G excess. All other summands are nonnegative concave on the whole relaxed edge by (2), since retained losses respect their caps. Each has integer slope on the piece. Indeed the free graph after fixing tight boxes and splitting nodes at tight pairs has one unit cycle, as in KD §1. An individual summand below r−x has slope zero because the edge has more than r−x of room on both sides and its supporting line must stay nonnegative there.

Since L_g > 0, condition 3 gives S_H < r−x on the final piece. Both moving ends in H and their complements exceed r−x by the edge room. Thus S_H comes from a constant literal. The cycle moves two ends at B, one in each omitted part since B is unsplit and the omitted coordinate varies. One of g,h pairs the moving ends together and has constant loss. If this is g the formula for L_g gives slope −1. Otherwise S_G has slope 0 or ±1. The strict approach from above to a constant price forces slope −1 again.

At a take the maximizing G list with t_g^G = M_g, t_o^G = 0 and t_h^G = C_h−m_h. This fits g since C_g+C_h ≥ S. For signed data the contact equation is
```
Ŝ_G + m̂_h − Ĉ_h = Σ_paid b̂_l^G + Σ_divided (Ĉ_i + ê_Y − ê_Y^H).  (3)
```
Hats on caps denote the corresponding signed tight parent remainders. Indeed the double group uses all paid selections and all the charged states and none of their opposites. This follows by equality in the cut bound. Each charged type is retained and tight in the parent with zero H remainder. The h type has zero H remainder as well. Thus the two sides of (3) are the same signed double mass by (1) and the cut count. At ties freeze the branches from the approaching piece. As in [KD §5](threshold_REPORT.md#5-first-contact-away-from-zero-proved), the coefficient of the sole unknown on the signed edge is −1 on the left and zero on the right, so the signed group totals follow integrally and preserve zero.

### Inside the child cut

The double group in G has mass M_g(a) ≤ r−a. Drop **both** omitted types at C,D from the nested split. The cut just used contains neither and still bounds the maximum. At either omitted type its nested loss is at most the double mass and at most its G free mass by (1) applied inside G. It therefore fits the clamped G cap by condition 2. Thus **every vertex** of the relaxed double split works. Skip the double list at mass zero.

Now [KB §4](portsplit_REPORT.md#4-joining-the-residual-sides-at-equality-proved) gives the two residual sides. Each nested list has at most two omissions and can use JV. Their event totals follow from paid and unpaid ends and tight retained divisions. The single table at B is recovered from the signed double mass, G margins and zero o remainder. Join by event labels on empty terms and by this single table otherwise, using forests as in KD §6. Tight equations recover the double vertex by leaf subtraction. Subtraction of actual tables recovers all further tight demands. After G use KD in H. This proves positive contact. ∎

## 3. Contact at zero with two other omissions (PROVED)

At zero suppose both demands fit. Each of the two maxima permits the remaining table with t_o^G = 0. Mixing them gives the interval [S_G−M_h,M_g] for t_g^G, which meets [L_g,C_g−m_g] by the two tests and C_g+C_h ≥ S. This proves feasibility. The issue is recovery.

If both demands are nonpositive, both retained caps are full in G. Set its o cap to zero and use JV in G. Otherwise split B at o into two ordinary nodes of count one. Choose a varying bit f of smallest literal mass s = S_G at these nodes, and a bit l at the other node. Such a bit exists since at zero the two moving terminals and their partners have positive room. In the split of G on f the total y on l in the f group is the overlap of the two bits. The two retained caps impose an interval on y since each of the four cells has coefficient ±1 in y. A tight bound supplies y integrally from the margins and a retained tight remainder, as in [KD §4](threshold_REPORT.md#4-if-both-demands-fit-at-zero-proved). The interval is an extra box in this nested split. The following are alternative sufficient tests.

1. At C or D the omitted G cap is full, zero, or at least s. A zero cap can be kept as a retained row by absence of its designated state. A full cap is redundant. A cap at least s is automatic in the nested split. There remains at most one interval to enforce, with a feasible point by the mixing argument. Use a vertex or [JZ §3](polygon_REPORT.md#3-crossing-one-interval-with-an-arbitrary-literal-proved) on an edge. Then JV suffices for both children of this split.
2. Suppose s is at most the free masses at both C,D in G. In the nested split with the overlap box imposed, dropping the omitted rows at C,D, require that both **ideal** intervals can be met simultaneously. This is a linear feasibility test. The two-interval part of KD applies. Indeed start directly with the ideal point, intersect with the ideal intervals and pass to a vertex of the section. A safe hub leaves at most one interval. For the joint zero case use JZ §4, and for a displaced edge use KD §§2–6. The extra box only fixes a wire when tight, whose signed total is known as above. B has already become two ordinary nodes. After splitting on f no further constraint is needed for the overlap, since the total on l in that group is fixed. Thus no extra hub or cap is used by the child cut in this application of KD.

In either test all G terms have one selection in each o part, supplying the signed outer zero. The actual G list then permits KD and ordinary subtraction in H. This completes KE under the stated tests.

## 4. A sufficient condition without balance or wiring constraints (PROVED, KE-L)

Choose A smallest among the four strict omissions. Write z = S_A. Suppose the others can be named B,C,D with omitted caps β ≤ γ and η at D, and
```
η ≥ z + S_B.                                                      (4)
```
Then the orientation conclusion holds. In particular there is no requirement that any of α,β,γ cover z. For comparison [JW](sequence_REPORT.md#1-an-ordering-of-the-omitted-types-proved) requires two later caps covering the first free mass and the first two free masses respectively.

Split at mass z at A. D is automatically safe since its omitted loss is at most z. Use JZ §2 and the reduction in KD §2 on A,B,C. All ordinary vertex and first-group pin outcomes work with KD in both children. In particular the contained-interval case uses a first-group pin. Otherwise on the remaining edge the enlarged B interval has an endpoint strictly inside the enlarged C interval on one side. Orient that side to the right as in KD and set zero at the ideal right endpoint of B. The two ideal intervals meet, and neither edge endpoint satisfies both enlarged intervals. Since β ≤ γ this gives room strictly greater than β both ways at zero, and γ−m_C ≥ β−x on [0,β]. Also η−m_D ≥ S_B ≥ β there. Thus KE applies with r = β. At zero contact the cap at D in G is full or at least S_B, which is at least S_G at B by (1). This supplies test 1 of §3. ∎

## 5. Using three equations in the same split (PROVED, KE-Z)

Choose z = S_A at a smallest hub. Suppose there is a face safe at A on which the unsafe hubs among B,C,D attain **simultaneous zero first deviations**. In particular this is automatic when the three omitted pairs are balanced in the parent (each pair sum equals k), by JZ §2. Then either of these conditions suffices.

- At one of B,C,D both retained caps are at least z.
- The end totals, mass and caps are integral and at **each** of B,C,D both retained caps are at least z−1.

The bound at any specified hub in either condition can be waived if it is already safe throughout the given face.

For the first test, if at most two are unsafe use JZ §§3–4. Otherwise impose the zero at the indicated hub. Both retained pairs there are redundant already, since every loss is at most z. The split geometry is simply that of a node divided into two parts. At the end we may always set its first omitted cap to zero, since
```
m_i + S_first ≤ z−S_first                                          (5)
```
by the first terminal boxes [S_first,z−S_first]. The two remaining coordinates have a joint zero. Apply JZ §4 on this section. Its argument uses node equations, boxes and retained pair inequalities, all unchanged elsewhere. When only one hub is unsafe on a subface containing its zero use JZ §3. The equations can all be supplied in the first group at once, and KD applies in each child.

For the integer test choose a **minimal face** within the given face with the property that all hubs unsafe on it attain simultaneous zero first deviations. The property is nonempty by hypothesis. At such a point in the minimal face the point is relatively interior, since passing to a subface can only decrease the unsafe set. The zero equations together with the face equations have full rank. Otherwise a kernel direction leads to the boundary preserving every required zero. At an unsafe hub no retained row is tight there, since equality at another type forces the omitted bound throughout the face by (1). Thus all added equations split previously unsplit nodes. At the other hubs the JU reduction to one pair equation modulo tight boxes still applies. The resulting free graph is a forest by full rank. **The point itself is integral** by leaf subtraction, since the positive right sides are integral. This is why we use a minimal face before testing the unit of slack.

At every unsafe hub S_first is positive. Otherwise one first end would be fixed to zero or z throughout the face. The deviation at that hub would have a constant weak sign, so an interior zero would force it to vanish on the face, contradicting unsafety. Hence S_first ≥ 1 and (5) makes both retained first caps full. Set each such omitted first cap to zero. This supplies all the signed pair equations by absence, exactly as in the first test. The ordinary recovery and KD in the children prove the assertion. ∎

### Unbalanced comparisons

Here is a sufficient way to get the face in KE-Z for arbitrary parent imbalances. For every subset T of A,B,C,D remove the remaining pair rows at its hubs from P. Ask for zero first deviation at the omitted types in T other than A, and zero omitted loss at A if A belongs to T. All are linear tests, since the fixed literal makes the A loss nonnegative affine. For the [JZ §2 projection argument](polygon_REPORT.md#2-a-simultaneous-comparison-lemma-proved) replace each interval penalty by the squared first deviation. More explicitly take half its gradient multiplied by the minimum retained slack at that hub, and add the gradient of the A loss times its minimum retained slack. At a fixed point of projection onto P after subtraction of this continuous vector the inner product with any feasible displacement is nonnegative. It remains so after deleting rows at the positive-slack hubs, by taking a short step. Use the test for exactly that subset. Every contribution is nonpositive, forcing the desired zeros wherever slack is positive. The minimal face of the fixed point is safe at the remaining hubs by tightness, and at A by affinity or tightness. This proves the claimed hypothesis.

### A weighted test without a joint zero (PROVED, KE-W)

For each of B,C,D take the state of its omitted type whose parent deviation d_i is nonnegative. Let c_i > 0 be its omitted cap. Assume
```
Σ_{i=B,C,D} d_i/(d_i+c_i) ≤ 1.                                    (6)
```
At **each** of B,C,D require both retained caps at least z for real data, or at least z−1 for integral data as in KE-Z. Then the orientation conclusion holds. Here z is the chosen literal mass at A. This test permits any varying literal mass there.

Start on the face from JZ §2 safe at A. For the set U of unsafe hubs let u_i be the first deviation in the chosen sign. There is a point with
```
u_i ≥ 0 (i in U),          Σ_{i in U} u_i/(d_i+c_i) ≤ 1.           (7)
```
Indeed the ideal intervals are [0,d_i]. More generally existence of (7) on any face safe at A suffices, independently of (6).

Choose a minimal subface with this property, recomputing U on each subface. On it minimize the sum in (7) subject only to the nonnegative signs, and take a minimizing vertex of this section. Its value is at most one. This vertex must be in the relative interior of the chosen face. Otherwise passing to a smaller face preserves (7), since any disappearing terms are nonnegative. Consequently the tight equations of the face together with just the zero coordinates among the u_i have full rank. The weighted sum is **never used as a signed equation**. All u_i lie in [0,d_i+c_i], so even the nonzero ones meet their omitted bounds.

At each added zero the hub is unsafe, with no tight retained row and positive first free mass as in KE-Z. Apply (5) in the real case, and the same forest integrality argument as in KE-Z before (5) in the integral case. Thus all required pins work in the first group. At nonzero coordinates simply keep the usual child caps. Both lists use KD and the usual subtraction gives signed recovery. ∎

The minimization argument itself works for any number of remaining intervals, provided the two children admit recovery. We use KD to discharge that hypothesis only up to q = 4.

## 6. Transfer, examples and scope (PROVED with EXACT inputs)

Under the [tagged JT hypotheses in KD §7](threshold_REPORT.md#7-tagged-blocks-and-integer-targets-proved), the orientation conclusion supplies a saturated simplex at real targets where the corresponding tests hold and only the stated types need omission. For integral targets apply JU-I rounding first. At q = 4 use KE, KE-L or KE-Z with the rounded data. All positive tight supplies are integral, and unchanged tight rows still give zero at zero image even with nonunit differences. KD's tagged simplex and forest attachments then give affine ICP at that target. The JU lift, local and projection conditions remain necessary for this transfer argument.

The three examples below use the 15 coordinates per gate of [KD §8](threshold_REPORT.md#8-exact-checks-and-limits-exact-with-proved-constructions). These are nine diagonal bits, four gate bits y equal to p XOR mask 10, and p₁,p₃. The left partner takes the first seed with copies y₀,y₂ parallel to 0,2 and rank-one pairs (y₁,p₁),(y₃,p₃) per gate. Extra wires on the left are rank-one complementary pairs. The right partner takes the second seed with copies y₁,y₃ parallel to 1,3 and the specified uniform blocks on p and remaining wire coordinates. The [seed rerun](../code/routing/README.md) checks SBO and non-gammoid minors. Parallel extensions match representatives, uniform blocks pair differences arbitrarily, and direct sums take unions of strong bijections. The examples retain seed minors and have direct sums. The scripts compute the 97 tagged facets on 198 choices and substitute the margins as in KD. Type order is 02,03,01 and opposites, with the last omitted. Each p is the ordinary-side selection, complementary to the physical hub bit.

### Three necessary equations for a fixed first-group test

Take four gates on a doubled path. The right partner pairs the initial indices 0,2 and final indices 1,3. Between successive gates pair 1 with the next 0 and 3 with the next 2. Each pair has count one. Both ranks are 24 on 60 elements. Propagating the initial sum through the hub counts gives the terminal vectors
```
p_i = (1−x_{i−1}, x_i, x_{i−1}, 1−x_i)       (i = 1,2,3,4).
```
At mass 20 each link bit has total ten. The [certificate](../code/triple/pins.txt) gives caps (10,6,9/2) at A and (10,9,3/2) at each other hub. The rounded omitted caps are 4,1,1,1. All three outside pairs are balanced and KE-Z applies.

Split on x₀ = 1. Let t_i be the total of x_i in that group. The two bounds at A give t₁ ≤ 6 and 10−t₁ ≤ 4. Thus t₁ = 6. Each remaining omitted bound gives |t_i−t_{i−1}| ≤ 1. All remaining totals are strictly between 0 and 10, and |t_i+t_{i−1}−10| < 9. Indeed all are between three and nine. Type 02 always has deviation zero. Thus in these four coordinates the tight relaxed rows have rank just one **anywhere in the feasible region**, including over the reals. All three additional pair equations are necessary for the [JW first-group test](sequence_REPORT.md#2-simultaneous-equations-proved-with-exact-tests). Taking all t_i = 6 gives them and yields full rank. The [script](../code/triple/pins.py) checks the 27 integral choices and a separate saturated support on nine common bases. This is a fixed-split statement, with no exclusion of alternative methods.

### A positive threshold with three unsafe intervals

Take four gates with extra wires T,U,R,S₀,V. On the right impose counts
```
A₁+B₂+C₂+T+U = 2,
B₁+B₃+(1−R)+S₀ = 2,
C₁+C₃ = 1,       D₁+D₃ = 1,       C₀+D₂+V = 1,
A₀+A₂+A₃+B₀+D₀+(1−T)+(1−U)+R+(1−S₀)+(1−V) = 6.
```
Both ranks are 29 on 70 elements. At mass 42 the wire totals are 18,18,1,1,1. The [full target](../code/triple/edge.txt) has these margins and caps.

| Gate | p totals | Caps |
|---|---|---|
| A | 24,12,24,24 | 12,11,3/2 |
| B,C | 24,24,18,18 | 18,16,5/2 |
| D | 25,24,17,18 | 17,15,5/2 |

Split on A₁ with literal group H of mass 12. On the indicated face all wire totals in H vanish and
```
A     (0,12,0,12)
B     (6+x,12,6−x,0)
C,D   (6−x,12,6+x,0).
```
Boxes and node counts leave exactly this one parameter in [−6,6]. The retained bounds allow the whole range. The three omitted losses are distances from x to [−6,0], [0,6], [−1,6] respectively. All three hubs are unsafe. After rounding the intersection is [−2,2]. None of their first-group zero equations occurs there.

Take r = 2 at B with g = 02 and h = 03. Both other caps have unused amount two for 0 ≤ x ≤ 2. In the complementary group G the B free mass is twelve and m_h = 6−x, so L_g = 2−x. State 13 has zero G excess. By the second count this state needs R, giving M_g ≤ 1. This is the paid-wire cut of KD §8. At x = 1 the G remainders at B are (1,11,0), attaining the bound and fitting both demands. Hence the first contact is positive and equals one. The [checker](../code/triple/edge.py) verifies the rank increase from 20 to 21, the thirteen orientations with just the three tight retained 03 rows supplied, and saturation on seventeen distinct common bases in the original coordinates.

### An offset plane with no simultaneous zero

On four gates take no extra wires. The two right uniform blocks have count three on A₁ and the two ends 2,3 at each of B,C,D, and count five on the remaining nine ends. The ranks are 24 on 60 elements. At mass 50 the [exact data](../code/triple/offset.txt) give

| Gate | p totals | Caps |
|---|---|---|
| A | 38,12,38,12 | 12, 11, 3/2 |
| B | 29,29,21,21 | 21, 11, 21/2 |
| C,D | 26,26,24,24 | 24, 14, 21/2 |

Split on A₁ at z = 12. The pair 01 deviations at B,C,D in the p convention sum to twelve throughout the split, by the count-three block. No joint zero is possible. The parent deviations are 8,2,2 and the rounded omitted caps are all ten. Thus (6) is 8/18 + 2/12 + 2/12 = 7/9, and the smallest outside retained cap is exactly z−1. KE-W applies. The [direct checker](../code/triple/offset.py) gives thirteen distinct common bases, verifies their sum and computes lattice index one. Its displayed split need not minimize (7).

### A plane that cannot be reduced to an edge at the chosen literal

Keep just the two ordinary counts of the offset example, with **abstract orientation data**. This time k = 60. Use margins (42,18,42,18) and caps (18,17,1) at A. At each of B,C,D use margins (33,33,27,27) and caps (26,26,2). All cap sums are twice the respective free masses. Omit type 01 throughout.

**PROVED obstruction.** Split on A₁ at mass 18. For i among B,C,D let u_i be the deviation of 01 in this group H. The ordinary count and the three omitted bounds imply
```
u_B+u_C+u_D = 18,          −2 ≤ u_i ≤ 8,          hence 2 ≤ u_i ≤ 8.
```
Every H box at those three hubs is [0,18] and their retained rows are slack, since their caps exceed 18. The two pair sums are 18+u_i and 18−u_i, both strictly between consecutive multiples of 18. Each pair thus has an interior end. Vary one such end in each pair oppositely to vary u_i, and combine the three variations with sum zero. This gives two independent directions preserving every tight relaxed equation. Therefore **no point satisfying the dropped bounds is on a vertex or edge of P**. The first-group pins are impossible since each u_i is positive.

Even the [JY two-group test](residual_REPORT.md#1-two-choices-of-group-proved) fails. Its remaining possible equations require u_i = 6. At every such hub each of the two pairs must have at least one end at a box bound in any full-rank solution. Otherwise its two ends can be varied oppositely with the same pair total, preserving every possible added equation and every tight relaxed row. The 01 entries are therefore 18,6 in some order, and the 23 entries 12,0 in some order. The residual free mass is fifteen and one retained loss is twelve. Their sum 27 exceeds 26, so no such equation passes the residual test. This excludes JY even allowing the reverse global order, since the free mass in H at these patterns is zero.

**EXACT repair for these data.** In H take six copies of each of the three patterns with A in state 13, one of B,C,D in 01 and the others in 02. In the complementary group take A in 02 and all other hubs alike, with 14 terms in 02, 26 in 13 and one each in 03 and 12. Thus each remaining hub has residual remainders (14,1,0) and parent remainders (26,1,0). Constraining all three overlaps together allows the zero omitted remainders. [plane.py](../code/triple/plane.py) checks the margins and saturation on the seven distinct orientations using only the tight retained 02 rows. [Output](../code/triple/plane.txt). This example also admits JY-P. It refutes an unrestricted reduction to edges for this literal, with no claim against ICP, other literals or realizability of these caps by JT gates.

### Finite checks and remaining issue

[sweep.py](../code/triple/sweep.py) reuses the JV/JW exact recursion. It iterates over all realized margins through degree three on the complete graph on five hubs and degree four on a doubled cycle of four hubs, all admissible integer cap triples and four choices of omitted rows at distinct hubs (one row per chosen hub, all possibilities with cap below S, including zero). The [counts](../code/triple/sweep.txt) are 40,500 and 45,117 respectively. The recursion verifies the support lattice with only allowed tight rows. These finite checks include easy omissions and do not exhaust general four-hub networks.

In unrestricted q = 4 a plane of three deviations may avoid both the joint zero and any edge meeting all three ideal intervals. Even on an edge, a third hub with a small cap may charge the minimizing cut, or both remaining hubs may constrain the overlap split of §3. No argument here excludes these possibilities for every choice of literal. The general SBO question remains open.
