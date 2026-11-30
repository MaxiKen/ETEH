"""Outline of a week for authoring: code, title, note, blocks, tasks (+answers), steps."""
import importlib, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pkit, tempfile
w = int(sys.argv[1]); only = sys.argv[2] if len(sys.argv) > 2 else ""
mod = importlib.import_module(f"w{w}")
tmp = tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False).name
r = pkit._Render(tmp, w, "x", mod.MODULES, scratch=True); r.build()
vals, _ = pkit.evaluate(tmp, r.targets)
for m in mod.MODULES:
    for t in m["topics"]:
        if only and not t["code"].startswith(only): continue
        print(f"\n## {t['code']} {t['title']}\n  NOTE: {t.get('note','')}")
        d = t.get("data") or []
        if d and not isinstance(d[0], dict): d = [dict(rows=d)]
        for b in d:
            rows = b["rows"]; print(f"  DATA[{b.get('caption','')}] {len(rows)-1}x{len(rows[0])}: {rows[0]}")
        for i, tk in enumerate(t.get("tasks") or []):
            if isinstance(tk, (tuple, list)): tk = dict(zip(("label", "formula", "fmt"), tk))
            v = tk.get("ans", vals.get(f"{t['code']}#{i}"))
            if isinstance(v, float): v = round(v, 4)
            print(f"  T{i}: {tk['label'][:90]} -> {v}")
        for s in t.get("steps") or []:
            print(f"  S: {s[0][:70]} => {s[1][:90]}")
        if t.get("chart"): print("  CHART", t["chart"].get("type"), t["chart"].get("title"))
