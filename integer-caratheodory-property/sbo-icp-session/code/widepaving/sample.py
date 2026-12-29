#!/usr/bin/env python3
"""SAMPLING in exact integers for Theorem 48. Two paving nodes with the size condition (S), on the same or on opposite sides, the rest partition matroids.
Targets are sums of few common bases, chosen to make rows critical. For each target:
 - the vertices of the smallest face are searched for a good base (definition of the report);
 - when a node has a critical row, no other row of it may block any vertex.
"""
import sys, random, time
from itertools import combinations
seed,count=int(sys.argv[1]),int(sys.argv[2]); mode=sys.argv[3] if len(sys.argv)>3 else ''
R=random.Random(seed)
def paving(ground,r):
    """Hyperplanes with at least r points, pairwise meeting in at most r-2. If n > 2r-2, two of them have at most n-2 points in total."""
    n=len(ground); H=[]; cap=R.choice([1,2,4,8,16])
    for t in range(300):
        z=R.randint(r,max(r,n-2)) if t<60 or R.random()<.1 else r
        c=frozenset(R.sample(ground,z))
        if all(len(c&h)<=r-2 and (n<=2*r-2 or len(c)+len(h)<=n-2) for h in H): H.append(c)
        if len(H)>=cap: break
    return H
def blocks(e,base):
    e=list(e); R.shuffle(e); out=[]
    while e:
        k=R.randint(2,6); b=frozenset(e[:k]); e=e[k:]; out.append((b,len(b&base)))
    return out
def fits(m,bl): return all(len(m&b)==c for b,c in bl)
K4=[frozenset(t) for t in ((0,1,2),(0,4,5),(3,1,5),(3,4,2))]
stats=dict(targets=0,critical_both=0,only_g0=0,bad=0,other_blocker=0,s_max=0)
SH=[(3,9),(3,10),(4,11),(5,8),(6,9),(6,10)]
stats['large_critical']=0
T0=time.time(); LIMIT=40   # seconds; the counts reached are printed
while stats['targets']<count and time.time()-T0<LIMIT:
    if mode=='k4':
        nodes=[(frozenset(range(6)),3,K4)]
        T=[frozenset(c) for c in combinations(range(6),3) if frozenset(c) not in K4 and all(len({i,i+3}&set(c))==1 for i in range(3))]
        V=[(b,) for b in T]; E=range(6)
    else:
        (ra,na),(rb,nb)=R.choice(SH),R.choice([(3,8),(3,9),(5,8),(5,7)]); opp=R.random()<.5; ov=R.randint(0,min(na,nb)) if opp else 0
        EA=frozenset(range(na)); EB=frozenset(range(na-ov,na-ov+nb)); E=range(na+nb-ov)
        HA,HB=paving(sorted(EA),ra),paving(sorted(EB),rb); nodes=[(EA,ra,HA),(EB,rb,HB)]
        if not any(len(h)>r for _,r,H in nodes for h in H): continue
        As=[frozenset(c) for c in combinations(sorted(EA),ra) if not any(h>=set(c) for h in HA)]; Bs=[frozenset(c) for c in combinations(sorted(EB),rb) if not any(h>=set(c) for h in HB)]
        if not As or not Bs: continue
        a0=R.choice(As); O=EA&EB; cand=[b for b in Bs if b&O==a0&O]
        if not cand: continue
        base=a0|R.choice(cand)
        if opp: P=blocks(EA-EB,base); Q=blocks(EB-EA,base); As=[a for a in As if fits(a,P)]; Bs=[b for b in Bs if fits(b,Q)]
        else: P=blocks(E,base)
        if len(As)*len(Bs)>20000: continue
        by={}
        for b in Bs: by.setdefault(b&O,[]).append(b)
        V=[]
        for a in As:
            for b in by.get(a&O,()):
                if opp or fits(a|b,P): V.append((a,b))
        if len(V)<3 or len(V)>2500: continue
    pts=[frozenset().union(*v) for v in V]
    def f(k,i,h): return nodes[k][1]-1-len(V[i][k]&h)
    for _ in range(12):
        # many vertices on a facet of each node, a few of height at least two, so that both rows become critical
        idx=[]
        if mode!='k4':
            h=[R.choice(H) for _,_,H in nodes]; fs=[(i,f(0,i,h[0]),f(1,i,h[1])) for i in range(len(V))]
            flat=[i for i,p,q in fs if p==q==0]; hot=[i for i,p,q in fs if p>=2 or q>=2]
            if len(flat)<3 or not hot: continue
            for i in R.sample(flat,min(len(flat),R.randint(3,40))): idx.append((i,R.randint(1,2)))
            idx+=[(R.choice(hot),R.randint(1,3)) for _ in range(R.randint(1,4))]
        if mode=='k4': idx=[(i,1) for i in range(len(V))]
        N=sum(c for _,c in idx); x={e:sum(c for i,c in idx if e in pts[i]) for e in E}   # x scaled by N
        if any(not 0<x[e]<N for EE,_,_ in nodes for e in EE): continue
        sl=[[(h,N*(r-1)-sum(x[e] for e in h)) for h in H] for _,r,H in nodes]
        if any(d<=0 for S in sl for _,d in S): continue
        s=min(min(x[e],N-x[e]) for e in E if 0<x[e]<N)
        fixed={e:x[e]>0 for e in E if x[e] in (0,N)}
        F=[i for i in range(len(V)) if all((e in pts[i])==t for e,t in fixed.items())]
        g=next(e for e in E if min(x[e],N-x[e])==s); up=x[g]==s
        if mode!='k4' and not all(any(d<(min(r,len(EE)-len(h))-1)*s for h,d in S) for (EE,r,_),S in zip(nodes,sl)): stats['skipped']=stats.get('skipped',0)+1; continue
        stats['targets']+=1; stats['s_max']=max(stats['s_max'],s/N)
        crit=[]
        for (EE,r,H),S in zip(nodes,sl):
            crit.append([h for h,d in S if d<(min(r,len(EE)-len(h))-1)*s]); stats['large_critical']+=any(len(h)>r for h in crit[-1])
        if mode!='k4' and any(len(c)>1 for c in crit): print('TWO CRITICAL ROWS'); sys.exit(1)
        good1=good0=False
        for i in F:
            lim=min([x[e] if e in V[i][k] else N-x[e] for k,(EE,_,_) in enumerate(nodes) for e in EE]+([s] if (g in pts[i])==up else [N-s]))
            blocked=False
            for k,S in enumerate(sl):
                for h,d in S:
                    q=f(k,i,h)
                    if q>=2 and d<q*lim:
                        blocked=True
                        if crit[k] and h not in crit[k]: stats['other_blocker']+=1
            if not blocked:
                if (g in pts[i])==up: good1=True
                else: good0=True
        if len(nodes)==2 and all(crit): stats['critical_both']+=1
        if not good1 and good0: stats['only_g0']+=1
        if not good1 and not good0: stats['bad']+=1
        if stats['targets']>=count: break
print(seed,mode or 'pairs',stats)
