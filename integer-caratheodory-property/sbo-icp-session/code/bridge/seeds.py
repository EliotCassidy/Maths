import json, itertools
def realized(mask, log='/private/tmp/claude-501/s/818939804822/scratchpad/w14/logs/realize5all.log'):
    for L in open(log):
        r = json.loads(L)
        if r['mask'] == mask and r['result'] == 'sat': return r['bases']
def prism_seed(mask, k=5):
    B = realized(mask); n = 2 * k + 2
    def mp(b): return sum(1 << (i if i < k else i + 1) for i in range(2 * k) if b >> i & 1)
    N = sorted([mp(b) | (1 << k) for b in B] + [mp(b) | (1 << (2 * k + 1)) for b in B])
    P = [sum(1 << (i + (k + 1) * s) for i, s in enumerate(ch)) for ch in itertools.product([0, 1], repeat=k + 1)]
    return n, N, P
def rainbow(mask, k=5):
    B = realized(mask); P = [sum(1 << (i + k * s) for i, s in enumerate(ch)) for ch in itertools.product([0, 1], repeat=k)]
    return 2 * k, B, P
