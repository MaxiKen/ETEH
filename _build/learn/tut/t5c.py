"""Capstone tutor sections, modules P.6 - P.9 (edition 3.5): workbook QA, the executive defence, portfolio and CV, interviews and
the roadmap.

These modules are about practice rather than new formulas, so every mini-section gets a small practical demonstration built from
Weeks 1-4 skills (SUMIFS, COUNTIFS, IF, XLOOKUP, TEXT, LEN): a reconciliation table, a small-cell suppression rule, a CV bullet
assembled from live numbers, a file-name builder, a Python-to-Excel translation table, and so on.
"""
from __future__ import annotations

import datetime as dt

import pandas as pd

from tutor import module_sheet as ModuleSheet
from t5common import N, f, table, tp

Y25 = "tSM[Year],2025"
S25 = f"SUMIFS(tSM[Sales],{Y25})"
P25 = f"SUMIFS(tSM[Profit],{Y25})"


def build(b, D):
    p6(b, D)
    p7(b, D)
    p8(b, D)
    p9(b, D)


def _fy(D):
    sm = D.SM
    a, c = sm[sm.Year == 2024], sm[sm.Year == 2025]
    return a, c, float(a.Sales.sum()), float(c.Sales.sum()), float(a.Profit.sum()), float(c.Profit.sum())


# =====================================================================================================
def p6(b, D):
    a, c, s24, s25, p24, p25 = _fy(D)
    m = ModuleSheet(b, "P.6 Workbook QA")
    m.dataset([("tSM, tStudents, tAdmissions, tCensus, tStores", "Data_ sheets", "The capstone tables the QA tests run against."),
               ("tQA, tRecon6, tStoreLines, tSignoff", "On this sheet", "The QA tests as small working tables.")])

    vals = [4200000, 3850000, "1,200,000", 5100000]

    def qa(mm):
        df = pd.DataFrame({"Store": ["Ikeja", "Lekki", "Wuse", "Garki"], "Sales": vals})
        table(mm, df, "tQA", "tQA: a pasted column where one value arrived as TEXT (look at Wuse: it sits on the left)", widths={"Store": 10})

    tp(m, "P.6.1",
       [("SUM of tQA[Sales]", "=SUM(tQA[Sales])", 4200000 + 3850000 + 5100000, N, "Looks fine, but Wuse is missing."),
        ("Numbers counted (COUNT)", "=COUNT(tQA[Sales])", 3, "int", ""), ("Cells filled (COUNTA)", "=COUNTA(tQA[Sales])", 4, "int", ""),
        ("QA test", '=IF(COUNT(tQA[Sales])=COUNTA(tQA[Sales]),"PASS","FAIL: text in a number column")', "FAIL: text in a number column", "gen",
         "A tester finds what the builder cannot see.")],
       [("n", "What should the SUM be once Wuse is converted to a number?", '=SUM(tQA[Sales])+VALUE(SUBSTITUTE(INDEX(tQA[Sales],3),",",""))',
         4200000 + 3850000 + 1200000 + 5100000, N, "Corrected total"),
        ("t", "Should the person who built the workbook be the only tester? (Yes or No)", "No")],
       extra=qa)

    tp(m, "P.6.2",
       [("README control: FY2025 sales", f"={S25}", s25, N, "Typed into the README and checked against the workbook."),
        ("README control: lines (all years)", "=ROWS(tSM)", len(D.SM), "int", "")],
       [("o", "Write the README 'Exclusions' line.", "None from FY totals; 15 blank and 60 duplicate rows removed from the store returns."),
        ("t", "Which README section tells the owner how to update the data: Refresh or Purpose?", "Refresh")])

    tests = [("SuperMart lines, all years", len(D.SM), "=ROWS(tSM)"), ("FY2025 sales (₦)", s25, f"={S25}"), ("FY2025 profit (₦)", p25, f"={P25}"),
             ("FY2025 quantity", int(c.Quantity.sum()), f"=SUMIFS(tSM[Quantity],{Y25})"), ("Kingsway cohort", len(D.CV), "=ROWS(tStudents)"),
             ("Mercyland 2023 admissions", len(D.ADM), "=ROWS(tAdmissions)"), ("Bed census days 2023", len(D.CEN), "=ROWS(tCensus)")]

    def recon(mm):
        df = pd.DataFrame({"Test": [t[0] for t in tests], "Control_total": [t[1] for t in tests]})
        calc = {"Workbook_value": ([t[2] for t in tests], "gen", [t[1] for t in tests]),
                "Difference": ("=[@Workbook_value]-[@Control_total]", "gen", [0] * len(tests)),
                "Result": ('=IF(ABS([@Difference])<0.5,"PASS","FAIL")', "gen", ["PASS"] * len(tests))}
        table(mm, df, "tRecon6", "tRecon6: the reconciliation table (Control_total typed from the owner; Workbook_value is live)",
              fmts={"Control_total": "gen"}, calc=calc, widths={"Test": 26})

    tp(m, "P.6.3",
       [("Tests that PASS", '=COUNTIF(tRecon6[Result],"PASS")', len(tests), "int", ""),
        ("Release allowed?", '=IF(COUNTIF(tRecon6[Result],"FAIL")=0,"Yes","No")', "Yes", "gen", "")],
       [("n", "Type 9,990 as the first control total in your copy. What is the Difference?", "=ROWS(tSM)-9990", len(D.SM) - 9990, "int",
         "Difference"),
        ("t", "Why is the test ABS(Difference)<0.5 and not Difference=0?", "rounding", None, None, ("to allow for rounding", "decimals",
                                                                                                  "rounding of money"))],
       extra=recon)

    def refresh(mm):
        mm.h("Refresh test: type last month's row count (yellow), refresh, then read the check")
        mm._A = mm.s.inputs([("Rows before refresh", len(D.SM), "int", "Typed before you press Refresh All")])

    tp(m, "P.6.4",
       lambda mm: [("Rows now", "=ROWS(tSM)", len(D.SM), "int", ""),
                   ("Refresh check", f'=IF(ROWS(tSM)={mm._A["Rows before refresh"]},"CHECK: did the query pick up the new file?","Rows changed")',
                    "CHECK: did the query pick up the new file?", "gen", "Unchanged rows after a new month = the query points at the old file.")],
       [("t", "After refresh a cell shows #REF!. Likely cause: a renamed source column or a pasted value?", "a renamed source column", None, None,
         ("renamed column", "a column renamed", "renamed source column", "column renamed")),
        ("t", "The same number appears every month. Likely cause: pasted value or renamed column?", "pasted value", None, None, ("a pasted value",))],
       extra=refresh)

    sl = c.groupby("Store_Name").size()

    def lines(mm):
        df = pd.DataFrame({"Store_Name": list(D.STO.Store_Name)})
        calc = {"Lines_2025": (f"=COUNTIFS({Y25},tSM[Store_Name],[@Store_Name])", "int", [int(sl.get(k, 0)) for k in D.STO.Store_Name])}
        table(mm, df, "tStoreLines", "tStoreLines: FY2025 lines per store (is any store too small to trust?)", calc=calc, widths={"Store_Name": 26})

    tp(m, "P.6.5",
       [("Blanks in a required field", "=COUNTBLANK(tSM[Sales])", 0, "int", ""),
        ("Error values in Sales", "=SUMPRODUCT(--ISERROR(tSM[Sales]))", 0, "int", ""),
        ("Smallest store's FY2025 lines", "=MIN(tStoreLines[Lines_2025])", int(sl.min()), "int", "Enough rows for a store margin.")],
       [("n", "How many lines have a negative profit in FY2025 (an edge case to explain, not an error)?", f'=COUNTIFS({Y25},tSM[Profit],"<0")',
         int((c.Profit < 0).sum()), "int", "Negative-profit lines"),
        ("n", "What is the largest discount in the ledger?", "=MAX(tSM[Discount])", float(D.SM.Discount.max()), "pct0", "Max discount")],
       extra=lines)

    items = ["Reconciliation all PASS", "Refresh tested", "Edge cases checked", "Slicers tested", "Opened on a second machine"]
    st = ["Done", "Done", "Done", "Done", "Not done"]

    def sign(mm):
        df = pd.DataFrame({"Item": items, "Status": st})
        table(mm, df, "tSignoff", "tSignoff: the release checklist (type Done / Not done)", widths={"Item": 28})

    tp(m, "P.6.6",
       [("Items done", '=COUNTIF(tSignoff[Status],"Done")', 4, "int", ""),
        ("Release decision", '=IF(COUNTIF(tSignoff[Status],"Done")=ROWS(tSignoff),"Release v1.0","Hold")', "Hold", "gen",
         "One item outstanding: hold.")],
       [("t", "After release you find a typo in a chart title. Do you edit v1.0 or make v1.1?", "v1.1", None, None, ("make v1.1", "1.1")),
        ("t", "Who signs the release: the builder or a peer analyst?", "a peer analyst", None, None, ("peer analyst", "peer", "a peer"))],
       extra=sign)
    m.finish()


# =====================================================================================================
def _gain(c, loss):
    hit = (c.Category == "Furniture") & (c.Discount > 0.2)
    ns = c.Sales / (1 - c.Discount) * 0.8
    return float((hit * ((c.Profit + ns - c.Sales) * (1 - loss) - c.Profit)).sum())


def p7(b, D):
    a, c, s24, s25, p24, p25 = _fy(D)
    m = ModuleSheet(b, "P.7 Executive Defence")
    m.dataset([("tSM, tStores", "Data_ sheets", "The SuperMart figures you defend."),
               ("tMix, tTen, tDemo", "On this sheet", "Rate vs mix, the ten-minute plan and the demo script.")])
    cats = ["Furniture", "Office Supplies", "Technology"]
    sh = lambda d, k: float(d[d.Category == k].Sales.sum() / d.Sales.sum())               # noqa: E731
    mg = lambda d, k: float(d[d.Category == k].Profit.sum() / d[d.Category == k].Sales.sum())  # noqa: E731
    T = {}

    def mix(mm):
        df = pd.DataFrame({"Category": cats})
        SH = "SUMIFS(tSM[Sales],tSM[Year],{y},tSM[Category],[@Category])/SUMIFS(tSM[Sales],tSM[Year],{y})"
        MG = "SUMIFS(tSM[Profit],tSM[Year],{y},tSM[Category],[@Category])/SUMIFS(tSM[Sales],tSM[Year],{y},tSM[Category],[@Category])"
        calc = {"Share_2024": ("=" + SH.format(y=2024), "pct", [sh(a, k) for k in cats]),
                "Share_2025": ("=" + SH.format(y=2025), "pct", [sh(c, k) for k in cats]),
                "Margin_2024": ("=" + MG.format(y=2024), "pct", [mg(a, k) for k in cats]),
                "Margin_2025": ("=" + MG.format(y=2025), "pct", [mg(c, k) for k in cats]),
                "Rate_pts": ("=[@Share_2025]*([@Margin_2025]-[@Margin_2024])*100", "dec2",
                             [sh(c, k) * (mg(c, k) - mg(a, k)) * 100 for k in cats]),
                "Mix_pts": ("=([@Share_2025]-[@Share_2024])*[@Margin_2024]*100", "dec2", [(sh(c, k) - sh(a, k)) * mg(a, k) * 100 for k in cats])}
        T["m"] = table(mm, df, "tMix", "tMix: rate (margins inside each category) vs mix (the shift between categories)", calc=calc,
                       widths={"Category": 15})

    rate = sum(sh(c, k) * (mg(c, k) - mg(a, k)) * 100 for k in cats)
    mixe = sum((sh(c, k) - sh(a, k)) * mg(a, k) * 100 for k in cats)
    tp(m, "P.7.1",
       [("Rate effect (points)", "=SUM(tMix[Rate_pts])", rate, "dec2", "Margins fell inside the categories."),
        ("Mix effect (points)", "=SUM(tMix[Mix_pts])", mixe, "dec2", "The shift between categories helped a little."),
        ("Rate + mix = total change", "=SUM(tMix[Rate_pts])+SUM(tMix[Mix_pts])", rate + mixe, "dec2", "Matches the 0.68-point fall.")],
       [("n", "What was the Furniture rate effect (points)?", '=XLOOKUP("Furniture",tMix[Category],tMix[Rate_pts])',
         sh(c, "Furniture") * (mg(c, "Furniture") - mg(a, "Furniture")) * 100, "dec2", "Furniture rate effect", 0.006),
        ("t", "The panel asks 'is it price or mix?'. Which effect is bigger: rate or mix?", "rate", None, None, ("the rate effect", "price"))],
       steps=["Share = category sales ÷ all sales, for each year.", "Rate = Share 2025 × (Margin 2025 - Margin 2024).",
              "Mix = (Share 2025 - Share 2024) × Margin 2024.", "Add the columns: rate + mix = the total margin change."],
       extra=mix)

    seg = [("Question and headline", 2), ("Evidence and live demo", 4), ("Recommendation", 2), ("Limitations and next steps", 2)]

    def ten(mm):
        df = pd.DataFrame(seg, columns=["Segment", "Minutes"])
        T["t"] = table(mm, df, "tTen", "tTen: ten minutes, four segments", fmts={"Minutes": "int"}, widths={"Segment": 26})
        mm.s.chart("bar", [{"name": "Minutes", "categories": T["t"].ref("Segment"), "values": T["t"].ref("Minutes"), "labels": True}],
                   "Ten minutes, four segments", "", "Minutes", legend=False, rows=12, size=(500, 220))

    tp(m, "P.7.2",
       [("Total minutes", "=SUM(tTen[Minutes])", 10, "int", "Must be 10."),
        ("Share for evidence and demo", '=XLOOKUP("Evidence and live demo",tTen[Segment],tTen[Minutes])/SUM(tTen[Minutes])', 0.4, "pct0", "")],
       [("o", "Write your 2-minute headline for Capstone 1 in one sentence.", "Margin fell 0.7 points while sales grew 20%, because deep discounts "
                                                                             "cut margins inside the categories.")],
       extra=ten)

    demo = [("Slicer on one zone", "Every visual is connected", 30), ("Loss-making stores list", "The exceptions are real", 30),
            ("Reconciliation cell", "The total equals the ledger", 30)]

    def dm(mm):
        df = pd.DataFrame(demo, columns=["Step", "Proves", "Seconds"])
        table(mm, df, "tDemo", "tDemo: the 90-second demo script", fmts={"Seconds": "int"}, widths={"Step": 22, "Proves": 26})

    tp(m, "P.7.3",
       [("Demo length (seconds)", "=SUM(tDemo[Seconds])", 90, "int", "Rehearse it with a timer."),
        ("Loss-making stores to show", f'=COUNTIF(tStoreKPI[Profit],"<0")', 5, "int", "Live from P.3.")],
       [("t", "Which demo step proves the total equals the ledger?", "Reconciliation cell", None, None, ("reconciliation", "the reconciliation cell")),
        ("t", "The slicer fails during the demo. Hide it or say what happened and show the backup screenshot?", "say what happened", None, None,
         ("show the backup", "explain", "be honest"))],
       extra=dm)

    tp(m, "P.7.4",
       [("Is it a sample? FY2025 lines analysed", f"=COUNTIFS({Y25})", len(c), "int", "All lines: a census, not a sample."),
        ("Lowest cap gain (50% volume lost)", "=MIN(tCap[Profit_Gain])", _gain(c, 0.5), N, "From tCap on the P.3 sheet."),
        ("Highest cap gain (no volume lost)", "=MAX(tCap[Profit_Gain])", _gain(c, 0), N, "")],
       [("o", "Prepare the answer to 'What did you exclude?'", "Nothing from the FY totals; 15 blank and 60 duplicate rows from the store returns.")])

    fs = c[c.Category == "Furniture"].Sales.sum(), a[a.Category == "Furniture"].Sales.sum()
    tp(m, "P.7.5",
       [("Challenge: 'Furniture sales fell.' FY2024 Furniture sales", '=SUMIFS(tSM[Sales],tSM[Year],2024,tSM[Category],"Furniture")', fs[1], N, ""),
        ("FY2025 Furniture sales", '=SUMIFS(tSM[Sales],tSM[Year],2025,tSM[Category],"Furniture")', fs[0], N, "Check the claim with a formula, calmly."),
        ("Verdict", '=IF(SUMIFS(tSM[Sales],tSM[Year],2025,tSM[Category],"Furniture")>SUMIFS(tSM[Sales],tSM[Year],2024,tSM[Category],"Furniture"),'
                    '"Sales rose: the problem is margin","Sales fell")', "Sales rose: the problem is margin" if fs[0] > fs[1] else "Sales fell", "gen", "")],
       [("t", "You don't know the answer to a panel question. Guess or offer to check and follow up?", "offer to check", None, None,
         ("check and follow up", "follow up", "offer to check and follow up"))])

    tgt = float(D.STO.Annual_Target_2025.sum())
    tp(m, "P.7.6",
       [("Technical: attainment", f"={S25}/SUM(tStores[Annual_Target_2025])", s25 / tgt, "pct", ""),
        ("Business translation: the shortfall in naira", f"=SUM(tStores[Annual_Target_2025])-{S25}", tgt - s25, N, "'We missed target by ₦13.8m.'")],
       [("o", "Translate 'the rate effect was −1.19 points' for a non-technical panel.",
         "Margins fell inside every big category because of deeper discounts; it was not just selling a different mix.")])

    tp(m, "P.7.7",
       [("Expected effect (25% volume lost)", "=INDEX(tCap[Profit_Gain],2)", _gain(c, 0.25), N, "From tCap on the P.3 sheet."),
        ("Decision line", '="Cap Furniture discounts at 20% from Q1 FY2026: about ₦"&TEXT(INDEX(tCap[Profit_Gain],2)/10^6,"0.0")&"m a year"',
         f"Cap Furniture discounts at 20% from Q1 FY2026: about ₦{_gain(c, 0.25) / 1e6:.1f}m a year", "gen", "Built from the live figure.")],
       [("o", "Write the four closing elements: decision, owner, by when, effect.",
         "Cap Furniture discounts at 20%; Commercial Director; today, so January prices change; about ₦17.8m more profit a year.")])

    rq = [("How is margin defined?", 5), ("Why weight discount depth by sales?", 2), ("What did you exclude?", 4),
          ("Is the effect price or mix?", 3), ("What is the biggest limitation?", 2)]

    def refl(mm):
        df = pd.DataFrame(rq, columns=["Panel_Question", "How_Well_1to5"])
        calc = {"Action": ('=IF([@How_Well_1to5]<3,"Prepare a better answer","OK")', "gen", ["Prepare a better answer" if v < 3 else "OK"
                                                                                                for _, v in rq])}
        table(mm, df, "tReflect", "tReflect: score each panel question 1-5 straight after the defence", fmts={"How_Well_1to5": "int"}, calc=calc,
              widths={"Panel_Question": 32})

    tp(m, "P.7.8",
       [("Questions to prepare again", '=COUNTIF(tReflect[Action],"Prepare a better answer")', 2, "int", ""),
        ("Average score", "=AVERAGE(tReflect[How_Well_1to5])", 3.2, "dec1", "Track it across practice runs.")],
       extra=refl, ex=[("o", "Write one 'panel probed' and one 'will change' line after a practice defence.",
         "Probed: the definition of discount depth. Will change: add the sales weighting to the README and one slide.")],
       do=[("Practise the 10 minutes with a classmate as the panel and a timer.", "Record the questions you could not answer well.")])
    m.finish()


# =====================================================================================================
def p8(b, D):
    a, c, s24, s25, p24, p25 = _fy(D)
    m = ModuleSheet(b, "P.8 Portfolio & CV")
    m.dataset([("tSM, tStudents, tCensus, tStores, tSKU", "Data_ sheets", "Live numbers for the write-up and the CV bullets."),
               ("tFreq, tSkills, tReview", "On this sheet", "Small-cell suppression, honest tool claims and the review calendar.")])
    cv = D.CV
    okc = int(((cv.Final_Score >= 62) & (cv.Lecture_Attendance_Pct >= 65)).sum())
    occ = float(D.CEN.inpatients.sum() / D.CEN.open_beds.sum())

    tp(m, "P.8.1",
       [("Retail headline: margin FY2025", f"={P25}/{S25}", p25 / s25, "pct2", "Margin 13.4% › 12.7% on 20.4% growth."),
        ("Education headline: progression", '=COUNTIFS(tStudents[Final_Score],">=62",tStudents[Lecture_Attendance_Pct],">=65")/ROWS(tStudents)',
         okc / len(cv), "pct", ""),
        ("Health headline: occupancy", "=SUM(tCensus[inpatients])/SUM(tCensus[open_beds])", occ, "pct", "")],
       [("t", "Which beats a certificate for a recruiter: a list of courses or three projects with numbers?", "three projects with numbers", None, None,
         ("projects", "three projects", "projects with numbers"))])

    tp(m, "P.8.2",
       [("Data line: POS lines", "=ROWS(tSM)", len(D.SM), "int", "Write-up heading 2: Data."),
        ("Stores", "=ROWS(tStores)", len(D.STO), "int", ""), ("SKUs", "=ROWS(tSKU)", len(D.SKU), "int", "")],
       [("o", "Write the 'Question' heading of your write-up.", "Why did margin fall from 13.4% to 12.7% while sales grew 20%?")])

    import w5_fx as F
    fq = F.FREQ

    def freq(mm):
        df = pd.DataFrame({"Admissions_2023": fq.admissions_2023.astype(int), "Patients": fq.patients.astype(int)})
        calc = {"Published": ('=IF([@Patients]<5,"<5",[@Patients])', "gen", ["<5" if p < 5 else int(p) for p in fq.patients])}
        table(mm, df, "tFreq", "tFreq: frequent attenders (counts only) with small cells suppressed", calc=calc)

    tp(m, "P.8.3",
       [("Patients admitted 3+ times", "=SUM(tFreq[Patients])", int(fq.patients.sum()), "int", "A count, never a list of names."),
        ("Cells suppressed (under 5)", '=COUNTIF(tFreq[Published],"=<5")', int((fq.patients < 5).sum()), "int", "")],
       [("t", "A cell shows 3 patients. Publish 3 or '<5'?", "<5", None, None, ("less than 5", "suppress")),
        ("t", "Which identifier may appear on the escalation list: Episode_ID or patient name?", "Episode_ID", None, None, ("episode id", "episode"))],
       extra=freq)

    def fn(mm):
        mm.h("File-name builder (yellow inputs)")
        mm._A = mm.s.inputs([("Version", 1.0, "dec1", ""), ("Release date", dt.datetime(2026, 1, 20), "date", "")])

    tp(m, "P.8.4",
       lambda mm: [("Dashboard file name", f'="02_Dashboard_v"&TEXT({mm._A["Version"]},"0.0")&"_"&TEXT({mm._A["Release date"]},"yyyy-mm-dd")&".pdf"',
                    "02_Dashboard_v1.0_2026-01-20.pdf", "gen", "Version and date in every file name.")],
       [("t", "Build the write-up name for version 1.1 released 2026-02-03.", "01_Writeup_v1.1_2026-02-03.pdf", None, None,
         ("01_Writeup_v1.1_2026-02-03",)),
        ("t", "Which file opens first for a reviewer: 00_README or 03_Workbook?", "00_README", None, None, ("readme", "00_README.txt"))],
       extra=fn)

    bullet = f"Built a model over {len(D.SM):,} transactions, reconciling ₦{s25 / 1e6:,.1f}m with zero variance"
    tp(m, "P.8.5",
       [("CV bullet built from live numbers", f'="Built a model over "&TEXT(ROWS(tSM),"#,##0")&" transactions, reconciling ₦"&TEXT({S25}/10^6,"0.0")'
                                               '&"m with zero variance"', bullet, "gen", "Action verb + scale + result."),
        ("Loss-making SKUs flagged", '=COUNTIF(tSKU[Profit_2025],"<0")', int((D.SKU.Profit_2025 < 0).sum()), "int", "")],
       [("o", "Rewrite 'Made a student report' as a strong bullet.",
         "Defined a progression measure for 5,840 students and an at-risk list of 1,591 by trigger.")])

    sk = [("Power Query cleaning", "Capstone 1 cleaning log"), ("PivotTables and slicers", "Capstone 1 dashboard"),
          ("SQL GROUP BY", "Mercyland Q1-Q3 queries"), ("Python pandas", "")]

    def skills(mm):
        df = pd.DataFrame(sk, columns=["Skill", "Evidence"])
        calc = {"CV_Claim": ('=IF([@Evidence]="","Leave off the CV","Keep")', "gen", ["Keep" if e else "Leave off the CV" for _, e in sk])}
        table(mm, df, "tSkills", "tSkills: claim a tool only where you have evidence to show", calc=calc, widths={"Skill": 22, "Evidence": 26})

    tp(m, "P.8.6",
       [("Skills you can evidence", '=COUNTIF(tSkills[CV_Claim],"Keep")', 3, "int", "")],
       [("t", "You watched two Power BI videos but built nothing. List 'Power BI' as a skill on the CV? (Yes or No)", "No")], extra=skills)

    head = "Data Analyst | Excel, Power Query, SQL | Retail, Health, Education"

    def li(mm):
        mm.h("LinkedIn headline (yellow): keep it under 220 characters")
        mm._A = mm.s.inputs([("Headline", head, "text", "")])

    tp(m, "P.8.7",
       lambda mm: [("Characters used", f'=LEN({mm._A["Headline"]})', len(head), "int", ""),
                   ("Fits?", f'=IF(LEN({mm._A["Headline"]})<=220,"Fits","Too long")', "Fits", "gen", "")],
       [("o", "Write a one-line LinkedIn post about your first capstone.",
         "I diagnosed a 0.7-point margin fall on ₦733m of sales: deep discounts, not the product mix. Write-up in my featured section.")],
       extra=li)

    tp(m, "P.8.8",
       [("Why this measure? Total profit ÷ total sales", f"={P25}/{S25}", p25 / s25, "pct2", "Matches the finance definition."),
        ("Average of line margins (the wrong one)", f"=SUMPRODUCT((tSM[Year]=2025)*tSM[Profit]/tSM[Sales])/COUNTIFS({Y25})",
         float((c.Profit / c.Sales).mean()), "pct2", "Be ready to show why it is wrong.")],
       [("t", "'Walk me through it' should take about 60 seconds or 10 minutes?", "60 seconds", None, None, ("60 s", "1 minute", "60"))])

    rv = [("Capstone 1 write-up", dt.datetime(2026, 1, 20)), ("Capstone 2 write-up", dt.datetime(2026, 2, 10)),
          ("CV", dt.datetime(2026, 6, 1))]
    asof = dt.datetime(2026, 6, 30)

    def review(mm):
        mm.h("Review calendar (yellow: today's date for the check)")
        A = mm.s.inputs([("As of", asof, "date", "")])
        df = pd.DataFrame(rv, columns=["Item", "Last_Reviewed"])
        calc = {"Next_Due": ("=[@Last_Reviewed]+90", "date", [(d - dt.datetime(1899, 12, 30)).days + 90 for _, d in rv]),
                "Status": (f'=IF([@Next_Due]<{A["As of"]},"Overdue","OK")', "gen",
                           ["Overdue" if d + dt.timedelta(days=90) < asof else "OK" for _, d in rv])}
        table(mm, df, "tReview", "tReview: every item reviewed at least each quarter (90 days)", fmts={"Last_Reviewed": "date"}, calc=calc,
              widths={"Item": 22})

    tp(m, "P.8.9",
       [("Items overdue for review", '=COUNTIF(tReview[Status],"Overdue")', sum(d + dt.timedelta(days=90) < asof for _, d in rv), "int", "")],
       [("t", "A project from two years ago is weaker than your new work. Keep it or retire it?", "retire it", None, None, ("retire",))],
       extra=review)
    m.finish()


# =====================================================================================================
def p9(b, D):
    a, c, s24, s25, p24, p25 = _fy(D)
    m = ModuleSheet(b, "P.9 Interviews & Roadmap")
    m.dataset([("tSM, tStoreKPI", "Data_SM; P.3 sheet", "The live Excel test is run on the SuperMart ledger."),
               ("tGroup, tPy, tRoad, tDB", "On this sheet", "SQL and Python ideas shown with their Excel equivalent, and the roadmap.")])
    T = {}

    fm = ["Take-home case", "Live Excel test", "SQL test", "Behavioural"]
    hr = [6, 4, 4, 2]

    def prep(mm):
        df = pd.DataFrame({"Format": fm, "Prep_Hours": hr})
        table(mm, df, "tPrep", "tPrep: preparation hours per interview format", fmts={"Prep_Hours": "int"}, widths={"Format": 18})

    tp(m, "P.9.1",
       [("Total preparation hours", "=SUM(tPrep[Prep_Hours])", sum(hr), "int", ""),
        ("Format with most preparation", "=INDEX(tPrep[Format],MATCH(MAX(tPrep[Prep_Hours]),tPrep[Prep_Hours],0))", "Take-home case", "gen", "")],
       [("t", "Which format tests cleaning, PivotTables and speed?", "Live Excel test", None, None, ("live excel", "excel test"))],
       extra=prep)

    ss = float(c[c.Zone == "South-South"].Sales.sum())
    kp = c.groupby("Store_Name").agg(S=("Sales", "sum"), P=("Profit", "sum"))
    tp(m, "P.9.2",
       [("FY2025 South-South sales", f'=SUMIFS(tSM[Sales],{Y25},tSM[Zone],"South-South")', ss, N, ""),
        ("Highest-margin store", "=INDEX(tStoreKPI[Store_Name],MATCH(MAX(tStoreKPI[Margin]),tStoreKPI[Margin],0))", (kp.P / kp.S).idxmax(), "gen", ""),
        ("Lines at 40%+ discount", f'=COUNTIFS({Y25},tSM[Discount],">=0.4")/COUNTIFS({Y25})', float((c.Discount >= 0.4).mean()), "pct", "")],
       [("n", "FY2025 sales in the North-Central zone?", f'=SUMIFS(tSM[Sales],{Y25},tSM[Zone],"North-Central")',
         float(c[c.Zone == "North-Central"].Sales.sum()), N, "North-Central sales"),
        ("n", "How many FY2025 lines are Technology?", f'=COUNTIFS({Y25},tSM[Category],"Technology")', int((c.Category == "Technology").sum()),
         "int", "Technology lines")],
       note="Talk while you work: say what each formula does before you press Enter.")

    cats = ["Technology", "Office Supplies", "Furniture"]
    g = c.groupby("Category").Sales.sum()

    def grp(mm):
        df = pd.DataFrame({"Category": cats})
        calc = {"Revenue": (f"=SUMIFS(tSM[Sales],{Y25},tSM[Category],[@Category])", N, [f(g[k]) for k in cats])}
        table(mm, df, "tGroup", "tGroup: SELECT Category, SUM(Sales) ... WHERE Year = 2025 GROUP BY Category, done in Excel", calc=calc,
              widths={"Category": 16})

    tp(m, "P.9.3",
       [("Technology revenue (the first row of the query result)", '=XLOOKUP("Technology",tGroup[Category],tGroup[Revenue])', f(g["Technology"]), N,
         "Same answer as the SQL GROUP BY.")],
       [("o", "Write the SQL for tGroup (table sales, columns Category, Sales, Year).",
         "SELECT Category, SUM(Sales) AS Revenue FROM sales WHERE Year = 2025 GROUP BY Category ORDER BY Revenue DESC;"),
        ("t", "Which SQL clause filters rows before grouping: WHERE or ORDER BY?", "WHERE")],
       extra=grp)

    tp(m, "P.9.4",
       [("Profile: rows", "=ROWS(tSM)", len(D.SM), "int", "Step 1: how much data?"),
        ("Profile: smallest discount", "=MIN(tSM[Discount])", float(D.SM.Discount.min()), "pct0", "Step 2: are the values sensible?"),
        ("Profile: largest discount", "=MAX(tSM[Discount])", float(D.SM.Discount.max()), "pct0", ""),
        ("Profile: blank sales", "=COUNTBLANK(tSM[Sales])", 0, "int", "Step 3: anything missing?")],
       [("n", "How many lines in all years made a loss?", '=COUNTIF(tSM[Profit],"<0")', int((D.SM.Profit < 0).sum()), "int", "Loss lines"),
        ("o", "Describe your process in one sentence.", "Profile the data, decide each fix, reconcile to the control total, then analyse.")])

    def star(mm):
        mm.h("STAR evidence: the join error (yellow inputs from the story)")
        mm._A = mm.s.inputs([("Rows returned by the AI query", 56725, "int", ""), ("Transactions in the table", 11000, "int", "")])

    tp(m, "P.9.5",
       lambda mm: [("Rows per transaction", f'={mm._A["Rows returned by the AI query"]}/{mm._A["Transactions in the table"]}', 56725 / 11000, "dec2",
                    "Each sale was repeated about 5 times: a many-to-many join.")],
       [("mc", "What is the right STAR order?", ["Situation, Task, Action, Result", "Task, Situation, Result, Action",
                                                 "Action, Result, Situation, Task", "Result, Action, Task, Situation"], "A"),
        ("o", "Write the Result line.", "Revenue corrected from ₦7.19bn to ₦1.39bn before the deck went out; I now check row counts after every join.")],
       extra=star)

    road = [("Power BI", 4), ("SQL", 6), ("Python", 8)]

    def rd(mm):
        df = pd.DataFrame(road, columns=["Tool", "Weeks"])
        T["r"] = table(mm, df, "tRoad", "tRoad: suggested order and time (weeks, upper estimate)", fmts={"Weeks": "int"})
        mm.s.chart("column", [{"name": "Weeks", "categories": T["r"].ref("Tool"), "values": T["r"].ref("Weeks"), "labels": True}],
                   "Suggested order and time (weeks)", "", "Weeks", legend=False, rows=12, size=(460, 220))

    tp(m, "P.9.6",
       [("Weeks for the whole roadmap", "=SUM(tRoad[Weeks])", 18, "int", ""),
        ("Weeks for Power BI", '=XLOOKUP("Power BI",tRoad[Tool],tRoad[Weeks])', 4, "int", "First: Power Query and the star schema transfer.")],
       [("t", "Which Excel skill transfers directly to Power BI: Power Query or Goal Seek?", "Power Query")], extra=rd)

    dbs = [("supermart_online.db", 6, 11000), ("mercyland_hospital.db", 5, 58856)]

    def db(mm):
        df = pd.DataFrame(dbs, columns=["Database", "Tables", "Main_Rows"])
        table(mm, df, "tDB", "tDB: the two practice databases from Week 3", fmts={"Tables": "int", "Main_Rows": "int"}, widths={"Database": 22})

    tp(m, "P.9.7",
       [("Tables to practise on", "=SUM(tDB[Tables])", 11, "int", ""), ("Admissions rows in mercyland_hospital.db", "=INDEX(tDB[Main_Rows],2)", 58856, "int", "")],
       [("t", "Which program opens the .db files: DB Browser for SQLite or Word?", "DB Browser for SQLite", None, None, ("db browser",))], extra=db)

    py = [("len(df)", "=ROWS(tSM)", len(D.SM), "int"), ("df['Sales'].sum()", "=SUM(tSM[Sales])", float(D.SM.Sales.sum()), N),
          ("df[df.Year==2025]['Sales'].sum()", f"={S25}", s25, N)]

    def pyt(mm):
        df = pd.DataFrame({"Python_pandas": [x[0] for x in py], "Excel": [x[1].lstrip("=") for x in py]})
        calc = {"Value": ([x[1] for x in py], "gen", [x[2] for x in py])}
        table(mm, df, "tPy", "tPy: three pandas lines and the Excel formula that gives the same answer", calc=calc,
              widths={"Python_pandas": 30, "Excel": 30})

    tp(m, "P.9.8",
       [("Same answer as len(df)", "=INDEX(tPy[Value],1)", len(D.SM), "int", "Python repeats what you already do in Excel."),
        ("Rows after cleaning (df.drop_duplicates() and dropna)", "=3387-60-15", 3312, "int", "The cleaning log, re-created in pandas.")],
       [("t", "Which Python library draws charts: matplotlib or sqlite3?", "matplotlib"),
        ("o", "Name one first Python project.", "Re-create the SuperMart cleaning log from the dirty CSV with pandas.")],
       extra=pyt)
    m.finish()
