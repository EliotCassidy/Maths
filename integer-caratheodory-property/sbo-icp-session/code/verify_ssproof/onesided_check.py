# independent tests of Theorems 2, 3, 5 of onesided_REPORT; helper functions are those of ngam_check.py (own code, no LP, no agent modules)
import sys,random,itertools as I
from fractions import Fraction as F
src=open('ngam_check.py').read().split('st=dict(')[0]; exec(src)
seed=int(sys.argv[2]) if len(sys.argv)>2 else 1; R.seed(seed)
def rp(Q,E,kmax=6):
    vs=R.sample(Q,min(len(Q),R.randint(2,kmax))); w=[R.randint(1,4) for _ in vs]; s=sum(w)
    return {e:F(sum(x for x,v in zip(w,vs) if e in v),s) for e in E}
def part(blocks): return {frozenset(c) for c in I.product(*blocks)}
def find(Q,p,E): # randomised order, exact test of every simplex; exhaustive if it returns None
    Q=[b for b in Q if all(p[e]>0 for e in b) and all(e in b for e in E if p[e]==1)]; R.shuffle(Q)
    for k in range(1,len(E)+1):
        for vs in I.combinations(Q,k):
            l=bary(vs,p,E)
            if l and min(l)>0 and index(vs,E)==1: return vs,l
    return None
def t2(N):
    c=0
    while c<N:
        n=6; r=R.choice([2,3]); M=lin(n,r,R.choice([2,3,5])); S=set(R.sample(range(n),R.randint(1,4)))
        A=[b for b in M if len(b&S)<=1]
        if len(A)<3: continue
        p=rp(A,range(n)); assert find(A,p,list(range(n))),(M,S,p); c+=1
    print('Theorem 2:',c,'points covered')
def t3(N):  # relaxation: level r-1 on H product; Lambda x any M2 covered
    c=0
    while c<N:
        n=6; r=3; M=lin(n,r,R.choice([2,3])); H=None
        for h in range(3,6):
            for T in I.combinations(range(n),h):
                T=set(T)
                if not any(b<=T for b in M) and all((frozenset(q)|{y}) in M for q in I.combinations(T,2) for y in set(range(n))-T): H=T
        if not H: continue
        Mp=set(M)|{frozenset(q) for q in I.combinations(H,3)}; assert ismat(Mp)
        L={frozenset(q) for q in I.combinations(range(n),3) if len(set(q)-H)<=1}; assert L<=Mp and L|set(M)==Mp and ismat(L)
        M2=lin(n,3,R.choice([2,3,5])); Q=[b for b in Mp if b in M2]
        if len(Q)<3: continue
        p=rp(Q,range(n)); inM=all(sum(p[e] for e in T)<=max(len(b&set(T)) for b in M) for k in range(1,n) for T in I.combinations(range(n),k))
        inL=sum(p[e] for e in set(range(n))-H)<=1
        assert inM or inL
        if inL: assert find([b for b in L if b in M2],p,list(range(n))); c+=1
    print('Theorem 3:',c,'points in the new cell covered; every point lay in one of the two cells')
def two(B1,e1,B2,e2): # 2-sum, disjoint labels
    return {(a-{e1})|(b-{e2}) for a in B1 for b in B2 if (e1 in a)!=(e2 in b)}
def t5(N):
    st={0:0,1:0,2:0,3:0}; bad=0; swaps=0
    while sum(st.values())<N:
        n1,n2=R.choice([(3,3),(4,3),(3,4),(4,4)]); E1=set(range(n1)); E2=set(range(n1,n1+n2)); E=list(range(n1+n2)); q=R.choice([2,3,5])
        if R.random()<.5:
            M1=tsum(lin(n1,R.randint(1,min(3,n1)),q),lin(n2,R.randint(1,2),q),n1,R.randint(2,4))
        else:
            a=lin(n1+1,R.randint(1,3),q); b=lin(n2+1,R.randint(1,3),q)
            M1=two({frozenset('e' if x==n1 else x for x in s) for s in a},'e',{frozenset('g' if x==n2 else x+n1 for x in s) for s in b},'g')
        if not M1: continue
        assert ismat(M1); r=len(next(iter(M1)))
        lab=[R.randrange(r) for _ in E]; bl=[{e for e in E if lab[e]==i} for i in range(r)]
        if any(not b for b in bl): continue
        M2=part(bl); Q=[b for b in M1 if b in M2]
        if len(Q)<3: continue
        p=rp(Q,E,5)
        def run(A1,A2):
            l=[sum(p[e] for e in b&A1) for b in bl]; T=[c for c in range(r) if l[c].denominator>1]; s=sum(l[c] for c in T); j=sum(p[e] for e in A1)-s; assert j.denominator==1
            if s>1: return None
            lv=lambda b:len(b&A1)
            FF=frozenset(('f',c) for c in T)
            S={x:{b&A1 for b in M1 if lv(b)==x} for x in (j,j+1)}; X={x:{b&A2 for b in M1 if lv(b)==x} for x in (j,j+1)}
            N1={a|FF for a in S[j]}|{a|(FF-{f}) for a in S[j+1] for f in FF}; P1={a for a in X[j]}|{a|{f} for a in X[j+1] for f in FF}
            assert all(ismat(set(m)) for m in (N1,P1) if m)
            def mk(A,ones): # block restricted to A; f_c added for fractional c, integral crossing blocks sliced
                bb=[]
                for c in range(r):
                    m=sum(p[e] for e in bl[c]&A)
                    if c in T: bb.append(set(bl[c]&A)|{('f',c)})
                    elif m==1: bb.append(bl[c]&A)
                return part(bb)
            N2,P2=mk(A1,0),mk(A2,0)
            p1={e:p[e] for e in A1}; p2={e:p[e] for e in A2}
            for f in FF: p1[f]=1-l[f[1]]; p2[f]=l[f[1]]
            u=find([b for b in N1 if b in N2],p1,sorted(A1)+sorted(FF)); v=find([b for b in P1 if b in P2],p2,sorted(A2)+sorted(FF))
            if not u or not v: return 'piece'
            res=[]; key1=lambda b:FF-b; key2=lambda b:FF&b
            for sg in [frozenset()]+[frozenset([f]) for f in FF]:
                U=[[a,w] for a,w in zip(*u) if key1(a)==sg]; V=[[a,w] for a,w in zip(*v) if key2(a)==sg]
                assert sum(w for _,w in U)==sum(w for _,w in V)
                while U:
                    z=min(U[0][1],V[0][1]); res.append(((U[0][0]&A1)|(V[0][0]&A2),z)); U[0][1]-=z; V[0][1]-=z
                    if not U[0][1]: U.pop(0)
                    if not V[0][1]: V.pop(0)
            zs=[z for z,_ in res]; assert all(z in M1 and z in M2 for z in zs) and sum(w for _,w in res)==1 and all(sum(w for z,w in res if e in z)==p[e] for e in E)
            assert bary(zs,p,E) is not None and index(zs,E)==1; return len(T)
        t=run(E1,E2)
        if t is None: t=run(E2,E1); swaps+=1
        if t is None: continue  # middle slab
        if t=='piece': bad+=1; continue
        st[min(t,3)]+=1
    print('Theorem 5: glued points by number of fractional crossing blocks',st,'| piece not covered',bad,'| sides exchanged',swaps)
{'2':lambda:t2(150),'3':lambda:t3(60),'5':lambda:t5(150)}[sys.argv[1]]()
