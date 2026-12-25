"""|X| = 2, e in H xor K: inspect the 2D image pi = (q0(K), q1(H)) of the D^P vertices (exact enumeration, dpv)."""
import sys, json, random, collections
sys.path.insert(0,'.')
from fractions import Fraction as Fr
import dpv, ssc
def popc(x): return bin(x).count('1')
rng=random.Random(int(sys.argv[2])); st=collections.Counter(); shown=0
for L in open(sys.argv[1]):
    f=json.loads(L)
    if f.get('status')!='ok': continue
    n=f['n']; B1,N=f['B1'],f['B2']; r=popc(N[0]); X=ssc.caps_of(B1,N,n)
    if len(X)!=2: continue
    V=sorted(set(B1)&set(N))
    for _ in range(int(sys.argv[3])):
        wt=[Fr(rng.randint(1,9)) for _ in V]; Hh=rng.choice(X); nb=[i for i,x in enumerate(V) if popc(x&Hh)==r-1]
        for i in nb: wt[i]*=rng.randint(5,80)
        s=sum(wt); p=[sum((wt[i] for i,x in enumerate(V) if x>>j&1),Fr(0))/s for j in range(n)]
        if any(sum(p[j] for j in range(n) if Z>>j&1)>=r-1 for Z in X): continue
        VV=dpv.vertices(n,N,p)
        for e,Lv in VV.items():
            if not 0<p[e]<1: continue
            ins=[Z for Z in X if Z>>e&1]
            if len(ins)!=1: continue
            H=ins[0]; K=[Z for Z in X if Z!=H][0]
            pts=[(sum(q0[j] for j in range(n) if K>>j&1), sum(q1[j] for j in range(n) if H>>j&1)) for q0,q1,_,_ in Lv]
            feas=[a<=r-1 and b<=r-1 for a,b in pts]
            st['pairs']+=1; st['feasible']+=any(feas)
            # rule: minimise x+y
            i=min(range(len(pts)),key=lambda k:pts[k][0]+pts[k][1]); st['min_x+y']+=feas[i]
            i=min(range(len(pts)),key=lambda k:(pts[k][0],pts[k][1])); st['lex_x_y']+=feas[i]
            i=min(range(len(pts)),key=lambda k:(pts[k][1],pts[k][0])); st['lex_y_x']+=feas[i]
            i=min(range(len(pts)),key=lambda k:max(pts[k])); st['min_max']+=feas[i]
            i1=min(range(len(pts)),key=lambda k:(pts[k][0],pts[k][1])); i2=min(range(len(pts)),key=lambda k:(pts[k][1],pts[k][0])); st['lex_either']+=feas[i1] or feas[i2]
            if not (feas[i1] or feas[i2]) and shown<3: shown+=1; print('both lex infeasible', [(str(a),str(b)) for a,b in pts])
print(dict(st))
