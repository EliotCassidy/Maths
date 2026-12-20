# Sparse paving pairs of arbitrary ground-set size

**Proposition.** Two sparse paving matroids of the same rank on a common ground set have ICP for their base-polytope intersection whenever the rank or corank is at most three. More generally, if any sparse paving pair fails, a counterexample of smallest ground-set size must have rank and corank differing by exactly one, with both at least four.

Use the notation and the computer-verified seven-element lemma of [the finite proof](README.md). Write $r$ for rank, $n$ for ground-set size and $t=\min(r,n-r)$. For two $r$-sets put $d(F,G)=|F\setminus G|$, a metric whose maximum is $t$. In each of the two forbidden families distinct members have distance at least two.

Suppose a counterexample exists. Minimize $n$, either within the class $t\le3$ for the first claim or among all pairs for the second. The small cases in the finite proof imply $t\ge3$. No coordinate or forbidden-set inequality is tight at the normalized point, since coordinate faces are smaller instances and forbidden-set faces reduce to bipartite graphs. By simultaneous duality, assume
$$
   m=\min_i\{w_i,k-w_i\}=w_e>0.
$$
This convention allows $r>n/2$. For each forbidden set write $s_F=(r-1)k-w(F)$. We need only find an allowed $r$-set $V$ containing $e$ such that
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

The only remaining ground-set size is $2t+1$. For $t=3$ the seven-element certificate and duality settle it, proving both assertions. For larger $t$, inequality (2) leaves room for several sets with slack between $(t-2)m$ and $(t-1)m$. The proof does not supply a simultaneous choice avoiding distance $t$ from all of them. The minimality statement is a reduction, not a proof for arbitrary pairs with a large difference between rank and corank.
