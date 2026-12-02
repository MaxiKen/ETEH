"""Compare two xlsx files by content: sheet names/order, every cell value or formula, merges, validations, tables.

    python3 _build/rev/xlsx_same.py OLD.xlsx NEW.xlsx [--max N]
Prints the differences (first N) and a one-line verdict.
"""
import sys
import zipfile

import openpyxl


def dump(p):
    wb = openpyxl.load_workbook(p)
    out = {"__sheets__": wb.sheetnames}
    for ws in wb.worksheets:
        cells = {}
        for row in ws.iter_rows():
            for c in row:
                if c.value is not None:
                    v = c.value
                    if hasattr(v, "text") and hasattr(v, "ref"):      # dynamic-array formula: compare its text
                        v = f"{{{v.ref}}}{v.text}"
                    cells[c.coordinate] = v
        out[ws.title] = dict(cells=cells, merges=sorted(str(m) for m in ws.merged_cells.ranges),
                             dv=sorted((str(d.sqref), d.formula1) for d in ws.data_validations.dataValidation),
                             tables=sorted((t.name, t.ref) for t in ws.tables.values()))
    z = zipfile.ZipFile(p)
    out["__charts__"] = sorted(n for n in z.namelist() if n.startswith("xl/charts/chart"))
    return out


def main(a, b, mx=40):
    A, B = dump(a), dump(b)
    diffs = []
    if A["__sheets__"] != B["__sheets__"]:
        diffs.append(f"sheets {A['__sheets__']} -> {B['__sheets__']}")
    if A["__charts__"] != B["__charts__"]:
        diffs.append(f"charts {len(A['__charts__'])} -> {len(B['__charts__'])}")
    for s in A["__sheets__"]:
        if s not in B:
            continue
        x, y = A[s], B[s]
        for k in ("merges", "dv", "tables"):
            if x[k] != y[k]:
                diffs.append(f"{s}: {k} differ ({len(x[k])} vs {len(y[k])})")
        keys = sorted(set(x["cells"]) | set(y["cells"]), key=lambda c: (len(c), c))
        for c in keys:
            u, v = x["cells"].get(c), y["cells"].get(c)
            if u != v and not (isinstance(u, float) and isinstance(v, float) and abs(u - v) < 1e-9):
                diffs.append(f"{s}!{c}: {str(u)[:70]!r} -> {str(v)[:70]!r}")
    for d in diffs[:mx]:
        print("  " + d)
    print(f"{len(diffs)} differences")
    return diffs


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 40
    if "--max" in sys.argv:
        args.remove(str(mx))
    main(args[0], args[1], mx)
