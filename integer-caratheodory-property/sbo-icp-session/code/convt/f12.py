"""Independent exact check of the LC_f / T_f counterexample F12 (pure integers/Fractions, no import of the search code; constraints = ALL subsets of E for both matroids).
usage: f12.py [ctrl]"""
import itertools,random,sys
from fractions import Fraction as F
n=12; r=6; full=(1<<n)-1; pc=lambda x: bin(x).count('1')
# M1: generic points; elements 0,1,2,3,10,11 = coordinate points a,b,c,d,e,g ; 4 on ab, 6 on cd, 8 on dg, 5 on bde, 7 on ace, 9 on bcg
SUP={0:'a',1:'b',2:'c',3:'d',10:'e',11:'g',4:'ab',6:'cd',8:'dg',5:'bde',7:'ace',9:'bcg'}
W=[35,29,36,33,29,29,29,35,28,31,35,35]; K=64; Fe=8
def matching(S):
    m={}
    def aug(e,seen):
        for c in SUP[e]:
            if c not in seen:
                seen.add(c)
                if c not in m or aug(m[c],seen): m[c]=e; return True
        return False
    return all(aug(e,set()) for e in S)
B1={b for b in range(1<<n) if pc(b)==r and matching([i for i in range(n) if b>>i&1])}
# second construction of M1: determinant over a large prime field with random coefficients
P=(1<<61)-1; rnd=random.Random(5); col={e:[rnd.randrange(1,P) if 'abcdeg'[i] in SUP[e] else 0 for i in range(6)] for e in range(n)}
def det(b):
    M=[col[e][:] for e in range(n) if b>>e&1]
    for i in range(r):
        q=next((j for j in range(i,r) if M[j][i]),None)
        if q is None: return 0
        M[i],M[q]=M[q],M[i]; inv=pow(M[i][i],P-2,P)
        for j in range(i+1,r):
            t=M[j][i]*inv%P; M[j]=[(x-t*y)%P for x,y in zip(M[j],M[i])]
    return 1
assert B1=={b for b in range(1<<n) if pc(b)==r and det(b)}
B2={sum(1<<(i+6*s) for i,s in enumerate(z)) for z in itertools.product((0,1),repeat=6)}
def rk(B): return [max(pc(b&S) for b in B) for S in range(1<<n)]
R=[rk(B1),rk(B2)]; wS=[sum(W[i] for i in range(n) if S>>i&1) for S in range(1<<n)]
Q=sorted(B1&B2); cons={}   # value vector on Q -> smallest slack (integers over K)
for i in range(n): cons[tuple(b>>i&1 for b in Q)]=W[i]
for rr in R:
    for S in range(1,1<<n):
        s=rr[S]*K-wS[S]; assert s>=0; v=tuple(rr[S]-pc(b&S) for b in Q); cons[v]=min(cons.get(v,s),s)
C=[(v,s) for v,s in cons.items() if any(v)]; m=min(s for v,s in C); att=[v for v,s in C if s==m]
print('|B1|,|B2|,|Q| =',len(B1),len(B2),len(Q),' distinct inequalities',len(C),' zero slacks',sum(s==0 for v,s in C),' m =',m,'/',K)
fv=tuple(b>>Fe&1 for b in Q); print('attained by',len(att),'value vector(s); it is x_8:',att==[fv])
E=[i for i in range(len(Q)) if fv[i]==1]; win=[];odd=[];single=[]
def window(a,b,mu):
    lo,hi=F(0),F(1); L=[]
    for v,s in C:
        x,y=v[a],v[b]
        if x==y:
            if mu*x>s: return None
        else:
            t=F(s-mu*y,mu*(x-y)); L.append((t,x-y))
            if x>y: hi=min(hi,t)
            else: lo=max(lo,t)
    return None if lo>hi else (lo,hi,sorted({abs(d) for t,d in L if t==lo and d<0}),sorted({abs(d) for t,d in L if t==hi and d>0}))
for a in E:
    if all(m*v[a]<=s for v,s in C): single.append(a)
    for b in E:
        if a<b:
            w=window(a,b,m)
            if w: win.append((a,b)+w)
st=lambda i:[e for e in range(n) if Q[i]>>e&1]
print('|E_f| =',len(E),' single bases of E_f feasible at level m:',len(single)); print('feasible pairs of E_f:')
for a,b,lo,hi,dl,dh in win: print('  u',st(a),'v',st(b),'t in [',lo,',',hi,']  |g(u)-g(v)| tight at the ends:',dl,dh)
print('LC_f holds:',bool(single) or any(1 in w[4] and w[2]>0 or 1 in w[5] and w[3]<1 for w in win))
# Rule 1'
best=[]
for a in range(len(Q)):
    lam=min(F(s,v[a]) for v,s in C if v[a]); 
    if any(v[a]==1 and s==lam for v,s in C): best.append((st(a),lam/K))
print("Rule 1' bases:",[(b,str(l)) for b,l in best])
