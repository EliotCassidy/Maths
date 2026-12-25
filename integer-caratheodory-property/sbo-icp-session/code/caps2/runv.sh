PY=../venv/bin/python
for s in $(cat $1); do timeout 1800 $PY verify_proof.py $s | tail -3; done
