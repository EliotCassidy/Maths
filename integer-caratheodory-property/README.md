# Integer Carathéodory for rooted trees and common matroid bases

Research report • Updated 27 December 2026

**Rooted arborescences admit an affirmative proof.** The unrestricted two-matroid assertion fails on six elements. The question actually posed for two strongly base orderable matroids remains unresolved in this investigation. The arguments here are research drafts. They have been checked internally and have not undergone outside peer review. No priority claim is made.

| Formulation | Outcome | Evidence |
|---|---|---|
| Rooted spanning arborescences, all finite digraphs and all dilations | Yes | [Direct constructive proof](theory/branchings.md) and [short argument combining published results](theory/short_proof.md) |
| Regular unimodular triangulation for rooted arborescences | Further affirmative argument | [Fixed decision order and lifting](theory/triangulation.md) |
| Arbitrary matroids, either base or independent-set polytopes | No, already at degree two | [Classical four-vertex obstruction and exact enumeration](matroids/README.md) |
| Strongly base orderable pairs, common bases | Through degree eleven in every rank. All degrees on faces of dimension at most six or ground sets of size at most eight. General case unresolved here | [Degree bound](higher/README.md), [dimension six, all degrees](sbo-icp-session/subagents/alln_REPORT.md), [all degrees through dimension five](higher/dimension_five.md) and [seven-element proof](matroids/seven_elements.md) |
| Strongly base orderable pairs on at most eight elements | All degrees, every rank. Computer-assisted draft, checked internally | [Eight-element proof](matroids/eight_elements.md) |
| Two strongly base orderable matroids of rank at most three, or both of corank at most three | All degrees, with arbitrary parallel classes. Computer-assisted draft, checked internally | [Rank-three proof](matroids/rank_three.md), which uses the [simple case](matroids/simple_rank_three.md) |
| One gammoid and one strongly base orderable matroid | All degrees for rank or corank at most three, and extensions by 2-sums with gammoids | [Matching proof](matroids/rank_three_network.md) and [reductions](matroids/two_networks.md) |
| Binary IDP polytopes with affine circuits of size at most six | Yes in every degree | [Proof draft](higher/short_circuits.md) and [verification script](higher/short_circuits.py) |
| Direct sum or 2-sum of two arbitrary rank-three SBO matroids, including cross-block parallel classes, against a capacity-one partition | All degrees, every partition of matching rank, including all crossing patterns for two copies of AG(2,3) | [Computer-assisted proof](sbo-icp-session/subagents/multi_REPORT.md) and [checks](sbo-icp-session/code/multi/README.md) |
| More rank-three SBO summands against capacity-one partitions | Iterative elimination of summands meeting at most four current blocks, even with arbitrary parallel classes, down to a covered remainder | [Reduction and example](sbo-icp-session/subagents/four_REPORT.md) |
| Direct sums of SBO matroids of rank or corank at most three against a gammoid | All degrees under a recursive rank test. Includes three affine planes sharing five partition blocks | [Hall cut proof](sbo-icp-session/subagents/onechoice_REPORT.md) and [checks](sbo-icp-session/code/onechoice/README.md) |
| Two or three rank-three SBO summands against a gammoid | All degrees without a rank test for two. One passing cut suffices for three, including arbitrary partition capacities with at most three blocks crossing one summand. For unrestricted triples a [minimal failure needs at least four critical lines](sbo-icp-session/subagents/trinet_REPORT.md). A [demand bound and forbidden pattern](sbo-icp-session/subagents/double_REPORT.md) restrict four lines. General triples remain open | [Theorem TN](sbo-icp-session/subagents/twonet_REPORT.md) and [exact checks](sbo-icp-session/code/twonet/README.md) |
| One SBO core of rank or corank at most three per partner with gammoid attachments by direct sums and 2-sums | All degrees without the earlier rank and overlap bounds. Both partners can be connected non-gammoids | [Theorem TF](sbo-icp-session/subagents/facing_REPORT.md), [18-element example](sbo-icp-session/code/facing/README.md) and [earlier H2 criterion](sbo-icp-session/subagents/opposite_REPORT.md) |
| Arbitrary matroids with disjoint interchangeable sets, one per partner, leaving at most two other elements | All degrees, every rank and corank. Includes connected non-gammoid SBO pairs with no shared product cut and incompatible independent local supports | [Theorem J](sbo-icp-session/subagents/histogram_REPORT.md) and [exact checks](sbo-icp-session/code/histogram/README.md) |
| Two SBO matroids with disjoint interchangeable sets leaving at most three elements | All degrees, every rank and corank. Exclusion of an $M(K_4)$ minor in both partners suffices. A 13-element example requires care in choosing the state weights | [Theorem J5](sbo-icp-session/subagents/fivelabel_REPORT.md) and [exact example](sbo-icp-session/code/histogram/five.py) |
| Common bases with three or four marked elements passing the edge and conditional rank tests | All degrees without interchangeable sets. Six split-rigid pairs pass. A seventh requires at least nine fixed affine labels for a reduction to matroid fibres by simultaneous rounding | [Theorem JF and obstruction](sbo-icp-session/subagents/marked_REPORT.md), [inputs and checks](sbo-icp-session/code/marked/README.md) |
| Split-rigid pair G, rank six and corank seven, with the nine-label obstruction | All degrees by adaptive coordinate choices. The residual family may be a matroid intersection. Computer-assisted proof | [Theorem JA](sbo-icp-session/subagents/adaptive_REPORT.md) and [exact checks](sbo-icp-session/code/adaptive/README.md) |
| Adaptive coordinate choices on arbitrary SBO pairs | No uniform bound on the number of bases for one state, even in the interior for connected non-gammoids without a common product cut. A matching lift proves WUC for the examples. General SBO pairs remain open | [JP, JP+ and JL](sbo-icp-session/subagents/prefix_REPORT.md) and [two exact checks of the point](sbo-icp-session/code/prefix/README.md) |
| Two trees of 2-sums with compatible directed paths and local matching covers | All degrees. Includes connected split-rigid pairs on 9t elements of rank 4t for every even t ≥ 4, with both partners non-gammoid and no common product cut. A single lift by matching edge bits needs unbounded resources in the sense of JX. General SBO pairs remain open | [JR, JR+ and JX](sbo-icp-session/subagents/routing_REPORT.md) and [verification](sbo-icp-session/code/routing/README.md) |
| Two transfer systems with one return arc and local matching covers | All degrees. Includes connected split-rigid non-gammoid SBO pairs with no nontrivial product separation in either partner for every even t ≥ 8. Rank 4t, corank 5t and dimension 9t−1. The split-rigid representatives exist by descent preserving all common bases. General SBO pairs remain open | [JC and JC+](sbo-icp-session/subagents/cycle_REPORT.md) and [verification](sbo-icp-session/code/cycle/README.md) |
| Simultaneous paths through transfer systems | A cut test allows arbitrarily many return arcs. A second construction allows two visits to each of h shared blocks, with all 2h returns active. All degrees for split-rigid non-gammoid SBO pairs on 81h elements of rank 36h without individual product cuts. Arbitrary remaining matching problems are open | [JS, JS2 and JS+](sbo-icp-session/subagents/switch_REPORT.md) and [verification](sbo-icp-session/code/switch/README.md) |
| Two return arcs and multiple shared blocks | All degrees for rings passing a six-state test, with arbitrary binary flow connectors between stages. Includes split-rigid non-gammoid SBO pairs of rank 36h with two paths through all h shared blocks and no individual product cuts. General two-return networks remain open | [JT and JT+](sbo-icp-session/subagents/lanes_REPORT.md) and [verification](sbo-icp-session/code/lanes/README.md) |
| Sparse paving pairs, common bases | Yes in every degree for arbitrary rank and corank | [Finite certificates](matroids/README.md) and [proof by induction](matroids/extension.md) |

The [SBO research notes](sbo-icp-session/README.md) include all-degree reductions and exact checks. The new two-summand theorem resolves the three MS-AG timeouts, bringing the onesided list to 225 of 232 covered pairs. Seven RR cases remain undecided. A [three-block example](sbo-icp-session/subagents/oct_REPORT.md) shows that matching independent local supports can fail even when a saturated simplex exists globally.

See the [initial plan and execution record](RESEARCH_PLAN.md) and [literature review](LITERATURE.md), including source scope and three recent AI-assisted proof methods.

## What was proved

For these 0–1 polytopes, affine ICP asks for every integral $w\in kP$ to have
$$
  (k,w)=\sum_i m_i(1,v_i),\quad m_i\in\mathbb Z_{>0},
$$
with linearly independent columns $(1,v_i)$. Dropping independence gives IDP. The [2012 paper, Questions 1 and 2](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/gijswijt%2Bregts.pdf#page=8) specifies **base** polytopes of **strongly base orderable** matroids for the first question. This means that for each pair of bases of either individual matroid there is a bijection between them allowing every subset to be exchanged with its image while retaining two bases.

### 1. Why the branching proof works

Treat unfinished trees as labelled forests. Each label has a root set and an integer demand. Grow one label along an arc for the maximum amount permitted by the label demand, the arc capacity and the cut slacks. Uncrossing tight cuts proves some positive move exists.

The crucial step comes when the move stops at a cut. That cut is now tight in the residual packing, so every residual forest attains its own lower bound there. Restoring the arc raises the cut count by one exactly for the forests that took this move. Subtracting the old label-dependent lower bound from the restored cut count recovers the indicator of the new label. The other stopping conditions recover it from an arc or the original label. These integer row operations compose to an integer left inverse for the final matrix of positive columns. This proves independence and integrality simultaneously.

A separate route uses the packing bound $m-n+2$ for a complete rooted digraph, where it equals the column rank. A congruence-preserving perturbation turns a uniform rank bound into independent support. This explains why the older support literature matters even when an abstract does not mention affine independence.

### 2. Why the unrestricted intersection fails

Take the graphic matroid of $K_4$ and the partition matroid allowing one edge from each pair of opposite edges. Their common bases are exactly the four stars. The average star is $\mathbf1/2$, yet two stars always share an edge. Total size forces any degree-two decomposition of $\mathbf1$ into independent sets to use two bases. This gives a degree-two Hilbert basis element in the ambient lattice and rules out IDP. The graphic matroid fails strong base orderability.

### 3. What remains for the restricted question

The [degree-eight argument](low_degree.md) applies to every 0–1 IDP polytope. In a minimum-support decomposition, any subset of distinct columns summing to zero modulo two must contain at least half repeated columns. Otherwise halving its sum, decomposing by IDP and doubling again saves support. Classifying the remaining small circuits and reapplying minimality after a tie proves the result.

The [degree-ten proof](higher/README.md) extends this argument using Hamming distance, four-dimensional cube projections and exact tests of related decompositions. For a failure at any degree, the minimum number $s$ of distinct vertices must satisfy $7\le s\le k-3$. At degree eleven, [iterated IDP splits](higher/eleven/README.md) exclude all ten seven-vertex patterns. The remaining case has eight vertices of homogenized rank seven. The [final verification](higher/eleven/finish.md) eliminates all 63 candidate profiles for a maximizing decomposition. This proves affine ICP through $k=11$ for every binary IDP polytope.

For common-base intersections with IDP, a [separate proof](higher/dimension_five.md) covers every degree on faces of affine dimension at most five, as well as products and compatible 2-sums of covered pairs. It uses a restriction on the facet normals of coordinate projections. A [degree-20 binary IDP obstruction](higher/binary_obstruction.py) violates that restriction in every binary coordinate chart.

The earlier [six-dimensional computation](higher/dimension_six.md) covers degrees through fifteen on faces of dimension at most six using fractional endpoints and integer decompositions of lattice points in small parallelepipeds. The subsequent [Theorem D6](sbo-icp-session/subagents/alln_REPORT.md) covers every degree on those faces. For arbitrary dimension at degree twelve, the [remaining cases](higher/twelve/README.md) have minimum support eight or nine. Reusing an IDP split twice rules out both final seven-vertex profiles. At eight the homogenized rank must be seven, with 1,091 candidate profiles for a maximizer. At nine a minimum support maximizing mixed coordinates must have homogenized rank eight.

The [seven-element reduction](matroids/seven_elements.md) checks 786,048 representative pairs and proves ICP in every degree for strongly base orderable pairs on at most seven elements. The [projection argument](higher/projections.md) gives another restriction in all dimensions. In a smallest-dimensional failing face, projecting away any one coordinate of an injective chart must produce two incomparable projected endpoint faces at the target.

An alternative [all-degree criterion in dimension six](higher/projections.md#dimension-six-reduces-to-a-finite-test-on-five-dimensional-cells) uses a projection along one coordinate. Intersect each projected upper facet with each projected lower facet. It suffices that all full-dimensional intersections have integral vertices and ordinary integer decomposition through degree five. Whether enough projections satisfy this test is unresolved.

An [all-degree argument](higher/short_circuits.md) proves affine ICP for binary IDP polytopes in which every affine circuit of vertices has size at most six. This gives another sufficient condition for strongly base orderable pairs. Even two identical partition matroids can exceed this circuit bound.

For an arbitrary strongly base orderable pair, a smallest-degree counterexample must therefore have $k\ge12$, rank and corank at least four, and at least nine ground elements. The smallest face containing its normalized target must have dimension at least six, and at least seven if $12\le k\le15$. It must also have **no integer endpoint** of the following kind. For a common base vector $v$, maximize $a\in[0,k]$ subject to $w-av\in(k-a)P$. If the maximum is a positive integer less than $k$, the residual lies on a defining hyperplane excluding $v$. Apply smaller-degree ICP to the residual. Its positive vertices lie on that hyperplane, so adjoining $v$ preserves independence. An endpoint $k$ is trivial. In particular every nonzero slack of an integer valid inequality scaled to $(k,w)$ must be at least two. Indeed slack one forces exactly one summand of slack one in any IDP decomposition and gives an endpoint of one.

The unresolved step is to force an independent decomposition when all positive endpoints are fractional. Strong exchange bijections for individual matroids need not agree. The proof for branchings uses a cut invariant that distinguishes every split class, and the same invariant has not been supplied for arbitrary simultaneous exchanges. A [coordinate split](higher/splitting.md) gives another restriction. Every varying coordinate must have a feasible split polytope containing integer points but no integer vertex. The proof also gives an all-degree criterion for [paving pairs with a suitable deletion order](higher/splitting.md#an-application-to-paving-pairs).

### 4. All degrees for sparse paving pairs

The [inductive proof](matroids/extension.md) covers arbitrary rank and corank without an orderability assumption. The difficult case has rank and corank differing by one. When one base cannot be peeled with the desired multiplicity, distribute that multiplicity between adjacent bases. A tight forbidden-set inequality in the residual distinguishes the two bases, preserving affine independence. The proof uses a [finite triangulation certificate](matroids/README.md#rank-three-on-seven-elements) for the seven-element case.

### 5. All degrees with one gammoid and a rank-three partner

The [network proof](matroids/rank_three_network.md) keeps the edge counts of a bipartite matching representation. It removes points on at most one long line of the strongly base orderable matroid. After this reduction, a matching can miss at most one of the lines whose inequalities could obstruct the next step. An alternating path gives a second matching when needed. A newly tight line distinguishes the two in an affine dependence.

The [two-sided version](matroids/two_networks.md) allows a gammoid factor of a 2-sum to be moved into the graph. It also shows why the general problem remains difficult. A path exchange may violate the matroid constraint at the other end. Even with a partition matroid, [splitting at the uniquely lightest coordinate](matroids/split_obstruction.md) can give an interval with only fractional endpoints. The example itself satisfies ICP.

### 6. Two rank-three matroids

The [simple rank-three argument](matroids/simple_rank_three.md) works even if neither partner is a gammoid. A line is critical when removing the intended number of copies of a base missing the line would violate its rank bound. With at most one critical line on each side, two incidence counts suffice to select the copies. With several critical lines on a side, their intersection and the two points outside their union restrict the possible choices.

The [general rank-three argument](matroids/rank_three.md) allows unrelated parallel classes. Let $m$ be the smallest element weight or unused class capacity. A critical line can then be strong, meaning that it needs more than $m$ incidences. Two critical lines of one matroid leave exactly two elements outside their union, which limits their families to pairs, triangles, stars and stars with a transversal. In each case one base repeated $m$ times, or a mixture of two bases with a tight line distinguishing them, can be removed. Two finite residues are settled exactly, with rational unknowns for the weights and the degree. A [separate bound](matroids/paired_ports.md) applies to minimal failures in the more general matching model.

The restriction to rank three is used when bounding the number of classes outside two critical lines. Critical flats of higher rank have no such bound.

For rank four, the [eight-element theorem](matroids/eight_elements.md) supplies the base case by checking 815,527,357 labelled pairs with no bound on the degree. The [classification of two critical flats](matroids/rank_four.md) shows that on at least 20 elements critical flats of one matroid always meet modularly. If each matroid is a rank-three matroid plus a two-element class, [ICP holds](matroids/twin_classes.md) on every ground set. Up to ten elements this is an exact enumeration. Beyond that, a relaxation shows that one base through one of the two lightest elements can always be removed. Only nine-element pairs of this kind need two bases removed at once. For disjoint classes of [any size](matroids/large_classes.md), a smallest failure must have at most twelve elements outside the classes. A lemma limits each side to three heavy lines, and `z3` rules out all 703 resulting cases. This is not a finite reduction, since the classes stay unbounded. The remaining cases are open.

### 7. Search for a counterexample

[Random and adversarial searches](cover/README.md) for a point outside every unimodular simplex of common bases found none on 7 to 11 elements, including runs restricted to rank and corank at least four. This is bounded evidence only. The same note shows that replacing the matroids by transversal matroids with fewer bases cannot prove the general statement.

The [splitting search](splitting_search/README.md) tests the weakest coordinate-splitting statement: some split of the target has an integer vertex. No strongly base orderable failure was found, including pairs of nongammoid extensions of the Vámos matroid on nine elements. In adversarial climbs at most one coordinate of a target ever failed, while non-orderable controls failed at six of seven. Direct sums of the known obstruction give two failures. The same note proves two negative facts. Two transversal matroids on six elements already fall outside the Gijswijt–Regts box-integrality class. Gammoid covers cannot work for $AG(2,3)$, which extends the transversal obstruction above.

## Reproducible checks

Run from the repository root with Python 3.10+ and assertions enabled. All arithmetic relevant to certificates is integral. Standard-library code implements exact feasibility searches without an external solver, except for `rank_three_finite.py` and the checks on eight to ten elements, which need `z3-solver`, and `rank_three_search.py`, which needs `ortools`.

| Command | Checked result |
|---|---|
| `python3 integer-caratheodory-property/audit.py` | [15,293 distinct sums](audit.txt) of one to six rooted trees on four vertices and 500 seeded labelled-forest instances with parallel arcs. Checks reachability, indegrees, aggregate and the full matrix identity $LC=I$. |
| `python3 integer-caratheodory-property/theory/check_triangulation.py` | All 11,440 seven-element subsets of the 16 trees. Exactly 34 maximal lower simplices, all normalized volume one. |
| `python3 integer-caratheodory-property/higher/six.py` | [Six-column reduction](higher/six.txt) for all multiplicities. |
| `python3 integer-caratheodory-property/higher/seven.py` | [Degree ten](higher/seven.txt) with no surviving patterns. |
| `python3 integer-caratheodory-property/higher/seven.py --audit` | [Second degree-ten run](higher/audit-ten.txt) with modular ranks and fewer initial exclusions. |
| `python3 integer-caratheodory-property/higher/seven.py --degree 11` | [Ten intermediate profiles](higher/eleven.txt) consumed by the iterated split verifier. |
| `python3 integer-caratheodory-property/higher/eleven/splits.py` | [Excludes all ten profiles](higher/eleven/splits.txt) by successive degree-three and degree-two splits. |
| `python3 integer-caratheodory-property/higher/eleven/rank_six.py` | [Excludes rank six](higher/eleven/rank_six.txt) on eight distinct vertices. |
| `python3 integer-caratheodory-property/higher/eleven/eight.py` | [Search for remaining rank-seven profiles](higher/eleven/README.md), requires C++17 with 128-bit integer support. |
| `python3 integer-caratheodory-property/higher/eleven/triples.py` | [Additional triple tests](higher/eleven/triples.txt) on the 82 intermediate profiles, with the same compiler requirement. |
| `python3 integer-caratheodory-property/higher/eleven/finish.py` | [Excludes all 63 profiles](higher/eleven/finish.txt), with the same compiler requirement. |
| [C++17 dimension-six commands](higher/dimension_six.md#reproduction-and-audit) | [Degree twelve](higher/dimension_six_12.txt), [degree thirteen](higher/dimension_six_13.txt), [degree fourteen](higher/dimension_six_14.txt) and [degree fifteen](higher/dimension_six_15.txt) with no unresolved branch. |
| `python3 integer-caratheodory-property/higher/seven.py --degree 12` | [44 intermediate profiles](higher/twelve/seven.txt) on seven vertices. |
| `python3 integer-caratheodory-property/higher/twelve/reduce.py` | [Excludes all seven-vertex profiles](higher/twelve/reduce.txt) in arbitrary dimension. |
| `python3 integer-caratheodory-property/higher/twelve/maximize.py` | [1,091 necessary profiles](higher/twelve/maximize.txt) for a maximizer on eight vertices. Requires C++17 with 128-bit integer support. |
| [Degree-twelve rank checks](higher/twelve/README.md#reproduce-the-rank-tests) | [Eight vertices](higher/twelve/rank_six.txt) and [nine vertices](higher/twelve/nine.txt) in arbitrary dimension. |
| [C++17 reproduction commands](higher/dimension_five.md#exhaustiveness-and-result) | [43,609 states](higher/dimension_five.txt) in the all-degree dimension-five proof. |
| `python3 integer-caratheodory-property/higher/binary_obstruction.py` | [Checks IDP, failure at degree 20 and all five coordinate charts](higher/binary_obstruction.txt) for the comparison example. |
| `python3 integer-caratheodory-property/higher/short_circuits.py` | [All-degree short-circuit checks](higher/short_circuits.txt), used with `six.py`. |
| `python3 integer-caratheodory-property/circuits.py` | [All primitive coefficient patterns](circuits.txt) on at most six minimally dependent binary columns. |
| `sh integer-caratheodory-property/splitting_search/run.sh` | [Exact split certificates, the Gijswijt–Regts and $AG(2,3)$ checks, and shortened random runs](splitting_search/results.txt). Needs a C++17 compiler. |
| `python3 integer-caratheodory-property/matroids/paired_ports.py` | [Count vectors, contraction colors, arm partitions and 15,120 paired-port tests](matroids/paired_ports.txt). |
| `python3 integer-caratheodory-property/matroids/rank_three_check.py` | [Checks 1,056 local path pairings](matroids/rank_three_check.txt), the seven-element split example and its eleven-element extension. |
| `python3 integer-caratheodory-property/matroids/rank_three_finite.py` | [Finite part of the rank-three proof](matroids/rank_three_finite.txt), with no bound on the degree. Requires `z3-solver`. |
| `python3 integer-caratheodory-property/matroids/rank_three_search.py 50 222x222` | [Bounded end-to-end test](matroids/rank_three_search.txt) of the rank-three claim, not part of the proof. Requires `ortools`. |
| `integer-caratheodory-property/matroids/eight/run.sh` | [Eight-element proof](matroids/eight/results.txt) with controls, about two minutes on eight threads. Requires C++17 with 128-bit integers and `z3-solver`. |
| `integer-caratheodory-property/matroids/twin_classes/run.sh` | [Two-element classes](matroids/twin_classes/results.txt) with control, audit and the general case, about fifteen minutes on eight threads. Same requirements. |
| `integer-caratheodory-property/matroids/large_classes/run.sh` | [Classes of any size](matroids/large_classes/results.txt): all 703 cases, controls and concrete data, about twenty minutes on eight threads. Requires `z3-solver`. |
| [C++17 rank-four search](matroids/rank_four.md#which-targets-need-more-than-one-base) | [Time-limited search](matroids/rank_four_search.txt) for targets without a removable base. Evidence only. |
| [C++17 cover searches](cover/README.md) | [Time-limited searches](cover/results.txt) for uncovered points. Evidence only. |
| `python3 integer-caratheodory-property/matroids/seven_elements.py` | [Checks the reduction on seven elements](matroids/seven_elements.txt). The 43 exceptional pairs are covered by the next verifier. |
| `python3 integer-caratheodory-property/matroids/verify.py` | [Degree-two search and triangulation checks](matroids/results.txt) covering 15 pairings and 36 exceptional seven-element forbidden unions with 7,449 certified simplices. |
| [C++17 reproduction commands](trees/README.md) | 433,297,426 filtered weight matrices, including possible isomorphic repetitions. No unresolved case in the specified finite ranges. |

The tree search uses exact parent-choice feasibility with inductive reductions. It checks a sufficient peeling condition. The matroid search compares all points and sums at degree two for the indicated family. Neither enumerates arbitrary matroid pairs. The all-degree sparse paving result relies on verified triangulations and the written reduction. The all-degree branching proof is independent of every computation.
