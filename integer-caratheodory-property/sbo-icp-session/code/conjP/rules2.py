import sys,random
from pycore import *
m=int(sys.argv[1]); NC=int(sys.argv[2]); NP=int(sys.argv[3]); seed=int(sys.argv[4])
random.seed(seed)
def maximal(frac):
    pts=list(range(1<<m)); random.shuffle(pts); X=[]
    for v in pts:
        if any(pc(v^x)==1 for x in X): continue
        if cond_N(X+[v],m): X.append(v)
    return [x for x in X if random.random()<frac]
def randpt(X):
    den=random.choice([7,11,13,64,97,1000])
    while True:
        mode=random.random()
        if mode<0.4: p=[Fr(den//2+random.randint(-den//6,den//6),den) for _ in range(m)]
        else: p=[Fr(random.randint(1,den-1),den) for _ in range(m)]
        if interior(p,X,m): return p
def b(v): return ''.join(str(bit(v,k)) for k in range(m))
shown=0
for c in range(NC):
    X=maximal(random.choice([1,1,0.8,0.6]))
    for _ in range(NP):
        p=randpt(X)
        a=sum(1<<k for k in range(m) if p[k]>Fr(1,2))
        abar=a^((1<<m)-1)
        good=[v for v in range(1<<m) if v not in X and not captured_by(p,v,X,m)]
        dmin=min(pc(v^abar) for v in good)
        if dmin>=3 and shown<6:
            shown+=1
            # recentre at a: flip so a=0
            print('p(a-centred r)=',[float(min(c_,1-c_)) for c_ in p])
            print(' X (a-centred):',sorted(b(x^a) for x in X))
            print(' good (a-centred):',[b(v^a) for v in good])
            print(' slacks of X near:',sorted((float(slack(p,x,m)),b(x^a)) for x in X)[:4])
