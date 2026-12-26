# independent Burnside count of AG(2,3) piece lists: set partitions of the ground set into r blocks, f1,f2 in different blocks (same for g1,g2)
import itertools as I
from math import factorial
P=[(x,y) for x in range(3) for y in range(3)]; ix={p:i for i,p in enumerate(P)}
G=[[ix[((a*x+b*y+s)%3,(c*x+d*y+t)%3)] for x,y in P] for a,b,c,d,s,t in I.product(range(3),repeat=6) if (a*d-b*c)%3]
assert len(G)==432
def orbits(perms,r,bad,need=None):
    # Burnside over the group perms x S_r acting on surjective colourings
    n=len(perms[0]); tot=0
    from collections import Counter
    for s,mult in Counter(map(tuple,perms)).items():
        seen=[0]*n; cyc=[]
        for i in range(n):
            if not seen[i]:
                c=[]; j=i
                while not seen[j]: seen[j]=1; c.append(j); j=s[j]
                cyc.append(c)
        for q in I.permutations(range(r)):
            # colourings with col(s(i))=q(col(i))
            opts=[]
            for c in cyc:
                o=[]
                for x in range(r):
                    y=x; v={}
                    for j in c: v[j]=y; y=q[y]
                    if y==x: o.append(v)
                opts.append(o)
            def cnt():
                k=0
                for ch in I.product(*opts):
                    v={}
                    for d in ch: v.update(d)
                    if len(set(v.values()))==r and all(v[a]!=v[b] for a,b in bad) and (need is None or need(v)): k+=1
                return k
            tot+=mult*cnt()
    g=len(perms)*factorial(r); assert tot%g==0; return tot//g
import sys
k=sys.argv[1]
st=lambda *F:[g for g in G if all(g[f]==f for f in F)]
def ext(g,m,sw): return list(g[:m])+sw
inside=lambda m:(lambda r:(lambda v:len({v[i] for i in range(m)})==r))
if k in('leafpar','leafser'):
    r=3 if k=='leafpar' else 4; print(k,orbits([ext(g,8,s) for g in st(8) for s in([8,9],[9,8])],r,[(8,9)],inside(8)(r)))
elif k in('trpar','trser'):
    r=3 if k=='trpar' else 4; print(k,orbits([ext(g,9,s) for g in G for s in([9,10],[10,9])],r,[(9,10)],inside(9)(r)))
elif k=='tr1': print(k,orbits([ext(g,9,[9]) for g in G],3,[],inside(9)(3)))
else:
    # points 7,8 replaced: elements 7,8 (from pt 7), 9,10 (from pt 8)
    r={'midpp':3,'midps':4,'midss':5}[k]; X=[]
    for g in G:
        if g[7]==7 and g[8]==8: X+= [ext(g,7,list(a+b)) for a in((7,8),(8,7)) for b in((9,10),(10,9))]
        if k!='midps' and g[7]==8 and g[8]==7: X+=[ext(g,7,list(a+b)) for a in((9,10),(10,9)) for b in((7,8),(8,7))]
    print(k,orbits(X,r,[(7,8),(9,10)]))
