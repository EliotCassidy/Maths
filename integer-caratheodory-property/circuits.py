"""List all primitive affine circuit coefficient patterns on at most 6 cube vertices."""
from math import gcd
from itertools import combinations
def det(rows):
    if not rows:
        return 1
    return sum((-1)**j*det([r[:j]+r[j+1:] for r in rows[1:]])
               for j,x in enumerate(rows[0]) if x)
def patterns(n):
    # Complement each coordinate as necessary to put vertex zero first.
    # Choose n-2 independent coordinate rows, in addition to the ones row.
    rows=[tuple((v>>j)&1 for j in range(n)) for v in range(2,1<<n,2)]
    out=set()
    for chosen in combinations(rows,n-2):
        a=[(1,)*n,*chosen]
        c=[(-1)**i*det([r[:i]+r[i+1:] for r in a]) for i in range(n)]
        if 0 in c:
            continue
        d=gcd(*c)
        out.add(min(tuple(sorted(sign*x//d for x in c)) for sign in (-1,1)))
    return sorted(out)
if __name__=='__main__':
    for n in range(3,7):
        print(n,patterns(n))
