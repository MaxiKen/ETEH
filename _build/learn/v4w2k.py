"""Edition 4 · Week 2 shared data, facts and helpers (used by v4w2a ... v4w2f).

Data_ sheets of the Week 2 Section Examples workbook (every table starts in cell A1 of its sheet):
    Data_Stores   tStores    the 12 SuperMart stores with FY2025 target and sales
    Data_Sales25  tSales25   clean SuperMart sales lines FY2025 (3,312)
    Data_Dirty25  tDirty25   SuperMart_Sales_2025_DIRTY.csv as Excel opens it (3,387 lines, untidy on purpose)
    Data_Deliv25  tDeliv25   SuperMart_Deliveries_2025_DIRTY.csv (41 lines, untidy on purpose)
    Data_Adm23    tAdm23     Mercyland admissions 2023 from the pipe-delimited file (12,626)
    Data_SM       tSM        clean SuperMart sales lines 2022-2025 (9,994): the PivotTable source

Week 1 skills are assumed: SUM, AVERAGE, COUNT, COUNTA, MAX, MIN, COUNTIF, tables, structured references, sort, filter.
Every student formula repeats the worked example just above it with one thing changed.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache

import numpy as np
import pandas as pd

import w2_data as W
from common import CORE, W2D

import sys as _sys
import os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "tut"))
import t2common as C  # noqa: E402

D = C.data()
ST, S25, DR, A, SM = D.ST, D.S, D.DR, D.A, D.SM
DL = W.table("tDeliv25")
FILES, MF, WEB, BUL = D.FILES, D.MF, D.WEB, D.BUL
N = "naira"
STORES = list(ST.Store_Name)
ZONES = ["South-West", "South-South", "North-Central", "South-East"]
CATS = ["Furniture", "Office Supplies", "Technology"]


def naira(v):
    return f"₦{v:,.0f}"


def m_(v):
    return f"₦{v / 1e6:,.1f}m"


def practical(m, title, steps):
    m.steps(steps, label="PRACTICAL  ·  " + title + "  (the tutor does it live; everyone follows in Excel)")


def py(v):
    return v.item() if hasattr(v, "item") else v


# ---------------------------------------------------------------- Excel-like counting on mixed columns
def is_num(v):
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, bool) and not pd.isna(v)


def is_txt(v):
    return isinstance(v, str)


def blank(v):
    return v is None or (isinstance(v, float) and np.isnan(v)) or v == ""


def countif_eq(series, text):
    """COUNTIF(range,"text"): whole-cell match, case-insensitive (no wildcards in `text`)."""
    t = text.lower()
    return int(sum(isinstance(v, str) and v.lower() == t for v in series))


def countif_wild(series, pattern):
    """COUNTIF with * wildcards (case-insensitive)."""
    rx = re.compile("^" + ".*".join(re.escape(p) for p in pattern.lower().split("*")) + "$", re.S)
    return int(sum(isinstance(v, str) and bool(rx.match(v.lower())) for v in series))


# ---------------------------------------------------------------- facts read from the practice files
@lru_cache(None)
def facts():
    f = {}
    # pipe-delimited Mercyland file
    with open(W2D / "Mercyland_Episodes_2023_Pipe_Delimited.txt", encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    f["pipe_header"] = lines[0].split("|")
    f["pipe_rows"] = len(lines) - 1
    f["pipe_line1"] = lines[1]
    # EU semicolon targets
    raw = (W2D / "SuperMart_Store_Targets_EU_Semicolon.csv").read_bytes().decode("cp1252")
    eu = [ln.split(";") for ln in raw.splitlines() if ln.strip()]
    f["eu_header"], f["eu_rows"] = eu[0], eu[1:]
    # JSON sellers
    js = json.loads((W2D / "SuperMart_Online_Sellers.json").read_text(encoding="utf-8"))
    recs = js if isinstance(js, list) else next(v for v in js.values() if isinstance(v, list))
    f["json_n"] = len(recs)
    f["json_keys"] = list(recs[0].keys())
    f["json_first"] = recs[0]
    f["json_top"] = list(js.keys()) if isinstance(js, dict) else []
    # online workbook
    import openpyxl
    wb = openpyxl.load_workbook(W2D / "SuperMart_Online_Export_RAW.xlsx", read_only=True)
    f["online"] = {ws.title: (ws.max_row - 1, ws.max_column) for ws in wb.worksheets}
    f["online_headers"] = {ws.title: [c.value for c in next(ws.iter_rows(max_row=1))] for ws in wb.worksheets}
    wb.close()
    # dirty CSV as plain text
    rawcsv = pd.read_csv(W2D / "SuperMart_Sales_2025_DIRTY.csv", dtype=str, keep_default_na=False, encoding="utf-8-sig")
    f["dirty_raw"] = rawcsv
    nb = rawcsv[~(rawcsv == "").all(axis=1)]
    f["dirty_blank"] = len(rawcsv) - len(nb)
    f["dirty_after_dedup"] = len(nb.drop_duplicates())
    # monthly folder
    months = sorted((W2D / "SuperMart_Monthly_Sales_2025").glob("*.csv"))
    f["month_files"] = [p.name for p in months]
    f["month_rows"] = [len(pd.read_csv(p)) for p in months]
    f["stores_csv_rows"] = len(pd.read_csv(CORE / "SuperMart_Stores_Sales_2022_2025.csv"))
    f["kings_rows"] = len(pd.read_csv(CORE / "Kingsway_Student_Results.csv"))
    f["mercy_dirty_rows"] = len(pd.read_csv(W2D / "Mercyland_Episodes_2023_DIRTY.csv", dtype=str))
    f["deliv_rows"] = len(DL)
    return f


def setup(k, b):
    """Data_ sheets and the practice files of every module (called once by v4w2.build)."""
    sales_fmt = {"Row_ID": "gen", "Order_Date": "date", "Ship_Date": "date", "Sales": N, "Quantity": "int",
                 "Discount": "pct0", "Profit": N, "Year": "gen"}
    k.data("Stores", ST, "SuperMart Stores Directory and Targets FY2025", "One SuperMart store with its FY2025 target and sales",
           fmts={"Opened": "date", "Floor_Area_sqm": "int", "Target_2025": N, "Sales_2025": N},
           widths={"Store_Name": 27, "Store_Manager": 18, "Target_2025": 15, "Sales_2025": 15}, used_in="2.1 - 2.11")
    k.data("Sales25", S25, "SuperMart Sales Lines FY2025 (clean)", "One clean SuperMart sales line in FY2025",
           fmts=sales_fmt, widths={"Product_Name": 40, "Store_Name": 26, "Customer_Name": 18}, used_in="2.2 - 2.10")
    k.data("Dirty25", DR, "SuperMart Raw Sales Export FY2025 (DIRTY)",
           "One line of SuperMart_Sales_2025_DIRTY.csv exactly as Excel opens it (untidy on purpose)",
           fmts={"Order_Date": "date", "Ship_Date": "date", "Row_ID": "gen"},
           widths={"Store_Name": 26, "Customer_Name": 18, "Product_Name": 34}, used_in="2.1 - 2.7")
    k.data("Deliv25", DL, "SuperMart Supplier Deliveries Q1 2025 (DIRTY)",
           "One line of SuperMart_Deliveries_2025_DIRTY.csv as Excel opens it (three monthly exports pasted together)",
           fmts={"Delivery_Date": "date", "Supplier_Phone": "gen", "Waybill_No": "gen", "Cost_NGN": "int"},
           widths={"Supplier": 26, "Note": 30, "Waybill_No": 17}, used_in="2.5")
    k.data("Adm23", A, "Mercyland Hospital Admissions 2023",
           "One Mercyland admission in 2023, from the pipe-delimited file (14 of its 22 columns)",
           fmts={"Admit_Date": "date", "Discharge_Date": "date", "Bill_Amount_NGN": N, "Age": "gen", "LOS_Days": "gen"},
           widths={"Episode_ID": 15, "Patient_Name": 22, "Department": 22, "Consultant_Name": 22, "HMO": 18},
           used_in="2.1, 2.3, 2.8, 2.10, 2.11")
    k.data("SM", SM, "SuperMart Sales Lines 2022-2025", "One clean SuperMart sales line, 2022-2025 (the PivotTable source)",
           fmts=sales_fmt, widths={"Product_Name": 40, "Store_Name": 26, "Customer_Name": 18}, used_in="2.10, 2.11")

    def F(key, name, dataset, code, hint=None, src=None):
        return k.file(key, src or (W2D / name), dataset, code, hint=hint)

    # module 2.1
    F("f21_dirty", "SuperMart_Sales_2025_DIRTY.csv", "SuperMart Raw Sales Export FY2025 (DIRTY)", "2.1")
    F("f21_pipe", "Mercyland_Episodes_2023_Pipe_Delimited.txt", "Mercyland Hospital Admissions 2023 (pipe-delimited)", "2.1")
    F("f21_eu", "SuperMart_Store_Targets_EU_Semicolon.csv", "SuperMart Store Targets 2025 (European format)", "2.1",
      hint="Open it in Notepad first (right-click › Open with › Notepad) to see the raw text.")
    F("f21_json", "SuperMart_Online_Sellers.json", "SuperMart Online Sellers (JSON from an API)", "2.1")
    F("f21_online", "SuperMart_Online_Export_RAW.xlsx", "SuperMart Online Export (5 sheets, RAW)", "2.1")
    # module 2.2
    F("f22_dirty", "SuperMart_Sales_2025_DIRTY.csv", "SuperMart Raw Sales Export FY2025 (DIRTY)", "2.2")
    # module 2.3
    F("f23_month", "SuperMart_Monthly_Sales_2025", "SuperMart Monthly Sales FY2025 (12 CSV files)", "2.3",
      hint="A folder: Get Data › From File › From Folder, then pick this folder (not a file inside it).")
    F("f23_online", "SuperMart_Online_Export_RAW.xlsx", "SuperMart Online Export (5 sheets, RAW)", "2.3")
    F("f23_dirty", "SuperMart_Sales_2025_DIRTY.csv", "SuperMart Raw Sales Export FY2025 (DIRTY)", "2.3")
    F("f23_pipe", "Mercyland_Episodes_2023_Pipe_Delimited.txt", "Mercyland Hospital Admissions 2023 (pipe-delimited)", "2.3")
    F("f23_hist", "SuperMart_Stores_Sales_2022_2025.csv", "SuperMart Sales Lines 2022-2025", "2.3",
      src=CORE / "SuperMart_Stores_Sales_2022_2025.csv")
    # module 2.4
    F("f24_html", "SuperMart_Stores_Directory.html", "SuperMart Stores Directory (web page)", "2.4",
      hint="Double-click it to open it in your browser; in Excel use Data › From Web with its file:/// path.")
    F("f24_pdf", "SuperMart_Monthly_Sales_Bulletin_2025.pdf", "SuperMart Monthly Sales Bulletin 2025 (PDF)", "2.4")
    # module 2.5 / 2.6
    F("f25_deliv", "SuperMart_Deliveries_2025_DIRTY.csv", "SuperMart Supplier Deliveries Q1 2025 (DIRTY)", "2.5")
    F("f26_dirty", "SuperMart_Sales_2025_DIRTY.csv", "SuperMart Raw Sales Export FY2025 (DIRTY)", "2.6")
    # module 2.9 / 2.11
    F("f29_mercy", "Mercyland_Episodes_2023_DIRTY.csv", "Mercyland Hospital Admissions 2023 (DIRTY, old EMR)", "2.9")
    F("f29_kings", "Kingsway_Student_Results.csv", "Kingsway University Student Results", "2.9",
      src=CORE / "Kingsway_Student_Results.csv")
    F("f211_kings", "Kingsway_Student_Results.csv", "Kingsway University Student Results", "2.11",
      src=CORE / "Kingsway_Student_Results.csv")


def xl_count(series):
    """COUNT(range): numbers and real dates."""
    return int(sum(is_num(v) or isinstance(v, (pd.Timestamp,)) or hasattr(v, "year") for v in series))


def xl_counta(series):
    return int(sum(not blank(v) for v in series))
