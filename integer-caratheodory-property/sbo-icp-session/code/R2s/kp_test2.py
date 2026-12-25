import sys, random, itertools
from kp_rules import *
sizes=list(map(int,sys.argv[1].split(','))); seed=int(sys.argv[2]); ncodes=int(sys.argv[3]); npts=int(sys.argv[4])
rng=random.Random(seed); m=len(sizes)
fails={'every_nb':0,'r1':0,'r2':0,'r3':0,'r4':0,'some_nb':0}; pts=0
for c in range(ncodes):
    X=random_code(sizes,rng,rng.randint(1,60)); Xs=set(X)
    for _ in range(npts):
        p=rand_p(sizes,rng,rng.choice('ucxx'))
        if not interior(p,X): continue
        pts+=1
        x0=min(X,key=lambda x:slack(p,x))
        nbs=[]
        for k in range(m):
            for g in range(sizes[k]):
                if g!=x0[k]:
                    w=list(x0); w[k]=g; nbs.append((k,g,tuple(w)))
        cap={w:captured(p,w,X) for _,_,w in nbs}
        if all(cap.values()): fails['some_nb']+=1
        if any(cap.values()): fails['every_nb']+=1
        k1,g1,w1=max(nbs,key=lambda t:p[t[0]][t[1]]); fails['r1']+=cap[w1]
        k2,g2,w2=min(nbs,key=lambda t:p[t[0]][t[1]]); fails['r2']+=cap[w2]
        kk=min(range(m),key=lambda k:p[k][x0[k]]); w3=max([t for t in nbs if t[0]==kk],key=lambda t:p[t[0]][t[1]])[2]; fails['r3']+=cap[w3]
        kk=max(range(m),key=lambda k:p[k][x0[k]]); w4=max([t for t in nbs if t[0]==kk],key=lambda t:p[t[0]][t[1]])[2]; fails['r4']+=cap[w4]
print(sizes,'pts',pts,fails)
