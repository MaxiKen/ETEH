"""Edition 4 duplicate check: a question formula may not repeat a worked example or another question.

    python3 _build/rev/v4_dupchk.py <week>
"""
import sys, io, importlib
from contextlib import redirect_stdout
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [HERE, os.path.join(HERE, "v3"), os.path.join(HERE, "learn")]
import v4kit
W, Q, T = {}, {}, {}
cur = {"tag": None}
o_sec, o_w, o_add = v4kit.Mod.sec, v4kit.Mod.worked, v4kit.Mod._add
def sec(self, tag, *a, **k):
    cur["tag"] = tag; return o_sec(self, tag, *a, **k)
def worked(self, rows, *a, **k):
    for r in rows:
        if isinstance(r[1], str) and r[1].startswith("="):
            W.setdefault(r[1].replace("$", ""), []).append(self.tag)
    return o_w(self, rows, *a, **k)
def add(self, it):
    f = it.get("formula")
    T.setdefault(it.get("q",""), []).append(self.tag)
    if f: Q.setdefault(f.replace("$", ""), []).append((self.tag, it.get("q", "")[:70]))
    return o_add(self, it)
v4kit.Mod.sec, v4kit.Mod.worked, v4kit.Mod._add = sec, worked, add
with redirect_stdout(io.StringIO()):
    importlib.import_module("10_learner_workbooks").build_week(int(sys.argv[1]))
for f, qs in Q.items():
    if f in W: print("GIVEN AWAY", f, "worked in", W[f], "asked in", [q[0] for q in qs])
    if len(qs) > 1: print("DUPLICATE Q", f, [q[0] for q in qs])
for q, tags in T.items():
    if q and len(tags) > 1: print("SAME TEXT", tags, q[:90])
