# Critical flats in rank four

**Status.** This note does not prove ICP in rank four. It classifies how two critical flats of one matroid can lie, and records where the rank-three method meets its first new obstacles. By the [eight-element theorem](eight_elements.md) a rank-four failure has at least nine elements.

## Setting

Let $w\in kP$ be a failing target for two strongly base orderable (SBO) matroids of rank $r$ on $n$ elements, chosen with $n$, then $\dim P$, then $k$ least. Let $m$ be the least of the element weights $w_e$ and of the positive slacks $s_F=r(F)k-w(F)$ of flats. Every element weighs at least $m$, so
$$rk\ge nm. \tag{1}$$
A base $B$ can be removed $m$ times if it uses the bit attaining $m$ and $s_F\ge m(r(F)-|B\cap F|)$ for all flats $F$. A flat is **critical** if $s_F<r(F)m$. Flats that are not critical never prevent a removal. Classes are never critical. In rank four a critical line has $s<2m$ and a critical plane has $s<3m$.

Assume below that the matroid is connected and that no proper nonempty flat is tight, so $s_F\ge m$ for these flats. Otherwise it can be replaced by a direct sum, as in the [eight-element reduction](eight_elements.md#reduction), and the statements hold inside each component.

## Uncrossing

**Lemma 1.** Let $F,G$ be flats, $J$ the closure of $F\cup G$, and $\delta=r(F)+r(G)-r(F\cap G)-r(J)\ge0$. Then
$$s_F+s_G=s_{F\cap G}+s_J+\delta k+w\bigl(J\setminus(F\cup G)\bigr).$$

*Proof.* Use $w(F)+w(G)=w(F\cap G)+w(J)-w(J\setminus(F\cup G))$ and the definition of $\delta$. $\square$

**Proposition 2 (any rank).** If $n\ge2r(r-1)$, any two critical flats $F,G$ satisfy $\delta=0$. If $\delta=0$ and $J\ne E$, at least one of $F\cap G$ and $J$ is critical.

*Proof.* Critical flats have $s_F+s_G<(r(F)+r(G))m\le2(r-1)m$. If $\delta\ge1$, Lemma 1 gives $k<2(r-1)m$, and (1) gives $n<2r(r-1)$. If $\delta=0$, then $s_{F\cap G}+s_J<(r(F\cap G)+r(J))m$, so $s_H<r(H)m$ for $H=F\cap G$ or $H=J$. For $H=\emptyset$ this is impossible, as both sides are zero. If $J=E$ the argument says nothing about $F\cap G$, because $s_E=0$. $\square$

So a failure on many elements has critical flats that meet modularly in each matroid. Failures with nonmodular critical pairs live on a bounded number of elements. For rank four the bound is $n\le19$.

## Two critical flats in rank four

Take $n\ge9$, so $k\ge\frac94m$. Let $O=J\setminus(F\cup G)$. Lemma 1 and $w(O)\ge|O|\,m$ give the following. Containment $F\subset G$ is omitted.

| Pair | Position | $J$ | Consequences |
|---|---|---|---|
| Two lines | meet in a class $p$ | plane | $J$ is critical, $\lvert O\rvert\le1$, $w(p)>k-3m$ |
| Two lines | disjoint, coplanar | plane | $k<3m$, $O=\emptyset$, $n\le11$ |
| Two lines | skew | $E$ | $\lvert O\rvert\le3$ |
| Line and plane | meet in a class $p$ | $E$ | $\lvert O\rvert\le3$, $w(p)>k-5m$ |
| Line and plane | disjoint | $E$ | $k<5m$, $\lvert O\rvert\le2$, $n\le19$ |
| Two planes | meet in a line $\ell$ | $E$ | $\lvert O\rvert\le4$, $s_\ell<6m$ |
| Two planes | meet in a class | $E$ | $k<5m$, $\lvert O\rvert\le2$, $n\le19$ |
| Two planes | disjoint | $E$ | $k<3m$, $\lvert O\rvert\le1$, $n\le11$ |

*Proof.* The sums $s_F+s_G$ are less than $4m$, $5m$ and $6m$ for the three kinds of pairs. For intersecting lines $s_p+s_J+w(O)<4m$ with $s_p,s_J\ge m$. This gives $w(O)<2m$, $s_J<3m$ and $s_p<3m$. For disjoint coplanar lines $k+s_J+w(O)<4m$, so $k<3m$ and $w(O)<\frac34m$. For skew lines $w(O)<4m$. For a line and a plane meeting in $p$, $s_p+w(O)<5m$. If they are disjoint, $k+w(O)<5m$. For planes the three positions give $s_\ell+w(O)<6m$, $k+s_p+w(O)<6m$ and $2k+w(O)<6m$. Finally $n\le4k/m$ by (1). $\square$

In rank three only pairs of lines occur. The [rank-three draft](rank_three.md#2-families-of-critical-lines) shows that they always meet in a class and that exactly two elements lie outside. In rank four a heavy class or a heavy line can carry many elements while up to four elements stay outside. The modular rows are the ones without a bound on $n$.

## Which targets need more than one base

The [eight-element check](eight_elements.md) shows more than ICP. On eight elements, in ranks three and four, every irreducible target has a single base whose removal ends on a facet of slack one. This is false in general.

* On **seven** elements in rank three it fails. An example is $w=(1,\dots,1)$, $k=7/3$, with three-point lines $078,568,248,257,046$ in $M_1$ and $078,468,267,457,025$ in $M_2$, on the elements $0,2,4,5,6,7,8$. Multiply by three for an integral target. This is the obstruction behind the [exceptional pairs](seven_elements.md#rank-three).
* On **nine** elements in rank four it fails for pairs built from these. In both examples found, each matroid is the direct sum of a rank-three matroid on seven elements and a class of two elements. In one of them the two-element classes differ. A mixture of two bases with a unimodular slack matrix covers all targets for both pairs, checked exactly. The [note on two-element classes](twin_classes.md) proves ICP for all pairs of this shape on any number of elements. From ten elements on, one base always suffices.

[`rank_four_examples.py`](rank_four_examples.py) lists these three targets and [checks](rank_four_examples.txt) that no single base is removable.

[`rank_four_search.cpp`](rank_four_search.cpp) looks for further cases. It adds dependent flats and changes weights to lower the number of removable bases, keeping both matroids connected. In rank three on seven elements it finds the obstruction 13 times, which serves as a control. In [bounded runs](rank_four_search.txt) on eight to ten elements it found no target without a removable base.

**Question.** If both matroids are connected and $n\ge8$, does every target strictly inside all facets have a single base whose removal ends on a facet of slack one? A positive answer would reduce the conjecture to disconnected pairs. The evidence is bounded and the question may well have a negative answer.

## What remains

1. Treat the modular rows, where critical flats of one matroid are closed under uncrossing as far as Proposition 2 says. Here $n$ is unbounded, as in rank three.
2. Reduce the nonmodular rows with $9\le n\le19$. A direct enumeration is out of reach, so this needs further restrictions from the second matroid.
3. Finish the extension of the [result on two-element classes](twin_classes.md) to larger classes. With [disjoint classes of any size](large_classes.md), a smallest failure has at most twelve elements outside the classes. Classes that meet are still open, as is the case of at most twelve elements outside.
