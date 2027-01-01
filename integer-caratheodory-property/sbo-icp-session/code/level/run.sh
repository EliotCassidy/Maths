set -eu
timeout 120 python3 -B lemma.py
timeout 120 python3 -B obstruct.py
timeout 120 python3 -B c10p.py
timeout 240 python3 -B check.py certificates.jsonl
timeout 120 python3 -B ../allpairs/check.py ../allpairs/certificates36.jsonl
