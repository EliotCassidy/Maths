import itertools, subprocess
SBO = '/private/tmp/claude-501/s/818939804822/scratchpad/w4/sbo'
def sbo_check(n, bases):
    inp = '%d %d\n' % (n, len(bases)) + '\n'.join(str(b) for b in bases) + '\n'
    out = subprocess.run([SBO], input=inp, capture_output=True, text=True).stdout
    last = out.strip().split('\n')[-1].split()
    return bool(int(last[1])), bool(int(last[3])), out
def sparse_paving(n, r, CH):
    """CH: list of bitmasks (r-sets) pairwise |intersection| <= r-2"""
    chs = set(CH)
    return [sum(1 << i for i in S) for S in itertools.combinations(range(n), r) if sum(1 << i for i in S) not in chs]
def rainbow_mask(x):
    k = len(x); return sum(1 << (i if x[i] else k + i) for i in range(k))
def rainbow_set(bases, k):
    B = set(bases)
    return [x for x in itertools.product((0,1), repeat=k) if rainbow_mask(x) in B]
