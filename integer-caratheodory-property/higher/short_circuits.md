# An all-degree result for short affine circuits

**Theorem (computer-assisted draft).** Let $P$ be a binary polytope with IDP. If every minimally affinely dependent subset of its vertices has at most six members, then $P$ has affine ICP in every degree.

This applies to a common-base hull of two strongly base orderable matroids under the stated circuit hypothesis. These are **affine circuits of the vertex configuration**, unrelated to a size limit on circuits of the two input matroids. The extra hypothesis is substantive. For example, the common bases of two identical partition matroids choosing one element from each of six pairs give a six-cube. The origin, six unit vectors and all-ones vector in this cube form an eight-vertex circuit.

One may check the hypothesis just on the smallest face containing the normalized target. IDP passes to faces because equality in a supporting inequality forces equality for every summand. In particular a face of affine dimension at most four satisfies the circuit bound automatically, since a circuit in affine dimension $d$ has at most $d+2$ members.

## 1. A local replacement

Homogenize every vertex by prepending 1. Suppose a target fails ICP. Among its integer decompositions choose one minimizing support size, then maximizing support rank. Every circuit in this support has size six and primitive coefficients of type $A,B,C$ by [Section 2](README.md#2-supports-of-at-most-six-in-every-degree). There is at least one such circuit. Apply that section to the **subtarget** consisting of all copies of its six vertices, leaving all others untouched. A local replacement of cost below six, or a tie that collides with an untouched vertex, is impossible.

Write $F$ for the span of the six columns. By IDP the half-sum of their four odd positions is $h=U+V$. Recall the boundary representation there. It retains at most four old vertices, dropping an even and an odd position, and uses a positive number of copies of $h$. The retained vertices together with $h$ are independent. Thus exactly four are retained, and together with $h$ they span $F$.

If the split stays in $F$, the unit-basis certificates in [six.py](six.py) give cost at most five, except in two cases of type $B$. In the exceptions the tied replacement retains rank five locally, with the same span, and cannot have type $B$. Indeed any five of its six vertices are independent by minimality, and the verifier checks all six-subsets containing the two split vertices. So we can restart on that sextuple, now of type $A$ or $C$, with the same global rank and support size.

For **any** circuit of type $A$ or $B$ in the polytope the split must stay in its span. Otherwise the eight columns have exactly two independent relations, the original one and the four odd positions summing to $2U+2V$. Cancel the unique coefficient $-3$ between these relations. All seven other coefficients are nonzero, and the space of relations vanishing at the canceled position is one-dimensional. This gives a forbidden seven-circuit.

It remains to consider type $C$ and a split outside $F$. Order the old columns as $A_0,L_1,L_2,M_1,M_2,B_0$ and write $L=L_1+L_2$, $M=M_1+M_2$. We have
$$
 -2A_0-L+M+2B_0=0,\qquad L+M=2U+2V.
$$
The new six span $F+\langle U\rangle$. Maximal rank therefore forces $U$ into the span of the entire original support.

## 2. At most two other columns are needed

Choose a minimal subset $X_1,\ldots,X_p$ of the untouched support spanning $U$ modulo $F$. It is independent modulo $F$, and $p\ge1$. With $a_i$ the six old columns and $c=(-2,-1,-1,1,1,2)$, write
$$
 U=\sum b_i a_i+\sum t_j X_j,\qquad
 V=\sum (o_i/2-b_i)a_i-\sum t_j X_j,
$$
where $o_i$ indicates odd $c_i$ and every $t_j\ne0$.

At least one of the two lists $b_i/c_i$ and $(o_i/2-b_i)/c_i$ is nonconstant since their sum is nonconstant. Use that list, say the first one. For each value $z$ with multiplicity $q$, replace $b$ by $b-zc$. The relation expressing $U$ then has $1+p+6-q$ nonzero entries and is a circuit. Indeed the remaining old columns form a proper independent subset and the $X_j$ are independent modulo $F$. Hence $q\ge p+1$. There are at least two values among six positions, giving $p\le2$.

## 3. The finite reduction

The six old columns, $U,V$ and the $p$ auxiliaries have rank $5+p$. After the boundary replacement, the four retained columns and $U,V,X_1,\ldots,X_p$ have that same rank. Their unique primitive relation is again of type $A,B$ or $C$ padded with $p$ zeros. All auxiliary coefficients are nonzero and the coefficients on $U,V$ differ, by projection modulo $F$ and minimality of the auxiliary set.

[short_circuits.py](short_circuits.py) uses zero-based positions. By reversing the original relation and permuting equal entries, take the two dropped positions to be $0$ and either $1$ or $3$. Enumerate the padded relation in all orders on the retained and new positions, inserting zeros in the two dropped positions. Denote it by $e$. Together with the two displayed original relations $c,d$, padded as necessary, this gives a basis of the relation space. The verifier requires rank at least $4+p$ among the binary rows perpendicular to all three with first bit zero, allowing each spatial coordinate to be complemented.

Put $g_i=(c_i,d_i,e_i)$. For every pair $i,j$ test the relation whose $k$th coefficient is $\det(g_i,g_j,g_k)$. If nonzero this is a circuit, since imposing zeros at $i,j$ leaves a one-dimensional relation space. Reject if its support exceeds six. The [run](short_circuits.txt) leaves no case at $p=1$ and twelve ordered cases at $p=2$. In each survivor the program checks by rank that the known relations imply, up to swapping $U,V$ or the two auxiliaries $X,Y$,
$$
 M+2B_0-2U=N,\qquad N=X+Y\quad\text{or}\quad N=3X-Y.
$$

## 4. Both forms lead to contradictions

**Symmetric form.** The three equations give
$$
 L=B_0+U+V-A_0,\qquad M=A_0+U+V-B_0,\qquad X+Y=A_0+B_0+V-U.
$$
Let $x,y,z$ be the minimum multiplicities in the pairs $L,M,X+Y$ respectively. Substitute the right sides for $a,b,c'$ copies of these pairs. The changes on $A_0,B_0,U,V$ are
$$
 -a+b+c',\quad a-b+c',\quad a+b-c',\quad a+b+c'.
$$
If $x,y,z$ satisfy the triangle inequalities take $(a,b,c')=(x,y,z)$. Three old vertices disappear and at most two new ones enter. If $x>y+z$, take $b=y,c'=z$ and $a=\min(x,y+z+m_{A_0})$. The last two pairs lose a vertex each and either the first pair loses one or $A_0$ disappears. The case $y>x+z$ is symmetric. If $z>x+y$, take $(x,y,x+y)$. Two vertices disappear and only $V$ enters. Each move contradicts minimality.

**Asymmetric form.** The relation $M+2B_0-2U-3X+Y=0$ is a type $A$ circuit. Its five old or split columns excluding $Y$ (namely $M_1,M_2,B_0,U,X$) are independent since $X,Y$ are independent modulo $F$, $U$ uses both modulo $F$, and the three old columns are independent. By Section 1 the IDP split of $(M+X+Y)/2$ stays in its span.

The ten known columns have rank seven. Choose six spatial rows preserving that rank together with the homogenizing row and complement to make $A_0$ spatially zero. The verifier enumerates all such bases of binary rows perpendicular to the three relations, then all ordered binary pairs summing to the projected half-sum. There are four bases and 128 splits. Every extension has a seven-subset of rank six with each six-subset independent. Projection is injective on the whole span including the split, so this is a forbidden circuit in $P$. This finishes the proof.

Run `python3 six.py` and `python3 short_circuits.py` here with Python 3.10+ and assertions enabled. Both use integer arithmetic throughout.
