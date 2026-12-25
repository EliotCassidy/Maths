# Independent exact (Fractions) random test of the caps2 sum inequalities.
# A''': x!=x', |x^x'|>=4, w&u empty, w!=x', u!=x  =>  s_x+s_x' >= (|w-x|-1)m_w + (|u-x'|-1)m_u   (non-exceptional)
# B''': w = x0-f+g, u&w empty, x!=x0, |x^x0|>=4    =>  s_x+s_x0 >= (|w-x|-1)m_w + (|u-x|-1)m_u
import sys, random, itertools
from fractions import Fraction as Fr
spec=[tuple(map(int,b.split(':'))) for b in sys.argv[1].split(',')]; rng=random.Random(int(sys.argv[2])); N=int(sys.argv[3])
blocks=[];o=0
for s,c in spec: blocks.append(list(range(o,o+s))); o+=s
n=o
def rb(): return frozenset(itertools.chain(*[rng.sample(B,c) for B,(s,c) in zip(blocks,spec)]))
def rp():
    k=rng.randint(1,6); bs=[rb() for _ in range(k)]; ws=[Fr(rng.randint(1,9)) for _ in bs]; T=sum(ws)
    p=[sum(w for b,w in zip(bs,ws) if e in b)/T for e in range(n)]
    if rng.random()<0.5:  # push toward extremes sometimes
        b=rb(); lam=Fr(rng.randint(1,19),20); p=[lam*(1 if e in b else 0)+(1-lam)*q for e,q in enumerate(p)]
    return p
s=lambda x,p: sum(p[e] for e in range(n) if e not in x)-1
def m(v,p): return min([p[e] for e in v]+[1-p[e] for e in range(n) if e not in v])
def exceptional(x,xp,w,u):
    A=x&xp; return len(A)==1 and (x-xp)<=u and (xp-x)<=w and not (A&(w|u))
st={'A':0,'Aexc':0,'Afail':0,'B':0,'Bfail':0}
while st['A']+st['B']<N:
    p=rp(); x=rb(); xp=rb(); w=rb(); u=rb()
    if len(x^xp)>=4 and not (w&u) and w!=xp and u!=x:
        lhs=s(x,p)+s(xp,p); rhs=(len(w-x)-1)*m(w,p)+(len(u-xp)-1)*m(u,p)
        if exceptional(x,xp,w,u): st['Aexc']+=1; st['Aexcfail']=st.get('Aexcfail',0)+(lhs<rhs)
        else:
            st['A']+=1; st['Afail']+=lhs<rhs
    x0=rb(); B=rng.choice([i for i,(s_,c) in enumerate(spec) if c<s_]); f=rng.choice([e for e in x0 if e in blocks[B]]); g=rng.choice([e for e in blocks[B] if e not in x0])
    w=x0-{f}|{g}; x=rb(); u=rb()
    if len(x^x0)>=4 and not (u&w):
        st['B']+=1; st['Bfail']+= s(x,p)+s(x0,p) < (len(w-x)-1)*m(w,p)+(len(u-x)-1)*m(u,p)
print(sys.argv[1],st)
