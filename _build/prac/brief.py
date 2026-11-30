"""Compact one-line-per-topic listing: python3 prac/brief.py W [prefix]"""
import sys, os
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import importlib
w = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else ""
mod = importlib.import_module(f"w{w}")
for m in mod.MODULES:
    if pre and not m["sheet"].startswith(pre): continue
    print("##", m["sheet"])
    for t in m["topics"]:
        con = t.get("concept"); con = [con] if con and isinstance(con[0], str) else (con or [])
        d = t.get("data") or []
        if d and not isinstance(d[0], dict): d = [dict(rows=d)]
        ds = "; ".join(f"{(b.get('caption') or '')[:30]}[{len(b['rows'])-1}x{len(b['rows'][0])}:{','.join(map(str,b['rows'][0]))[:60]}]" for b in d)
        k = ("D" if d else "") + ("T%d" % len(t.get("tasks") or []) if t.get("tasks") else "") + ("S" if t.get("steps") else "") + ("C" if t.get("chart") else "")
        print(f"{t['code']} {t['title']} |{k or 'talk'}| {' / '.join(c[0] for c in con)} | {ds} | {(t.get('link') or '')[:110]}")
