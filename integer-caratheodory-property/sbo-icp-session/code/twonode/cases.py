"""cases.py W : prints the closed cases of all finished critical pairs in W, one per line: h0 h1 pattern variant systems."""
import glob, json, re, sys
for f in sorted(glob.glob(sys.argv[1] + '/*.json'), key=lambda f: [int(z) for z in re.findall(r'-?\d+', f.split('/')[-1])]):
    h = re.fullmatch(r'(-?\d+)\.(-?\d+)\.json', f.split('/')[-1]); d = json.load(open(f))
    assert not d['todo'] and not d['open'], f
    for p, v, k in sorted(d['done']): print(h[1], h[2], p, v, k)
