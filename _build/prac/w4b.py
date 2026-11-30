"""Week 4 tutor practicals, part B: 4.7 storytelling, 4.8 report writing, 4.9 presentations, 4.10 audit & protect,
4.11 AI co-pilots, 4.12 verifying AI, 4.13 ethics / PII / PHI, 4.14 benchmarks.

The story numbers (zone growth, shares, control totals) are computed from pdata, so every sentence matches its table."""
import random

import pandas as pd

from pdata import HOSP, RETAIL, STORES, blk, names, rows
from pkit import M, T
from w3a import run
from w4a import COST, FIXED, PRICE, UNITS


def ng(x):
    return f"{'−' if x < 0 else ''}₦{abs(x):,.0f}"


def pc(x):
    return f"{'+' if x > 0 else '−' if x < 0 else ''}{abs(x):.0%}"


def prompt(lines, caption="Prompt"):
    lines = lines if isinstance(lines, list) else lines.split("\n")
    return dict(rows=[[caption]] + [[x] for x in lines], code=True, plain_header=True)


R = RETAIL.copy()
R["Q"] = "Q" + pd.to_datetime(R.OrderDate).dt.quarter.astype(str)
_zq = R.pivot_table(index="Zone", columns="Q", values="Sales", aggfunc="sum").fillna(0).astype(int)
_zq["chg"] = _zq.Q2 / _zq.Q1 - 1
ZDF = _zq[["Q1", "Q2"]].reset_index()
ZS = dict(rows=rows(ZDF), fmts={"Q1": "naira", "Q2": "naira"})
Q1T, Q2T = int(_zq.Q1.sum()), int(_zq.Q2.sum())
G = Q2T / Q1T - 1
WZ, BZ = _zq.chg.idxmin(), _zq.chg.idxmax()
WC, BC = _zq.chg[WZ], _zq.chg[BZ]
WROW = list(ZDF.Zone).index(WZ) + 1
WSTORE = STORES[STORES.Zone == WZ].Store.iloc[0]
TOPQ2 = _zq.Q2.idxmax()
HEAD = f"Sales up {G:.0%} in Q2, but {WZ} fell {abs(WC):.0%}"
_ret = R[R.Customer == "Returning"].Sales.sum() / R.Sales.sum()
_ax = int(sorted(_zq.Q2)[1] * 0.9 // 100000 * 100000)
SLIDE = f"Sales grew {G:.0%} in Q2. {BZ} grew fastest ({pc(BC)}). {WZ} fell {abs(WC):.0%}. Action: restock {WSTORE}."

m47 = M("4.7 Storytelling", "Module 4.7 Data Storytelling", [
    T("4.7.1", "Why Storytelling Matters", "Numbers alone do not get action. A story says what happened, why it matters, what to do."),
    T("4.7.2", "The Three-Act Narrative", "Setup (context) → Conflict (the problem in the data) → Resolution (the recommendation).",
      data=[["Act", "Example"], ["Setup", f"Q2 sales rose {G:.0%} overall, to {ng(Q2T)}"], ["Conflict", f"{WZ} fell {abs(WC):.0%}: the only zone down"],
            ["Resolution", f"Restock {WSTORE} and review its supply route"]]),
    T("4.7.3", "The Headline Message", "One sentence a busy manager remembers. Work it out from the data: SuperMart sales by zone, Q1 vs Q2 2025.",
      data=[ZS], tasks=[("Overall growth =SUM(D~1:D~n)/SUM(C~1:C~n)-1", "=SUM(D~1:D~n)/SUM(C~1:C~n)-1", "pct"),
                        (f"{WZ} change =D~{WROW}/C~{WROW}-1", f"=D~{WROW}/C~{WROW}-1", "pct")]),
    T("4.7.4", "Message Hierarchy", "Headline first, then 2-3 supporting points, then detail.",
      data=[["Level", "Text"], ["Headline", HEAD], ["Support 1", f"{BZ} grew fastest ({pc(BC)})"],
            ["Support 2", f"{TOPQ2} is still the biggest zone ({ng(_zq.Q2.max())} in Q2)"], ["Detail", "Zone table in the appendix"]]),
    T("4.7.5", "Choosing Evidence for the Audience", "CEO: one KPI and the decision. Manager: zone chart. Analyst: the full table.",
      data=[["Audience", "Show"], ["CEO", "Headline + 1 chart"], ["Zone manager", "Chart by zone + store list"], ["Analyst", "Full table and method"]]),
    T("4.7.6", "Titles That State the Finding", "Replace 'Sales by zone' with what the chart proves.", data=[ZS],
      chart=dict(type="column", cats="B~1:B~n", vals=["C~1:C~n", "D~1:D~n"], names=["Q1", "Q2"], title=f"{WZ} is the only zone that fell in Q2", legend=True)),
    T("4.7.7", "Annotation and Callouts", "Point at the one bar that matters.", data=[ZS],
      chart=dict(type="column", cats="B~1:B~n", vals=["D~1:D~n"], title="Q2 sales by zone"),
      steps=[(f"Click the {WZ} bar twice > + > Data Label; Insert > Shapes > Callout: '{pc(WC)} vs Q1'", "Eyes go straight to the problem")]),
    T("4.7.8", "Avoiding Misleading Presentations", "A value axis that does not start at 0 makes small differences look huge.", data=[ZS],
      chart=dict(type="column", cats="B~1:B~n", vals=["D~1:D~n"], title="Axis from 0: honest"),
      steps=[(f"Copy the chart > double-click the value axis > Minimum {_ax:,}", "Some bars vanish and small gaps look enormous: misleading"),
             ("Set Minimum back to Auto (0)", "Honest again")]),
    T("4.7.9", "Structuring the Written Narrative", "Paragraph = point + evidence + so-what.",
      data=[["Part", "Text"], ["Point", f"{WZ} is falling."],
            ["Evidence", f"Sales dropped from {ng(_zq.Q1[WZ])} to {ng(_zq.Q2[WZ])} ({pc(WC)}) while every other zone grew."],
            ["So what", f"Without action {WSTORE} loses its customers to competitors."]]),
])

m48 = M("4.8 Report Writing", "Module 4.8 Report Writing", [
    T("4.8.1", "Report Structure", "Title → executive summary → findings → recommendations → appendix (method, data).",
      data=[["Section", "Length"], ["Executive summary", "½ page"], ["Findings", "2-3 pages"], ["Recommendations", "½ page"], ["Appendix", "As needed"]]),
    T("4.8.2", "Writing the Executive Summary", "Answer first. 3-5 sentences with the key numbers.", data=[ZS],
      tasks=[('Sentence built from the data ="Q2 sales were ₦"&TEXT(SUM(D~1:D~n),"#,##0")&", up "&TEXT(SUM(D~1:D~n)/SUM(C~1:C~n)-1,"0%")&" on Q1."',
              '="Q2 sales were ₦"&TEXT(SUM(D~1:D~n),"#,##0")&", up "&TEXT(SUM(D~1:D~n)/SUM(C~1:C~n)-1,"0%")&" on Q1."', "gen")]),
    T("4.8.3", "Layout and White Space", "Margins, short paragraphs, one idea per block. White space is not wasted space."),
    T("4.8.4", "Table Design for Reports", "Right-align numbers, thousands separators, no heavy grid, totals in bold.", data=[ZS],
      steps=[("Select B~h:D~n > Home > Comma Style > Decrease Decimal twice; Borders > No Border; Bottom Border under the header", "A clean report table")],
      tasks=[("Total Q2 for the bold total row =SUM(D~1:D~n)", "=SUM(D~1:D~n)", "naira")]),
    T("4.8.5", "Page Setup for Reports", "Print area, orientation, fit to width, repeat header row.",
      steps=[("Page Layout > Print Titles > Rows to repeat at top: the header row", "Header on every printed page"),
             ("Page Layout > Width: 1 page; Margins: Narrow", "No columns spill onto page 2")]),
    T("4.8.6", "Exporting to PDF", "PDF fixes the layout for readers.", steps=[("File > Export > Create PDF/XPS > Options: Selection or Active sheet", "A PDF that looks the same on every device")]),
    T("4.8.7", "Version Control for Reports", "File names with date and version; never 'final_final2'.",
      data=[["Bad", "Good"], ["report final.xlsx", "ETEH_Q2_Sales_Report_2025-07-04_v1.xlsx"], ["report final2 (1).xlsx", "ETEH_Q2_Sales_Report_2025-07-06_v2.xlsx"]],
      tasks=[('Build a name ="ETEH_Q2_Sales_Report_"&TEXT(DATE(2025,7,4),"yyyy-mm-dd")&"_v1.xlsx"', '="ETEH_Q2_Sales_Report_"&TEXT(DATE(2025,7,4),"yyyy-mm-dd")&"_v1.xlsx"', "gen")]),
    T("4.8.8", "Review Checklist for Reports", f"Check before sending: the headline says Q2 sales were {ng(Q2T)}.", data=[ZS],
      tasks=[(f"Totals tie: table total = headline figure? =SUM(D~1:D~n)={Q2T}", f"=SUM(D~1:D~n)={Q2T}", "gen")],
      steps=[("Review > Spelling (F7); Review > Check Accessibility", "No spelling or accessibility issues")]),
])

m49 = M("4.9 Presentations", "Module 4.9 Presentations", [
    T("4.9.1", "Presentation Structure", "Title → headline → 3 findings → recommendation → questions."),
    T("4.9.2", "One Message per Slide", "The slide title is the message; the chart proves it.",
      data=[["Slide title (weak)", "Slide title (one message)"], ["Zone results", f"{WZ} fell {abs(WC):.0%} in Q2"],
            ["Customer data", f"Returning customers bring {_ret:.0%} of sales"]]),
    T("4.9.3", "Building Charts for Projection", "Big fonts (≥ 14), few bars, high contrast, no gridlines.", data=[ZS],
      chart=dict(type="bar", cats="B~1:B~n", vals=["D~1:D~n"], title=f"{TOPQ2} leads Q2", labels=True),
      steps=[("Select the chart > Home > font size 14 > delete gridlines > Copy > PowerPoint: Paste Special > Picture (PNG)", "Sharp, readable on a projector")]),
    T("4.9.4", "Text Density on Slides", "No more than ~30 words per slide; say the rest aloud.", data=[["Slide text"], [SLIDE]],
      tasks=[('Words on the slide =LEN(TRIM(B~1))-LEN(SUBSTITUTE(B~1," ",""))+1', '=LEN(TRIM(B~1))-LEN(SUBSTITUTE(B~1," ",""))+1', "int")]),
    T("4.9.5", "Consistent Visual Identity", "Same fonts, colours and title position on every slide: use the slide master.",
      steps=[("PowerPoint > View > Slide Master > set title font and colours once", "Every slide follows")]),
    T("4.9.6", "Tables on Slides", f"Max ~5 rows × 4 columns; highlight the row that matters ({WZ}).",
      data=[dict(ZS, hl={(WROW, 0), (WROW, 1), (WROW, 2)})]),
    T("4.9.7", "Handling Questions", "Pause, repeat the question, answer briefly, offer the appendix slide.",
      data=[["Question", "Prepared answer"], [f"Why did {WZ} fall?", f"Stock-outs at {WSTORE} in Q2 (appendix slide 9)"],
            [f"Is {G:.0%} growth good?", f"{'Above' if G > 0.05 else 'Below'} the 5% target"]]),
    T("4.9.8", "Timing a Presentation", "About 1-2 minutes per slide.", data=[["Slides", "Minutes per slide"], [12, 1.5]],
      tasks=[("Talk time (minutes) =B~1*C~1", "=B~1*C~1", "dec1"), ("Slides for a 10-minute slot =ROUNDDOWN(10/C~1,0)", "=ROUNDDOWN(10/C~1,0)", "int")]),
    T("4.9.9", "Accessible and Robust Decks", "Alt text, contrast, fonts embedded, a PDF backup on a flash drive."),
    T("4.9.10", "Delivering the Analysis", "Start with the answer, look at the room, end with the decision you need."),
])

# ------------------------------------------------------------------------------------------- 4.10 audit: the 4.6 bakery model
MOD = dict(rows=[["Item", "Value"], ["Units", UNITS], ["Price", PRICE], ["Cost", COST], ["Fixed", FIXED]], fmts={"Value": "int"})
EXP = [["Month", "Diesel (₦)"], ["Jan", 184000], ["Feb", 176500], ["Mar", "203000"], ["Apr", 191200], ["May", 188000], ["Jun", 215400]]
_ok = sum(v for _, v in EXP[1:] if isinstance(v, int))
_all = sum(int(v) for _, v in EXP[1:])
m410 = M("4.10 Audit & Protect", "Module 4.10 Audit & Protect", [
    T("4.10.1", "Why Auditing Matters", "One wrong reference can change a decision. Audit before you share."),
    T("4.10.2", "Trace Precedents and Dependents", "Arrows show which cells feed a formula and which formulas use a cell. The bakery model from 4.6:", data=[MOD],
      tasks=[("Profit =C~1*(C~2-C~3)-C~4", "=C~1*(C~2-C~3)-C~4", "naira")],
      steps=[("Click your Profit cell > Formulas > Trace Precedents", "Blue arrows from C~1:C~4"), ("Click C~2 > Trace Dependents", "An arrow to Profit"),
             ("Formulas > Remove Arrows", "Arrows gone")]),
    T("4.10.3", "Show Formulas and Evaluate Formula", "Ctrl+` shows every formula; Evaluate Formula steps through one.", data=[MOD],
      tasks=[("Margin per loaf =C~2-C~3", "=C~2-C~3", "naira")],
      steps=[("Press Ctrl+` (the key above Tab)", "Formulas instead of results; press again to go back"),
             ("Click your Margin cell > Formulas > Evaluate Formula > Evaluate", f"{PRICE} − {COST} → {PRICE - COST}")]),
    T("4.10.4", "Error Checking and Watch Window", "Green triangles flag problems; the Watch Window keeps key cells in view. March was typed as text.",
      data=[dict(rows=EXP, fmts={"Diesel (₦)": "int"}, hl={(3, 1)})],
      tasks=[("=SUM(C~1:C~n) (text '203000' is skipped!)", "=SUM(C~1:C~n)", "naira"), ("Fixed =SUMPRODUCT(--C~1:C~n)", "=SUMPRODUCT(--C~1:C~n)", "naira")],
      steps=[("Click C~3 > the warning icon > Convert to Number", f"The SUM becomes {_all:,} (it was {_ok:,})"),
             ("Formulas > Watch Window > Add Watch > your SUM cell", "The total stays visible while you scroll")]),
    T("4.10.5", "Protecting Sheets and Workbooks", "Unlock input cells, then protect the sheet so formulas cannot be overwritten.", data=[MOD],
      steps=[("Select C~1:C~4 > Ctrl+1 > Protection > untick Locked", "Inputs stay editable"),
             ("Review > Protect Sheet > (optional password) > OK", "Typing in a formula cell is refused; inputs still work"),
             ("Review > Protect Workbook > Structure", "Sheets cannot be added, deleted or renamed")]),
    T("4.10.6", "Recording a Macro", "Record repetitive formatting once, replay with one click. Save as .xlsm.", data=[ZS],
      steps=[("View > Macros > Record Macro: name FormatTable, Use Relative References off > OK", "Recording starts"),
             ("Select B~h:D~n > bold header, Comma Style, AutoFit > View > Macros > Stop Recording", "Macro saved"),
             ("Clear the formats > View > Macros > View Macros > FormatTable > Run", "The formatting comes back in one click")]),
    T("4.10.7", "Documenting Automation", "Write what each macro does, who made it, and when.",
      data=[["Macro", "Does", "Author", "Date"], ["FormatTable", "Bold header, comma style, autofit on B:D", "Tutor", "2025-07-04"]]),
])

# ------------------------------------------------------------------------------------------- 4.11 / 4.12 AI
SCHEMA = ["Table tSales: OrderDate (date), Store (text), Category (text), Qty (whole number), Sales (₦)",
          "Table tStores: Store (text, key), City (text), Zone (text)"]
AI = R.head(40)[["OrderID", "OrderDate", "Store", "Sales"]].reset_index(drop=True)
_mar = AI[pd.to_datetime(AI.OrderDate).dt.month == 3]
AIS = _mar.Store.value_counts().index[0]
_hit = _mar[_mar.Store == AIS].Sales.tolist()
SQLQ = ["SELECT store_id, SUM(sales) AS total", "FROM orders", "WHERE order_date BETWEEN '2025-03-01' AND '2025-03-31'", "GROUP BY store_id;"]
_sq = run("\n".join(SQLQ))
m411 = M("4.11 AI Co-pilots", "Module 4.11 AI Co-pilots", [
    T("4.11.1", "What an AI Co-pilot Can and Cannot Do", "Can: draft formulas, SQL, text, explanations. Cannot: see your data unless you paste it, guarantee correctness, take responsibility."),
    T("4.11.2", "Prompt Structure for Analytical Tasks", "Role + context + task + format + constraints.",
      data=[prompt(["Role: You are an Excel 2021 analyst.", "Context: table tSales with columns OrderDate, Store, Sales.",
                    f"Task: write one formula for total Sales for {AIS} in March 2025.", "Format: the formula only, then one line explaining it.",
                    "Constraints: no Microsoft 365-only functions."])]),
    T("4.11.3", "Schema Prompts", "Describe the tables (names, columns, types), never paste real records.", data=[prompt(SCHEMA, "Schema to paste")]),
    T("4.11.4", "Generating Excel Formulas with AI", "Ask, then TEST the formula on data where you can check the answer by hand.", data=[blk(AI)],
      tasks=[(f'AI\'s answer, typed in: =SUMIFS(E~1:E~n,D~1:D~n,"{AIS}",C~1:C~n,">="&DATE(2025,3,1),C~1:C~n,"<="&DATE(2025,3,31))',
              f'=SUMIFS(E~1:E~n,D~1:D~n,"{AIS}",C~1:C~n,">="&DATE(2025,3,1),C~1:C~n,"<="&DATE(2025,3,31))', "naira"),
             (f"Check by hand: the {len(_hit)} March {AIS} orders ={'+'.join(map(str, _hit))}", "=" + "+".join(map(str, _hit)), "naira")]),
    T("4.11.5", "Generating SQL with AI", "Give the schema; run the SQL on a copy; compare one number with Excel.", data=[prompt(SQLQ, "AI's SQL")],
      steps=[("Run it in DB Browser on the shop.db copy from Week 3", f"{len(_sq) - 1} rows, one per store with March orders"),
             ("Check one store with SUMIFS in Excel (Week 3, 3.3.9 table)", f"{_sq[1][0]}: {ng(_sq[1][1])} in both")],
      result=_sq, result_fmts={"total": "naira"}),
    T("4.11.6", "Explaining Code and Formulas with AI", "Paste a formula, ask 'explain step by step'. Then check the explanation with Evaluate Formula.",
      data=[prompt(["Explain step by step what this formula does:", '=IFERROR(INDEX(C2:C50,MATCH(F2,B2:B50,0)),"not found")'])]),
    T("4.11.7", "Using AI for Narrative and Communication", "Give it your numbers; ask for a 3-sentence summary; check every number it writes.",
      data=[prompt(["Write a 3-sentence executive summary for a regional manager.",
                    f"Facts: Q2 sales {ng(Q2T)}, up {G:.0%} on Q1. {WZ} fell {abs(WC):.0%}. {BZ} grew {BC:.0%}.",
                    "Do not add any facts that are not listed."])]),
    T("4.11.8", "Prohibited AI Use: Confidential and Personal Data", "Never paste names, phone numbers, patient or student records, salaries or passwords into a public AI tool.",
      data=[["Allowed", "Not allowed"], ["Column names and types", "Customer names and phone numbers"], ["Made-up sample rows", "Patient diagnoses"], ["Aggregated totals", "Student IDs with grades"]]),
    T("4.11.9", "AI Limitations Every Analyst Must Know", "It can invent functions, columns and numbers, and sound sure while wrong.",
      data=[["Limitation", "Example"], ["Invents functions", "=TEXTSPLIT in Excel 2021 (not available)"], ["Wrong arithmetic", "Says 450 + 300 = 850"],
            ["Out-of-date knowledge", "Old menu names"], ["No access to your file", "Guesses column names"]]),
    T("4.11.10", "Building an AI-Assisted Workflow", "Draft with AI → test on known data → control total → document what AI did.",
      data=[["Step", "Who"], ["1. Describe the schema", "Analyst"], ["2. Draft formula / SQL", "AI"], ["3. Test on known numbers", "Analyst"],
            ["4. Control total", "Analyst"], ["5. Note AI use in the log", "Analyst"]]),
])

_st = R.groupby(["Store", "Zone"]).Sales.sum().reset_index().sort_values("Sales", ascending=False).reset_index(drop=True)
CT = _st[["Store", "Zone", "Sales"]]
_skip = CT.iloc[-1]
AI_TOTAL = int(CT.Sales.sum() - _skip.Sales)
_zs = CT.groupby("Zone").Sales.sum()
_drop = _zs.idxmin()
AIZ = _zs.drop(_drop).reset_index()
MISS = CT.copy().astype(object)
MISS.loc[2, "Sales"] = None
_miss_n = len(MISS) - 1
m412 = M("4.12 Verify AI", "Module 4.12 Verifying AI Output", [
    T("4.12.1", "What a Hallucination Is", "Confident output that is false: a made-up number, function or source."),
    T("4.12.2", "Verification Protocol for AI Output", f"Recalculate, reconcile, re-read. The AI says total sales are {ng(AI_TOTAL)}.", data=[blk(CT)],
      tasks=[("Recalculate =SUM(D~1:D~n)", "=SUM(D~1:D~n)", "naira"), (f"Gap =SUM(D~1:D~n)-{AI_TOTAL}", f"=SUM(D~1:D~n)-{AI_TOTAL}", "naira")],
      steps=[("Look for a row whose sales equal the gap", f"{_skip.Store} ({ng(_skip.Sales)}): the AI skipped the last row")]),
    T("4.12.3", "The Control Total Discipline", "Every transformed table must still add up to the source total.",
      data=[blk(CT, caption="Source: sales by store"), blk(AIZ, caption="AI's zone summary")],
      tasks=[("Source total =SUM({Sales:})", "=SUM({Sales:})", "naira"), ("Summary total =SUM({2:Sales:})", "=SUM({2:Sales:})", "naira"),
             ("Ties? =SUM({Sales:})=SUM({2:Sales:})", "=SUM({Sales:})=SUM({2:Sales:})", "gen")],
      steps=[("Compare the zone lists", f"{_drop} is missing from the AI's summary ({ng(_zs[_drop])})")]),
    T("4.12.4", "Spotting Plausible but Wrong Output", f"Looks right, is wrong: {MISS.Store[2]}'s sales are missing, and the AI treated the blank as 0 and "
      f"divided by {len(MISS)}.", data=[blk(MISS, fmts={"Sales": "naira"})],
      tasks=[("Correct average (blank skipped) =AVERAGE(D~1:D~n)", "=AVERAGE(D~1:D~n)", "naira"),
             (f"AI's average (blank as 0) =SUM(D~1:D~n)/{len(MISS)}", f"=SUM(D~1:D~n)/{len(MISS)}", "naira")]),
    T("4.12.5", "Provenance and Audit Trails for AI-Assisted Work", "Log the prompt, the tool, the date, what you changed and how you checked.",
      data=[["Date", "Tool", "Prompt (short)", "Used for", "Checked by"], ["2025-07-04", "AI assistant", f"SUMIFS for {AIS} March", "Cell F12", "Control total + hand check"]]),
    T("4.12.6", "When to Discard AI Output Entirely", "Discard when it fails a control total, uses functions you lack, or you cannot explain it."),
    T("4.12.7", "Responsibility and Sign-Off", "The analyst signs off, not the AI. 'The AI said so' is never a defence."),
    T("4.12.8", "A Verification Checklist for AI-Assisted Analysis", "Tick every line before you share.",
      data=[["Check", "Done?"], ["Recalculated key numbers", None], ["Control totals tie", None], ["Functions exist in Excel 2021", None], ["No personal data was pasted", None], ["AI use logged", None]],
      tasks=[("Checks still open =COUNTBLANK(C~1:C~n)", "=COUNTBLANK(C~1:C~n)", "int")]),
])

# ------------------------------------------------------------------------------------------- 4.13 ethics
_rng = random.Random(413)
_hp = HOSP.head(30)
PAT = pd.DataFrame({"PatientID": _hp.PatientID, "Name": names(_rng, 30),
                    "Phone": [f"0{_rng.choice([803, 805, 806, 810, 813, 816, 703, 706, 905])}{_rng.randint(1000000, 9999999)}" for _ in range(30)],
                    "Age": _hp.Age, "Ward": _hp.Ward, "Diagnosis": _hp.Diagnosis}).reset_index(drop=True)
_pairs = PAT.groupby(["Ward", "Diagnosis"]).size().sort_values()
BIGP, SMALLP = _pairs.index[-1], _pairs.index[0]
_hl_pii = {(i + 1, c) for i in range(len(PAT)) for c in (1, 2)}
_cnt = lambda p: f'COUNTIFS(tPatients[Ward],"{p[0]}",tPatients[Diagnosis],"{p[1]}")'
FAIR = [["State", "Applicants", "Approved"], ["Lagos", 240, 156], ["Oyo", 120, 70], ["Kano", 150, 48], ["Rivers", 110, 66], ["Borno", 60, 15]]
m413 = M("4.13 Ethics PII PHI", "Module 4.13 Ethics, PII and PHI", [
    T("4.13.1", "Why Data Ethics Belongs in the Bootcamp", "Analysts handle real people's data. Mistakes harm people and break the law (Nigeria Data Protection Act 2023)."),
    T("4.13.2", "What Counts as Personal Data (PII)", "Anything that identifies a person: name, phone, email, address, ID numbers (tinted red). 4.13 uses this table.",
      data=[dict(blk(PAT, table="tPatients", caption="Patient list ({n}): fictional"), hl=_hl_pii)]),
    T("4.13.3", "What Counts as Health Data (PHI)", "Health information linked to a person (diagnosis, ward stay) is extra-sensitive. In tPatients (4.13.2) "
      "the Ward and Diagnosis columns, joined to a name, are PHI.",
      steps=[("Select the Diagnosis column of tPatients > Home > Fill Color: light red", "Every PHI cell is marked")]),
    T("4.13.4", "Data Minimisation", "Keep only the columns the question needs. 'Cases by ward' needs Ward and Diagnosis only (from tPatients, 4.13.2).",
      steps=[("Copy tPatients to a new sheet > delete the PatientID, Name and Phone columns", "Ward, Diagnosis (and Age if needed) are enough")]),
    T("4.13.5", "Anonymisation and Aggregation", "Mask, or better, aggregate. Hide small counts (< 5) so no one can be singled out. Uses tPatients (4.13.2).",
      tasks=[('Masked name =LEFT(INDEX(tPatients[Name],1),1)&"***"', '=LEFT(INDEX(tPatients[Name],1),1)&"***"', "gen"),
             ('Masked phone =REPLACE(INDEX(tPatients[Phone],1),5,4,"****")', '=REPLACE(INDEX(tPatients[Phone],1),5,4,"****")', "gen"),
             (f"{BIGP[1]} cases in {BIGP[0]} ={_cnt(BIGP)}", f"={_cnt(BIGP)}", "int"),
             (f"{SMALLP[1]} in {SMALLP[0]}, safe to publish? =IF({_cnt(SMALLP)}<5,\"<5\",{_cnt(SMALLP)})", f'=IF({_cnt(SMALLP)}<5,"<5",{_cnt(SMALLP)})', "gen")]),
    T("4.13.6", "Consent, Purpose and Legal Basis", "Use data only for the purpose people were told, with a lawful basis.",
      data=[["Purpose", "OK?"], ["Patient care and hospital planning", "Yes: stated purpose"], ["Selling phone numbers to a marketer", "No"], ["Training an AI tool on records", "No, not without a legal basis"]]),
    T("4.13.7", "Bias and Fairness in Analysis", "Check results by group; a model or rule can treat groups unequally. Loan approvals by state:",
      data=FAIR,
      tasks=[("Approval rate Lagos =D~1/C~1", "=D~1/C~1", "pct"), ("Approval rate Kano =D~3/C~3", "=D~3/C~3", "pct"),
             ("Approval rate Borno =D~5/C~5", "=D~5/C~5", "pct"), ("Overall rate =SUM(D~1:D~n)/SUM(C~1:C~n)", "=SUM(D~1:D~n)/SUM(C~1:C~n)", "pct")]),
    T("4.13.8", "Retention and Secure Handling", "Keep it only as long as needed; password-protect files; never email raw records.",
      steps=[("File > Info > Protect Workbook > Encrypt with Password", "The file cannot be opened without the password")]),
    T("4.13.9", "Governance and Accountability", "Named data owner, access list, and a log of who used what.",
      data=[["Dataset", "Owner", "Access", "Review"], ["Patient visits", "Head of Records", "Analysts (read-only)", "Every 6 months"]]),
])

# ------------------------------------------------------------------------------------------- 4.14 benchmarks
ALOS = float(HOSP.LOS.mean())
WA = HOSP.groupby("Ward").LOS.mean().round(1)
BENCH = [["Ward type", "Benchmark ALOS", "PDF total row"], ["Medical", 5.2, None], ["Surgical", 4.8, None], ["Maternity", 2.5, None], ["Paediatric", 3.9, 4.10]]
ADM = pd.to_datetime(HOSP.AdmitDate).dt.month.value_counts().sort_index()
ADMT = [["Month", "Admissions"]] + [[m, int(ADM[i])] for i, m in zip(ADM.index, ["Jan", "Feb", "Mar"])]
WMISS = [["Ward", "ALOS"]] + [[w, (None if w in ("Baobab", "Obeche") else float(v))] for w, v in WA.items()]
m414 = M("4.14 Benchmarks", "Module 4.14 Benchmarks", [
    T("4.14.1", "Beginner: understand benchmark fitness", "A benchmark is fit only if it matches your definition, period and population.",
      data=[["Check", "Ours", "Benchmark"], ["Metric", "ALOS (days)", "ALOS (days)"], ["Period", "2025 Q1", "2024 full year"], ["Population", "Adults, general wards", "All patients incl. maternity"]]),
    T("4.14.2", "Beginner: extract and verify the PDF", "Copy the benchmark figures, then re-add them to check the PDF's own total.", data=BENCH,
      tasks=[("Our average of the rows =AVERAGE(C~1:C~n)", "=AVERAGE(C~1:C~n)", "dec2"), ("Matches the PDF? =ROUND(AVERAGE(C~1:C~n),2)=D~4", "=ROUND(AVERAGE(C~1:C~n),2)=D~4", "gen")]),
    T("4.14.3", "Intermediate: reconcile time periods and definitions", "Convert to the same period before comparing. Mercyland admissions, Q1 2025; "
      "a similar 40-bed hospital reports 220 admissions a year.", data=ADMT,
      tasks=[("Our average month =AVERAGE(C~1:C~n)", "=AVERAGE(C~1:C~n)", "dec1"), ("Our annualised admissions =AVERAGE(C~1:C~n)*12", "=AVERAGE(C~1:C~n)*12", "int"),
             ("Gap vs benchmark =AVERAGE(C~1:C~n)*12/220-1", "=AVERAGE(C~1:C~n)*12/220-1", "pct")]),
    T("4.14.4", "Intermediate: uncertainty and missing data", "Report how much is missing; small samples are uncertain. Two wards have not sent their figures.",
      data=WMISS,
      tasks=[("Missing share =COUNTBLANK(C~1:C~n)/ROWS(C~1:C~n)", "=COUNTBLANK(C~1:C~n)/ROWS(C~1:C~n)", "pct"), ("Average of what we have =AVERAGE(C~1:C~n)", "=AVERAGE(C~1:C~n)", "dec2")]),
    T("4.14.5", "Advanced practical: benchmark decision memo", "Finding → comparison → caveat → decision, in four lines.",
      data=[["Line", "Memo"], ["Finding", f"Our ALOS is {ALOS:.1f} days ({len(HOSP)} discharges, Q1 2025)"],
            ["Comparison", f"Benchmark 4.8 days (surgical, 2024): we are {ALOS / 4.8 - 1:.0%} longer"],
            ["Caveat", "Benchmark is surgical only and a different year"], ["Decision", f"Audit discharge delays in {WA.idxmax()} ({WA.max()} days) before setting a target"]],
      tasks=[(f"Gap ={ALOS:.2f}/4.8-1", f"={ALOS:.2f}/4.8-1", "pct")]),
])

MODULES = [m47, m48, m49, m410, m411, m412, m413, m414]
