"""Edition 4 · Week 3 Section Examples: every mini-section = TUTOR block, then YOUR TURN; answers only on Solutions.

Progression for Week 3 (Weeks 1-2 skills assumed)
    3.1        database words on SuperMart_Online.db: tables, keys, relational vs flat, types, views, star schema
    3.2        SQL in DB Browser: every SQL result is checked on the Solutions sheet with COUNTIFS / SUMIFS on the data sheets
    3.3        bringing the database into Excel (ODBC or CSV)
    3.4        Power Query merge (join kinds) and append on the SuperMart Online CSV files
    3.5        the Data Model, relationships, fact and dimension tables, the date table
    3.6A/B     Data Model PivotTables (no DAX): students build them; the numbers are checked with SUMIFS / COUNTIFS
    3.7        chart anatomy and the 14 chart types (ordinary charts drawn from small live tables)
    3.8 - 3.9  dashboard development and the three blueprints
    3.10       profiling a raw file extract, then PivotTables and a dashboard
Excel 2019 safety: no live FILTER / UNIQUE / XLOOKUP / SORT / LET; no PivotTable or slicer parts written into the file.
"""
from __future__ import annotations

from v4kit import Kit
import v4w3k as K

MODS = [
    ("3.1", "3.1 Database Basics", "Database Fundamentals",
     "Databases, tables, rows and fields, primary and foreign keys, relational vs flat files, why relational databases cope as "
     "data grows, the SuperMart table map, data types, views, and the star schema.", ("v4w3a", "m31")),
    ("3.2", "3.2 SQL with SQLite", "Introduction to SQL and SQLite",
     "SQL and SQLite, DB Browser (Database Structure, Browse Data, Execute SQL) and queries: SELECT, FROM, WHERE, AND / OR / "
     "NOT, ORDER BY, LIMIT, GROUP BY, a two-table JOIN, DISTINCT and multi-line queries.", ("v4w3a", "m32")),
    ("3.3", "3.3 ODBC Connections", "Connecting Excel to Databases with ODBC",
     "ODBC and drivers, configuring a connection, credentials, importing a table vs writing SQL, refreshing, troubleshooting, "
     "the CSV export route and analysing the imported table.", ("v4w3b", "m33")),
    ("3.4", "3.4 Merge & Append", "Merging and Appending in Power Query",
     "Merge vs append, inner, left outer, full outer and left anti joins, expand vs aggregate, the Cartesian trap, appending "
     "two or more tables and cleaning join keys.", ("v4w3b", "m34")),
    ("3.5", "3.5 Data Model & Star", "The Excel Data Model and Star Schema",
     "The Data Model, relationships and cardinality, fact and dimension tables, the date table, model housekeeping and why "
     "relationships beat VLOOKUP columns.", ("v4w3c", "m35")),
    ("3.6A", "3.6A Data Model Pivots", "Power Pivot and Data Model PivotTables",
     "Power Pivot, PivotTables from the Data Model, fields from related tables, helper columns in Power Query, Sum / Count / "
     "Average, Distinct Count, % of Grand Total, ratios, bands and Group By.", ("v4w3c", "m36a")),
    ("3.6B", "3.6B KPIs & Time", "KPIs and Time Comparisons with PivotTables",
     "Years and months from the date table, year to date, growth, % of column total, naming and formatting value fields, "
     "retail / hospital / university KPIs and checking a PivotTable.", ("v4w3d", "m36b")),
    ("3.7", "3.7 Chart Types", "Chart Anatomy and the 14 Excel Chart Types",
     "What makes a chart effective, chart parts (axes, legend, labels, titles) and when to use each of the 14 chart types.",
     ("v4w3d", "m37")),
    ("3.8", "3.8 Dashboard Build", "Dashboard Development",
     "Dashboard purpose and design principles, planning, layout, colour, KPI cards, slicers and timelines, interaction, "
     "printing, accessibility and the QA checklist.", ("v4w3e", "m38")),
    ("3.9", "3.9 Blueprints", "Three Dashboard Blueprints",
     "The SuperMart retail, Kingsway progression and Mercyland operations dashboards.", ("v4w3e", "m39")),
    ("3.10", "3.10 Files to Dashboards", "File Extracts into Power Query, PivotTables and Dashboards",
     "Profiling an extract, staging it in DB Browser, SQL checks, cleaning in Power Query, hospital KPIs in a PivotTable and "
     "reconciling a governed dashboard.", ("v4w3e", "m310")),
]


def build(b):
    import importlib
    k = Kit(b)
    todo = []
    for code, sheet, title, learned, (modname, fn) in MODS:
        try:
            f = getattr(importlib.import_module(modname), fn)
        except (ModuleNotFoundError, AttributeError):
            continue                       # module not written yet (work in progress)
        todo.append((k.module(code, sheet, title, learned), f))
    K.setup(k, b)
    import v4w3x
    k.extras.update(v4w3x.EXTRAS)
    import v4xkit
    v4xkit.reserve(k, 3)
    for m, f in todo:
        f(m, k)
    if v4xkit.save(k, 3):
        print("WARNING: Week 3 base formulas changed - build Week 3 once more so the extras avoid them")
    k.done()
