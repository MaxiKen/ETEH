"""Edition 4 naming standard: one-off literal rename across the build sources (run once; kept for the record).

Standard
  Slides           ETEH_Week<N>_Slides_<Topic>.pptx                (pack root)
  Week folders     Week_1 … Week_5                                  (in each of the four top folders)
  Workbooks        ETEH_Week<N>_Section_Examples.xlsx, ETEH_Week<N>_Assignment.xlsx, ETEH_Week<N>_Assignment_Answer_Key.xlsx
  Module files     Module_<M.m>_Files/                              (next to the Section Examples workbook)
  Capstones        Capstone_<n>_<Org>_<Subject>/ETEH_Capstone<n>_Solution.xlsx, ETEH_Capstone<n>_Instructor_Brief.pdf
  Projects         Project_<n>_<Org>_<Subject>/ETEH_Project<n>_Brief.pdf, ETEH_Project<n>_Workbook.xlsx
  Data files       <Org>_<Subject>[_<Period>][_<STATE>].<ext>      Title_Case words; STATE in capitals (RAW, DIRTY, SENSITIVE)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = {"legacy", "05_update_slides.py", "06_revise_slides.py", "v4_rename.py", "__pycache__", "_stage"}

LIT = [
    # instructor capstones
    ("Capstone1_SuperMart_Stores_SOLUTION.xlsx", "ETEH_Capstone1_Solution.xlsx"),
    ("Capstone2_Kingsway_SOLUTION.xlsx", "ETEH_Capstone2_Solution.xlsx"),
    ("Capstone3_Mercyland_SOLUTION.xlsx", "ETEH_Capstone3_Solution.xlsx"),
    ("Capstone1_Instructor_Brief.pdf", "ETEH_Capstone1_Instructor_Brief.pdf"),
    ("Capstone2_Instructor_Brief.pdf", "ETEH_Capstone2_Instructor_Brief.pdf"),
    ("Capstone3_Instructor_Brief.pdf", "ETEH_Capstone3_Instructor_Brief.pdf"),
    ("Capstone3_Extraction_Queries.sql", "ETEH_Capstone3_Extraction_Queries.sql"),
    ("Capstone1_SuperMart_Stores", "Capstone_1_SuperMart_Stores"),
    ("Capstone2_Kingsway_University", "Capstone_2_Kingsway_University"),
    ("Capstone3_Mercyland_Hospital", "Capstone_3_Mercyland_Hospital"),
    # student projects (files first, then folders)
    ("Project1_SuperMart_Online_SQL_Workbook.xlsx", "ETEH_Project1_Workbook.xlsx"),
    ("Project2_AtlanticPearl_Hotel_Workbook.xlsx", "ETEH_Project2_Workbook.xlsx"),
    ("Project3_Mercyland_Diabetes_Screening_Workbook.xlsx", "ETEH_Project3_Workbook.xlsx"),
    ("Project4_Talent_Salary_Benchmark_Workbook.xlsx", "ETEH_Project4_Workbook.xlsx"),
    ("Project1_SuperMart_Online_SQL_KEY.sql", "ETEH_Project1_Answer_Key.sql"),
    ("Project1_SuperMart_Online_SQL_KEY.xlsx", "ETEH_Project1_Answer_Key.xlsx"),
    ("Project2_AtlanticPearl_Hotel_KEY.xlsx", "ETEH_Project2_Answer_Key.xlsx"),
    ("Project3_Mercyland_Diabetes_Screening_KEY.xlsx", "ETEH_Project3_Answer_Key.xlsx"),
    ("Project4_Talent_Salary_Benchmark_KEY.xlsx", "ETEH_Project4_Answer_Key.xlsx"),
    ("Project1_SQL_Template.sql", "ETEH_Project1_SQL_Template.sql"),
    ("Project1_Brief.pdf", "ETEH_Project1_Brief.pdf"), ("Project2_Brief.pdf", "ETEH_Project2_Brief.pdf"),
    ("Project3_Brief.pdf", "ETEH_Project3_Brief.pdf"), ("Project4_Brief.pdf", "ETEH_Project4_Brief.pdf"),
    ("Project1_SuperMart_Online_SQL", "Project_1_SuperMart_Online_SQL"),
    ("Project2_AtlanticPearl_Hotel", "Project_2_AtlanticPearl_Hotel"),
    ("Project3_Mercyland_Diabetes_Screening", "Project_3_Mercyland_Diabetes_Screening"),
    ("Project4_Talent_Salary_Benchmark", "Project_4_Talent_Salary_Benchmark"),
    ('f"{NAME}_Workbook.xlsx"', 'f"ETEH_Project{NAME[8]}_Workbook.xlsx"'),
    ('f"{NAME}_KEY.xlsx"', 'f"ETEH_Project{NAME[8]}_Answer_Key.xlsx"'),
    ("Student_Project_Keys", "Project_Answer_Keys"),
    # weeks, workbooks, keys
    ("Week_5_Capstone", "Week_5"),
    ("ETEH_Capstone_Section_Examples", "ETEH_Week5_Section_Examples"),
    ("_ANSWER_KEY", "_Answer_Key"),
    # decks
    ("ETEH_Vol1_Week1_Foundations_Slides", "ETEH_Week1_Slides_Foundations"),
    ("ETEH_Vol2_Week2_PowerQuery_Pivots_Slides", "ETEH_Week2_Slides_PowerQuery_PivotTables"),
    ("ETEH_Vol3_Week3_Databases_PowerQuery_Dashboards_Slides", "ETEH_Week3_Slides_Databases_Dashboards"),
    ("ETEH_Vol4_Week4_Stats_Forecast_AI_Slides", "ETEH_Week4_Slides_Statistics_Forecasting_AI"),
    ("ETEH_Vol5_Capstone_Career_Slides", "ETEH_Week5_Slides_Capstone_Career"),
    # data files
    ("supermart_online_01_schema.sql", "SuperMart_Online_Schema.sql"),
    ("supermart_online_02_data.sql", "SuperMart_Online_Data.sql"),
    ("mercyland_hospital_schema.sql", "Mercyland_Hospital_Schema.sql"),
    ("supermart_online.db", "SuperMart_Online.db"),
    ("mercyland_hospital.db", "Mercyland_Hospital.db"),
    ("SuperMart_Online_customers", "SuperMart_Online_Customers"),
    ("SuperMart_Online_products", "SuperMart_Online_Products"),
    ("SuperMart_Online_sellers", "SuperMart_Online_Sellers"),
    ("SuperMart_Online_RAW_Export", "SuperMart_Online_Export_RAW"),
    ("SuperMart_Online_transactions", "SuperMart_Online_Transactions"),
    ("SuperMart_Online_deliveries", "SuperMart_Online_Deliveries"),
    ('f"SuperMart_Online_{k}.csv"', 'f"SuperMart_Online_{k.title()}.csv"'),
    ('f"SuperMart_Online_{_t}.csv"', 'f"SuperMart_Online_{_t.title()}.csv"'),
    ('f"SuperMart_Online_{t}.csv"', 'f"SuperMart_Online_{t.title()}.csv"'),
    ("_pipe.txt", "_Pipe_Delimited.txt"),
    ("EU_semicolon", "EU_Semicolon"),
    ("SuperMart_Store_Directory.html", "SuperMart_Stores_Directory.html"),
    ("2026-01_test.csv", "SuperMart_Sales_2026_01.csv"),
    ('f"2025-{m:02d}_SuperMart_Sales.csv"', 'f"SuperMart_Sales_2025_{m:02d}.csv"'),
    ('f"Ex{self.code}_Files"', 'f"Module_{self.code}_Files"'),
]
RX = [(re.compile(r"\b20(\d\d)-(\d\d)_SuperMart_Sales\.csv"), r"SuperMart_Sales_20\1_\2.csv"),
      (re.compile(r"\bEx(\d)\.(\d+)_Files"), r"Module_\1.\2_Files")]


def main(dry=False):
    total = 0
    for p in sorted(ROOT.rglob("*.py")):
        if any(part in SKIP for part in p.relative_to(ROOT).parts):
            continue
        s = p.read_text(encoding="utf-8")
        o = s
        for a, b in LIT:
            s = s.replace(a, b)
        for rx, b in RX:
            s = rx.sub(b, s)
        if s != o:
            n = sum(1 for x, y in zip(o.splitlines(), s.splitlines()) if x != y)
            total += n
            print(f"{n:4} lines  {p.relative_to(ROOT)}")
            if not dry:
                p.write_text(s, encoding="utf-8")
    print("lines changed:", total)


if __name__ == "__main__":
    main("--dry" in sys.argv)
