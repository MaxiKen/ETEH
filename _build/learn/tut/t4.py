"""Week 4 tutor sections (modules 4.1 - 4.14): every one of the 118 mini-sections.

Content files: t4a.py (4.1 - 4.4), t4b.py (4.5 - 4.9), t4c.py (4.10 - 4.14), shared helpers in t4common.py. Each topic shows the
slide (definition, steps, the slide's table and formulas, the watch-out), then a live worked table on the workbook's Data_ sheets
with the actual values, a chart where the slide has one, and 'your turn' items that become the student's practice tables.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # the content files import t4common directly

import w1x
import t4common as C

EXPECT = {"4.1": 12, "4.2": 7, "4.3": 8, "4.4": 7, "4.5": 9, "4.6": 9, "4.7": 9, "4.8": 8, "4.9": 10, "4.10": 7, "4.11": 10,
          "4.12": 8, "4.13": 9, "4.14": 5}

# ---------------------------------------------------------------- student practice: Week 4 scope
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
    from tut import t4a, t4b, t4c
    w1x.COVERED.clear()
    D = D or C.data()
    b.practice_rules = rule
    xb = b.xb
    for part in (t4a, t4b, t4c):
        part.build(xb, D)
    want = [f"{m}.{k}" for m, c in EXPECT.items() for k in range(1, c + 1)]
    missing = [t for t in want if t not in w1x.COVERED]
    extra = sorted(set(w1x.COVERED) - set(want))
    assert not missing and not extra, (missing, extra)
