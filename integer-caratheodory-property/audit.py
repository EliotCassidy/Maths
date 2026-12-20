"""Exact branching decompositions with an integer left inverse. Python 3.10+."""
from itertools import product
from collections import Counter
from functools import lru_cache
from random import Random

def add(a,b):
    return tuple(x+y for x,y in zip(a,b,strict=True))

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

@lru_cache(None)
def cuts(n, arcs):
    return [(s,tuple(j for j,(u,v) in enumerate(arcs)
                     if (s>>v)&1 and not (s>>u)&1))
            for s in sorted(range(1,1<<n),key=int.bit_count)]

def check(n,arcs,roots,q,w,output):
    # Independent verifier: connectivity, indegrees, aggregate and L A = I.
    cols=[]
    for i,edges,count,row in output:
        assert 0<=i<len(q) and count>0 and isinstance(count,int)
        assert all(isinstance(a,int) for a in row)
        assert len(edges)==len(set(edges)) and all(0<=j<len(arcs) for j in edges)
        seen={v for v in range(n) if roots[i]>>v&1}
        assert sorted(arcs[j][1] for j in edges)==sorted(set(range(n))-seen)
        for _ in range(n):
            seen.update(v for j in edges for u,v in [arcs[j]] if u in seen)
        assert len(seen)==n
        cols.append(tuple(int(t==i) for t in range(len(q)))+
                    tuple(int(j in edges) for j in range(len(arcs))))
    assert tuple(dot(coord,[e[2] for e in output]) for coord in zip(*cols)) == q+w
    for t,(_,_,count,row) in enumerate(output):
        assert dot(row,q+w)==count
        assert all(dot(row,c)==(j==t) for j,c in enumerate(cols))

def solve(n,arcs,roots,q,w,stats,trace=None):
    """Roots are nonempty bit masks. Arcs are indexed, including parallel arcs."""
    assert all(0<s<1<<n for s in roots) and all(t>0 for t in q)
    m=len(arcs)
    d=len(q)+m
    units=[tuple(int(i==j) for j in range(d)) for i in range(d)]
    # Active records hold root set, mass, its linear form, origin and prefix.
    active=[(s,t,units[i],i,()) for i,(s,t) in enumerate(zip(roots,q,strict=True))]
    weights=list(w)
    forms=units[len(q):]
    full=(1<<n)-1
    while True:
        slack={s:sum(weights[j] for j in entering)-sum(t for r,t,*_ in active if not r&s)
               for s,entering in cuts(n,arcs)}
        assert min(slack.values())>=0 and all(slack[1<<v]==0 for v in range(n))
        h=next((i for i,a in enumerate(active) if a[0]!=full),None)
        if h is None:
            break
        r,t,b,origin,path=active[h]
        S=next(s for s in slack if slack[s]==0 and s&r and s&~r)
        j=next(j for j,(u,v) in enumerate(arcs) if weights[j]>0 and
               (S&r)>>u&1 and (S&~r)>>v&1)
        u,v=arcs[j]
        p,kind,X=min([(t,'group',0),(weights[j],'arc',0)]+
                     [(slack[s],'cut',s) for s in slack
                      if s&r and s>>v&1 and not s>>u&1],key=lambda x:x[0])
        assert p>0
        stats[kind]+=1
        if trace is not None:
            trace.append(dict(prefix=path,arc=j,amount=p,reason=kind,cut_mask=X))
        if kind=='group':
            f=b
        elif kind=='arc':
            f=forms[j]
        else:
            f=(0,)*d
            for a,(x,y) in enumerate(arcs):
                if X>>y&1 and not X>>x&1:
                    f=add(f,forms[a])
            for z,_,g,*_ in active:
                if not X&z:
                    f=sub(f,g)
        assert dot(f,q+w)==p
        weights[j]-=p
        forms[j]=sub(forms[j],f)
        active[h:h+1]=[(r|1<<v,p,f,origin,path+(j,))]+(
                       [(r,t-p,sub(b,f),origin,path)] if p<t else [])
    result=[(i,path,t,f) for _,t,f,i,path in active]
    check(n,arcs,roots,q,w,result)
    return result

def tiny():
    # Build the set of possible sums by adding one tree at a time.
    n=4
    arcs=tuple((u,v) for v in range(1,n) for u in range(n) if u!=v)
    trees=[]
    for parents in product(*[[u for u in range(n) if u!=v] for v in range(1,n)]):
        reached={0}
        for _ in range(n):
            reached|={v for v,u in enumerate(parents,1) if u in reached}
        if len(reached)==n:
            trees.append(tuple(int(parents[v-1]==u) for u,v in arcs))
    sums={(0,)*len(arcs)}
    stats=Counter()
    for k in range(1,7):
        sums={add(w,t) for w in sums for t in trees}
        for w in sorted(sums):
            solve(n,arcs,(1,),(k,),w,stats)
        print(f'n=4 k={k}: {len(sums)} sums')
    print('tiny steps',dict(stats))

def stress():
    rng=Random(1701)
    stats=Counter()
    for case in range(500):
        n=rng.randrange(2,9)
        arcs=tuple((u,v) for u in range(n) for v in range(n) if u!=v)*2
        roots=tuple(rng.randrange(1,1<<n) for _ in range(rng.randrange(1,6)))
        w=[0]*len(arcs)
        q=[0]*len(roots)
        for i,r in enumerate(roots):
            for _ in range(rng.randrange(1,6)):
                count=rng.randrange(1,10**18)
                q[i]+=count
                order=[v for v in range(n) if r>>v&1]
                todo=sorted(set(range(n))-set(order))
                rng.shuffle(todo)
                for v in todo:
                    u=rng.choice(order)
                    w[arcs.index((u,v))+rng.randrange(2)*(len(arcs)//2)]+=count
                    order.append(v)
        solve(n,arcs,roots,tuple(q),tuple(w),stats)
    print('500 labelled forest cases with parallel arcs',dict(stats))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    tiny()
    stress()
