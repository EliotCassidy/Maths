# Arbitrarily many stars at one exceptional node

## Summary

- **COMPUTER-ASSISTED, Theorem 52.** All three induction steps left in [Theorem 32](forest_REPORT.md) close. One exceptional SBO node may have arbitrarily many stars, independently oriented, with nonnegative gaps across groups and compatible circuit-hyperplanes. Among Proposition 17 partners the common-base polytope has WUC and affine ICP in every degree.
- **PROVED, transfer lemma (§5).** A coloop and loop of the relaxed trace matroid can force a family of vertices on the other side of a literal. The lemma works in arbitrary rank without a row hypothesis.
- **EXACT.** [Replay and counts](../code/multistar/README.md). Linear separations are checked on every column with unbounded integers. These are internal research results.
- **OPEN.** Unrestricted Conjecture N and the general SBO conjecture. The proof uses the shape of the rows and compatibility across groups.

## 1. Statement and reduction

Use [Theorem C presentations](coning_REPORT.md#2-presentations) with all nodes except one satisfying [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes). The exceptional node N is SBO of rank r on E, with n = r+q points. Suppose the box, rank equation and rows y(S) ≤ a_S describe B(N). Partition these rows as follows.

* An ordinary group is a single r-set of capacity r−1.
* A forward star has a center C of size r−1 and capacity r−2. Its leaves are sets C ∪ M of capacity r−1 for disjoint two-element marks M outside C.
* A reverse star is dual, with a center of size r+1 and capacity r−1 and leaves of size r−1 and capacity r−2 obtained by omitting disjoint pairs. Either orientation permits zero leaves.

Require a_S + a_T − r ≥ |S ∩ T| across groups. **Theorem 52** gives WUC and hence affine ICP for all these presentations. The number of groups, their individual sizes and the rank are unrestricted.

Continue the induction of [Theorems 31–32](forest_REPORT.md), referred to below as F with section numbers. In particular use F §§1,10 for coordinate restrictions, tight faces and the finite cases through nine points. It suffices to do the interior step at (r,q) equal up to duality to (4,6), (5,5) and (5,6). We work at the lifted target x. Write s for the least positive literal value, attained by g. All exceptional coordinates are between s and 1−s. Keep the faces at x of the other nodes, relaxing N to the rank slice. The g = 1 traces on E are the bases of a matroid P. Call a trace allowed if it satisfies N. An allowed P-base lifts to a vertex of the original face.

Assume all induction steps fail. Recall from F §§2–4 that at an allowed P-base v there is a blocking row S of height at least two, where

    f_S(v) = a_S − v(S),      δ_S = a_S − x(S),      s f_S(v) > δ_S.

All blockers there belong to one group, its color. At two different colors some blocker on each side drops by at least two toward the other trace. Adjacent allowed P-bases thus have the same color. Every forbidden r-set violates exactly one group, its label. Adjacent forbidden sets have the same label. Here adjacent means differing by one exchange.

By F §§3,8 (last paragraph),9 we can take a **special** color A with a chosen blocker J at v of height b ≥ 3. Indeed the sole low case is excluded in §9, and the argument when only ordinary minima are high in §8 works for any number of groups. In the forward orientation of A the choice minimizes center slack in A. The center is J or it is safe on that level and J is a blocking leaf minimized there among traces blocked by J. All A rows have positive slack at v. For the actual center c we will use the following necessary test on every trace u of color A, also after complementation.

    f_c(v) ≥ 2,    f_c(u) ≥ f_c(v),
    f_c(u) = f_c(v)  implies  f_J(u) ≠ b−1.                    (1)

For the last test when J is a leaf, changing leaf at the same minimum level would require a drop of at least two by F §2, while retaining J contradicts its minimality.

An edge x₀ → y at v means that the exchange gives another P-base. Edges gaining J are improving. Their singles are forbidden. There is a matching of b such edges, denoted i = Xᵢ → Zᵢ. We use the following conclusions of F §4.

1. Each label occurs at most twice on the matching. Edges sharing an endpoint have the same label if both singles are forbidden. The matched exchanges give a cube of P-bases.
2. Every matched double of different labels is allowed and all have a common color B distinct from A. The same holds for any improving edge paired with a matched one of different label. Indeed a disjoint additional edge extends the matching. Otherwise the double is adjacent to a corresponding matched double.
3. For each such double a witness K in B loses a point on both edges and blocks at the double. Consequently

       δ_K < s d_K,       d_K = f_K(v)+2,      b+d_K ≥ n−5.    (2)

   The last bound is F §2, weakened by one for ordinary B.

## 2. Ordinary second color by hand

If B is ordinary with row K, F §5 gives r = q = 5 and b+d_K = 6. Every improving edge loses K. Indeed it pairs with a different matched label. Thus K contains all b sources and misses all b targets. Complement if necessary so J is small. Then b = 3, v misses J, and K consists of the sources and the two unmatched absent points.

There must be a J-neutral edge e gaining K. Otherwise every edge at v has nonpositive combined gain on J,K, so F §7 gives combined gain at most 2(1−s), whereas the two blockers give strictly more than 6(1−s)−2 ≥ 2(1−s). The source of e is outside K and cannot reach any matched target. Its target is unmatched. Thus e extends the matching cube by uniqueness on the endpoints. Its single is allowed. Otherwise choose a differently labeled matched switch i and another matched j of label different from i. The allowed triple of F §4 connects the double e,i to i,j, forcing e to lose K.

By F §3 at least two of the three doubles e,i are forbidden. Choose two of them, e,i and e,j. If i,j have different labels, their translated triple e,i,j is allowed by adjacency to those two forbidden sets. If their label repeats, the nonswap case is excluded by F §6. In a swap i,j preserve all counts of their group. Thus e,i,j satisfies that group since e does, and no other group can be violated by adjacency to e,i. In either case i,j is an allowed B double, so e,i,j has color B as well. But it loses just one K point from v. This contradicts the required drop of two on the B side.

## 3. Enumerating partial lists

Orient the special group B forward, complementing all traces and rows if needed. The program [check.py](../code/multistar/check.py) runs both rank orders when unequal. Complementation preserves the slacks and turns g into the corresponding literal. Both sizes of J are tried. For size r−1 the upper bound on b is min(r−2,q−1), for size r+1 it is min(r−1,q−2), so b is three or four. Normalize v to the first r points, with the first b as sources and the first b absent points as corresponding targets. Membership in J on the rest is determined up to permutation by v(J) = a_J−b. Try every partition of the switches into label classes of sizes one and two, up to renaming and reordering.

Enumerate the complete B group G. Every matched target misses its center since every switch loses a B row. Test compatibility with J, feasibility of v and existence of witnesses as in (2). A forbidden switch of any other label must lose every tight B row at v by F (1), applied at its single. At most one matched single violates B. Indeed such a switch also loses a B row, and by F §8 it must be one of the two opposite transfers of marks of different pairs. Both together would give a swap double of color B without a witness.

For symmetry reduction record point membership vectors in the ordered rows of G. Record each label class as the sorted list of its ordered source-target vector pairs, then sort the classes. Sort the remaining vectors separately in the four bins determined by v and J. Minimize over leaf orders. Identical records give a permutation preserving the full marked data, since one can match classes, then pairs within classes, then individual unused points. No symmetry reduction of the later choices is needed.

For each matched label other than B enumerate just its **exact tight part** at v. This is a singleton or a star all of whose rows are tight. Indeed in forward orientation a nontight center permits at most one tight leaf by F (3), and the reverse case follows by complementing. A violation on a single must come from a tight row. Check the exact partition of violations and all cross gaps among the retained rows. Denote these parts by D and the list consisting of J, G and all the parts by R. Extra groups and extra rows of A are not assumed absent.

## 4. Bounding the edge set

Start with all possible exchanges at v. Keep all J-worsening exchanges. For a known violation at a single the label is determined by the tight parts. An unknown label can violate only if the edge loses every known tight row, by F (1). Discard improving edges that cannot be forbidden or lack (2) for some differently labeled matched switch. A second improving B violation is impossible if a matched B violation exists. Both would lose B rows, hence be disjoint opposite mark transfers. Together with a differently labeled matched edge they form a matching cube by F §4. The swap double again lacks a witness.

For a neutral exchange e = x₀ → y consider disjoint matched switches. When e is outside J, the relevant crossing is x₀ → Zᵢ. When inside J it is Xᵢ → y. Branch over all subsets of the still possible improving crossings as actually present. Let p contain the disjoint indices with crossing absent. Then e and the switches in p give a P-cube if e is an edge. On every subset of endpoints a different matching would need an alternating cycle. The matched switches alone have none, and all crossings involving e in one direction are absent. Use the fundamental circuit criterion of [Theorem 21 §7.2](mixedgap_REPORT.md#72-a-further-independent-switch).

* If e is forbidden, for each i in p of different label from e with another j in p of different label from i, require a witness for e,i. The triple e,i,j is allowed by F §4 and joins the double to i,j. If e and some i in p both violate B and p has another index j, this too is impossible. The other label differs from B, so the double e,j forces e to lose a B row. The resulting swap e,i is allowed and connected by that triple to i,j, contradicting the absence of a witness.
* If e is allowed, every i in p for which e loses all tight rows of its label gives an allowed double e,i by cancellation in F §6. By F §3 at most one such i is possible. If there is one, J must be a leaf. In the forward orientation its two added marks are y and Zᵢ, and in the reverse orientation the omitted pair is x₀ and Xᵢ. Check the resulting center against R outside A. Every index k outside p must have the label of i. Otherwise either k itself shares an endpoint with e or the postulated crossing does and has the label of k. Pair this improving edge with i. Its B double is adjacent to the A double e,i, impossible.

Keep e if any branch survives. Decisions for different extra edges need not be consistent at this stage. This computes a superset of the actual graph.

## 5. Columns and a transfer lemma

For a fixed graph on v and E−v let m(u) be the number of perfect matchings from v−u to u−v. Retain the column (u,1) if m(u) > 0 and (u,0) if a matching exists allowing one pair outside the graph. In both tests require that u satisfies R. The empty matching counts once. These are necessary tests for the actual traces by the [alternating path argument of Theorem 16 §3](nodecube_REPORT.md#3-exchange-with-the-exceptional-node-omitted). For g = 0 at most one path must be omitted. For m(u) = 1 the fundamental circuit criterion **forces** u to be a P-base when the graph is exact, regardless of satisfaction of R.

**Transfer lemma.** In this relaxed trace construction let a be a coloop and z a loop of P. Suppose some g = 0 lift has trace missing a and containing z. Then every P-base u, including a forbidden one, gives a relaxed g = 0 lift of u−a+z. Whenever that trace satisfies N, it gives a vertex of the original face.

**Proof.** Join a relaxed lift of u at g = 1 to the given g = 0 lift by the same strong orderings on the opposite side and on the remaining nodes of this side. The differences in the traces are paired by disjoint paths. All paths except possibly one can be switched individually or together without changing g on either side. A path removing a from u cannot be among them since a is a coloop of P. Neither can the path adding z, since z is a loop. Therefore these are the same exceptional path. On the g = 0 side switch all the other paths. The trace now agrees with u except for that pair. The relaxed face constraints are preserved, and satisfaction of N restores the original ones. ∎

Both the statement and the proof allow g to be a literal of the exceptional node. Isolated selected and absent points in the exact graph give coloops and loops respectively, by basis exchange and fundamental circuits.

**Simultaneous tight sets, arbitrary rank.** More generally let u be a P-base and let S₁,…,Sₖ, k ≥ 1, all be tight there, so u(Sᵢ) = r_P(Sᵢ). Suppose a g = 0 lift has trace t exceeding every one of these ranks. Then there are

    a ∈ (u−t) − ⋃ Sᵢ,      z ∈ (t−u) ∩ ⋂ Sᵢ

such that u−a+z has a relaxed g = 0 lift. In particular every excess is one. Indeed every nonexceptional path from u toward t gives an individual P exchange, so it gains on none of the tight sets. The unique exceptional path must gain on every set. This forces the two displayed memberships, and switching all other paths from t proves the claim. Taking the sets {z} and E−{a} for a loop z and coloop a recovers the first version.

A sufficient test for the existence of such a t in the representation is

    Σᵢ (x(Sᵢ) − r_P(Sᵢ)) > (k−1)(1−s).

In fact the total excess is nonpositive on g = 1. On g = 0 each excess is at most one by the one-exchange bound, so the total is at most k−1 unless all excesses are positive. As a consequence, if the displayed strict inequality holds, the sets have a common point outside u and their union misses a point of u. The computation below uses only the loop and coloop version and tests existence by linear separation.

## 6. Exact elimination

For each matched double of different labels choose a witness as in (2), keeping the union of the choices. In any representation of x by original vertices, take the weights of their columns (u,g). These are nonnegative, sum to one and have mean g equal to s. Thus the following column functions must have nonnegative mean for every point e, and strictly positive mean in the last two lines.

    uₑ − g,      1 − uₑ − g
    b g − f_J(u)
    d_K g − f_K(u)      for every selected K.

A certificate is a nonnegative integer combination using at least one strict inequality with positive coefficient and evaluating to at most zero on **every** retained column. This rules out the proposed representation. The C++ routine proposes coefficients and Python independently rebuilds the combined affine form and checks all signs with arbitrary precision. No use is made of a numerical feasibility answer.

First test the graph bound. When this fails to give a separation, branch over all subgraphs retaining the matching. A certificate on one subgraph prunes all further deletions since they can only remove columns. For every graph without a certificate, considered as the exact graph, apply the following tests.

**Forced adjacency.** Complete all groups of D in every way preserving precisely the specified tight parts. To see the enumeration, try each orientation. If the center is specified it is unique. Otherwise obtain it from a specified leaf by adding or removing two points, requiring positive center slack. Test the prescribed mark pairs for disjointness and append any disjoint further pairs on the remaining points with strictly positive leaf slack. Check compatibility across completed groups, with G and with J. A singleton ordinary row needs no extension.

Among traces with m(u) = 1 take those satisfying all these completed groups and G and tight on at least one of their rows. They are allowed in every further completion. Indeed all other groups follow automatically on a tight row by F (1). From v follow all single exchanges through this set. Every reached trace has color A. Reject if a matched different-label double is reached. For each possible center of A, either J or obtained from J by adding or removing a pair, require compatibility with the completed groups and G and test (1) on the reached traces. Failure for every completion and center rules out the graph.

**Transfer test.** When this last check leaves a possibility we return to the partial data R, independent of the completion and center. Find an isolated a in v and isolated z outside v. Certify the same system after excluding every column missing a and containing z. Thus the original representation must include such a column, necessarily at g = 0. For a trace u with m(u) = 1 take w = u−a+z satisfying R and tight on a row of G. Since G is complete, w satisfies N. The lemma forces a vertex at w.

On its removal ray there must be a row T of height h = f_T(w) ≥ 2 with

    δ_T < h xₑ       for every e in w,
    δ_T < h (1−xₑ)   for every e outside w.                     (3)

Otherwise a height-one event occurs no later than any higher exceptional event. This is [Proposition 8](y8pair_REPORT.md#1-all-bases-of-a-representation-are-bad), with [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes) handling any earlier partner stop on the ray. This argument uses a vertex of the face, so w need not occur with positive weight in the chosen representation.

Try all possible rows T. Include R, every row of the three allowed sizes compatible with all of R, and every row in any star extending J or a part of D compatibly with the other retained groups. In this last enumeration even the requirement on tight parts is dropped. These alternatives cover all groups because G is complete. For each T of height at least two, add the strict column inequalities from (3), with uₑ or 1−uₑ in place of its mean, and obtain an integer certificate. This eliminates the graph without using any particular completion.

## 7. Verification and scope

The [recorded run](../code/multistar/results.txt) counts partial lists with a distinguished matching, then systems after choosing witnesses. These are local configurations, not counts of matroids. The ranks are in the orientation of B.

| n | r | Lists | Systems | Systems needing refinement | Graph cases closed by components | By transfer | Integer certificates |
|---|---|---|---|---|---|---|---|
| 10 | 4 | 62 | 94 | 0 | 0 | 0 | 94 |
| 10 | 6 | 33 | 33 | 0 | 0 | 0 | 33 |
| 10 | 5 | 309 | 465 | 30 | 373 | 14 | 942 |
| 11 | 5 | 9,850 | 13,514 | 449 | 23,921 | 0 | 28,691 |
| 11 | 6 | 6,127 | 9,337 | 275 | 15,250 | 0 | 17,147 |

For example, one of the fourteen cases has v = 01234, J = 456789, G with center 0148 and leaves 012489 and 013478, and a reverse tight part with center 012356 and leaves 1235 and 0236. The matched edges are 0 → 5, 1 → 6, 2 → 7, and the only other edge in this graph is 4 → 8. The forced P-base 01347 violates 013478. The coloop 3 and loop 9 instead give 01479 at g = 0, tight on 0148 and satisfying both leaves. The transfer test uses the height-one coordinate events of this new vertex.

The replay also checks the tight-part enumeration by independently constructing full groups through partial matchings and comparing all completions before imposing cross gaps. All induction cases close, proving Theorem 52. ∎

**Controls and limitations.** Strong orderability is used outside N in the path argument and inside N in the exclusion of alternating forbidden corners in F §4. The latter fails for M(K₄) against opposite pairs. C10P fails the projection condition of [Lemma H](alln_REPORT.md). This proof imposes no hub or network structure, but it does not supply the required rows for arbitrary SBO nodes. In particular the [paired reduction of Theorem 15](nodecube_REPORT.md#1-theorem-15) does not give such a description. For general tight sets the exceptional path can depend on u, and its resulting trace can violate N.
