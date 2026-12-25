import sys,itertools,random
import os
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); sys.path.insert(0,C); sys.path.insert(0,C+'/verify_ssproof')
from sbo_strict import is_matroid
from vconj_check import sbo_part
P=[(x,y) for x in range(3) for y in range(3)]
LN=[v for v in itertools.combinations(range(9),3) if all(sum(P[i][k] for i in v)%3==0 for k in (0,1))]
m=lambda S: sum(1<<x for x in S)
A8=[tuple(x-1 for x in L) for L in LN if 0 not in L]   # AG minus point 0 on {0..7}; new element 8
def sp(CH,n=9,r=4): 
    X={m(c) for c in CH}; return [m(v) for v in itertools.combinations(range(n),r) if m(v) not in X]
def sbo(B,n): return is_matroid(B,n) and sbo_part((B,n,0,1))
base=[tuple(L)+(8,) for L in A8]
M1=sp(base)
free=[m(v) for v in itertools.combinations(range(9),4) if (8 in v and m(v[:3]) not in {m(L) for L in A8}) or 8 not in v]
if __name__=='__main__':
    print('sparse paving coextension (= free coextension?)',len(M1),len(free),set(M1)==set(free),'SBO',sbo(M1,9))
    rng=random.Random(1); 
    # maximal extra CHs
    for t in range(12):
        CH=list(base); c=[v for v in itertools.combinations(range(8),4)]; rng.shuffle(c); 
        for v in c:
            if all(len(set(v)&set(h))<=2 for h in CH): CH.append(v)
        B=sp(CH); print(len(CH),len(B),is_matroid(B,9),sbo_part((B,9,0,1)))
