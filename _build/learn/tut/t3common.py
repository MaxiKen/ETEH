"""Shared data and helpers for the Week 3 edition-3 workbook (02_sec_w3.py).

Table names match the slides (w3_data.TABLES): tTransactions, tProducts, tCustomers, tSellers, tDeliveries, tStates, tDimDate,
tDash, tDashStores, tAdm23, tCensus, tCV and tMsDirty each sit on a Data_ sheet starting in A1. One extra table, tLines, is the
database view v_order_lines imported through ODBC (3.3.6): the order lines with category, customer zone and courier already
joined in SQL, so worksheet formulas (SUMIFS, COUNTIFS) can answer the same questions the SQL and DAX on the slides answer.
Every cached value is worked out in pandas; verify_xlsx.py recomputes every formula independently.
"""
from __future__ import annotations

import importlib
from types import SimpleNamespace

import numpy as np
import pandas as pd

import w3_data as W
from t2common import lit_grid

N = "naira"
PARTS_SLIDES = ["w3_m1_2", "w3_m3_5", "w3_m6a", "w3_m6b", "w3_m7", "w3_m8_10"]
DEF = {}
for _p in PARTS_SLIDES:
    for _M in importlib.import_module(_p).MODULES:
        for _t in _M["topics"]:
            DEF[_t["tag"]] = _t
NETS = ("Delivered", "Completed")


def _obj(df):
    return df.astype(object).where(df.notna(), None)


def data():
    d = SimpleNamespace()
    tx = W.table("tTransactions")
    tx["order_date"] = pd.to_datetime(tx.order_date)
    d.TX = tx
    li = W.q("SELECT transaction_id, order_id, order_date, CAST(order_year AS INTEGER) AS order_year, order_month, customer_id, "
             "membership_tier, customer_zone, product_id, category, subcategory, seller_id, quantity, unit_price, total_price, "
             "commission_amount, order_status, payment_method, courier_name, delivery_status, days_to_deliver "
             "FROM v_order_lines ORDER BY transaction_id", "smo")
    li["order_date"] = pd.to_datetime(li.order_date)
    d.L = li
    d.P = W.table("tProducts")[["product_id", "product_name", "category", "subcategory", "brand_name", "seller_id", "price",
                                "discount_price", "commission_percentage", "stock_quantity", "total_sold", "average_rating"]]
    c = W.table("tCustomers")[["customer_id", "first_name", "last_name", "gender", "city", "state", "zone", "membership_tier",
                               "loyalty_points", "total_orders", "total_spent", "created_at"]]
    c["created_at"] = pd.to_datetime(c.created_at)
    d.C = c
    d.SE = W.table("tSellers")[["seller_id", "store_name", "owner_name", "store_city", "store_state", "store_zone", "rating",
                                "total_sales", "total_revenue", "account_status"]]
    dv = W.table("tDeliveries")[["delivery_id", "order_id", "customer_id", "city", "state", "zone", "courier_name",
                                 "delivery_status", "shipped_date", "delivered_date"]]
    for k in ("shipped_date", "delivered_date"):
        dv[k] = pd.to_datetime(dv[k])
    d.DV = dv
    d.ST = W.table("tStates")
    d.DD = W.table("tDimDate")
    d.DS = W.table("tDash")
    d.DSS = W.table("tDashStores")
    d.A = W.table("tAdm23")
    d.CEN = W.table("tCensus")
    d.CV = W.table("tCV")
    from common import W2D
    d.LD = pd.read_csv(W2D / "Mercyland_Episodes_2023_DIRTY.csv", dtype=str, keep_default_na=False, encoding="utf-8-sig")  # as received
    d.NT = li[li.order_status.isin(NETS)]
    return d


def data_sheets(lb, D):
    """The Data_ sheets the Week 3 tutor sections use (on top of the learner sheets), made with the learner book's data()."""
    specs = [
        ("Lines", D.L, "One order line of the database view v_order_lines (imported through ODBC): category, customer zone and "
                       "courier already joined in SQL", {"order_date": "date", "order_year": "gen", "unit_price": N, "total_price": N,
                                                        "commission_amount": N, "days_to_deliver": "gen"},
         {"order_id": 19, "customer_zone": 14, "category": 12, "subcategory": 14, "courier_name": 18, "payment_method": 14}, {}),
        ("Sellers", D.SE, "One SuperMart Online seller (store)", {"total_revenue": N}, {"store_name": 26, "owner_name": 20}, {}),
        ("Deliveries", D.DV, "One SuperMart Online delivery (shipment)", {"shipped_date": "date", "delivered_date": "date"},
         {"order_id": 19, "courier_name": 18}, {}),
        ("Dash", D.DS, "One SuperMart Stores FY2025 sales line (the dashboard source)",
         {"Order_Date": "date", "Sales": N, "Profit": N, "Row_ID": "gen"}, {"Order_ID": 16, "Store_Name": 26, "Category": 15}, {}),
        ("DashStores", D.DSS, "One SuperMart store with FY2025 sales, profit and target", {"Sales": N, "Profit": N, "Target": N,
                                                                                          "Attainment": "pct"},
         {"Store_Name": 26, "Sales": 14, "Target": 14}, {}),
        ("Adm23", D.A, "One Mercyland admission in 2023", {"Admit_Date": "date", "Discharge_Date": "date", "Bill_Amount_NGN": N,
                                                          "Age": "gen", "LOS_Days": "gen"},
         {"Episode_ID": 15, "Department": 20, "Consultant_Name": 20, "HMO": 16, "Bill_Amount_NGN": 14}, {}),
        ("States", D.ST, "One Nigerian state and its geopolitical zone (the nigeria_states lookup)", {}, {"state": 14, "zone": 14}, {}),
        ("Census", D.CEN, "One day of the Mercyland bed census", {"Census_Date": "date", "Occupancy_Pct": "pct"}, {}, {}),
        ("CV", D.CV, "One Kingsway University student, 2024/25", {"Level": "gen"}, {"Faculty": 16, "Department": 22}, {}),
        ("LcDirty", D.LD, "One row of Mercyland_Episodes_2023_DIRTY.csv exactly as received, every column text (do not clean "
                          "here)", {k: "text" for k in D.LD.columns}, {"Patient_Name": 22, "Consultant_Name": 20},
         {"table": "tMsDirty"}),
    ]
    out = {}
    for name, df, desc, fmts, widths, kw in specs:
        out[kw.get("table", "t" + name)] = lb.data(name, _obj(df), desc, fmts=fmts, widths=widths, used_in="tutor sections", **kw)
    return out


# ---------------------------------------------------------------- one topic
def tp(m, tag, worked=None, ex=(), steps=None, code=None, code_label=None, note=None, do=None, what=None, extra=None):
    """Band + definition (slide copy) + Steps + optional code + Worked solution + Your turn (+ do-it checklist)."""
    t = DEF[tag]
    m.topic(tag, t["title"], what or (t["defn"] + "  " + t.get("simple", "")))
    st = t.get("steps") if steps is True else steps
    if st:
        m.steps(st)
    if code is True:
        code, code_label = t.get("code"), code_label or t.get("code_label", "Code")
    if code:
        lab = code_label or "Code"
        m.h(lab.split("·")[0].strip().title() + (" · " + lab.split("·")[1].strip().lower() if "·" in lab else ""))
        m.s.code(code.strip("\n"))
        m.s.r += 1
    if t.get("grid"):
        g = t["grid"]
        if g.get("label"):
            m.h(g["label"])
        lit_grid(m, g["rows"][1:], header=g["rows"][0])
        if g.get("note"):
            m.note(g["note"])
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
                m.ex(task, fx, val, kind, short=e[5] if len(e) > 5 else None)
            elif e[0] == "t":
                _, task, ans = e[:3]
                fx = e[3] if len(e) > 3 else None
                m.ex_text(task, ans, formula=fx, short=e[4] if len(e) > 4 else None, alts=e[5] if len(e) > 5 else ())
            else:
                m.ex_open(e[1], e[2])
    if do:
        m.do(do)


def dk(m, tag, worked=None, ex=(), steps=True, code=True, grid=True, watch=True, note=None, do=None, extra=None, what=None):
    """One topic straight from the slide: definition, steps, code, grid and watch-out, then a live worked example and
    'Your turn' items. ex items: ("n", task, fx, value, fmt[, short]) / ("t", task, answer[, fx]) / ("mc", task, options, letter)
    / ("o", task, model answer)."""
    t = DEF[tag]
    m.topic(tag, t["title"], what or " ".join(x for x in (t.get("defn"), t.get("simple"), t.get("like")) if x))
    if steps and t.get("steps"):
        m.steps(t["steps"] if steps is True else steps)
    if code and t.get("code"):
        lab = t.get("code_label", "Code")
        m.h(lab.split("·")[0].strip().title() + (" · " + lab.split("·")[1].strip().lower() if "·" in lab else ""))
        m.s.code(t["code"].strip("\n"))
        m.s.r += 1
    if grid and t.get("grid"):
        g = t["grid"]
        if g.get("label"):
            m.h(g["label"])
        lit_grid(m, g["rows"][1:], header=g["rows"][0])
        if g.get("note"):
            m.note(g["note"])
    if extra:
        extra(m)
    if worked:
        m.worked(worked)
    if watch and t.get("watch"):
        m.note("Watch out: " + t["watch"])
    if note:
        m.note(note)
    if ex:
        m.turn()
        for e in ex:
            k = e[0]
            if k == "n":
                m.ex(e[1], e[2], e[3], e[4], short=e[5] if len(e) > 5 else None)
            elif k == "t":
                m.ex_text(e[1], e[2], formula=e[3] if len(e) > 3 else None, alts=e[4] if len(e) > 4 else ())
            elif k == "mc":
                m.ex_mc(e[1], e[2], e[3])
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


# ---------------------------------------------------------------- formula snippets
def net(col="total_price", t="tLines", **crit):
    """SUMIFS over Delivered + Completed lines with extra criteria {column: value}."""
    extra = "".join(f',{t}[{k}],{_q(v)}' for k, v in crit.items())
    return (f'SUMIFS({t}[{col}],{t}[order_status],"Delivered"{extra})+'
            f'SUMIFS({t}[{col}],{t}[order_status],"Completed"{extra})')


def netn(t="tLines", **crit):
    extra = "".join(f',{t}[{k}],{_q(v)}' for k, v in crit.items())
    return f'COUNTIFS({t}[order_status],"Delivered"{extra})+COUNTIFS({t}[order_status],"Completed"{extra})'


def _q(v):
    if isinstance(v, str) and not v.startswith("&"):
        return '"' + v + '"'
    return str(v)
