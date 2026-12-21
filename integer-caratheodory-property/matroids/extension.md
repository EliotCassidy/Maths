# Sparse paving pairs of arbitrary ground-set size

**Theorem (computer-assisted proof draft).** The intersection of the base polytopes of any two sparse paving matroids on the same ground set has affine ICP in every positive degree. The rank, corank and ground-set size are unrestricted. No orderability hypothesis is needed. The numerical part is confined to the seven-element lemma. The argument for larger ground sets is by induction.

Use the notation and the computer-verified seven-element lemma of [the finite proof](README.md). Write $r$ for rank, $n$ for ground-set size and $t=\min(r,n-r)$. For two $r$-sets put $d(F,G)=|F\setminus G|$, a metric whose maximum is $t$. In each of the two forbidden families distinct members have distance at least two.

Suppose a counterexample exists. Minimize $n$ among all failures. The two ranks agree because the intersection is nonempty. The small cases in the finite proof imply $t\ge3$. No coordinate or forbidden-set inequality is tight at the normalized point, since coordinate faces are smaller instances and forbidden-set faces reduce to bipartite graphs. By simultaneous duality, assume
$$
   m=\min_i\{w_i,k-w_i\}=w_e>0.
$$
This convention allows $r>n/2$. For each forbidden set write $s_F=(r-1)k-w(F)$. A sufficient step is to find an allowed $r$-set $V$ containing $e$ such that
$$
      s_F\ge m\big(d(F,V)-1\big)\qquad\text{for every forbidden }F. \tag{1}
$$
Indeed, the residual $w-m\chi_V$ then belongs to the dilation by $k-m$ of the coordinate face $x_e=0$. The box follows from the definition of $m$ and $0<m<k$. Peeling gives the contradiction.

If two forbidden sets have distance $d\ge2$, then
$$
\begin{aligned}
 w(F)+w(G)&=rk-w(E\setminus(F\cup G))+w(F\cap G)\\
 &\le rk-(n-r-d)m+(r-d)(k-m),\\
 s_F+s_G&\ge(n-4)m+(d-2)(k-2m)\ge (n-4)m. \tag{2}
\end{aligned}
$$
In particular a collection with all slacks strictly below $(n-4)m/2$ has pairwise distance one, so has at most two members, one per family.

## Rank and corank differ by at least two

Here $n\ge2t+2$. Only sets with $s_F<(t-1)m$ need attention in (1). By (2) there are at most two. If there are none, extend any $(r-1)$-set containing $e$ to an allowed set. At most two extensions are forbidden, among $n-r+1\ge4$ possible extensions.

If there is just one such $F$, take a neighbor of $F$ containing $e$. When $e\notin F$, add it and remove any element of $F$. Otherwise remove a fixed element other than $e$ and add any element outside $F$. In either list the candidates have pairwise distance one and are all neighbors of $F$. At most one is forbidden by the other family.

If there are two, write $F=C+a,G=C+b$ with $|C|=r-1$, where plus denotes adjunction. If $e\notin F\cup G$ take $C+e$. If $e\in C$ take $C+c$ for any $c\notin F\cup G$. If $e$ equals $a$ or $b$, take $(C\setminus\{c\})\cup\{a,b\}$ for any $c\in C$. These are neighbors of both forbidden sets, hence allowed by both families. This proves (1).

## Equal rank and corank

Here $n=2r$. The finite proof covers $r\le4$, so assume $r\ge5$. By (2) at most two forbidden sets have $s_F<(r-2)m$. Such a set avoids $e$, since otherwise $w(F)\le m+(r-1)(k-m)$.

If there are none, choose an $r$-set through $e$ avoiding forbidden sets and their complements. There are $\binom{2r}{r}/2$ candidates. Counting $(r-1)$-subsets bounds each forbidden family by $\binom{2r}{r}/(r+1)$ and each forbidden set excludes only one candidate through $e$. This suffices. All forbidden sets now have distance at most $r-1$ from the choice.

With one such $F$, or two with both slacks at least $m$, try $F-f+e$ for the $r$ choices of $f\in F$. At most one choice is forbidden, at most two are forbidden complements, and any second exceptional set is at distance at most two from the choice. Thus (1) holds.

Finally, if there are two such sets $F,G$ and $s_F<m$, take $V=(F\cap G)+e$. It is allowed and adjacent to both. Only its complement $H$ could still cause trouble. It uses one point of $F$ and omits $e$ outside $F$, so
$$
 w(H)\le(k-m)+(rk-w(F)-m)=2k+s_F-2m.
$$
Consequently $s_H\ge(r-3)k+2m-s_F>(r-1)m$ for $r\ge4$, using $k\ge 2m$. This finishes the equal case.

## Rank and corank differ by one

Here $n=2t+1$. The [seven-element certificate](README.md#positive-result-for-sparse-paving-pairs) and duality settle $t=3$. Assume $t\ge4$. Call $F$ dangerous if $s_F<(t-1)m$ and low if $s_F<(t-2)m$.

If there is a low $F$, every other dangerous set is adjacent to it, by (2) with $(n-4)m=(2t-3)m$. With two low sets there is no third dangerous set, since a triangle of forbidden sets is impossible. Take an allowed common neighbor through $e$ as in the first case above. With only one low set, take an allowed neighbor of it through $e$. All other dangerous sets have distance at most two from this choice and slack at least $(t-2)m\ge m$. In either case (1) holds.

Hence assume **no low set**. Only distance $t$ can obstruct (1). We will use two adjacent allowed bases through $e$ when one base alone does not work.

### Splitting the copies of one element between adjacent bases

For an allowed $V$ through $e$, define its deficit
$$
 \delta(V)=\max\big(\{0\}\cup
 \{(t-1)m-s_F:\ F\in\mathcal F,\ d(F,V)=t\}\big).
$$
It is an integer in $[0,m]$. If it is zero, use (1). Otherwise choose a maximizing forbidden set $F_V$.

Suppose two adjacent allowed bases $V,W$ containing $e$ satisfy
$$
 \delta(V)+\delta(W)\le m
 \quad\text{and no forbidden set has distance }t\text{ from both.} \tag{3}
$$
We can assume both deficits positive. Use $a=\delta(V)$ copies of $W$ and $m-a$ of $V$. Put $z=w-a\chi_W-(m-a)\chi_V$. The box constraints for $z$ at degree $k-m$ follow from $m\le w_i\le k-m$. Also $z_e=0$ and $z(E)=(k-m)r$.

A forbidden set at distance at most $t-1$ from both costs at most $(t-2)m$ in slack. One at distance $t$ from $V$ has distance exactly $t-1$ from $W$, so it costs $(t-1)m-a$, at most $s_F$, with equality for $F_V$. The reverse case costs $(t-1)m-(m-a)\le s_F$ by (3). Thus $z$ belongs to the required dilate of the deletion face and is tight on $F_V$.

Apply induction on the deletion face. All summands have $e$-coordinate zero and are tight on $F_V$. In any affine dependence after adjoining $V,W$, the $e$-coordinate forces their two coefficients to sum to zero. The slack on $F_V$ differs by one between them, so both coefficients vanish. The rest vanish by independence. This proves ICP in case (3).

### Finding the adjacent pair

For the counting argument only, encode an $r$-set $A$ by the $t$-set $A^*=A$ for $r=t$ and $A^*=E\setminus A$ for $r=t+1$. This preserves distances. The forbidden families in this encoding still have no adjacent members within a family. Distance $t$ means disjointness. We seek a $(t+1)$-set $U$ such that

* $H=E\setminus U$ is not a forbidden encoded set, and
* at least three of the $t$-subsets of $U$ encode allowed bases containing $e$.

For $r=t$ choose $H$ avoiding $e$. For $r=t+1$ choose $H$ containing $e$. An allowed $H$ with the required membership exists, since one can choose three mutually adjacent $t$-sets with that membership, and at most two are forbidden. For example fix a $(t-1)$-set with the required membership and extend it in three ways without using $e$ as a new element.

When $r=t+1$ all $t+1$ subsets of $U$ encode bases through $e$ before testing forbidden sets. When $r=t$, exactly $t$ do. At most two are forbidden, as these subsets form a clique. This gives three choices except possibly for $r=t=4$.

For that exception there are $\binom84=70$ possible $H$ avoiding $e$. In each family at most $\binom83/4=14$ are forbidden by counting triples. Hence at least 42 choices of $U$ have allowed complement. In a single family, the forbidden four-sets through $e$ induce triples on eight points with each pair used at most once. At any point at most three such triples occur, so there are at most $8\cdot3/3=8$ triples. Each corresponding four-set lies in five possible $U$. Across both families there are at most $2\cdot8\cdot5=80$ incidences, fewer than $2\cdot42$. Thus some eligible $U$ loses at most one of its four through-$e$ choices.

Take three resulting bases. They are pairwise adjacent. For any two, their encoded union is $U$, so the only encoded set disjoint from both is $H$, which is allowed. If all three deficits are positive, the three maximizing forbidden sets are therefore distinct. Two, say $F_V,F_W$, lie in the same family and hence have distance at least two. By (2),
$$
 \delta(V)+\delta(W)
 =2(t-1)m-s_{F_V}-s_{F_W}
 \le 2(t-1)m-(2t-3)m=m .
$$
This gives (3) and completes the induction.

## Scope of the two-base argument

The independence step only uses the coordinate $e$ and a second tight inequality distinguishing the two bases. In an arbitrary common-base intersection the same step works whenever the segment of feasible splits on one exchange edge is nonempty and the deletion face has ICP. Indeed every rank inequality changes by at most one on a single-element exchange, so this interval has integral endpoints. At an interior endpoint of the original segment a tight inequality distinguishes the bases. What sparse paving supplies is the existence of a suitable edge through the minimum coordinate, proved above in the only remaining size. There is no assertion that arbitrary strongly base orderable pairs admit such an edge.
