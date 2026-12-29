"""parts.py CHECK H0 H1 PATTERN TREE STEP WORKERS : checks one stored tree in parts, STEP systems each, WORKERS at a time.
Prints the line OK only if the parts that check.cpp accepted cover all systems of the tree."""
import os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
check, h0, h1, pattern, tree, step, workers = *sys.argv[1:6], int(sys.argv[6]), int(sys.argv[7]); y = os.path.dirname(os.path.abspath(__file__)) + '/y8.txt'
lines = [re.sub(r'^events \d+ *', '', l) for l in open(tree) if not l.startswith('CASE')]; text = ''.join(l for l in lines if l.strip())
total = len(re.findall(r'^[NPLX]', text, re.M)); case = f'{h0} {h1} {pattern} 0 1 1 1'
def run(low):
    high = min(low + step, total)
    r = subprocess.run(['nice', check, '8', '4', y], input=f'CASE {case} {low} {high}\n{text}', capture_output=True, text=True, timeout=14400)
    return r.returncode == 0 and r.stdout.startswith(f'PART {case} {low} {high} {total}\n'), r.stdout[:200]
with ThreadPoolExecutor(workers) as pool: results = list(pool.map(run, range(0, total, step)))
bad = [r[1] for r in results if not r[0]]
print(f'OK {case} {total}' if results and not bad else 'FAIL ' + bad[0] if bad else 'FAIL empty'); sys.exit(bool(bad) or not results)
