from verify import *
def sizes(rows):
    n=len(rows)
    g=nx.empty_graph(n)
    for r in rows:g.add_edges_from(choose([j for j,z in enumerate(r) if z=='1'],2))
    if not perfect(g):return None
    cover=[{i for i,r in enumerate(rows) if all(r[j]=='0' for j in t)} for t in ss(g)]
    out={}
    for k in range(n+1):
        for R in choose(range(n),k):
            U=[x for x in cover if x<=set(R)]
            if U and len(basis(diff(U,R)))==k:
                out[k]=(R,[sorted(x) for x in U])
                break
    return out

def four_row_patterns():
    """Check the case split in Proposition 3.2 on all 256 candidate families."""
    vertices = set(range(4))
    even = [set(), *(set(e) for e in choose(vertices, 2)), vertices]
    for mask in range(256):
        points = [v for i, v in enumerate(even) if mask & (1 << i)]
        if not points or len(basis(diff(points, sorted(vertices)))) < 4:
            continue
        if set() not in points:
            covered = [vertices - v for v in points]
            assert set() in covered
            assert any(all(set(e) in covered for e in choose(t, 2))
                       for t in choose(vertices, 3))
            continue
        if any(len(basis(diff([v for v in points if i not in v],
                              sorted(vertices - {i})))) == 3 for i in vertices):
            continue
        pairs = [v for v in points if len(v) == 2]
        assert vertices in points and len(pairs) == 3
        assert len(set.intersection(*pairs)) == 1


def check_orders(rows, line):
    """Check the two path orders, pivot and interval deletions of Proposition 5.8."""
    def reordered(strings, order):
        return sorted(''.join(row[i-1] for i in order) for row in strings)

    if line == 5:
        assert reordered(rows, [3,2,5,6,4,1]) == sorted(
            ['111111','101110','011000','001100','000110','000011'])
        return
    neg_schur = [''.join(str(int(row[-1])-int(x)) for x in row[:-1])
                 for row in rows[1:]]
    assert reordered(neg_schur, [3,1,2,4,5]) == sorted(
        ['01111','11101','11000','01100','00110'])
    for row in reordered(rows, [1,3,5,4,2]) + reordered(zip(*rows), [6,4,2,3,5]):
        assert '0' not in row.strip('0')

if __name__=='__main__':
    four_row_patterns()
    for n in range(4,9):
        groups={};hist=Counter()
        for i,s in enumerate((D/f"mntu_dlex_{n}{'_classes' if n>=7 else ''}.txt").read_text().splitlines(),1):
            rows=s.split()[1:]
            ks=sizes(rows)
            if ks is None:continue
            hist[min(ks)]+=1
            r=min(ks);p=min(k for k in ks if k)
            assert n%2 or p!=4
            key=tuple(sorted(x for x in rows if x.count('1')==max(t.count('1') for t in rows)))
            groups.setdefault(key,{}).setdefault((r,p),(i,rows,ks))
        print(n,hist)
        for key,z in groups.items():
            if len(z)>1:
                print(key,list(z))
                if len({v for _,v in z})>1 or n<=6:
                    for rp,(i,rows,ks) in z.items():print(i,' '.join(rows),list(ks))
    for i in [1,5]:
        rows=(D/'mntu_dlex_6.txt').read_text().splitlines()[i-1].split()[1:]
        check_orders(rows, i)
        M=[list(map(int,s)) for s in rows]
        print('order-six line',i, 'full det',det(M))
        assert abs(det(M))==2
        for k in range(1,6):
            vals=[abs(det(c)) for r in choose(M,k) for c in choose(zip(*r),k)]
            print(k,len(vals),max(vals))
            assert max(vals)==1
