"""Edition 4 · Week 4 shared data, facts and helpers (used by v4w4a ... v4w4e).

Data_ sheets of the Week 4 Section Examples workbook (every table starts in cell A1 of its sheet):
    Data_Salary      tSalary      ETEH Talent salary survey (1,781 respondents)
    Data_Students    tStudents    Kingsway University students 2024/25 (5,840): study habits and final score
    Data_Monthly     tMonthly     SuperMart chain monthly sales, Jan 2022 - Dec 2025 (48 months, t = month number)
    Data_StoreBench  tStoreBench  the 12 SuperMart stores: floor area, 2025 target and 2025 sales
    Data_Orders      tOrders      SuperMart Online order lines with category, status and value (11,000)
    Data_LOS         tLOS         Mercyland inpatient episodes admitted in 2023 (length of stay, bill, age)
    Data_Census      tCensus23    Mercyland midnight bed census 2023 (200 staffed beds)
    Data_Hotel       tHotel       Atlantic Pearl Hotel reservations, Jul 2023 - Dec 2024 (Is_Cancelled: 1 = cancelled)
    Data_Dash25      tDash25      SuperMart Stores FY2025 sales lines (Sales, Profit)
    Data_CustRev     tCustRev     SuperMart Online buyers ranked by net revenue, with the running share (Pareto)

Weeks 1-3 skills are assumed. Week 4 adds the statistics functions (QUARTILE.INC, PERCENTILE.INC, STDEV.S, VAR.S, SQRT,
PERCENTRANK.INC, RANK.EQ, STANDARDIZE, NORM.DIST, CORREL, SLOPE, INTERCEPT, RSQ, FORECAST.LINEAR, STEYX, FORECAST.ETS),
each shown in a tutor worked example before any question uses it. Every formula appears once in the whole week.
"""
from __future__ import annotations

import math
import os as _os
import sys as _sys

import numpy as np
import pandas as pd

_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "tut"))
import t4common as C  # noqa: E402
from common import W2D  # noqa: E402
from v4xkit import XK  # noqa: E402

D = C.data()
S = D.S.copy()
S["Age"] = S.Age.astype(int)
CV, O, LOS, C23, H, D25, MON, CR = D.CV, D.O, D.LOS, D.C23, D.H, D.D25, D.MON, D.CR
ST = D.STO.copy()
ST["Sales_2025"] = ST.Store_ID.map(D25.groupby("Store_ID").Sales.sum()).astype("int64")
DEF = {k: C.rn(v) for k, v in C.DEF.items()}
N = "naira"
NETS = ("Delivered", "Completed")
TB = {"tSalary": S, "tStudents": CV, "tMonthly": MON, "tStoreBench": ST, "tOrders": O, "tLOS": LOS, "tCensus23": C23,
      "tHotel": H, "tDash25": D25, "tCustRev": CR}
SEEN: set = set()
XB = XK(TB)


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


def _fmt(v):
    if isinstance(v, pd.Timestamp):
        return v.strftime("%Y-%m-%d")
    if isinstance(v, float) and v.is_integer():
        return f"{int(v):,}"
    return str(v)


def slide(m, tag, steps=True, steps_title="Do it in Excel (from the slide)", say=None):
    """The slide's mini-section: band, plain-English note, the slide's table and formulas, its steps, the watch-out."""
    t = DEF[tag]
    m.sec(tag, t["title"])
    m.say(say or " ".join(x for x in (t.get("defn"), t.get("simple"), t.get("like")) if x))
    if t.get("code"):
        m.code(t["code"].strip("\n"), (t.get("code_label") or "Code").replace("  ·  ", " · "))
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
        practical(m, steps_title, t["steps"])
    if t.get("notes"):
        m.tip(t["notes"])
    if t.get("watch"):
        m.warn(t["watch"])
    return t


def take(fx):
    f = norm(fx)
    assert f not in SEEN, fx
    SEEN.add(f)
    return fx


def fresh(fx):
    return fx is None or not str(fx).startswith("=") or norm(fx) not in SEEN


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
        if isinstance(v, float) and math.isnan(v):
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


def X(func, t, crits, col=None, rnd=None):
    """(formula, value) for COUNTIF(S) / SUMIF(S) / AVERAGEIFS / MAXIFS / MINIFS on table t."""
    r = XB.fx(func, t, crits, col, rnd)
    return (None, None) if r is None else r


def cx(func, t, var, values, text, fixed=(), col=None, fmt="int", rnd=None, note=""):
    """Items for run(): one formula per value of `var` (a column, or (column, op))."""
    out = []
    for v in values:
        vc, op = (var, "=") if isinstance(var, str) else var
        f, val = X(func, t, [(vc, op, v)] + list(fixed), col, rnd)
        if f is None or (isinstance(val, float) and math.isnan(val)):
            continue
        if rnd is not None and fmt == "int":
            val = int(round(val))
        out.append((text.format(v=_lab(v)), f, val, fmt, note))
    return out


def _lab(v):
    if isinstance(v, pd.Timestamp):
        return v.strftime("%d %b %Y")
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)


# ---------------------------------------------------------------- numeric columns for the statistics drills
# key: (table, column) -> (label, kind)  kind: N money · P share · I whole numbers · F decimals
COLS = {
    ("tSalary", "Annual_Salary_NGN"): ("annual salary", "N"),
    ("tStudents", "Final_Score"): ("final exam score", "I"),
    ("tLOS", "LOS_Days"): ("length of stay (days)", "I"),
    ("tOrders", "total_price"): ("order value", "N"),
    ("tHotel", "Room_Rate_NGN"): ("hotel room rate", "N"),
    ("tDash25", "Sales"): ("store sales per line", "N"),
    ("tStudents", "Study_Hours_Wk"): ("weekly study hours", "I"),
    ("tLOS", "Bill_Amount_NGN"): ("hospital bill", "N"),
    ("tHotel", "Days_Ahead"): ("days booked ahead", "I"),
    ("tSalary", "Years_of_Experience"): ("years of experience", "F"),
    ("tStudents", "Lecture_Attendance_Pct"): ("lecture attendance (%)", "I"),
    ("tCensus23", "Inpatients"): ("midnight inpatients", "I"),
    ("tDash25", "Profit"): ("store profit per line", "N"),
    ("tHotel", "Nights"): ("nights per booking", "I"),
    ("tSalary", "Age"): ("respondent age", "I"),
    ("tStudents", "Last_Sem_Score"): ("last semester score", "I"),
    ("tLOS", "Age"): ("patient age", "I"),
    ("tHotel", "Reservation_Value_NGN"): ("reservation value", "N"),
    ("tCustRev", "Net_Revenue"): ("net revenue per buyer", "N"),
    ("tStudents", "Sleep_Hrs_Night"): ("hours of sleep a night", "I"),
    ("tOrders", "quantity"): ("items per order line", "I"),
    ("tStoreBench", "Floor_Area_sqm"): ("store floor area (m²)", "I"),
    ("tCensus23", "Occupancy_Pct"): ("bed occupancy", "P"),
    ("tMonthly", "Sales"): ("monthly chain sales", "N"),
    ("tStudents", "Tutorials_Attended"): ("tutorials attended", "I"),
    ("tStudents", "Exercise_Hrs_Wk"): ("weekly exercise hours", "I"),
    ("tHotel", "Guest_Requests"): ("guest requests", "I"),
    ("tStoreBench", "Sales_2025"): ("store sales 2025", "N"),
    ("tStoreBench", "Annual_Target_2025"): ("store target 2025", "N"),
}
KEYS = list(COLS)


def ser(key):
    t, c = key
    return pd.to_numeric(TB[t][c]).astype(float)


def ref(key):
    return f"{key[0]}[{key[1]}]"


def lab(key):
    return f"the {COLS[key][0]} ({key[0]})"


def vfmt(key, v, spread=False):
    kind = COLS[key][1]
    if kind == "N":
        return N
    if kind == "P":
        return "pct"
    if float(v).is_integer():
        return "int"
    return "dec2"


def mode1(s):
    """MODE.SNGL: the most frequent value; on a tie, the one that appears first in the column (None if no repeats)."""
    vc = s.value_counts()
    if vc.iloc[0] < 2:
        return None
    cnt = s.map(vc)
    return float(s[cnt.idxmax()])


def q(s, k):
    return float(np.percentile(s, k * 100, method="linear"))


def prank(s, x):
    """PERCENTRANK.INC(range, x) for x inside the data, truncated to 3 decimals as Excel does."""
    a = np.sort(np.asarray(s, float))
    n = len(a)
    lo = np.searchsorted(a, x, "left")
    if lo < n and a[lo] == x:
        r = lo / (n - 1)
    else:
        i = lo - 1
        r = (i + (x - a[i]) / (a[i + 1] - a[i])) / (n - 1)
    return math.floor(r * 1000 + 1e-9) / 1000


def stat_items(fn, keys, text, fx, spread=False, fmt=None):
    """One item per column: fn(series) -> value, fx(ref) -> formula text, text(label) -> wording."""
    out = []
    for key in keys:
        s = ser(key)
        v = fn(s)
        if v is None or (isinstance(v, float) and (math.isnan(v) or math.isinf(v))):
            continue
        out.append((text.format(c=lab(key)), fx(ref(key)), v, fmt(key, v) if callable(fmt) else (fmt or vfmt(key, v, spread))))
    return out


def rot(seq, k):
    """The list started at item k (so each section begins with different columns)."""
    k %= len(seq)
    return list(seq[k:]) + list(seq[:k])


# ---------------------------------------------------------------- setup: data sheets, files, the audit case sheet
def _data(k, name, df, dataset, desc, fmts=None, widths=None, used_in="", table=None):
    ref_ = k.b.data(name, df, desc, fmts=fmts, widths=widths, used_in=used_in, table=table)
    k.ds[ref_.table] = dict(kind="table", table=ref_.table, sheet=ref_.sheet, cell="A1", dataset=dataset, book=k.b.filename,
                            path=k.book_path, rows=len(df),
                            hint=f"Click the sheet tab {ref_.sheet} at the bottom of the Excel window.")
    return ref_


def setup(k, b):
    SEEN.clear()
    o = C._obj
    _data(k, "Salary", S, "ETEH Talent Salary Survey", "One salary-survey respondent (Nigerian tech and business roles)",
          fmts={"Annual_Salary_NGN": N, "Years_of_Experience": "dec1"}, used_in="4.1 - 4.4, 4.11, 4.13")
    _data(k, "Students", CV, "Kingsway University Student Results 2024/25",
          "One Kingsway University student (study habits and final score)", used_in="4.1 - 4.4")
    _data(k, "Monthly", MON, "SuperMart Chain Monthly Sales 2022-2025",
          "One month of SuperMart chain sales, Jan 2022 - Dec 2025 (t = month number)",
          fmts={"Month": "date", "Sales": N}, used_in="4.5, 4.7")
    _data(k, "StoreBench", ST, "SuperMart Store Benchmarks 2025", "One SuperMart store: floor area, 2025 target and 2025 sales",
          fmts={"Annual_Target_2025": N, "Sales_2025": N}, used_in="4.2, 4.7, 4.14")
    _data(k, "Orders", o(O), "SuperMart Online Order Lines", "One SuperMart Online order line with its product category",
          fmts={"order_date": "date", "total_price": N, "quantity": "int"},
          widths={"order_id": 19, "customer_id": 12, "category": 12, "order_status": 12, "total_price": 13}, used_in="4.1, 4.2, 4.12")
    _data(k, "LOS", o(LOS), "Mercyland Hospital Inpatient Episodes 2023", "One Mercyland inpatient episode admitted in 2023",
          fmts={"Admit_Date": "date", "Bill_Amount_NGN": N, "Age": "int", "LOS_Days": "int"},
          widths={"Episode_ID": 15, "Department": 22, "Admission_Route": 13, "HMO": 18, "Bill_Amount_NGN": 14},
          used_in="4.1, 4.8, 4.13, 4.14")
    _data(k, "Census", o(C23), "Mercyland Midnight Bed Census 2023",
          "One day of the Mercyland midnight bed census, 2023 (200 staffed beds)",
          fmts={"Census_Date": "date", "Occupancy_Pct": "pct"}, widths={"Census_Date": 12, "Inpatients": 11, "Occupancy_Pct": 12},
          used_in="4.1, 4.8", table="tCensus23")
    _data(k, "Hotel", o(H), "Atlantic Pearl Hotel Reservations",
          "One Atlantic Pearl Hotel reservation, Jul 2023 - Dec 2024 (Is_Cancelled: 1 = cancelled, 0 = stayed)",
          fmts={"Check_In": "date", "Check_In_Year": "gen", "Room_Rate_NGN": N, "Reservation_Value_NGN": N, "Is_Cancelled": "int"},
          widths={"Reservation_ID": 12, "Room_Category": 17, "Sales_Channel": 21, "Reservation_Status": 12, "Room_Rate_NGN": 13,
                  "Reservation_Value_NGN": 14}, used_in="4.1, 4.3, 4.6, 4.9")
    _data(k, "Dash25", o(D25), "SuperMart Stores Sales Lines FY2025", "One SuperMart Stores FY2025 sales line",
          fmts={"Order_Date": "date", "Sales": N, "Profit": N}, widths={"Order_ID": 16, "Store_Name": 24, "Zone": 14, "Category": 15},
          used_in="4.2, 4.7 - 4.12, 4.14")
    _data(k, "CustRev", o(CR), "SuperMart Online Net Revenue by Buyer (Pareto)",
          "One SuperMart Online buyer: net revenue (Delivered + Completed), largest first, with the running share",
          fmts={"Rank": "int", "Net_Revenue": N, "Cum_Revenue": N, "Cum_Share": "pct"},
          widths={"customer_id": 12, "Net_Revenue": 14, "Cum_Revenue": 15}, used_in="4.2")
    k.file("f414_bul", W2D / "SuperMart_Monthly_Sales_Bulletin_2025.pdf", "SuperMart Monthly Sales Bulletin 2025 (PDF)", "4.14",
           hint="Open it in any PDF reader (Edge, Chrome or Adobe Reader).")
    audit_sheet(b.xb)


AUD = "'4.10 Audit Case'"
ZONES = ["South-West", "South-South", "North-Central", "South-East"]


def audit_sheet(b):
    """The colleague's sheet, cell for cell as the slides quote it (zone sales C9:C12, the bad total C13, three planted
    errors in D11, D12 and C13). No fixes are printed here: the answers live on the Solutions sheet only."""
    zn = D25.groupby("Zone").Sales.sum().reindex(ZONES)
    sub = zn.iloc[:3].sum()
    ws = b.wb.add_worksheet("4.10 Audit Case")
    b.toc.append(("4.10 Audit Case", "A colleague's FY2025 zone shares with three planted errors: trace and fix them (4.10.1 - 4.10.4)",
                  "4.10.1 - 4.10.4"))
    F = b.F
    ws.hide_gridlines(1)                                 # gridlines on screen (not on the printed page), as in a new Excel file
    ws.set_column(0, 0, 2)
    ws.set_column(1, 2, 16)
    ws.set_column(3, 5, 15)
    ws.set_column(6, 6, 70)
    ws.write(0, 1, "4.10 Audit Case: FY2025 sales share by zone (as submitted by a colleague)", F["title"] if "title" in F else F["hdr"])
    notes = ["This sheet looks finished, but every submitted share is wrong. Use Trace Precedents, Show Formulas (Ctrl+`) and "
             "Evaluate Formula to find why.",
             "One error is in the Total (C13). One is a typed number in the share column. One is a formula that lost its $ when copied.",
             "Fix them in place: column F turns to OK on every row when the submitted shares match the correct ones.",
             "Correct shares (column E) are computed independently from tDash25. Work on a copy if you want to keep the broken version."]
    for i, t in enumerate(notes):
        ws.merge_range(1 + i, 1, 1 + i, 6, t, F["note"])
    for j, h in enumerate(["Zone", "Sales", "Submitted share", "Correct share", "Check"]):
        ws.write(7, 1 + j, h, F["hdr"])
    nf, pf = b.nf(N), b.nf("pct")
    subm = [zn.iloc[0] / sub, zn.iloc[1] / sub, 0.15, 1.0]
    for i, z in enumerate(ZONES):
        r, x = 8 + i, 9 + i
        ws.write(r, 1, z, F["cell"])
        ws.write_formula(r, 2, f"=SUMIF(tDash25[Zone],B{x},tDash25[Sales])", nf, float(zn[z]))
        if i < 2:
            ws.write_formula(r, 3, f"=C{x}/$C$13", pf, float(subm[i]))
        elif i == 2:
            ws.write_number(r, 3, 0.15, pf)
        else:
            ws.write_formula(r, 3, "=C12/C12", pf, 1.0)
        ws.write_formula(r, 4, f"=C{x}/SUM($C$9:$C$12)", pf, float(zn[z] / zn.sum()))
        ws.write_formula(r, 5, f'=IF(ABS(D{x}-E{x})<0.0005,"OK","ERROR")', F["cell"], "ERROR")
    ws.write(12, 1, "Total", F["hdr"])
    ws.write_formula(12, 2, "=SUM(C9:C11)", nf, float(sub))
    ws.write_formula(12, 3, "=SUM(D9:D12)", pf, float(sum(subm)))
    ws.write_formula(12, 4, "=SUM(E9:E12)", pf, 1.0)
    return zn, sub
