"""C10P has IDP, is not an intersection of matroid base polytopes, and has uncovered points. How large can the least bad level be there?"""
import random
from fractions import Fraction as Fr
from itertools import combinations
from exact import solve,diagonal,level
V=[[1]+[b>>i&1 for i in range(5)] for b in (0,4,7,9,10,15,18,19,21,25)]; S=[]
for T in combinations(range(10),6):
    d=diagonal([V[i] for i in T])
    if d:
        p=1
        for t in d: p*=t
        S.append((T,p))
def least(x):
    best=None
    for T,p in S:
        y=solve([V[i] for i in T],x)
        if min(y)<=0:
            if min(y)==0: return None
            continue
        if p==1: return Fr(0)
        t=level([V[i] for i in T],y); best=t if best is None else min(best,t)
    return best
random.seed(1); top=(Fr(0),None); x=[Fr(10),Fr(6),Fr(5),Fr(4),Fr(4),Fr(4)]; cur=[t/10 for t in x]
for it in range(700):
    y=[Fr(1)]+[t+Fr(random.randint(-1000,1000),random.choice((20000,100000))) for t in (top[1] or cur)[1:]]; l=least(y)
    if l is not None and l>top[0]: top=(l,y)
assert top[1] and least(top[1])==top[0]; print("C10P: an uncovered point where every simplex has bad level at least",top[0],"=",round(float(top[0]),5))
