# Pair G admits adaptive coordinate choices

## Summary

- **COMPUTER-ASSISTED, Theorem JA.** [Pair G of JF](marked_REPORT.md#4-split-rigid-examples-exact) has a weak unimodular cover (WUC), hence affine ICP in every degree. Its two matroids are connected split-rigid non-gammoid SBO matroids of rank six and corank seven. Neither has a nontrivial product separation. There are 1,086 common bases and the intersection has dimension twelve.
- **PROVED mechanism.** Choose one bit of the current target. Represent the entire mass of its one-state by at most two common bases. In the two-base case recover the weights using a slack differing by one. Recurse on the zero-state, which may be a nonmatroid family. For G the bit at every step can be an original coordinate or its complement.
- **EXACT.** At an explicit point of degree 54, representing the unique least frequent varying bit requires at least three bases, even over the reals. A different bit works with two. The complete eight-base decomposition is saturated.
- **LIMIT.** [Theorem JP+](prefix_REPORT.md) subsequently ruled out any uniform bound on the number of representatives of one coordinate state for arbitrary SBO pairs. The [nine-label obstruction](marked_REPORT.md#5-a-limitation-of-fixed-affine-labels-proved-with-exact-input-g) still holds. It concerns a fixed list leaving matroid families at every state. Here the choices depend on the target, and we only need specific representatives on one side of each step.

[Verification code and commands](../code/adaptive/README.md). This is an internal computational proof. G comes from the regenerated sample. There is no identification with any of the seven historical RR timeouts.

## 1. The adaptive criterion (PROVED)

Let Q be a binary polytope described by linear equations and integral affine inequalities g ≥ 0, including coordinate boxes. Work on the coordinate face obtained by fixing all constant bits of the target x. Thus the remaining bits are strictly fractional. Use the same letter g for the homogeneous form evaluated on total mass and coordinate sums.

For a varying coordinate choose z equal to that bit or its complement. Write a = z(x). A representation of x has mass a at z = 1. Seek one of the following choices on that side.

1. A vertex v with z(v) = 1 and g(x) ≥ a g(v) for every defining slack.
2. Vertices u,v with z(u) = z(v) = 1 and an integral valid slack h satisfying h(u) = h(v)+1. Require
```
t = h(x) − a h(v),           0 ≤ t ≤ a,
g(x) ≥ t g(u) + (a−t) g(v)   for every defining slack g.
```
An endpoint t = 0 or a uses just one vertex.

If such a choice is possible at every nonvertex point, Q has WUC. Indeed the remaining vector has mass 1−a and satisfies all the homogeneous equations and inequalities. Dividing by 1−a gives a point with z = 0 and the previous fixed bits unchanged. In case 2 it also has h = 0. Repeat on this point. Each step fixes a new bit, so the procedure terminates at a vertex. The proof uses the unit-difference calculation of [the earlier removal rules](ag23_REPORT.md). The additional requirement here is that the entire state at an original bit is removed at every step, even on boundary faces.

To verify saturation take arbitrary real coefficients on the resulting support with integral homogenized image. The value of z recovers the first removed mass integrally. In case 2 the positive part of the remainder lies on h = 0 by nonnegativity. The same formula for t recovers the first coefficient, and subtraction recovers the second. Subtract the removed contributions and continue. A zero image yields all coefficients zero, proving independence. Multiplying the original representation by any degree giving an integral image therefore gives affine ICP.

**Why a minimum bit is useful.** Let m be the smallest of the values of the varying bits and their complements. For z(x) = m the coordinate boxes impose no further tests, since at most m can be removed from either literal. For a remaining slack g let l be its minimum on vertices with z = 1. Any representation gives g(x) ≥ ml, so a candidate using only values equal to l passes automatically on this row. If a single eligible vertex achieves every such minimum it works throughout this region. For a different bit the proof checks the box constraints explicitly.

**Relation to the state-weight proof.** For a chosen bit the whole one-state could be represented by any feasible weights λ_v with total a and Σ λ_v g(v) ≤ g(x) on every row. These inequalities are exact because the residual belongs to the cone of the zero-state by its defining constraints. This replaces JF's sums of conditional matroid ranks. We only need a feasible support whose weights are recovered from rows vanishing on the residual. Cases 1 and 2 have determinant one in absolute value. No assumption of a matroid in either state, and no independence of an a priori local support, is needed.

## 2. Why the next bit matters (EXACT)

Use the original labels 0 through 12 and encode subsets by their binary masks. At degree 54 take
```
w = (50,20,37,14,39,26,28,28,0,54,28,0,0).
```
The unique smallest positive varying bit mass is 4, for omission of label 0. For a rank bound on mask S write g_S for its slack. The bounds on masks 7,1625,543,1601,5727 have ranks 2,4,4,3,5 respectively. Their scaled slacks are 1,3,2,2,0.

Every vertex of positive weight uses 9, omits 8,11,12 and saturates mask 5727. On those additionally omitting 0 one has
```
g_7 + g_1625 = 1,           g_543 + g_1601 = 1.
```
Indeed both unions are mask 5727 minus label 12, containing five selected elements. The intersections are {0} and {0,9}, with zero and one selected respectively. These identities also hold in the direct enumeration of the 20 eligible bases. All four slacks are nonnegative integers and hence binary on this state.

The eligible mass is four and each displayed pair of global slacks sums to four. By nonnegativity all four slacks must be supplied entirely by this state. Thus two of its binary marginals must be 1 and 2. On two bases of masses t and 4−t every binary marginal is in {0,t,4−t,4}. This set cannot contain both 1 and 2. Three bases suffice for this state, as verified by removing two copies of 622 and one each of 1638 and 1642 and checking the residual inequalities.

Instead choose **inclusion of label 3** with mass 14. Masks 619 and 634 have g_7 equal to 0 and 1. Their masses 13 and 1 work. The subsequent steps each use a single base, giving
```
w = 13·619 + 1·634 + 2·1638 + 1·630 + 3·723 + 8·629 + 1·1589 + 25·1685
```
where each mask on the right denotes its incidence vector. [example.py](../code/adaptive/example.py) derives these choices by integer enumeration, verifies each residual and checks index one by integer elimination. The example rules out always insisting on the smallest bit with at most two representatives. It does not rule out choosing another bit or using a larger support.

## 3. Covering all real targets of G (COMPUTER-ASSISTED)

**Theorem JA.** The criterion of §1 holds everywhere on G. If no coordinate is fixed at the target, *any* minimum bit can be used. On coordinate faces one may need to change the bit as in §2. In particular every face of G has WUC, by restricting the resulting representations to that face.

### Input and induction domains

The [input](../code/adaptive/input.py) uses the explicit G record of [JF](../code/marked/seeds.json). The JF checks were rerun, including cyclic-flat completeness and the lower bound of nine. The separate strong ordering checker found zero failures on 932,295 and 946,000 unordered basis pairs of the partners. The 55 cyclic-flat inequalities, total six and boxes describe Q by the matroid base theorem and matroid intersection. All vertices in the proof come from the intersection of the two complete base lists.

The following details describe the exhaustive check in [cover.cpp](../code/adaptive/cover.cpp). For each coordinate, `visit` branches on fixed zero, fixed one or varying. Keep all vertices respecting the fixed bits. Discard empty lists and choices in which a bit declared varying has become constant, since further restrictions cannot restore variation. Every point belongs to the domain given by its own zero and one coordinates. No strictness is required on the other rank inequalities.

Let q be the number of varying positions, r the remaining base size. The cases r ≤ 1 or q−r ≤ 1 need no computation. At a nonvertex with r = 1 choose the inclusion of a smallest coordinate. Its one-state is a single vertex. Use complements for corank one. For each rank inequality delete the fixed bits, subtracting the number of selected fixed elements in the set from its bound. Remove bounds implied by boxes and total, retain only the tightest bound per set, and remove a bound on A of value b if a bound h on a different S satisfies h+|A−S| ≤ b. This follows from the boxes. Dependencies among the discarded bounds cannot cycle, since the bounds weakly decrease along a dependency and at equality the sets strictly increase. If no rank constraints remain any eligible vertex works at a minimum bit.

For each of the 2q possible minimum bits f consider the cone of scaled points with f of mass m > 0 and all varying coordinates and complements of mass at least m. Use variables m,t ≥ 0 and total k = 2m+t. Set the distinguished coordinate to m or m+t as required. Express each other coordinate except one as m plus a nonnegative variable and determine the final coordinate by total rk. Impose both lower bounds on every coordinate and all remaining rank rows. This parametrizes the entire cone up to scaling, including minimum ties. Before any search, if an eligible vertex simultaneously minimizes all remaining rank slacks on the eligible list, the minimum-bit argument of §1 discharges the whole cone.

### Finite covering and arithmetic

At a feasible sample `Sector::find` proposes a witness by trying a single and a pair at f, then a single and a pair at other coordinate bits. A missed candidate can cause a failed run only. Acceptance uses `Sector::region`, which rebuilds the homogeneous inequalities from the proposed indices. It checks eligibility, the unit difference for a pair, both coefficient signs and the residual inequalities of §1. It drops identically satisfied rows and uses the minimum-bit shortcuts only when z = f.

For the resulting conjunction of linear tests A_j ≥ 0, the search recurses on each possible *first* failure, keeping the preceding tests and adding −A_j > 0. The region satisfying every test has the displayed removal. Each strict homogeneous inequality, including m > 0, is implemented with right-hand side 1. This preserves feasibility at every node because any solution to the finite strict system can be multiplied by a common sufficiently large positive number. In particular, failures with arbitrarily small positive margins are covered. This is a covering proof over the reals, without a denominator bound.

An incremental dictionary handles nonnegative variables and slacks. Every rejection is separately checked as a linear contradiction in the **original node variables**. The code stores the affine form of each nonnegative variable or slack separately from the pivot tableau, only swapping the forms as variables enter and leave. At rejection it verifies coefficient by coefficient a positive denominator times a basic form plus a nonnegative integer combination of nonbasic forms equal to a strictly negative constant. Thus an incorrect feasible sample cannot certify an empty region. All divisions in fraction-free pivots are tested for exactness. Stored pivot entries and evaluated slack numerators have magnitude below 2⁵⁰ with checks. Products and accumulation for row updates and the contradiction check use signed 128-bit intermediates. The small test coefficients are bounded by 100,000, and base slacks by 13. The run requires assertions. Exceeding a size, iteration or depth limit stops the proof.

### Results and controls

| Ordering | Coordinate faces examined after small-rank cases | Minimum-bit domains | Search nodes | Single at f | Pair at f | Other single | Other pair | Uncovered |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [Original](../code/adaptive/ordinary.txt) | 367394 | 4045120 | 27431991 | 3530890 | 858897 | 94383 | 718 | 0 |
| [Reversed](../code/adaptive/reversed.txt) | 367394 | 4045120 | 30610163 | 3579866 | 881224 | 156679 | 752 | 0 |

The choice counts describe the proof search. Regions can overlap and several choices may work. Automatic cases bypass the search. For q = 13 there are 26 minimum-bit domains, and neither run needs an alternate bit there. The second run reverses all element labels and changes the search order. This checks reproducibility using the same program. Independent verification of the full cover remains desirable. Both runs use only the coordinate rules. The §1 induction now proves the theorem. ∎

**Controls and limitations.** On M(K₄) against opposite pairs the checker fails in all twelve full-support minimum-bit domains at the all-half point. The proof uses the complete common-base inequalities and an exhaustive cover, neither of which follows just from IDP as in the ten-vertex control. The older general-purpose `peelp` run on G did not supply a completed proof within its time budget. No inference depends on that run. Restricting the alternate move to a single vertex also left uncovered regions, motivating the second pair search. The later [prefix construction](prefix_REPORT.md) precludes this coordinate move at some interior points even though WUC holds there.
