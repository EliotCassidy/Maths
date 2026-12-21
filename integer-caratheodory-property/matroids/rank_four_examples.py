"""Check the targets quoted in rank_four.md for which no single base can be removed onto a slack-one facet."""
import itertools as I
from fractions import Fraction as Q
def side(ground,lines,cls):
    """(slack rank, set) of facet flats and the bases of rank three on ground plus one class of rank one"""
    b3=[set(t) for t in I.combinations(ground,3) if not any(set(t)<=set(l) for l in lines)]
    bases={frozenset(b|{c}) for b in b3 for c in cls} if cls else {frozenset(b) for b in b3}
    return bases,[(2,set(l)) for l in lines]+[(1,{e}) for e in ground]
def sbo(bs):
    bs=set(bs)
    for X,Y in I.combinations(bs,2):
        a=sorted(X-Y)
        if not any(all((X-{a[i] for i in J})|{p[i] for i in J} in bs for r in range(len(a)+1) for J in I.combinations(range(len(a)),r)) for p in I.permutations(Y-X)): return False
    return True
def check(name,A,B,w,k,totals):
    C=A[0]&B[0]; F=A[1]+B[1]; assert sbo(A[0]) and sbo(B[0])
    for S,r in totals: assert sum(w[e] for e in S)==r*k
    s=[r*k-sum(w[e] for e in f) for r,f in F]; assert min(s)>0 and min(w.values())>0
    good=[]
    for b in C:
        d=[r-len(b&f) for r,f in F]; a=min([w[e] for e in b]+[x for x,y in zip(s,d) if y==1])
        if all(x>=y*a for x,y in zip(s,d)): good.append(b)
    print(name,'common bases',len(C),'removable single bases',len(good)); assert not good
L=lambda t:[tuple(map(int,x)) for x in t.split()]
G=(0,2,4,5,6,7,8); LA,LB=L('078 568 248 257 046'),L('078 468 267 457 025')
one={e:Q(1) for e in G}
check('seven elements',side(G,LA,()),side(G,LB,()),one,Q(7,3),[(G,3)])
check('nine elements, equal classes',side(G,LA,(1,3)),side(G,LB,(1,3)),{**one,1:Q(1),3:Q(4,3)},Q(7,3),[(G,3),((1,3),1)])
H=(1,2,3,5,6,7,8); w=dict(enumerate(Q(x,16) for x in (23,23,16,17,17,16,16,16,16)))
check('nine elements, different classes',side(G,L('278 468 067 457 025'),(1,3)),side(H,L('378 258 127 156 236'),(0,4)),w,Q(5,2),[(G,3),((1,3),1),(H,3),((0,4),1)])
