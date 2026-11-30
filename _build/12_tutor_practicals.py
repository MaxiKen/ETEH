"""Build the Tutor Practicals workbooks: ETEH_Bootcamp_Pack/00_Tutor_Practicals/ETEH_Week<N>_Practicals.xlsx

One small, simple example per slide topic (Weeks 1-4). Usage: python3 _build/12_tutor_practicals.py [1 2 3 4]
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "prac"))
sys.path.insert(0, HERE)
from pkit import build_book  # noqa: E402

OUT = os.path.join(os.path.dirname(HERE), "ETEH_Bootcamp_Pack", "00_Tutor_Practicals")
TITLES = {1: "Week 1 · Foundations", 2: "Week 2 · Power Query, Functions & PivotTables",
          3: "Week 3 · Databases, Data Model & Dashboards", 4: "Week 4 · Statistics, Forecasting, Reporting & AI"}
ALLOW = {}   # topic task keys whose error result is intended

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    weeks = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4]
    bad = 0
    for w in weeks:
        mod = importlib.import_module(f"w{w}")
        path = os.path.join(OUT, f"ETEH_Week{w}_Practicals.xlsx")
        _, fails = build_book(path, w, f"ETEH Excel Data Analytics Bootcamp · {TITLES[w]}", mod.MODULES, ALLOW.get(w, ()))
        bad += len(fails)
    sys.exit(1 if bad else 0)
