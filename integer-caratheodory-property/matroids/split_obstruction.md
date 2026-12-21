# An integer split need not have an integer vertex

Even for a strongly base orderable pair, a specified coordinate of **strictly smallest positive weight**, allowing complements as well, need not work in the [integer vertex test](../higher/splitting.md). The example below has ICP. It refutes a sufficient-condition strategy, not the conjecture.

## The seven-element example

Take $E=\{a,b,c,d,e,p,q\}$. Let $M$ have all triples as bases except
$$
 eab,\quad ecd,\quad pad,\quad qbc.
$$
This is sparse paving by the pairwise intersection bound. The [exact check](rank_three_check.py) tests the strong exchange axiom directly on every pair of bases. Let $N$ be the partition matroid choosing one from each of $ac,bd,epq$, which is SBO by matching within blocks. Its common bases with $M$ are
$$
 ead,\ ebc,\ pab,\ pcd,\ pbc,\ qab,\ qcd,\ qad.
$$
Write a triple also for its incidence vector. Take $k=22$ and
$$
 w=(11,11,11,11,8,7,7)=4ead+4ebc+7pab+7qcd.
$$
These four distinct columns are independent by the $p,q,a,b$ rows. The pair is covered in all degrees by the [rank-three network theorem](rank_three_network.md), since a partition matroid is a gammoid.

Let $P$ denote the common-base hull. The split polytope at $e$ consists of
$$
 y\in 8(P\cap\{x_e=1\}),\qquad w-y\in 14(P\cap\{x_e=0\}).
$$
Write $y=t\,ead+(8-t)ebc$. The $pad$ and $qbc$ line inequalities on the residual give
$$
 2(11-t)+7\le28,\qquad 2(3+t)+7\le28.
$$
The endpoints $t=1/2,15/2$ are both attainable. At the first one the residual equals $7qad+\tfrac72(pab+pcd)$, at the second it equals $7pbc+\tfrac72(qab+qcd)$. Convexity gives the whole interval. Neither endpoint is integral, although there are seven integer splits.

## Making the chosen coordinate uniquely lightest

In **both** matroids replace $p$ and $q$ by disjoint three-element blocks, using a matroid 2-sum with $U_{2,4}$ at each replacement. A base uses two elements of the new block if it formerly used the old point and one otherwise. The old bit is recovered as the block sum minus one. Both replacements preserve SBO. To check this directly, lift an old exchange bijection. For equal block sizes match the two block subsets by any bijection fixing their intersection. For unequal sizes match the singleton to a member of the pair, fixing any overlap. Let the remaining member take the old point's place in the old exchange bijection. Every subset exchange gives the prescribed block sizes over an old subset exchange, with no duplicated element.

Keep the first five weights and give each block weights $(9,10,10)$. The eleven weights total $5\cdot22$ and $w_e=8$ is now strictly smallest among all weights and their complements. At every old decomposition a block can be attached independently conditional on its recovered bit. In particular reserve the seven two-element choices in each block with pair multiplicities $(2,2,3)$ in order $12,13,23$. They contribute $(4,5,5)$. Use five copies of each singleton for the other fifteen choices. Matching these choices to the old summands of the same bit gives a decomposition.

For any feasible split at $e$, the recovered bits of both blocks vanish on its first group. Let $u$ be the first group's degree-eight vector on one block. It is a nonnegative vector of sum eight. Its residual must be the sum of seven fractional singleton choices and seven fractional pair choices totaling $(9,10,10)-u$. These conditions on $u$ are independent of $t$. They are feasible, for example at $(2,3,3)$, by the preceding allocation. Conversely any such marginals can be attached to any feasible old split by distributing the fractional choices independently within each bit class. Hence the new split is affinely a product of the old interval and the two marginal polytopes. At a vertex, $t$ is an endpoint, so the retained $a$-coordinate is fractional.

The [gluing argument](../higher/dimension_five.md#larger-systems-joined-along-a-binary-coordinate) proves ICP in every degree for the enlarged pair. Both factors in each gluing have ICP and the discarded bits are recovered integrally. Multiplying the targets and degrees by any positive odd integer preserves the strict minimum and the half-integral endpoints. This rules out the proposed coordinate choice at arbitrarily large degrees.
