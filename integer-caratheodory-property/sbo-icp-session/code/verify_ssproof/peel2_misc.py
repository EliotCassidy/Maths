# Own checks for peel2_REPORT: strict SBO and non-gammoid certificates of the two settled pairs; Corollary I4 by exhaustive simplex search on random integral points.
import sys,random,itertools
from peel_check import *
def pairs(fn):
    for l in open(fn):
        a=list(map(int,l.split())); n=a[0]; M1=a[2:2+a[1]]; a=a[2+a[1]:]; yield n,M1,a[1:1+a[0]]
def lines_of(M,n,contract,keep,dual):
    full=(1<<n)-1
    if dual: M=[full^b for b in M]
    r=rank(M,n); c=sum(1<<i for i in contract); R=lambda S:int(r[S|c]-r[c]); K=sum(1<<i for i in keep)
    assert R(K)==3 and all(R(1<<a|1<<b)==2 for a,b in itertools.combinations(keep,2))     # simple of rank 3
    fl=[S for S in range(1<<n) if S&~K==0 and R(S)==2 and all(S>>x&1 or R(S|1<<x)==3 for x in keep)]
    return [tuple(i for i in range(n) if S>>i&1) for S in fl if pc[S]>2]
def i4(fn,seed,count,Ns=(2,3,4)):
    rng=random.Random(seed); done=bad=nt=0
    for n,M1,M2 in pairs(fn):
        Q=sorted(set(M1)&set(M2)); X={b:[1]+[b>>i&1 for i in range(n)] for b in Q}
        for _ in range(count):
            N=rng.choice(Ns); vs=[rng.choice(Q) for _ in range(N)]; w=[sum(X[v][i] for v in vs) for i in range(n+1)]
            # any decomposition into N common bases; look for one whose distinct bases have index 1
            ok=False; seen=0
            def rec(rem,k,st,used):
                nonlocal_=None
                if k==0: return index_of([X[b] for b in sorted(set(used))])==1
                for i in range(st,len(Q)):
                    x=X[Q[i]]
                    if all(a>=b for a,b in zip(rem,x)) and rec([a-b for a,b in zip(rem,x)],k-1,i,used+[Q[i]]): return True
                return False
            ok=rec(w,N,0,[]); done+=1; bad+=not ok; nt+=index_of([X[b] for b in sorted(set(vs))])!=1
    print(f'I4 N={tuple(Ns)} {fn.split("/")[-1]}: integral points {done}, first simplex already non-saturated {nt}, failures {bad}',flush=True)
if __name__=='__main__':
    D=H+'/../peel2/'
    if sys.argv[1]=='sbo':
        for nm in ('u87','u990'):
            for n,A,B in pairs(D+nm+'.txt'):
                L=open(P+'pairs1267.txt').read().split('\n')[int(nm[1:])-1]; print(nm,'is that line of pairs1267:',list(map(int,L.split()))==[n,len(A)]+A+[len(B)]+B,'| M1',sbo(A,n),'| M2',sbo(B,n))
                if nm=='u87': l=lines_of(B,n,(0,7),(1,2,3,4,5,6,8),True); q=7
                else: l=lines_of(A,n,(4,7),(0,1,2,3,5,6,8,9),False); q=8
                print('  lines',l,'sum(|L|-2) =',sum(len(x)-2 for x in l),'> q-3 =',q-3)
        U4=[b for b in U(6,3) if b not in (7,49,42,28)]; print('strict SBO of all 144+24 hard inputs:',end=' '); bad=0; m=0
        for n,A,B in pairs(D+'allfaces_input.txt'):
            for M in (A,B): bad+=not sbo(M,n,1).endswith('failures 0'); m+=1
        print(m,'matroids,',bad,'not strictly SBO')
    else: i4(sys.argv[1] if "/" in sys.argv[1] else D+sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),*([list(map(int,sys.argv[4].split(",")))] if len(sys.argv)>4 else []))
