"""Capstone tutor sections (modules P.1 - P.9): every one of the 78 mini-sections.

Content files: t5a.py (P.1 - P.3), t5b.py (P.4 - P.5), t5c.py (P.6 - P.9), shared helpers in t5common.py. Each topic shows the
slide (definition, steps, the slide's table and formulas, the watch-out), then a live worked table on the workbook's Data_ sheets,
a chart where it helps, and 'your turn' items that become the student's practice tables. Weeks 1-4 skills only.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # the content files import t5common directly

import t5common as C

EXPECT = {"P.1": 12, "P.2": 5, "P.3": 10, "P.4": 10, "P.5": 10, "P.6": 6, "P.7": 8, "P.8": 9, "P.9": 8}


def rule(code, item):
    return item


def data():
    return C.data()


def build(b, D=None):
    """Write the tutor sections. The Data_ sheets the tutor uses must exist already (C.data_sheets)."""
    from tut import t5a, t5b, t5c
    C.COVERED.clear()
    D = D or C.data()
    b.practice_rules = rule
    xb = b.xb
    for part in (t5a, t5b, t5c):
        part.build(xb, D)
    want = [f"{m}.{k}" for m, c in EXPECT.items() for k in range(1, c + 1)]
    assert sorted(want) == sorted(C.DEF), "deck topics changed"
    missing = [t for t in want if t not in C.COVERED]
    extra = sorted(set(C.COVERED) - set(want))
    assert not missing and not extra, (missing, extra)
