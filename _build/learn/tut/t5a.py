"""Capstone tutor sections, modules P.1 - P.3 (edition 3.5): the lifecycle, the source register and Capstone 1 (SuperMart).

Every worked figure is a live formula on tSM (the POS ledger, 2022-2025), tStores (targets), tBasket and tSKU, and matches the
Capstone deck: FY2025 sales ₦733,215,255, profit ₦93,439,242, margin 12.74%, 3,312 lines, 1,687 orders.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from tutor import module_sheet as ModuleSheet
from t5common import N, f, table, tp

Y25 = "tSM[Year],2025"
Y24 = "tSM[Year],2024"
S25 = f"SUMIFS(tSM[Sales],{Y25})"
P25 = f"SUMIFS(tSM[Profit],{Y25})"
S24 = f"SUMIFS(tSM[Sales],{Y24})"
P24 = f"SUMIFS(tSM[Profit],{Y24})"
STAGES = ["Scope", "Acquire", "Clean", "Model", "Visualise", "Verify", "Hand over"]


def build(b, D):
    p1(b, D)
    p2(b, D)
    p3(b, D)


def _fy(D):
    sm = D.SM
    a, c = sm[sm.Year == 2024], sm[sm.Year == 2025]
    return a, c, float(a.Sales.sum()), float(c.Sales.sum()), float(a.Profit.sum()), float(c.Profit.sum())


# =====================================================================================================
def p1(b, D):
    a, c, s24, s25, p24, p25 = _fy(D)
    m = ModuleSheet(b, "P.1 Project Lifecycle")
    m.dataset([("tSM", "Sheet Data_SM (A1)", "The SuperMart POS ledger, 2022-2025: one sales line per row (Year and Quarter added)."),
               ("tStores", "Sheet Data_Stores (A1)", "The store directory: zone, floor area and FY2025 target."),
               ("tStages, tClean, tQtr, tVerify, tGates, tPlan", "On this sheet", "Each stage of the lifecycle shown as a small working table.")])
    T = {}

    def stages(mm):
        df = pd.DataFrame({"No": range(1, 8), "Stage": STAGES,
                           "Output": ["Signed brief", "Provenance table", "Cleaning log", "Measures", "Dashboard", "Reconciliation", "README"],
                           "Status": ["Done", "Done", "Done", "Done", "In progress", "Not started", "Not started"]})
        T["s"] = table(mm, df, "tStages", "tStages: a lifecycle tracker for Capstone 1 (type Done / In progress / Not started)",
                       fmts={"No": "gen"}, widths={"Stage": 12, "Output": 20, "Status": 13})

    tp(m, "P.1.1",
       [("Stages finished", '=COUNTIF(tStages[Status],"Done")', 4, "int", "A tracker shows where the project is at a glance."),
        ("Share of the lifecycle done", '=COUNTIF(tStages[Status],"Done")/ROWS(tStages)', 4 / 7, "pct0", "")],
       [("t", "Which stage comes straight after Clean?", "Model", None, None, ("modelling", "modeling")),
        ("n", "How many stages are not started yet in tStages?", '=COUNTIF(tStages[Status],"Not started")', 2, "int", "Not started")],
       extra=stages)

    tp(m, "P.1.2",
       [("FY2025 sales growth", f"={S25}/{S24}-1", s25 / s24 - 1, "pct", "Goes into the question."),
        ("Margin FY2024", f"={P24}/{S24}", p24 / s24, "pct2", ""), ("Margin FY2025", f"={P25}/{S25}", p25 / s25, "pct2", "")],
       [("n", "By how many percentage points did the margin fall? (2 decimals, e.g. 0.68)", f"=({P24}/{S24}-{P25}/{S25})*100",
         (p24 / s24 - p25 / s25) * 100, "dec2", "Margin fall in points", 0.006),
        ("o", "Write the one-sentence question for the brief.",
         f"Why did FY2025 sales grow {s25 / s24 - 1:.1%} while the gross margin fell from {p24 / s24:.1%} to {p25 / s25:.1%}?")],
       steps=["Start from the decision: what will the board do with the answer?", "Work out the headline numbers below with SUMIFS.",
              "Write one question that uses them; agree the period and the audience."])

    tp(m, "P.1.3",
       [("Lines in the POS ledger (all years)", "=ROWS(tSM)", len(D.SM), "int", "Matches the source register."),
        ("Stores in the directory", "=ROWS(tStores)", len(D.STO), "int", ""),
        ("Lines dated FY2025", f"=COUNTIFS({Y25})", len(c), "int", "")],
       [("n", "How many lines are dated FY2024?", f"=COUNTIFS({Y24})", len(a), "int", "FY2024 lines"),
        ("t", "Who owns the POS ledger: Finance or Operations?", "Finance")])

    blank, dups, raw = 15, 60, 3387

    def clean(mm):
        df = pd.DataFrame({"No": [1, 2, 3], "Step": ["Rows received", "Remove blank spacer rows", "Remove exact duplicates"],
                           "Rows_Removed": [0, blank, dups]})
        calc = {"Rows_Left": (f'={raw}-SUMIF([No],"<="&[@No],[Rows_Removed])', "int", [raw, raw - blank, raw - blank - dups])}
        T["c"] = table(mm, df, "tClean", "tClean: the cleaning log (each row = rows received minus everything removed so far)",
                       fmts={"No": "gen", "Rows_Removed": "int"}, calc=calc, widths={"Step": 28, "Rows_Removed": 13, "Rows_Left": 11})

    tp(m, "P.1.4",
       [("Rows left after cleaning", "=INDEX(tClean[Rows_Left],3)", raw - blank - dups, "int", ""),
        ("Control total: FY2025 lines in the POS ledger", f"=COUNTIFS({Y25})", len(c), "int", ""),
        ("Difference (must be 0)", f"=INDEX(tClean[Rows_Left],3)-COUNTIFS({Y25})", 0, "int", "0 = Gate 3 passes.")],
       [("n", "How many rows were removed in total?", "=SUM(tClean[Rows_Removed])", blank + dups, "int", "Rows removed"),
        ("t", "The difference is 7 instead of 0. Do you move on to modelling? (Yes or No)", "No")],
       extra=clean)

    tp(m, "P.1.5",
       [("Gross margin % FY2025", f"={P25}/{S25}", p25 / s25, "pct2", "Sum of Profit ÷ Sum of Sales, never an average of line margins."),
        ("Orders FY2025 (one row per order in tBasket)", "=ROWS(tBasket)", len(D.BASK), "int", "Orders, not lines."),
        ("Growth vs last year", f"={S25}/{S24}-1", s25 / s24 - 1, "pct", "")],
       [("n", "Average of the line margins (profit ÷ sales per line) in FY2025? Compare it with the true margin.",
         f"=SUMPRODUCT((tSM[Year]=2025)*tSM[Profit]/tSM[Sales])/COUNTIFS({Y25})", float((c.Profit / c.Sales).mean()), "pct2",
         "Average of line margins", 0.0006)],
       note="The average of line margins is far off because a small loss-making line counts as much as a large profitable one.")

    q = c.groupby("Quarter").agg(S=("Sales", "sum"), P=("Profit", "sum"))

    def qtr(mm):
        df = pd.DataFrame({"Quarter": ["Q1", "Q2", "Q3", "Q4"]})
        calc = {"Sales": (f"=SUMIFS(tSM[Sales],{Y25},tSM[Quarter],[@Quarter])", N, [f(q.S[k]) for k in df.Quarter]),
                "Margin": (f"=SUMIFS(tSM[Profit],{Y25},tSM[Quarter],[@Quarter])/[@Sales]", "pct", [f(q.P[k] / q.S[k]) for k in df.Quarter])}
        T["q"] = table(mm, df, "tQtr", "tQtr: FY2025 sales and margin by quarter (the 'margin by quarter' visual)", calc=calc,
                       widths={"Quarter": 9, "Sales": 15, "Margin": 10})
        mm.s.chart("column", [{"name": "Margin", "categories": T["q"].ref("Quarter"), "values": T["q"].ref("Margin"), "labels": True,
                               "label_fmt": "0.0%"}],
                   f"Margin was lowest in {q.eval('P/S').idxmin()} 2025", "", "Margin", legend=False, y_fmt="0%", rows=14, size=(520, 250))

    tp(m, "P.1.6",
       [("Highest-sales quarter", "=INDEX(tQtr[Quarter],MATCH(MAX(tQtr[Sales]),tQtr[Sales],0))", q.S.idxmax(), "gen", ""),
        ("Lowest-margin quarter", "=INDEX(tQtr[Quarter],MATCH(MIN(tQtr[Margin]),tQtr[Margin],0))", q.eval("P/S").idxmin(), "gen",
         "The visual answers 'when did margin fall?'.")],
       [("n", "What was the Q4 2025 margin?", '=XLOOKUP("Q4",tQtr[Quarter],tQtr[Margin])', f(q.P["Q4"] / q.S["Q4"]), "pct", "Q4 margin"),
        ("t", "Which chart answers 'which stores missed target?': sorted bar or pie?", "sorted bar", None, None, ("bar", "sorted bar chart"))],
       extra=qtr)

    ctl = [("SuperMart lines (all years)", len(D.SM), "=ROWS(tSM)", "int"), ("FY2025 sales", s25, f"={S25}", N),
           ("FY2025 profit", p25, f"={P25}", N), ("FY2025 orders", len(D.BASK), "=ROWS(tBasket)", "int")]

    def verify(mm):
        df = pd.DataFrame({"Test": [x[0] for x in ctl], "Control_Total": [x[1] for x in ctl]})
        calc = {"Workbook": ([x[2] for x in ctl], "gen", [x[1] for x in ctl]),
                "Result": ('=IF(ABS([@Workbook]-[@Control_Total])<0.5,"PASS","FAIL")', "gen", ["PASS"] * 4)}
        T["v"] = table(mm, df, "tVerify", "tVerify: control totals (typed from the source owner) against the workbook (each row has its own formula)",
                       fmts={"Control_Total": "gen"}, calc=calc, widths={"Test": 28, "Control_Total": 15, "Workbook": 15, "Result": 9})

    tp(m, "P.1.7",
       [("Tests passed", '=COUNTIF(tVerify[Result],"PASS")', 4, "int", "All four must pass before release.")],
       [("n", "What is the workbook's FY2025 quantity (units sold)? A fifth control total.", f"=SUMIFS(tSM[Quantity],{Y25})",
         int(c.Quantity.sum()), "int", "FY2025 quantity"),
        ("t", "One test shows FAIL. Do you publish the dashboard? (Yes or No)", "No")],
       extra=verify)

    tp(m, "P.1.8",
       [("KPI for the README: FY2025 sales", f"={S25}", s25, N, "Every README KPI states its value and source."),
        ("KPI: FY2025 margin", f"={P25}/{S25}", p25 / s25, "pct2", "")],
       [("o", "Write the README 'Refresh' line for Capstone 1.", "Put the new CSV in 01_RAW, Data › Refresh All, then check every reconciliation cell is 0.")])

    tp(m, "P.1.9",
       [("Gate 3: rows after cleaning = control", f'=IF(INDEX(tClean[Rows_Left],3)=COUNTIFS({Y25}),"PASS","STOP")', "PASS", "gen", ""),
        ("Gate 6: dashboard total = ₦733,215,255", f'=IF(ABS({S25}-733215255)<0.5,"PASS","STOP")', "PASS", "gen", "")],
       [("t", "Which gate checks that every file has a source, date, rows and owner? (type the number)", "2", None, None, ("gate 2", "2 provenance")),
        ("t", "A gate fails. Do you fix it now or at the end?", "now", None, None, ("fix it now", "immediately"))])

    hrs = [4, 4, 12, 8, 6, 4, 2]

    def plan(mm):
        df = pd.DataFrame({"Stage": STAGES, "Hours": hrs})
        calc = {"Share": ("=[@Hours]/SUM([Hours])", "pct0", [h / 40 for h in hrs])}
        T["p"] = table(mm, df, "tPlan", "tPlan: a 40-hour time box (yellow hours are the plan; move hours, not the deadline)",
                       fmts={"Hours": "int"}, calc=calc, widths={"Stage": 12, "Hours": 8, "Share": 8})
        mm.s.chart("bar", [{"name": "Hours", "categories": T["p"].ref("Stage"), "values": T["p"].ref("Hours"), "labels": True}],
                   "A 40-hour time box (hours per stage)", "", "Hours", legend=False, rows=14, size=(520, 250))

    tp(m, "P.1.10",
       [("Total hours", "=SUM(tPlan[Hours])", 40, "int", ""), ("Cleaning share", '=XLOOKUP("Clean",tPlan[Stage],tPlan[Share])', 0.3, "pct0",
                                                                "The biggest single block.")],
       [("n", "What share of the 40 hours goes to Verify and Hand over together?",
         '=(XLOOKUP("Verify",tPlan[Stage],tPlan[Hours])+XLOOKUP("Hand over",tPlan[Stage],tPlan[Hours]))/SUM(tPlan[Hours])', 6 / 40, "pct0",
         "Verify + Hand over share")],
       extra=plan)

    import datetime as dt
    comms = [("Week 1", 1, "Commercial Director", "Sign-off on question and period"), ("Week 2", 2, "Head of Finance", "Agree control totals"),
             ("Week 3", 3, "Board", "Decision on the discount policy")]

    def stake(mm):
        mm.h("Stakeholder calendar (yellow: the project start date)")
        A = mm.s.inputs([("Project start (a Monday)", dt.datetime(2026, 1, 5), "date", "")])
        df = pd.DataFrame(comms, columns=["When", "Week", "Audience", "Purpose"])
        start = (dt.datetime(2026, 1, 5) - dt.datetime(1899, 12, 30)).days
        calc = {"Meeting_Date": (f"={A['Project start (a Monday)']}+([@Week]-1)*7+4", "date", [start + (w - 1) * 7 + 4 for _, w, _, _ in comms])}
        T["k"] = table(mm, df, "tComms", "tComms: who sees what, and when (each meeting on the Friday of its week)", fmts={"Week": "int"}, calc=calc,
                       widths={"Audience": 20, "Purpose": 30})

    tp(m, "P.1.11",
       [("Board meeting date", '=XLOOKUP("Board",tComms[Audience],tComms[Meeting_Date])', (dt.datetime(2026, 1, 5) - dt.datetime(1899, 12, 30)).days
         + 18, "date", "Change the start date and every meeting moves.")],
       [("t", "Who signs off the control totals: the Commercial Director or the Head of Finance?", "Head of Finance", None, None, ("finance",)),
        ("t", "When does Finance see the draft: before or after the visual polish?", "before")],
       extra=stake)

    actual = [4, 5, 17, 8, 6, 3, 2]

    def review(mm):
        df = pd.DataFrame({"Stage": STAGES, "Actual_Hours": actual})
        calc = {"Planned": ("=XLOOKUP([@Stage],tPlan[Stage],tPlan[Hours])", "int", hrs),
                "Over": ("=[@Actual_Hours]-[@Planned]", "int", [x - y for x, y in zip(actual, hrs)])}
        table(mm, df, "tReview1", "tReview1: planned vs actual hours (yellow = what really happened)", fmts={"Actual_Hours": "int"}, calc=calc,
              widths={"Stage": 12})

    tp(m, "P.1.12",
       [("Hours over plan in total", "=SUM(tReview1[Over])", sum(actual) - 40, "int", ""),
        ("Stage furthest over plan", "=INDEX(tReview1[Stage],MATCH(MAX(tReview1[Over]),tReview1[Over],0))", "Clean", "gen",
         "Cleaning took longest: record why.")],
       [("n", "By how many hours did Acquire overrun?", '=XLOOKUP("Acquire",tReview1[Stage],tReview1[Over])', 1, "int", "Acquire overrun"),
        ("o", "Write one 'what took longer' and one 'automate next time' line for your own project.",
         "Longer: cleaning the 331 mixed-format dates. Automate: import the monthly folder with Power Query instead of copy and paste.")],
       extra=review)
    m.finish()


# =====================================================================================================
def p2(b, D):
    a, c, s24, s25, p24, p25 = _fy(D)
    m = ModuleSheet(b, "P.2 Source Register")
    m.dataset([("tSM, tStores", "Sheets Data_SM, Data_Stores", "The registered SuperMart sources, checked by row count."),
               ("tRegister, tBefore", "On this sheet", "The source register and before/after evidence worked with Week 2 text formulas.")])
    import w5_fx as F
    reg = F.REG[:2]

    def register(mm):
        df = pd.DataFrame({"File": [r[0] for r in reg], "Owner": [r[1] for r in reg], "Rows_Registered": [r[2] for r in reg],
                           "SHA256_12": [r[3] for r in reg]})
        calc = {"Rows_In_Workbook": (["=ROWS(tSM)", "=ROWS(tStores)"], "int",
                                     [len(D.SM), len(D.STO)]),
                "Match": ('=IF([@Rows_In_Workbook]=[@Rows_Registered],"PASS","CHECK")', "gen", ["PASS", "PASS"])}
        table(mm, df, "tRegister", "tRegister: two rows of the source register, with a live row-count check",
              fmts={"Rows_Registered": "int"}, calc=calc,
              widths={"File": 36, "Owner": 12, "Rows_Registered": 15, "SHA256_12": 14, "Rows_In_Workbook": 16, "Match": 8})

    tp(m, "P.2.1",
       [("Sources whose rows match the workbook", '=COUNTIF(tRegister[Match],"PASS")', 2, "int", "")],
       [("n", "How many rows does the register record for the store directory?",
         '=INDEX(tRegister[Rows_Registered],MATCH("SuperMart_Stores_Directory.csv",tRegister[File],0))', reg[1][2], "int", "Directory rows"),
        ("t", "Which column proves the file has not changed since it was registered?", "SHA256_12", None, None,
         ("sha-256", "sha256", "hash", "the hash", "fingerprint"))],
       do=[("Go to Data_Stores, click in tStores and press Ctrl+End: count the data rows below the header.",
            f"{len(D.STO)} rows: the same as Rows_Registered for the directory.")], extra=register)

    before = ["₦239,240", "0%", "14/05/2025", "LAGOS - IKEJA"]
    after = [239240, 0, 45791, "Lagos - Ikeja"]

    def bef(mm):
        df = pd.DataFrame({"Field": ["Sales", "Discount", "Order_Date", "Store_Name"], "Before": before})
        calc = {"After": ('=IF([@Field]="Sales",VALUE(SUBSTITUTE(SUBSTITUTE([@Before],"₦",""),",","")),'
                          'IF([@Field]="Discount",VALUE(SUBSTITUTE([@Before],"%",""))/100,'
                          'IF([@Field]="Order_Date",DATE(RIGHT([@Before],4),MID([@Before],4,2),LEFT([@Before],2)),'
                          'PROPER([@Before]))))', "gen", after)}
        table(mm, df, "tBefore", "tBefore: the BEFORE value as received and the AFTER value made by a Week 2 formula", calc=calc,
              widths={"Field": 12, "Before": 16, "After": 16})

    tp(m, "P.2.2",
       [("Sales after cleaning (a number)", '=XLOOKUP("Sales",tBefore[Field],tBefore[After])', 239240, "int", "₦ and commas removed."),
        ("Date after cleaning", '=XLOOKUP("Order_Date",tBefore[Field],tBefore[After])', 45791, "date", "dd/mm/yyyy read as day first.")],
       [("t", "Which function turns 'LAGOS - IKEJA' into 'Lagos - Ikeja'?", "PROPER", None, None, ("=PROPER", "proper()")),
        ("t", "Should you overwrite the raw file with the cleaned values? (Yes or No)", "No")],
       steps=["Keep the raw file untouched in 01_RAW.", "Clean in Power Query or with formulas into a new table.",
              "Show one BEFORE and AFTER example of each defect, as below."], extra=bef)

    lic = [("SuperMart POS ledger", "Internal", "No"), ("Kingsway welfare survey", "Internal", "Yes"),
           ("World Bank population data", "CC BY 4.0", "No"), ("Mercyland episodes (de-identified)", "Internal", "No")]

    def licence(mm):
        df = pd.DataFrame(lic, columns=["Dataset", "Licence", "Personal_Data"])
        calc = {"Public_Portfolio": ('=IF(AND([@Licence]<>"Internal",[@Personal_Data]="No"),"Yes","Anonymise or leave out")', "gen",
                                     ["Yes" if l != "Internal" and pdx == "No" else "Anonymise or leave out" for _, l, pdx in lic])}
        table(mm, df, "tLicence", "tLicence: can each dataset appear in a public portfolio as it is?", calc=calc,
              widths={"Dataset": 30, "Public_Portfolio": 22})

    tp(m, "P.2.3",
       [("Datasets you may publish as they are", '=COUNTIF(tLicence[Public_Portfolio],"Yes")', 1, "int", "Only the openly licensed one."),
        ("Datasets with personal data", '=COUNTIF(tLicence[Personal_Data],"Yes")', 1, "int", "Never leaves the secure folder.")],
       extra=licence,
       ex=[("t", "Can a dataset marked 'internal use only' go into your public portfolio as it is? (Yes or No)", "No"),
        ("t", "Which file is SENSITIVE and never leaves the secure folder: the welfare survey or the store directory?", "welfare survey", None,
         None, ("the welfare survey", "Kingsway_Student_Welfare_Survey_SENSITIVE.csv", "survey"))])

    def assume(mm):
        mm.h("Assumptions live in cells, not in your head (yellow = input)")
        A = mm.s.inputs([("Margin target", 0.13, "pct", "From the brief"), ("Discount cap", 0.2, "pct0", "Policy being tested")])
        mm._A = A

    tp(m, "P.2.4",
       lambda mm: [("FY2025 margin vs the target cell", f"={P25}/{S25}-{mm._A['Margin target']}", p25 / s25 - 0.13, "pct2",
                    "Change the yellow cell and the gap updates."),
                   ("FY2025 lines above the discount cap cell", f'=COUNTIFS({Y25},tSM[Discount],">"&{mm._A["Discount cap"]})',
                    int((c.Discount > 0.2).sum()), "int", "")],
       [("n", "How many FY2025 lines have a discount above 30%?", f'=COUNTIFS({Y25},tSM[Discount],">0.3")', int((c.Discount > 0.3).sum()),
         "int", "Lines above 30%")],
       extra=assume)

    q4 = c[c.Quarter == "Q4"]
    tp(m, "P.2.5",
       [("Q4 2025 margin (the fact)", f'=SUMIFS(tSM[Profit],{Y25},tSM[Quarter],"Q4")/SUMIFS(tSM[Sales],{Y25},tSM[Quarter],"Q4")',
         float(q4.Profit.sum() / q4.Sales.sum()), "pct", ""),
        ("Q4 2025 discount depth", f'=SUMPRODUCT((tSM[Year]=2025)*(tSM[Quarter]="Q4")*tSM[Discount]*tSM[Sales])/SUMIFS(tSM[Sales],{Y25},tSM[Quarter],"Q4")',
         float((q4.Discount * q4.Sales).sum() / q4.Sales.sum()), "pct", "Sales-weighted average discount.")],
       [("o", "Write the handoff line: fact, recommendation, owner.",
         "Q4 2025 margin fell to 9.8% as discount depth rose to 14.8%; cap Furniture discounts at 20% from Q1 2026; owner: Commercial Director.")])
    m.finish()


# =====================================================================================================
def p3(b, D):
    sm = D.SM
    a, c, s24, s25, p24, p25 = _fy(D)
    m = ModuleSheet(b, "P.3 Capstone1 SuperMart")
    m.dataset([("tSM", "Sheet Data_SM (A1)", "The POS ledger 2022-2025 with Store_ID, Zone, Sub_Category, Product_ID and Quantity."),
               ("tStores, tBasket, tSKU", "Sheets Data_Stores, Data_Basket, Data_SKU", "Targets, FY2025 orders and the product range."),
               ("tFY, tBands, tLinesDist, tSubCat, tStoreKPI, tCap, tChecks", "On this sheet", "The Capstone 1 analysis, every cell a formula.")])
    T = {}

    def fy(mm):
        df = pd.DataFrame({"Year": [2024, 2025]})
        calc = {"Sales": ("=SUMIFS(tSM[Sales],tSM[Year],[@Year])", N, [s24, s25]),
                "Profit": ("=SUMIFS(tSM[Profit],tSM[Year],[@Year])", N, [p24, p25]),
                "Margin": ("=[@Profit]/[@Sales]", "pct2", [p24 / s24, p25 / s25])}
        T["fy"] = table(mm, df, "tFY", "tFY: the two financial years side by side", fmts={"Year": "gen"}, calc=calc,
                        widths={"Year": 8, "Sales": 15, "Profit": 15, "Margin": 9})
        mm.s.chart("column", [{"name": "Sales", "categories": T["fy"].ref("Year"), "values": T["fy"].ref("Sales")}],
                   "Sales up 20.4%, margin down 0.68 points", "", "Sales (₦)", y_fmt='₦#,##0,,"m"', rows=14, size=(520, 250),
                   secondary={"type": "line", "name": "Margin", "categories": T["fy"].ref("Year"), "values": T["fy"].ref("Margin"),
                              "y2_title": "Margin", "y2_fmt": "0.0%"})

    tp(m, "P.3.1",
       [("Sales growth", "=INDEX(tFY[Sales],2)/INDEX(tFY[Sales],1)-1", s25 / s24 - 1, "pct", ""),
        ("Margin change (points)", "=(INDEX(tFY[Margin],2)-INDEX(tFY[Margin],1))*100", (p25 / s25 - p24 / s24) * 100, "dec2", "Negative: margin fell.")],
       [("n", "What was the profit growth from FY2024 to FY2025?", "=INDEX(tFY[Profit],2)/INDEX(tFY[Profit],1)-1", p25 / p24 - 1, "pct",
         "Profit growth"),
        ("t", "Profit grew more slowly than sales. Did the margin rise or fall?", "fall", None, None, ("fell", "it fell"))],
       extra=fy)

    tp(m, "P.3.2",
       [("POS lines (all years)", "=ROWS(tSM)", len(sm), "int", ""), ("SKUs in the range", "=ROWS(tSKU)", len(D.SKU), "int", ""),
        ("Stores", "=ROWS(tStores)", len(D.STO), "int", ""), ("FY2025 orders", "=ROWS(tBasket)", len(D.BASK), "int", "One row per order.")],
       [("n", "How many SKUs are in the Technology category?", '=COUNTIF(tSKU[Category],"Technology")', int((D.SKU.Category == "Technology").sum()),
         "int", "Technology SKUs"),
        ("t", "What is the grain of tSM: one order or one sales line?", "one sales line", None, None, ("sales line", "line", "one line"))])

    tp(m, "P.3.3",
       [("Rows received", "=3387", 3387, "int", "From the store returns file."),
        ("Rows after removing 60 duplicates and 15 spacer rows", "=3387-60-15", 3312, "int", ""),
        ("Control: FY2025 POS lines", f"=COUNTIFS({Y25})", len(c), "int", "Equal: the cleaning reconciles.")],
       [("t", "Which Power Query step fixes the 331 dates typed as dd/mm/yyyy? (Change Type with Locale or Replace Values)",
         "Change Type with Locale", None, None, ("change type using locale", "locale", "using locale")),
        ("n", "A Sales value was keyed 100 times too large: 23,924,000 instead of 239,240. What is the correct value?", "=23924000/100", 239240,
         "int", "Corrected value")])

    depth25 = float((c.Discount * c.Sales).sum() / s25)
    depth24 = float((a.Discount * a.Sales).sum() / s24)
    tgt = float(D.STO.Annual_Target_2025.sum())
    DEP = "=SUMPRODUCT((tSM[Year]={y})*tSM[Discount]*tSM[Sales])/SUMIFS(tSM[Sales],tSM[Year],{y})"
    tp(m, "P.3.4",
       [("Profit FY2025", f"={P25}", p25, N, ""), ("Margin %", f"={P25}/{S25}", p25 / s25, "pct2", ""),
        ("Discount depth (sales-weighted)", DEP.format(y=2025), depth25, "pct", "Σ(Discount × Sales) ÷ Σ Sales."),
        ("Target attainment", f"={S25}/SUM(tStores[Annual_Target_2025])", s25 / tgt, "pct", "")],
       [("n", "What was the discount depth in FY2024?", DEP.format(y=2024), depth24, "pct", "Discount depth FY2024"),
        ("n", "What is the chain's FY2025 target?", "=SUM(tStores[Annual_Target_2025])", tgt, N, "FY2025 target")])

    K = D.BASK
    dist = [int((K.Lines == i).sum()) for i in range(1, 5)] + [int((K.Lines >= 5).sum())]

    def lines(mm):
        df = pd.DataFrame({"Lines": ["1", "2", "3", "4", "5+"], "From": [1, 2, 3, 4, 5], "To": [1, 2, 3, 4, 999]})
        calc = {"Orders": ('=COUNTIFS(tBasket[Lines],">="&[@From],tBasket[Lines],"<="&[@To])', "int", dist)}
        T["l"] = table(mm, df, "tLinesDist", "tLinesDist: FY2025 orders by number of lines", fmts={"From": "int", "To": "int"}, calc=calc)
        mm.s.chart("column", [{"name": "Orders", "categories": T["l"].ref("Lines"), "values": T["l"].ref("Orders"), "labels": True}],
                   "Most orders have one line", "Lines per order", "Orders", legend=False, rows=14, size=(480, 240))

    tp(m, "P.3.5",
       [("Lines per order: mean", "=AVERAGE(tBasket[Lines])", float(K.Lines.mean()), "dec2", ""),
        ("Lines per order: most common", "=MODE.SNGL(tBasket[Lines])", int(K.Lines.mode()[0]), "int", ""),
        ("Basket value: mean", "=AVERAGE(tBasket[Basket_Value])", float(K.Basket_Value.mean()), N, ""),
        ("Orders with 2+ categories", '=COUNTIF(tBasket[Categories],">=2")/ROWS(tBasket)', float((K.Categories >= 2).mean()), "pct", "")],
       [("n", "What is the median basket value?", "=MEDIAN(tBasket[Basket_Value])", float(K.Basket_Value.median()), N, "Median basket"),
        ("t", "The mean basket is about 3 times the median. Which one describes a typical order?", "median", None, None, ("the median",))],
       extra=lines)

    BD = [("0%", -1, 0), ("1-20%", 0, 0.2), ("21-40%", 0.2, 0.4), (">40%", 0.4, 1)]
    band = np.select([c.Discount == 0, c.Discount <= 0.2, c.Discount <= 0.4], ["0%", "1-20%", "21-40%"], ">40%")
    g = c.assign(B=band).groupby("B").agg(S=("Sales", "sum"), P=("Profit", "sum"))

    def bands(mm):
        df = pd.DataFrame({"Band": [x[0] for x in BD], "Above": [x[1] for x in BD], "Up_To": [x[2] for x in BD]})
        cond = f'{Y25},tSM[Discount],">"&[@Above],tSM[Discount],"<="&[@Up_To]'
        calc = {"Sales": (f"=SUMIFS(tSM[Sales],{cond})", N, [f(g.S[k]) for k in df.Band]),
                "Profit": (f"=SUMIFS(tSM[Profit],{cond})", N, [f(g.P[k]) for k in df.Band]),
                "Share": ("=[@Sales]/SUM([Sales])", "pct", [f(g.S[k] / g.S.sum()) for k in df.Band]),
                "Margin": ("=[@Profit]/[@Sales]", "pct", [f(g.P[k] / g.S[k]) for k in df.Band])}
        T["b"] = table(mm, df, "tBands", "tBands: FY2025 by discount band (Above < Discount ≤ Up_To)", fmts={"Above": "pct0", "Up_To": "pct0"},
                       calc=calc, widths={"Band": 9, "Above": 8, "Up_To": 8, "Sales": 15, "Profit": 15, "Share": 8, "Margin": 9})
        mm.s.chart("column", [{"name": "Profit", "categories": T["b"].ref("Band"), "values": T["b"].ref("Profit"), "labels": True,
                               "label_fmt": '₦#,##0.0,,"m"'}],
                   "Deep discounts (21%+) lose ₦47.6m of profit", "Discount band", "Profit (₦)", legend=False, y_fmt='₦#,##0,,"m"', rows=14,
                   size=(520, 250))

    tp(m, "P.3.6",
       [("Margin at 0% discount", '=XLOOKUP("0%",tBands[Band],tBands[Margin])', f(g.P["0%"] / g.S["0%"]), "pct", ""),
        ("Profit lost in the two deep bands", '=XLOOKUP("21-40%",tBands[Band],tBands[Profit])+XLOOKUP(">40%",tBands[Band],tBands[Profit])',
         f(g.P["21-40%"] + g.P[">40%"]), N, "")],
       [("n", "What share of FY2025 sales was sold at more than 40% discount?", '=XLOOKUP(">40%",tBands[Band],tBands[Share])',
         f(g.S[">40%"] / g.S.sum()), "pct", "Share >40%"),
        ("n", "What is the margin in the 1-20% band?", '=XLOOKUP("1-20%",tBands[Band],tBands[Margin])', f(g.P["1-20%"] / g.S["1-20%"]), "pct",
         "Margin 1-20%")],
       extra=bands)

    S = D.SKU
    sub = S.groupby("Sub_Category").Profit_2025.sum().sort_values().head(5)

    def subcat(mm):
        df = pd.DataFrame({"Sub_Category": list(sub.index)})
        calc = {"Profit_2025": ("=SUMIF(tSKU[Sub_Category],[@Sub_Category],tSKU[Profit_2025])", N, [f(v) for v in sub.values])}
        T["sc"] = table(mm, df, "tSubCat", "tSubCat: the five weakest sub-categories by FY2025 profit", calc=calc,
                        widths={"Sub_Category": 14, "Profit_2025": 15})
        mm.s.chart("bar", [{"name": "Profit", "categories": T["sc"].ref("Sub_Category"), "values": T["sc"].ref("Profit_2025"), "labels": True,
                            "label_fmt": '₦#,##0.0,,"m"'}],
                   "Tables lose the most", "", "Profit (₦)", legend=False, y_fmt='₦#,##0,,"m"', rows=13, size=(480, 230))

    tp(m, "P.3.7",
       [("SKUs with no sale in FY2025", "=COUNTIF(tSKU[Sales_2025],0)", int((S.Sales_2025 == 0).sum()), "int", ""),
        ("Sold in FY2024 but not FY2025", '=COUNTIFS(tSKU[Sales_2024],">0",tSKU[Sales_2025],0)', int(((S.Sales_2024 > 0) & (S.Sales_2025 == 0)).sum()),
         "int", "The Excel version of an anti join."),
        ("Combined loss of loss-making SKUs", '=SUMIF(tSKU[Profit_2025],"<0")', f(S.Profit_2025[S.Profit_2025 < 0].sum()), N, "")],
       [("n", "How many SKUs made a loss in FY2025?", '=COUNTIF(tSKU[Profit_2025],"<0")', int((S.Profit_2025 < 0).sum()), "int", "Loss-making SKUs"),
        ("n", "What was the FY2025 profit of Machines?", '=XLOOKUP("Machines",tSubCat[Sub_Category],tSubCat[Profit_2025])', f(sub["Machines"]), N,
         "Machines profit")],
       extra=subcat)

    st = c.groupby("Store_Name").agg(S=("Sales", "sum"), P=("Profit", "sum")).join(D.STO.set_index("Store_Name").Annual_Target_2025)
    st["att"] = st.S / st.Annual_Target_2025
    st = st.sort_values("P")

    def kpi(mm):
        df = pd.DataFrame({"Store_Name": list(st.index)})
        calc = {"Sales": (f"=SUMIFS(tSM[Sales],{Y25},tSM[Store_Name],[@Store_Name])", N, [f(v) for v in st.S]),
                "Profit": (f"=SUMIFS(tSM[Profit],{Y25},tSM[Store_Name],[@Store_Name])", N, [f(v) for v in st.P]),
                "Target": ("=XLOOKUP([@Store_Name],tStores[Store_Name],tStores[Annual_Target_2025])", N, [f(v) for v in st.Annual_Target_2025]),
                "Attainment": ("=[@Sales]/[@Target]", "pct", [f(v) for v in st.att]),
                "Margin": ("=[@Profit]/[@Sales]", "pct", [f(v) for v in st.P / st.S])}
        T["k"] = table(mm, df, "tStoreKPI", "tStoreKPI: FY2025 by store, lowest profit first (the dashboard's store ranking)", calc=calc,
                       widths={"Store_Name": 26})
        mm.s.chart("bar", [{"name": "Profit", "categories": T["k"].ref("Store_Name"), "values": T["k"].ref("Profit")}],
                   f"{int((st.P < 0).sum())} stores made a loss in FY2025", "", "Profit (₦)", legend=False, y_fmt='₦#,##0,,"m"', rows=16,
                   size=(560, 290))

    tp(m, "P.3.8",
       [("Loss-making stores", '=COUNTIF(tStoreKPI[Profit],"<0")', int((st.P < 0).sum()), "int", ""),
        ("Stores at or above target", '=COUNTIF(tStoreKPI[Attainment],">=1")', int((st.att >= 1).sum()), "int", "")],
       [("n", "What is Abuja - Wuse's attainment?", '=XLOOKUP("Abuja - Wuse",tStoreKPI[Store_Name],tStoreKPI[Attainment])',
         f(st.att["Abuja - Wuse"]), "pct", "Wuse attainment"),
        ("t", "Which store has the highest margin (profit ÷ sales)?", (st.P / st.S).idxmax(), None, None, ("Owerri - New Owerri", "New Owerri"))],
       do=[("Insert a slicer on Zone for a PivotTable of tSM and connect it to every PivotTable on the dashboard.",
            "One click filters every visual: the test in P.7.3.")], extra=kpi)

    hit = (c.Category == "Furniture") & (c.Discount > 0.2)
    ns = c.Sales / (1 - c.Discount) * 0.8
    gain = {lo: float((hit * ((c.Profit + ns - c.Sales) * (1 - lo) - c.Profit)).sum()) for lo in (0, 0.25, 0.5)}
    GX = ("=SUMPRODUCT((tSM[Year]=2025)*(tSM[Category]=\"Furniture\")*(tSM[Discount]>0.2)*((tSM[Profit]+tSM[Sales]/(1-tSM[Discount])*0.8"
          "-tSM[Sales])*(1-[@Volume_Lost])-tSM[Profit]))")

    def cap(mm):
        df = pd.DataFrame({"Volume_Lost": [0, 0.25, 0.5]})
        calc = {"Profit_Gain": (GX, N, [gain[k] for k in (0, 0.25, 0.5)])}
        T["cap"] = table(mm, df, "tCap", "tCap: profit gain if Furniture discounts above 20% are capped at 20%, for three volume losses",
                         fmts={"Volume_Lost": "pct0"}, calc=calc, widths={"Volume_Lost": 13, "Profit_Gain": 15})

    tp(m, "P.3.9",
       [("Lines affected by the cap", f'=COUNTIFS({Y25},tSM[Category],"Furniture",tSM[Discount],">0.2")', int(hit.sum()), "int", ""),
        ("Profit gain with no volume lost", "=INDEX(tCap[Profit_Gain],1)", gain[0], N, "Price back up to 20% off on each line.")],
       [("n", "What is the profit gain if half the volume on re-priced lines is lost?", "=INDEX(tCap[Profit_Gain],3)", gain[0.5], N, "Gain at 50% loss"),
        ("o", "Write the memo headline.", "Cap Furniture discounts at 20%: about ₦18m more profit a year, even if half the re-priced volume is lost.")],
       steps=["New price on a capped line = Sales ÷ (1 - Discount) × (1 - 20%).", "New profit = (old profit + extra revenue) × (1 - volume lost).",
              "Gain = new profit - old profit, summed over the capped lines."], extra=cap)

    chk = [("Revenue = POS ledger", 733215255, f"={S25}"), ("Profit = ledger", 93439242, f"={P25}"), ("FY2025 lines", 3312, f"=COUNTIFS({Y25})")]

    def checks(mm):
        df = pd.DataFrame({"Check": [x[0] for x in chk], "Control": [x[1] for x in chk]})
        calc = {"Workbook": ([x[2] for x in chk], "gen", [s25, p25, len(c)]),
                "Status": ('=IF(ABS([@Workbook]-[@Control])<0.5,"Pass","Fail")', "gen", ["Pass"] * 3)}
        table(mm, df, "tChecks3", "tChecks3: the Capstone 1 verification table", fmts={"Control": "gen"}, calc=calc,
              widths={"Check": 22, "Control": 14, "Workbook": 14, "Status": 8})

    tp(m, "P.3.10",
       [("Checks passed", '=COUNTIF(tChecks3[Status],"Pass")', 3, "int", "")],
       [("n", "What is the workbook's FY2025 quantity (a further control total)?", f"=SUMIFS(tSM[Quantity],{Y25})", int(c.Quantity.sum()), "int",
         "FY2025 quantity")],
       do=[("Open the workbook on a second computer.", "Charts and the ₦ symbol are intact: the 'second machine' check.")], extra=checks)
    m.finish()
