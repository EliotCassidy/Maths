import itertools as I
from split import *
E='abcdepq'; ix={c:i for i,c in enumerate(E)}; n=7
m=lambda s:sum(1<<ix[c] for c in s)
nonb={m(t) for t in ('eab','ecd','pad','qbc')}
B1=[m(''.join(t)) for t in I.combinations(E,3) if m(''.join(t)) not in nonb]
B2=[m(x+y+z) for x in 'ac' for y in 'bd' for z in 'epq']
P=Pair(n,B1,B2); C=P.C
w=[11,11,11,11,8,7,7]; k=22
def S_points(r):
    """integral points of r P cap (w-(k-r)P), no coordinate fixed"""
    side,cnt,oth=(C,r,k-r) if r<=k-r else (C,k-r,r); seen=set()
    for ms in I.combinations_with_replacement(range(len(C)),cnt):
        v=[0]*n
        for j in ms:
            for i in range(n): v[i]+=C[j]>>i&1
        v=tuple(v)
        if v in seen: continue
        seen.add(v); rest=[a-b for a,b in zip(w,v)]
        if P.inside(rest,oth): yield list(v) if r<=k-r else rest
def is_vertex_S(y,r):
    rows=[[1]*n]; z=[a-b for a,b in zip(w,y)]
    for i in range(n):
        if y[i]==0 or z[i]==0 or y[i]==r or z[i]==k-r: rows.append([int(j==i) for j in range(n)])
    for U in P.U:
        yu=sum(y[i] for i in range(n) if U>>i&1); zu=sum(z[i] for i in range(n) if U>>i&1)
        for R in P.R:
            if yu==r*R[U] or zu==(k-r)*R[U]: rows.append(P.vec(U)); break
    return rank_q(rows,n)==n
for r in sorted(set(w)):
    pts=list(S_points(r)); nv=[y for y in pts if is_vertex_S(y,r)]
    print('r',r,'integral points',len(pts),'integral vertices',len(nv),'examples',nv[:3],flush=True)
