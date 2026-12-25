import sys,random
from pycore import *
m=int(sys.argv[1]); NC=int(sys.argv[2]); NP=int(sys.argv[3]); seed=int(sys.argv[4]); useN=sys.argv[5]=='N'
random.seed(seed); F=(1<<m)-1
def code(frac):
    pts=list(range(1<<m)); random.shuffle(pts); X=[]
    for v in pts:
        if any(pc(v^x)==1 for x in X): continue
        if (not useN) or cond_N(X+[v],m): X.append(v)
    return [x for x in X if random.random()<frac]
def randpt(X):
    den=random.choice([7,11,13,64,97,1000,10007])
    while True:
        mode=random.random()
        if mode<0.3: p=[Fr(den//2+random.randint(-den//6,den//6),den) for _ in range(m)]
        elif mode<0.6 and X: # near a corner facet
            x=random.choice(X); w=[random.random() for _ in range(m)]; t=sum(w); sc=random.choice([1.0,1.1,1.3,1.6,2.0])
            qq=[min(0.999,wi/t*sc) for wi in w]
            p=[Fr(int(qi*den)+1,den+2) if not bit(x,k) else 1-Fr(int(qi*den)+1,den+2) for k,qi in enumerate(qq)]
        else: p=[Fr(random.randint(1,den-1),den) for _ in range(m)]
        if interior(p,X,m): return p
st={'R1':0,'R2':0,'R3':0,'anyPair':0,'noPair':0,'nopts':0,'R1fail':0,'R2fail':0,'R3fail':0,'pairfail':0}
for c in range(NC):
    X=code(random.choice([1,1,0.8,0.6]))
    if not X: continue
    Xs=set(X)
    pairs=[v for v in range(1<<m) if v not in Xs and (v^F) not in Xs]
    if not pairs: st['noPair']+=1; continue
    for _ in range(NP):
        p=randpt(X); st['nopts']+=1
        unc=lambda v: not captured_by(p,v,X,m)
        okpair=[v for v in pairs if unc(v) or unc(v^F)]
        if okpair: st['anyPair']+=1
        else: st['pairfail']+=1; print('PAIRFAIL',X,p)
        x0=min(X,key=lambda x:slack(p,x,m))
        js=[j for j in range(m) if (x0^(1<<j)^F) not in Xs]
        good=[j for j in js if unc(x0^(1<<j)) or unc(x0^(1<<j)^F)]
        if good: st['R3']+=1
        else: st['R3fail']+=1
        if js:
            j1=max(js,key=lambda j:q(p,x0,j)); j2=min(js,key=lambda j:q(p,x0,j))
            st['R1' if j1 in good else 'R1fail']+=1; st['R2' if j2 in good else 'R2fail']+=1
print(st)
