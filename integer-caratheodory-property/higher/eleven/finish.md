# Eliminating the last 63 profiles at degree eleven

This is the final step of the [degree-eleven proof](README.md). Use the [63 intermediate profiles](triples.txt) in file order, **numbering from zero**. A profile consists of the primitive relation $c$, the multiplicities $m$, and a list $X$ containing every possible nonconstant spatial row after complementing coordinates to make the first bit zero. The actual rows span dimension six, and the old homogenized columns $W$ have rank seven. The target is $b=Wm$.

Suppose ICP fails. Among decompositions with the minimum of eight distinct vertices choose one maximizing the number of coordinates mixed on the three extra copies. The preceding argument shows that these copies lie on three distinct vertices. Every maximizing decomposition must occur on the list up to relabeling, and the tests below preserve this assertion.

## Which replacements preserve the maximum?

Use the tied replacements from [eight.py](eight.py). Each group $(r,t)$ means split $Wr$ by IDP into $\sum_i r_i$ vertices and use that list $t$ times. A retained vertex is a group with $r$ a unit vector. A tie gives eight slots before repeats. All eight vertices must be distinct by minimality.

Consider ties with maximum repetition two. The sums of the three extra copies before and after the move are $We$ and $We'$ where
$$
 e_i=m_i-1,\qquad e'=\sum_{(r,2)}r .
$$
In particular, the mixed coordinates after the move are known **before choosing the splits**. For a row $x$ the test is $x\cdot e'\in\{1,2\}$. It is unchanged by complementation.

If every row of $X$ mixed before is mixed afterwards, then this move cannot lose a mixed coordinate. Maximality has two consequences.

* Delete every row that would gain a mixed coordinate.
* Require a compatible maximizing successor for the move, using the [two-sided rank test](README.md#compatibility). Both representations have the same normalized target, so a coordinate is constant in one precisely when it is constant in the other.

Repeat as row lists shrink. The routines **maximizing_moves** and **close** in [finish.py](finish.py) reduce 63 profiles to 48. We now rule out four of the 48, allowing all 48 as possible successors throughout these four tests.

## Profile 24 uses two simultaneous pairs

Here
$$
\begin{aligned}
c&=(-6,-4,1,1,1,1,2,4), &m&=(1,1,1,2,2,2,1,1),\\
r&=(2,1,0,0,0,0,0,-1), &s&=(3,2,0,0,0,0,-1,-2).
\end{aligned}
$$
The vectors $r,s$ are the negative componentwise floors of $c/4,c/2$ respectively, so $Wr,Ws$ are integral columns of degree two in the cone. Write
$$
 m=(2,2,0,1,1,1,0,0)+r+s+c .
$$
The five retained vertices and $Wr,Ws$ are independent, since their coefficient vectors together with $c$ have rank eight. Split both columns into pairs by IDP.

The joint rank gain over the old span is at most one in a failure. Indeed, modulo the old span each pair sums to zero. At gain two the two pair sums generate all relations on the four images. Thus any relation on the retained five and the four new vertices has equal coefficients within each pair. Collapsing the pairs gives a relation on the independent seven, which forces every coefficient to vanish.

Extend each row $x$ by four bits with pair sums $x\cdot r,x\cdot s$. Lift one occurrence of each of six independent old rows and order the columns within each pair lexicographically on these occurrences. At most one extra lifted row is needed, possibly from another occurrence of an old row type. Keep every allowed lift in the resulting span. Deduplicating by row space gives 1,329 cases.

## Profiles 60, 61 and 62 use a maximizing triple

Each has one required move with five retained singletons and a doubled block of degree three. For every possible maximizing successor, enumerate the bijections to the five singleton positions. The three new vertices are unlabeled, so they can be named in successor order. Allow both orientations of each successor row. Match its five singleton bits to the retained bits and its triple sum to the prescribed block value. Append the three bits to the eight old ones.

For each matching, the old projection must span six spatial dimensions and the successor projection must have homogenized rank seven. After these tests the program checks that the full list of matched rows has spatial rank six or seven. The actual rows may be a proper subset. Their span either equals the full span or has rank six and projects to rank six on the old positions. In the latter case some six matched rows with independent old projections generate it. Enumerate these spans too, keeping every matched row in the chosen span. After removing duplicate row lists this gives 6, 694 and 694 cases respectively.

## Excluding an extended row space

In each case the retained row list $Y$ contains the actual normalized rows and has their span for the branch being tested. We use only implications valid for any such realization.

1. Enumerate the nonnegative integer solutions $a$ for $b$ on the known columns by the [fiber test](README.md#exhausting-the-possible-extensions). A smaller support or an independent support rules out failure. A tie must have rank seven and one of the original 7,855 relation and multiplicity profiles in either sign. An arbitrary tie need not maximize the number of mixed coordinates.
2. Apply the parity saving below to **every** solution, including those with more than eight positive entries.
3. For the residual cases of profile 24, look for a multiset of $2q$ known columns with sum divisible by $q$, for $q=2,3$. Its quotient $h$ has degree two. Find a representation of $b$ using a positive multiple of $h$ and at most five other distinct columns. Splitting $h$ once and reusing that pair gives support at most seven. The code checks the degree and every row of the identity.
4. For the residual triple cases, use **second_pair** from [eight.py](eight.py). After merging identical columns, find an integral half-sum of four distinct known columns passing the independent-use test. Its split has rank gain zero in a failure. Every allowed split fails the fiber test.

### A parity saving valid in all degrees

For any solution with $n$ positive indices, select an even subset $T$ of these indices with bitwise XOR zero. It suffices to check this on $Y$, since the actual rows are included up to complementation, repetition and constants. Replace one copy of each selected vertex by twice an IDP decomposition of their half-sum. If $p$ selected indices were singletons the resulting support is at most
$$
 n-p+|T|/2.
$$
This upper bound remains valid with coincident columns because it counts indices before merging. Twice the guaranteed saving is the sum over $T$ of weight $+1$ for a singleton and $-1$ otherwise. Starting with the empty subset, the program processes each positive index once, keeping the maximum weight for each pair of XOR and cardinality parity. It rejects if the maximum $D$ at zero XOR and even parity satisfies $2n-D<16$.

## Result

The [recorded run](finish.txt) assigns each case to its first successful test.

| Profile | Fiber | Parity | Direct degree-two identity | Further pair split |
|---:|---:|---:|---:|---:|
| 24 | 1,239 | 76 | 14 | 0 |
| 60 | 6 | 0 | 0 | 0 |
| 61 | 678 | 14 | 0 | 2 |
| 62 | 678 | 14 | 0 | 2 |

Delete these four profiles. Repeating the maximizing successor test leaves successively 22, 11 and zero of the other 44. A maximizing decomposition would have to survive every step. This contradiction proves the degree-eleven assertion.
