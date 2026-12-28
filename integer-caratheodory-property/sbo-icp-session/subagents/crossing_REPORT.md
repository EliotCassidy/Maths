# Recovering a split with two exceptional hubs

## Summary

- **PROVED, Theorem JV (§§1–3).** The [JU orientation lemma](junction_REPORT.md#2-the-orientation-problem-and-its-split-proved) allows **two** omitted types at different hubs. Consequently JU gives a weak unimodular cover (WUC) with the original [JT local test](lanes_REPORT.md#2-the-six-state-test-proved) at two hubs and unit differences elsewhere, with arbitrary network wiring. No restriction on rank or the number of return arcs enters this proof.
- **PROVED, JV-I (§4).** For the integer targets of JU-I, the bound on the dimension of dependencies improves to max(0,q−2). This proves affine ICP at **q = 2** for any number of JT hubs, including two with fractional caps and other active constraints.
- **EXACT (§5).** A degree-twelve example rules out always choosing a vertex after dropping both types in the specified split. A point inside an edge works. [Exact tests](../code/crossing/README.md) include 162,540 small cases with two omitted types.
- **OPEN.** With three exceptions a split can have two independent intervals to enforce. The argument below addresses one interval and one one-sided bound. The general SBO question remains open.

These are internal research results.

## 1. Orientation data and the two missing equations (PROVED)

Recall the orientation model of [JU](junction_REPORT.md). Each edge has one selected end. Ordinary nodes prescribe a count of selected ends. Each hub has four ends and selects two. Keep all edge bits, with either end determining the other. Write k for total positive real mass and b_i for end totals. These are in [0,k], sum to k on each edge and give the prescribed node totals scaled by k.

At a hub let X be a pair of ends, Xᶜ its complement and j their common type. There are three types. A table of state masses λ with the given end totals has the form
```
λ_X = e_X + t_j,      e_X = max(0,b(X)−k),
Σ t_j = S,            S = min_i min(b_i,k−b_i).
```
Indeed λ_X−λ_{Xᶜ} = b(X)−k and the free sum is obtained by subtracting the incident excesses at any one end. The literal minimum formula is proved in JU §2. Choose excess signs once at each target, using opposite branches at ties. Use those same linear formulas on signed coefficients. Each t_j is the total of the designated zero-excess state. Impose caps
```
0 ≤ t_j ≤ C_j ≤ S,           Σ C_j ≥ 2S.                             (1)
```
They constrain the aggregate tables. Call a type exceptional if its signed remainder is unavailable for recovery.

**Orientation theorem.** With at most two exceptional types, at distinct hubs, there is a positive list of orientations realizing the margins and caps with this guarantee. Supply the signed mass, edge totals and signed remainders for the nonexceptional caps tight strictly below S. Whenever the supplied data are integral, the signed coefficients on the list are integral. Zero data force zero coefficients.

### The parts of JU used here

We recall the arguments to make clear where an omitted row would matter.

* Margins and (1) suffice for real feasibility. At each hub complement all ends locally if needed so all positive excesses touch one end i. Give the entire margin there to red, and distribute S more red among the other ends l in amounts at least S−C_{type(il)}. This is possible by (1). Give the remaining margins to blue. Each colour has total k, and using one of each bounds pair il by the blue total at l. Ordinary nodes supply their counts and each edge demands one. Uncomplemented hubs supply one of each colour through terminals of capacity one. At a complemented hub each terminal supplies one to its edge or a colour demand. The normalized means give a flow, and integral vertices follow by the cycle perturbation and forest argument. This is [JU §2](junction_REPORT.md#existence-before-recovery). It works also with altered triples satisfying (1).
* Split on a varying literal of total z, putting every occurrence in the first group. Write w for its end totals and r = b−w for those of the second group. Use the edge and node equations at mass z, the chosen literal equation, and
  ```
  max(0,b_i−k+z) ≤ w_i ≤ min(z,b_i),
  w(X)−z ≤ e_X + C_j               for all retained states X.         (2)
  ```
  Put primes on the data for w,z and double primes on those for r,k−z. For d = w(X)−z set
  ```
  m_j = e'_X+e''_X−e_X = max(0,d−e_X,−d−e_{Xᶜ}).
  ```
  This follows by the positive-part formula, and is the same at Xᶜ. The two rows of type j impose m_j ≤ C_j. Always
  ```
  S = S'+S''+Σ m_j,           t_j = m_j+t'_j+t''_j.                  (3)
  ```
  The first identity follows by summing incident excesses. The second holds on adding any child tables. Both are linear identities with the signs frozen separately in the parent and children.
* Given a split obeying all bounds, use first caps min(S',C_j−m_j) and then second caps min(S'',C_j−m_j−t'_j). Both satisfy (1). Indeed on subtracting amounts n_j in [0,C_j] with sum N ≤ S, at size S−N the new positive deficits are S−C_j−N+n_j when positive. A single deficit is at most S−N. Two or more sum to at most S−2N+N by (1). Reducing the size further and clamping preserves this property. Use n = m then n = m+t'. We will sometimes decrease one first cap to zero, verifying (1) separately.
* Tight literal equations in (2) fix bits in one group. For a tight retained pair equation, any completed representation respects
  ```
  w(X)−z = λ'_X−λ'_{Xᶜ} ≤ λ_X ≤ e_X+C_j = w(X)−z.
  ```
  Thus the first group never uses Xᶜ and the second never uses X. On signed data the pair sum is recovered from z, e_X and the signed t_j. At C_j = S the other two designated states are absent and t_j is the signed S. No exceptional pair equation may be used.
* As in [JU §3](junction_REPORT.md#why-there-is-no-division), two tight distinct types ab and ac force a and the fourth end l to their literal bounds. In fact w_a−w_l is at least e_ab+e_ac+S = min(b_a,k−b_l) by (1), and the literal bounds give the reverse inequality. Thus one retained pair equation suffices at each hub modulo the node and tight literal equations. Split the hub into two nodes for that partition. At a vertex the free edges form a forest since a cycle gives a two-sided perturbation. Leaf subtraction recovers all signed w integrally from the available equations. This works whenever these equations have full rank, even with one extra recovered pair sum at a hub having no tight pair rows.

## 2. Finding the split (PROVED)

Cases with at most one exception having 0 < C_j < S follow from JU. A zero cap forces absence, so its signed zero is already known. At C_j = S the lemma requires no supplied row. Otherwise name the two hubs A,B so S_A ≤ S_B. Write α,β for their exceptional caps. Choose at A a literal attaining z = S_A, taking the complement of an end if necessary. Thus 0 < z ≤ S_B. At B every original end total belongs to [z,k−z].

Let P be (2) with **both rows at each of the two exceptional types dropped**, keeping all other rows. It is a nonempty bounded polytope. Some point in it satisfies both missing bounds by real feasibility and grouping a list by the chosen literal.

At A each child has a fixed end, so S'_A = S''_A = 0. Its exceptional loss a is affine in w. For the exceptional state containing the chosen end i and another end l, the pair mass is w_l if the chosen literal is selection of i, and r_l otherwise. Subtract the excess to get a. At B take either exceptional state X and set d = w(X)−z. The required tests are
```
a ≤ α,                L ≤ d ≤ U,
L = −e_{Xᶜ}−β,        U = e_X+β.                                  (4)
```

**Edge alternative.** Either some vertex of P satisfies (4), or an edge of P has both endpoints satisfying a ≤ α and has d below L at one endpoint and above U at the other.

**Proof.** Suppose there is no suitable vertex. On the minimizing face of a every vertex has a ≤ α. If there are vertices of both signs of violation, the edge graph of the face is connected and gives the desired edge. Otherwise exchange X and Xᶜ if necessary to put all those vertices above U.

Move the objective from a to d by minimizing (1−s)a+s d for 0 ≤ s ≤ 1. At s = 1 some minimizer has d ≤ U by joint feasibility. At the first parameter with such a minimizing vertex there is still a minimizing vertex with d > U. Indeed the vertices give finitely many affine objective functions, so the first parameter exists, is positive and retains a previous minimizer. Within the minimizing face take an edge from a vertex v above U to a vertex u with d ≤ U, using connectedness. The connectedness fact follows, for example, by choosing a linear objective uniquely minimized at a desired vertex and following descending edges, since incident edges generate the tangent cone.

We claim that **no** vertex of this face violates the A bound. Otherwise take a vertex violating it and average it with v. At the former, the other two pair types at A are strictly slack, since their losses are at most S_A−a < S_A−α and each cap is at least S_A−α by (1). The corresponding strict slack holds at B at v. Both sets of rows are therefore strictly slack at the average.

Remove all remaining pair rows at A and B. The minimum cannot improve, since a small step from the average toward an improving point would preserve every removed inequality. But the enlarged system admits a point with a = 0 and d ≤ e_X. Indeed use real feasibility with the exceptional cap set to zero and the two others set to S at each of A and B, leaving all other hubs unchanged, then group by the same literal. This point strictly improves on v since a(v) ≥ 0, d(v) > e_X+β and s > 0. This contradiction proves the claim. Now u must be below L by the absence of a suitable vertex. ∎

### What to do inside the edge

If the vertex alternative holds, use it with the usual child caps. Otherwise take the unique point on the edge with d = 0. This satisfies (4). At B **all retained pair rows are strictly slack** in the relative interior by the endpoint violations. We will enforce
```
every first-group term selects exactly one end in X.                (5)
```
It gives the signed equation for w(X) = z without requesting either exceptional remainder.

We first prove S''_B ≥ S'_B ≥ β at this point. Along the edge at B the varying end totals change by an exchange of two ends, one in X and one in Xᶜ. To see this, take the tight equations in the edge interior, split nodes at tight pairs as in §1 and delete fixed edges. The space of balanced directions has dimension one. It is generated by a simple undirected cycle, since a forest has no direction and a cycle already gives one. B is unsplit, and d varies. The cycle therefore uses one end in each part, with opposite changes of magnitude equal to the change of d.

There is room to move more than β in each direction of d from zero. The two varying end totals therefore belong to [β,z−β]. Since the two totals in each part sum to z, the same holds at the other two ends. This proves S'_B ≥ β. Also r_i ≥ z−w_i and k−z−r_i ≥ w_i at B by the original literal bounds [z,k−z]. Thus S''_B ≥ S'_B.

At B the exceptional m is zero, and for either other type g,
```
m_g + S'_B ≤ S_B−S''_B ≤ S_B−β ≤ C_g.
```
The first group's two other caps consequently equal S'_B. Set its exceptional cap to zero. The triple still satisfies (1). Since d = 0 both first-group exceptional excesses are zero, so this enforces (5). Use the actual first table for the usual second caps. The subtraction proof in §1 still applies.

The tight equations along the edge gain full rank on adding w(X) = z because d varies. At B this is the only pair equation needed. The forest argument of §1 therefore applies and recovers the split without division. This use of an interior point avoids optimizing either missing cap to equality.

## 3. Completing the orientation proof (PROVED)

Apply JU's one-exception orientation lemma separately in each child, first the group of mass z and then the second group. Carry the exception at B into both. At A both free masses vanish. The edge split, when used, forces (5) on the first list by the modified caps. The child lists together give the original margins and satisfy all caps by (3).

Take any signed coefficients on the joined list with integral supplied data. The signed z is known from the original literal. The tight equations of §1, and (5) in the edge case, recover signed w and hence signed r. This also supplies the signed m by the frozen formulas in (3).

Any first-child demand for a tight remainder strictly below its free mass comes from a nonexceptional type. Such tightness means t'_j = C_j−m_j. By (3) the parent cap is tight and t''_j vanishes, so its designated state is absent. Thus the signed first remainder is obtained from the signed parent remainder minus the signed m_j. At a tight parent cap S use the two absent designated states as before. This gives all inputs for first-child recovery. Once the first list coefficients are known, all its signed remainders are known. Any analogous demand in the second child comes from a tight parent cap by (3) and is answered by subtracting both m_j and t'_j in signed form. Apply the second recovery. All operations send zero data to zero. This proves the orientation theorem. ∎

## 4. Consequences for private choices, networks and ICP (PROVED)

**Theorem JV.** Use the system and tests of [JU §1](junction_REPORT.md#1-statement-and-local-coordinates-proved), allowing one exceptional type at each of two different hubs. Then the whole polytope has WUC, hence affine ICP in every degree.

Here each hub has private binary choices tagged by the six possible selected pairs. One requires tagged WUC, replacement of opposite choices by a different opposite pair preserving the private sum, and a complete homogeneous integer description with the JT slope condition. In detail the three sums of tag coefficients on opposite states in an inward row are equal or tie at the maximum in two places. The unique smaller sum must differ by one except for the allowed types. Tag nonnegativity is handled separately.

At any real target, the row tests give individual caps on substitution of λ_X = e_X+t_j. In a feasible local list pair off equal amounts of opposite states within each type. Each piece offers its original type and one replacement, with private sum unchanged. For each type independently the total mass of pieces offering it is attainable there. Hence the caps sum to at least twice the paired amount S. This gives (1).

Use §§1–3 on the end totals. The resulting tag tables are feasible by the complete row tests. Use tagged WUC locally and attach lists within each state by successively matching two entries with the smaller remaining weight. These couplings form forests since the first edge placed on a purported cycle exhausted an endpoint. Under signed recombination with integral original data, a tight nonexceptional cap below S gives its signed remainder integrally by the corresponding tight unit-difference row. It is an equation on the support by positivity. The orientation theorem now recovers all orientation coefficients, hence every tag total. Tagged saturation recovers each local list, and leaf subtraction in the coupling forests gives the final coefficients. Zero images force zero throughout by independence. This proves JV.

For [JS transfers](switch_REPORT.md#1-removing-blocks-visited-at-most-once-proved), exactly as in [JU §4](junction_REPORT.md#transfer-corollary), complement the incoming bits. Ordinary flow balances become node counts. At a shared block with four distinct gates, opposite replacement follows by switching one path in the two strong bijections joined through differing diagonal copies. Remove throughput-one blocks with the JS local covers before applying JV. Their simplex coefficients recover the turn masses, and the same forest attachments restore them. At a vertex of the [JC matching fibre](cycle_REPORT.md#keep-the-transfer-bits-before-projecting), tight rank chains reduce hidden edge totals to a forest by alternating cycle perturbation. Thus the integral and zero recoveries pass to the common bases. In particular any two copies of the original JT hub can now occur anywhere among arbitrarily many JU unit-difference hubs and ordinary connections.

**Theorem JV-I.** Now allow the JT test independently at every hub. For integral data let q count hubs with a nonintegral cap and at least one other cap strictly below S. There is an integer representation whose homogenized support has nullity at most max(0,q−2).

Use [JU-I](junction_REPORT.md#6-integer-targets-with-many-jt-hubs-proved). Each hub has at most one nonintegral cap. Round it down, preserving (1) because the required lower bound on the sum is integral. If both others equal S, set that cap to zero. Omit the rounded types at up to two counted hubs. The orientation theorem gives integer coefficients on applying its recovery to the positive representation itself, since required tight remainders equal integer caps. Tagged WUC and the forest couplings preserve integer weights.

For a signed dependence, an unchanged tight row gives a zero remainder even with a nonunit difference, since its numerator vanishes. A cap set to zero means an absent designated state. It suffices to add at most max(0,q−2) scalar equations setting signed remainders to zero at the remaining tight rounded types. With these extras the zero recovery in the orientation theorem, tagged lists and couplings forces the dependence to vanish. Thus the dependence space injects into a space of the asserted dimension. Merging coincident terms can only decrease nullity. The same proof works with JU's integral lift and projection for transfers. ∎

## 5. Exact tests and scope (EXACT)

### Why the edge alternative is useful

Take the path of nodes P,A,B,Q with every edge doubled. The ends P,Q are ordinary nodes of count one. At each hub order the two ends facing left first, then the two facing right. Number the three types by pairing the first end with the second, third and fourth respectively. At mass twelve give every end total six. Use
```
A    (4,4,4)     omit the first type
B    (6,1,5)     omit the second type.
```
These abstract orientation caps satisfy (1). Split on the first end at A being selected. In the first group the two left totals at A are 6,0. Write its right totals as x,6−x and those at B as y,6−y. At B the left totals are 6−x,x. The retained A rows give 2 ≤ x ≤ 4. The retained B rows give no further restriction since |6−x−y| ≤ 4 for 0 ≤ y ≤ 6. Thus P in §2 is the rectangle [2,4] × [0,6]. At B the omitted loss is |y−x|. Every corner violates its cap one. On x = 2 the edge construction chooses y = 2. The [computed support](../code/crossing/two.txt) has six distinct terms and passes the saturation test with the permitted tight rows. This example concerns a specified split of an orientation system. It makes no claim that these are private caps of a particular matroid or that every choice of literal requires the edge case.

### Regression and limitations

[two.py](../code/crossing/two.py) enumerates margins from all orientation sums and all integer cap triples satisfying (1). For each pair of strict caps at distinct hubs it omits both, checks the active ranks of the chosen splits and tests saturation of the final support by gcd elimination after appending only permitted tight state bits. A state bit differs from the corresponding signed remainder by an integral expression in the supplied mass and end totals. An interior crossing is checked by exact interpolation between vertices, active rank one below full, and full rank on adjoining the indicated pair equation.

| Graph | Degrees | Cases | Interior crossings used |
|---|---|---:|---:|
| Doubled triangle | 2–4 | 11,880 | 12 |
| Complete graph on five nodes | 2–3 | 150,660 | 0 |

[Verification](../code/crossing/README.md) includes reruns of the original JT and JU tagged checks, both negative controls and the seed checks. No new matroid data are assumed. The finite tests supplement the real-mass proof.

For three unavailable rows, splitting at the smallest hub leaves two intervals. A crossing edge for one interval may leave the other interval before reaching the required interior equation. No simultaneous choice follows from the one-parameter objective argument. For arbitrary SBO pairs even obtaining the local tagged covers and the slope hypotheses remains open.
