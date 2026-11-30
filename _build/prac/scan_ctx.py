"""Flag non-array formulas where a multi-cell range / table column sits directly inside a scalar-argument
function (or bare arithmetic/comparison) with no array-context ancestor -> Excel implicit intersection."""
import sys, re, openpyxl
from openpyxl.formula.tokenizer import Tokenizer
from openpyxl.worksheet.formula import ArrayFormula
ARRAY_CTX = {"SUMPRODUCT", "INDEX", "LOOKUP", "MATCH", "MMULT", "FREQUENCY", "TRANSPOSE", "_XLFN.XMATCH", "_XLFN.XLOOKUP",
             "_XLFN.FILTER", "_XLFN._XLWS.FILTER", "_XLFN.UNIQUE", "_XLFN._XLWS.SORT", "_XLFN.SORTBY", "_XLFN.TEXTJOIN", "AGGREGATE"}
RANGE_OK = {"SUM", "COUNT", "COUNTA", "COUNTBLANK", "AVERAGE", "MIN", "MAX", "MEDIAN", "MODE", "_XLFN.MODE.SNGL", "LARGE", "SMALL",
            "STDEV", "_XLFN.STDEV.S", "_XLFN.STDEV.P", "STDEVP", "VAR", "_XLFN.VAR.S", "_XLFN.VAR.P", "COUNTIF", "COUNTIFS", "SUMIF",
            "SUMIFS", "AVERAGEIF", "AVERAGEIFS", "_XLFN.MAXIFS", "_XLFN.MINIFS", "VLOOKUP", "HLOOKUP", "ROWS", "COLUMNS", "ROW",
            "COLUMN", "OFFSET", "CORREL", "PEARSON", "RSQ", "SLOPE", "INTERCEPT", "STEYX", "FORECAST", "_XLFN.FORECAST.LINEAR",
            "TREND", "GROWTH", "LINEST", "PERCENTILE", "_XLFN.PERCENTILE.INC", "_XLFN.PERCENTILE.EXC", "QUARTILE", "_XLFN.QUARTILE.INC",
            "_XLFN.QUARTILE.EXC", "PERCENTRANK", "_XLFN.PERCENTRANK.INC", "RANK", "_XLFN.RANK.EQ", "_XLFN.RANK.AVG", "SUBTOTAL",
            "NETWORKDAYS", "WORKDAY", "_XLFN.NETWORKDAYS.INTL", "_XLFN.WORKDAY.INTL", "CONCATENATE", "_XLFN.CONCAT", "AVEDEV",
            "DEVSQ", "GEOMEAN", "HARMEAN", "KURT", "SKEW", "COVAR", "_XLFN.COVARIANCE.S", "_XLFN.COVARIANCE.P", "CHOOSE", "IFERROR",
            "AREAS", "ISREF", "SUMSQ", "PRODUCT", "NPV", "IRR", "XNPV", "XIRR", "MAXA", "MINA", "AVERAGEA", "TRIMMEAN", "PROB",
            "_XLFN.STDEV", "TTEST", "_XLFN.T.TEST", "CHITEST", "_XLFN.CHISQ.TEST", "_XLFN.TEXTJOIN", "HYPERLINK", "FORECAST", "_XLFN.FORECAST.ETS", "_XLFN.FORECAST.ETS.CONFINT", "_XLFN.FORECAST.ETS.SEASONALITY", "IF"}
RNG = re.compile(r"(\$?[A-Z]{1,3}\$?\d+:\$?[A-Z]{1,3}\$?\d+|\$?[A-Z]{1,3}:\$?[A-Z]{1,3}|\[[^\]]+\]$|\[#|^t[A-Z]\w*\[)")
def multi(tok):
    v = tok.split("!")[-1]
    if re.fullmatch(r"\$?([A-Z]{1,3})\$?(\d+):\$?([A-Z]{1,3})\$?(\d+)", v):
        a, b, c, d = re.fullmatch(r"\$?([A-Z]{1,3})\$?(\d+):\$?([A-Z]{1,3})\$?(\d+)", v).groups()
        return not (a == c and b == d)
    return bool(re.search(r"\w\[", v)) or bool(re.fullmatch(r"\$?[A-Z]{1,3}:\$?[A-Z]{1,3}", v))
def scan(f):
    try: toks = Tokenizer(f).items
    except Exception: return []
    stack, out = [], []
    for i, t in enumerate(toks):
        if t.type == "FUNC" and t.subtype == "OPEN": stack.append(t.value[:-1].upper())
        elif t.type == "FUNC" and t.subtype == "CLOSE": stack and stack.pop()
        elif t.type == "PAREN" and t.subtype == "OPEN": stack.append("(")
        elif t.type == "PAREN" and t.subtype == "CLOSE": stack and stack.pop()
        elif t.type == "OPERAND" and t.subtype == "RANGE" and multi(t.value):
            if any(s in ARRAY_CTX for s in stack): continue
            fn = [s for s in stack if s != "("]
            inner = fn[-1] if fn else None
            prev = toks[i - 1] if i else None; nxt = toks[i + 1] if i + 1 < len(toks) else None
            arith = (prev is not None and prev.type in ("OPERATOR-INFIX", "OPERATOR-PREFIX") and prev.value != ",") or \
                    (nxt is not None and nxt.type == "OPERATOR-INFIX")
            if inner and inner.startswith(":"): continue  # INDEX(..):INDEX(..) reference
            if inner in RANGE_OK and not arith: continue
            if inner is None and not arith: continue  # bare =A1:B3 handled elsewhere
            out.append((inner or "(top)", t.value, "arith" if arith else "arg"))
    return out
for path in sys.argv[1:]:
    wb = openpyxl.load_workbook(path)
    n = 0
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                v = c.value
                if isinstance(v, ArrayFormula) or c.data_type != "f": continue
                hits = scan(v)
                if hits:
                    n += 1; print(f"  {ws.title}!{c.coordinate}: {hits[:3]}  {v[:150]}")
    print(path.split("/")[-1], "suspect cells:", n)
