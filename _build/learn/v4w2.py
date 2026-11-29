"""Edition 4 · Week 2 Section Examples: every mini-section = TUTOR block, then YOUR TURN; answers only on Solutions.

Progression for Week 2 (Week 1 skills assumed: SUM, AVERAGE, COUNT, COUNTA, MAX, MIN, COUNTIF, tables, structured references)
    2.1 - 2.4  importing files and Power Query: read what Excel / Power Query shows, check it with Week 1 functions
    2.5        cleaning in Excel: each cleaning function is shown in a worked example before students use it
    2.6 - 2.7  Power Query transforms; choosing Excel or Power Query
    2.8A/B     the 61 functions: one worked example each, then the same steps with one thing changed
               (Excel 365-only functions are shown with typed results and a 2019-safe equivalent)
    2.9        M language
    2.10-2.11  PivotTables and PivotCharts on tSM (students build them; the answers are checked with SUMIFS / COUNTIFS)
"""
from __future__ import annotations

from v4kit import Kit
import v4w2k as K

MODS = [
    ("2.1", "2.1 External Formats", "Understanding External Data Sources",
     "External data, file formats, importing workbooks, CSV and TXT files, delimiters and text qualifiers, safe import, "
     "locale and encoding.", ("v4w2a", "m21")),
    ("2.2", "2.2 Power Query Intro", "Introduction to Power Query",
     "What Power Query is, why automate, Power Query vs cell cleaning, ETL, the editor and its parts, Applied Steps, "
     "column profiling, managing queries and loading.", ("v4w2a", "m22")),
    ("2.3", "2.3 Connect & Combine", "Connecting and Importing with Power Query",
     "Connecting to workbooks, CSV and text files, several sheets, a folder of files, file paths and source settings, "
     "refreshing.", ("v4w2b", "m23")),
    ("2.4", "2.4 Web & PDF Sources", "Web and PDF Data Sources",
     "Inspecting a web page, importing a PDF table, unpivoting the bulletin and reconciling it to the ledger.",
     ("v4w2b", "m24")),
    ("2.5", "2.5 Excel Cleaning", "Data Cleaning with Excel",
     "Dirty data, the 20 common problems, duplicates, Find & Replace, numbers stored as text, TRIM and CLEAN, categories, "
     "dates, missing values, impossible values, blank rows, repeated headers, Text to Columns, units, IDs, lookup codes and "
     "verification.", ("v4w2c", "m25")),
    ("2.6", "2.6 PQ Transforms", "Cleaning and Transforming in Power Query",
     "Removing rows and columns, blanks and duplicates, filtering, replacing, types with locale, split, merge, trim, extract, "
     "conditional, custom and index columns, Group By, pivot and unpivot, nulls, sort, rename, Applied Steps, refresh.",
     ("v4w2d", "m26")),
    ("2.7", "2.7 Excel vs PQ", "Excel vs Power Query Cleaning",
     "Manual cleaning, automated cleaning, reproducibility, auditability, choosing the tool, a side-by-side comparison.",
     ("v4w2d", "m27")),
    ("2.8A", "2.8A Functions 1-30", "The 61 Analytical Excel Functions (1-30)",
     "SUM to TEXTJOIN: conditional totals and counts, MEDIAN, MODE, LARGE, SMALL, rounding, ABS, IF, IFS, AND, OR, NOT, "
     "IFERROR, TEXT, CONCAT and TEXTJOIN.", ("v4w2e", "m28a")),
    ("2.8B", "2.8B Functions 31-61", "Text, Date, Lookup and Dynamic Array Functions",
     "LEFT to SORTBY: text functions, dates and working days, VLOOKUP, XLOOKUP, INDEX and MATCH, and the dynamic arrays.",
     ("v4w2f", "m28b")),
    ("2.9", "2.9 M Language", "M Language",
     "What M is, case sensitivity, syntax, data types, let … in, the formula bar, the Advanced Editor and M functions.",
     ("v4w2g", "m29")),
    ("2.10", "2.10 PivotTables", "PivotTables",
     "What a PivotTable is, data requirements, the four areas, creating one, values and aggregations, filters, grouping, "
     "Show Values As, formatting, sorting, refreshing, slicers and timelines.", ("v4w2h", "m210")),
    ("2.11", "2.11 PivotCharts", "PivotCharts",
     "PivotCharts, how they differ from normal charts, creating one, field buttons, the linked pivot, formatting, chart "
     "types, filtering and practical examples.", ("v4w2h", "m211")),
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
    import v4w2x
    import v4xkit
    k.extras.update(v4w2x.EXTRAS)
    v4xkit.reserve(k, 2)
    for m, f in todo:
        f(m, k)
    if v4xkit.save(k, 2):
        print("WARNING: Week 2 base formulas changed - build Week 2 once more so the extras avoid them")
    k.done()
