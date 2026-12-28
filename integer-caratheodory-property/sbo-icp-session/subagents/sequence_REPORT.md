# More than two unavailable cap equations

## Summary

- **PROVED, JW (§1).** The [JV orientation theorem](crossing_REPORT.md) extends to arbitrarily many omitted types at different hubs under an ordering condition. The exceptional cap at position j must cover the sum of the free masses through position j−2. Thus for three omissions it suffices that the largest omitted cap be at least the smallest free mass. The result gives WUC under the corresponding pointwise test, and affine ICP for integer targets using the **rounded** caps.
- **PROVED, simultaneous equations (§2).** A sufficient split test also handles instances outside that ordering condition. At three omitted types the two children always reduce to JV once this test passes at the first split.
- **EXACT.** [Tests](../code/crossing/README.md) include a degree-twenty orientation problem requiring two simultaneous equations for the chosen split, and 136,377 small three-omission cases.
- **COMPUTER-ASSISTED, JW+ (§3).** For every h ≥ 3 there is a two-return example of connected split-rigid non-gammoid SBO pairs with no individual product cuts, on 99h symbols, with a lifted integral target having q = h in JU-I. Each of the h rounded caps is positive and another cap at that hub is strictly below the free mass. JW proves affine ICP at these targets.
- **OPEN.** We have no general proof that a split passing §2 exists with three or more arbitrary omitted types. In particular JW does not settle all integer targets for the example pairs or the general SBO conjecture.

## 1. An ordering of the omitted types (PROVED)

Use the [orientation data of JV §1](crossing_REPORT.md#1-orientation-data-and-the-two-missing-equations-proved). For clarity, at each four-terminal hub select two ends. Opposite pairs X and Xᶜ have weights e_X+t_j and e_{Xᶜ}+t_j, where e_X is the positive part of b(X)−k for end totals b and mass k. The three remainders sum to the free mass S, the minimum of the eight literal totals. Caps C_j lie in [0,S] and sum to at least 2S. Edge totals, mass and signed remainders of **tight** caps below S normally supply the recovery data. An omitted type is one whose signed remainder need not be supplied. There is at most one per hub. Caps zero or S need no data because the designated state is absent at zero, and attaining S forces the other designated states absent.

**Theorem JW.** List the omitted types in some order 1 through p, with free masses s_j and corresponding caps c_j, using j here to index hubs. Suppose
```
c_j ≥ s_1 + ... + s_{j−2}                     (3 ≤ j ≤ p).           (1)
```
Then the conclusion of the JV orientation theorem holds. There is a representation respecting all caps on which integral supplied signed data force integral coefficients, and zero data force zero coefficients.

### A bound for the cost of one group

For a split group of mass z, write w for its end totals, primes for its local data and double primes for the residual data. At each type i at any hub, let
```
m_i = e'_X + e''_X − e_X = max(0, d−e_X, −d−e_{Xᶜ}),   d = w(X)−z.
```
By [JV §1](crossing_REPORT.md#1-orientation-data-and-the-two-missing-equations-proved) the parent remainder is m_i+t'_i+t''_i, and S = S'+S''+Σ m_i. Each w terminal lies in [S', z−S']. Consequently |d| ≤ z−2S' and
```
m_i + S' ≤ z.                                                       (2)
```
In particular a cap at least z can be left out of the split inequalities. All first-group tables automatically fit its available amount. In the residual group this cap either clamps to S'' or decreases by at most z, since the amount charged is m_i+t'_i.

### Proof of JW

Induct on p. For p ≤ 2 use JV. One may discard omissions that require no data. Removing an entry preserves (1), since the required prefix for any surviving entry only loses summands.

Take the first two hubs, calling the smaller one A and the other B, with ties arbitrary. Split at a literal at A of mass z = s_A. This fixes that end in both groups. All later omitted caps are at least z. Use the [JV vertex or edge argument](crossing_REPORT.md#2-finding-the-split-proved) at A,B. All later omitted rows can be dropped outright by (2). In the objective argument the other hubs remain unchanged, so both the original feasibility and the comparison using altered caps at A,B hold as before. No signed equation is needed at any later omitted type to recover the split.

In the first group A has no free mass and the later omitted caps clamp to the full free mass by (2). Only B can still need an omission. If JV uses an interior point it sets the first exceptional cap at B to zero, with the other two full. Apply JU in this group.

For the second group retain the order B,3,4,...,p. At B no lower bound on the new cap is needed. Each original j ≥ 4, now at j−1, either needs no omission or has cap at least
```
c_j−z ≥ s_B + s_3 + ... + s_{j−2}.
```
Here the right side is just s_B at j = 4. Every residual free mass is at most the parent free mass. Thus (1) holds in the shorter list after deleting any unnecessary omissions. Apply induction. The [JV signed recovery](crossing_REPORT.md#3-completing-the-orientation-proof-proved) works verbatim on the retained rows. A tight first demand forces a zero remainder in the residual, and the second recovery uses the actual first table. This proves JW. ∎

**Consequences.** At three omitted types, take a type of largest cap last. If its cap is at least the smallest free mass then (1) holds, since a strict cap is smaller than its own free mass. For the private choices of [JV §4](crossing_REPORT.md#4-consequences-for-private-choices-networks-and-icp-proved), apply JW at a real target to omit the nonunit rows needing recovery. This gives a saturated simplex there. WUC follows if the test passes at every target. For integer targets under the original JT tests use the rounding of JU-I first. If r of the q counted hubs admit (1) with their rounded caps, omit these r. All required positive tight totals are integral, so all weights are integral. The other q−r artificial rows cost at most q−r dimensions of dependencies by the zero recovery argument of JV-I. Thus r = q suffices for affine ICP.

## 2. Simultaneous equations (PROVED with EXACT tests)

The following check allows several simultaneous equations even when (1) fails. Split at a varying literal of one exceptional hub, and in the split problem drop all omitted pair rows. Seek a point satisfying **also** the dropped bounds. Retain the tight literal, node, edge and nonomitted pair equations. At any other omitted type i consider adding the equation
```
w(X) = z.
```
Allow this when S' > 0 there and
```
m_g + S' ≤ C_g                    for both other types g.          (3)
```
Require that the retained and added equations have full rank in the split variables. For three omissions this suffices. For more, also require the two child problems to admit the orientation conclusion, for instance by §1 or by repeating this check.

Indeed at each such hub set the first cap of type i to zero. The other two first caps are full by (3), so the deficit test holds. Both first excesses for i vanish by the added equation. Thus every first term selects exactly one end in X, recovering the equation on signed combinations. Condition (3) and S' > 0 make both other types strictly slack in the split inequalities. Each new equation is therefore alone at its hub. The remaining tight rows still reduce to at most one pair equation per node by JV. Full rank gives forest recovery, and the actual first table gives the usual feasible residual caps. The anchor hub has zero free mass in both children. With at most three initial omissions both children thus satisfy JV. Signed recovery proceeds as in §1. ∎

### A case requiring two added equations for this split (EXACT)

Use a path with ordinary endpoints and three internal hubs A,B,C. Double every edge. Endpoints select one end each, and at each hub order the two ends facing left first, then the two facing right. Types pair the first end with the second, third and fourth respectively. Use mass 20 and all end totals 10. Caps are (8,6,6) at A omitting the first, and (10,1,9) at both B and C omitting the second. Split at the first end of A being selected. Write x,y,u for the first of the two right-facing totals at A,B,C in this group. Each second right-facing total complements the first to ten. Left-facing totals at the next hub are the reversed pair.

The retained rows impose the boxes, 4 ≤ x ≤ 6, |10−x−y| ≤ 9 and |10−y−u| ≤ 9. The missing rows require |y−x| ≤ 1 and |u−y| ≤ 1, with the omitted loss at A already zero. Thus 3 ≤ y ≤ 7 and 2 ≤ u ≤ 8. Both displayed absolute-value bounds with right side nine are strictly slack. At most one independent bound in x,y,u can be tight in the retained system. At x = y = u = 4, two added equations give full rank, and (3) holds since S' = 4 at B,C and the other losses there are zero and two. The [exact support](../code/crossing/three.txt) passes the lattice test. This is a constraint on the specified split procedure only.

**EXACT sweeps.** [three.py](../code/crossing/three.py) uses the JV enumeration with three strict caps at distinct hubs omitted. It accepts a relaxed vertex or applies the simultaneous test above. The doubled triangle through degree five has 27,297 cases, including 56 first splits needing an added equation in the search. The complete graph on five nodes through degree three has 109,080 cases. All supports passed the signed lattice check with only the allowed tight rows. These finite sweeps do not guarantee the test in general.

## 3. Unbounded q in split-rigid SBO pairs (COMPUTER-ASSISTED)

**Theorem JW+.** For each h ≥ 3 the family and target in the summary exist. There are 99h symbols, rank 44h, corank 55h and common-base dimension 99h−1. The certificate concerns the specified integer target and uses an integral lift unique in the original transfer model.

### The pairs

Use the [eleven-block JU+ modules](junction_REPORT.md#5-two-return-arcs-with-bypasses-computer-assisted) with one change. At X use the original JT gates 0,2 outgoing and 1,3 incoming, each in C,D order. Keep the JU gates at 0,Y. Recall the combined arcs
```
C    01  15  5X6  63  23  28  7Y8  74  40
D    02  27  7X8  84  14  16  5Y6  53  30
```
Only 40 and 30 advance to the next module, cyclically. The second physical system reverses D. Use the same JR rank-four seeds and star gates as JU+. The [verification runs](../code/crossing/README.md) check both hub assignments, the stars and the seed hypotheses, including SBO. Every required state has witnesses at either assignment.

Consequently the structural proof in JU+ still applies. Distinct gates give SBO transfer systems by principal extensions and deletion. The two advancing arcs of the last module suffice for acyclicity, and two arc-disjoint cycles require two deletions. The physical cycles have both traversal classes of size at least three. In C the conflicting pairs 23 with 7Y and 28 with 74 force every common activation to miss one arc of each class. In D the corresponding conflicts are 14 with 5Y and 16 with 53. Thus the [JC cycle lemma](cycle_REPORT.md#2-a-cycle-lemma-for-split-rigidity-proved) gives the connected split-rigid representatives with no nontrivial product cuts and with the non-gammoid seed minors retained, by finite descent preserving the common bases. The unchanged baseline and the realizability of every simple combined cycle give the same dimension by the incidence argument of JU+. The conclusion about WUC in JU+ itself is not used.

### The target at X

Put s_1 = s_2 = 4 and s_j = 1+Σ_{i≤j−2} s_i for j ≥ 3. Set k = 2s_h+2. In module j write s = s_j. Give each incident arc of X total k−s. The selected terminal totals are k−s on the two outgoing ends and s on the incoming ends, so S = s with the sole excess k−2s on double.

Write [m] for the nine diagonal bits of mask m and use JT tag order empty, double, 01, 23, 03, 21. Prescribe
```
H = [58]+[80],       T = [29]+[48],
x = H + (s−1)T + (k−2s)[48].
```
The three caps are exactly
```
s,       1,       s−1/2.                                           (4)
```
Indeed H and T each have the displayed empty-double realization. H is also [56]+[82] on 01,23 and T is [52]+[25] on 03,21. Moreover 2H is [58]+[48]+[82]+[88] on empty, double, 03,21. With the padding mask 48 in double these give attainment of each maximum separately. For the upper bounds use the following two rows of the complete JT facet list, on the first eight diagonal bits followed by the six tags, with nonnegative slack.
```
 0  0 −1 −1 −1  0  0  0     3 1 2 1 2 2
 0 −2 −1 −1 −2 −1  0  0     6 3 4 5 4 3
```
On the empty-double realization the first row has slacks 1,0 on H,T and the second 1,2. The padding has zero slack in both. The first slack decreases by the straight remainder, the second by twice the crossed remainder. This proves (4). Thus every X counts towards q. At all other hubs differences are unit. Rounding gives c_j = s_j−1, satisfying (1) with equality from j = 3 onward.

### Realizing the data and recovering the lift

Here is a specific integer target in the original common-base coordinates. Use one globally inactive term and k−1 terms sending two units through every module. In each module, in that order of terms, give X the following list.

| State | Mask | Number |
|---|---:|---:|
| Empty on the inactive term | 29 | 1 |
| Empty on active terms | 29 | s−3 |
| Double | 48 | k−s−2 |
| 01 | 56 | 1 |
| 23 | 82 | 1 |
| 03 | 52 | 1 |
| 21 | 25 | 1 |

The list has the required diagonal total, using H once on the straight pair and T once on the crossed pair. In each active term take both routes from 0 to 5 and 7 via 1 and 2, and both routes from 6 and 8 via 3 and 4 to the next 0. Between these layers use the indicated incidences at X and every remaining incidence at Y, one of X,Y for each of 5,7,6,8. The counts at Y balance. Choose the smallest available diagonal mask at every block other than X for each specified state. The [local check](../code/crossing/sequence.py) verifies the seven patterns directly against the two physical output sets. Since both advancing arcs are used exactly on the active terms, the module lists fit together. Sum the resulting real common bases for the target. This initial membership witness need not supply independence.

At the lifted target every module omits C arcs 23,28 and D arcs 14,16. These give a zero in both traversal classes of each physical cycle. The block counts of the real target, after subtracting the baseline ranks times k, determine the incidence images of the two flow vectors. On each cycle the kernel is the line of traversal signs, so changing a flow without changing that image would make a zero negative in one class. Thus the two nonnegative transfer totals are unique. The diagonal totals follow by subtracting active physical head totals from real totals. The star turns are read from their multiple-arc sides. Equivalently, on any support at these means the zero arcs stay absent, so even signed zero data force zero transfer and diagonal totals.

Apply §1 to the rounded X caps with all h of them omitted, using the JU/JS star assembly and the tagged covers as in [JV §4](crossing_REPORT.md#4-consequences-for-private-choices-networks-and-icp-proved). All supplied tight totals at the positive representation are integers. The recovery at zero is valid on the real projection by the preceding uniqueness argument. We obtain an independent integer representation of the target in the original intersection and hence in the unchanged intersection after descent. ∎

**EXACT checks.** [sequence.py](../code/crossing/sequence.py) verifies both rows, the alternative mask sums, the routes and all caps against the full facet list for h = 3,4,8,16,40. The [log](../code/crossing/sequence.txt) includes q = 40 at mass 584,144,228. The formula above proves the assertion for all h without expanding a list of that length.
