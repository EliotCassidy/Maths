"""cases.py t q workers seconds out: all pairs of side cases with at most t critical lines per side, some side with exactly t;
appends one line per case to out and skips cases already there"""
import sys, time, os, ast, multiprocessing as MP, traceback
from relax import side_cases, build
from z3 import sat

def job(arg):
    u, v, q, secs = arg; t0 = time.time()
    try:
        S, a, out = build((u, v), q); S.set('timeout', secs * 1000); r = str(S.check())
    except Exception:
        r = 'error ' + traceback.format_exc().replace('\n', ' | ')
    return u, v, r, time.time() - t0

if __name__ == '__main__':
    t, q, w, secs = map(int, sys.argv[1:5]); outf = sys.argv[5]
    C = side_cases(t); J = [(C[i], C[j], q, secs) for i in range(len(C)) for j in range(i, len(C)) if max(C[i][0], C[j][0]) == t]
    done = set()
    if os.path.exists(outf):
        for line in open(outf):
            u, v, r = line.split('\t')[:3]; done.add((ast.literal_eval(u), ast.literal_eval(v)))
    todo = [j for j in J if (j[0], j[1]) not in done]
    print('cases', len(J), 'to do', len(todo), flush=True)
    with MP.Pool(w) as p, open(outf, 'a') as f:
        for u, v, r, s in p.imap_unordered(job, todo):
            f.write(f'{u}\t{v}\t{r}\t{s:.1f}\n'); f.flush()
    res = {}
    for line in open(outf):
        r = line.split('\t')[2].split(' ')[0]; res[r] = res.get(r, 0) + 1
    print('t', t, 'q', q, 'cases', len(J), res, flush=True)
