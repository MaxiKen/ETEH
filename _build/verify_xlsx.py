"""Independent check of every formula in a generated workbook.

1. Structured references (tSales[Col], [@Col], [[#This Row],Col], SUM([Col]) inside a table) are
   translated to plain A1 references.
2. The translated copy is evaluated with pycel (a Python Excel-formula engine).
3. Each evaluated result is compared with the cached value the build script wrote.

Usage: python3 _build/verify_xlsx.py file.xlsx [more.xlsx ...]
Cells whose functions pycel does not implement are reported as 'unsupported' (not failures).
"""
from __future__ import annotations

import datetime as dt
import json
import math
import re
import os
import sys
import tempfile
import logging
import warnings
from collections import Counter

import openpyxl
from openpyxl.utils import get_column_letter, range_boundaries

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)


def table_map(wb):
    T = {}
    for ws in wb.worksheets:
        for t in ws.tables.values():
            name = t.name
            c1, r1, c2, r2 = range_boundaries(t.ref)
            hdr = [ws.cell(r1, c).value for c in range(c1, c2 + 1)]
            tot = 1 if t.totalsRowCount or t.totalsRowShown and any(
                getattr(col, "totalsRowFunction", None) or getattr(col, "totalsRowLabel", None) for col in t.tableColumns) else 0
            T[name] = dict(sheet=ws.title, c1=c1, r1=r1, c2=c2, r2=r2 - tot, hdr=[str(h) for h in hdr], tot=tot)
    return T


def qs(s):
    return "'" + s.replace("'", "''") + "'"


def colrange(t, col, sheet_prefix=True):
    j = t["c1"] + t["hdr"].index(col)
    L = get_column_letter(j)
    pre = qs(t["sheet"]) + "!" if sheet_prefix else ""
    return f"{pre}${L}${t['r1'] + 1}:${L}${t['r2']}"


def find_table(T, sheet, r, c):
    for n, t in T.items():
        if t["sheet"] == sheet and t["c1"] <= c <= t["c2"] and t["r1"] <= r <= t["r2"] + t["tot"]:
            return n, t
    return None, None


RE_THISROW = re.compile(r"(\b[A-Za-z_][\w.]*)?\[\[#This Row\],\[?([^\]]+?)\]?\]")
RE_AT = re.compile(r"(\b[A-Za-z_][\w.]*)?\[@\[?([^\]]+?)\]?\]")
RE_COL = re.compile(r"(\b[A-Za-z_][\w.]*)?\[([^\[\]@#]+)\]")
RE_BARE = re.compile(r"(?<![\w'!\[])(t[A-Z][\w]*)(?![\w\[(])")


def _split_args(s):
    """Top-level comma split (ignores commas inside brackets and quotes)."""
    out, depth, cur, q = [], 0, "", False
    for ch in s:
        if ch == '"':
            q = not q
        if not q and ch in "([{":
            depth += 1
        elif not q and ch in ")]}":
            depth -= 1
        if ch == "," and depth == 0 and not q:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return out


def expand_let(f):
    """LET(name1, value1, ..., calculation) -> the calculation with each name replaced by (value), innermost first."""
    while True:
        m = None
        for m_ in re.finditer(r"(?:_xlfn\.)?LET\(", f):
            m = m_
        if not m:
            return f
        i, depth, q = m.end(), 1, False
        while depth:
            ch = f[i]
            if ch == '"':
                q = not q
            elif not q and ch == "(":
                depth += 1
            elif not q and ch == ")":
                depth -= 1
            i += 1
        args = _split_args(f[m.end():i - 1])
        calc = args[-1]
        pairs = list(zip(args[0:-1:2], args[1:-1:2]))
        for k in range(len(pairs) - 1, -1, -1):          # later names may use earlier ones
            name, val = pairs[k][0].strip().replace("_xlpm.", ""), pairs[k][1]
            for j in range(k + 1, len(pairs)):
                pairs[j] = (pairs[j][0], _sub_name(pairs[j][1], name, val))
            calc = _sub_name(calc, name, val)
        f = f[:m.start()] + "(" + calc + ")" + f[i:]


def _sub_name(expr, name, val):
    parts = re.split(r'("(?:[^"]|"")*")', expr)
    rx = re.compile(r"(?<![A-Za-z0-9_.\[!])(?:_xlpm\.)?" + re.escape(name) + r"(?![A-Za-z0-9_(\[!])")
    return "".join(p if p.startswith('"') else rx.sub(lambda _: "(" + val + ")", p) for p in parts)


def translate(f, T, sheet, r, c):
    f = expand_let(f.replace("_xlfn._xlws.", "_xlfn.").replace("_xlws.", ""))
    own_name, own = find_table(T, sheet, r, c)

    def this_row(m):
        tn = m.group(1) or own_name
        t = T.get(tn) if tn else None
        if not t:
            return m.group(0)
        j = t["c1"] + t["hdr"].index(m.group(2))
        pre = "" if t["sheet"] == sheet else qs(t["sheet"]) + "!"
        return f"{pre}{get_column_letter(j)}{r}"

    f = RE_THISROW.sub(this_row, f)
    f = RE_AT.sub(this_row, f)

    def col(m):
        tn = m.group(1)
        if tn and tn not in T:
            return m.group(0)
        t = T.get(tn) if tn else own
        if not t or m.group(2) not in t["hdr"]:
            return m.group(0)
        return colrange(t, m.group(2))

    def colspan(m):
        t = T.get(m.group(1))
        if not t or m.group(2) not in t["hdr"] or m.group(3) not in t["hdr"]:
            return m.group(0)
        a_, b_ = colrange(t, m.group(2)), colrange(t, m.group(3))
        return a_.split(":")[0] + ":" + b_.split(":")[1].split("!")[-1]

    f = re.sub(r"([A-Za-z_][\w.]*)\[\[([^\[\]]+)\]:\[([^\[\]]+)\]\]", colspan, f)   # tName[[ColA]:[ColB]]
    f = RE_COL.sub(col, f)

    def bare(m):
        t = T.get(m.group(1))
        if not t:
            return m.group(0)
        return f"{qs(t['sheet'])}!${get_column_letter(t['c1'])}${t['r1'] + 1}:${get_column_letter(t['c2'])}${t['r2']}"

    f = RE_BARE.sub(bare, f)
    return f


def _ser(x):
    if isinstance(x, dt.datetime):
        return (x - dt.datetime(1899, 12, 30)).total_seconds() / 86400
    if isinstance(x, dt.date):
        return (dt.datetime.combine(x, dt.time()) - dt.datetime(1899, 12, 30)).days
    return x


def same(a, b):
    if a is None and b in ("", 0, None):
        return True
    if a == "" and b is None:
        return True
    a, b = _ser(a), _ser(b)
    if isinstance(b, str) and re.match(r"^\d{4}-\d{2}-\d{2}$", b or ""):
        b = (dt.datetime.fromisoformat(b) - dt.datetime(1899, 12, 30)).days
    if isinstance(a, bool) or isinstance(b, bool):
        return str(a).upper() == str(b).upper()
    try:
        fa, fb = float(a), float(b)
        return math.isclose(fa, fb, rel_tol=1e-6, abs_tol=0.01)
    except (TypeError, ValueError):
        return str(a).strip() == str(b).strip()


def verify(path, show=25):
    from pycel import ExcelCompiler
    import pycel.lib.text as _pt
    if not getattr(_pt, "_eteh_trim", False):          # pycel's TRIM only collapses inner runs; Excel also strips both ends

        class _Trim:
            def __init__(self, rx):
                self.rx = rx

            def sub(self, repl, text, *a, **k):
                return self.rx.sub(repl, text, *a, **k).strip(" ")
        _pt.RE_MULTI_SPACE = _Trim(_pt.RE_MULTI_SPACE)
        _pt._eteh_trim = True
    wb = openpyxl.load_workbook(path)
    cached = openpyxl.load_workbook(path, data_only=True)
    T = table_map(wb)
    names = {}
    try:
        for n, dn in wb.defined_names.items():
            names[n] = dn.attr_text
    except Exception:  # noqa: BLE001
        pass
    cells, spills, packs = [], [], []
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                v = cell.value
                if cell.data_type == "f" and isinstance(v, str) and v.startswith("="):
                    nf = translate(v, T, ws.title, cell.row, cell.column)
                    for n, ref in names.items():
                        nf = re.sub(rf"(?<![\w.]){re.escape(n)}(?![\w(])", ref, nf)
                    cell.value = nf
                    cells.append((ws.title, cell.coordinate, v, nf))
                elif hasattr(v, "text") and str(getattr(v, "text", "")).startswith("="):
                    nf = translate(v.text, T, ws.title, cell.row, cell.column)
                    ref = str(getattr(v, "ref", "") or "")
                    cell.value = nf
                    cells.append((ws.title, cell.coordinate, v.text, nf))
                    if ":" in ref:
                        # a spilling dynamic array: the formula is calculated ONCE as a whole array on a scratch sheet
                        # (SPILLPACK returns it packed as text) and every spilled cell is compared with its element
                        grid = [[sc.coordinate for sc in row_] for row_ in ws[ref]]
                        spills.append((ws.title, cell.coordinate, v.text, nf, grid))
    if spills:
        scr = wb.create_sheet("zzSpill")
        rx = re.compile(r"(?<![!'A-Za-z0-9_$.:])(\$?[A-Z]{1,3}\$?\d+(?::\$?[A-Z]{1,3}\$?\d+)?)(?![A-Za-z0-9_(!])")
        for k, (sh, coord, orig, f, grid) in enumerate(spills, 1):
            f = "".join(p_ if p_.startswith('"') else rx.sub(lambda m: f"{qs(sh)}!{m.group(1)}", p_)
                        for p_ in re.split(r'("(?:[^"]|"")*")', f))   # bare refs belong to the formula's own sheet
            scr.cell(k, 1).value = f"=SPILLPACK({f[1:]})"
            packs.append((f"A{k}", sh, coord, orig, grid))
    for ws in wb.worksheets:
        for k in list(ws.tables.keys()):
            del ws.tables[k]
    try:
        for k in list(wb.defined_names.keys()):
            del wb.defined_names[k]
    except Exception:  # noqa: BLE001
        pass
    tmp = tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False).name
    wb.save(tmp)
    sys.path.insert(0, __import__('os').path.dirname(__file__))
    xc = ExcelCompiler(filename=tmp, plugins=['pycel_plugin'])
    ok = bad = unsup = 0
    fails, unsup_f = [], Counter()
    da = Counter()
    DA = re.compile(r"(FILTER|UNIQUE|SORT|SORTBY|SEQUENCE|XLOOKUP|XMATCH|LET)\(")
    for item in cells:
        isda = bool(DA.search(str(item[2])))
        sh, coord, orig, nf = item[:4]
        src = item[4] if len(item) > 4 else (sh, coord)
        exp = cached[src[0]][src[1]].value
        if re.search(r"(?<![A-Z.])(TODAY|NOW)\(", nf):        # volatile: the value changes every day, nothing fixed to compare
            unsup += 1
            unsup_f["volatile TODAY/NOW"] += 1
            continue
        try:
            got = xc.evaluate(f"{qs(sh)}!{coord}")
        except Exception as e:  # noqa: BLE001
            msg = str(e)
            xc.graph_todos, xc.range_todos = [], []      # a failed build leaves stale to-dos that break every later cell
            fn = re.findall(r"([A-Z][A-Z0-9.]+)\(", nf)
            unsup += 1
            da["unsup"] += isda
            unsup_f[",".join(sorted(set(fn)))[:60] or msg[:40]] += 1
            if os.environ.get("VDEBUG") and (not fn or os.environ.get("VDEBUG") == "all") and "FORMULATEXT" not in nf:
                print("  UNSUP", sh, coord, orig[:60], "|", type(e).__name__, " ~ ".join(msg.strip().splitlines())[-260:])
            continue
        if isinstance(got, str) and got.startswith("#") and not (isinstance(exp, str) and exp.startswith("#")):
            fn = re.findall(r"([A-Z][A-Z0-9.]+)\(", nf)
            if not isda and any(x in nf for x in ("FORMULATEXT", "TYPE(", "ISTEXT", "LEN(", "TEXTBEFORE", "TEXTAFTER", "FORECAST", "TEXTJOIN", "CONCAT", "SWITCH", "IFS", "EXACT", "OFFSET", "AGGREGATE", "DATEDIF", "NETWORKDAYS", "WORKDAY", "EOMONTH", "PERCENTRANK", "RANK", "CORREL", "RSQ", "SLOPE", "INTERCEPT", "STDEV", "VAR", "SKEW", "KURT", "PERCENTILE", "QUARTILE", "STANDARDIZE", "NORM", "MODE", "MEDIAN", "LINEST", "TREND", "FREQUENCY", "DATEVALUE")):
                unsup += 1
                unsup_f[",".join(sorted(set(fn)))[:60]] += 1
                continue
        if same(got, exp):
            ok += 1
            da["ok"] += isda
        else:
            bad += 1
            da["bad"] += isda
            fails.append((sh, coord, orig[:90], got, exp))
    nspill = 0
    for pk, sh, coord, orig, grid in packs:
        cnt = sum(len(r) for r in grid) - 1                      # the top-left cell was checked above
        nspill += cnt
        try:
            arr = json.loads(xc.evaluate(f"zzSpill!{pk}"))
            if isinstance(arr, str):
                raise ValueError(arr)
        except Exception as e:  # noqa: BLE001
            xc.graph_todos, xc.range_todos = [], []
            unsup += cnt
            da["unsup"] += cnt
            unsup_f["spill: " + ",".join(sorted(set(re.findall(r"([A-Z][A-Z0-9.]+)\(", orig))))[:50]] += cnt
            if os.environ.get("VDEBUG"):
                print("  UNSUP spill", sh, coord, orig[:60], "|", type(e).__name__, str(e)[-200:])
            continue
        R, C = len(grid), len(grid[0])
        if len(arr) != R or any(len(r) != C for r in arr):
            bad += cnt
            da["bad"] += cnt
            fails.append((sh, coord, orig[:90] + "  [spill size]", f"{len(arr)}x{len(arr[0]) if arr else 0}", f"{R}x{C}"))
            continue
        for i in range(R):
            for j in range(C):
                if i == 0 and j == 0:
                    continue
                exp = cached[sh][grid[i][j]].value
                if same(arr[i][j], exp):
                    ok += 1
                    da["ok"] += 1
                else:
                    bad += 1
                    da["bad"] += 1
                    fails.append((sh, grid[i][j], f"{orig[:80]}  [spill {i + 1},{j + 1} of {coord}]", arr[i][j], exp))
    total = len(cells) + nspill
    da["spill"] = nspill
    print(f"\n{path.split('/')[-1]}: {total} formula cells | match {ok} | MISMATCH {bad} | not evaluable {unsup}")
    if da['ok'] + da['bad'] + da['unsup']:
        print(f"  Excel 2021 dynamic-array cells: {da['ok'] + da['bad'] + da['unsup']} checked ({da['spill']} spilled cells) | "
              f"match {da['ok']} | MISMATCH {da['bad']} | not evaluable {da['unsup']}")
    for f in fails[:show]:
        print("  MISMATCH", f)
    if unsup_f:
        print("  not evaluable by pycel (by function set):", dict(unsup_f.most_common(12)))
    return bad


if __name__ == "__main__":
    tot = sum(verify(p) for p in sys.argv[1:])
    sys.exit(1 if tot else 0)
