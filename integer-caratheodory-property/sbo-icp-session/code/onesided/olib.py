"""Splits of base polytopes, stressed hyperplanes, series/parallel replacement. Matroids = lists of base bit masks (code/ngam/mlib.py)."""
import sys, os, subprocess
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ngam'))
from mlib import *
def is_matroid(n,B):
    S=set(B)
    for a in B:
        for b in B:
            d=a&~b
            while d:
                l=d&-d; d^=l; q=b&~a; ok=False
                while q:
                    m=q&-q; q^=m
                    if (a^l|m) in S: ok=True; break
                if not ok: return False
    return True
def levels(B,S):
    lv={}
    for b in B: lv.setdefault(pc(b&S),[set(),set(),0]); q=lv[pc(b&S)]; q[0].add(b&S); q[1].add(b&~S); q[2]+=1
    return lv
def splits(n,B):
    """all (S,k), S up to complement, with bases of level <k and >k and the bases of level k a non-empty product (Lemma 1)"""
    out=[]
    for S in range(1,1<<(n-1)):
        if pc(S)<2 or pc(S)>n-2: continue
        lv=levels(B,S); lo,hi=min(lv),max(lv)
        for k in range(lo+1,hi):
            a,c,m=lv[k]
            if len(a)*len(c)==m: out.append((S,k))
    return out
def halves(B,S,k): return [b for b in B if pc(b&S)<=k],[b for b in B if pc(b&S)>=k]
def stressed_relaxed(n,B):
    """sets H (mask), |H|>=r, such that B restricted to H is uniform of rank r, every (r-1)-subset of H plus every y outside H is a base, and some base is not inside H:
    exactly the sets for which B is the relaxation of the matroid {b not inside H} at the stressed hyperplane H (Theorem 3)"""
    r=pc(B[0]); S=set(B); out=[]; full=(1<<n)-1
    for H in range(1,full):
        h=pc(H)
        if h<r: continue
        if sum(1 for b in B if b&~H==0)!=comb(h,r): continue
        if sum(1 for b in B if pc(b&~H)==1)!=comb(h,r-1)*(n-h): continue
        out.append(H)
    return out
def tighten(B,H): return [b for b in B if b&~H]
def replace(n,B,e,k,t):
    """2-sum with U_{k,t+1} at e: e is replaced by t elements (k=1 parallel class, k=t series class). Labels: old ones without e (order kept), then the t new ones"""
    return twosum(n,B,e,t+1,uniform(k,t+1),t)
def line(n,A,B): return ' '.join(map(str,[n,len(A),*A,len(B),*B]))
def peelp(exe,n,A,B,timeout=600,cap=2000000000):
    f=(1<<n)-1
    if 2*pc(A[0])>n: A=[f^b for b in A]; B=[f^b for b in B]
    try: r=subprocess.run([exe,str(cap),'0','1'],input=line(n,A,B)+'\n',capture_output=True,text=True,timeout=timeout).stdout.strip().split('\n')
    except subprocess.TimeoutExpired: return 'TIMEOUT'
    return r
def rnd_linear(rg,n,r,q):
    """random matroid represented over GF(q), q prime (any matroid of full rank)"""
    import itertools
    while True:
        v=[[rg.randrange(q) if rg.random()<.75 else 0 for _ in range(r)] for _ in range(n)]; out=[]
        for c in itertools.combinations(range(n),r):
            M=[v[i][:] for i in c]; ok=True
            for j in range(r):
                p=next((i for i in range(j,r) if M[i][j]%q),None)
                if p is None: ok=False; break
                M[j],M[p]=M[p],M[j]; iv=pow(M[j][j],-1,q)
                for i in range(j+1,r):
                    f=M[i][j]*iv%q
                    if f: M[i]=[(a-f*b)%q for a,b in zip(M[i],M[j])]
            if ok: out.append(sum(1<<i for i in c))
        if out: return sorted(out)
