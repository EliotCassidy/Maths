# Independent exact check of Theorem P's apex rule in class K (my own code).
import random, itertools, sys
from fractions import Fraction as Fr
def dist(a,b): return bin(a^b).count('1')
def satisfies_N(X,m):
    Xs=set(X)
    for c in itertools.combinations(range(m),3):
        mask=sum(1<<i for i in c)
        for base in range(1<<m):
            if base&mask: continue
            if sum(1 for y in range(8) if (base|sum(((y>>t)&1)<<c[t] for t in range(3))) in Xs)>=4: return False
    return True
def random_code(m,rng,target):
    X=[]; cand=list(range(1<<m)); rng.shuffle(cand)
    for x in cand:
        if len(X)>=target: break
        if all(dist(x,y)>=2 for y in X) and satisfies_N(X+[x],m): X.append(x)
    return X
def bit(v,k): return (v>>k)&1
def first_exit(v,p,X,m):
    # ray y(s)=v+s(p-v); facets: cube y_k=1-v_k (dist 1) and corner sigma_x>=1 (dist sigma_x(v)-1)
    best=None; hits=[]
    for k in range(m):
        d=p[k]-bit(v,k)
        if d!=0 and (bit(v,k)==0) == (d>0):  # moving toward 1-v_k
            hits.append((Fr(1)/abs(d),1,'cube'))
    for x in X:
        sv=dist(v,x)
        # sigma_x(y)=sum_k s_k (y_k-x_k), s_k=1-2x_k ; linear in s
        slope=sum((1-2*bit(x,k))*(p[k]-bit(v,k)) for k in range(m))
        if slope<0 and sv>1:
            hits.append((Fr(sv-1)/(-slope),sv-1,x))
    smin=min(h[0] for h in hits)
    return smin,[h for h in hits if h[0]==smin]
def sample_point(m,X,rng,mode):
    while True:
        if mode=='near':
            x=rng.choice(X); p=[Fr(bit(x,k)) for k in range(m)]
            for k in range(m): p[k]=abs(p[k]-Fr(rng.randint(1,60),rng.randint(61,200)))  # move inwards
            p=[abs(Fr(bit(x,k))-Fr(rng.randint(1,99),100)*Fr(1,rng.randint(1,3))) for k in range(m)]
        elif mode=='centre':
            p=[Fr(1,2)+Fr(rng.randint(-20,20),rng.randint(100,400)) for _ in range(m)]
        else:
            p=[Fr(rng.randint(1,999),1000) for _ in range(m)]
        if all(0<pk<1 for pk in p) and all(sum(abs(p[k]-bit(x,k)) for k in range(m))>1 for x in X): return p
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 0)
tot=0; fails=0
for m in [6,7,8,9,10]:
    for trial in range(8 if m<9 else 4):
        X=random_code(m,rng,rng.randint(m,4*m))
        assert satisfies_N(X,m)
        for mode in ['near','centre','unif']:
            for _ in range(60):
                p=sample_point(m,X,rng,mode)
                slack={x:sum(abs(p[k]-bit(x,k)) for k in range(m))-1 for x in X}
                x0=min(X,key=lambda x:slack[x]); full=(1<<m)-1; z=x0^full; Xs=set(X)
                js=[j for j in range(m) if (z^(1<<j)) not in Xs]
                if js: w=x0^(1<<js[0])
                else:
                    w=next(x0^(1<<i)^(1<<j) for i in range(m) for j in range(i+1,m) if (x0^(1<<i)^(1<<j)) not in Xs)
                ok=False
                for v in (w,w^full):
                    assert v not in Xs
                    s,h=first_exit(v,p,X,m); assert s>1
                    if any(hh[1]==1 for hh in h): ok=True
                tot+=1
                if not ok:
                    fails+=1; print('FAIL',m,X,p)
        print('m',m,'done, total',tot,'fails',fails,flush=True)
print('TOTAL',tot,'FAILS',fails)
