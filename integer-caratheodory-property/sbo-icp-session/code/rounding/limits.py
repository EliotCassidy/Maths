"""Exhaustive exact tests over all pairs of binary laminar families, and altered certificates."""
import json
from fractions import Fraction as Q
from itertools import combinations,product
from check import strong,unit_exits,joint
def trees(n):        # splits of all unrooted binary trees, each given by the side without the last element
    T=[[1]]
    for k in range(1,n-1): T=[[t|1<<k if t&s==s and t!=s else t for t in F]+[1<<k,s|1<<k] for F in T for s in F]
    return T
def best(M,x,n,r):   # is there a pair of trees all of whose joint roundings are common bases?
    R=[b for b in range(1<<n) if b.bit_count()==r]; bad=[b for b in R if b not in M[0] or b not in M[1]]; X=lambda S:sum(x[e] for e in range(n) if S>>e&1); kill={}
    for S in range(1,1<<n): y=X(S); kill[S]=sum(1<<i for i,b in enumerate(bad) if abs((b&S).bit_count()-y)>=1)
    P={0}; full=(1<<len(bad))-1; masks=set()
    for F in trees(n):
        m=0
        for S in F: m|=kill[S]
        for e in range(n): m|=kill[1<<e]
        masks.add(m)
    masks=[m for m in masks if not any(m!=q and m&q==m for q in masks)]
    return any(a|b==full for a in masks for b in masks),len(trees(n))
def show(name,n,r,non,x):
    M=[{b for b in range(1<<n) if b.bit_count()==r}-set(N) for N in non]; C=sorted(M[0]&M[1]); u,inside=unit_exits(M,C,x,n,r); ok,t=best(M,x,n,r); assert inside and sum(x)==r
    print(name,"| strongly base orderable",[strong(sorted(B),n) for B in M],"| unit exits",u,"of",len(C),"| jointly roundable",ok,"| trees",t); return M,C
def splits(M,C,n,r):
    rk=[min(max((b&S).bit_count() for b in B) for B in M) for S in range(1<<n)]; sums={tuple((u>>e&1)+(v>>e&1) for e in range(n)) for u in C for v in C}; P=0
    for w in product(range(3),repeat=n):
        if sum(w)==2*r and all(sum(w[e] for e in range(n) if S>>e&1)<=2*rk[S] for S in range(1<<n) if rk[S]<min(r,S.bit_count())) and all(w[e]<=2*rk[1<<e] for e in range(n)): P+=1; assert w in sums
    return P
E4=list(combinations(range(4),2)); mask=lambda T:sum(1<<E4.index(e) for e in T)
tri=[mask(combinations(c,2)) for c in combinations(range(4),3)]; opp=lambda e:tuple(sorted(set(range(4))-set(e)))
B2=[mask(T) for T in combinations(E4,3) if any(opp(e) in T for e in T)]
def main():
    show("M(K4) with opposite pairs",6,3,[tri,B2],[Q(1,2)]*6)
    for A,B,x in json.load(open("limits.json")):     # not strongly base orderable, but every lattice point of 2Q splits
        x=[Q(t,10**6) for t in x]; x[-1]=3-sum(x[:-1]); M,C=show("seven-point pair",7,3,[A,B],x); m=splits(M,C,7,3); print("   all",m,"lattice points of 2Q are sums of two common bases")
    d=[json.loads(l) for l in open("certificates.jsonl")][:20]; no=0
    for c in d:     # drop all but one set from the families
        n,r=c["n"],c["r"]; x=[Q(t) for t in c["x"]]; M=[{b for b in range(1<<n) if b.bit_count()==r}-set(N) for N in c["non"]]; no+=not joint(M,[c["L"][0][:1],[]],x,n,r)[0]
    print("shortened certificates rejected",no,"of",len(d)); assert no==len(d)
if __name__=="__main__": main()
