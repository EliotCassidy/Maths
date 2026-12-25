# Independent exact check of Theorem P' (paving rainbow) apex rule. Subcube K = (Fmask, cbits) ; free = complement.
import random, itertools, sys
from fractions import Fraction as Fr
def bit(v,k): return (v>>k)&1
def pc(x): return bin(x).count('1')
def sdist(K,L,m):  # Hamming distance between subcubes
    F=K[0]&L[0]; return pc((K[1]^L[1])&F)
def in_sub(y,K): return ((y^K[1])&K[0])==0
def paving_ok(Ks,m):
    full=(1<<m)-1
    for K,L in itertools.combinations(Ks,2):
        S=(~K[0])&(~L[0])&full
        if sdist(K,L,m) < 2+pc(S): return False
    return True
def Nprime_ok(Xs,m):
    for c in itertools.combinations(range(m),3):
        mask=sum(1<<i for i in c)
        for base in range(1<<m):
            if base&mask: continue
            pts=[base|sum(((y>>t)&1)<<c[t] for t in range(3)) for y in range(8)]
            inX=[p in Xs for p in pts]
            ev=[inX[y] for y in range(8) if pc(y)%2==0]; od=[inX[y] for y in range(8) if pc(y)%2==1]
            if (all(ev) and not any(od)) or (all(od) and not any(ev)): return False
    return True
def random_family(m,rng,tries):
    full=(1<<m)-1; Ks=[]
    for _ in range(tries):
        nfree=rng.choice([0,0,0,1,1,2,max(0,m-4)])
        nfree=min(nfree,m-2)
        S=set(rng.sample(range(m),nfree)); F=sum(1<<k for k in range(m) if k not in S)
        K=(F,rng.getrandbits(m)&F)
        if paving_ok(Ks+[K],m): Ks.append(K)
    return Ks
def first_exit(v,p,Ks,m):
    hits=[]
    for k in range(m):
        d=p[k]-bit(v,k)
        if d!=0 and (bit(v,k)==0)==(d>0): hits.append((Fr(1)/abs(d),1))
    for F,c in Ks:
        dv=pc((v^c)&F)
        slope=sum((1-2*bit(c,k))*(p[k]-bit(v,k)) for k in range(m) if F>>k&1)
        if slope<0 and dv>1: hits.append((Fr(dv-1)/(-slope),dv-1))
    smin=min(h[0] for h in hits); return smin,[h for h in hits if h[0]==smin]
def sample_point(m,Ks,rng,mode):
    while True:
        if mode=='near':
            F,c=rng.choice(Ks); p=[Fr(rng.randint(1,999),1000) for _ in range(m)]
            for k in range(m):
                if F>>k&1: p[k]=abs(Fr(bit(c,k))-Fr(rng.randint(1,99),100)*Fr(1,rng.randint(1,4)))
        elif mode=='centre': p=[Fr(1,2)+Fr(rng.randint(-30,30),rng.randint(100,400)) for _ in range(m)]
        else: p=[Fr(rng.randint(1,999),1000) for _ in range(m)]
        if all(0<x<1 for x in p) and all(sum(abs(p[k]-bit(c,k)) for k in range(m) if F>>k&1)>1 for F,c in Ks): return p
rng=random.Random(int(sys.argv[1])); tot=fails=0; full_ok=0
for m in [5,6,7,8,9]:
    for trial in range(10):
        Ks=random_family(m,rng,rng.randint(3,6*m)); full=(1<<m)-1
        if not Ks: continue
        Xs=set(y for y in range(1<<m) if any(in_sub(y,K) for K in Ks))
        if not Nprime_ok(Xs,m): continue
        if any(pc(F)<2 for F,c in Ks): continue
        full_ok+=1
        for mode in ['near','centre','unif']:
            for _ in range(40):
                p=sample_point(m,Ks,rng,mode)
                sl=[sum(abs(p[k]-bit(c,k)) for k in range(m) if F>>k&1)-1 for F,c in Ks]
                i0=min(range(len(Ks)),key=lambda i:sl[i]); F0,c0=Ks[i0]; S0=full&~F0
                cands=[]
                if S0:
                    for j in range(m):
                        if F0>>j&1:
                            for z in range(1<<m):
                                if z&F0: continue
                                w=(c0^(1<<j))|z
                                if (w^full) not in Xs: cands.append(w)
                            if cands: break
                else:
                    x0=c0
                    cands=[x0^(1<<j) for j in range(m) if (x0^(1<<j)^full) not in Xs]
                    if not cands:
                        cands=[x0^(1<<i)^(1<<j) for i in range(m) for j in range(i+1,m) if (x0^(1<<i)^(1<<j)) not in Xs and (x0^(1<<i)^(1<<j)^full) not in Xs]
                assert cands, ('no w', m, Ks)
                w=cands[0]; ok=False
                for v in (w,w^full):
                    assert v not in Xs
                    s,h=first_exit(v,p,Ks,m); assert s>1
                    if any(x[1]==1 for x in h): ok=True
                tot+=1
                if not ok: fails+=1; print('FAIL',m,Ks,p,flush=True)
    print('m',m,'families',full_ok,'points',tot,'fails',fails,flush=True)
print('TOTAL',tot,'FAILS',fails)
