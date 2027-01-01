"""Supplementary exact checks for threefree_REPORT.md. Assertions required."""
from itertools import product, permutations
from math import gcd
from pathlib import Path
import sys

assert __debug__
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'seven'))
from check import controls, bits, rank


class Linear(tuple):
    """Four unknowns, then a constant. Each inequality has the form L >= 0."""
    def __add__(self, other):
        if isinstance(other, int):
            return Linear((*self[:-1], self[-1]+other))
        assert len(other) == len(self)
        return Linear(a+b for a,b in zip(self,other))

    __radd__ = __add__

    def __mul__(self, n):
        assert isinstance(n,int)
        return Linear(n*a for a in self)

    __rmul__ = __mul__

    def __neg__(self):
        return self*(-1)

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return -self+other


X,Y,T,H = [Linear(int(i==j) for j in range(5)) for i in range(4)]
count = 0


def impossible(rows):
    """Contradiction by positive combinations and integer rounding only."""
    global count
    count += 1
    for _ in range(5):
        best = {}
        for r in rows:
            g = gcd(*r[:-1])
            if not g:
                if r[-1]<0:
                    return
                continue
            # Divide variable coefficients by their gcd and floor the constant.
            key = tuple(a//g for a in r[:-1])
            val = r[-1]//g
            best[key] = min(best.get(key,val),val)
        rows = [Linear((*k,v)) for k,v in best.items()]
        assert rows, 'No contradiction derived'
        i = min(range(4),key=lambda j: (
            not any(r[j] for r in rows),
            sum(r[j]>0 for r in rows)*sum(r[j]<0 for r in rows)))
        pos = [r for r in rows if r[i]>0]
        neg = [r for r in rows if r[i]<0]
        rows = [r for r in rows if not r[i]] + [
            a*(-b[i])+b*a[i] for a in pos for b in neg]
    raise AssertionError('No contradiction derived')


def implies(rows,*claims):
    for expr in claims:
        impossible([*rows,-expr-1])


def dot(c,d):
    return sum(a*b for a,b in zip(c,d))


spread = [X,Y]+[1+i-j for i,j in permutations((X,Y,T),2)]


def charges():
    start = count
    cases = [
        ((1,1,-1),3,{(0,0,1)}),
        ((0,2,-1),2,{(0,0,1),(1,0,1)}),
        ((1,-1,1),2,{(0,1,0),(0,0,-1)}),
        ((1,2,-2),2,{(0,0,1),(1,0,1),(1,1,2)})]
    for d,n,expected in cases:
        c = (X,Y,T)
        test = spread + ([T] if n==3 else [])
        loss = dot(c,d)
        # Bound every negative charge, then enumerate the entire remaining box.
        implies(test+[-loss-1],2-X,2-Y,2-T,T+1,loss+2)
        actual = {v for v in product(range(-1,3),repeat=3)
                  if min(v[:n])>=0 and max(v)-min(v)<=1 and dot(v,d)<0}
        assert actual==expected
        if d==(1,2,-2):
            continue
        for a in c[:n]:
            hyp = test+[j-a for j in c[:n]]
            implies(hyp,loss+1,a+2-loss)
            # H is the integral slack at A. Require a nonzero charge.
            implies(hyp+[3*H+loss-4,3*H+loss-3*a],H-1,H+loss)

    # The second rounding in §5 cannot violate a slack with H >= 1.
    implies(spread+[H-1],H+X+Y-T,H+T-X)
    # §2. Failure to subtract t, and feasibility after the two changes.
    implies(spread+[T,H,T-H-1,H+X-2*T,H+Y-2*T],
            T-1,X-T-1,Y-T-1,H-T+1,2*T-X-H)
    # §4. Witness against A-x, with F feasible.
    implies(spread+[H-1,X-H-1,H+Y-T-X],Y-T-1,Y-X,X-1,X-H-1,
            X+T-H-Y)
    # §5. Joint subtraction would imply A-y. Then check the witness for B-2x.
    implies(spread+[H,H+T-X-2*Y],H-Y)
    implies(spread+[X+Y-H-T-1,H-X,H+T-2*X,H+X+T-2*Y],
            Y-X-1,Y-T-1,X-H,X-2,H+T-Y,X-H-T+Y-1,H-T,T-H)
    # The deductions from a partition with even slack at least -1.
    implies([2*H+1],H)
    print('Charge and rounding contradictions',count-start)


def groups():
    start = count
    # (X,Y,T) is the group with nonnegative degree, the other is its complement.
    for lam in (1,2):
        x,y,t = lam-2-X,1-Y,-lam-T
        alternatives = [(-X,-X-T),(-Y,-Y-T),(-Y,-X-Y),(t,x+t,x+y+2*t)]
        for tests in product(*alternatives):
            rows = [X+Y+T,*tests]
            # Equations (7), with m=t, in both directions.
            errors = (X-t-lam,Y,T+t+lam,x+t+2,y-1)
            implies(rows,t,*errors,*(-z for z in errors))
        # Fixed-degree interpolation, with no bound on m.
        m,zero = H,0*H
        one = zero+1
        e1,e2 = (m+lam,zero,-m-lam),(-m-2,one,m)
        delta = (m,zero,-m)
        # Compare the first displacement with e1, the second with e2+x.
        for endpoint,change,signs in [
                (e1,delta,(1,1,-1)),
                ((e2[0]+1,one,m),tuple(-z for z in delta),(-1,1,1))]:
            assert sum(endpoint)==sum(change)==zero
            for v,w,sign in zip(endpoint,change,signs):
                implies([m],sign*w,sign*(v-w))
        assert tuple(u+v for u,v in zip(e2,delta))==(zero-2,one,zero)
    print('Group and interpolation contradictions',count-start)


def identities():
    # Compare coefficients on four formal variables, under every permutation.
    for A,x,y,t in permutations((X,Y,T,H)):
        b=3*A+x+y-t
        assert b==2*A+(A+x-2*t)+y+t
        assert b==3*(A-t)+x+y+2*t
        b=3*A+2*y-t
        B=b-2*A
        assert 2*(A+y-t)==A+(B-x)+x-t
        assert b==2*A+(A+y-t-x)+x+y
        b=3*A+x-y+t
        B=b-2*A
        E,R,U=A+x-y,A+t-x,A+t-y
        assert 2*E==A+(B-y)+x-t and E-x==A-y
        assert b==2*E+y+R and R-x==A+t-2*x
        assert B-2*x-y==A+t-x-2*y
        assert 2*(B-2*x)==B-x-y+R-x
        assert 2*U==A+(B-y)+t-x and b==2*U+(A-t)+x+y
        assert (A-t)-U==y-2*t
        F=A-2*x+y
        L=A-x+y
        assert 2*L==A+F+y and 2*A+F+x+y==A+2*L+x and L-y==A-x
    print('Partition identities on 24 permutations of four formal coordinates')


def examples():
    # H,J have h elements each. The last three coordinates are x,y,t.
    for h,k,w,support in [
        (7,16,(6,5,5),[16511,32895,4477,100383,8571,90215,17771,
                       17660,4287,1631,100470,67709,41575,53434,66143]),
        (5,13,(4,5,4),[1055,2079,2251,573,6294,3378,5135,4637,2611,350,4381,207]),
        (10,13,(4,4,5),[])]:
        n=2*h+3
        H=(1<<h)-1
        J=H<<h
        x,y,t=(1<<(2*h+i) for i in range(3))
        if support:
            caps=[(H|t,h),(J|t,2)]
            rows=[support[0]]+support
            zeros=[H|x,H|y]
        else:
            caps=[(0,0),(J,3)]
            zeros=[H|x,H|y,H|t]
            rows=zeros.copy()
            for i,z in enumerate([x]*3+[y]*3+[t]*4):
                u=sum(1<<((i+j)%h) for j in range(3))
                rows.append((H^u)|(u<<h)|z)
        def base(v):
            return 0<=v<1<<n and v.bit_count()==h+1 and all(
                (v&m).bit_count()<=r for m,r in caps)
        assert [H|z for z in (x,y,t) if base(H|z)]==zeros
        assert len(rows)==k and all(map(base,rows))
        demand=(k-3,)*h+(3,)*h+w
        assert tuple(map(sum,zip(*(bits(v,n) for v in rows))))==demand
        assert all(min(i,k-i)>3 for i in w)
        assert sum(v in zeros for v in rows)==3 and set(zeros)<=set(rows)
        mask,cap=caps[1]
        slack=k*cap-sum(i*j for i,j in zip(demand,bits(mask,n)))
        cost=min(cap-(v&mask).bit_count() for v in zeros)
        assert 3*cost<=slack<4*cost
        r=rank([(1,)+bits(v,n) for v in set(rows)])
        assert r==len(set(rows))
        print('n',n,'degree',k,'residues',tuple(i%3 for i in w),
              'types',len(zeros),'max copies 3','homogeneous rank',r)


if __name__=='__main__':
    controls()
    charges()
    groups()
    identities()
    examples()
