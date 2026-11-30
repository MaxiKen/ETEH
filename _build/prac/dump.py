"""Print every task of a week with its formula and calculated answer (for review)."""
import importlib, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pkit, tempfile
w = int(sys.argv[1]); mod = importlib.import_module(f"w{w}")
tmp = tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False).name
r = pkit._Render(tmp, w, "x", mod.MODULES, scratch=True); r.build()
vals, fails = pkit.evaluate(tmp, r.targets)
lab = {}
for m in mod.MODULES:
    for t in m["topics"]:
        for i, tk in enumerate(t.get("tasks") or []):
            if isinstance(tk, (tuple, list)): tk = dict(zip(("label", "formula", "fmt"), tk))
            lab[f"{t['code']}#{i}"] = tk["label"][:70]
for key, sh, cell, f, sp in r.targets:
    v = vals.get(key)
    if isinstance(v, float): v = round(v, 4)
    print(f"{key:10} {lab.get(key,''):70} | {f[:60]:60} | {v}")
