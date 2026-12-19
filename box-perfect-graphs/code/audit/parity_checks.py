"""Small independent check of 9.9/10.2. All clique subsets for avoidance.
Use maximal rows for traces except when requesting all rows."""
from graph_checks import *
def brute(g,allrows=False):
    n=len(g);V=(1<<n)-1
    ss=[0]+[sum(1<<j for j in c) for c in nx.enumerate_all_cliques(nx.complement(g))]
    QQ=[sum(1<<j for j in c) for c in nx.enumerate_all_cliques(g)]
    R=QQ if allrows else [sum(1<<j for j in c) for c in nx.find_cliques(g)]
    out=[]
    for r in range(3,n-2):
        for marks in it.combinations(range(n),r):
            C=sum(1<<j for j in marks)
            pool=[x for x in R if x&C and (x&C).bit_count()%2==0]
            Q=[x for x in QQ if (x&C).bit_count()%2]
            for k in range(3,r+1):
                for K in it.combinations(pool,k):
                    if sum((x&C).bit_count() for x in K)%4!=2:continue
                    trace={0}
                    for x in K[:-1]:
                        trace.update([p^(x&C) for p in trace])
                    if len(trace)!=1<<(k-1):continue
                    parity=used=0
                    for x in K:parity^=x&C;used|=x&C
                    if parity or used!=C:continue
                    T=[s for s in ss if all(s&x for x in K)]
                    D=0
                    for q in Q:
                        I=V;hit=False
                        for s in T:
                            if not s&q:I&=s;hit=True
                        if not hit:break
                        D|=I
                    else:
                        out.append((C,K,D))
                        assert D&C==C
                        hit=True
                    # hit iff every odd test was passed
                    sym={0}
                    for s in T:sym.update([x^(s|1<<n) for x in sym])
                    assert (C in sym)==hit
    return out
def compare(g,allrows=False):
    _,bad=faceaudit(g)
    L=brute(g,allrows)
    assert bool(bad)==bool(L)
    if bad:
        A=B=(1<<len(g))-1
        for use,_,__ in bad:A&=sum(1<<j for j in use)
        for _,__,D in L:B&=D
        assert A==B
    return L
if __name__=='__main__':
    cnt=Counter()
    for g in nx.graph_atlas_g():
        if len(g) and perfect(g):
            L=compare(g,True)
            cnt['graphs']+=1
            if L:cnt['nonbox']+=1
            cnt['admissible']+=len(L)
    print('Atlas',cnt,flush=True)
    for name,g in [('J',mk('0149 0169 0345 0459 129 237 348')),('unequal',mk('145 036 146 257 0457 0467'))]:
        L=compare(g,name=='unequal')
        print(name,len(L),Counter((len(K),C.bit_count(),D.bit_count()) for C,K,D in L),flush=True)
    count=0
    for p,q,r,s in it.product(range(2),repeat=4):
        g=mk('015 126 237 34 40')
        for v,e in zip((p,q,r,s),('02','07','13','35')):
            if v:g.add_edge(*map(int,e))
        if perfect(g):
            L=compare(g)
            assert any(C==31 and D==255 for C,K,D in L)
            count+=1
    print('Perfect free pair examples',count)
