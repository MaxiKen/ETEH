"""Week 3 tutor sections (modules 3.1 - 3.10, with 3.6 in two parts): every one of the 124 mini-sections.

Content files: t3a.py (3.1 - 3.5), t3b.py (3.6A, 3.6B), t3c.py (3.7 - 3.10), shared helpers in t3common.py. Each topic shows
the slide (definition, steps, SQL or M code, the slide's table) and a live worked check on the workbook's Data_ sheets, so a
number a student reads in DB Browser, Power Query or a PivotTable can be confirmed with a Week 2 formula. No DAX.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # the content files import t3common directly

import w1x
import t3common as C

EXPECT = {"3.1": 11, "3.2": 15, "3.3": 9, "3.4": 10, "3.5": 7, "3.6": 24, "3.7": 23, "3.8": 17, "3.9": 3, "3.10": 5}

# ---------------------------------------------------------------- student practice: Week 3 scope
# Week 3 teaches no new worksheet functions: practice answers are read in DB Browser, Power Query or a PivotTable, and the
# Solutions sheet confirms them with Week 1-2 formulas. Tasks that only make sense for an earlier design are dropped here.
DROP = ()
SUB = {}


def rule(code, item):
    task = item[2] if len(item) > 2 and isinstance(item[2], str) else ""
    if any(task.startswith(d) for d in DROP):
        return None
    for k, new in SUB.items():
        if task.startswith(k):
            return (item[0], item[1], new) + tuple(item[3:])
    return item


def data():
    return C.data()


def build(b, D=None):
    """Write the tutor sections. The Data_ sheets the tutor uses must exist already (C.data_sheets)."""
    from tut import t3a, t3b, t3c
    w1x.COVERED.clear()
    D = D or C.data()
    b.practice_rules = rule
    xb = b.xb
    for part in (t3a, t3b, t3c):
        part.build(xb, D)
    want = [f"{m}.{k}" for m, c in EXPECT.items() for k in range(1, c + 1)]
    missing = [t for t in want if t not in w1x.COVERED]
    extra = sorted(set(w1x.COVERED) - set(want))
    assert not missing and not extra, (missing, extra)
