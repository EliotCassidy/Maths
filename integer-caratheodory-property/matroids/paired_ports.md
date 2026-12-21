# A necessary weight bound for rank-three matching failures

Consider the [two-sided matching problem](two_networks.md) with both port matroids SBO of rank at most three. This class includes arbitrary pairs of rank-three SBO matroids, with parallel classes allowed. If the matching statement fails, minimize the total number of ports and then the degree $k$ within this class. Let $m$ be the smallest strictly positive count among the varying edge bits, the port coverage bits and their complements at a failing target.

**Claim (computer-assisted).** Such a failure must satisfy $3m\le k$. This is a restriction on a *minimal matching instance*. It is not a degree bound on the entire conjecture.

## Path reduction

Both sides in a minimal failure have simple rank-three port matroids with all ports varying and each point on at least two long lines. Indeed deletion, contraction, merging parallel classes and removing points on at most one long line preserve the rank bound and decrease the port count, as in the [matching proof](rank_three_network.md#reductions-on-the-port-matroid). A side of rank at most two can be moved into the graph as a gammoid, leaving the one-sided theorem. The same six-point obstruction as in that proof gives at least seven ports per side.

Suppose $k<3m$. Delete edges of zero count and fix edges of count $k$. Each remaining required vertex has degree two and each port has degree one, using the unused port count as an additional part of the sum $k$. Thus the remaining graph consists of cycles and paths pairing the ports. A matching chooses alternating edges in each component. Cycles are independent binary choices. On paths between opposite sides the endpoint bits agree. On paths on the same side they are complements. Each other edge of the path is either a selected endpoint bit or its complement, so the bit description recovers all scaled integral data and preserves affine independence.

Write $c$ for the number of opposite-side paths. There are equally many same-side paths on each side, say $t$, by the equal port rank totals. Each side has $n=c+2t\ge7$ ports and the common bits have total weight $(3-t)k$. Thus $c>0$ (otherwise $t=3$ and $n=6$), so $t<3$ and $cm\le(3-t)k<3(3-t)m$. Hence $7\le n<9-t$.

If $t=0$, the common bits describe the intersection of two simple rank-three SBO base polytopes after relabelling. The [simple rank-three theorem](simple_rank_three.md) applies, and the independent cycle bits can be attached by the [product argument](../higher/dimension_five.md#larger-systems-joined-along-a-binary-coordinate).

## Five common bits and two complementary pairs

The only remaining case is $t=1$, $c=5$, $n=7$. Each side has five common points and a private pair. Each matching selects two common points and one point from each private pair. All long lines are triples. Indeed every point on a long line of size $h$ needs a distinct outside pair on a second line, so $h\le\binom{7-h}2$.

Choose a port bit of weight $m$. If the minimum comes from a cycle with no port, first discard the independent cycles by the product argument and use the minimum over paths. It is still greater than $k/3$. A complement of a private bit is the other private bit. No common point can have weight $k-m$ since the remaining four would have total $k+m<4m$. Thus an actual port of weight $m$ exists. Work with the paths alone, and require this port to be selected by each of the $m$ matchings removed.

For a line $H$ its demand is $2m-2k+w(H)$ as in the [simple case](simple_rank_three.md#the-amount-to-remove), where $w$ now denotes port counts. A line using just common points has nonpositive demand, since the total common count is $2k$ and two other common points weigh at least $m$ each. A line containing a private pair is always met and has demand at most $m$. A line with one private point $i$ has demand at most
$$
 \alpha_i=w_i-m,
$$
since the other two points together weigh at most $2k-3m$. The four excesses are nonnegative and paired by $\alpha_i+\alpha_{i^*}=k-2m<m$, where $i^*$ denotes the other member of the pair.

The [finite check](paired_ports.py) enumerates all systems of long lines, retaining those with pairwise intersection at most one, no four-line obstruction and each point covered at least twice. These are necessary tests. There are 420 labelled systems. Permuting the common points simultaneously and the first pair leaves four representatives on the first side, with the second side still ranging over all 420 systems. For each of these pairs test all nine choices of the required point. A triple is allowed precisely when it is not one of its side's listed lines.

In 14,780 cases one eligible matching meets every line with one private point. In the remaining 340, for every possible order of the four excesses the check finds two eligible matchings $U,V$ with the following properties.

* For each such line missed by $U$, $V$ meets it once.
* Whenever $U$ misses a line with private point $i$ and $V$ misses one with private point $j$, we have $\alpha_i\le\alpha_{j^*}$.

The eight orders tested suffice. Order by increasing excess, breaking ties oppositely on complementary points. At the common midpoint put one member of each tied pair on each side of the midpoint in reverse orders. The zero-based ranks of partners then sum to three.

Let $a$ be the largest positive demand missed by $U$, or zero if none. Take $a$ copies of $V$ and $m-a$ of $U$. Every line missed by $V$ has demand at most $m-a$, by the second property and $\alpha_i+\alpha_j\le k-2m<m$ when both miss lines. All other demands hold by construction. If $a>0$, one defining inequality becomes tight and distinguishes the matchings. The residual is integral and feasible at degree $k-m$ on the opposite bit face. Induction in degree and the two distinguishing equations give affine independence. Reattach the free cycle bits by products. This contradicts failure.

From this directory run `python3 paired_ports.py` with assertions enabled and compare [the recorded counts](paired_ports.txt). The separate count-vector check in the same file verifies the two-demand geometry from the simple proof.
