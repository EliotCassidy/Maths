# Own checker for the certificates of Corollary I6 (code/convt/instances/c4,c5,c6.json). Written from the statement, no import from code/convt.
# Coverage: for every prime l<=9 (max 0/1 determinant of order <=6 is 9) and every character c != 0 mod l with sum c = 0, the kernel rows of P must lie in some listed S.
# (Rows + all-one row fail to generate Z^k iff such an (l,c) kills them all; in the rank-deficient case any prime works.)
import json,sys,itertools
import numpy as np
from fractions import Fraction as F
def go(N,fn):
    C=json.load(open(fn)); cnt={'merge':0,'shift':0,'dec':0}; mk=0
    for n,st in enumerate(C):
        m,P=st['m'],[tuple(x) for x in st['P']]; k=len(m); mk=max(mk,k); assert sum(m)==N and all(isinstance(a,int) and a>0 for a in m) and k<=6
        if k==1: continue
        L=[frozenset(map(tuple,q['S'])) for q in st['moves']]; X=np.array(P); seen=set()
        for l in (2,3,5,7):
            ch=np.array([c for c in itertools.product(range(l),repeat=k) if any(c) and sum(c)%l==0]); Z=(ch@X.T)%l==0
            for z in np.unique(Z,axis=0):
                R=frozenset(P[i] for i in np.where(z)[0])
                if R not in seen: seen.add(R); assert any(R<=S for S in L),('uncovered',n,l)
        for q,S in zip(st['moves'],L):
            ty,*a=q['mv']; cnt[ty]+=1; T=C[q['to']]; assert q['to']<n
            # new weighted columns as linear forms of old columns, or unknown bases with a prescribed sum
            if ty=='merge': c=[0]*k; c[a[0]]=-1; c[a[1]]=1; coef=[x+m[a[0]]*y for x,y in zip(m,c)]; assert all(x[a[0]]==x[a[1]] for x in S); groups=[]
            elif ty=='shift':
                c=a[0]; assert sum(c)==0 and all(sum(i*j for i,j in zip(c,x))==0 for x in S); t=min(F(m[i],-c[i]) for i in range(k) if c[i]<0); coef=[x+t*y for x,y in zip(m,c)]; groups=[]
            else:
                l,f,t=a; assert t>0; r=[F(m[i])-F(t*f[i],l) for i in range(k)]; assert min(r)>=0 and min(f)>=0; coef=[x.numerator//x.denominator for x in r]
                groups=[(t,[F(x,l) for x in f]),(1,[x-y for x,y in zip(r,coef)])]     # integral points of dQ, eQ, each decomposed (SBO)
            keep=[i for i in range(k) if coef[i]]; assert min(coef)>=0; m2=[]; new=[((),x) for x in S]
            for wt,g in groups:
                d=sum(g); assert d.denominator==1; d=int(d); m2+=[wt]*d; nn=[]
                for y,x in new:
                    z=sum(i*j for i,j in zip(g,x)); assert F(z).denominator==1 and 0<=z<=d; nn+=[(y+b,x) for b in itertools.product((0,1),repeat=d) if sum(b)==z]
                new=nn
            m2+=[coef[i] for i in keep]; R={y+tuple(x[i] for i in keep) for y,x in new}; TP=set(map(tuple,T['P']))
            assert sum(m2)==N and len(m2)==len(T['m'])
            assert any([m2[i] for i in p]==T['m'] and all(tuple(y[i] for i in p) in TP for y in R) for p in itertools.permutations(range(len(m2)))),('target',n)
    assert C[-1]['m']==[1]*N and set(map(tuple,C[-1]['P']))=={x for x in itertools.product((0,1),repeat=N) if 1<sum(x)<N-1}
    print('N',N,'accepted; states',len(C),'max columns',mk,cnt,flush=True); return C
if __name__=='__main__':
    for N in (4,5,6): C=go(N,f'../convt/instances/c{N}.json')
    # planted errors must be rejected
    import copy,tempfile,os,random
    rng=random.Random(1); rej=tot=0
    for _ in range(40):
        D=copy.deepcopy(C); n=rng.randrange(2,len(D)); st=D[n]; how=rng.randrange(3)
        if how==0: st['moves'].pop(rng.randrange(len(st['moves'])))
        elif how==1: q=rng.choice(st['moves']); q['to']=(q['to']+1)%n
        else:
            j=rng.randrange(1,len(D)-1); D[j]['P'].pop(rng.randrange(len(D[j]['P']))) if D[j]['P'] else None
        fd,fn=tempfile.mkstemp(); os.write(fd,json.dumps(D).encode()); os.close(fd); tot+=1
        try:
            so=sys.stdout; sys.stdout=open(os.devnull,'w'); go(6,fn)
        except (AssertionError,ValueError,IndexError): rej+=1
        finally: sys.stdout=so; os.remove(fn)
    print('planted errors rejected',rej,'of',tot)
