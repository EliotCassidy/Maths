"""Certify / classify the example matroids of the project: Ingleton (non-gammoid certificate), transversal / cotransversal
(gammoid certificate), paving / copaving.  EXACT."""
import json, itertools, sys
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, ex
def popc(x): return bin(x).count('1')
def is_paving(B, n):
    R = cert.rank_table(B, n); r = popc(B[0])
    # paving iff every (r-1)-subset is independent
    return all(R[sum(1 << i for i in c)] == r - 1 for c in itertools.combinations(range(n), r - 1))
def classify(B, n, tag):
    R = cert.rank_table(B, n); r = popc(B[0])
    Zs = [0] + [1 << i for i in range(n)] + [(1 << i) | (1 << j) for i, j in itertools.combinations(range(n), 2)]
    ing = cert.ingleton(B, n, maxsize=2, R=R, contract=Zs)
    D = mops.dual(B, n); RD = cert.rank_table(D, n)
    ingd = cert.ingleton(D, n, maxsize=2, R=RD, contract=Zs) if ing is None else 'skip'
    tr = cert.is_transversal(B, n, R, kmax=5)[0]; ctr = cert.is_transversal(D, n, RD, kmax=5)[0]
    out = dict(tag=tag, n=n, r=r, nB=len(B), sbo=mops.sbo(B, n), paving=is_paving(B, n), copaving=is_paving(D, n),
               ingleton_violation=None if ing is None else [cert.fmt(x, n) for x in ing[:5]],
               ingleton_violation_dual=None if ingd in (None, 'skip') else [cert.fmt(x, n) for x in ingd[:5]],
               transversal_k5=tr, cotransversal_k5=ctr)
    print(json.dumps(out), flush=True); return out
if __name__ == '__main__':
    n, B, _ = cert.vamos(); classify(B, n, 'V8')
    for k in ['A', 'B', 'D', 'cf11', 'cf13a', 'cf13b', 'c15']:
        n, B1, B2 = ex.ALL[k](); classify(B1, n, k + '.M1'); classify(B2, n, k + '.M2')
    L = [json.loads(l) for l in open('/private/tmp/claude-501/s/818939804822/scratchpad/w16/out/annd_prism-2025231_7.jsonl')]
    r = [x for x in L if x['step'] == 23][0]
    classify(r['B1'], 12, 'best_annd23.N'); classify(r['B2'], 12, 'best_annd23.M2')
