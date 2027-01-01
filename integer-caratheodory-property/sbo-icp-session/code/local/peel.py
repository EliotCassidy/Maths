"""Exact peeling at a common base v of two matroids. Writes one JSON certificate a line. Not a verifier."""
import sys,random,json
from fractions import Fraction as Q
from itertools import combinations
def rank_matroid(r,n,p,rng):
    """Bases of a random matroid of rank r represented over GF(p); small entries give many dependencies."""
    while 1:
        M=[[rng.randrange(p) if rng.random()<.75 else 0 for _ in range(r)] for _ in range(n)]
        def det(S):
            A=[M[i][:] for i in S]
            for c in range(r):
                k=next((i for i in range(c,r) if A[i][c]%p),None)
                if k is None: return 0
                A[c],A[k]=A[k],A[c]; q=pow(A[c][c],-1,p)
                for i in range(c+1,r):
                    f=A[i][c]*q%p; A[i]=[(s-f*t)%p for s,t in zip(A[i],A[c])]
            return 1
        B=[sum(1<<i for i in S) for S in combinations(range(n),r) if det(S)]
        if B: return B
def graph(B,v,n):   # pairs (a,b) with v-a+b a base
    S=set(B); return {(a,b) for a in range(n) if v>>a&1 for b in range(n) if not v>>b&1 and v^(1<<a|1<<b) in S}
def slacks(G,z,A):  # Hall sets S in v, with N(S): z(N(S))-z(S)
    for m in range(1,1<<len(A)):
        S=[a for i,a in enumerate(A) if m>>i&1]; N={b for a,b in G if a in S}; yield set(S),N,sum(z[b] for b in N)-sum(z[a] for a in S)
def restrict(G,z,A):  # arcs usable on the face: no arc into N(S) from outside a tight S
    G={(a,b) for a,b in G if z[a]>0 and z[b]>0}
    for S,N,s in list(slacks(G,z,A)):
        assert s>=0
        if s==0: G={(a,b) for a,b in G if a in S or b not in N}
    return G
def cycle(y):       # a cycle in the support, as alternating arcs, or None
    U={}
    for a,b in y: U.setdefault(a,[]).append(b); U.setdefault(b,[]).append(a)
    seen=set()
    for s in U:
        if s in seen: continue
        seen.add(s); par={s:None}; todo=[s]
        while todo:
            u=todo.pop()
            for w in U[u]:
                if w==par[u]: continue
                if w in par:
                    def up(t):
                        P=[t]
                        while par[P[-1]] is not None: P.append(par[P[-1]])
                        return P
                    P,R=up(u),up(w); m=next(t for t in P if t in R); c=P[:P.index(m)+1]+R[:R.index(m)][::-1]
                    return [(p,q) if (p,q) in y else (q,p) for p,q in zip(c,c[1:]+c[:1])]
                par[w]=u; seen.add(w); todo.append(w)
def flow(G,z):      # forest-supported transport with margins z
    y={}; L=sorted({a for a,b in G}); need={a:z[a] for a in L}; left={b:z[b] for _,b in G}
    for s in L:
        while need[s]:
            par={s:None}; todo=[s]; t=None
            while todo and t is None:
                u=todo.pop(0)
                for w in ([b for a,b in sorted(G) if a==u] if u in need else [a for a,b in y if b==u]):
                    if w not in par:
                        par[w]=u; todo.append(w)
                        if w in left and left[w]: t=w; break
            P=[t]
            while P[-1]!=s: P.append(par[P[-1]])
            E=list(zip(P[1:],P)); m=min([need[s],left[t]]+[y[q,p] for p,q in E if p not in need])
            for p,q in E:
                if p in need: y[p,q]=y.get((p,q),0)+m
                else:
                    y[q,p]-=m
                    if not y[q,p]: del y[q,p]
            need[s]-=m; left[t]-=m
    while 1:
        E=cycle(y)
        if E is None: return y
        m=min(y[e] for e in E[::2])
        for i,e in enumerate(E): y[e]+=m if i%2 else -m
        y={e:t for e,t in y.items() if t}
def peel(B1,B2,v,x,n):
    A=[a for a in range(n) if v>>a&1]; z={e:(1-x[e] if v>>e&1 else x[e]) for e in range(n)}; G1,G2=graph(B1,v,n),graph(B2,v,n); out=[]
    while 1:
        G1=restrict(G1,z,A); G2=restrict(G2,z,A); two=sorted(G1&G2)
        if not two: break
        a,b=two[0]; t=min([z[a],z[b]]+[s for G in(G1,G2) for S,N,s in slacks(G,z,A) if b in N and a not in S])
        z[a]-=t; z[b]-=t; out.append((1<<a|1<<b,t,1)); assert t>0
    if any(z.values()):
        y1,y2=flow(G1,z),flow(G2,z)
        while y1:
            a=next(iter(y1))[0]; path=[a]; E=[]
            while 1:
                b=next(q for p,q in y1 if p==path[-1]); c=next(p for p,q in y2 if q==b); E+=[(path[-1],b,c)]
                if c in path: E=E[path.index(c):]; break
                path.append(c)
            t=min(min(y1[a,b],y2[c,b]) for a,b,c in E); W=0
            for a,b,c in E:
                W|=1<<a|1<<b
                for y,e in((y1,(a,b)),(y2,(c,b))):
                    y[e]-=t
                    if not y[e]: del y[e]
            out.append((W,t,len(E)))
    return out
if __name__=="__main__":
    seed,count=int(sys.argv[1]),int(sys.argv[2]); rng=random.Random(seed); done=0
    while done<count:
        r=rng.choice((3,3,4,5)); n=rng.randint(r+3,r+5); p=rng.choice((2,2,3,5)); B1,B2=rank_matroid(r,n,p,rng),rank_matroid(r,n,p,rng); C=sorted(set(B1)&set(B2))
        if len(C)<r+2: continue
        v=rng.choice(C); near={e for e in graph(B1,v,n)&graph(B2,v,n)}
        far=[u for u in C if bin(u&~v).count("1")>=2]
        if not far: continue
        T=rng.sample(far,min(len(far),rng.randint(1,n))); T+=rng.sample(C,min(len(C),rng.randint(0,2))) if rng.random()<.4 else []
        w=[rng.randint(1,10**4) for _ in T]; x=[Q(sum(c for c,u in zip(w,T) if u>>e&1),sum(w)) for e in range(n)]
        d=sum(1-x[e] for e in range(n) if v>>e&1)
        if d==0: continue
        s=Q(rng.randint(60,100),100)/max(d,1); x=[s*x[e]+(1-s)*(v>>e&1) for e in range(n)]
        print(json.dumps(dict(n=n,B1=B1,B2=B2,v=v,x=[str(t) for t in x],W=[[W,str(t)] for W,t,k in peel(B1,B2,v,x,n)]))); done+=1
