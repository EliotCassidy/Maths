for f in blocked random control; do python3 -B bound.py $f.jsonl; done
for f in blocked random control; do python3 -B steps.py $f.jsonl; done
for f in control blocked low fourteen; do python3 -B strict.py $f.jsonl; done
for f in control low blocked; do python3 -B wall.py $f.jsonl; done
