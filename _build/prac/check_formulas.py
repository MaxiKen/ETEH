"""Strict formula check of .xlsx files, reading every formula exactly as stored in the XML (what Excel parses on open).

Covers cell formulas (plain, array, dynamic, shared), conditional-format and data-validation formulas, defined names and
chart series references. Flags what makes Excel 2021 say "We found a problem with some content" and remove formulas,
and what makes a formula show #NAME?:

  * tokenizer failure, unbalanced parentheses/braces, formula longer than 8,192 characters, nesting deeper than 64
  * a text literal longer than 255 characters (Excel's limit inside a formula)
  * a function Excel does not know, a future function stored without its _xlfn. prefix, a function Excel 2021 lacks
  * the wrong number of arguments for a function (too few, too many, wrong pairing for COUNTIFS/SUMIFS/IFS/LET)
  * LET names without the _xlpm. prefix
  * '@' or a spill '#' left in the stored text (must be stored as _xlfn.SINGLE / _xlfn.ANCHORARRAY)
  * array constants that hold anything but constants, or ragged rows
  * cell references outside the sheet (column > XFD, row > 1,048,576, row 0)
  * sheet names that need quotes but have none; references to missing sheets
  * names that are neither a defined name, a table, nor a LET name (#NAME?)
  * structured references to missing tables / columns; column names needing the ' escape

    python3 check_formulas.py file.xlsx [...]      exit code 1 when any problem is found
"""
from __future__ import annotations

import html
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from openpyxl.formula.tokenizer import Token, Tokenizer

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}

# name: (min args, max args, rule)   rule: None | "pairs" (even) | "odd" (1 + pairs) | "let"
F = {
    "ABS": (1, 1), "AND": (1, 255), "AVERAGE": (1, 255), "AVERAGEA": (1, 255), "AVERAGEIF": (2, 3), "AVERAGEIFS": (3, 255, "odd"),
    "CEILING": (2, 2), "CELL": (1, 2), "CHAR": (1, 1), "CHOOSE": (2, 255), "CLEAN": (1, 1), "CODE": (1, 1), "COLUMN": (0, 1),
    "COLUMNS": (1, 1), "CONCATENATE": (1, 255), "CORREL": (2, 2), "COUNT": (1, 255), "COUNTA": (1, 255), "COUNTBLANK": (1, 1),
    "COUNTIF": (2, 2), "COUNTIFS": (2, 254, "pairs"), "DATE": (3, 3), "DATEDIF": (3, 3), "DATEVALUE": (1, 1), "DAY": (1, 1),
    "DEVSQ": (1, 255), "EDATE": (2, 2), "EOMONTH": (2, 2), "ERROR.TYPE": (1, 1), "EXACT": (2, 2), "EXP": (1, 1), "FIND": (2, 3),
    "FLOOR": (2, 2), "FORECAST": (3, 3), "FREQUENCY": (2, 2), "HLOOKUP": (3, 4), "HOUR": (1, 1), "HYPERLINK": (1, 2), "IF": (2, 3),
    "IFERROR": (2, 2), "IFNA": (2, 2), "INDEX": (2, 4), "INDIRECT": (1, 2), "INT": (1, 1), "INTERCEPT": (2, 2), "ISBLANK": (1, 1),
    "ISERR": (1, 1), "ISERROR": (1, 1), "ISEVEN": (1, 1), "ISLOGICAL": (1, 1), "ISNA": (1, 1), "ISNONTEXT": (1, 1), "ISNUMBER": (1, 1),
    "ISODD": (1, 1), "ISREF": (1, 1), "ISTEXT": (1, 1), "KURT": (1, 255), "LARGE": (2, 2), "LEFT": (1, 2), "LEN": (1, 1), "LN": (1, 1),
    "LOG": (1, 2), "LOG10": (1, 1), "LOOKUP": (2, 3), "LOWER": (1, 1), "MATCH": (2, 3), "MAX": (1, 255), "MAXA": (1, 255), "MEDIAN": (1, 255),
    "MID": (3, 3), "MIN": (1, 255), "MINA": (1, 255), "MINUTE": (1, 1), "MMULT": (2, 2), "MOD": (2, 2), "MODE": (1, 255), "MONTH": (1, 1),
    "N": (1, 1), "NA": (0, 0), "NETWORKDAYS": (2, 3), "NOT": (1, 1), "NOW": (0, 0), "NPV": (2, 255), "OFFSET": (3, 5), "OR": (1, 255),
    "PERCENTILE": (2, 2), "PERCENTRANK": (2, 3), "PI": (0, 0), "PMT": (3, 5), "POWER": (2, 2), "PRODUCT": (1, 255), "PROPER": (1, 1),
    "QUARTILE": (2, 2), "RAND": (0, 0), "RANDBETWEEN": (2, 2), "RANK": (2, 3), "REPLACE": (4, 4), "REPT": (2, 2), "RIGHT": (1, 2),
    "ROUND": (2, 2), "ROUNDDOWN": (2, 2), "ROUNDUP": (2, 2), "ROW": (0, 1), "ROWS": (1, 1), "RSQ": (2, 2), "SEARCH": (2, 3),
    "SECOND": (1, 1), "SIGN": (1, 1), "SKEW": (1, 255), "SLOPE": (2, 2), "SMALL": (2, 2), "SQRT": (1, 1), "STANDARDIZE": (3, 3),
    "STDEV": (1, 255), "STDEVP": (1, 255), "STEYX": (2, 2), "SUBSTITUTE": (3, 4), "SUBTOTAL": (2, 255), "SUM": (1, 255),
    "SUMIF": (2, 3), "SUMIFS": (3, 255, "odd"), "SUMPRODUCT": (1, 255), "SUMSQ": (1, 255), "T": (1, 1), "TEXT": (2, 2),
    "TIME": (3, 3), "TIMEVALUE": (1, 1), "TODAY": (0, 0), "TRANSPOSE": (1, 1), "TREND": (1, 4), "TRIM": (1, 1), "TRUE": (0, 0),
    "FALSE": (0, 0), "TRUNC": (1, 2), "TYPE": (1, 1), "UPPER": (1, 1), "VALUE": (1, 1), "VAR": (1, 255), "VARP": (1, 255),
    "VLOOKUP": (3, 4), "WEEKDAY": (1, 2), "WEEKNUM": (1, 2), "WORKDAY": (2, 3), "YEAR": (1, 1), "GROWTH": (1, 4), "LINEST": (1, 4),
    "AREAS": (1, 1), "ADDRESS": (2, 5), "NORMDIST": (4, 4), "NORMINV": (3, 3), "NORMSDIST": (1, 1), "NORMSINV": (1, 1),
    "AVEDEV": (1, 255), "GEOMEAN": (1, 255), "HARMEAN": (1, 255), "TRIMMEAN": (2, 2), "FIXED": (1, 3), "DOLLAR": (1, 2),
    "HEX2DEC": (1, 1), "DEC2HEX": (1, 2), "BIN2DEC": (1, 1), "DEC2BIN": (1, 2), "OCT2DEC": (1, 1), "DEC2OCT": (1, 2),
}
# future functions: stored as _xlfn.NAME (FILTER/SORT as _xlfn._xlws.NAME); value = (min, max, rule)
FX = {
    "CONCAT": (1, 254), "FORECAST.ETS": (3, 6), "FORECAST.ETS.CONFINT": (3, 7), "FORECAST.ETS.SEASONALITY": (2, 4),
    "FORECAST.LINEAR": (3, 3), "FORMULATEXT": (1, 1), "IFS": (2, 254, "pairs"), "ISFORMULA": (1, 1), "LET": (3, 253, "let"),
    "MAXIFS": (3, 253, "odd"), "MINIFS": (3, 253, "odd"), "MODE.SNGL": (1, 254), "MODE.MULT": (1, 254), "NORM.DIST": (4, 4),
    "NORM.INV": (3, 3), "NORM.S.DIST": (2, 2), "NORM.S.INV": (1, 1), "PERCENTILE.INC": (2, 2), "PERCENTILE.EXC": (2, 2),
    "PERCENTRANK.INC": (2, 3), "PERCENTRANK.EXC": (2, 3), "QUARTILE.INC": (2, 2), "QUARTILE.EXC": (2, 2), "RANK.EQ": (2, 3),
    "RANK.AVG": (2, 3), "SEQUENCE": (1, 4), "SHEETS": (0, 1), "SHEET": (0, 1), "SORTBY": (2, 253), "STDEV.P": (1, 254),
    "STDEV.S": (1, 254), "TEXTJOIN": (3, 252), "UNIQUE": (1, 3), "VAR.S": (1, 254), "VAR.P": (1, 254), "XLOOKUP": (3, 6),
    "XMATCH": (2, 4), "FILTER": (2, 3), "SORT": (1, 4), "RANDARRAY": (0, 5), "SWITCH": (3, 254), "XOR": (1, 254),
    "IFNA": (2, 2), "DAYS": (2, 2), "AGGREGATE": (3, 255), "CEILING.MATH": (1, 3), "FLOOR.MATH": (1, 3), "COVARIANCE.S": (2, 2),
    "COVARIANCE.P": (2, 2), "T.TEST": (4, 4), "CHISQ.TEST": (2, 2), "NETWORKDAYS.INTL": (2, 4), "WORKDAY.INTL": (2, 4),
    "SINGLE": (1, 1), "ANCHORARRAY": (1, 1),
}
XLWS = {"FILTER", "SORT"}
NOT_2021 = {"LAMBDA", "TEXTSPLIT", "TEXTBEFORE", "TEXTAFTER", "VSTACK", "HSTACK", "TAKE", "DROP", "CHOOSECOLS", "CHOOSEROWS",
            "TOCOL", "TOROW", "WRAPROWS", "WRAPCOLS", "EXPAND", "MAP", "REDUCE", "SCAN", "BYROW", "BYCOL", "MAKEARRAY", "ISOMITTED",
            "ARRAYTOTEXT", "VALUETOTEXT", "IMAGE", "GROUPBY", "PIVOTBY", "PERCENTOF", "REGEXTEST", "REGEXEXTRACT", "REGEXREPLACE",
            "TRIMRANGE"}
CELL = re.compile(r"^\$?([A-Z]{1,3})\$?(\d+)$")
COLR = re.compile(r"^\$?([A-Z]{1,3}):\$?([A-Z]{1,3})$")
ROWR = re.compile(r"^\$?(\d+):\$?(\d+)$")
TABLE = re.compile(r"^([A-Za-z_\\][\w.]*)(\[.*\])$")
NEEDS_QUOTE = re.compile(r"[^A-Za-z0-9_.]|^\d|^[A-Za-z]{1,3}\d+$|^R\d*C\d*$", re.I)


def col_n(c):
    n = 0
    for ch in c:
        n = n * 26 + ord(ch) - 64
    return n


class Ctx:
    def __init__(self, sheets, tables, names):
        self.sheets, self.tables, self.names = sheets, tables, names


def check(f, ctx, where, dv_cf=False, home=None):
    """Return a list of problems for one stored formula (no leading '=')."""
    out = []
    if len(f) > 8192:
        out.append("formula longer than 8,192 characters")
    try:
        toks = Tokenizer("=" + f).items
    except Exception as e:  # noqa: BLE001
        return [f"tokenizer error {e}"]
    stack, depth, maxdepth, let_names = [], 0, 0, set()
    for i, t in enumerate(toks):
        if t.type == Token.OPERAND and t.subtype == Token.TEXT:
            body = t.value[1:-1].replace('""', '"')
            if len(body) > 255:
                out.append(f"text literal of {len(body)} characters (Excel allows 255): {body[:50]}…")
        if t.type == Token.FUNC and t.subtype == Token.OPEN:
            raw = t.value[:-1]
            up = raw.upper()
            depth += 1
            maxdepth = max(maxdepth, depth)
            if up.startswith(":"):
                up = up[1:]
            base = up
            if base.startswith("_XLFN._XLWS."):
                base = base[12:]
                if base not in XLWS:
                    out.append(f"{raw}: _xlws. prefix on a function that does not take it")
            elif base.startswith("_XLFN."):
                base = base[6:]
                if base in XLWS:
                    out.append(f"{raw}: {base} must be stored as _xlfn._xlws.{base}")
                elif base not in FX and base not in NOT_2021:
                    out.append(f"{raw}: _xlfn. prefix on a function that does not take it")
            elif base in FX:
                out.append(f"{raw}: future function stored without the _xlfn. prefix (#NAME? in Excel)")
            elif base.startswith("_XLWS."):
                out.append(f"{raw}: _xlws. without _xlfn.")
            if base in NOT_2021:
                out.append(f"{raw}: not available in Excel 2021")
            elif base not in F and base not in FX:
                out.append(f"{raw}: unknown function")
            stack.append([base, 0, False, i])     # name, commas, has_content
            continue
        if t.type == Token.ARRAY and t.subtype == Token.OPEN:
            if stack:
                stack[-1][2] = True
            stack.append(["{", 0, False, i])
            continue
        if t.type == Token.ARRAY and t.subtype == Token.CLOSE:
            if not stack or stack[-1][0] != "{":
                out.append("unbalanced '}'")
            else:
                stack.pop()
            continue
        if t.type == Token.PAREN and t.subtype == Token.OPEN:
            stack.append(["(", 0, False, i])
            depth += 1
            maxdepth = max(maxdepth, depth)
            continue
        if t.type in (Token.FUNC, Token.PAREN) and t.subtype == Token.CLOSE:
            if not stack:
                out.append("unbalanced ')'")
                continue
            name, commas, content, _ = stack.pop()
            depth -= 1
            if name != "(":
                n = 0 if (commas == 0 and not content) else commas + 1
                spec = F.get(name) or FX.get(name)
                if spec:
                    lo, hi = spec[0], spec[1]
                    rule = spec[2] if len(spec) > 2 else None
                    if n < lo or n > hi:
                        out.append(f"{name} has {n} argument(s); Excel needs {lo}" + (f" to {hi}" if hi != lo else ""))
                    elif rule == "pairs" and n % 2:
                        out.append(f"{name} needs pairs of arguments; got {n}")
                    elif rule in ("odd", "let") and n % 2 == 0:
                        out.append(f"{name} needs an odd number of arguments; got {n}")
            if stack:
                stack[-1][2] = True
            continue
        if t.type == Token.SEP and t.subtype == Token.ARG:
            if stack:
                stack[-1][1] += 1
            continue
        if stack and t.type != Token.WSPACE:
            stack[-1][2] = True
        if t.type == Token.OPERAND and t.subtype == Token.RANGE:
            v = t.value
            # LET name position: first, third, ... argument of LET
            if stack and stack[-1][0] == "LET" and stack[-1][1] % 2 == 0 and not stack[-1][2] is False:
                pass
            if "#" in v and not ("[" in v) and not v.startswith("#"):
                out.append(f"spill operator left in stored text: {v}")
            sheet, ref = None, v
            m = re.match(r"^(?:'((?:[^']|'')+)'|([^'!\[\]]+))!(.+)$", v)
            if m:
                sheet = (m.group(1) or m.group(2))
                ref = m.group(3)
                if m.group(2) and NEEDS_QUOTE.search(m.group(2)):
                    out.append(f"sheet name needs quotes: {v}")
                sname = sheet.replace("''", "'")
                if sname.lower() not in ctx.sheets:
                    out.append(f"reference to missing sheet {sname!r}")
            if ref.startswith("@") or "@" in ref.split("[")[0]:
                out.append(f"'@' left in stored text: {v}")
                continue
            parts = ref.split(":")
            ok = True
            for p in parts:
                mc = CELL.match(p)
                if mc:
                    if col_n(mc.group(1)) > 16384 or not (1 <= int(mc.group(2)) <= 1048576):
                        out.append(f"reference outside the sheet: {v}")
                    continue
                ok = False
            if ok:
                continue
            if COLR.match(ref) or ROWR.match(ref):
                continue
            mt = TABLE.match(ref)
            if not mt and ref.startswith("[") and home:     # unqualified ref inside its own table (calculated column)
                mt = TABLE.match(home + ref)
            if mt:
                tn = mt.group(1)
                if tn.lower() not in ctx.tables:
                    out.append(f"unknown table {tn}")
                    continue
                cols = {c.lower() for c in ctx.tables[tn.lower()]}
                inner = mt.group(2)[1:-1]
                for spec in re.findall(r"\[((?:[^\[\]']|'.)*)\]", inner) or [inner]:
                    for piece in spec.split(":"):
                        piece = piece.strip()
                        if not piece or piece.startswith("#") or piece.startswith("@"):
                            continue
                        name = re.sub(r"'(.)", r"\1", piece)
                        if name.lower() not in cols:
                            out.append(f"table {tn} has no column [{name}]")
                continue
            if re.match(r"^_xlpm\.", ref):
                let_names.add(ref.lower())
                continue
            nm = ref.lower()
            if nm in ctx.names or nm in ctx.tables:
                continue
            if nm in let_names:
                continue
            # bare name: LET parameter without prefix, or an undefined name
            if any(s[0] == "LET" for s in stack):
                out.append(f"LET name {ref!r} must be stored as _xlpm.{ref}")
            else:
                out.append(f"undefined name {ref!r} (#NAME?)")
        if t.type == Token.OP_PRE and t.value == "@":
            out.append("'@' operator left in stored text")
    if stack:
        out.append("unbalanced '('")
    if maxdepth > 64:
        out.append(f"nesting depth {maxdepth} > 64")
    # array constants: only constants inside { }
    s = re.sub(r'"(?:[^"]|"")*"', '""', f)
    for m in re.finditer(r"\{([^{}]*)\}", s):
        body = m.group(1)
        rows = body.split(";")
        lens = {len(r.split(",")) for r in rows}
        if len(lens) > 1:
            out.append(f"ragged array constant {{{body[:40]}}}")
        for el in re.split(r"[,;]", body):
            el = el.strip()
            if not re.fullmatch(r'""|-?\d+(\.\d+)?(E[+-]?\d+)?|TRUE|FALSE|#N/A|#VALUE!|#REF!|#DIV/0!|#NUM!|#NAME\?|#NULL!', el, re.I):
                out.append(f"array constant holds a non-constant {el[:30]!r}")
                break
    if s.count("{") != s.count("}"):
        out.append("unbalanced braces")
    return out


def scan(path):
    z = zipfile.ZipFile(path)
    names = set(z.namelist())
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    sheets = []
    for s in wb.find("m:sheets", NS):
        tgt = rels[s.get(f"{{{NS['r']}}}id")]
        sheets.append((s.get("name"), "xl/" + tgt.lstrip("/").replace("xl/", "")))
    defined = {}
    dn = wb.find("m:definedNames", NS)
    for d in (dn if dn is not None else []):
        defined[d.get("name").lower()] = d.text or ""
    tables, tref = {}, {}
    for n in names:
        if n.startswith("xl/tables/") and n.endswith(".xml"):
            t = ET.fromstring(z.read(n))
            cols = [c.get("name") for c in t.find("m:tableColumns", NS)]
            tables[t.get("name").lower()] = cols
            tref[n] = (t.get("name"), t.get("ref"))
    ctx = Ctx({s.lower() for s, _ in sheets}, tables, set(defined))
    probs = []

    def add(where, f, dv_cf=False, home=None):
        for p in check(f, ctx, where, dv_cf, home):
            probs.append(f"{where}: {p}   [{f[:110]}]")

    for nm, txt in defined.items():
        if txt:
            add(f"defined name {nm}", txt)
    for tn, cols in tables.items():
        for c in cols:
            if re.search(r"[\[\]#']", c or ""):
                probs.append(f"table {tn}: column name {c!r} has [ ] # or ' (needs escaping in every reference)")
    for sname, spath in sheets:
        x = z.read(spath).decode("utf-8")
        boxes = []                                       # tables on this sheet: (name, c1, r1, c2, r2)
        rp = spath.replace("worksheets/", "worksheets/_rels/") + ".rels"
        if rp in names:
            for r in ET.fromstring(z.read(rp)):
                if r.get("Target", "").find("tables/") >= 0:
                    tp = "xl/tables/" + r.get("Target").split("tables/")[1]
                    if tp in tref:
                        a, b = tref[tp][1].split(":")
                        ma, mb = CELL.match(a), CELL.match(b)
                        boxes.append((tref[tp][0], col_n(ma.group(1)), int(ma.group(2)), col_n(mb.group(1)), int(mb.group(2))))
        for m in re.finditer(r'<c r="([A-Z]+)(\d+)"[^>]*>\s*<f([^>]*)>([^<]*)</f>', x):
            cc, rr, attrs, body = col_n(m.group(1)), int(m.group(2)), m.group(3), html.unescape(m.group(4))
            home = next((b[0] for b in boxes if b[1] <= cc <= b[3] and b[2] <= rr <= b[4]), None)
            if body:
                add(f"{sname}!{m.group(1)}{rr}", body, home=home)
        for m in re.finditer(r"<cfRule\b[^>]*>(.*?)</cfRule>", x, re.S):
            for fm in re.finditer(r"<formula>([^<]*)</formula>", m.group(1)):
                add(f"{sname} conditional format", html.unescape(fm.group(1)), True)
        for m in re.finditer(r'<dataValidation\b([^>]*)>(.*?)</dataValidation>', x, re.S):
            sq = re.search(r'sqref="([^"]*)"', m.group(1)).group(1)
            for fm in re.finditer(r"<formula[12]>([^<]*)</formula[12]>", m.group(2)):
                add(f"{sname} validation {sq}", html.unescape(fm.group(1)), True)
    for n in names:
        if n.startswith("xl/charts/chart") and n.endswith(".xml"):
            x = z.read(n).decode("utf-8")
            for fm in re.finditer(r"<c:f>([^<]*)</c:f>", x):
                add(n, html.unescape(fm.group(1)))
    return probs


def main(paths):
    bad = 0
    for p in paths:
        probs = scan(p)
        print(f"{Path(p).name}: {len(probs)} formula problems")
        for e in probs[:60]:
            print("   ", e)
        if len(probs) > 60:
            print(f"    ... {len(probs) - 60} more")
        bad += bool(probs)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
