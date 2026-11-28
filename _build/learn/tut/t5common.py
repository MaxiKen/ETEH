"""Shared data and helpers for the Capstone tutor sections (edition 3.5).

The learner book holds tSM, tStudents, tAdmissions and tCensus (learn/w5.py); data_sheets() adds tStores, tBasket, tSKU and
tAtRiskTop20, each on a Data_ sheet starting in A1. Slide copy comes from the Capstone deck modules (v3/w5_m*); every cached
value is worked out here in pandas, so the slide, the worked solution and the answer key always show the same number.
"""
from __future__ import annotations

import importlib
import re
from types import SimpleNamespace

import numpy as np
import pandas as pd

from t2common import lit_grid

N = "naira"
PARTS_SLIDES = ["w5_m1_2", "w5_m3", "w5_m4", "w5_m5", "w5_m6_7", "w5_m8_9"]
SL = {p: importlib.import_module(p) for p in PARTS_SLIDES}
DEF = {}
for _p in PARTS_SLIDES:
    for _M in SL[_p].MODULES:
        for _t in _M["topics"]:
            DEF[_t["tag"]] = _t
COVERED: list[str] = []


def _obj(df):
    return df.astype(object).where(df.notna(), None)


def data():
    import w5_fx as F
    import w4_data as W4
    d = SimpleNamespace(F=F)
    sm = F.SM.copy()
    sm["Order_Date"] = pd.to_datetime(sm.Order_Date)
    d.SM = sm
    st = W4.table("tStores").copy()
    d.STO = st
    d.BASK = F.O25.reset_index()
    d.SKU = F.SKU.copy()
    d.CV = F.CV.copy()
    d.TOP = F.LST.sort_values(["Final_Score", "Lecture_Attendance_Pct"], kind="stable").head(20).reset_index(drop=True)
    a = F.ADM.copy()
    a["admit_date"] = pd.to_datetime(a.admit_date)
    d.ADM = a
    c = F.CEN.copy()
    c = c[c.year == 2023].reset_index(drop=True)
    c["census_date"] = pd.to_datetime(c.census_date)
    d.CEN = c
    return d


def data_sheets(lb, D):
    """The Data_ sheets the Capstone tutor sections use on top of the learner sheets."""
    specs = [
        ("Stores", D.STO, "One SuperMart store: zone, floor area and FY2025 target (the store directory)",
         {"Annual_Target_2025": N, "Floor_Area_sqm": "int"}, {"Store_Name": 24, "Zone": 14, "Annual_Target_2025": 15}, {}),
        ("Basket", D.BASK, "One SuperMart FY2025 order (basket): lines, value and number of categories",
         {"Lines": "int", "Basket_Value": N, "Categories": "int"}, {"Order_ID": 16, "Basket_Value": 14}, {}),
        ("SKU", D.SKU, "One SuperMart product (SKU) with its FY2024 and FY2025 sales and profit",
         {"Sales_2024": N, "Profit_2024": N, "Sales_2025": N, "Profit_2025": N}, {"Product_ID": 17, "Product_Name": 40, "Sub_Category": 14}, {}),
        ("AtRiskTop20", D.TOP, "The 20 lowest-scoring at-risk Kingsway students (restricted: advisers only)",
         {"Final_Score": "gen", "Lecture_Attendance_Pct": "gen"}, {"Matric_No": 16, "Department": 22, "Trigger": 22}, {}),
    ]
    out = {}
    for name, df, desc, fmts, widths, kw in specs:
        out[kw.get("table", "t" + name)] = lb.data(name, _obj(df), desc, fmts=fmts, widths=widths, used_in="tutor sections", **kw)
    return out


# ---------------------------------------------------------------- the slide
_RN = [(re.compile(r"\btCV\b"), "tStudents"), (re.compile(r"\btAdm23\b"), "tAdmissions")]


def rn(x):
    """The deck's table names, swapped for this workbook's names (tCV -> tStudents, tAdm23 -> tAdmissions)."""
    if isinstance(x, str):
        for pat, new in _RN:
            x = pat.sub(new, x)
        return x
    if isinstance(x, (list, tuple)):
        return type(x)(rn(v) for v in x)
    if isinstance(x, dict):
        return {k: rn(v) for k, v in x.items()}
    return x


def slide(m, t):
    """The slide's own content: the comparison ('like'), steps, formulas, grid, points, code and notes."""
    if t.get("diagram"):
        kind, spec = t["diagram"]
        if spec.get("steps"):
            m.h("The flow on the slide")
            lit_grid(m, [list(r) for r in zip(spec["steps"], spec.get("sub", [""] * len(spec["steps"])))], header=["Stage", "Output"])
    if t.get("steps"):
        m.h((t.get("steps_label") or "Steps").capitalize())
        lit_grid(m, [[f"{i}", s] for i, s in enumerate(t["steps"], 1)], header=["#", "Step"])
    if t.get("code"):
        c = t["code"] if isinstance(t["code"], str) else "\n".join(t["code"])
        lab = t.get("code_label", "Code")
        m.h(lab.split("·")[0].strip().capitalize())
        m.s.code(c.strip("\n"))
        m.s.r += 1
    if t.get("fx"):
        m.h("Formulas and measures on the slide")
        lit_grid(m, [list(r) for r in t["fx"]], header=t.get("fx_head") or ["Formula", "Result", "What it gives"])
    g = t.get("grid")
    if g:
        if g.get("label"):
            m.h(g["label"])
        lit_grid(m, g["rows"][1:], header=g["rows"][0])
        if g.get("note"):
            m.note(g["note"])
    if t.get("points"):
        m.h((t.get("points_label") or "Key points").capitalize())
        lit_grid(m, [[p] for p in t["points"]], header=["Point"])
    if t.get("note"):
        m.note(t["note"])


def tp(m, tag, worked=None, ex=(), steps=None, note=None, do=None, what=None, extra=None):
    """Band + slide copy + the slide's tables + optional extra (table/chart) + Worked solution + Your turn (+ do-it list)."""
    t = rn(DEF[tag])
    COVERED.append(tag)
    m.topic(tag, t["title"], what or " ".join(x for x in (t.get("defn"), t.get("simple"), t.get("like")) if x))
    if steps:
        m.steps(steps)
    slide(m, t)
    if extra:
        extra(m)
    if callable(worked):
        worked = worked(m)
    if worked:
        m.worked(worked)
    if t.get("watch"):
        m.note("Watch out: " + t["watch"])
    if note:
        m.note(note)
    if ex:
        m.turn()
        for e in ex:
            if e[0] == "n":
                _, task, fx, val, kind = e[:5]
                m.ex(task, fx, val, kind, short=e[5] if len(e) > 5 else None, tol=e[6] if len(e) > 6 else None)
            elif e[0] == "t":
                _, task, ans = e[:3]
                m.ex_text(task, ans, formula=e[3] if len(e) > 3 else None, short=e[4] if len(e) > 4 else None,
                          alts=e[5] if len(e) > 5 else ())
            elif e[0] == "mc":
                m.ex_mc(e[1], e[2], e[3], e[4] if len(e) > 4 else None)
            else:
                m.ex_open(e[1], e[2])
    if do:
        m.do(do)


def f(x):
    """plain Python number for cached values"""
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.floating,)):
        return float(x)
    return x


def table(m, df, name, label, fmts=None, calc=None, widths=None):
    """A small worked table on the sheet (with live calc columns), followed by a blank row."""
    m.h(label)
    t = m.s.table(df, name, fmts=fmts or {}, calc=calc or {}, widths=widths or {})
    m.s.r += 1
    return t

