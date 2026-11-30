"""Build the Tutor Practicals workbooks: ETEH_Bootcamp_Pack/00_Tutor_Practicals/ETEH_Week<N>_Practicals.xlsx

One small, simple example per slide topic (Weeks 1-4). Usage: python3 _build/12_tutor_practicals.py [1 2 3 4]
"""
import importlib
import subprocess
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

def check_table_names(path):
    """Excel refuses a file whose table names look like cell addresses (tPc2 = column TPC, row 2) or repeat."""
    import re
    import zipfile
    from xlsxwriter.utility import xl_cell_to_rowcol
    z = zipfile.ZipFile(path)
    names = [re.search(r'displayName="([^"]+)"', z.read(n).decode()).group(1) for n in z.namelist() if n.startswith("xl/tables/")]
    bad = []
    for n in names:
        m = re.fullmatch(r"([A-Za-z]{1,3})(\d+)", n)
        if (m and xl_cell_to_rowcol(n.upper())[1] < 16384) or re.fullmatch(r"[RrCc]\d*", n):
            bad.append(n)
    bad += sorted({n for n in names if [x.lower() for x in names].count(n.lower()) > 1})
    for n in bad:
        print("   PROBLEM table name", n)
    return len(bad)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    weeks = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4]
    bad = 0
    for w in weeks:
        mod = importlib.import_module(f"w{w}")
        os.makedirs(os.path.join(OUT, f"Week{w}_Data"), exist_ok=True)
        importlib.import_module(f"p{w}").write(os.path.join(OUT, f"Week{w}_Data"))
        path = os.path.join(OUT, f"ETEH_Week{w}_Practicals.xlsx")
        _, fails = build_book(path, w, f"ETEH Excel Data Analytics Bootcamp · {TITLES[w]}", mod.MODULES, ALLOW.get(w, ()))
        bad += len(fails)
        bad += check_table_names(path)
        r = subprocess.run([sys.executable, os.path.join(HERE, "prac", "scan_ii.py"), str(w)], capture_output=True, text=True, cwd=HERE)
        if not r.stdout.strip().endswith(": 0"):
            print(r.stdout.strip())
            bad += 1
    sys.exit(1 if bad else 0)
