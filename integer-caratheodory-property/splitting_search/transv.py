import itertools as I
n=6; names='abcdef'; ix={c:i for i,c in enumerate(names)}
def bases(nonb):
    nb={sum(1<<ix[c] for c in t) for t in nonb}
    return {sum(1<<i for i in t) for t in I.combinations(range(n),3)}-nb
def trans(S):
    out=set()
    for t in I.combinations(range(n),3):
        if any(all(t[j] in S[p[j]] for j in range(3)) for p in I.permutations(range(3))): out.add(sum(1<<i for i in t))
    return out
for nonb in (['adf','cef'],['ace','bcd']):
    target=bases(nonb); found=None
    subsets=[frozenset(i for i in range(n) if m>>i&1) for m in range(1<<n)]
    for S in I.combinations_with_replacement(subsets,3):
        if trans(S)==target: found=[''.join(names[i] for i in sorted(s)) for s in S]; break
    print(nonb,'transversal presentation:',found)
