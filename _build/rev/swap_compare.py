"""Check a rebuilt workbook against the pre-swap one: apply the 1.7 <-> 1.8 swap to every old cell and compare.

    python3 _build/rev/swap_compare.py OLD.xlsx NEW.xlsx [--max N]

Sheets are matched by name after the swap ('1.7 Formulas & Functions' -> '1.8 Formulas & Functions'). Cells are
compared by position, except Solutions and Start_Here, which are compared as ordered lists of rows (their rows move
because the two module blocks change places). Prints the differences that the swap does not explain.
"""
import re
import sys

import openpyxl

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from swap_17_18 import NAMES  # noqa: E402

SHEET = {"1.7 Formulas & Functions": "1.8 Formulas & Functions", "1.8 Excel Tables": "1.7 Excel Tables"}
CODE = re.compile(r"(?<![\d.,₦$£€])1\.([78])(?![\d%])")
NAME = re.compile(r"\b(" + "|".join(NAMES) + r")\b")


SOLREF = re.compile(r"Solutions!\$([A-Z])\$\d+")


def norm(v):
    """Answer checks point at Solutions rows, which move when the module blocks change places."""
    if hasattr(v, "text") and hasattr(v, "ref"):          # dynamic-array formula object
        v = f"{{{v.ref}}}{v.text}"
    return SOLREF.sub(r"Solutions!$\1$#", v) if isinstance(v, str) else v


def sw(v):
    v = norm(v)
    if not isinstance(v, str):
        return v
    v = CODE.sub(lambda m: "1." + ("8" if m.group(1) == "7" else "7"), v)
    return NAME.sub(lambda m: NAMES[m.group(1)], v)


def rows(ws, f=lambda v: v):
    out = []
    for row in ws.iter_rows():
        t = tuple(f(c.value) for c in row if c.value is not None)
        if t:
            out.append(t)
    return out


def main(a, b, mx):
    A, B = openpyxl.load_workbook(a), openpyxl.load_workbook(b)
    diffs = []
    exp = [SHEET.get(s, s) for s in A.sheetnames]
    if sorted(exp) != sorted(B.sheetnames):
        diffs.append(f"sheet names {exp} vs {B.sheetnames}")
    for s in A.sheetnames:
        t = SHEET.get(s, s)
        if t not in B.sheetnames:
            continue
        x, y = A[s], B[t]
        if s in ("Solutions", "Start_Here"):
            ra, rb = sorted(rows(x, sw), key=str), sorted(rows(y), key=str)
            extra_a = [r for r in ra if r not in rb]
            extra_b = [r for r in rb if r not in ra]
            for r in extra_a[:mx]:
                diffs.append(f"{t}: only before: {str(r)[:160]}")
            for r in extra_b[:mx]:
                diffs.append(f"{t}: only after:  {str(r)[:160]}")
            continue
        cells = {}
        for row in x.iter_rows():
            for c in row:
                if c.value is not None:
                    cells[c.coordinate] = [sw(c.value), None]
        for row in y.iter_rows():
            for c in row:
                if c.value is not None:
                    cells.setdefault(c.coordinate, [None, None])[1] = norm(c.value)
        for k, (u, v) in cells.items():
            if u != v and not (isinstance(u, float) and isinstance(v, float) and abs(u - v) < 1e-9):
                if isinstance(u, str) and isinstance(v, str):
                    i = next((n for n, (p, q) in enumerate(zip(u, v)) if p != q), min(len(u), len(v)))
                    u, v = u[max(0, i - 40):i + 60], v[max(0, i - 40):i + 60]
                diffs.append(f"{t}!{k}: {str(u)[:100]!r} -> {str(v)[:100]!r}")
    for d in diffs[:mx * 3]:
        print("  " + d)
    print(f"{len(diffs)} differences not explained by the swap")


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    mx = 15
    if "--max" in sys.argv:
        mx = int(sys.argv[sys.argv.index("--max") + 1])
        args.remove(str(mx))
    main(args[0], args[1], mx)
