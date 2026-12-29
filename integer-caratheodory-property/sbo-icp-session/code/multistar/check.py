"""Theorem 52. Masks are sets, with bit n reserved for the value of g."""
import subprocess
import sys
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product

assert __debug__
counts = Counter()


@cache
def bits(mask):
    return tuple(1 << i for i in range(mask.bit_length()) if mask >> i & 1)


def choose(mask, k):
    return map(sum, combinations(bits(mask), k))


def cap(t):
    return r - 1 - (t.bit_count() < r)


def slack(t, y):
    return cap(t) - (t & y).bit_count()


def allowed(rows, y):
    return all(slack(t, y) >= 0 for t in rows)


def fit(rows, rest):
    return all((t & u).bit_count() <= cap(t) + cap(u) - r
               for t in rows for u in rest)


def loses(t, x, y):
    return bool(t & x and not t & y)


def proved(columns, strict):
    """Check a separating functional in unbounded integers on every column."""
    if not columns:
        return True
    print(n, r, *columns, -1, *(z for row in strict for z in row), -1,
          file=oracle.stdin, flush=True)
    tag, *reply = oracle.stdout.readline().split()
    if tag == 'open':
        return False
    assert tag == 'cert' and len(reply) % 2 == 0
    a = [0] * (n + 1)
    constant = 0
    used = False
    for i, w in zip(map(int, reply[::2]), map(int, reply[1::2])):
        assert 0 <= i < 2*n + len(strict) and w > 0
        if i < 2*n:
            a[n] -= w
            a[i//2] += -w if i % 2 else w
            constant += (i % 2)*w
        else:
            used = True
            t, height, literal = strict[i - 2*n]
            constant -= w * cap(t)
            for p in bits(t):
                a[p.bit_length()-1] += w
            if literal == 2*n:
                a[n] += height*w
            elif literal < n:
                a[literal] += height*w
            else:
                constant += height*w
                a[literal-n] -= height*w
    assert used
    assert all(constant + sum(a[p.bit_length()-1] for p in bits(y)) <= 0
               for y in columns)
    counts['certificates'] += 1
    return True


@cache
def pairings(n, r, adj):
    # For each trace count perfect matchings using only listed edges.
    # Also retain traces needing at most one exception.
    h = {V: 1}
    for x, targets in zip(bits(V), adj):
        for v, num in list(h.items()):
            for y in bits(E & ~v & ~V):
                t = v ^ x ^ y
                if targets & y:
                    h[t] = h.get(t, 0) + num
                elif num:
                    h.setdefault(t, 0)
    return h


def columns(h, rows):
    return [v | (g << n) for v in h if allowed(rows, v)
            for g in range(1 + bool(h[v]))]


def stars(center, free, last=0, tight=False):
    yield (center,)
    for pair in choose(free, 2):
        leaf = center ^ pair
        if pair > last and (not tight or not slack(leaf, V)):
            for rest in stars(center, free ^ pair, pair, tight):
                yield rest + (leaf,)


def signature(G, labels):
    bins = (J & V, V & ~J & ~sources, J & ~V & ~targets, E & ~V & ~J)

    def describe(order):
        def color(p):
            return tuple(bool(p & t) for t in order)

        blocks = tuple(sorted(tuple(sorted((color(x), color(y))
                                           for x, y, l in zip(X, Z, labels) if l == a))
                              for a in set(labels)))
        return blocks, tuple(tuple(sorted(map(color, bits(u)))) for u in bins)

    return min(describe(G[:1] + p) for p in permutations(G[1:]))


def eligible(t):
    return b + slack(t, V) + 2 >= n - 5


def second_groups(labels):
    seen = set()
    for c in choose(E & ~targets, r-1):
        if not fit([c], [J]) or slack(c, V) < 0:
            continue
        for G in stars(c, E ^ c):
            if not fit(G, [J]) or not allowed(G, V):
                continue
            if any(not any(eligible(t) and loses(t, X[i], Z[i]) and
                           loses(t, X[j], Z[j]) for t in G)
                   for i, j in pairs if labels[i] != labels[j]):
                continue
            # Every violation outside B loses every tight row of B.
            hits = [i for i in range(b) if any(not slack(t, V) and
                    not loses(t, X[i], Z[i]) for t in G)]
            if len(hits) > 1 or any(allowed(G, V ^ X[i] ^ Z[i]) or
                                   labels.count(labels[i]) != 1 for i in hits):
                continue
            key = signature(G, labels)
            if key not in seen:
                seen.add(key)
                yield G


def tight_groups():
    for k in (r-1, r, r+1):
        for c in choose(E, k):
            if slack(c, V) != 0:
                continue
            if k == r:
                yield (c,)
            else:
                yield from stars(c, E ^ c if k < r else c, tight=True)


@cache
def options(n, r, J, b, labels):
    choices = [set() for _ in X]
    for group in tight_groups():
        if not fit(group, [J]):
            continue
        indices = [i for i in range(b) if not allowed(group, V ^ X[i] ^ Z[i])]
        if indices and len(indices) == labels.count(labels[indices[0]]) and len(
                {labels[i] for i in indices}) == 1:
            choices[indices[0]].add(tuple(sorted(group)))
    return list(map(sorted, choices))


def label_groups(labels, G):
    choices = options(n, r, J, b, labels)
    remaining = [[h for h in choices[i] if fit(h, G)] for i in range(b)
                 if labels.index(labels[i]) == i and allowed(G, V ^ X[i] ^ Z[i])]

    def assign(D):
        if len(D) == len(remaining):
            yield D
        else:
            for h in remaining[len(D)]:
                if all(fit(h, u) for u in D):
                    yield from assign(D + [h])
    yield from assign([])


def graph(G, D, labels, rows):
    tight = [tuple(t for t in G if not slack(t, V))] + D

    def label(x, y):
        return next((i for i, group in enumerate(tight)
                     if not allowed(group, V ^ x ^ y)), -1)

    lab = [label(x, y) for x, y in zip(X, Z)]
    assert min(lab) >= 0
    assert all((lab[i] == lab[j]) == (labels[i] == labels[j]) for i, j in pairs)

    def witnesses(x, y, i):
        return tuple(t for t in G if eligible(t) and loses(t, X[i], Z[i])
                     and loses(t, x, y))

    def unknown(x, y):
        return all(loses(t, x, y) for group in tight for t in group)

    def improving(x, y):
        l = label(x, y)
        if l < 0 and not unknown(x, y):
            return False
        if l == 0 and 0 in lab and (x, y) not in matching:
            return False
        return all(l == lab[i] or witnesses(x, y, i) for i in range(b))

    imp = {(x, y) for x in bits(V & ~J) for y in bits(J & ~V) if improving(x, y)}
    assert matching <= imp

    def possible(x, y, p):
        l = label(x, y)
        if l == 0 and 0 in lab and lab.index(0) in p and len(p) > 1:
            return False
        if l >= 0 or unknown(x, y):
            if all(l == lab[i] or not any(lab[i] != lab[j] for j in p)
                   or witnesses(x, y, i) for i in p):
                return True
        if l >= 0:
            return False
        # The single is allowed. Cancellation forces these doubles.
        good = [i for i in p if all(loses(t, x, y) for t in tight[lab[i]])]
        if not good:
            return True
        i = good[0]
        if len(good) > 1 or any(k not in p and lab[k] != lab[i] for k in range(b)):
            return False
        if x & J and J.bit_count() == r+1:
            center = J ^ y ^ Z[i]
        elif not x & J and J.bit_count() == r-1:
            center = J | x | X[i]
        else:
            return False
        return fit([center], rows[1:])

    def neutral(x, y):
        disjoint = [i for i in range(b) if x != X[i] and y != Z[i]]
        crossings = [i for i in disjoint if (x, Z[i]) in imp or (X[i], y) in imp]
        return any(possible(x, y, [i for i in disjoint if i not in skip])
                   for k in range(len(crossings)+1) for skip in combinations(crossings, k))

    adj = tuple(sum(y for y in bits(E ^ V) if (x, y) in imp or
                    (x & J and not y & J) or (bool(x & J) == bool(y & J) and neutral(x, y)))
                for x in bits(V))
    choices = [witnesses(X[i], Z[i], j) for i, j in pairs if lab[i] != lab[j]]
    return adj, sorted({tuple(sorted(set(t))) for t in product(*choices)})


def extensions(group, rest, tight):
    """Complete a prescribed tight part, or just a prescribed row when tight=False."""
    first = group[0]
    if first.bit_count() == r:
        yield group
        return
    for reverse in (False, True):
        mask = E if reverse else 0
        centers = [t for t in group if t.bit_count() == r-1 + 2*reverse]
        if len(centers) > 1:
            continue
        if not centers:
            centers = [first ^ p for p in choose(first ^ mask, 2)]
        for c in centers:
            if not fit([c], rest) or (tight and c not in group and slack(c, V) <= 0):
                continue
            marks = [c ^ t for t in group if t != c]
            if any(p.bit_count() != 2 for p in marks):
                continue
            if any(p & q for p, q in combinations(marks, 2)):
                continue
            free = E ^ mask ^ c ^ sum(marks)
            for ext in stars(c, free):
                if fit(ext, rest) and (not tight or all(slack(t, V) > 0 for t in ext[1:])):
                    yield ext + tuple(t for t in group if t != c)


def completions(D, rows):
    if not D:
        yield rows
    else:
        for ext in extensions(D[0], rows + sum(D[1:], ()), True):
            yield from completions(D[1:], rows + ext)


def component(seeds, forced, full):
    safe = [u for u in forced if allowed(full, u) and any(not slack(t, u) for t in full)]
    queue = sorted(seeds)
    for v in queue:
        for u in safe:
            if u not in queue and (u ^ v).bit_count() == 2:
                queue.append(u)
    return set(queue)


def transfer(adj, forced, cols, inequalities, G, D, rows):
    """Use a g=0 trace missing a coloop and containing a loop."""
    for x, targets_here in zip(bits(V), adj):
        if targets_here:
            continue
        for y in bits(E ^ V):
            if any(t & y for t in adj):
                continue
            if not proved([u for u in cols if u & x or not u & y], inequalities):
                continue
            possible = {k for size in (r-1, r, r+1) for k in choose(E, size)
                        if fit([k], rows)}
            possible.update(rows)
            for part in [(J,)] + D:
                rest = tuple(k for k in rows if k not in part)
                for ext in extensions(part, rest, False):
                    possible.update(ext)
            for v in forced:  # even if v violates N
                w = v ^ x ^ y
                if not allowed(rows, w) or all(slack(t, w) for t in G):
                    continue
                literals = [i if w >> i & 1 else n+i for i in range(n)]
                if all(proved(cols, inequalities + [(k, slack(k, w), i) for i in literals])
                       for k in sorted(possible) if slack(k, w) >= 2):
                    return True
    return False


def finish(adj, h, cols, inequalities, G, D, labels, rows):
    forced = [v for v, m in h.items() if m == 1]
    B = {V ^ X[i] ^ Z[i] ^ X[j] ^ Z[j] for i, j in pairs if labels[i] != labels[j]}
    assert B <= set(forced) and all(allowed(rows, v) for v in B)
    centers = [J] + [J ^ p for p in choose(J if J.bit_count() > r else E ^ J, 2)]

    def minimum(c, trace):
        return slack(c, trace) > slack(c, V) or (
            slack(c, trace) == slack(c, V) and slack(J, trace) != b-1)

    for complete in completions(D, (J,) + G):
        full = complete[1:]
        ac = component([V], forced, full)
        if B & ac:
            continue
        for center in centers:
            if not fit([center], full) or slack(center, V) < 2:
                continue
            if not all(minimum(center, v) for v in ac):
                continue
            assert transfer(adj, forced, cols, inequalities, G, D, rows), (
                n, r, J, labels, G, D, adj, center)
            counts['transfer'] += 1
            return
    counts['components'] += 1


def check(labels, G, D):
    rows = (J,) + G + sum(D, ())
    adj, selections = graph(G, D, labels, rows)
    assert selections
    extras = [(i, y) for i, mask in enumerate(adj) for y in bits(mask)
              if (1 << i, y) not in matching]
    h = pairings(n, r, adj)
    cols = columns(h, rows)
    for chosen in selections:
        counts['systems'] += 1
        strict = [(J, b, 2*n)] + [(t, slack(t, V)+2, 2*n) for t in chosen]
        if proved(cols, strict):
            continue
        counts['refined'] += 1

        def refine(sub, hh, cc, start):
            finish(sub, hh, cc, strict, G, D, labels, rows)
            for k in range(start, len(extras)):
                i, y = extras[k]
                child = sub[:i] + (sub[i] ^ y,) + sub[i+1:]
                table = pairings(n, r, child)
                smaller = columns(table, rows)
                # All further deletions can only remove columns.
                if not proved(smaller, strict):
                    refine(child, table, smaller, k+1)

        refine(adj, h, cols, 0)


def replay():
    global n, r, V, E, J, b, sources, targets, X, Z, matching, pairs
    for n, r in [(10, 4), (10, 6), (10, 5), (11, 5), (11, 6)]:
        counts.clear()
        pairings.cache_clear()
        V, E = (1 << r)-1, (1 << n)-1
        for size in (r-1, r+1):
            max_height = min(r-1-(size < r), n-r-1-(size > r))
            for b in range(3, max_height+1):
                assert b in (3, 4)
                j = r-1-(size < r)-b
                J = (((1 << j)-1) << (r-j)) | (((1 << (size-j))-1) << r)
                sources = (1 << b)-1
                targets = sources << r
                X, Z = bits(sources), bits(targets)
                matching = set(zip(X, Z))
                pairs = list(combinations(range(b), 2))
                assert slack(J, V) == b and not J & sources and J & targets == targets
                for labels in (['012', '001'] if b == 3 else ['0123', '0012', '0011']):
                    for G in second_groups(labels):
                        for D in label_groups(labels, G):
                            counts['lists'] += 1
                            check(labels, G, D)
        assert counts['systems'] > counts['refined']
        print('CHECKED', n, r, *[f'{k}={counts[k]}' for k in sorted(counts)], flush=True)


if __name__ == '__main__':
    with subprocess.Popen([sys.argv[1]], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          text=True) as oracle:
        replay()
        oracle.stdin.close()
        assert oracle.wait() == 0
