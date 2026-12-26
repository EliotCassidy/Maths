# Balanced decomposition property BD(d,q): every integral Y in (dq)P is a sum of q integral points z_j of dP with z_j(e) in {floor(Y/q),ceil(Y/q)} for every listed coordinate function e.
import itertools,sys
def pts(V,d):
    S={(0,)*len(V[0])}
    for _ in range(d): S={tuple(a+b for a,b in zip(s,v)) for s in S for v in V}
    return S
def test(V,d,q,name,limit=None):
    Z=sorted(pts(V,d)); Y=pts(V,d*q); bad=[]
    from functools import lru_cache
    for y in Y:
        lo=[t//q for t in y]; hi=[-(-t//q) for t in y]; C=[z for z in Z if all(l<=t<=h for l,t,h in zip(lo,z,hi))]
        Cs=set(C)
        def rec(r,k,i):
            if k==1: return r in Cs
            for j in range(i,len(C)):
                s=tuple(a-b for a,b in zip(r,C[j]))
                if rec(s,k-1,j): return True
            return False
        if not rec(y,q,0): bad.append(y)
    print(name,'d',d,'q',q,'points',len(Y),'without balanced decomposition',len(bad),bad[:4],flush=True); return bad
C10=[tuple((i>>j)&1 for j in range(5)) for i in (0,4,7,9,10,15,18,19,21,25)]
if __name__=='__main__':
    for d,q in ((2,2),(2,3),(3,2),(3,3),(4,2),(2,4),(5,2),(2,5)): test(C10,d,q,'C10P')
    # M(K4) x pairs: two bases per class; IDP already fails at 2
    T=[b for b in itertools.combinations(range(6),3) if b not in ((0,1,2),(0,4,5),(3,1,5),(3,2,4)) and tuple(sorted(b)) not in ((1,3,5),(2,3,4))]
    V=[tuple(1 if i in b else 0 for i in range(6)) for b in T if len({x%3 for x in b})==3]; print('K4 common bases',len(V)); test(V,2,2,'K4 (sums of vertices only)')
