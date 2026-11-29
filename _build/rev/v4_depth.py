"""Depth audit of a Section Examples build: per mini-section counts of questions, worked rows, practical steps, tables, charts.

python3 rev/v4_depth.py 1 2 3   -> summary table per week (+ the thinnest sections), JSON in /tmp/depth<wk>.json
"""
import collections
import importlib
import io
import json
import os
import sys
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [HERE, os.path.join(HERE, "v3"), os.path.join(HERE, "learn")]
import v4kit  # noqa: E402

S = collections.OrderedDict()
NAMES = ["worked", "_add", "steps", "grid", "table", "chart"]
O = {n: getattr(v4kit.Mod, n) for n in NAMES}


def wrap(n):
    def f(self, *a, **k):
        g = S.setdefault(getattr(self, "tag", None), collections.Counter())
        if n == "worked":
            g["worked"] += len(a[0])
            g["wfx"] += sum(1 for r in a[0] if isinstance(r[1], str) and r[1].startswith("="))
        elif n == "_add":
            g["q"] += 1
        elif n == "steps":
            g["steps"] += len(a[0])
            g["prac"] += 1
        elif n in ("grid", "table"):
            g["tables"] += 1
        elif n == "chart":
            g["charts"] += 1
        return O[n](self, *a, **k)
    return f


for n in NAMES:
    setattr(v4kit.Mod, n, wrap(n))

print(f"{'Week':5}{'Sections':>9}{'Questions':>10}{'Q/sec':>7}{'min Q':>6}{'<6 Q':>6}{'Worked':>8}{'<2 worked':>10}"
      f"{'Steps':>7}{'no steps':>9}{'Tables':>7}{'Charts':>7}")
for w in map(int, sys.argv[1:] or ["1", "2", "3"]):
    S.clear()
    with redirect_stdout(io.StringIO()):
        importlib.import_module("10_learner_workbooks").build_week(w)
    d = {k: dict(v) for k, v in S.items() if k}
    json.dump(d, open(f"/tmp/depth{w}.json", "w"))
    v = list(d.values())
    n = len(v)
    q = [x.get("q", 0) for x in v]
    print(f"W{w:<4}{n:>9}{sum(q):>10}{sum(q) / n:>7.1f}{min(q):>6}{sum(1 for x in q if x < 6):>6}"
          f"{sum(x.get('worked', 0) for x in v):>8}{sum(1 for x in v if x.get('worked', 0) < 2):>10}"
          f"{sum(x.get('steps', 0) for x in v):>7}{sum(1 for x in v if not x.get('steps')):>9}"
          f"{sum(x.get('tables', 0) for x in v):>7}{sum(x.get('charts', 0) for x in v):>7}")
    thin = sorted(d.items(), key=lambda kv: kv[1].get("q", 0))[:6]
    print("      thinnest:", ", ".join(f"{t} {x.get('q', 0)}q/{x.get('worked', 0)}w" for t, x in thin))
