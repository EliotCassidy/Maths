# Degree twelve in arbitrary dimension

**Partial result.** For any binary IDP polytope, if a degree-twelve failure has minimum support seven, its primitive relation $c$ and multiplicities $m$ must be one of the following up to reordering and sign of $c$.

| Index | $c$ | $m$ |
|---:|---|---|
| 17 | $(-5,-3,-1,1,2,2,4)$ | $(2,2,1,2,2,2,1)$ |
| 25 | $(-4,-2,-2,1,1,3,3)$ | $(1,1,2,2,3,1,2)$ |

The indices are zero-based in the [intermediate list](seven.txt). The other possible minimum support sizes at degree twelve are eight and nine by the [general bounds](../README.md#what-the-proof-excludes-in-every-degree). These cases remain open in unrestricted dimension. The [six-dimensional computation](../dimension_six.md) is separate and does not rely on these two candidates.

## Reduction

Apply the rank-five exclusion and seven-column replacements of [the parent proof](../README.md#3-seven-columns-at-degree-ten) with total degree twelve. The direct tests, row compatibility and shared pair splits leave 44 of 2,613 initial profiles. Next [reduce.py](reduce.py) applies the [iterated split argument](../eleven/README.md#a-split-that-can-certify-independence) with the new multiplicities and allowed profiles. A state is deleted only after an entire tree of required splits is excluded. This leaves 17, 24, 25 and 26.

In all four profiles a degree-two block of the form $Wr$, with $r=-\lfloor jc/q\rfloor$, has value one on every permitted normalized spatial row. Its two IDP summands must therefore be complementary on those rows. This step does not require independent use of the block. The joint spatial rank is five or six, since the pair sum is in the old span. In rank five, lift five independent old rows and order the two appended columns on those rows. In rank six, the span is that of every possible lift, as the code checks. For each space test all representations of the target on its columns by the fiber test. All rank-five spaces are excluded. Profile 26 fails also in rank six.

Now use a degree-three block with coefficients on the original seven positions given by
$$
 r_{17}=(2,1,1,0,0,0,-1),\qquad
 r_{24}=r_{25}=(3,2,2,0,0,-2,-2).
$$
The program checks that each is an integral block from the primitive relation, and that the target can use it independently in the enlarged configuration. Hence splitting the triple gains at most one further rank in a failure. Enumerate the spans of lifts as in the degree-eleven proof, including an extra occurrence of an old row when needed. For spaces passing the fiber test, merge identical columns and seek a further degree-two block. Divide a sum of $2q$ distinct known columns by $q=2$ or $3$ when it is integral on every allowed row. Only use such a block if it passes the independence test and **all** its rank-preserving splits fail the fiber test.

| Profile | Triple spaces | Pass fiber | Remaining spatial rank 6 | Remaining spatial rank 7 |
|---:|---:|---:|---:|---:|
| 17 | 5,242 | 5 | 4 | 1 |
| 24 | 16,624 | 122 | 0 | 0 |
| 25 | 16,624 | 130 | 0 | 10 |

The rank is for the enlarged configuration. Each surviving row list is only a necessary condition. It gives no existence claim about an IDP polytope or common bases.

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

**Nine vertices.** Among minimum supports maximize the number of coordinates mixed on the three extra copies. Then the support must have rank eight. The [three-double argument](../README.md#4-what-survives-at-degree-eleven) gives three distinct doubled positions $D$. The parity kernel injects into their three bits with every nonzero image of weight at least two. Thus it has dimension at most two, and binary rank is at least seven. Rational rank is at least binary rank. Rank nine would already prove ICP. We exclude rank seven as follows.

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

### Reproduce the rank tests

From the parent directory run

~~~sh
python3 eleven/rank_six.py --degree 12 | diff - twelve/rank_six.txt
c++ -O3 -std=c++17 -Wall -Wextra twelve/nine.cpp -o /tmp/icp9
/tmp/icp9 | diff - twelve/nine.txt
~~~
