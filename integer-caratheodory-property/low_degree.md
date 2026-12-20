# A uniform low-degree result for the matroid question

**Proposition.** Let $P$ be any 0–1 polytope with the integer decomposition property (IDP). For every $1\le k\le8$, every lattice point in $kP$ has an integer decomposition on affinely independent vertices. There is no bound on dimension here. In particular this applies to intersections of two strongly base orderable matroid base polytopes by the IDP result recalled on [p. 69 of Gijswijt–Regts](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/gijswijt%2Bregts.pdf#page=8).

The only uses of IDP are the existence of the initial decomposition and the decomposition of smaller half-sums. All vertices below are **homogenized** by prepending a 1. Sums therefore record the degree. Every lattice point of a 0–1 polytope is a vertex, since a convex combination equal to a binary vector must agree with it on every coordinate.

## A parity restriction

Fix the target and a decomposition minimizing the number $s$ of distinct columns. If any nonempty subset $T$ of these distinct columns sums to zero modulo 2, its size is even and at least four. By IDP,
$$
  h=\tfrac12\sum_{a\in T}a
$$
is a sum of $|T|/2$ columns. Replace one copy of each member of $T$ by two copies of that decomposition of $h$. At most $|T|/2$ support elements are added, so at most that many members of $T$ had multiplicity one. This restriction applies to **every** minimum-support decomposition of this target.

Suppose the support is dependent. A primitive integral dependence reduces to a nonempty relation modulo 2. Hence there are at least two repeated columns, and $s\le k-2\le6$.

## Small circuits

Take a minimally dependent subset, with primitive relation $c$. If every positive coefficient is 1, subtract the relation as often as possible until a support element disappears. The same applies with signs reversed. Either contradicts minimality.

For clarity, the following is a finite exhaustive lemma with its complete verifier in [circuits.py](circuits.py) and output in [circuits.txt](circuits.txt). Up to order and overall sign the only possibilities on at most six columns with a coefficient of magnitude at least two **on each side** are
$$
 (-3,-2,1,1,1,2),\quad
 (-3,-1,-1,1,2,2),\quad
 (-2,-1,-1,1,1,2).
$$
To reproduce the lemma, for a circuit on $n$ columns complement coordinates so that the first vertex has only zero spatial coordinates. This is an invertible integer row operation using the homogenizing row. Keep that row and choose $n-2$ further rows giving rank $n-1$. Each is binary with first entry zero, and repeats or zero rows cannot help. Enumerate all choices from the $2^{n-1}-1$ possible nonzero rows. The signed maximal minors give a kernel vector. Discard vectors with a zero entry and divide by the gcd. This suffices regardless of the initial dimension. On six columns there are only $\binom{31}{4}=31465$ choices.

Consequently $s=6, k=8$, with two doubled columns and four singles. Every nonzero mod-2 relation on the six columns must have size four and contain both doubled columns by the parity restriction. There is exactly one, since adding two different ones would give a relation missing both doubles. Its support $T$ is the four odd entries of $c$. Write $D$ for the two doubled columns and $b,f$ for the two even entries of the relation (the columns at those positions). With $h=\sum_{t\in T}t/2$, the target is
$$
        2h+b+f+\sum_{t\in D}t .
$$

Suppose the target admits no independent decomposition. Write $h=u+v$ by IDP. The new representation has $u,v$ doubled and the four members of $D\cup\{b,f\}$ single. These six must be distinct by minimality. By the contrary assumption this new support is dependent. Its mod-2 relation must use both doubles and two singles. Therefore **$h$ modulo 2 must equal the sum of two original columns modulo 2**.

## The three patterns

* In the second pattern, write $3a+x+y=z+2b+2f$. Then $h=2a+x+y-b-f$. Modulo 2 this is the sum of $x,y,b,f$. The only other subset of the original columns representing the same residue is $a,z,b,f$, by the uniqueness of the mod-2 relation on the original support. Both have four elements, a contradiction.
* In the third pattern, write $2b+x+y=z+t+2f$. Then $h=b+x+y-f$. Its residue is represented only by $b,x,y,f$ and $b,z,t,f$, again impossible.
* In the first pattern, write $3a+2b=x+y+z+2f$. Then $h=2a+b-f$. Substituting for one copy of $h$, the target is
  $$
         u+v+2a+2b+\sum_{t\in D}t.
  $$
  If $a\in D$ this has at most five distinct columns. Otherwise rename $D=\{x,y\}$. The new six must be distinct, with doubles $a,b$. Complement spatial coordinates to make $a$ zero there. At a coordinate where $a$ and $f$ differ, the relation forces $b=1$ and $x=y=z=0$ at that coordinate. Such a coordinate exists because $a\ne f$. There $h=0$, so $u=v=0$ at that coordinate too. Thus $b$ is the only column with a 1 there. A mod-2 relation cannot contain it, contrary to the parity restriction and the assumed dependence.

This proves the proposition. The obstruction to pushing the same proof to higher degrees is precise. A larger support or more repeated vertices can allow multiple parity relations, and the half-sum replacement need no longer force a relation involving both newly doubled vertices. The proposition alone gives no all-degree claim.
