"""Edition 4 · Week 1 Section Examples: tutor section › student section › solutions on every module sheet.

Progression for Week 1
    1.1 - 1.4  words and ideas only: students read small tables; no formulas, no functions
    1.5 - 1.6  find your way round Excel: Name Box, status bar, formatting tools; still no formulas
    1.7        first formulas on a plain range, then functions (SUM, MAX, AVERAGE, COUNT, COUNTA, MIN, COUNTIF)
    1.8        Excel tables and structured references, sort, filter, remove duplicates, Total Row
    1.9        the twelve tidy data laws, checked on the raw store export
"""
from __future__ import annotations

import re

import pandas as pd

import w1_data as W
from v4kit import Kit
import v4w1a as A
import v4w1b as B
import v4w1c as C
import v4w1x_a as XA
import v4w1x_b as XB


def build(b):
    k = Kit(b)
    k.extras.update(XA.EXTRAS)
    k.extras.update(XB.EXTRAS)
    mods = [
        ("1.1", "1.1 Intro to Analytics", "Introduction to Data Analytics",
         "Data, information, data analytics, why we analyse data, the analyst's role, asking the right question, general "
         "and domain knowledge, and deciding from evidence rather than assumptions.", A.m11),
        ("1.2", "1.2 Types of Analytics", "Types of Data Analytics",
         "The four types: descriptive (what happened), diagnostic (why), predictive (what might happen) and prescriptive "
         "(what should be done).", A.m12),
        ("1.3", "1.3 Analytics Process", "The Data Analytics Process",
         "The eight stages from defining the problem to communicating results, data quality and common mistakes.", A.m13),
        ("1.4", "1.4 Industry Applications", "Applications of Data Analytics Across Industries",
         "How retail, education, healthcare, banking, government, marketing, HR, logistics and mining use data.", A.m14),
        ("1.5", "1.5 Excel Interface", "Introduction to Microsoft Excel",
         "Editions, platforms, file formats, saving safely, the parts of the Excel window, the grid, navigating and sheet tabs.",
         B.m15),
        ("1.6", "1.6 Working with Data", "Working with Data in Excel",
         "Entering values, data types, editing, Paste Special, AutoFill, Flash Fill, formatting, Freeze Panes, printing, "
         "Find & Replace, Go To Special and Data Validation.", B.m16),
        ("1.7", "1.7 Formulas & Functions", "Excel Formulas and Core Functions",
         "Formulas start with =, operators and BODMAS, relative and absolute references (F4), basic measures, the six "
         "essential functions, COUNTIF with Insert Function, and error values.", C.m17),
        ("1.8", "1.8 Excel Tables", "Organising Data with Excel Tables",
         "Datasets, records and variables, Ctrl+T, table names, structured references, sorting, filtering, Remove "
         "Duplicates, calculated columns and the Total Row.", C.m18),
        ("1.9", "1.9 Tidy Data Laws", "Twelve Tidy Data Laws",
         "The twelve laws that keep data easy to analyse, checked on the raw store export tDirtySales.", C.m19),
    ]
    ms = [k.module(code, sheet, title, learned) for code, sheet, title, learned, _ in mods]

    st = W.table("tStores25")
    stu = W.table("tStudents")
    sales = W.table("tSales")
    dirty = W.table("tDirtySales").copy()
    iso = re.compile(r"\d{4}-\d\d-\d\d$")
    dirty["Order_Date"] = [pd.Timestamp(v) if isinstance(v, str) and iso.match(v) else v for v in dirty.Order_Date]

    k.data("Stores25", st.drop(columns=["Margin", "Attainment"]), "SuperMart Store Results FY2025",
           "One SuperMart store, financial year 2025 (12 stores)",
           fmts={"Sales": "naira", "Profit": "naira", "Target": "naira", "Orders": "int"},
           widths={"Store_Name": 27, "Store_Manager": 18, "Sales": 14, "Profit": 13, "Target": 14},
           used_in="1.1, 1.5 - 1.9",
           calc={"Margin": ("=[@Profit]/[@Sales]", "pct", st.Margin.tolist()),
                 "Attainment": ("=[@Sales]/[@Target]", "pct", st.Attainment.tolist())})
    k.data("Students", stu, "Kingsway University Student Results 2024/2025 Semester 1",
           "One Kingsway University student, 2024/2025 first semester", fmts={"Level": "gen"}, used_in="1.7, 1.8")
    k.data("Sales", sales, "SuperMart Sales Lines 2022-2025",
           "One SuperMart sales line (one product on one order), 2022-2025",
           fmts={"Row_ID": "gen", "Order_Date": "date", "Sales": "naira", "Profit": "naira", "Discount": "pct0"},
           widths={"Order_ID": 16, "Customer_Name": 20, "Store_Name": 26, "Category": 15}, used_in="1.8")
    k.data("DirtySales", dirty, "SuperMart Raw Store Export FY2025 (untidy)",
           "One line of the raw FY2025 store export, exactly as received (deliberately untidy)",
           fmts={"Order_Date": "date", "Row_ID": "gen"}, widths={"Order_ID": 16, "Store_Name": 26, "Zone": 16},
           used_in="1.5, 1.6, 1.9")

    for m, (*_, fn) in zip(ms, mods):
        fn(m, k)
    k.done()
