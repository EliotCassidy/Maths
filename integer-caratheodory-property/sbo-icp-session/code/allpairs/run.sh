set -eu
timeout 120 python3 -B examples.py
timeout 120 python3 -B check.py certificates.jsonl
timeout 60 python3 -B tamper.py certificates.jsonl
timeout 120 python3 -B three.py | tail -1
