"""Shared data and helpers for the Week 4 tutor sections (edition 3.5).

The learner book holds tSalary, tStudents, tMonthly and tStoreBench; data_sheets() adds tOrders, tLOS, tCensus23, tHotel, tDash25 and
tCustRev, each on a Data_ sheet starting in A1 (tHotel adds Is_Cancelled, 1 = cancelled, so CORREL and AVERAGE can use it). Every cached value is
worked out here in pandas or taken from the slide modules (w4_m*), so the slide, the worked solution and the answer key always
show the same number; verify_xlsx.py recomputes every formula independently.
"""
from __future__ import annotations

import importlib
import re
from types import SimpleNamespace

import numpy as np
import pandas as pd

import w4_data as W
from t2common import lit_grid

N = "naira"
PARTS_SLIDES = ["w4_m1_2", "w4_m3_4", "w4_m5_6", "w4_m7_10", "w4_m11_14"]
SL = {p: importlib.import_module(p) for p in PARTS_SLIDES}
DEF = {}
for _p in PARTS_SLIDES:
    for _M in SL[_p].MODULES:
        for _t in _M["topics"]:
            DEF[_t["tag"]] = _t


def _obj(df):
    return df.astype(object).where(df.notna(), None)


def data():
    d = SimpleNamespace()
    d.S = W.table("tSal")
    d.O = W.table("tOrders")
    d.O["order_date"] = pd.to_datetime(d.O.order_date)
    d.CV = W.table("tCV")
    d.LOS = W.table("tLOS")
    d.C23 = W.table("tCensus23")
    h = W.table("tHotel")
    h["Is_Cancelled"] = (h.Reservation_Status == "Cancelled").astype(int)
    d.H = h
    d.D25 = W.table("tDash25")
    d.D25["Order_Date"] = pd.to_datetime(d.D25.Order_Date)
    d.MON = W.table("tMonthly")
    d.STO = W.table("tStores")
    d.ROOMS = W.ROOMS
    net = d.O[d.O.order_status.isin(["Delivered", "Completed"])].groupby("customer_id").total_price.sum()
    net = net.reset_index().sort_values(["total_price", "customer_id"], ascending=[False, True])
    cr = pd.DataFrame({"Rank": range(1, len(net) + 1), "customer_id": net.customer_id.values, "Net_Revenue": net.total_price.values})
    cr["Cum_Revenue"] = cr.Net_Revenue.cumsum()
    cr["Cum_Share"] = cr.Cum_Revenue / cr.Net_Revenue.sum()
    d.CR = cr
    return d


def _w(df, widths):
    return {k: v for k, v in widths.items() if k in df.columns}


def data_sheets(lb, D):
    """The Data_ sheets the Week 4 tutor sections use on top of the learner sheets (tSalary, tStudents, tMonthly, tStoreBench)."""
    specs = [
        ("Orders", D.O, "One SuperMart Online order line with its product category", {"order_date": "date", "total_price": N, "quantity": "int"},
         {"order_id": 19, "customer_id": 12, "category": 12, "order_status": 12, "total_price": 13}, {}),
        ("LOS", D.LOS, "One Mercyland inpatient episode admitted in 2023", {"Admit_Date": "date", "Bill_Amount_NGN": N, "Age": "int", "LOS_Days": "int"},
         {"Episode_ID": 15, "Department": 22, "Admission_Route": 13, "HMO": 18, "Bill_Amount_NGN": 14}, {}),
        ("Census", D.C23, "One day of the Mercyland midnight bed census, 2023 (200 staffed beds)", {"Census_Date": "date", "Occupancy_Pct": "pct"},
         {"Census_Date": 12, "Inpatients": 11, "Occupancy_Pct": 12}, {"table": "tCensus23"}),
        ("Hotel", D.H, "One Atlantic Pearl Hotel reservation, Jul 2023 - Dec 2024 (Is_Cancelled: 1 = cancelled, 0 = stayed)",
         {"Check_In": "date", "Check_In_Year": "gen", "Room_Rate_NGN": N, "Reservation_Value_NGN": N, "Is_Cancelled": "int"},
         {"Reservation_ID": 12, "Room_Category": 17, "Sales_Channel": 21, "Reservation_Status": 12, "Room_Rate_NGN": 13,
          "Reservation_Value_NGN": 14}, {}),
        ("Dash25", D.D25, "One SuperMart Stores FY2025 sales line", {"Order_Date": "date", "Sales": N, "Profit": N},
         {"Order_ID": 16, "Store_Name": 24, "Zone": 14, "Category": 15}, {}),
        ("CustRev", D.CR, "One SuperMart Online buyer: net revenue (Delivered + Completed), largest first, with the running share",
         {"Rank": "int", "Net_Revenue": N, "Cum_Revenue": N, "Cum_Share": "pct"}, {"customer_id": 12, "Net_Revenue": 14, "Cum_Revenue": 15}, {}),
    ]
    out = {}
    for name, df, desc, fmts, widths, kw in specs:
        out[kw.get("table", "t" + name)] = lb.data(name, _obj(df), desc, fmts=fmts, widths=widths, used_in="tutor sections", **kw)
    return out


_RN = [(re.compile(r"\btSal\b"), "tSalary"), (re.compile(r"\btCV\b"), "tStudents"), (re.compile(r"\btStores\b"), "tStoreBench"),
       (re.compile(r"\bData_Sal\b"), "Data_Salary"), (re.compile(r"\bData_CV\b"), "Data_Students")]


def rn(x):
    """The deck's short table names, swapped for this workbook's names (tSal -> tSalary, tCV -> tStudents, tStores -> tStoreBench)."""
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
    """The slide's tables and points: grid, formula list, bullet points and notes."""
    g = t.get("grid")
    if g:
        if g.get("label"):
            m.h(g["label"])
        lit_grid(m, g["rows"][1:], header=g["rows"][0])
        if g.get("note"):
            m.note(g["note"])
    if t.get("fx"):
        m.h("Formulas on the slide")
        lit_grid(m, [list(r) for r in t["fx"]], header=["Formula", "Result", "What it gives"])
    if t.get("points"):
        m.h(t.get("points_label", "Key points").capitalize())
        lit_grid(m, [[p] for p in t["points"]], header=["Point"])
    if t.get("notes"):
        m.note(t["notes"])


# ---------------------------------------------------------------- one topic
def tp(m, tag, worked=None, ex=(), steps=None, code=None, code_label=None, note=None, do=None, what=None, extra=None):
    """Band + definition (slide copy) + Steps + optional code + Worked solution + Your turn (+ do-it checklist)."""
    t = rn(DEF[tag])
    m.topic(tag, t["title"], what or " ".join(x for x in (t.get("defn"), t.get("simple"), t.get("like")) if x))
    st = t.get("steps") if steps is True else steps
    if st:
        m.steps(st)
    if code is True:
        code, code_label = t.get("code"), code_label or t.get("code_label", "Code")
    if code:
        m.h(code_label or "Code")
        m.s.code(code.strip("\n"))
        m.s.r += 1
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
                fx = e[3] if len(e) > 3 else None
                m.ex_text(task, ans, formula=fx, short=e[4] if len(e) > 4 else None, alts=e[5] if len(e) > 5 else ())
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


def lit(rows):
    """Small typed grid helper: list of lists -> grid rows (strings)."""
    return [[str(c) for c in r] for r in rows]
