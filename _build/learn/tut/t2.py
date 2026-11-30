"""Week 2 tutor sections (modules 2.1 - 2.11, with 2.8 in two parts): every one of the 175 mini-sections.

Content files: t2a.py (2.1 - 2.4), t2b.py (2.5 - 2.7), t2c.py (2.8A, 2.8B), t2d.py (2.9 - 2.11), shared helpers and M scripts in
t2common.py. Tables named on the slides (tSales25, tStores, tDirty25, tDeliv25, tSM, tAdm23) are the workbook's Data_ sheets;
small teaching tables sit on the module sheet that uses them. Five real PivotTables on tSM sit on sheet '2.10 Live Pivots'.
"""
from __future__ import annotations

import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # the content files import t2common directly

import w1x
import t2common as C

EXPECT = {"2.1": 8, "2.2": 10, "2.3": 7, "2.4": 4, "2.5": 19, "2.6": 20, "2.7": 6, "2.8": 61, "2.9": 11, "2.10": 18, "2.11": 11}


# ---------------------------------------------------------------- student practice: Week 2 scope
# 2.1 - 2.4 teach no new functions: students read answers from Power Query, the status bar or a table (Week 1 functions are
# fine). 2.5 - 2.7 add the cleaning formulas the tutor shows on the sheet. 2.8 teaches one function per topic.
DROP = ("How many Discount cells arrived as text", "A seller phone number arrived as 8031234567",
        "Convert the Port Harcourt - GRA target as written in the EU file")
SUB = {
    "How many data rows are in the two Mercyland files together?":
        "How many data rows are in the two Mercyland files together? (Add the Rows of the two Mercyland lines in tFiles.)",
    "How many rows does the December file add?": "How many rows does the December file add? (Read the last row of tMonthFiles.)",
    "After the test file is added, how many rows should the combined query show?":
        "After the test file is added, how many rows should the combined query show? (The total of tMonthFiles[Rows] plus the "
        "December rows once more.)",
    "What does the bulletin show for Jos - Rayfield in June": "What does the bulletin show for Jos - Rayfield in June (₦ millions)? "
                                                              "Read it from tBulletin.",
    "What is Lagos - Ikeja's FY 2025 ledger total in ₦ millions?": "What is Lagos - Ikeja's FY 2025 ledger total in ₦ millions? "
                                                                   "Read the Ledger_m column of tRecon.",
    "How many cells say exactly 'Office Supply'?": "How many cells say exactly 'Office Supply'? Read the Cells_in_file column of tCatMap.",
}


def rule(code, item):
    task = item[2] if len(item) > 2 and isinstance(item[2], str) else ""
    if any(task.startswith(d) for d in DROP):
        return None
    for k, new in SUB.items():
        if task.startswith(k):
            return (item[0], item[1], new) + tuple(item[3:])
    return item


def build(b):
    from tut import t2a, t2b, t2c, t2d
    w1x.COVERED.clear()
    D = C.data()
    b.practice_rules = rule
    xb = b.xb
    for part in (t2a, t2b, t2c, t2d):
        part.build(xb, D)
    tsm = SimpleNamespace(sheet="Data_SM", name="tSM", r0=0, c0=0, n=len(D.SM), cols=list(D.SM.columns))
    t2d.after_data(xb, D, tsm)
    want = [f"{m}.{k}" for m, c in EXPECT.items() for k in range(1, c + 1)]
    missing = [t for t in want if t not in w1x.COVERED]
    extra = sorted(set(w1x.COVERED) - set(want))
    assert not missing and not extra, (missing, extra)
