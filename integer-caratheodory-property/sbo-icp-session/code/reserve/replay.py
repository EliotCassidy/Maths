"""Integer-arithmetic audits of the reserve argument. Run without -O."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import sys

assert __debug__
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'seven'))
from check import bits, controls, rank, sbo


def boxes():
    # Slice coordinates are translated to have lower bounds zero.
    totals = Counter()
    for u in product(range(1,9), repeat=3):
        classes = {}
        for point in product(*(range(v+1) for v in u)):
            classes.setdefault(sum(point), set()).add(tuple(x % 2 for x in point))
        for s in range(1, sum(u)):
            n = len(classes[s])
            assert n == (3 if min(s,sum(u)-s)==1 else 4)
            totals[n] += 1
    print('Box slices by number of realized parities', sorted(totals.items()))


@lru_cache(None)
def lower(ds, a, d):
    # The intercept for each slope is minimized over the 8 corners.
    # +/- 4 includes every breakpoint with a nonzero degree increment.
    assert max(map(abs,a)) <= 4
    return max(s*d+sum(min(0,t-s*h) for h,t in zip(ds,a)) for s in range(-4,5))


def zonotopes():
    counts = Counter()
    miss = Counter()
    for ds in combinations_with_replacement(range(3),3):
        if not sum(ds):
            continue
        for R in (0,1):
            for x,y in product(product(range(-1,2),repeat=3), repeat=2):
                if rank([ds,x,y])<3:
                    continue
                z = tuple(R*d-v-w for d,v,w in zip(ds,x,y))
                seen = set()
                for d in range(sum(ds)+1):
                    bounds = [(lower(ds,a,d), -lower(ds,tuple(-v for v in a),d))
                              for a in (x,y,z)]
                    for v in range(bounds[0][0],bounds[0][1]+1):
                        for w in range(bounds[1][0],bounds[1][1]+1):
                            if bounds[2][0] <= R*d-v-w <= bounds[2][1]:
                                seen.add((d%2,v%2,w%2))
                counts[len(seen)] += 1
                for c in set(product(range(2), repeat=3))-seen:
                    assert ds == (0,1,1) and c[0]==0
                    miss[ds,c[0]] += 1
    assert miss
    print('Parallelepipeds by number of realized parities', sorted(counts.items()))
    print('Missing classes by increments and degree parity', sorted(miss.items()))


def allocations():
    # Enumerate vertices after eliminating the second box. All coordinates
    # live in [0,6]. Both boxes have bounds divisible by three.
    cases = 0
    for target in product(range(13),repeat=3):
        for total in range(0,19,3):
            if (sum(target)-total)%3:
                continue
            bounds = [(max(0,t-6),min(6,t)) for t in target]
            for i in range(3):
                j,l = (i+1)%3,(i+2)%3
                for a,b in product(bounds[j],bounds[l]):
                    p = [0]*3
                    p[j],p[l],p[i] = a,b,total-a-b
                    if not bounds[i][0] <= p[i] <= bounds[i][1]:
                        continue
                    q = [t-v for t,v in zip(target,p)]
                    if not any(t%3 for t in p) or not any(t%3 for t in q):
                        continue
                    signs = []
                    for row in (p,q):
                        close = [(t+1)//3 for t in row]
                        far = [t-2*v for t,v in zip(row,close)]
                        assert sum(close)==sum(far)==sum(row)//3
                        assert min(close+far)>=0 and max(close+far)<=2
                        edge = tuple(v-w for v,w in zip(far,close))
                        assert sorted(edge)==[-1,0,1]
                        signs.append(tuple(t%2 for t in edge))
                    assert signs[0]!=signs[1]
                    cases += 1
    assert cases
    print('Allocation vertex tests, including repeats',cases)


def correction():
    cases = 0
    for r,a in product(range(20),repeat=2):
        for eps in range(min(r,1)+1):
            new = r-eps+2*a
            # Coefficient of z in twice the step from the two descriptions,
            # after substitution for the half-sum.
            assert eps+2*((r-eps)//2-r//2) == eps-2*a+2*(new//2-r//2)
            if new==0:
                assert new//2 == r//2
            cases += 1
    print('Zero-column corrections',cases)
    # When a zero column changes, the old copy is consumed. Check the
    # identities in two independent formal zero-column coordinates.
    for a in range(20):
        r,eps,new = 1,1,2*a
        half_sum_offset = (eps,-2*a)
        twice_floor_change = (-2*(r//2),2*(new//2))
        assert tuple(u+v for u,v in zip(half_sum_offset,twice_floor_change))==(1,0)
        assert twice_floor_change==(0,2*a)
    print('Zero-column changes',20)


def instances():
    n,r,_,a,b = json.loads((root/'marked/seeds.json').read_text())['G']
    assert (n,r)==(13,6)
    families = []
    for size, limits, _, _ in (a,b):
        V = {x for x in range(1<<n) if x.bit_count()==r and
             all((x&t).bit_count()<=c for t,c in limits)}
        assert len(V)==size
        sbo(n,sorted(V),1)
        families.append(V)
    common = families[0]&families[1]
    assert len(common)==1086
    assert rank([(1,)+bits(t,n) for t in common])==13
    data = [
        ((12,5,3,23,9,23,3,23,3,3,23,3,23),
         [5352,5273,5177,5292,5800,5544,187]*3+[5283,7336]*2+[7329]),
        ((12,6,15,30,3,30,3,30,3,3,30,3,30),
         [5297,5262,5352,5165,5544,5800,4267,7336,1197]*3+[5292]*6)]
    for zeros,(w,rows) in enumerate(data):
        k = len(rows)
        assert set(rows)<=common
        assert tuple(map(sum,zip(*(bits(t,n) for t in rows))))==w
        assert rank([(1,)+bits(t,n) for t in set(rows)])==len(set(rows))
        free = [i for i,t in enumerate(w) if min(t,k-t)>3]
        assert len(free)==3
        low = [i for i in range(n) if i not in free]
        zero = sorted(t for t in common if all((t>>i&1)==int(w[i]>3) for i in low))
        assert zero==([5292] if zeros else [])
        assert rank([tuple(int(w[i]>3)-(t>>i&1) for t in common) for i in low])==10
        # Strict rank inequalities on all proper nonempty sets, both sides.
        for t in range(1,(1<<n)-1):
            val = sum(v for i,v in enumerate(w) if t>>i&1)
            assert all(val < k*max((x&t).bit_count() for x in J) for J in families)
        print('G degree', k, 'exceptions',free,'zero columns',zero,
              'independent support',sorted(Counter(rows).items()))


if __name__ == '__main__':
    controls()
    boxes()
    zonotopes()
    allocations()
    correction()
    instances()
