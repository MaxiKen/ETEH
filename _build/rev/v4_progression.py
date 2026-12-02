"""Progression audit: a student formula may only use functions already shown in a tutor worked example
at or before its own block, and question text may not name a function before it is taught.

    python3 _build/rev/v4_progression.py 1
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(HERE), str(HERE / "v3"), str(HERE / "learn")]
import v4kit  # noqa: E402
# The audit follows the order the content is built in, which must be the sheet order (1.1 ... 1.9) for it to match
# what learners read. learn/v4w1.py builds the modules in sheet order.

FN = re.compile(r"\b([A-Z][A-Z0-9.]{1,})\s*\(")
seen_tutor = []          # (order, tag, set(functions))
order = {"n": 0}
cur = {"tag": None}
taught = set()
problems = []
ALLOW = {"SUMM"}   # deliberate misspelling in the formula-errors block

orig_sec, orig_worked, orig_add = v4kit.Mod.sec, v4kit.Mod.worked, v4kit.Mod._add


def sec(self, tag, title, note=None):
    cur["tag"] = tag
    return orig_sec(self, tag, title, note)


NOFORMULA = {"1.1", "1.2", "1.3", "1.4", "1.5", "1.6"}    # Week 1: formulas start in Module 1.7 (Excel tables)


def early(self):
    return week == 1 and (getattr(self, "tag", "") or "x.x").rsplit(".", 1)[0] in NOFORMULA


def worked(self, rows, *a, **kw):
    for r in rows:
        f = r[1]
        if early(self) and isinstance(f, str) and f.startswith("="):
            problems.append((cur["tag"], "FORMULA-BEFORE-1.7", f[:110]))
        if isinstance(f, str) and f.startswith("="):
            taught.update(FN.findall(f))
    return orig_worked(self, rows, *a, **kw)


def add(self, item):
    text = " ".join(str(item.get(x, "")) for x in ("q", "formula"))
    if early(self) and (item.get("formula") or re.search(r"(^|\s)=[A-Z(]", str(item.get("q", "")))):
        problems.append((cur["tag"], "FORMULA-BEFORE-1.7", text[:110]))
    for fn in set(FN.findall(text)):
        if re.fullmatch(r"[A-Z]{1,3}\d+", fn) or fn in ALLOW:
            continue
        if fn not in taught:
            problems.append((cur["tag"], fn, text[:110]))
    return orig_add(self, item)


v4kit.Mod.sec, v4kit.Mod.worked, v4kit.Mod._add = sec, worked, add
week = int(sys.argv[1])
# functions taught in earlier weeks (Week 1 · Modules 1.7 - 1.8)
PRIOR = {2: {"SUM", "AVERAGE", "COUNT", "COUNTA", "MAX", "MIN", "COUNTIF"},
         3: set(['ABS', 'AND', 'AVERAGE', 'AVERAGEIFS', 'CHAR', 'CLEAN', 'COLUMNS', 'CONCAT', 'COUNT', 'COUNTA', 'COUNTBLANK', 'COUNTIF', 'COUNTIFS', 'DATE', 'DATEDIF', 'DATEVALUE', 'DAY', 'EOMONTH', 'FIND', 'IF', 'IFERROR', 'INDEX', 'ISNUMBER', 'ISTEXT', 'LARGE', 'LEFT', 'LEN', 'LOWER', 'MATCH', 'MAX', 'MAXIFS', 'MEDIAN', 'MID', 'MIN', 'MINIFS', 'MODE.SNGL', 'MONTH', 'NETWORKDAYS', 'NOT', 'OR', 'PROPER', 'REPLACE', 'RIGHT', 'ROUND', 'ROUNDDOWN', 'ROUNDUP', 'ROW', 'ROWS', 'SEARCH', 'SMALL', 'SUBSTITUTE', 'SUBTOTAL', 'SUM', 'SUMIF', 'SUMIFS', 'TEXT', 'TEXTJOIN', 'TRIM', 'UPPER', 'VALUE', 'VLOOKUP', 'WORKDAY', 'YEAR'] + ['XLOOKUP', 'FILTER', 'UNIQUE', 'SORT', 'SORTBY'])}   # Week 3: everything Weeks 1-2 taught (Week 2 2.8B teaches the Excel 2021 dynamic-array functions live)
PRIOR[4] = PRIOR[3] | {"SUMPRODUCT"}   # Week 4: Weeks 1-3 (Week 3 added SUMPRODUCT)
PRIOR[5] = PRIOR[4] | {'CORREL', 'FORECAST.ETS', 'FORECAST.LINEAR', 'HEX2DEC', 'INTERCEPT', 'NORM.DIST', 'PERCENTILE.INC',
                       'PERCENTRANK.INC', 'QUARTILE.INC', 'RANK.EQ', 'RSQ', 'SLOPE', 'SQRT', 'STANDARDIZE', 'STDEV.S', 'STEYX',
                       'VAR.S'}   # Week 5: everything Weeks 1-4 taught
taught.update(PRIOR.get(week, set()))
import importlib  # noqa: E402
from contextlib import redirect_stdout  # noqa: E402
import io  # noqa: E402
with redirect_stdout(io.StringIO()):
    importlib.import_module("10_learner_workbooks").build_week(week)
for p in problems:
    print("UNTAUGHT", *p, sep="  |  ")
print(f"Week {week}: {len(problems)} untaught function uses; functions taught in worked examples: {sorted(taught)}")
sys.exit(1 if problems else 0)
