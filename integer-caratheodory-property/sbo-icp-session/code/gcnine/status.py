"""status.py SORTED FREE REST FLAG INGLETON -- GCFILES... -- NODEFILES...: one line per base count,
listing the rigid types (zero-based index in SORTED) by status, and the totals.
GC: gammoid certificate; NODES: node certificate; P7: P7 or P7* minor, so not GC, and no cover
found; OPEN: no P7 or P7* minor and no cover found."""
import sys
a = sys.argv[1:]; i = a.index('--'); j = a.index('--', i + 1)
sorted_, free, rest, flag, ing = (open(f).read().split() for f in a[:i])
def got(files, names, word):
    out, seen = set(), 0
    for f in files:
        for l in open(f):
            t = l.split()
            if l[0] != ' ': seen += 1; out |= {names[int(t[0])]} if t[2] == word else set()
    assert seen == len(names), (seen, len(names)); return out
gc = got(a[i+1:j], free, 'GC'); node = got(a[j+1:], rest, 'NODES')
assert len(sorted_) == len(flag) == len(ing) == 2714 and not gc & node
st = []
for s, f in zip(sorted_, flag):
    st.append('GC' if s in gc else 'NODES' if s in node else 'P7' if f == '1' else 'OPEN')
    assert not (s in gc and f == '1')
def runs(v):
    out = []
    for x in v:
        if out and out[-1][1] == x - 1: out[-1][1] = x
        else: out.append([x, x])
    return ','.join(str(p) if p == q else f'{p}-{q}' for p, q in out)
cnt = [s.count('1') for s in sorted_]
for b in sorted(set(cnt)):
    for k in ('GC', 'NODES', 'P7', 'OPEN'):
        v = [x for x in range(2714) if cnt[x] == b and st[x] == k]
        if v: print(b, k, len(v), runs(v))
cov = [x for x in range(2714) if st[x] in ('GC', 'NODES')]
print('total', {k: st.count(k) for k in ('GC', 'NODES', 'P7', 'OPEN')}, 'covered', len(cov), 'bases', min(cnt[x] for x in cov), 'to', max(cnt[x] for x in cov))
print('covered with at least 92 bases', sum(cnt[x] >= 92 for x in cov), 'GC violating Ingleton', sum(st[x] == 'GC' and ing[x] == '1' for x in range(2714)), 'covered violating Ingleton', sum(ing[x] == '1' for x in cov))
print('first thirteen', st[:13])
