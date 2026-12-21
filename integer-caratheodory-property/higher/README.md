# Integer Carathéodory through degree eleven

## Result and scope

**Theorem (computer-assisted research draft).** Let $P$ be a 0–1 polytope with the integer decomposition property (IDP). Every integral $w$ in $kP$, for $1\le k\le 11$, is a sum of $k$ vertices whose distinct members are affinely independent. The dimension is unrestricted.

**Application.** Let $P=B(M_1)\cap B(M_2)$ for two strongly base orderable matroids on the same finite set. The matroid intersection theorem gives the common-base hull. The IDP theorem for this class is recalled immediately before Question 1 in [Gijswijt–Regts, JCTB 102 (2012), p. 69](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/gijswijt%2Bregts.pdf#page=8). Consequently the theorem applies to this question, including **degree eleven**. No additional hypothesis on representability, rank, corank or number of elements enters. The all-degree question remains unresolved here.

The [degree-eleven verification](eleven/README.md) finishes the proof below. Separate all-degree arguments cover [common-base intersections with IDP on faces of dimension at most five](dimension_five.md) and [binary IDP polytopes with affine circuits of size at most six](short_circuits.md).

The [dimension-six extension](dimension_six.md) proves the common-base result with IDP through degree fifteen on faces of affine dimension at most six. For [degree twelve in arbitrary dimension](twelve/README.md), all seven-vertex profiles are excluded. The remaining cases have minimum support eight or nine.

The [seven-element theorem](../matroids/seven_elements.md) combines the dimension bound with the sparse paving certificates. The [sparse paving proof](../matroids/extension.md) covers all ranks. Both [coordinate splitting](splitting.md) and [projection and lifting](projections.md) give sufficient conditions in arbitrary dimension.

For clarity, the standard reduction from common coloring to IDP replaces each element $e$ by $w_e$ labelled parallel copies, deleting zero-weight elements. Each expanded matroid is $k$-colorable by the matroid partition theorem, since the number of copies of any subset is at most $k$ times its rank. The rank remains the original rank $r$ because $w(E)=kr$. Strong base orderability survives these operations. On bases of the expanded matroid the underlying exchange bijection lifts by using the indicated copies, including the forced matches on common underlying elements. The [Davies–McDiarmid common coloring theorem, recalled here](https://arxiv.org/abs/2302.01445) gives $k$ common independent color classes. Each has size $r$ by the total, so forgetting the labels gives the required IDP. The proof through degree eleven uses only IDP and binary coordinates after this reduction.

### What the proof excludes in every degree

Write $s$ for the **least** number of distinct vertices in any decomposition of this particular target. It is not a bound on the number of vertices of $P$. The proof gives the following necessary conditions on any failure of affine ICP.
$$
                  7\le s\le k-3.
$$
For $k=10$ the only remaining possibility $s=7$ is ruled out separately. For $k=11$ the first cases to consider are $s=7,8$. The proofs below do not assume that a smaller-support decomposition is automatically independent.

## 1. Parity and a strictly increasing distance

Prepend 1 to every vertex. Write the resulting columns as $a_i$, and write $b=(k,w)=\sum_i m_i a_i$ with $m_i\ge1$ and minimum support $s$. All lattice points of $P$ are vertices by binarity. If there is no independent decomposition, every minimum-support representation has a nonzero primitive integral relation, obtained by clearing denominators and dividing by the gcd. Reducing modulo two gives a nonempty set $T$ of distinct columns with even sum. Any such $T$ has even cardinality at least four, since the columns are distinct, binary, and homogenized.

By IDP, $\tfrac12\sum_{a\in T}a$ is a sum of $|T|/2$ columns. Replacing one copy of each member by two copies of that sum shows that **at most half of $T$ can be singletons** (vertices of multiplicity one). Otherwise support decreases. This holds in every minimum-support representation. In particular $k-s\ge2$.

Suppose $k-s=2$. There must be two doubled vertices $a,b'$ with all others single. Choose a minimum-support decomposition maximizing the Hamming distance between these two. Necessarily $T=\{a,b',x,y\}$ with $x,y$ single. Set
$$
     D=a+b',\qquad Q=x+y,\qquad h=(D+Q)/2=u+v
$$
using IDP. If $D=Q$, the two singles can be replaced by the two doubles, reducing support. Otherwise at each coordinate where $D=1$ also $Q=1$, and wherever $D\ne Q$ the two values are 0 and 2 in some order. Thus $h$ has strictly more entries equal to 1 than $D$. Replacing $T$ by two copies of $u+v$ leaves $a,b'$ single and removes $x,y$. The two new columns must be distinct and absent from the retained support by minimality. They form the new doubled pair, whose distance is the number of ones of $h$. This contradicts maximality and proves $s\le k-3$.

## 2. Supports of at most six, in every degree

A *circuit* is a minimally dependent set of columns. Its primitive integer relation $c$ is unique up to sign. If all positive entries of $c$ are one, subtract the relation multiplied by the least multiplicity on that side. At least one vertex disappears, contradicting minimality. The negative side is treated by reversing signs.

The short finite check in [six.py](six.py) gives no remaining circuit on at most five columns. On six there are just the three possible coefficient patterns below, up to sign and permutation.
$$
\begin{aligned}
 A&=(-3,-2,1,1,1,2),\\
 B&=(-3,-1,-1,1,2,2),\\
 C&=(-2,-1,-1,1,1,2).
\end{aligned}
$$
Indeed, a circuit on $n$ columns has rank $n-1$. Select the first row and $n-2$ spatial coordinates preserving rank. Complement coordinates to make the first vertex zero. These operations preserve the kernel. Enumerate the remaining $n-1$ distinct nonzero vertices of the $(n-2)$-cube as an unordered subset. The signed maximal minors recover the unique relation if all are nonzero. This is the function `patterns`, with 3,003 subsets for $n=6$. The orientation used above is the lexicographically smaller sorted sign.

Suppose a minimum support has size six and is dependent. It is one of these circuits. Denote the matrix of its columns by $V$, in the order displayed. Write $a$ for the vector whose four ones indicate the odd entries of $c$ and put $h=Va/2=u+v$ by IDP. Both $u,v$ are homogenized vertices of $P$.

**A boundary representation.** Let $t=\min_{c_i>0} m_i/c_i$. The vector $m-tc$ is nonnegative with at least one zero. It cannot be integral by support minimality. All positive coefficients are 1 or 2, so $t$ is a strict half-integer and an index $i$ attaining it has $c_i=2$. The fractional part of $m-tc$ is $a/2$. Let $z=\lfloor m-tc\rfloor$ and let $q$ be the least $z_j$ over odd positions. Then
$$
       b=V(z-qa)+(2q+1)h .
$$
This drops at least the even position $i$ and one odd position $j$. The retained original columns together with $h$ are independent. In a dependence substitute $Va/2$ for $h$. The resulting coefficient vector must be a multiple of $c$, and position $i$ forces the multiple to vanish. Position $j$ then forces the coefficient on $h$ to vanish.

**When a split leaves the original span.** If $u$ lies outside the span of $V$, so does $v=h-u$. Substituting $u+v$ for $h$ preserves independence because any relation forces equal coefficients on $u$ and $v$ after passing to the quotient by that span. This proves the claim in this case.

**When both columns stay in the span.** Project to the first row and four spatial coordinates preserving rank, again complementing to make the first vertex spatially zero. Projection is injective on the original span, so equalities and independence of projected columns lift. The verifier lists every possible set of four independent spatial rows orthogonal to $c$ with first bit zero, then every unordered binary pair summing to the projected $h$. Repeated coordinates and permutations of coordinates need no extra cases. Let $W$ be the set of six projected columns together with this pair, omitting duplicates.

For each such $W$, `pulling_order` seeks an order of the columns with this property. For every nonsingular five-column basis $S$ of determinant of absolute value greater than one there is a column $j$ outside $S$ for which the move
$$
     e_j-\sum_{i\in S} (W_S^{-1}W_j)_i e_i
$$
has positive first nonzero entry in that order. The program multiplies this move by $\det(W_S)^2$, computes it by Cramer's rule, and checks that its image is zero.

Why does this suffice? Lexicographically maximize the nonnegative real coefficients representing the projected target in this order. A maximum exists by the fixed total. Its positive support is independent, since otherwise one sign of a sufficiently small kernel move improves it. For a full basis with strictly positive coefficients the indicated move can be used in a sufficiently small positive amount. Thus every such optimal basis has determinant $\pm1$. The cones of these unit bases cover the entire cone of $W$. Indeed targets outside the finite union of proper column spans require full bases, are dense in the cone, and the finite union of unit basis cones is closed. An integral projected target therefore has integral nonnegative coordinates on one of these bases. Its support is at most five, impossible here.

The [exact output](six.txt) gives orders in all four cases of type A, all 48 of type C and six of eight of type B. In the two remaining type B cases, $|W|=7$ and the verifier checks that **no six-subset containing both $u,v$ has type B**. Use the boundary representation above. Any tie in support size has six columns and contains both new columns. If dependent, this minimum support has type A or C, already excluded, applying the argument anew in the original polytope. This finishes the all-degree six-column proof and therefore the proof through degree nine.

## 3. Seven columns at degree ten

This last step is finite and uses [seven.py](seven.py). The verifier requires no generated input or floating-point decisions.

### Rank and candidate states

Any five columns of a minimum support are independent by Section 2's small-circuit check. Seven dependent columns therefore have rank five or six. If rank five, choose four spatial rows together with the homogenizing row as a row basis. Each spatial row has three or four ones, since five equal bits would place five columns in a subspace of rank at most four. Complement each to have three ones. Two such rows differ in three or four positions, since either agreement or disagreement on five columns imposes a linear equation there. Their distance is even, hence four, so the two triples intersect in exactly one element. The verifier checks all 1,050 unordered choices of four such triples on seven positions. Each has a dependent five-subset. Thus **rank is six** in every tied representation.

Let a state be the sorted primitive relation $c$ and its corresponding multiplicities $m$. Order equal coefficients by increasing multiplicity and choose the lexicographically smaller sorted sign. There may be one zero in $c$ for a six-column circuit. Its entries have absolute value at most six. A maximal minor on the homogenizing row and five independent spatial rows is a six-by-six determinant. Replacing spatial rows $r$ by $2r-\mathbf1$ multiplies it by $2^5$ and gives a sign matrix. Hadamard bounds its absolute determinant by $6^3$, so the original integer determinant is at most six in absolute value.

`possible_states` enumerates all primitive possibilities in this range with zero sum and all positive multiplicities summing to ten, modulo these orderings. It excludes unit-sided relations, immediate support reduction via $m\pm c$, and violations of the half-singleton rule of Section 1. It also checks the following rank condition.

Every original spatial coordinate determines a binary row $x$ on the seven columns with $x\cdot c=0$. Replace $x$ by its complement if its first bit is one and omit constant rows. The set of remaining row types has rational rank five, since the homogenizing row accounts for the sixth dimension. The initial allowed set $X_p$ for a state $p$ contains every such nonzero normalized row. Throughout the verifier $X_p$ is an **overestimate** of the rows possible in an actual representation of state $p$.

### Forced alternative representations

For any positive integer denominator $q$ and $0<j<q$ put $r_i=-\lfloor jc_i/q\rfloor$. For a matrix $V$ of the seven columns,
$$
      Vr=V\{jc/q\}
$$
where braces mean coordinatewise fractional parts. Thus $Vr$ is an integral cone point of degree $d=\sum r_i$, and IDP writes it as a block of $d$ vertices. The code uses denominators from the absolute entries of $c$. It tries one or two such blocks with positive integer repetition counts $t_b$ and looks for identities
$$
       l=m-\sum_b t_b r_b+D c\ \ge0, \qquad -10\le D\le10.
$$
Only the displayed finite choices are needed. There is no assumption that this lists all possible replacements. The same decomposition of a block can be used for every repetition. The cost in distinct vertices is at most
$$
       |\operatorname{supp} l|+\sum_b d_b .
$$
Below seven, this contradicts minimality. At seven, all listed vertices must be distinct, and the new state must itself be a possible minimum support. Above seven the move gives no test. Direct reductions leave 68 of the 368 initial states.

### Row compatibility

For every tied move the code enumerates candidate successor states and all alignments respecting multiplicities. It retains the indices $I$ with $l_i>0$ in order. The new positions then consist of the blocks. Permuting indices within a block preserves its sum and is immaterial here. For an original coordinate, its old bits $x$ prescribe the successor bits on retained vertices and the sum of bits in each new block. The joint signature is
$$
    \big(x|_I,\;(x\cdot r_b)_b\big).
$$
A normalized successor row must match that signature or its simultaneous complement, which flips retained bits and replaces each count $a_b$ by $d_b-a_b$. This accounts for a change of first column in the two normalizations. A nonconstant coordinate stays nonconstant since its total is strictly between zero and ten in both representations.

For an alignment to be possible, the projections of its compatible row pairs onto **each** side must have rank at least five. For each move take the union of source rows over alignments passing this necessary condition, and intersect $X_p$ with that union. Delete states of rank below five and iterate. This is sound even when the allowed rows combine many different hypothetical instances. In an actual instance, for each move at least one alignment simultaneously accommodates all actual coordinates, and both actual row sets have rank five. Induction over deletions shows that actual rows cannot be removed.

### The last two states

The first pruning leaves just
$$
\begin{aligned}
 &((-3,-1,-1,1,1,1,2),(1,1,2,1,2,2,1)),\\
 &((-2,-1,-1,0,1,1,2),(1,1,2,2,1,2,1)).
\end{aligned}
$$
In the second state all three tied moves use the same degree-two block $Vr$, with $r=(1,1,1,0,0,0,-1)$. Choose one IDP split $Vr=u+v$ and insist on it in all three moves. For each possible successor alignment, append the bits of $u,v$ to each source row, enumerating both orders and requiring the correct sum and a surviving successor row. Intersect these sets across the three moves, allowing independent successor alignments while retaining the same appended bits. The actual rows must lie in one such intersection with source rank five.

Only four row sets remain. For each, the code finds a multiset of ten of these nine columns using at most six distinct indices and giving exactly the original target on **all** rows in that set. It works also on every subset, on complement rows by equality of the total degree, and on constant coordinates. This contradicts minimality. Deleting the second state and repeating row compatibility deletes the first. The [recorded run](seven.txt) ends with no state. This proves the theorem.

For a check by hand, the four possibilities come in two pairs interchanged by swapping columns 8 and 9 (the new vertices $u,v$). Here are the two representatives, with original columns numbered 1 to 7. The last column gives multiplicities on all nine vertices.

| Normalized rows, each read left to right | Smaller representation |
|---|---|
| `001001001` `001110010` `010110001` `011000110` `011011011` `011100101` | $(3,1,3,1,1,0,0,0,1)$ |
| `001001001` `010101010` `010110001` `011000110` `011011011` `011100101` | $(1,0,3,3,1,1,0,1,0)$ |

For every listed row its dot product with the indicated vector equals its dot product with $(1,1,2,2,1,2,1,0,0)$. Both replacements retain only six distinct vertices.

## Reproduction and limitations

Run from this directory with Python 3.10 or later and assertions enabled.

```sh
python3 six.py
python3 seven.py
```

All calculations use exact integers. The finite computations are parts of the proof and should be reviewed alongside the argument. This is an internally checked proof draft, without external peer review or a claim of priority. No exclusion above degree ten follows solely from the seven-column check.

For a second computation run `python3 seven.py --audit`. This switches the rank calculation to elimination modulo 1009 with reversed pivot-column order. It drops the immediate $m\pm c$ and parity exclusions, changes the state traversal, and searches $|D|\le20$. Ranks remain exact over the rationals because every queried matrix is binary with at most seven columns, and Hadamard bounds every minor by $7^{7/2}<1009$. The [audit run](audit-ten.txt) starts from 1,141 states and again ends with zero. The two runs share the replacement logic. They are complementary implementation checks, not independent formal proofs.

## 4. What survives at degree eleven

The remaining support sizes are seven and eight. The [detailed verification](eleven/README.md) treats both.

**Seven distinct vertices.** Run `python3 seven.py --degree 11`. Of 1,113 initial states, 233 survive direct reductions. Row compatibility and shared pair decompositions leave [ten intermediate patterns](eleven.txt). The [iterated split argument](eleven/README.md#seven-distinct-vertices) rules out all ten. It allows representations with more than seven vertices when looking for independence.

**Eight distinct vertices.** The following further reduction works whenever $k-s=3$. The *extra copies* are the three columns left after taking one copy of each distinct member. Choose a minimum support maximizing the number of spatial coordinates at which the three extras are not all equal. If the target fails ICP, this maximizer has **three distinct doubled columns**.

Indeed one quadrupled vertex is excluded by the parity restriction. If there are one triple $a$ and one double $b'$, the only possible nonempty parity relation has size four and uses them both, with two singletons. Make the pair replacement of Section 1. Its new extras are $a,u,v$ in place of $a,a,b'$. Every formerly mixed coordinate stays mixed because $u,v$ differ wherever $a,b'$ differed. At least one formerly constant coordinate becomes mixed, as proved by the strict pair-distance argument. This contradicts maximality.

With three distinct doubles, restrict all mod-two relations to their three positions. This map is injective by the parity restriction. Every nonzero image has weight at least two, so the kernel of the column matrix over $\mathbb F_2$ has dimension at most two. If the dimension is two, its three nonzero images must be $110,101,011$ up to order. Each relation then uses two doubles and two singles. The three pairs of singletons must form a triangle, since the symmetric difference of two is the third. There is also a row constraint. Whenever a pair of doubles agrees and its associated two singles both have the opposite bit, the remaining double must have that opposite bit. Otherwise the pair replacement would create a new mixed coordinate without losing any already mixed one. At least one coordinate of this kind exists for each such relation, since equal pair sums would reduce support directly.

The [rank-six exclusion](eleven/README.md#eight-vertices-of-rank-six) leaves only eight-vertex minimum supports of homogenized rank seven. The [63 intermediate profiles](eleven/triples.txt) constrain a maximizing decomposition. The [final exclusion](eleven/finish.md) uses the known sums of the three extra copies after tied replacements, two simultaneous pair splits and matched triple splits. No maximizer survives. This completes the proof through degree eleven.
