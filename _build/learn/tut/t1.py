"""Week 1 tutor sections (modules 1.1 - 1.9): every one of the 111 mini-sections, on the Week 1 Section Examples sheets.

Content files: t1a.py (1.1 - 1.3), t1b.py (1.4 - 1.6), t1c.py (1.8 - 1.9). Tables named on the slides (tStores25, tSales,
tDirtySales, tStudents) are the workbook's Data_ sheets; small teaching tables (tIkejaLines, tCat25 ...) sit on the module
sheet that uses them.
"""
from __future__ import annotations

import re
from types import SimpleNamespace

import pandas as pd

import w1_data as W
import w1x

EXPECT = {"1.1": 14, "1.2": 6, "1.3": 12, "1.4": 10, "1.5": 17, "1.6": 14, "1.7": 12, "1.8": 14, "1.9": 12}


def data():
    s25 = W.s25()
    d = SimpleNamespace()
    d.ST = W.table("tStores25")
    d.SALES = W.table("tSales")
    d.IK = W.table("tIkejaLines")
    d.Y = W.table("tYears")
    d.DB = W.table("tDiscBand")
    d.CAT = W.table("tCat25")
    d.STU = W.table("tStudents")
    d.FAC = W.table("tFaculty")
    d.DEPT = W.table("tDept23")
    d.HSEG = W.table("tHotelSeg")
    d.SEN = W.table("tSeniority")
    d.PAY = W.table("tPayMix")
    d.COUR = W.table("tCouriers")
    q = s25.groupby(s25.Order_Date.dt.quarter).Sales.sum()
    d.Q25 = pd.DataFrame({"Quarter": [f"Q{i}" for i in q.index], "Sales": q.values})
    f = s25[s25.Category == "Furniture"]
    d.FURN = f.groupby("Discount").agg(Lines=("Row_ID", "count"), Sales=("Sales", "sum"), Profit=("Profit", "sum")).reset_index()
    dirty = W.table("tDirtySales").copy()
    iso = re.compile(r"\d{4}-\d\d-\d\d$")
    dirty["Order_Date"] = [pd.Timestamp(v) if isinstance(v, str) and iso.match(v) else v for v in dirty.Order_Date]
    d.DIRTY = dirty
    d.s25 = s25
    return d


# ---------------------------------------------------------------- student practice: Week 1 scope
# 1.1 - 1.4 are words only (no calculations); 1.5 - 1.6 read values (status bar, filters) but write no formulas;
# 1.8 adds arithmetic and the six essential functions (plus ROUND); 1.7 adds structured references and COUNTIF.
# Anything that needs a Week 2 function (SUMIF(S), IF, LEFT, MID, TRIM, PROPER, VALUE, SUBSTITUTE, SUMPRODUCT ...) is
# dropped from the practice or turned into a filter-and-read task.
def rules_for(D):
    st = D.ST
    words_only = {"1.1", "1.2", "1.3", "1.4"}
    drop = ("In the white cell type =100000*VAT_Rate", "What does =\"Q\"&ROUNDUP", "What does =LEFT(", "What does =IF(",
            "What does =TRIM(MID(", "Convert the text \"₦239,240\"", "How many rows are really North-Central",
            "What does =PROPER(TRIM(")
    sub = {
        "How many Profit values in tDirtySales are numbers?":
            ("Select the Profit column of Data_DirtySales and read the status bar: how many numbers does it count? "
             "(Right-click the status bar and tick Numerical Count.)", None, None, None),
        "What were total North-Central sales? (SUMIF)":
            ("What were total North-Central sales? Filter the Zone column of Data_Stores25 to North-Central and read the Sum "
             "on the status bar.", None, None, None),
        "How many stores are in the South-South zone? (COUNTIF)":
            ("How many stores are in the South-South zone? Filter Zone on Data_Stores25 and read the status bar count.",
             None, None, None),
        "Use fx to insert COUNTIF counting the stores":
            ("Use fx (Insert Function) to insert MAX on tStores25[Attainment]. What is the result?",
             "=MAX(tStores25[Attainment])", float(st.Attainment.max()), "pct"),
        "What share of students got grade A?":
            ("What is the average weekly study time of the Kingsway students? (AVERAGE of tStudents[Study_Hours_Wk])",
             "=AVERAGE(tStudents[Study_Hours_Wk])", float(D.STU.Study_Hours_Wk.mean()), "dec1"),
        "What is the correct total of the four stores?":
            ("What is the correct total of the four stores? Add the four store rows only, not the 'Lagos total' row.",
             None, None, None),
        "How many completely empty rows does tDirtySales have?":
            ("How many completely empty rows does tDirtySales have? Filter Order_ID on Data_DirtySales to (Blanks) and read "
             "the row count at the bottom-left.", None, None, None),
        "Which store had the highest FY2025 margin? (Sort":
            ("Which store had the highest FY2025 margin? Look down the Margin column of Data_Stores25.", None, None, None),
    }

    def rule(code, item):
        kind, task = item[0], (item[2] if len(item) > 2 and isinstance(item[2], str) else "")
        if code in words_only and kind == "num":
            return None
        if code == "1.3" and kind == "text" and task.startswith("What does ="):
            return None
        if any(task.startswith(d) for d in drop):
            return None
        for k, (new_task, fx, val, fmt) in sub.items():
            if task.startswith(k):
                it = list(item)
                it[2] = new_task
                if fx is not None:
                    it[3], it[4], it[5] = fx, val, fmt
                return tuple(it)
        return item
    return rule


def build(b):
    from tut import t1a, t1b, t1c
    w1x.COVERED.clear()
    D = data()
    b.practice_rules = rules_for(D)
    xb = b.xb
    for part in (t1a, t1b, t1c):
        part.build(xb, D)
    want = [f"{m}.{k}" for m, c in EXPECT.items() for k in range(1, c + 1)]
    missing = [t for t in want if t not in w1x.COVERED]
    assert not missing, missing
