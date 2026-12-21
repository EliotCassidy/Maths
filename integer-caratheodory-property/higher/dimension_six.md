# The six-dimensional case and a bound on the height of a residual

**Computer-assisted proof draft.** Let $P$ be an intersection of two matroid base polytopes with IDP. Consider integral $w\in kP$ for which the smallest face containing $w/k$ has dimension at most six. The computation below extends the [degree-eleven result](README.md) to **all $k\le15$** in this dimension range. The argument applies in particular to two strongly base orderable matroids, by [common-base IDP](README.md#result-and-scope).

We give the reduction for a first failure at an arbitrary degree, then specify the finite checks. All dimensions below are affine unless we speak of the rank of the columns $(1,v)$.

## Bounds for a first failure in any dimension

Restrict to a face under consideration and choose the smallest failing degree within that face. Let $F$ be the minimal face of the normalized target. We may work on $F$, since every summand of a point on a supporting hyperplane lies on that hyperplane. Project onto $d=\dim F$ coordinates preserving dimension. By the [integral fiber argument](projections.md) this is a lattice isomorphism on the respective affine hulls, including scaled integral points. The resulting full-dimensional binary polytope $Q$ has IDP, inherits the lower-degree assertions, and has [primitive facet normals](dimension_five.md#a-restriction-on-facets-in-any-dimension) in $\{0,1,-1\}^d$. Continue to write $w$ for the projected target. It is interior after division by $k$.

Let $s$ be minimum support size. Remove one summand from any IDP decomposition and apply lower-degree ICP to the remainder. Restoring that summand gives
$$
 7\le s\le \min(k-3,d+2),
$$
using also the [general support bounds](README.md#what-the-proof-excludes-in-every-degree). In particular $s\le8$ in dimension six, even when $k$ is large.

For **every** vertex $v$ of $Q$, let
$$
 \tau_v=\max\{a\in[0,k]:w-av\in(k-a)Q\}.
$$
This is positive by interiority. It is strictly less than $k$. It cannot be an integer. Indeed at the endpoint some facet excluding $v$ is tight on the residual. Lower-degree ICP on that face would extend independently by adjoining $v$.

Write a primitive facet as $n\cdot x\le b$, its vertex height as $r_v=b-n\cdot v$ and its scaled target slack as $S=kb-n\cdot w$. There is an attaining facet giving
$$
 \tau_v=S/r_v,\qquad 2\le r_v\le d-1,\qquad S\ge2,\qquad r_v\nmid S .
$$
For the upper bound, the range of $n$ on the cube is at most $d$. A facet reaching the full range would be supported at the unique maximizing corner when all entries of $n$ are nonzero. This cannot be a facet for $d\ge2$. For the slack bound, an inequality of slack one forces exactly one summand of height one by IDP. Peeling that summand then has endpoint one.

**Multiplicity bound.** The largest number of copies of $v$ possible in any decomposition is $\lfloor\tau_v\rfloor$, by IDP on the residual. No vertex can be used $k-s+1$ times. That would give support below $s$, or a tie with at most one repeated vertex, violating the [parity rule](README.md#1-parity-and-a-strictly-increasing-distance). Thus $\tau_v<k-s+1$.

When $s=d+2$, choose a minimum support with largest possible single multiplicity $M$. Then **every** $\tau_v<M+1$. Indeed if $M+1$ copies were possible, lower-degree ICP on the residual would extend to a decomposition with at most $d+2=s$ vertices and a larger multiplicity. For $s<d+2$ the program uses only the preceding, weaker bound.

### A consequence in every degree

Choose a vertex $v$ with the largest possible multiplicity $M$ over all decompositions of this target, and an attaining facet. The residual $w-Mv$ has positive slack
$$
 1\le S-Mr_v\le r_v-1\le d-2.
$$
It admits a lower-degree independent decomposition. At most $d-2$ summands, **counted with multiplicity**, are off the facet. If $s=d+2$, the residual has exactly $d+1$ distinct vertices, so at least three lie on the facet, and every vertex used at least $d-1$ times there lies on it. In dimension six the residual has at most four off-facet copies. This restriction does not bound the multiplicities on the facet.

In dimension six the [common refinement criterion](projections.md#dimension-six-reduces-to-a-finite-test-on-five-dimensional-cells) gives an additional necessary condition for a failure in any degree. It is independent of the enumeration below.

## Finite reduction in dimension six

The [dimension-five theorem](dimension_five.md) covers smaller faces. Use the degree-eleven theorem first, then test degrees twelve through fifteen successively. At each step all lower degrees are already covered on the face in question. In dimension six the support has one of the following three types.

| Support size | Homogenized rank | Classes tested |
|---:|---:|---:|
| 7 | 6 | 1,167 |
| 8 | 6 | 50 |
| 8 | 7 | 29,696 |

Any seven members have rank at least six by the [seven-column lemma](README.md#rank-and-candidate-states). An independent support is impossible in a failure. In a rank-six eight-set, every deletion therefore has rank six.

[dimension_six.cpp](dimension_six.cpp) and its [shared routines](six_cube.hpp) encode vertices by six-bit integers and sets by 64-bit masks. The search starts with a singleton and adjoins every absent vertex, reducing after each addition by permutations and bit complements. For each vertex sent to zero it tries all 720 permutations. This suffices because the smallest image among images containing zero is invariant under the group, and adjoining a vertex commutes with the action. It gives 19,735 seven-sets before rank and relation tests.

Whenever seven columns have rank six, their primitive relation must have a coefficient of magnitude at least two on each side. Otherwise subtract an integral multiple of the relation until a vertex drops out. The same test applies to eight columns of rank seven.

* For a seven-set of rank six, **flat** completes six independent columns to a basis using one of the origin and the six unit vectors. Such a completion exists since these seven points affinely span the cube. The coefficient on the added column vanishes for the seventh old vertex and detects the two sides of the hyperplane. The other coefficients give the relation. A smaller rank produces no completion. Require all coordinates to vary, since the normalized target is interior.
* For an eight-set of rank six, add a cube vertex on that hyperplane and test every other deletion too.
* For an eight-set of rank seven, some seven-column basis has determinant of absolute value at least two, by the primitive relation test and signed maximal minors. Adjoin every absent vertex to every such basis and test the resulting relation. This includes relations with zero coefficients.

In either rank-six case the actual polytope has vertices on **both** sides of the support hyperplane. Otherwise the normalized target could not be interior. On the side with fewer cube points branch over every point as an auxiliary known vertex. The resulting set spans full rank. The auxiliary vertex starts with multiplicity zero.

## Testing the candidate polytope without listing all its vertices

Enumerate the $k-s$ extra copies in nondecreasing order. Enforce the multiplicity bound and the half-singleton rule on every even subset of zero XOR. Coordinate counts must lie in $[2,k-2]$ by the slack-one argument. Each subsequent branch has a set $W$ of known vertices and a set of possible vertices containing $W$. We must preserve at least one branch for every actual failure.

### Integral representations

Fix seven independent known columns $B$, and let $D=|\det B|$. The program computes $D B^{-1}a$ for each homogenized cube vertex $a$ and checks by multiplication. **Fiber** enumerates nonnegative integral multiplicities on the nonbasis columns, solving the remaining coefficients by divisibility and sign. It only needs to search representations of cost at most $s$. Reject a representation of cost below $s$, a tie with fewer than two repeated vertices, or an independent representation. With $s=8$ independence already implies cost below eight. With $s=7$ the seven-column determinant tests independence directly. The original dependent seven-set need not be checked again.

We may also use a positive multiple of an integral block $h$ of degree $l=2$ or $3$ in the cone of known columns. Charge $l$ positions for its IDP split, reusing that split for every copy of $h$. If charged cost ties at $s$, all charged positions must be distinct or support drops. Thus the repeated-vertex test applies. Independence is tested only on actual columns.

### Forced blocks

For each basis of known columns, consider the residues of $D B^{-1}z$ modulo $D$ for integral $z$. The origin and unit vectors after homogenization generate the ambient lattice. Adding their residues with coefficients zero through $D-1$ generates the group, of size $D$. For each residue $p$ in $[0,D)^7$ the block $Bp/D$ is integral and in the cone. The program checks divisibility directly. It keeps degrees two and three for which no split is already known.

Every such block has a split by IDP. Branch on every unordered split into cube vertices, including repetitions, omitting only candidates already excluded. Adjoin its distinct new vertices to $W$. A block never needs to be split twice on one branch. The search handles the initial blocks first, then recomputes blocks of the enlarged set. The cache for these lists depends only on the known vertex mask. A branch with no forced block and no other contradiction is reported as unresolved. Termination follows because a split always enlarges $W$.

### Fractional endpoint tests

Enumerate all $3^6$ ternary normals. For each, the integer right-hand side must exceed the cube minimum by at least two to give a vertex height of at least two. It must be strictly below the cube maximum for an attaining facet of height at least two. Indeed if it equals the maximum, the cube maximizers fix every coordinate in the support of the normal. A facet could then only be a coordinate facet, of height one.

Discard inequalities violated by known vertices. For each potential vertex $v$, require an attaining inequality satisfying the earlier height, slack, nondivisibility and multiplicity bounds, and the coordinate bounds
$$
 \tau_v<\min_j\begin{cases} w_j&v_j=1,\\ k-w_j&v_j=0.\end{cases}
$$
The strict inequalities follow from nonintegrality. Each possible attaining facet needs at least six possible tight vertices. A vertex with no possible facet can be deleted. For a required vertex, delete also every point beyond **all** its possible attaining facets. Iterate these deductions as the possible set shrinks. It is also safe to delete a point if adjoining it gives a forbidden integral representation. None of these tests assumes that all possible vertices can coexist.

### Compatibility of auxiliary vertices

In degrees fourteen and fifteen use a first pass on the chosen side of a rank-six support hyperplane. For a fixed support and target, keep every auxiliary vertex whose branch is unresolved, including all branches stopped after 15 recursive calls or when the known set exceeds 12 vertices. These cutoffs only postpone work. Every actual vertex on this side must be retained, because it could have been chosen as the auxiliary vertex. Take the union over all multiplicity choices giving that same target on that support.

Recheck the retained branches with all other points on that side forbidden. At this step the endpoint bound is relaxed to $k-s+1$ for every support size, so there is no dependence on the multiplicity choice. The second pass in degree fourteen has no cutoff. The full-rank case uses no auxiliary vertex.

At degree fifteen the second pass stops after 500 calls or when the known set exceeds 14 vertices, retaining every unfinished branch. For each target still present, now test **both** sides. Start with all points on the support hyperplane, the retained vertices on the first side, and every vertex on the other side. Test each remaining off-plane vertex as auxiliary against this same set. Remove only vertices whose branches have been completely excluded. The code uses up to three rounds with the first budget followed by up to two with the second. An empty side rules out the target by interiority. If both sides remain, the verifier tests the surviving auxiliary choices on the original side without a cutoff. Thus no timeout is treated as an exclusion. The other support class, of full rank, is searched without a cutoff throughout.

## Reproduction and audit

The verifier uses C++17 and assertions. All calculations are integral. Fraction-free elimination checks exact division. The intermediate minors of a seven-row binary matrix augmented by identity columns have magnitude at most $7^{7/2}<908$ by Hadamard, so the two-product differences fit in signed 32-bit arithmetic. Cube indices use unsigned 64-bit masks. The class counts and the absence of unresolved branches are checked in the program.

From this directory run

~~~sh
c++ -std=c++17 -O3 -Wall -Wextra dimension_six.cpp -o /tmp/icp6
/tmp/icp6 12 | diff - dimension_six_12.txt
/tmp/icp6 13 | diff - dimension_six_13.txt
/tmp/icp6 14 | diff - dimension_six_14.txt
/tmp/icp6 15 | diff - dimension_six_15.txt
~~~

The [degree-twelve](dimension_six_12.txt), [degree-thirteen](dimension_six_13.txt), [degree-fourteen](dimension_six_14.txt) and [degree-fifteen](dimension_six_15.txt) outputs each list three rows in the order of the table above. The first two counts are multiplicity choices before and after the parity and coordinate tests, with the multiplicity cap already imposed. From the direct test onward, counts also include auxiliary vertex choices for rank-six supports. The columns count survivors of direct representations, charged blocks, endpoint tests and the initial vertex deletions, then recursive calls and unresolved cases. The counts from direct through live are for tests with the initial set of possible vertices unrestricted. Node counts include rechecks. Degrees twelve and thirteen visit 604,441 and 1,466,755 nodes respectively. Degree fourteen visits 2,841,809 nodes including 14,224 auxiliary branches rechecked. Degree fifteen visits 5,642,373 nodes with 27,172 auxiliary branches rechecked and 17 targets requiring two-sided tests. Every row ends with zero unresolved cases. Thus a first failure in dimension six would have degree at least sixteen.
