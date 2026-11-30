"""Sanity check for INTERACTIVE blocks: every @C3-style reference must point at a filled grid cell
(range ends are checked; cells inside a range may be empty). Run: python3 check_live.py 1"""
import importlib
import re
import sys

sys.path[:0] = ["..", "."]
w = sys.argv[1] if len(sys.argv) > 1 else "1"
importlib.import_module(f"w{w}")
mod = importlib.import_module(f"i{w}")
bad = 0
for code, spec in mod.LIVE.items():
    for k, lv in enumerate(spec.get("live") or []):
        filled = {}
        for gi, row in enumerate(lv.get("grid") or [], 1):
            for cj, cell in enumerate(row):
                if cell is None:
                    continue
                if not isinstance(cell, dict):
                    cell = dict(v=cell)
                col = chr(66 + cj)
                filled[f"{col}{gi}"] = cell.get("role", "cell")
                for x in range(1, cell.get("span", 1)):
                    filled[f"{chr(66 + cj + x)}{gi}"] = "merged"
                for x in range(1, cell.get("across", 1)):        # Center Across Selection: real, separate cells
                    filled[f"{chr(66 + cj + x)}{gi}"] = "across"
        texts = []
        for row in lv.get("grid") or []:
            for cell in row:
                if isinstance(cell, dict) and isinstance(cell.get("v"), str) and cell["v"].startswith("="):
                    texts.append(cell["v"])
        texts += [a for st in lv.get("steps") or [] for a in st]
        texts += [r for r, _ in lv.get("dv") or []] + [r for r, _, _ in lv.get("cf") or []] + [f for _, f, _ in lv.get("cf") or []]
        if isinstance(lv.get("reset"), str):
            texts.append(lv["reset"])
        for t in texts:
            for m in re.finditer(r"@\$?([A-Z]{1,2})\$?(\d+)", t):
                ref = m.group(1) + m.group(2)
                if ref in (lv.get("ok_empty") or []):          # deliberately empty (e.g. a reference that slid)
                    continue
                if ref not in filled:
                    print(f"{code} block {k}: @{ref} is empty  <- {t[:90]}")
                    bad += 1
                elif filled[ref] == "merged":
                    print(f"{code} block {k}: @{ref} is inside a merged cell  <- {t[:90]}")
                    bad += 1
print(f"{bad} problems in {sum(len(s.get('live') or []) for s in mod.LIVE.values())} blocks")
