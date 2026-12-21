# Coordinate projections and a lifting criterion for all degrees

Let $P$ be an intersection of two matroid base polytopes. The following arguments use the [two tight partitions and their bipartite graph](dimension_five.md#a-restriction-on-facets-in-any-dimension). They apply to any face $F$ of $P$.

## Integral fibers

Fix any subset of coordinates of $kF$ to integer values, where $k$ is a positive integer. Every vertex $z$ of the resulting nonempty fiber is integral.

Indeed, take the smallest face $G$ of $F$ containing $z/k$. In the graph for $G$ the edges corresponding to unfixed coordinates form a forest. Any cycle, including a parallel pair, would give a nonzero circulation zero on fixed coordinates, and small steps in both directions would contradict extremality. At each node the sum of incident coordinates is prescribed by a difference of two tight ranks multiplied by $k$. Subtract the fixed integer values and solve on the forest by leaf removal. This proves integrality. The coordinate projection is also injective on the affine hull of $G$, since a circulation supported on a forest vanishes.

**Consequence.** If $F$ has ICP at degree $k$, every coordinate projection of $F$ has ICP at that degree. Lift the integral projected target to a vertex of its fiber. Apply ICP there. All vertices used lie in $G$, where the projection preserves affine independence. The same proof gives inheritance of IDP.

More locally, if $P$ has IDP, a projected target whose smallest projected face has dimension at most five satisfies ICP at every degree. Take the preimage in $F$ of that face, which is itself a face, and apply the fiber argument there. The injective projection on $G$ bounds its dimension by five, so the [dimension-five theorem](dimension_five.md) applies. In particular this covers projections to any five coordinates even when the original dimension is arbitrarily large.

## Lifting along one coordinate

Choose $d=\dim F$ coordinates giving an injective chart of $F$. This chart preserves the lattice in both directions by the fiber argument. Denote the image by $Q$, drop one more coordinate $t$ and denote this last projection by $\pi$. Write a target of $kQ$ as $(y,h)$. The fiber over $y$ is a segment with integer endpoints $(y,l),(y,u)$ by the same argument. Let $A,B$ be the minimal faces of $Q$ containing the two endpoints divided by $k$. Projection is injective on each, by extremality in the fiber. For an interior target with $d>0$, both are proper faces and $l<h<u$.

**Lifting criterion.** Suppose $\pi A\subseteq\pi B$ and the lower endpoint has an ICP decomposition in $A$. Then $(y,h)$ has one in $Q$. The reversed inclusion with the upper endpoint works symmetrically.

To prove this, project the independent lower decomposition. Each projected vertex is binary, hence is a vertex of $\pi B$ as well. It has a unique lift in each face. The lift in $B$ has last bit at least that in $A$. Indeed, an inequality active at the upper endpoint with positive coefficient on $t$ exists by boundedness and maximality, and is tight on all of $B$. The analogous lower bound is tight on $A$.

Use the same projected multiplicities with the upper lifts. They give the upper endpoint by injectivity on $B$. Each change of lift adds zero or one to the last coordinate. To add $h-l$, change whole multiplicity groups in order, splitting at most one group. In any affine dependence the coefficients in each projected group sum to zero, by projected independence. The last coordinate forces the two coefficients of a split group to vanish as well. This proves the criterion.

## What an obstruction would require

Choose a failing face of smallest dimension at a fixed degree for an IDP common-base intersection. Its dimension is at least six. For **every** injective coordinate chart and every subsequent one-coordinate deletion the two projected endpoint faces must be incomparable under inclusion. Otherwise the smaller-dimensional endpoint problem is solved and the criterion applies. Only the two endpoint faces must have smaller dimension than the failing face. They need not differ in dimension from each other.

A useful sufficient condition is that one boundary of the chart along the deleted coordinate is the graph of a single affine function over the entire projection. For an interior target the endpoint on that graph then lies in its relative interior, so its projected minimal face is the entire projection. The criterion applies from the other endpoint. This gives an all-degree induction whenever every face above dimension five admits such a chart. The proof does not show that arbitrary strongly base orderable pairs admit these charts. In particular, integrality of a projected fiber alone does not ensure the required nesting.

## A common refinement of the two boundary subdivisions

There is a stronger sufficient condition for all degrees, which allows projected endpoint faces to cross. Work in a full-dimensional binary chart $Q$ as above. Project along one coordinate. For every lower facet $A$ and upper facet $B$ form the possibly empty polytope
$$
 R_{AB}=\pi A\cap\pi B .
$$
Here a lower facet has a negative coefficient on the deleted coordinate in its defining upper bound, and an upper facet has a positive one. If every nonempty $R_{AB}$ is integral and has ICP, then **$Q$ has ICP in all degrees**.

Indeed choose facets active at the lower and upper endpoints of the target fiber. Such facets exist even when the fiber is a singleton, by boundedness in each vertical direction. Decompose the projected target in $kR_{AB}$ with independent distinct vertices. Each projected vertex is binary by integrality. Its two lifts on the facets are vertices, since each facet projects injectively and a binary point of a polytope in the cube is extreme. The upper and lower lift functions are affine on the whole cell. Thus the same multiplicities give both endpoint heights. Change lifts one group at a time as in the earlier criterion. A split group changes height by one per copy and preserves independence. This also proves the local version when just one cell covering the projected target has the stated properties.

The hypothesis has a finite sufficient test. Describe a cell by integer inequalities in its affine hull. If every vertex is integral and every defining inequality has slack zero or one at each vertex, the cell has ICP. To see this, work on the minimal face of the normalized point. In positive dimension choose a vertex there and maximize its removable coefficient. The bound is attained by a defining inequality of positive vertex slack, which is one. Thus the coefficient is an integer and the remainder belongs to a proper face excluding that vertex. Induct on dimension. This gives a test using only facet pairs and their vertices. It requires no dilation bound.

The criterion also isolates a failure mode. If an integral projected target lies in a cell with a fractional vertex, that alone says nothing about ICP at the target. An independent decomposition need not interpolate both endpoints. For a genuine failure every choice of deleted coordinate and every covering cell must fail the sufficient condition above.

### Dimension six reduces to a finite test on five-dimensional cells

For a six-dimensional common-base face in a binary chart, the preceding sufficient condition can be checked using **integrality and ordinary integer decomposition through degree five**. Choose one coordinate to delete. It suffices that every full-dimensional $R_{AB}$ have integer vertices and that for each $2\le j\le5$ every integral point of $jR_{AB}$ be a sum of $j$ vertices. It is enough to check just one such full-dimensional cell containing the projected normalized target for a local result.

To see this, first observe that full-dimensional cells cover the projection. The finitely many closed cells cover it, and points outside the union of the lower-dimensional cells are dense. Each full-dimensional cell is cut out by the inequalities of its two projected facets. Each of those facets of $Q$ comes from a face of the original common-base intersection and projects injectively onto five coordinates. Its primitive facet normals therefore have entries in $\{0,1,-1\}$ by the [tight partition argument](dimension_five.md#a-restriction-on-facets-in-any-dimension). Every facet of the cell inherits a defining inequality from one of the two projections.

An integral cell is binary. To check IDP in every degree, take a nonnegative real representation of an integral homogenized point on at most six independent vertices, and subtract the integer parts of their coefficients. The integral remainder has degree strictly less than six, so the stated tests suffice. Degree one is automatic. Finally, the [five-dimensional computation](dimension_five.md#the-finite-verification) uses just binarity, IDP and the primitive facet restriction for a full-dimensional five-polytope. Indeed, any seven columns of a putative minimum support span homogenized rank six, so they span the whole cell. The computation thus proves ICP on the cell. The lifting argument proves the assertion.

Consequently any failure on a six-dimensional face requires, in every injective chart and for every deleted coordinate, that **each** full-dimensional cell covering the projected target have a fractional vertex or fail ordinary integer decomposition by degree five. This is a necessary condition even at arbitrarily large degrees. It does not show that the cells of all strongly base orderable pairs pass those tests.
