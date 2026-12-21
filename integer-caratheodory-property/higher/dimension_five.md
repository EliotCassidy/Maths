# All degrees on common-base faces of dimension at most five

**Theorem (computer-assisted research draft).** Let $P$ be the intersection of two matroid base polytopes on the same ground set, and suppose $P$ has the integer decomposition property (IDP). For any positive integer $k$ and integral $w\in kP$, affine ICP holds at $w$ if the smallest face containing $w/k$ has dimension at most five. In particular this covers every degree for two strongly base orderable matroids on at most six elements, since all bases have a fixed size.

This theorem uses the geometry of the intersection. The [binary example](#why-idp-alone-does-not-give-this-result) below shows why a general IDP argument cannot suffice in dimension five. The proof uses the [small-support lemmas](README.md) but does not require the degree-eleven computation.

The [seven-element argument](../matroids/seven_elements.md) adds one more element using separate rank-three certificates. The [integral fiber argument](projections.md) extends the result to low-dimensional coordinate projections.

## A restriction on facets in any dimension

For **any face** $F$ of a common-base intersection, let $L(F)$ denote the subspace parallel to its affine hull. Pick any coordinate projection that maps $F$ onto a full-dimensional polytope in $d$ coordinates, where $d=\dim F$. Every facet of that image has a primitive integer normal with entries in $\{0,1,-1\}$.

To see this, take a relative interior point of any nonempty face $G$ of $P$. The space $L(G)$ is the common kernel of the inequalities tight there, regarded as homogeneous equations. Indeed all these equations hold on $G$, and sufficiently short steps in either direction in the kernel preserve every remaining strict inequality. For each matroid use all rank inequalities and the total-size equality. Nonnegativity also follows from the rank bound on the complement of a singleton and the total equality.

For one matroid the tight sets include the empty and full sets and are closed under union and intersection by submodularity. In a maximal chain, take the partition into successive differences. Each tight set $S$ is a union of parts. Otherwise, for successive sets $A\subset B$ where $S$ splits the difference, the tight set $A\cup(B\cap S)$ lies strictly between them. So the tight equations for this matroid are equivalent to a zero sum on each part.

The two partitions give a bipartite multigraph with one edge per element joining its two parts. Orient all edges from left to right. The equations defining $L(G)$ are flow conservation. Under coordinate projection, contract the connected components of the graph of **omitted** edges, retaining loops and parallel edges. The projected space is exactly the circulation space of the contracted graph. Necessity follows by summing conservation over a component. For sufficiency, any residual imbalances within a component sum to zero and can be routed along an omitted spanning tree, with signed flows allowed.

Apply this to a facet $G$ of $F$, which is a face of $P$. The selected projection is injective on the affine hull of $F$, so the image of $L(G)$ has codimension one. Any nonzero conservation row of the contracted graph spans its orthogonal complement and has the claimed entries. Coordinate permutations and complements preserve this property.

## Reduction to the five-cube

IDP passes to faces because a tight supporting inequality must be tight in every summand. Work in the smallest face of the normalized target. Minimize the number of distinct vertices in a decomposition of $w$ into $k$ vertices. Prepend 1 to all columns. If ICP fails, the minimum is at least seven. By the [seven-column rank argument](README.md#rank-and-candidate-states), any seven columns of the minimum support have rank at least six. Hence the face has dimension exactly five.

Select five spatial coordinates which together with the homogenizing row preserve rank six. The projection is injective on the homogenized span of the entire face. Denote the projected face by $Q$. It is a full-dimensional binary polytope and has the facet restriction above. **We do not assume that $Q$ has IDP in the ambient projected lattice.** We only split points known to lift integrally.

Choose any seven members of the minimum support. Their projected set $W$ spans rank six. By complementing coordinates it may be assumed to contain the origin spatially. Its one primitive relation must have a coefficient of magnitude at least two on each sign. Otherwise subtract a suitable multiple of that relation, dropping at least one member without introducing any other vertex.

It suffices to show that the contribution of these seven vertices, with arbitrary positive integer multiplicities, can be replaced using at most six vertices of $Q$. Equality lifts by injectivity. Keeping all other summands then contradicts minimality.

## The finite verification

[dimension_five.cpp](dimension_five.cpp) grows the known subset $W$ of vertices of $Q$. The invariant is that the original seven-vertex contribution belongs to both the nonnegative real cone and the additive integer group generated by the current homogenized columns. In fact the test covers every point in that intersection. It uses three operations.

### 1. Certify cones of bases

Every point of the cone lies in the cone of some nonsingular six-column basis. Remove real dependences from a nonnegative representation until independent, then complete to a basis using zero coefficients. For a basis $B$, compute the coordinates $u=B^{-1}v$ for each other known column $v$. If all such coordinates are integral, then every point of the group lying in this basis cone has a nonnegative integer representation on $B$.

Mark these cones covered. For any remaining $B$, suppose some $v$ gives covered cones for **all** replacements of $B_i$ by $v$ with $u_i>0$. For any $y=B\lambda$ with $\lambda\ge0$, let $t=\min_{u_i>0}\lambda_i/u_i$. The minimum exists since $\sum_i u_i=1$. Then
$$
 y=B(\lambda-tu)+tv
$$
is in a covered cone because at least one of the indicated old coefficients vanishes. Each indicated replacement is nonsingular. This step only locates a cone and allows real $t$. Mark $B$ covered and iterate. If every cone is covered, the branch is complete.

### 2. Require another IDP split

For an uncovered basis write $d=|\det B|$. For any known $v$ outside $B$ and $1\le t<d$, consider
$$
 h=B\{tB^{-1}v\}=tv-B\lfloor tB^{-1}v\rfloor.
$$
The first expression puts $h$ in the cone. The second lifts it to an integral column in the original coordinates. The expressions agree there because projection is injective on the span. For degree two or three, IDP in the original face forces a decomposition into that many vertices. If none is already available in $W$, branch over all unordered cube decompositions, allowing repetitions. Adjoin the vertices of each decomposition and restart. At least one branch is valid for any actual $Q$. Every branch strictly enlarges $W$.

### 3. Require a vertex beyond a facet

If the earlier tests do not suffice, take five affinely independent vertices of $W$ supporting a facet of its convex hull. The determinant formed by these five homogenized rows and a variable sixth row is an affine function. Evaluate its spatial coefficients by subtracting its value at zero from its values at the five unit vectors. Divide those coefficients by their gcd.

If a primitive coefficient has absolute value greater than one, $Q$ must contain a vertex strictly across that hyperplane. Otherwise the five vertices would still define a facet of $Q$, contradicting the restriction. Branch on every cube vertex across it. Each branch again strictly enlarges $W$. This is where the proof needs the common-base hypothesis.

### Exhaustiveness and result

The program enumerates all $\binom{31}{6}=736{,}281$ starting seven-sets containing zero. Signed maximal minors give the rank and primitive relation test. The program identifies states under coordinate permutations and bit complements by trying every choice of a vertex sent to zero and all coordinate orders. These symmetries lift to invertible integer maps on homogenized coordinates. Each recursive step adds vertices, so merging equivalent states cannot create a circular argument.

All $\binom{32}{6}=906{,}192$ determinants are checked by Laplace expansion and fraction-free elimination. Cramer's rule numerators are checked by multiplication. All tests are integral. The [recorded run](dimension_five.txt) has 211 starting classes and 43,609 states. Cone coverage finishes 33,830 states. Another 9,762 use IDP, and 17 use facets. The largest state has 22 vertices. No branch remains open.

From this directory, with C++17 and assertions enabled, run

```sh
c++ -O3 -std=c++17 dimension_five.cpp -o /tmp/icp5
/tmp/icp5
```

## Larger systems joined along a binary coordinate

The conclusion extends to products and to the following gluing operation. Take two families of binary vertices with ICP, each with a marked coordinate. Pair their vertices only when the two bits agree, or only when they are opposite. Retain the two vectors in the result. For a target in the dilated convex hull of these pairs, apply ICP in each projection. The total multiplicities in each matched bit class agree, by the marked coordinate and the degree. Match the integral multiplicities within each class by repeatedly using the smaller remaining multiplicity of the current pair. The positive pairs form a bipartite forest, since at least one endpoint is exhausted at each step. A linear dependence of homogenized pairs induces zero incident coefficient sums on both sides by the two projected independences. Removing leaves proves that every coefficient is zero. For products use a single class.

One can also discard the two marked bits if they are recovered by integer affine functions of the retained coordinates on their respective sides. Such recovery lifts scaled integral targets and preserves independence. In particular, consider simultaneous matroid 2-sums along a common element. Suppose the two matroids on each side have equal rank on that side, and the glue element is neither a loop nor a coloop in any factor. By the base description of a 2-sum, a base uses a pair of side bases with opposite membership of the glue element and then deletes it. Membership on a side is its rank minus the number of retained elements there. Since the side ranks agree, common bases pair exactly as above. Thus compatible iterated 2-sums of pairs covered by the theorem also satisfy ICP, with no bound on the final dimension. This gives a sufficient decomposition criterion. No claim is made that every strongly base orderable pair has such a decomposition.

## Why IDP alone does not give this result

The general obstruction in dimension five is known from [Bruns, Gubeladze, Henk, Martin and Weismantel](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/brunsetal.pdf#page=6), also discussed by [Gijswijt and Regts](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/gijswijt%2Bregts.pdf#page=2). As a check on the scope of our argument, [binary_obstruction.py](binary_obstruction.py) verifies a concrete configuration found in the search. No novelty or inequivalence to known examples is asserted.

Read a mask $i$ as the five bits of $i$ from least significant to most significant. Use masks
$$
 0,4,7,9,10,15,18,19,21,25.
$$
The degree-20 target $(12,11,8,8,8)$ has multiplicities $(0,1,3,4,4,0,3,1,4,0)$. Every independent representation would extend to a six-column basis. Cramer's rule excludes all 185 nonsingular bases.

To check IDP, for each basis $B$ with determinant of absolute value $q$, enumerate the residues of $q B^{-1}\mathbb Z^6$ modulo $q$ by the six signed adjugate columns. The sign does not change the generated group. Taking coordinate representatives in $[0,q)$ and mapping by $B/q$ gives every integral remainder in its half-open parallelepiped. Subtracting integer parts of nonnegative basis coefficients reduces every integral cone point to such a remainder. The program checks all 15 distinct nonzero remainders against sums of at most five vertices.

Finally, every binary affine function on these vertices is determined by its bits on one basis. Up to complement, the [check](binary_obstruction.txt) gives six nonconstant possibilities. Each of the five independent choices of five such functions gives an image with a forbidden facet. An affine embedding into a common-base face would provide five independent coordinate functions and hence one of these images. This excludes every such embedding. **The example does not disprove the strongly base orderable conjecture.**
