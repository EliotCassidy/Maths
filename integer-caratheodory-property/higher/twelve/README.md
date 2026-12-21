# Degree twelve in arbitrary dimension

**Partial result.** For any binary IDP polytope a degree-twelve failure must have minimum support eight or nine. At eight the homogenized rank is seven. At nine one can choose a minimum support of rank eight. Both cases remain open in unrestricted dimension. The [six-dimensional computation](../dimension_six.md) is separate.

## Seven vertices

The last two intermediate profiles for the primitive relation $c$ and multiplicities $m$ are as follows up to reordering and sign of $c$.

| Index | $c$ | $m$ |
|---:|---|---|
| 17 | $(-5,-3,-1,1,2,2,4)$ | $(2,2,1,2,2,2,1)$ |
| 25 | $(-4,-2,-2,1,1,3,3)$ | $(1,1,2,2,3,1,2)$ |

The indices are zero-based in the [intermediate list](seven.txt). The [general bounds](../README.md#what-the-proof-excludes-in-every-degree) restrict the minimum support to seven through nine.

### Reduction

Apply the rank-five exclusion and seven-column replacements of [the parent proof](../README.md#3-seven-columns-at-degree-ten) with total degree twelve. The direct tests, row compatibility and shared pair splits leave 44 of 2,613 initial profiles. Next [reduce.py](reduce.py) applies the [iterated split argument](../eleven/README.md#a-split-that-can-certify-independence) with the new multiplicities and allowed profiles. A state is deleted only after an entire tree of required splits is excluded. This leaves 17, 24, 25 and 26.

In all four profiles a degree-two block of the form $Wr$, with $r=-\lfloor jc/q\rfloor$, has value one on every permitted normalized spatial row. Its two IDP summands must therefore be complementary on those rows. This step does not require independent use of the block. The joint spatial rank is five or six, since the pair sum is in the old span. In rank five, lift five independent old rows and order the two appended columns on those rows. In rank six, the span is that of every possible lift, as the code checks. For each space test all representations of the target on its columns by the fiber test. All rank-five spaces are excluded. Profile 26 fails also in rank six.

Now use a degree-three block with coefficients on the original seven positions given by
$$
 r_{17}=(2,1,1,0,0,0,-1),\qquad
 r_{24}=r_{25}=(3,2,2,0,0,-2,-2).
$$
The program checks that each is an integral block from the primitive relation, and that the target can use it independently in the enlarged configuration. Hence splitting the triple gains at most one further rank in a failure. Enumerate the spans of lifts as in the degree-eleven proof, including an extra occurrence of an old row when needed. For spaces passing the fiber test, merge identical columns and seek a further degree-two block. Divide a sum of $2q$ distinct known columns by $q=2$ or $3$ when it is integral on every allowed row. Only use such a block if it passes the independence test and **all** its rank-preserving splits fail the fiber test.

| Profile | Triple spaces | Pass fiber | Half-sum test at rank 6 | Half-sum test at rank 7 |
|---:|---:|---:|---:|---:|
| 17 | 5,242 | 5 | 4 | 1 |
| 24 | 16,624 | 122 | 0 | 0 |
| 25 | 16,624 | 130 | 0 | 10 |

### Reusing a triple twice

The last two columns count enlarged spatial row spaces reaching the final check. The function `finish` checks the following identities on every permitted normalized row of each space. Write $b=(12,w)$ and use homogenized columns throughout. After merging duplicate columns, find a set $J$ of six distinct known columns whose sum is even. The remaining six copies have one of two forms.

* **Profile 25.** In all ten spaces, $b=\sum_{j\in J}v_j+3u+2v+z$, with $u,v$ the two members of the complementary pair in some order and $z$ one of the appended triple.
* **Profile 17.** In all five spaces, $b=\sum_{j\in J}v_j+3v_0+v_1+u+v$ for two additional columns $u,v$. Here the original columns are indexed from zero.

The identities and evenness hold on constant rows and survive complementation by the equal degrees and even size of $J$. They therefore hold on the actual coordinates, regardless of which permitted rows occur.

The half-sum of $J$ is integral and belongs to the degree-three dilate by convexity. Use IDP once and repeat **the same** decomposition twice. In profile 25 this gives at most six distinct vertices. In profile 17 there are at most seven. Equality requires seven distinct positions and multiplicity multiset $(3,2,2,2,1,1,1)$. Every minimum support must pass the preceding tests, and among 17 and 25 only 25 has these multiplicities. This contradicts the preceding exclusion. Thus seven is impossible.

## Exactness and reproduction

The degree-eleven modular argument still applies. There are at most fourteen columns, including a possible final unsplit degree-two block. The original minor bound $3\cdot14^{7}$ is below $1\,000\,000\,007$. All degree-twelve totals are far below the modulus. The rank test in the first script uses rational elimination by default.

From the parent directory with Python 3.10+ and assertions enabled, compare with the [recorded verification](reduce.txt).

~~~sh
python3 seven.py --degree 12 | diff - twelve/seven.txt
python3 twelve/reduce.py | diff - twelve/reduce.txt
PYTHONPATH=eleven:twelve python3 -c 'import splits, reduce
splits.P = 998244353
reduce.main()' | diff - twelve/reduce.txt
~~~

## Eight and nine vertices in arbitrary dimension

**Eight vertices.** Rank six is impossible. The [degree-eleven rank-six model](../eleven/README.md#eight-vertices-of-rank-six) works unchanged except for distributing four extra copies and allowing blocks up to the new degree budget. The [degree-twelve run](rank_six.txt) has 440 models, 23,820 model–multiplicity choices after parity and 2,540 after direct moves. Every one then fails the charged block test. Hence an eight-vertex minimum support has rank seven in a failure.

### Eight vertices of rank seven

[maximize.py](maximize.py) repeats the [degree-eleven enumeration](../eleven/README.md#the-remaining-rank-seven-search) with four extra copies and degree budget twelve. The primitive bound remains 14. There are 456 relations and 29,811 profiles after parity and immediate relation moves. Charged block moves leave 7,673 and two-sided row compatibility leaves 5,836.

Among minimum supports maximize the number of coordinates mixed on the four extra copies. Break ties by minimizing the decreasingly sorted multiplicity vector lexicographically. For a forced tie represented by groups $(r,t)$, a block $Wr$ is split once and used $t$ times. All charged positions are distinct at a tie by minimality. Thus on a normalized row $x$ the counts of ones on the old and new extra copies are
$$
 x\cdot(m-\mathbf1),\qquad x\cdot\sum_{(r,t)}(t-1)r.
$$
Mixed means strictly between zero and four, invariant under complementation. If the move loses no mixed coordinate on any allowed row, remove every row gaining one. Reject the profile if the sorted multiplicity vector improves. If the vector is unchanged, the move must itself reach a maximizing profile. Apply row compatibility for these moves to stability. This leaves 1,618 profiles.

Then use the [repeated pair test](../eleven/README.md#repeating-the-pair-test-and-maximizing-mixed-coordinates) with all 5,836 profiles as allowed targets, since a split need not preserve maximality. Reapply the maximizer and compatibility tests. These computations use the same minor bounds as above with at most twelve split columns or thirteen columns with one unsplit pair. The [run](maximize.txt) leaves 1,139 profiles after pair tests and 1,091 after compatibility. Exactly 1,035 have four doubles and 56 have one triple and two doubles. These profiles are necessary conditions only. Pass `--profiles` to print the [primitive relations, multiplicities and permitted normalized rows](profiles.txt) after the summary. The list was saved from the second-prime run, which reproduced the summary counts.

### Nine vertices

Among minimum supports maximize the number of coordinates mixed on the three extra copies. Then the support must have rank eight. The [three-double argument](../README.md#4-what-survives-at-degree-eleven) gives three distinct doubled positions $D$. The parity kernel injects into their three bits with every nonzero image of weight at least two. Thus it has dimension at most two, and binary rank is at least seven. Rational rank is at least binary rank. Rank nine would already prove ICP. We exclude rank seven as follows.

### Projecting nine columns of rank seven

Choose six spatial coordinates preserving rank together with the homogenizing row. This projection is injective on the span of the nine columns. There is no assumption on the dimension of the whole polytope. Complement to put one vertex at zero.

[nine.cpp](nine.cpp) uses the [six-cube routines](../six_cube.hpp). Every rank-seven eight-subset must pass the primitive relation test of the [dimension-six search](../dimension_six.md#finite-reduction-in-dimension-six). Indeed a primitive relation with all positive coefficients one on any subset reduces global support by subtracting an integer multiple. The nine-set contains a basis, so it can be obtained by extending some such eight-set. For each of the 29,696 possible eight-sets, adjoin every other vertex passing the relation test against every basis in the eight-set, and reduce by cube symmetries. Check every basis of each resulting nine-set again. The result is 15,741 classes.

### Lifting the missing coordinates

A parity test on projected columns alone could introduce spurious relations. Fix a projected homogenized basis $B$. Each original coordinate gives a binary row on the nine positions lying in the rational row span. Enumerate its $2^7$ possible assignments on $B$, extending each assignment uniquely to the remaining two positions. Retain the binary extensions, complement to make the value at the origin zero and omit constant rows. Call the resulting list $X$.

Use every nonempty even subset $T$ of positions with even sum on every row in $X$. For each choice of three doubles require $2|T\cap D|\ge |T|$. At equality use the maximizing restriction. A row constant on $D$ must be constant on $T$. To see this, replace one copy on $T$ by twice the IDP decomposition of its half-sum. The replacement is a support tie by minimality. It replaces the extra copies on $T\cap D$ by the new block. A row mixed among these removed copies stays mixed. If they agree but differ from a retained extra copy, the block sum cannot consist entirely of the opposite bit. Thus a mixed coordinate cannot be lost. If all three agree while $T$ is mixed, a new mixed coordinate would be gained.

Delete the rows violating this restriction. The remaining list $R$ must have binary rank at least six since all actual rows are represented up to complement and the homogenizing row accounts for one rank. This test leaves 22,928 choices from 42,784 passing parity.

### Integral blocks

Test all direct representations of the target on the nine positions. Equalities lift by injectivity. This leaves 14,273 cases. For a degree-two or degree-three residue $h$ from any basis of the nine positions, write $a=B^{-1}h$ using the fixed basis. Require $x_B a$ integral for every $x\in R$. This ensures integrality of the lift, since complementation subtracts the value from the degree. The lift lies in the cone by construction. Thus we can charge a split by IDP exactly as in the dimension-six argument. The [run](nine.txt) eliminates all cases. This proves the asserted rank of the maximizing decomposition.

The remaining nine-vertex case has a unique primitive relation, with coefficients bounded by 32 in absolute value. For a rank-eight binary configuration use an eight-row minor with the homogenizing row, replace the other seven rows by signs and apply Hadamard to obtain $8^4/2^7=32$.

For common-base intersections in dimension seven, a further [connectivity restriction](../splitting.md#two-copies-outside-a-supporting-hyperplane) applies in this nine-vertex case. At a coordinate of weight two or ten the two summands on the smaller side must be in different components under single-element exchanges.

### Reproduce the rank tests

From the parent directory run in Bash or Zsh

~~~sh
python3 eleven/rank_six.py --degree 12 | diff - twelve/rank_six.txt
python3 twelve/maximize.py | diff - twelve/maximize.txt
PYTHONPATH=eleven:twelve python3 -c 'import splits, maximize
splits.P = 998244353
maximize.main()' --profiles | diff - <(cat twelve/maximize.txt twelve/profiles.txt)
c++ -O3 -std=c++17 -Wall -Wextra twelve/nine.cpp -o /tmp/icp9
/tmp/icp9 | diff - twelve/nine.txt
~~~
