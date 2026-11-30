"""Edition 4 · Week 3 shared data, facts and helpers (used by v4w3a ... v4w3e).

Data_ sheets of the Week 3 Section Examples workbook (every table starts in cell A1 of its sheet):
    Data_Transactions  tTransactions  the transactions table of SuperMart_Online.db (11,000 order lines)
    Data_Lines         tLines         the view v_order_lines as imported through ODBC: the same 11,000 lines with category,
                                      customer zone and courier already joined in SQL
    Data_Products      tProducts      800 products          Data_Customers  tCustomers  2,500 customers
    Data_Sellers       tSellers       200 sellers           Data_Deliveries tDeliveries 10,430 deliveries
    Data_States        tStates        32 states and zones   Data_DimDate    tDimDate    one row per day 2020-2025
    Data_Dash          tDash          SuperMart stores FY2025 lines (dashboard source)
    Data_DashStores    tDashStores    the 12 stores with sales, profit, target
    Data_Adm23         tAdm23         Mercyland admissions 2023    Data_Census  tCensus  Mercyland daily bed census
    Data_CV            tCV            Kingsway students 2024/25

Weeks 1-2 skills are assumed. Week 3 adds no new worksheet function except SUMPRODUCT (shown in a worked example
before use): students read answers in DB Browser, Power Query or a PivotTable, and the Solutions sheet confirms them with
COUNTIFS / SUMIFS / AVERAGEIFS on the data sheets.
"""
from __future__ import annotations

import os as _os
import sys as _sys

import numpy as np
import pandas as pd

_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "tut"))
import t3common as C  # noqa: E402
from common import CORE, STAGE, W2D, W3D  # noqa: E402

D = C.data()
TX, L, P, CU, SE, DV, STS, DD = D.TX, D.L, D.P, D.C, D.SE, D.DV, D.ST, D.DD
DS, DSS, A, CEN, CV = D.DS, D.DSS, D.A, D.CEN, D.CV
NT = D.NT
DEF = C.DEF
N = "naira"
NETS = ("Delivered", "Completed")
TB = {"tTransactions": TX, "tLines": L, "tProducts": P, "tCustomers": CU, "tSellers": SE, "tDeliveries": DV,
      "tStates": STS, "tDimDate": DD, "tDash": DS, "tDashStores": DSS, "tAdm23": A, "tCensus": CEN, "tCV": CV}
TB["tMsDirty"] = D.LD
SEEN: set = set()


def naira(v):
    return f"₦{v:,.0f}"


def m_(v):
    return f"₦{v / 1e6:,.1f}m"


def py(v):
    return v.item() if hasattr(v, "item") else v


def practical(m, title, steps):
    m.steps(steps, label="PRACTICAL  ·  " + title + "  (the tutor does it live; everyone follows along)")


def slide(m, tag, grid=True, code=True, steps=True, watch=True, say=None, steps_title="Do it in Excel / DB Browser",
          code_label=None, extra_say=None):
    """The slide's mini-section: band, plain-English note (definition, in simple terms, analogy), the slide's table, its
    code and its click-by-click steps (as a PRACTICAL), then the watch-out."""
    t = DEF[tag]
    m.sec(tag, t["title"])
    m.say(say or " ".join(x for x in (t.get("defn"), t.get("simple"), t.get("like")) if x))
    if extra_say:
        m.tip(extra_say)
    if code and t.get("code"):
        m.code(t["code"].strip("\n"), code_label or t.get("code_label", "Code").replace("  ·  ", " · ").title())
    if grid and t.get("grid"):
        g = t["grid"]
        rows = g["rows"]
        hdr = [str(h) if h else " " for h in rows[0]]
        body = [list(r) + [""] * (len(hdr) - len(r)) for r in rows[1:]]
        m.grid(hdr, body, label=g.get("label") or None)
    if t.get("ex"):
        e = t["ex"]
        df = TB[e["t"]][e["cols"]].head(e["n"])
        m.grid(list(df.columns), [[_fmt(v) for v in r] for r in df.itertuples(index=False)], label=e.get("note"))
    if steps and t.get("steps"):
        practical(m, steps_title, t["steps"])
    if watch and t.get("watch"):
        m.warn("Watch out: " + t["watch"])
    return t


def _fmt(v):
    if isinstance(v, pd.Timestamp):
        return v.strftime("%Y-%m-%d")
    if isinstance(v, float) and v.is_integer():
        return f"{int(v):,}"
    return str(v)


# ---------------------------------------------------------------- formula + value helpers (each formula once per week)
def _rhs(op, v):
    if isinstance(v, pd.Timestamp):
        return f'"{op}"&DATE({v.year},{v.month},{v.day})'
    if isinstance(v, str):
        return f'"{v}"' if op == "=" else f'"{op}{v}"'
    return str(v) if op == "=" else f'"{op}{v}"'


def _mask(df, crits):
    mk = pd.Series(True, index=df.index)
    for c in crits:
        col, op, v = c if len(c) == 3 else (c[0], "=", c[1])
        s = df[col]
        if op == "=" and isinstance(v, str) and ("*" in v):
            import re
            rx = "^" + re.escape(v).replace(r"\*", ".*") + "$"
            mk &= s.astype(str).str.match(rx, case=False)
        elif op == "=" and isinstance(v, str):
            mk &= s.astype(str).str.lower() == v.lower()
        elif op == "<>":
            mk &= s.astype(str).str.lower() != str(v).lower()
        else:
            mk &= {"=": s == v, ">=": s >= v, "<=": s <= v, "<": s < v, ">": s > v}[op]
    return mk


def X(func, t, crits, col=None, once=True):
    """(formula, value) for COUNTIFS / SUMIFS / AVERAGEIFS / MAXIFS / MINIFS on table t (a TB key)."""
    df = TB[t]
    parts = []
    for c in crits:
        cc, op, v = c if len(c) == 3 else (c[0], "=", c[1])
        parts.append(f"{t}[{cc}],{_rhs(op, v)}")
    sub = df[_mask(df, crits)]
    if func == "COUNTIFS":
        fx, val = f"=COUNTIFS({','.join(parts)})", len(sub)
    else:
        fx = f"={func}({t}[{col}],{','.join(parts)})"
        s = pd.to_numeric(sub[col])
        val = {"SUMIFS": s.sum(), "AVERAGEIFS": s.mean(), "MAXIFS": s.max(), "MINIFS": s.min()}[func]
    if once:
        assert fx not in SEEN, fx
        SEEN.add(fx)
    return fx, py(val)


def NETX(t, crits=(), col="total_price", count=False):
    """Delivered + Completed (net) total or count, as two SUMIFS / COUNTIFS added."""
    f1, v1 = X("COUNTIFS" if count else "SUMIFS", t, [("order_status", "Delivered")] + list(crits), col, once=False)
    f2, v2 = X("COUNTIFS" if count else "SUMIFS", t, [("order_status", "Completed")] + list(crits), col, once=False)
    fx = f1 + "+" + f2[1:]
    assert fx not in SEEN, fx
    SEEN.add(fx)
    return fx, py(v1 + v2)


def q(m, text, func, t, crits, why, col=None, fmt="int", data=None):
    fx, v = X(func, t, crits, col)
    m.num(text, v, why, fmt=fmt, formula=fx, data=data or t)
    return v


def setup(k, b):
    """Data_ sheets and the practice files of every module (called once by v4w3.build)."""
    SEEN.clear()
    o = C._obj
    k.data("Transactions", o(TX), "SuperMart Online Transactions (SuperMart_Online.db)",
           "One SuperMart Online order line (the transactions table of SuperMart_Online.db)",
           fmts={"order_date": "date", "unit_price": N, "total_price": N, "commission_amount": N, "commission_percentage": "dec1"},
           widths={"order_id": 19, "payment_method": 16}, used_in="3.1 - 3.6")
    k.data("Lines", o(L), "SuperMart Online Order Lines view (v_order_lines)",
           "One order line of the view v_order_lines (imported through ODBC): category, customer zone and courier joined in SQL",
           fmts={"order_date": "date", "order_year": "gen", "unit_price": N, "total_price": N, "commission_amount": N,
                 "days_to_deliver": "gen"},
           widths={"order_id": 19, "customer_zone": 14, "category": 12, "subcategory": 14, "courier_name": 18, "payment_method": 16},
           used_in="3.1 - 3.7")
    k.data("Products", o(P), "SuperMart Online Products", "One product listed on SuperMart Online",
           fmts={"price": N, "discount_price": N}, widths={"product_name": 28}, used_in="3.1 - 3.6")
    k.data("Customers", o(CU), "SuperMart Online Customers", "One registered SuperMart Online customer",
           fmts={"created_at": "date"}, used_in="3.1 - 3.6")
    k.data("Sellers", o(SE), "SuperMart Online Sellers", "One SuperMart Online seller (store)",
           fmts={"total_revenue": N}, widths={"store_name": 26, "owner_name": 20}, used_in="3.1 - 3.5")
    k.data("Deliveries", o(DV), "SuperMart Online Deliveries", "One SuperMart Online delivery (shipment)",
           fmts={"shipped_date": "date", "delivered_date": "date"}, widths={"order_id": 19, "courier_name": 18}, used_in="3.1 - 3.4")
    k.data("States", o(STS), "Nigerian States and Zones (nigeria_states)", "One Nigerian state and its geopolitical zone",
           widths={"state": 14, "zone": 14}, used_in="3.1, 3.5")
    k.data("DimDate", o(DD), "Date Table 2020-2025 (DimDate)", "One calendar day, 2020-2025 (the date table)",
           fmts={"Date": "date", "Year": "gen"}, used_in="3.5, 3.6")
    k.data("Dash", o(DS), "SuperMart Stores Sales Lines FY2025 (dashboard source)", "One SuperMart Stores FY2025 sales line",
           fmts={"Order_Date": "date", "Sales": N, "Profit": N, "Row_ID": "gen"},
           widths={"Order_ID": 16, "Store_Name": 26, "Category": 15}, used_in="3.6B - 3.9")
    k.data("DashStores", o(DSS), "SuperMart Stores Scorecard FY2025", "One SuperMart store with FY2025 sales, profit and target",
           fmts={"Sales": N, "Profit": N, "Target": N, "Attainment": "pct"}, widths={"Store_Name": 26, "Sales": 14, "Target": 14},
           used_in="3.6B - 3.9")
    k.data("Adm23", o(A), "Mercyland Hospital Admissions 2023", "One Mercyland admission in 2023",
           fmts={"Admit_Date": "date", "Discharge_Date": "date", "Bill_Amount_NGN": N, "Age": "gen", "LOS_Days": "gen"},
           widths={"Episode_ID": 15, "Department": 20, "Consultant_Name": 20, "HMO": 16, "Bill_Amount_NGN": 14},
           used_in="3.6B - 3.10")
    k.data("Census", o(CEN), "Mercyland Daily Bed Census", "One day of the Mercyland bed census",
           fmts={"Census_Date": "date", "Occupancy_Pct": "pct"}, used_in="3.6B, 3.9")
    k.data("CV", o(CV), "Kingsway University Student Results 2024/25", "One Kingsway University student, 2024/25",
           fmts={"Level": "gen"}, widths={"Faculty": 16, "Department": 22}, used_in="3.6B - 3.9")
    k.data("MsDirty", o(D.LD), "Mercyland Admissions 2023 extract, as received (DIRTY, every column text)",
           "One row of Mercyland_Episodes_2023_DIRTY.csv exactly as received from the old EMR (staging: nothing cleaned)",
           widths={"Patient_Name": 22, "Consultant_Name": 24, "Ward": 16, "HMO": 24, "Diagnosis_Group": 18, "Bill_Amount_NGN": 14},
           used_in="3.10")

    def F(key, src, dataset, code, hint=None, name=None):
        return k.file(key, src, dataset, code, hint=hint, name=name)

    sql_src = (W3D / "ETEH_Week3_SQL_Examples.sql").read_text(encoding="utf-8")
    sql_fixed = STAGE / "learn_files" / "ETEH_Week3_SQL_Examples.sql"
    sql_fixed.parent.mkdir(parents=True, exist_ok=True)
    sql_fixed.write_text(sql_src.replace("(folder Week3_Data_Files)", "(both databases are in this Module_3.2_Files folder)"),
                         encoding="utf-8")
    F("f31_schema", W3D / "SuperMart_Online_Schema.sql", "SuperMart Online database schema (CREATE statements)", "3.1",
      hint="Open it in Notepad: it is plain text.")
    F("f32_smo", W3D / "SuperMart_Online.db", "SuperMart Online database (SQLite)", "3.2",
      hint="Open it in DB Browser for SQLite: File › Open Database Read Only.")
    F("f32_mercy", W3D / "Mercyland_Hospital.db", "Mercyland Hospital database (SQLite)", "3.2",
      hint="Open it in DB Browser for SQLite: File › Open Database Read Only.")
    F("f32_sql", sql_fixed, "Week 3 SQL examples (every query on the slides)", "3.2",
      hint="In DB Browser: Execute SQL tab › Open SQL file, or copy one query at a time.")
    for t in ("transactions", "products", "customers", "deliveries"):
        F(f"f34_{t}", CORE / f"SuperMart_Online_{t.title()}.csv", f"SuperMart Online {t.title()} (CSV export)", "3.4")
    F("f34_month", W2D / "SuperMart_Monthly_Sales_2025", "SuperMart Monthly Sales FY2025 (12 CSV files)", "3.4",
      hint="A folder: Get Data › From File › From Folder, then pick this folder (not a file inside it).")
    F("f34_dirty", W2D / "SuperMart_Sales_2025_DIRTY.csv", "SuperMart Raw Sales Export FY2025 (DIRTY)", "3.4")
    F("f310_mercy", W2D / "Mercyland_Episodes_2023_DIRTY.csv", "Mercyland Hospital Admissions 2023 (DIRTY, old EMR)", "3.10")
