"""P7 (non-gammoid pair) and T8' (second T-pair, point W/504) glued along 0, 1 or 2 elements (swap e<->e' on side 2).
glue.py            : the three quoted instances, exact: Rule 1', Rule 2 windows, Rule 2*, dimension, saturated simplex, controls
glue.py scan m i p : scan of all glueings with m links (part i of p)"""
import sys
from refute import *; from rule2g import find
T9A= [15, 27, 29, 39, 43, 45, 46, 51, 53, 58, 60, 71, 75, 77, 78, 83, 85, 89, 90, 92, 99, 101, 102, 105, 106, 113, 114, 116, 120, 135, 139, 141, 142, 147, 149, 153, 154, 156, 163, 166, 169, 170, 172, 177, 178, 180, 184, 197, 201, 204, 209, 216, 225, 228, 232, 240]
T9B= [23, 27, 29, 51, 54, 57, 58, 60, 71, 75, 77, 83, 85, 86, 89, 90, 92, 99, 102, 105, 106, 108, 113, 114, 116, 120, 135, 139, 141, 147, 149, 150, 153, 154, 156, 163, 166, 169, 170, 172, 177, 180, 184, 195, 201, 209, 210, 216, 226, 232, 240]
W=[264,275,300,233,231,205,215,293]; K=504
perm=lambda M,pi:[sum(1<<pi[i] for i in range(15) if b>>i&1) for b in M]
def test(links,w,k=K,kind='nongammoid'):
    A7,B7=P7[kind]; s=lambda X,Y:[x|y<<7 for x in X for y in Y]; pi=list(range(15))
    for a,b in links: pi[a],pi[b]=b,a
    c=ineqs(15,s(A7,T9A),perm(s(B7,T9B),pi),w,k); Q,sl,H_,rk=c
    if sl.min()<0: return None
    r,L=rule1p(Q,sl,H_); m,f=bits(15,*c,w,k); o=None
    if not r: o=[(g,len(windows(Q,sl,H_,g,m)[1])) for g in f]
    return len(Q),len(r),float(L/k),float(F(m,k)),f,o
def p7w(fix,rng=None):
    rest=[i for i in range(7) if i not in fix]; R=3*K-sum(fix.values()); w=[0]*7
    if rng: rng.shuffle(rest)
    for i,v in fix.items(): w[i]=v
    for q,i in enumerate(rest): w[i]=R//len(rest)+(q<R%len(rest))
    return w
def full(links,w):
    s=lambda X,Y:[x|y<<7 for x in X for y in Y]; pi=list(range(15))
    for a,b in links: pi[a],pi[b]=b,a
    A7,B7=P7['nongammoid']; M1,M2=s(A7,T9A),perm(s(B7,T9B),pi); return (M1,M2)+tuple(ineqs(15,M1,M2,w,K))
def quoted():
    U=[b for b in range(64) if bin(b).count('1')==3]; K4=[b for b in U if b not in (7,49,42,28)]; op=[sum(1<<i for i in c) for c in itertools.product((0,3),(1,4),(2,5))]
    print("T8' matroid/strict SBO",[(is_matroid(M,8),is_sbo(M,8)) for M in (T9A,T9B)])
    Q,sl,H_,_=ineqs(6,K4,op,[1]*6,2); print('control M(K4) x pairs, Rule 2*:',find(Q,sl,H_)); Q,sl,H_,_=ineqs(7,*P7['nongammoid'],[3]*7,7); print('control P7, Rule 2*:',find(Q,sl,H_))
    for links,w in (([],[216]*7+W),([(0,10)],[233,214,213,213,213,213,213]+W),([(3,10),(6,12)],[215,215,215,233,215,214,205]+W)):
        M1,M2,Q,sl,H_,rk=full(links,w); X=np.array([[b>>i&1 for i in range(15)] for b in Q]); dim=np.linalg.matrix_rank(X-X[0]); intr=not any(sl[i]==0 and (H_[:,i]>0).any() for i in range(len(sl)))
        r,L=rule1p(Q,sl,H_); m,f=bits(15,Q,sl,H_,rk,w,K); o=[(g,)+(lambda z:(z[0],len(z[1])))(windows(Q,sl,H_,g,m)) for g in f]
        print('links',links,'w',w,'k',K,'| common',len(Q),'dim',dim,'p interior',intr,"| Rule 1' bases",len(r),'max lambda*',L/K,'m',F(m,K),'(bit, eligible, windows)',o,'| Rule 2*',find(Q,sl,H_,order=1),'| saturated simplex',(simplex(15,Q,w,K) or [None,None])[1],
              '| bases using exactly one of a glued pair',[sum(1 for v in Q if (v>>a&1)!=(v>>b&1)) for a,b in links],flush=True)
if __name__=='__main__' and len(sys.argv)<2: quoted()
if __name__=='__main__' and len(sys.argv)>2:
    mode=sys.argv[2]; part=int(sys.argv[3]); parts=int(sys.argv[4]); j=-1; st=[0,0,0]
    for a,b in itertools.permutations(range(7),2):
        for x,y in ((3,4),(3,5),(3,6),(4,5),(4,6),(5,6)):
            if mode=='1' and (b!=(a+1)%7 or y!=x+1 and (x,y)!=(5,6)): continue
            j+=1
            if j%parts!=part or mode=='0': continue
            fx={a:W[x]} if mode=='1' else {a:W[x],b:W[y]}; L=[(a,7+x)] if mode=='1' else [(a,7+x),(b,7+y)]
            w=p7w(fx)+W; u=test(L,w); st[0]+=1
            if u and u[1]==0:
                st[1]+=1; st[2]+=any(z==0 for _,z in u[5])
                if st[1]<4: print(L,w,u,flush=True)
    print(mode,part,'tested, no Rule 1prime, also no window:',st)
