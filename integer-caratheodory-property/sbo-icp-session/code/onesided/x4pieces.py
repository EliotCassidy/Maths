"""x4pieces.py > pairs.in : all piece pairs of Theorem 5 for X4 of glue2.py (M2 = L1 + L2, no partition matroid), for every choice of low levels, slab, and of integral levels"""
import itertools
import glue2
from glue2 import *
nm,n,A,B,E1,cr=glue2.examples()[3]; lv=[sorted({pc(b&E1&c) for b in B}) for c in cr]; seen=set()
def out(X,Y,m):
    if not X or not Y or not set(X)&set(Y): return
    U=0
    for b in X: U|=b
    V=0
    for b in Y: V|=b
    keep=[i for i in range(m) if (U|V)>>i&1]; f=lambda b:sum(1<<j for j,i in enumerate(keep) if b>>i&1); k=(tuple(sorted(map(f,X))),tuple(sorted(map(f,Y))))
    if k not in seen: seen.add(k); print(line(len(keep),*k))
for fr in itertools.product((0,1),repeat=2):            # which summands have a fractional level
    for low in itertools.product(*[(l[:-1] if q else l) for l,q in zip(lv,fr)]):
        B0=[b for b in B if all(q or pc(b&E1&c)==l for c,l,q in zip(cr,low,fr))]; comps=[c for c,q in zip(cr,fr) if q]; lo=[l for l,q in zip(low,fr) if q]; t=len(comps); base=sum(low)
        for flip,j in (((False,base),(True,base+t-1)) if t else ((False,base),)):
            for X,Y in pieces(n,A,B0,E1,comps,lo,j,flip): out(X,Y,n+t)
