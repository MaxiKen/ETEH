"""Edition 4 · Week 5 (Capstone) shared data, facts and helpers (used by v4w5a ... v4w5f).

Data_ sheets of the Week 5 Section Examples workbook (every table starts in cell A1 of its sheet):
    Data_SM          tSM           SuperMart Stores POS ledger, 2022-2025 (9,994 sales lines; customer names removed)
    Data_Stores      tStores       the 12 SuperMart stores: zone, floor area, FY2025 target (store directory)
    Data_Basket      tBasket       SuperMart FY2025 orders (baskets): lines, value, categories (1,687)
    Data_SKU         tSKU          SuperMart products with FY2024 and FY2025 sales and profit (1,862)
    Data_Returns     tReturns      the DIRTY 2025 store returns exactly as received (3,387 rows, text and all)
    Data_Students    tStudents     Kingsway University cohort 2024/25 after cleaning (5,840)
    Data_Registry    tRegistry     the RAW Kingsway registry export before cleaning (5,885 rows)
    Data_AtRisk      tAtRiskTop20  the 20 lowest-scoring at-risk students (restricted: advisers only)
    Data_Admissions  tAdmissions   Mercyland inpatient episodes admitted in 2023 (12,626; no identifiers)
    Data_Census      tCensus       Mercyland midnight bed census 2023 (365 days, 200 staffed beds)
    Data_Online      tOnline       SuperMart Online transactions with brand, zone and payment method (11,000)

Weeks 1-4 skills are assumed (no new functions are needed). Every formula appears once in the whole week, and every
student formula repeats the steps of the tutor's worked example with one thing changed. Excel 2019 safe throughout.
"""
from __future__ import annotations

import math
import os as _os
import sqlite3
import sys as _sys

import numpy as np
import pandas as pd

_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "tut"))
import t5common as C  # noqa: E402
from common import W3D  # noqa: E402
from v4xkit import XK  # noqa: E402

D = C.data()
F = D.F
N = "naira"
DEF = {k: C.rn(v) for k, v in C.DEF.items()}

SMCOLS = ["Row_ID", "Order_ID", "Order_Date", "Ship_Mode", "Customer_ID", "Segment", "Store_ID", "Store_Name", "Zone",
          "Product_ID", "Category", "Sub_Category", "Sales", "Quantity", "Discount", "Profit", "Year", "Quarter"]
SM = D.SM[SMCOLS].copy()
for _c in ("Sales", "Quantity", "Profit", "Year", "Row_ID"):
    SM[_c] = SM[_c].astype("int64")
SM["Discount"] = SM.Discount.astype(float)
B25 = SM[SM.Year == 2025]
A24 = SM[SM.Year == 2024]
STO = D.STO.copy()
BASK = D.BASK.copy()
SKU = D.SKU.copy()
RET = F.DIRTY.copy()
CVCOLS = ["Matric_No", "Faculty", "Department", "Level", "Gender", "Study_Hours_Wk", "Lecture_Attendance_Pct",
          "Sleep_Hrs_Night", "Last_Sem_Score", "Tutorials_Attended", "Exercise_Hrs_Wk", "Final_Score", "Grade",
          "Attendance_Band", "At_Risk"]
CV = D.CV[CVCOLS].copy()
RGCOLS = ["Matric_No", "Faculty", "Department", "Level", "Gender", "Lecture_Attendance_Pct", "Final_Score",
          "Home_Internet", "Guardian_Education", "Commute_Band", "Lecturer_Rating"]
RG = F.RAW2[RGCOLS].copy()
TOP = D.TOP.copy()
ADM = D.ADM.copy()
CEN = D.CEN.copy()
with sqlite3.connect(W3D / "SuperMart_Online.db") as _con:
    ONL = pd.read_sql_query(
        "SELECT t.transaction_id, date(t.order_date) AS order_date, p.category, p.brand_name, s.store_zone, "
        "t.payment_method, t.order_status, t.quantity, t.total_price FROM transactions t "
        "JOIN products p ON p.product_id = t.product_id JOIN sellers s ON s.seller_id = t.seller_id "
        "ORDER BY t.transaction_id", _con)
ONL["order_date"] = pd.to_datetime(ONL.order_date)

TB = {"tSM": SM, "tStores": STO, "tBasket": BASK, "tSKU": SKU, "tReturns": RET, "tStudents": CV, "tRegistry": RG,
      "tAtRiskTop20": TOP, "tAdmissions": ADM, "tCensus": CEN, "tOnline": ONL}
SEEN: set = set()
XB = XK(TB)
ZONES = ["South-West", "South-South", "North-Central", "South-East"]
CATS = ["Furniture", "Office Supplies", "Technology"]
SEGS = ["Consumer", "Corporate", "Home Office"]
QS = ["Q1", "Q2", "Q3", "Q4"]
FACS = ["Engineering", "Science", "Social Sciences", "Arts & Education"]
WARDS = ["Iroko Ward", "Obeche Ward", "Baobab Ward", "Mahogany Ward"]
DEPTS = ["Cardiology", "Surgery", "Internal Medicine", "Paediatrics", "Obstetrics & Gynaecology"]
ST, AT = 62, 65


# ---------------------------------------------------------------- small helpers
def py(v):
    if hasattr(v, "item"):
        v = v.item()
    if isinstance(v, float) and v.is_integer() and abs(v) < 1e15:
        return int(v)
    return v


def naira(v):
    return f"₦{v:,.0f}"


def m_(v):
    return f"₦{v / 1e6:,.1f}m"


def pc(v, d=1):
    return f"{v * 100:.{d}f}%"


def norm(f):
    return f.replace("$", "")


def practical(m, title, steps):
    m.steps(steps, label="PRACTICAL  ·  " + title + "  (the tutor does it live; everyone follows along)")


def slide(m, tag, steps=True, steps_title="Do it in Excel (from the slide)", say=None):
    """The slide's mini-section: band, plain-English note, the slide's table, formulas and code, its steps, the watch-out."""
    t = DEF[tag]
    m.sec(tag, t["title"])
    m.say(say or " ".join(x for x in (t.get("defn"), t.get("simple"), t.get("like")) if x))
    if t.get("code"):
        code = t["code"]
        code = "\n".join(code) if isinstance(code, (list, tuple)) else code
        m.code(code.strip("\n"), (t.get("code_label") or "Code on the slide").replace("  ·  ", " · "))
    g = t.get("grid")
    if g:
        rows = g["rows"]
        hdr = [str(h) if h else " " for h in rows[0]]
        body = [[str(x) for x in r] + [""] * (len(hdr) - len(r)) for r in rows[1:]]
        m.grid(hdr, body, label=(g.get("label") or "On the slide") + "  (the slide's figures)")
        if g.get("note"):
            m.tip(g["note"])
    if t.get("fx"):
        m.grid(["Formula on the slide", "Result", "What it gives"][:len(t["fx"][0])],
               [[str(x) for x in r] for r in t["fx"]], spans=[6, 2, 4][:len(t["fx"][0])] if len(t["fx"][0]) == 3 else None,
               label="Formulas on the slide (shown as text here; the live versions are in the worked examples)")
    if t.get("points"):
        m.points(t["points"], label=(t.get("points_label") or "Key points").capitalize())
    if steps and t.get("steps"):
        st = t["steps"]
        practical(m, steps_title, [s if isinstance(s, str) else " · ".join(map(str, s)) for s in st])
    if t.get("notes"):
        m.tip(t["notes"])
    if t.get("watch"):
        m.warn(t["watch"])
    return t


def run(m, title, steps, items, nw=2, n=8, why="Same steps as the worked example, one thing changed.", label=None, need=5,
        lead="Same steps: "):
    """items: (text, formula, value, fmt[, note]). Formulas already used this week are skipped; the first nw are worked rows
    (live formulas), the next ones (at most n) are YOUR TURN questions that repeat the steps with one thing changed."""
    keep, used = [], set()
    for it in items:
        f = it[1]
        if f is not None and str(f).startswith("="):
            if norm(f) in SEEN or norm(f) in used:
                continue
            used.add(norm(f))
        v = it[2]
        if v is None or (isinstance(v, float) and math.isnan(v)):
            continue
        keep.append(it)
    keep = keep[:nw + n]
    assert len(keep) >= nw + need, (m.tag, title, len(keep))
    if steps:
        practical(m, title, steps)
    rows = []
    for it in keep[:nw]:
        fm = it[3]
        rows.append((it[0][0].upper() + it[0][1:], it[1], py(it[2]), "gen" if fm == "text" else fm, it[4] if len(it) > 4 else ""))
    m.worked(rows, label=label or "Worked example: the practical's answers (green cells are live formulas: click one)")
    for it in keep[nw:]:
        fm = it[3]
        text = lead + it[0] + ("" if it[0].endswith(("?", ".", ")")) else ".")
        if fm == "text":
            m.short(text + " Type the text you get.", it[2], f"{why} Formula: {it[1]}", data=dref(it[1], m))
        else:
            m.num(text, py(it[2]), why, fmt=fm, formula=it[1], data=dref(it[1], m))
    for it in keep:
        if it[1] is not None and str(it[1]).startswith("="):
            SEEN.add(norm(it[1]))
    return keep


def dref(fx, m=None):
    if not fx:
        return None
    names = list(TB) + (list(m.tables) if m is not None else [])
    hits = [(fx.find(t + "["), t) for t in names if (t + "[") in fx]
    return min(hits)[1] if hits else None


# ---------------------------------------------------------------- formula expressions: E(formula, value) composable
class E:
    """A formula fragment (no leading '=') with its value; + - * / build bigger formulas, .fx is the cell formula."""

    def __init__(self, f, v, atom=True):
        self.f, self.v, self.atom = str(f).lstrip("="), v, atom

    def _p(self):
        return self.f if self.atom else f"({self.f})"

    @staticmethod
    def _w(o):
        return o if isinstance(o, E) else E(f"{o:g}" if isinstance(o, float) else str(o), o)

    def __add__(self, o):
        o = self._w(o)
        return E(f"{self.f}+{o.f}", self.v + o.v, False)

    def __radd__(self, o):
        return self._w(o) + self

    def __sub__(self, o):
        o = self._w(o)
        return E(f"{self.f}-{o._p()}", self.v - o.v, False)

    def __rsub__(self, o):
        return self._w(o) - self

    def __mul__(self, o):
        o = self._w(o)
        return E(f"{self._p()}*{o._p()}", self.v * o.v)

    def __rmul__(self, o):
        return self._w(o) * self

    def __truediv__(self, o):
        o = self._w(o)
        return E(f"{self._p()}/{o._p()}", self.v / o.v)

    def __rtruediv__(self, o):
        return self._w(o) / self

    def rnd(self, d=0):
        from decimal import Decimal, ROUND_HALF_UP  # Excel ROUND = half away from zero
        q = Decimal(repr(float(self.v))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
        return E(f"ROUND({self.f},{d})", float(q) if d else int(q))

    def wrap(self, fn, v):
        return E(f"{fn}({self.f})", v)

    @property
    def fx(self):
        return "=" + self.f


def _e(r):
    return None if r is None else E(r[0], r[1])


def cnt(t, *crits):
    """COUNTIFS (COUNTIF when there is one criterion) as an E. crits: (col, value) or (col, op, value)."""
    return _e(XB.fx("COUNTIF" if len(crits) == 1 else "COUNTIFS", t, list(crits)))


def cnts(t, *crits):
    """Always COUNTIFS (gives a second, different formula for the same one-criterion count)."""
    return _e(XB.fx("COUNTIFS", t, list(crits)))


def sm(t, col, *crits):
    """SUMIFS as an E (SUMIF when there is one criterion and sumif=True is not needed)."""
    return _e(XB.fx("SUMIFS", t, list(crits), col))


def sm1(t, col, crit):
    return _e(XB.fx("SUMIF", t, [crit], col))


def av(t, col, *crits):
    return _e(XB.fx("AVERAGEIFS", t, list(crits), col))


def mx(t, col, *crits):
    return _e(XB.fx("MAXIFS", t, list(crits), col))


def mn(t, col, *crits):
    return _e(XB.fx("MINIFS", t, list(crits), col))


def fn(name, t, col, v):
    """A one-argument function over a whole column, e.g. fn('SUM', 'tSM', 'Sales', value)."""
    return E(f"{name}({t}[{col}])", v)


def rows(t):
    return E(f"ROWS({t})", len(TB[t]))


def I(text, e, fmt="int", note=""):
    """An item for run() from an E (or a (formula, value) pair)."""
    if e is None:
        return (text, None, None, fmt, note)
    if isinstance(e, tuple):
        return (text, e[0], e[1], fmt, note)
    v = e.v
    if fmt == "int" and isinstance(v, float) and abs(v - round(v)) < 1e-9:
        v = int(round(v))
    if fmt == "dec2" and isinstance(v, float):
        v = round(v, 2)
    return (text, e.fx, py(v) if not isinstance(v, str) else v, fmt, note)


def mask(t, *crits):
    return XB.mask(TB[t], list(crits))


# SuperMart shortcuts
def s_(y, *crits, col="Sales"):
    return sm("tSM", col, ("Year", y), *crits)


def p_(y, *crits):
    return sm("tSM", "Profit", ("Year", y), *crits)


def marg(y, *crits):
    return p_(y, *crits) / s_(y, *crits)


def depth(y, *conds):
    """Sales-weighted discount depth with SUMPRODUCT; conds: (column, value) equality tests on text columns."""
    d = SM[SM.Year == y]
    parts = [f"(tSM[Year]={y})"]
    for c, v in conds:
        d = d[d[c] == v]
        parts.append(f'(tSM[{c}]="{v}")')
    num = E(f"SUMPRODUCT({'*'.join(parts)}*tSM[Discount]*tSM[Sales])", float((d.Discount * d.Sales).sum()))
    return num / s_(y, *conds)


def ws(t, col, df_=None):
    return float(pd.to_numeric((df_ if df_ is not None else TB[t])[col]).sum())


# ---------------------------------------------------------------- setup: data sheets
def _obj(df):
    return df.astype(object).where(df.notna(), None)


def _data(k, name, df, dataset, desc, fmts=None, widths=None, used_in="", table=None):
    ref_ = k.b.data(name, df, desc, fmts=fmts, widths=widths, used_in=used_in, table=table)
    k.ds[ref_.table] = dict(kind="table", table=ref_.table, sheet=ref_.sheet, cell="A1", dataset=dataset, book=k.b.filename,
                            path=k.book_path, rows=len(df),
                            hint=f"Click the sheet tab {ref_.sheet} at the bottom of the Excel window.")
    return ref_


def setup(k, b):
    SEEN.clear()
    o = _obj
    _data(k, "SM", o(SM), "SuperMart Stores POS Ledger 2022-2025",
          "One SuperMart Stores sales line, 2022-2025 (the POS ledger; customer names removed)",
          fmts={"Order_Date": "date", "Sales": N, "Profit": N, "Discount": "pct", "Quantity": "int", "Row_ID": "int",
                "Year": "gen"},
          widths={"Order_ID": 16, "Store_Name": 24, "Zone": 14, "Category": 15, "Sub_Category": 13, "Product_ID": 16},
          used_in="P.1 - P.3, P.6 - P.9")
    _data(k, "Stores", o(STO), "SuperMart Store Directory", "One SuperMart store: zone, floor area and FY2025 target",
          fmts={"Annual_Target_2025": N, "Floor_Area_sqm": "int"}, widths={"Store_Name": 26, "Zone": 14, "Annual_Target_2025": 16},
          used_in="P.1, P.3, P.7")
    _data(k, "Basket", o(BASK), "SuperMart FY2025 Baskets", "One SuperMart FY2025 order (basket): lines, value and categories",
          fmts={"Lines": "int", "Basket_Value": N, "Categories": "int"}, widths={"Order_ID": 16, "Basket_Value": 14},
          used_in="P.1, P.3")
    _data(k, "SKU", o(SKU), "SuperMart Products FY2024-FY2025", "One SuperMart product (SKU) with FY2024 and FY2025 sales and profit",
          fmts={"Sales_2024": N, "Profit_2024": N, "Sales_2025": N, "Profit_2025": N},
          widths={"Product_ID": 17, "Product_Name": 40, "Sub_Category": 14}, used_in="P.1 - P.3")
    _data(k, "Returns", o(RET), "SuperMart 2025 Store Returns (DIRTY, as received)",
          "One row of the dirty 2025 store returns exactly as received: spaces, text numbers, spacer rows and all",
          widths={"Order_ID": 16, "Store_Name": 24, "Store_Location": 18, "Zone": 15, "Product_Name": 30, "Customer_Name": 18},
          used_in="P.1 - P.3, P.9")
    _data(k, "Students", o(CV), "Kingsway University Cohort 2024/25 (clean)",
          "One Kingsway student after cleaning: study habits, final score, attendance band and the at-risk flag",
          widths={"Matric_No": 17, "Faculty": 16, "Department": 22, "Attendance_Band": 11}, used_in="P.2, P.4, P.8")
    _data(k, "Registry", o(RG), "Kingsway Registry Export (RAW, before cleaning)",
          "One row of the raw registry export (5,885 rows) before any cleaning: padded IDs, duplicates, text percentages",
          widths={"Matric_No": 18, "Faculty": 16, "Department": 22, "Guardian_Education": 14}, used_in="P.4, P.8, P.9")
    _data(k, "AtRisk", o(TOP), "Kingsway At-Risk List (top 20, restricted)",
          "The 20 lowest-scoring at-risk Kingsway students (restricted: advisers only, never in the Senate paper)",
          widths={"Matric_No": 17, "Department": 22, "Trigger": 20}, used_in="P.4", table="tAtRiskTop20")
    _data(k, "Admissions", o(ADM), "Mercyland Inpatient Episodes 2023 (no identifiers)",
          "One Mercyland inpatient episode admitted in 2023 (no names or patient numbers)",
          fmts={"admit_date": "date", "bill_amount_ngn": N, "age": "int", "los_days": "int"},
          widths={"episode_id": 15, "ward": 14, "department": 22, "admission_route": 12, "diagnosis_group": 13, "hmo": 22,
                  "bill_amount_ngn": 14}, used_in="P.5, P.8")
    _data(k, "Census", o(CEN), "Mercyland Midnight Bed Census 2023",
          "One day of the Mercyland midnight bed census, 2023 (200 staffed beds)",
          fmts={"census_date": "date", "occupancy_pct": "pct", "year": "gen"}, widths={"census_date": 12, "occupancy_pct": 12},
          used_in="P.5")
    _data(k, "Online", o(ONL), "SuperMart Online Transactions (SQL practice database)",
          "One SuperMart Online transaction with product brand, seller zone and payment method",
          fmts={"order_date": "date", "total_price": N, "quantity": "int"},
          widths={"transaction_id": 14, "category": 16, "brand_name": 14, "store_zone": 14, "payment_method": 16,
                  "order_status": 12, "total_price": 13}, used_in="P.8, P.9")
