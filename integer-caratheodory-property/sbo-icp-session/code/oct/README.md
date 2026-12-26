# Three crossing blocks

See [oct_REPORT.md](../../subagents/oct_REPORT.md). Run from this directory with assertions enabled.

`timeout 15 python3 -B state.py` uses only the standard library. It checks exchange and SBO for AG(2,3), exhausts saturated state distributions at the specified point on each side and verifies a global saturated simplex.
