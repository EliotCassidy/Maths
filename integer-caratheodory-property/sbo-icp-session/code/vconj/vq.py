"""EXACT test of Conjecture V, Lemma SS at a point p for a pair (M1,M2) (all arithmetic in Fractions).
For each fractional e: all vertices of D^Q_e(p) = D^(1) cap D^(2) are enumerated by exact double description in the
(d-1)-dimensional chart of Q cap {x_e = const}.  By Lemma G a vertex of D^(i) lying in the other polytope IS a vertex of D^Q, so
V holds at (p,e) iff some vertex of D^Q is a vertex of D^(1) or of D^(2) (block graph of tight sets of M_i alone is a forest).
SS holds at (p,e) iff some vertex of D^Q has index 1 (lattice index, integer kernels)."""
import sys, itertools, math
from fractions import Fraction as Fr
pc=lambda x:bin(x).count('1')
def ranks(B,n): return [max(pc(S&b) for b in B) for S in range(1<<n)]
def rref(rows):
    rows=[[Fr(x) for x in r] for r in rows]; piv=[]; k=0
    if not rows: return [],[]
    for c in range(len(rows[0])):
        i=next((i for i in range(k,len(rows)) if rows[i][c]!=0),None)
        if i is None: continue
        rows[k],rows[i]=rows[i],rows[k]; v=rows[k][c]; rows[k]=[x/v for x in rows[k]]
        for i in range(len(rows)):
            if i!=k and rows[i][c]!=0: f=rows[i][c]; rows[i]=[a-f*b for a,b in zip(rows[i],rows[k])]
        piv.append(c); k+=1
    return rows[:k],piv
def dd(cons,d):
    """vertices of {u: a.u<=b} given as list of (a,b); first 2d constraints must be the box  lo<=u_k<=hi"""
    box=cons[:2*d]; V=[]
    for ch in itertools.product((0,1),repeat=d):
        u=[None]*d; T=set()
        for k in range(d):
            a,b=box[2*k+ch[k]]; u[k]=b*a[k]; T.add(2*k+ch[k])   # a[k]=+-1
        V.append((tuple(u),frozenset(T)))
    for idx in range(2*d,len(cons)):
        a,b=cons[idx]; val=[sum(x*y for x,y in zip(a,u))-b for u,_ in V]
        if all(v<=0 for v in val):
            V=[(u,T|{idx}) if v==0 else (u,T) for (u,T),v in zip(V,val)]; continue
        P=[i for i,v in enumerate(val) if v>0]; N=[i for i,v in enumerate(val) if v<0]; Z=[i for i,v in enumerate(val) if v==0]
        new=[(V[i][0],V[i][1]|{idx}) for i in Z]
        for i in P:
            for j in N:
                T=V[i][1]&V[j][1]
                if len(T)<d-1: continue
                if any(k!=i and k!=j and T<=V[k][1] for k in range(len(V))): continue
                s=val[i]/(val[i]-val[j]); new.append((tuple(x+(y-x)*s for x,y in zip(V[i][0],V[j][0])),T|{idx}))
        V=[V[i] for i in N]+new
        # merge duplicates
        D={}
        for u,T in V: D[u]=D.get(u,frozenset())|T
        V=list(D.items())
        if not V: return []
    return [u for u,_ in V]
def comps(tight,els):
    """partition of els by the lattice of tight sets: f~g iff in the same tight sets"""
    D={}
    for f in els: D.setdefault(tuple(S>>f&1 for S in tight),[]).append(f)
    return list(D.values())
def cyclo(P0,P1,els):
    par={}
    def F(a):
        while par[a]!=a: a=par[a]
        return a
    b0={f:('0',i) for i,C in enumerate(P0) for f in C}; b1={f:('1',i) for i,C in enumerate(P1) for f in C}
    for f in els: par[b0[f]]=b0[f]; par[b1[f]]=b1[f]
    c=0
    for f in els:
        a,b=F(b0[f]),F(b1[f])
        if a==b: c+=1
        else: par[a]=b
    return c
def int_kernel(rows,m):
    """Z-basis of {y in Z^m : rows y = 0} by integer column reduction"""
    U=[[int(i==j) for j in range(m)] for i in range(m)]  # columns as rows of U (vectors)
    vec=U
    for r in rows:
        while True:
            vals=[sum(a*b for a,b in zip(r,v)) for v in vec]; nz=[i for i,x in enumerate(vals) if x]
            if len(nz)<=1: break
            i=min(nz,key=lambda i:abs(vals[i]))
            for j in nz:
                if j!=i: q=vals[j]//vals[i]; vec[j]=[a-q*b for a,b in zip(vec[j],vec[i])]
        if nz: vec.pop(nz[0])
    return vec
def index(L):
    """index of the lattice spanned by the independent integer vectors L in its saturation: product of Smith invariants; None if dependent"""
    A=[list(v) for v in L]; prod=1; m=len(A[0]) if A else 0
    while A:
        # smith step
        ent=[(abs(A[i][j]),i,j) for i in range(len(A)) for j in range(m) if A[i][j]]
        if not ent: return None
        while True:
            v,i,j=min((abs(A[i][j]),i,j) for i in range(len(A)) for j in range(m) if A[i][j])
            done=True
            for k in range(len(A)):
                if k!=i and A[k][j]: q=A[k][j]//A[i][j]; A[k]=[a-q*b for a,b in zip(A[k],A[i])]; done&=A[k][j]==0
            for l in range(m):
                if l!=j and A[i][l]:
                    q=A[i][l]//A[i][j]
                    for k in range(len(A)): A[k][l]-=q*A[k][j]
                    done&=A[i][l]==0
            if done: break
        prod*=abs(A[i][j]); A.pop(i)
        if A and any(not any(r) for r in A): return None
    return prod
def analyse(B1,B2,n,p,elems=None,R1=None,R2=None):
    R1=R1 or ranks(B1,n); R2=R2 or ranks(B2,n); r=pc(B1[0]); V=[b for b in B1 if b in set(B2)]; p=[Fr(x) for x in p]; out={}
    Vv=[[b>>i&1 for i in range(n)] for b in V]; full=(1<<n)-1
    for e in (elems if elems is not None else range(n)):
        t=p[e]
        if not 0<t<1: continue
        # start point q1 : from an exact decomposition of p
        T,piv=rref([[a-b for a,b in zip(v,Vv[0])] for v in Vv[1:]]+[]) 
        # subspace of T with e-coordinate 0
        if e in piv:   # put e as first pivot by reordering
            pass
        order=[e]+[i for i in range(n) if i!=e]; T,piv=rref([[v[i]-Vv[0][i] for i in order] for v in Vv[1:]])
        T=T[1:] if piv and piv[0]==0 else T; piv=piv[1:] if piv and piv[0]==0 else piv
        dirs=[[None]*n for _ in T]
        for D,row in zip(dirs,T):
            for k,i in enumerate(order): D[i]=row[k]
        d=len(dirs); pe=[order[c] for c in piv]
        w=decomp(V,p,n); q1=[sum((w[k] for k,b in enumerate(V) if b>>e&1 and b>>i&1),Fr(0))/t for i in range(n)]
        # shift so that pivot coordinates are the parameters: q1(u) = q1 + sum (u_k - q1[pe_k]) dirs_k
        base=list(q1)
        for k in range(d): c=base[pe[k]]; base=[a-c*b for a,b in zip(base,dirs[k])]
        cons=[]; 
        for k in range(d):
            a=[Fr(0)]*d; a[k]=Fr(-1); cons.append((tuple(a),Fr(0))); a=[Fr(0)]*d; a[k]=Fr(1); cons.append((tuple(a),Fr(1)))
        best={}
        for S in range(1,full):
            c=[sum(D[i] for i in range(n) if S>>i&1) for D in dirs]; bs=sum(base[i] for i in range(n) if S>>i&1); ps=sum(p[i] for i in range(n) if S>>i&1)
            for sg,rhs in ((1,min(R1[S],R2[S])-bs),(-1,((1-t)*min(R1[S],R2[S])-ps)/t+bs)):
                a=[sg*x for x in c]; nz=next((abs(x) for x in a if x),None)
                if nz is None: assert rhs>=0; continue
                key=tuple(x/nz for x in a); v=rhs/nz
                if key not in best or v<best[key]: best[key]=v
        cons+=[(k,v) for k,v in best.items()]
        U=dd(cons,d) if d else [()]
        els=[i for i in range(n) if i!=e]; st=dict(nv=len(U),V1=0,V2=0,ind={})
        for u in U:
            q=list(base)
            for k in range(d): q=[a+u[k]*b for a,b in zip(q,dirs[k])]
            q0=[(a-t*b)/(1-t) for a,b in zip(p,q)]
            assert q[e]==1 and q0[e]==0 and min(q)>=0 and min(q0)>=0
            sums=lambda x:subset_sums(x,n)
            s1=sums(q); s0=sums(q0); P={}
            for nm,R in (('1',R1),('2',R2)):
                P[nm+'1']=[S for S in range(1<<n) if s1[S]==R[S]]; P[nm+'0']=[S for S in range(1<<n) if s0[S]==R[S]]
                assert all(s1[S]<=R[S] and s0[S]<=R[S] for S in range(1<<n))
            c1=cyclo(comps(P['10'],els),comps(P['11'],els),els)==0; c2=cyclo(comps(P['20'],els),comps(P['21'],els),els)==0
            rows=lambda a,b:[[int(i in C) for i in els] for X in (P['1'+a],P['2'+a]) for C in comps(X,els)]
            I=index(int_kernel(rows('0',0),n-1)+int_kernel(rows('1',0),n-1)) if n>1 else 1
            if I is None: raise RuntimeError('not a vertex')
            if (c1 or c2): assert I==1
            st['V1']+=c1; st['V2']+=c2; st['ind'][I]=st['ind'].get(I,0)+1
        out[e]=st
    return out
def subset_sums(x,n):
    s=[Fr(0)]*(1<<n)
    for S in range(1,1<<n): l=S&-S; s[S]=s[S^l]+x[l.bit_length()-1]
    return s
_c={}
def decomp(V,p,n):
    k=(tuple(V),tuple(p))
    if k not in _c:
        from partner import weights
        w=weights(V,p); assert w is not None,'p not in Q'; D=sum(w); _c[k]=[Fr(x,D) for x in w]
    return _c[k]
if __name__=='__main__':
    # usage: vq.py file  : lines  n k1 B1 k2 B2 w(common bases in order of B1)
    for L in open(sys.argv[1]):
        a=list(map(int,L.split())); n=a[0]; k=a[1]; B1=a[2:2+k]; k2=a[2+k]; B2=a[3+k:3+k+k2]; w=a[3+k+k2:]; V=[b for b in B1 if b in set(B2)]
        D=sum(w); p=[Fr(sum(x for x,b in zip(w,V) if b>>i&1),D) for i in range(n)]
        o=analyse(B1,B2,n,p); print('p=',[str(x) for x in p]); print('V holds:',any(s['V1']+s['V2'] for s in o.values()),' SS holds:',any(1 in s['ind'] for s in o.values()))
        for e,s in o.items(): print(' ',e,s,flush=True)
