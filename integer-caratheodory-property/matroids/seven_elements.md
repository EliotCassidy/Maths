# Strongly base orderable pairs on at most seven elements

**Theorem (computer-assisted draft).** If two strongly base orderable matroids have a common ground set of size at most seven, their common-base polytope has affine ICP for every positive integer degree.

The [dimension-five theorem](../higher/dimension_five.md) applies whenever the normalized target belongs to a face of dimension at most five, using [common-base IDP](../higher/README.md#result-and-scope). Thus only a six-dimensional intersection on seven elements, with the target in its relative interior, needs attention. In particular there are at least seven common bases. Ranks must be equal for the intersection to be nonempty.

Complementing both bases preserves ICP and strong base orderability. Indeed the exchange bijection on the two differences reverses for complements and every subset swap corresponds to the complementary base swap. We may assume rank at most three. For rank one or two the only needed inequalities besides total size and nonnegativity are the parallel class bounds $x(C)\le1$. Loops would already reduce dimension. Each inequality has slack zero or one at every vertex.

## Peeling a vertex

Suppose a common base $v$ has slack zero or one in every defining inequality. For an interior target $w/k$, take the minimum $m$ of the integral slacks at $(k,w)$ over inequalities with slack one at $v$. Nonnegativity on the elements of $v$ ensures this list is nonempty and $0<m<k$, since a full-dimensional intersection in the total-size hyperplane fixes no coordinate. The residual $w-mv$ is in $(k-m)P$ and lies on a scaled proper face excluding $v$. That face has dimension at most five. An independent decomposition there extends by $m$ copies of $v$, since the tight equation excludes $v$.

## Rank three

Partition the seven elements into parallel classes and simplify to $n$ points. A rank-two flat in the simplification is a line. Distinct lines meet in at most one point. If a line contains all but one point, every base takes exactly one element of the remaining parallel class, contradicting dimension six. This also excludes $n=3$. Hence it suffices to enumerate $n\ge4$ with nonsingleton constraints beyond parallel classes coming from lines of sizes three through $n-2$.

Explicitly the base inequalities besides nonnegativity and total size are
$$
 x(C)\le 1,\qquad x(U_L)\le 2 ,
$$
where $C$ ranges over parallel classes and $U_L$ is the union of classes belonging to a listed line $L$. These suffice since smaller rank-two sets are covered by lines or two parallel classes, and rank-three bounds follow from the total. The only possible slack greater than one at a base occurs when it misses a listed line. Thus a common base meeting every listed line of both matroids can be peeled.

[seven_elements.py](seven_elements.py) enumerates all partitions by inserting the next element in each existing class or a new class. For each partition it lists all families of eligible lines in increasing mask order with pairwise intersection at most one point. A triple is a base if it uses three different classes whose points do not lie on one listed line. This enumeration contains every model needed. The program checks that the resulting base families are distinct.

The test for strong base orderability is exact in rank three. Fix common elements and try every bijection between the differences of two bases. Check all single exchanges in both directions. Exchanging a subset and exchanging its complement give the same unordered pair of outputs. Since each difference has size at most three, this covers every subset.

The [run](seven_elements.txt) gives 19,638 models. Of these 17,088 pass the exchange test, falling into 46 orbits under the full permutation group. The first matroid can be restricted to representatives since the second runs over every labeling. The 786,048 tests break down as follows.

| Case | Pairs |
|---|---:|
| Fewer than seven common bases | 3,321 |
| Common base meeting every listed line | 782,684 |
| Remaining pairs | 43 |

For **each** remaining pair the program checks that both matroids are simple and all their listed lines are triples. Thus their forbidden triples meet pairwise in at most one element within each matroid. The [seven-element sparse paving certificates](README.md#positive-result-for-sparse-paving-pairs) cover these cases in every degree. No search over dilation factors is involved.

Run both verifiers from this directory with Python 3.10+ and assertions enabled.

~~~sh
python3 seven_elements.py | diff - seven_elements.txt
python3 verify.py | diff - results.txt
~~~
