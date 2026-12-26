"""Faster version of nwin.py (numpy, bitmasks, symmetry of bad sets).  Same claim and same moves.
Prime bound: with the all-one row, complementing rows so that x_1=0, every k-minor is a (k-1)-minor of a 0/1 matrix, so l <= D(k-1), D=1,1,2,3,5,9,32 for order 1..7."""
import sys,itertools,time,json
import numpy as np
from functools import lru_cache
sys.setrecursionlimit(100000)
DM={0:1,1:1,2:1,3:2,4:3,5:5,6:9,7:32}
def primes(b): return [q for q in range(2,max(b,2)+1) if all(q%i for i in range(2,q))]
def pats(d,s): return [tuple(1 if i in c else 0 for i in range(d)) for c in itertools.combinations(range(d),s)] if 0<=s<=d else []
@lru_cache(None)
def chars(k,l):
    G=np.array(list(itertools.product(range(l),repeat=k-1)),dtype=np.int16); G=np.hstack([G,((-G.sum(1))%l)[:,None].astype(np.int16)]); nz=(G!=0); a=nz.any(1); G=G[a]; f=G[np.arange(len(G)),(G!=0).argmax(1)]; return G[f==1]
@lru_cache(None)
def perms(cls):
    return np.array([[i for c in pr for i in c] for pr in itertools.product(*[itertools.permutations(c) for c in cls])])
def canon(m,P,lim=5040):
    k=len(m); A=np.array(sorted(P),dtype=np.int64).reshape(-1,k); cs=A.sum(0); co=A.T@A if len(A) else np.zeros((k,k),int)
    sz=A.sum(1); key=[(m[i],int(cs[i]),tuple(sorted(co[i].tolist())),tuple(sorted(sz[A[:,i]==1].tolist()))) for i in range(k)]
    order=sorted(range(k),key=lambda i:key[i]); cls=tuple(tuple(g) for _,g in itertools.groupby(order,key=lambda i:key[i])); tot=1
    for c in cls:
        for i in range(2,len(c)+1): tot*=i
    pw=1<<np.arange(k)
    if tot<=lim:
        pr=perms(cls); best=None
        for s in range(0,len(pr),720):
            V=np.sort((A[:,pr[s:s+720]]*pw).sum(2),axis=0); 
            idx=np.lexsort(V[::-1]) [0] if len(A) else 0; t=(tuple(V[:,idx].tolist()),s+idx)
            if best is None or t[0]<best[0]: best=t
        o=pr[best[1]]
    else: o=np.array(order)
    B=A[:,o]; return tuple(m[i] for i in o),tuple(sorted(map(tuple,B.tolist())))
def bad(m,P):
    """orbit representatives of maximal proper sets with witnesses"""
    k=len(m); A=np.array(P,dtype=np.int16).reshape(-1,k); D={}
    for l in primes(DM[k-1]):
        C=chars(k,l); Z=(C@A.T)%l==0; pk=np.packbits(Z,axis=1)
        for r,b in enumerate(pk): D.setdefault(b.tobytes(),[]).append((l,C[r]))
    I=[(int.from_bytes(b,'big'),b) for b in D]; I.sort(key=lambda q:-q[0].bit_count()); mx=[]
    for v,b in I:
        if not any(v&~u==0 for u,_ in mx): mx.append((v,b))
    out=[]; seen=set()
    for v,b in mx:
        S=[P[i] for i in np.nonzero(np.unpackbits(np.frombuffer(b,np.uint8))[:len(P)])[0]]
        q=canon(m,S)
        if q in seen: continue
        seen.add(q); W=[(l,tuple(int(x) for x in c)) for u,bb in I if v&~u==0 for l,c in D[bb]]; out.append((S,W))
    return out
def options(m,S,W,N):
    k=len(m); A=np.array(S,dtype=np.int16).reshape(-1,k); opts=[]
    for i in range(k):
        for j in range(i):
            if (A[:,i]==A[:,j]).all():
                keep=[a for a in range(k) if a!=i]; return [(-1,len(keep),[m[a]+(m[i] if a==j else 0) for a in keep],{tuple(x[a] for a in keep) for x in S},('merge',i,j))]
    T=np.array(list(itertools.product((-1,0,1),repeat=k)),dtype=np.int16); T=T[(T.sum(1)==0)&T.any(1)]; ok=((T@A.T)==0).all(1)
    for c in T[ok].tolist():
        t=min(m[i] for i in range(k) if c[i]<0); m2=[a+t*b for a,b in zip(m,c)]; keep=[a for a in range(k) if m2[a]]; opts.append((-1,len(keep),[m2[a] for a in keep],{tuple(x[a] for a in keep) for x in S},('shift',c)))
    if opts: return opts
    for l,c in W:
        for lam in range(1,l):
            f=[lam*a%l for a in c]; d=sum(f)//l; T1=max(1,min(m[i]*l//f[i] for i in range(k) if f[i]))
            for t in range(1,T1+1):
                if any(t*f[i]>l*m[i] for i in range(k)): continue
                rest=[l*m[i]-t*f[i] for i in range(k)]; kp=[a//l for a in rest]; fr=[a%l for a in rest]; d2=sum(fr)//l; keep=[i for i in range(k) if kp[i]]; m2=[t]*d+[1]*d2+[kp[i] for i in keep]
                if len(m2)>N: continue
                N2=set()
                for x in S:
                    z=sum(a*b for a,b in zip(f,x))//l; z2=sum(a*b for a,b in zip(fr,x))//l; r=tuple(x[i] for i in keep)
                    for a in pats(d,z):
                        for b in pats(d2,z2): N2.add(a+b+r)
                opts.append((0,len(m2),m2,N2,('dec',l,f,t)))
    return opts
class Solver:
    def __init__(s,N,tl): s.N=N; s.memo={}; s.t0=time.time(); s.tl=tl; s.nodes=0; s.stack=set(); s.won=[]; s.wmv={}; s.fail={}; s.bc={}
    def win(s,m,P,dep): return s.w2(canon(m,P),dep)
    def w2(s,key,dep):
        m,P=key
        if len(m)<=2: 
            if key not in s.wmv: s.wmv[key]=[]; s.won.append(key)
            return True
        r=s.memo.get(key)
        if r is True: return True
        if (r is not None and r>=dep) or key in s.stack or dep==0 or time.time()-s.t0>s.tl: return False
        s.nodes+=1; s.stack.add(key); ok=True; mv=[]
        if key not in s.bc: s.bc[key]=bad(m,P)
        B=sorted(s.bc[key],key=lambda q:-s.fail.get((key,tuple(q[0])),0))
        for S,W in B:
            o=s.move(m,S,W,dep)
            if o is None: ok=False; s.last=(m,sorted(S),W[:2]); s.fail[(key,tuple(S))]=s.fail.get((key,tuple(S)),0)+1; break
            mv.append((S,)+o)
        s.stack.discard(key)
        if ok: s.memo[key]=True; s.wmv[key]=mv; s.won.append(key)
        else: s.memo[key]=max(dep,r or 0)
        return ok
    def move(s,m,S,W,dep):
        L=options(m,S,W,s.N); L.sort(key=lambda o:(o[0],o[1],len(o[3]))); seen=set(); Q=[]
        for o in L:
            q=canon(o[2],o[3])
            if s.memo.get(q) is True: return (o[4],q)
            if q not in seen: seen.add(q); Q.append((o,q))
        for o,q in Q:
            if s.w2(q,dep-1): return (o[4],q)
        return None
if __name__=='__main__':
    N=int(sys.argv[1]); tl=float(sys.argv[2]); P=[x for x in itertools.product((0,1),repeat=N) if 2<=sum(x)<=N-2]; s=Solver(N,tl)
    for dep in range(1,12):
        r=s.win([1]*N,P,dep); print('N',N,'depth',dep,'WIN' if r else 'not shown','nodes',s.nodes,'' if r else str(getattr(s,'last',None))[:400],round(time.time()-s.t0,1),flush=True)
        if r:
            pos={k:i for i,k in enumerate(s.won)}; top=canon([1]*N,P); need=set(); st=[top]
            while st:
                a=st.pop()
                if a in need: continue
                need.add(a); st+=[q for _,_,q in s.wmv[a]]
            L=[k for k in s.won if k in need]; new={k:i for i,k in enumerate(L)}
            assert all(new[q]<new[k] for k in L for _,_,q in s.wmv[k]); json.dump([dict(m=k[0],P=k[1],moves=[dict(S=S,mv=mv,to=new[q]) for S,mv,q in s.wmv[k]]) for k in L],open(f'd{N}.json','w')); print('states',len(L)); break
        if time.time()-s.t0>tl: break
