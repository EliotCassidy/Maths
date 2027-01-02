for f in blocked random control; do python3 -B bound.py $f.jsonl; done
for f in blocked random control; do python3 -B steps.py $f.jsonl; done
