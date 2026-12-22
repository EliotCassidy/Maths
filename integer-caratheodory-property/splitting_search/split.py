"""Gijswijt-Regts splitting test. For a pair of matroids (lists of bases as bitmasks on n elements), an integer target w and
degree k: for each element e with 2 <= w_e <= k-2, decide exactly whether Q_e = r P^{e=1} cap (w-(k-r) P^{e=0}) has an integral vertex."""
import itertools as I
from functools import lru_cache
def ranks(n,B):
    r=[0]*(1<<n)
    for U in range(1<<n): r[U]=max(bin(U&b).count('1') for b in B)
    return r
def rank_q(rows,n):
    """exact rank of integer rows (fraction-free elimination)"""
    M=[list(x) for x in rows]; rk=0; col=0; m=len(M)
    for col in range(n):
        p=next((i for i in range(rk,m) if M[i][col]),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]; pv=M[rk]
        for i in range(m):
            if i!=rk and M[i][col]:
                f=M[i][col]; M[i]=[a*pv[col]-f*b for a,b in zip(M[i],pv)]
                g=0
                for a in M[i]: g=__import__('math').gcd(g,a)
                if g>1: M[i]=[a//g for a in M[i]]
        rk+=1
        if rk==n: break
    return rk
class Pair:
    def __init__(s,n,B1,B2):
        s.n=n; s.R=[ranks(n,B1),ranks(n,B2)]; s.C=sorted(set(B1)&set(B2)); s.rho=bin(B1[0]).count('1')
        # only flats matter for validity; use all subsets with r(U)<|U| or singletons (cheap and exact)
        s.U=[U for U in range(1,1<<n)]
        s.vec=lambda U:[(U>>i)&1 for i in range(n)]
    def inside(s,z,t):
        """is the integer vector z in t*P (H-description)"""
        if min(z)<0 or sum(z)!=t*s.rho: return False
        for U in s.U:
            zu=sum(z[i] for i in range(s.n) if U>>i&1)
            if zu>t*s.R[0][U] or zu>t*s.R[1][U]: return False
        return True
    def is_vertex(s,y,w,e,r,k):
        n=s.n; rows=[[1]*n,[int(i==e) for i in range(n)]]
        z=[a-b for a,b in zip(w,y)]
        for i in range(n):
            if y[i]==0 or z[i]==0: rows.append([int(j==i) for j in range(n)])
        for U in s.U:
            yu=sum(y[i] for i in range(n) if U>>i&1); zu=sum(z[i] for i in range(n) if U>>i&1)
            for R in s.R:
                if yu==r*R[U] or zu==(k-r)*R[U]: rows.append(s.vec(U)); break
        return rank_q(rows,n)==n
    def points(s,w,e,r,k):
        """all integral points y of Q_e, enumerated through the smaller side as sums of bases"""
        n=s.n; C1=[b for b in s.C if b>>e&1]; C0=[b for b in s.C if not b>>e&1]
        small,big=(r,k-r)
        if r<=k-r: side,cnt,oth=C1,r,k-r
        else: side,cnt,oth=C0,k-r,r
        seen=set()
        for ms in I.combinations_with_replacement(range(len(side)),cnt):
            v=[0]*n
            for j in ms:
                b=side[j]
                for i in range(n):
                    if b>>i&1: v[i]+=1
            v=tuple(v)
            if v in seen: continue
            seen.add(v); rest=[a-b for a,b in zip(w,v)]
            if s.inside(rest,oth): yield (list(v) if side is C1 else rest)
    def split(s,w,k):
        """returns dict e -> (number of integral points, number of integral vertices)"""
        out={}
        for e in range(s.n):
            r=w[e]
            if not 2<=r<=k-2: continue
            pts=list(s.points(w,e,r,k)); nv=sum(s.is_vertex(y,w,e,r,k) for y in pts); out[e]=(len(pts),nv)
        return out
