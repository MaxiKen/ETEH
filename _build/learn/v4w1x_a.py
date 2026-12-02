"""Edition 4 · Week 1 · extra practice for Modules 1.1 - 1.4 (NO formulas: the Week 1 progression keeps formulas for 1.8).

Each function runs at the END of its tutor block (Kit.extras hook). It adds a PRACTICAL the tutor does live in Excel
(read cells, select a column and read Sum / Average / Count / Min / Max on the status bar, sort by eye, compare two
values), a worked result, and then many more YOUR TURN questions that repeat the practical with one thing changed.
"""
from __future__ import annotations

import pandas as pd

import w1_data as W
from v4w1a import naira, nm, pc

DS = "Data_Stores25"
STC = dict(Store_ID="A", Store_Name="B", Zone="C", Store_Manager="D", Sales="E", Profit="F", Orders="G", Target="H",
           Margin="I", Attainment="J")
SB = "(status bar)"
RD = "(read from the table)"
STAT = {"Sum": lambda s: float(s.sum()), "Average": lambda s: float(s.mean()), "Maximum": lambda s: float(s.max()),
        "Minimum": lambda s: float(s.min()), "Count": lambda s: int(s.notna().sum())}


def srng(col):
    return f"{STC[col]}2:{STC[col]}13"


def practical(m, title, steps):
    m.steps(steps, label="PRACTICAL  ·  " + title + "  (tutor does it live in Excel; no formulas yet)")


def sbar_steps(where, rng, what):
    return [f"Go to {where}.", f"Click the first cell of {rng} and drag down to the last (or click it, then Ctrl+Shift+Down Arrow).",
            f"Look at the status bar at the bottom right of Excel: it shows {what} for the selected cells.",
            "If Minimum or Maximum are missing, right-click the status bar and tick them (block 1.5.13 explains the status bar)."]


def sb_q(m, stat, where, rng, s, col, fmt="naira", data=None, extra=None):
    """Student mirror of a status-bar practical: select rng, read stat."""
    v = STAT[stat](s)
    tol = 1 if (stat == "Average" and fmt == "naira") else None
    m.num(f"Same steps: on {where} select {rng} ({col}). What {stat} does the status bar show?", v,
          f"Select {rng} and read {stat} on the status bar.", fmt=fmt, data=data, extra=extra, tol=tol)


def tsb_q(m, stat, t, col, df, fmt="naira", data=None):
    """Same, for a table written on this sheet."""
    v = STAT[stat](df[col])
    tol = 1 if (stat == "Average" and fmt == "naira") else None
    m.num(f"Same steps: select the {col} cells {t.rng(col)}. What {stat} does the status bar show?", v,
          f"Select {t.rng(col)} and read {stat}.", fmt=fmt, data=data, tol=tol)


def read_q(m, t, i, col, df, fmt="naira", data=None, label=None):
    v = df[col].iloc[i]
    m.num(f"What is the {col} of {label or 'row ' + str(i + 1)}? (Click {t.cell(i, col)} and read it.)", v,
          f"Cell {t.cell(i, col)}.", fmt=fmt, data=data)


def name_q(m, q, ans, why, data=None, extra=None):
    m.short(q, ans, why, data=data, extra=extra)


# ====================================================================== 1.1
def x111(m, k):
    ik = W.table("tIkejaLines")
    t = m.tables["tIkejaLines"]
    practical(m, "read raw facts straight from the table", [
        f"Click cell {t.cell(3, 'Sales')}. The Formula Bar shows {ik.Sales[3]}: one raw fact, the sales of the 4th line.",
        f"Click {t.cell(3, 'Customer_Name')}: the customer of the same line ({ik.Customer_Name[3]}).",
        f"Click {t.cell(3, 'Order_Date')}: the date of the same line. A row = one sales line = one record.",
        f"Select the Order_ID cells {t.rng('Order_ID')} and read Count on the status bar: {len(ik)} raw facts (sales lines)."])
    m.worked([("Sales of the 4th line (one raw fact)", f"(click {t.cell(3, 'Sales')})", ik.Sales[3], "naira", "Data: nothing added up"),
              ("Quantity of the 4th line", f"(click {t.cell(3, 'Quantity')})", ik.Quantity[3], "int", "Data: one value as recorded"),
              ("Number of lines", f"(status bar Count of {t.rng('Order_ID')})", len(ik), "int", "")],
             label="Worked example: raw facts, read cell by cell")
    for i, col, fmt in [(1, "Sales", "naira"), (6, "Profit", "naira"), (9, "Quantity", "int"), (11, "Sales", "naira")]:
        read_q(m, t, i, col, ik, fmt, data="tIkejaLines", label=f"line {i + 1}")
    name_q(m, f"What is the Customer_Name on line 8 (cell {t.cell(7, 'Customer_Name')})?", ik.Customer_Name[7], "Read the cell.",
           data="tIkejaLines")
    name_q(m, f"What is the Sub_Category on line 10 (cell {t.cell(9, 'Sub_Category')})?", ik.Sub_Category[9], "Read the cell.",
           data="tIkejaLines")
    shapes = ["A number", "A word", "A date", "A code"]
    for v, a in [(f"{ik.Sales[2]}", "A number"), (ik.Order_ID[5], "A code"), (ik.Category[1], "A word"),
                 ("2025-01-07", "A date"), (str(ik.Quantity[4]), "A number"), (ik.Customer_Name[0], "A word")]:
        m.pick(f"Which shape of data is '{v}'?", shapes, a, f"'{v}' is {a.lower()}.")


def x112(m, k):
    ik = W.table("tIkejaLines")
    t = m.tables["tIkejaLines"]
    practical(m, "turn 12 raw sales lines into information with the status bar Sum", [
        "QUESTION: how much did these 12 sales lines sell in total? One raw line cannot answer it; a total can.",
        f"Select the Sales cells {t.rng('Sales')} (click {t.cell(0, 'Sales')}, then Shift+click {t.cell(11, 'Sales')}).",
        f"Read Sum on the status bar: {naira(ik.Sales.sum())}. Twelve raw facts have become one piece of information.",
        "Read Maximum too: the biggest single sale. In block 1.8 you will learn to keep these results with SUM and MAX."])
    m.worked([("Total sales of the 12 lines", f"(status bar Sum of {t.rng('Sales')})", ik.Sales.sum(), "naira", "Information: 'how much?'"),
              ("Largest single sale", f"(status bar Maximum of {t.rng('Sales')})", ik.Sales.max(), "naira", "Information: 'biggest?'")],
             label="Worked example: the status bar turns data into information")
    tsb_q(m, "Sum", t, "Profit", ik, data="tIkejaLines")
    tsb_q(m, "Sum", t, "Quantity", ik, fmt="int", data="tIkejaLines")
    tsb_q(m, "Maximum", t, "Profit", ik, data="tIkejaLines")
    tsb_q(m, "Minimum", t, "Sales", ik, data="tIkejaLines")
    for s, a in [("Sales of one line: ₦16,590", "Data"), (f"The 12 lines sold {naira(ik.Sales.sum())} in total", "Information"),
                 ("Quantity = 3", "Data"), (f"The biggest single sale was {naira(ik.Sales.max())}", "Information"),
                 ("Customer_Name = Kemi Ojo", "Data"), ("Office Supplies appears on most of the 12 lines", "Information")]:
        m.pick(f"Data or information? '{s}'", ["Data", "Information"], a,
               "Worked out from many lines: information." if a == "Information" else "One raw recorded value: data.")


def x113(m, k):
    ik = W.table("tIkejaLines")
    t = m.tables["tIkejaLines"]
    practical(m, "the same column as data and as information", [
        f"Click {t.cell(0, 'Sales')}: the first line's sales. That is DATA (one raw fact).",
        f"Select {t.rng('Sales')} and read Average on the status bar: {naira(ik.Sales.mean())} per line.",
        "That average is INFORMATION (worked out from all 12). Same column, different meaning: processing makes the difference."])
    m.worked([("Data: sales of line 1", f"(click {t.cell(0, 'Sales')})", ik.Sales[0], "naira", "One raw fact"),
              ("Information: average sale per line", f"(status bar Average of {t.rng('Sales')})", ik.Sales.mean(), "naira",
               "Total ÷ number of lines")], label="Worked example: one raw value versus an average")
    tsb_q(m, "Average", t, "Profit", ik, data="tIkejaLines")
    tsb_q(m, "Minimum", t, "Profit", ik, data="tIkejaLines")
    dikw = ["Data", "Information", "Knowledge", "Wisdom"]
    for s, a in [("Kingsway student KU/2024/EEE/0001 scored 69", "Data"),
                 ("27% of Kingsway students are at risk", "Information"),
                 ("Students who attend fewer lectures are more often at risk", "Knowledge"),
                 ("Start an attendance-tracking programme in Engineering", "Wisdom"),
                 ("Mercyland had 12,626 admissions in 2023", "Information"),
                 ("Review the loss-making Abuja - Wuse store's discounts and costs", "Wisdom")]:
        m.pick(f"Which DIKW level is: '{s}'?", dikw, a, f"{a}: see the DIKW grid above.")


def x114(m, k):
    t = m.tables["tYears"]
    yrs = W.table("tYears")
    c = t.cell
    practical(m, "a mini analytics cycle on tYears: 'did sales grow from 2024 to 2025?'", [
        "QUESTION: did sales grow from 2024 to 2025?",
        f"DATA: tYears above. 2024 sales are in {c(2, 'Sales')}; 2025 sales are in {c(3, 'Sales')}.",
        f"WORKING: compare the two cells. {nm(yrs.Sales[3])} is bigger than {nm(yrs.Sales[2])}, so sales grew.",
        f"Select {t.rng('Sales')} and read Maximum on the status bar: {nm(yrs.Sales.max())}, the 2025 cell: the best year so far.",
        "EXPLAIN: 'Sales grew from 2024 to 2025 and 2025 was the best of the four years.'  DECIDE: e.g. 'keep the growth plan'."])
    m.worked([("2025 sales", f"(click {c(3, 'Sales')})", yrs.Sales[3], "naira", ""),
              ("2024 sales", f"(click {c(2, 'Sales')})", yrs.Sales[2], "naira", "Smaller, so sales grew"),
              ("Best year's sales", f"(status bar Maximum of {t.rng('Sales')})", yrs.Sales.max(), "naira", "2025")],
             label="Worked example: question › data › working › explanation")
    for i, col, fmt in [(3, "Profit", "naira"), (2, "Profit", "naira"), (3, "Orders", "int"), (0, "Orders", "int")]:
        read_q(m, t, i, col, yrs, fmt, data="tYears", label=f"year {int(yrs.Year[i])}")
    tsb_q(m, "Sum", t, "Orders", yrs, fmt="int", data="tYears")
    tsb_q(m, "Minimum", t, "Sales", yrs, data="tYears")
    m.yn("Did sales FALL from 2022 to 2023? (Compare the two Sales cells.)", "Yes" if yrs.Sales[1] < yrs.Sales[0] else "No",
         f"2023: {nm(yrs.Sales[1])}; 2022: {nm(yrs.Sales[0])}.", data="tYears")
    m.yn("Did profit grow every year from 2022 to 2025?", "Yes" if yrs.Profit.is_monotonic_increasing else "No",
         "Read the Profit column from top to bottom.", data="tYears")
    steps = ["Question", "Data", "Working", "Explanation", "Decision"]
    for s, a in [("'Did sales grow from 2024 to 2025?'", "Question"), ("Opening tYears", "Data"),
                 ("Comparing the 2024 and 2025 cells", "Working"), ("'Sales grew and 2025 was the best year'", "Explanation"),
                 ("'Open a 13th store in 2026'", "Decision")]:
        m.pick(f"Which step of the analytics cycle is {s}?", steps, a, f"{a}.")


def x115(m, k):
    st = W.table("tStores25")
    practical(m, "the total hides the problem; store-level data shows it", [
        *sbar_steps(f"sheet {DS}", srng("Profit"), "Sum"),
        f"Sum = {naira(st.Profit.sum())}: the chain made a profit overall.",
        f"Now read Minimum: {naira(st.Profit.min())}. A negative profit is a loss: at least one store lost money.",
        f"Look down {srng('Profit')}: five cells are negative. Those five stores are the problem the total hid."])
    m.worked([("Total profit of the chain", f"(status bar Sum of {DS}!{srng('Profit')})", st.Profit.sum(), "naira", "Looks healthy"),
              ("Smallest profit (biggest loss)", f"(status bar Minimum of {DS}!{srng('Profit')})", st.Profit.min(), "naira",
               "A problem hidden in the total")], label="Worked example: why analyse at store level")
    for stat, col, fmt in [("Maximum", "Profit", "naira"), ("Sum", "Sales", "naira"), ("Minimum", "Sales", "naira"),
                           ("Sum", "Target", "naira"), ("Maximum", "Orders", "int")]:
        sb_q(m, stat, DS, srng(col), st[col], col, fmt, data="tStores25")
    m.num(f"How many of the 12 Profit cells on {DS} are negative (loss-making stores)? Count them by eye.",
          int((st.Profit < 0).sum()), "Five cells show a minus sign.", data="tStores25")
    reasons = ["Measure performance", "Spot problems early", "Explain causes", "Forecast and plan", "Choose between options"]
    for s, a in [("Comparing each store's sales with its target", "Measure performance"),
                 ("Seeing in March that a store is losing money", "Spot problems early"),
                 ("Finding that big discounts caused the losses", "Explain causes"),
                 ("Estimating next year's sales to order stock", "Forecast and plan"),
                 ("Deciding which of two new locations to open", "Choose between options")]:
        m.pick(f"Which reason to analyse data is this? {s}", reasons, a, f"{a}.")


def x116(m, k):
    bud = pd.DataFrame({"Category": ["Food", "Transport", "Data & Airtime", "Rent", "Electricity", "Church & Gifts"],
                        "Jan": [85000, 40000, 15000, 120000, 18000, 10000],
                        "Feb": [92000, 45000, 15000, 120000, 21000, 8000],
                        "Mar": [88000, 52000, 18000, 120000, 25000, 12000]})
    t = m.table(bud, "tBudget11", "Personal Monthly Spending, January - March (example family budget)",
                fmts={"Jan": "naira", "Feb": "naira", "Mar": "naira"},
                label="Practice table: one family's spending by month, like a bank-app summary")
    practical(m, "everyday analytics: where should this family cut spending?", [
        f"Select the January cells {t.rng('Jan')} and read Sum on the status bar: total January spending.",
        "Read Maximum: the biggest category (Rent).",
        "Now read across each row from Jan to Mar: which category keeps growing? Transport: ₦40,000 › ₦45,000 › ₦52,000.",
        "DECISION: rent is fixed; transport is rising every month, so look there first."])
    m.worked([("Total spending in January", f"(status bar Sum of {t.rng('Jan')})", bud.Jan.sum(), "naira", ""),
              ("Biggest category in January", f"(status bar Maximum of {t.rng('Jan')})", bud.Jan.max(), "naira", "Rent")],
             label="Worked example: a family budget, read like a dataset")
    tsb_q(m, "Sum", t, "Feb", bud, data="tBudget11")
    tsb_q(m, "Sum", t, "Mar", bud, data="tBudget11")
    tsb_q(m, "Maximum", t, "Mar", bud, data="tBudget11")
    tsb_q(m, "Minimum", t, "Feb", bud, data="tBudget11")
    name_q(m, "Which category grew the most in naira from January to March? Type its name.", "Transport",
           "Transport rose by ₦12,000.", data="tBudget11")
    m.mc("Which decision does the data support best?", ["Cut rent next month", "Look for cheaper transport",
                                                        "Stop buying food", "Spend more on airtime"], "B",
         "Transport rose every month; rent is fixed.", data="tBudget11")
    m.yn("Is choosing a route because a map app shows less traffic an example of analytics?", "Yes", "A decision taken from data.")


def x117(m, k):
    org = pd.DataFrame({"Organisation": ["SuperMart Retail", "SuperMart Online", "Kingsway University",
                                         "Mercyland Specialist Hospital", "Atlantic Pearl Hotel"],
                        "Sector": ["Retail", "E-commerce", "Education", "Healthcare", "Hospitality"],
                        "Records": [9994, 11000, 5840, 12626, 38400]})
    t = m.table(org, "tOrgs11", "Bootcamp Organisations and Main Dataset Size", fmts={"Records": "int"},
                label="Practice table: the five organisations and the size of each main dataset")
    practical(m, "how big is each organisation's data?", [
        f"Select {t.rng('Records')} and read Sum: all records in the five main datasets.",
        f"Read Maximum: the biggest dataset ({org.Records.max():,} records). Read across its row: Atlantic Pearl Hotel.",
        "Read Count: 5 organisations."])
    m.worked([("All records together", f"(status bar Sum of {t.rng('Records')})", org.Records.sum(), "int", ""),
              ("Biggest dataset", f"(status bar Maximum of {t.rng('Records')})", org.Records.max(), "int", "Atlantic Pearl Hotel")],
             label="Worked example: size up the datasets")
    tsb_q(m, "Minimum", t, "Records", org, fmt="int", data="tOrgs11")
    tsb_q(m, "Count", t, "Organisation", org, fmt="int", data="tOrgs11")
    name_q(m, "Which organisation has the smallest dataset? Type its name.", "Kingsway University", "5,840 records.", data="tOrgs11")
    orgs = ["SuperMart Retail", "SuperMart Online", "Kingsway University", "Mercyland Hospital", "Atlantic Pearl Hotel"]
    for q, a in [("Which students are likely to fail?", "Kingsway University"), ("Which store missed its target?", "SuperMart Retail"),
                 ("Which payment method do online buyers prefer?", "SuperMart Online"), ("Which ward is busiest?", "Mercyland Hospital"),
                 ("Which booking channel cancels most?", "Atlantic Pearl Hotel")]:
        m.pick(f"Which organisation would ask: '{q}'", orgs, a, f"{a}.")


def x118(m, k):
    wk = pd.DataFrame({"Task": ["Agree the question", "Collect the data", "Clean the data", "Analyse", "Build charts",
                                "Present findings"], "Hours": [3, 5, 14, 8, 4, 4]})
    wk["Share_of_Week"] = wk.Hours / wk.Hours.sum()
    t = m.table(wk, "tWeek11", "An Analyst's Week (hours per task, example)", fmts={"Hours": "int", "Share_of_Week": "pct"},
                label="Practice table: how one analyst spent a 38-hour week")
    practical(m, "where does an analyst's time go?", [
        f"Select {t.rng('Hours')} and read Sum: {wk.Hours.sum()} hours in the week.",
        "Read Maximum: 14 hours. Read across: Clean the data.",
        f"The Share_of_Week column shows each task as a part of the week: cleaning is {pc(wk.Share_of_Week[2])}."])
    m.worked([("Hours in the week", f"(status bar Sum of {t.rng('Hours')})", wk.Hours.sum(), "int", ""),
              ("Share spent cleaning", f"(click {t.cell(2, 'Share_of_Week')})", wk.Share_of_Week[2], "pct", "Biggest task")],
             label="Worked example: the biggest part of the job")
    for i in (3, 1, 5):
        read_q(m, t, i, "Share_of_Week", wk, "pct", data="tWeek11", label=f"'{wk.Task[i]}'")
    tsb_q(m, "Minimum", t, "Hours", wk, fmt="int", data="tWeek11")
    order = ["1st", "2nd", "3rd", "4th", "5th", "6th"]
    for task, a in [("Clean the data", "3rd"), ("Agree the question", "1st"), ("Present findings", "6th"), ("Analyse", "4th")]:
        m.pick(f"In the analyst's order of work, which step is '{task}'?", order, a, f"{task} is {a}.")


def x119(m, k):
    st = W.table("tStores25")
    practical(m, "same data, three roles", [
        f"DATA ANALYST (what happened?): on {DS} select {srng('Sales')} and read Sum: FY2025 sales {naira(st.Sales.sum())}.",
        "BUSINESS ANALYST (how should the process work?): proposes a monthly target review for stores below 90%.",
        "DATA SCIENTIST (what will happen?): builds a model that predicts next year's sales for each store."])
    m.worked([("FY2025 sales (analyst)", f"(status bar Sum of {DS}!{srng('Sales')})", st.Sales.sum(), "naira", "Descriptive answer")],
             label="Worked example: the analyst's answer")
    sb_q(m, "Sum", DS, srng("Orders"), st.Orders, "Orders", "int", data="tStores25")
    sb_q(m, "Average", DS, srng("Sales"), st.Sales, "Sales", data="tStores25")
    roles = ["Data analyst", "Data scientist", "Business analyst"]
    for s, a in [("Builds a dashboard of last month's sales", "Data analyst"),
                 ("Builds a machine-learning model to predict churn", "Data scientist"),
                 ("Writes the requirements for a new ordering process", "Business analyst"),
                 ("Answers 'Which store missed its target?' in Excel", "Data analyst"),
                 ("Uses Python to forecast hospital admissions", "Data scientist"),
                 ("Maps how a customer complaint moves between teams", "Business analyst")]:
        m.pick(f"Which role does this? {s}", roles, a, f"{a}.")


def x1110(m, k):
    cat = W.table("tCat25")
    t = m.table(cat[["Category", "Sales", "Profit", "Margin"]], "tCat1110", "SuperMart Profit by Category FY2025",
                fmts={"Sales": "naira", "Profit": "naira", "Margin": "pct"},
                label="Practice table: break 'why is profit low?' into categories")
    practical(m, "break a big problem into parts", [
        "PROBLEM: profit feels low. Break it down: which category is weakest?",
        f"Select {t.rng('Margin')} and read Minimum: {pc(cat.Margin.min())}. Read across: Furniture.",
        "Read Maximum for comparison: Technology. Next step: dig into Furniture (discounts? costs?)."])
    m.worked([("Lowest category margin", f"(status bar Minimum of {t.rng('Margin')})", cat.Margin.min(), "pct", "Furniture"),
              ("Highest category margin", f"(status bar Maximum of {t.rng('Margin')})", cat.Margin.max(), "pct", "Technology")],
             label="Worked example: find the weakest part")
    tsb_q(m, "Maximum", t, "Sales", cat, data="tCat1110")
    tsb_q(m, "Minimum", t, "Profit", cat, data="tCat1110")
    tsb_q(m, "Sum", t, "Profit", cat, data="tCat1110")
    name_q(m, "Which category has the biggest SALES? Type its name.", cat.Category[cat.Sales.idxmax()], "Largest Sales value.",
           data="tCat1110")
    cyc = ["Define the problem", "Break it down", "Analyse", "Conclude", "Act and check"]
    for s, a in [("'Profit feels low this year'", "Define the problem"), ("Splitting profit by category", "Break it down"),
                 ("Comparing the three margins", "Analyse"), ("'Furniture discounts are too deep'", "Conclude"),
                 ("Cap discounts, then re-check margin next quarter", "Act and check")]:
        m.pick(f"Which step of problem-solving is {s}?", cyc, a, f"{a}.")


def x1111(m, k):
    st = W.table("tStores25")
    practical(m, "turn a vague request into a precise question, then answer it", [
        "VAGUE: 'How are the stores doing?'  PRECISE: 'Which stores sold below their FY2025 target?'",
        f"On {DS} compare Sales (column E) with Target (column H), row by row.",
        f"Lagos - Ikeja: {naira(st.Sales[0])} against {naira(st.Target[0])}: above target. "
        f"Attainment (column J, Sales ÷ Target) shows it directly: {pc(st.Attainment[0])}."])
    m.worked([("Lagos - Ikeja attainment", f"(click {DS}!J2)", st.Attainment[0], "pct", "Above 100% = beat target")],
             label="Worked example: the precise question, answered for one store")
    for i in (2, 6, 9):
        m.num(f"Same steps for {st.Store_Name[i]}: what attainment does {DS}!J{i + 2} show?", st.Attainment[i],
              f"Cell J{i + 2}.", fmt="pct", data="tStores25")
    m.num(f"How many stores have attainment of 100% or more? Count them in {DS}!J2:J13.", int((st.Attainment >= 1).sum()),
          "Count the values ≥ 100%.", data="tStores25")
    for q, a in [("'How is the business doing?'", "Vague"), ("'Which 3 stores had the lowest FY2025 margin?'", "Precise"),
                 ("'Is marketing working?'", "Vague"), ("'Did Abuja - Wuse beat its 2025 target?'", "Precise"),
                 ("'Tell me about the students'", "Vague"), ("'What share of Engineering students are at risk this semester?'", "Precise")]:
        m.pick(f"Vague or precise? {q}", ["Vague", "Precise"], a,
               "It names the measure, the group and the period." if a == "Precise" else "No measure, group or period.")


def x1112(m, k):
    st = W.table("tStores25")
    practical(m, "business problem › analytical question › measure › answer", [
        "BUSINESS PROBLEM: 'Some stores are not pulling their weight.'",
        "ANALYTICAL QUESTION: 'Which store has the lowest attainment (Sales ÷ Target) in FY2025?'",
        *sbar_steps(f"sheet {DS}", "J2:J13", "Minimum"),
        f"Minimum = {pc(st.Attainment.min())}. Read across that row: {st.Store_Name[st.Attainment.idxmin()]}."])
    m.worked([("Lowest attainment", f"(status bar Minimum of {DS}!J2:J13)", st.Attainment.min(), "pct",
               st.Store_Name[st.Attainment.idxmin()])], label="Worked example: answer with one measure")
    sb_q(m, "Maximum", DS, "J2:J13", st.Attainment, "Attainment", "pct", data="tStores25")
    sb_q(m, "Minimum", DS, "I2:I13", st.Margin, "Margin", "pct", data="tStores25")
    sb_q(m, "Maximum", DS, "I2:I13", st.Margin, "Margin", "pct", data="tStores25")
    name_q(m, "Which store has the HIGHEST attainment? Type its name (read across on Data_Stores25).",
           st.Store_Name[st.Attainment.idxmax()], "The row with the Maximum of column J.", data="tStores25")
    meas = ["Attainment (Sales ÷ Target)", "Margin (Profit ÷ Sales)", "Average order value (Sales ÷ Orders)"]
    for q, a in [("Are stores selling enough versus plan?", meas[0]), ("Are stores keeping enough of each sale as profit?", meas[1]),
                 ("Do customers spend more per visit in Lagos?", meas[2])]:
        m.pick(f"Which measure answers: '{q}'", meas, a, f"{a}.")


def x1113(m, k):
    dp = W.table("tDept23")
    practical(m, "domain knowledge changes how you read a number", [
        "A readmission rate of about 14% looks 'small' to someone without domain knowledge.",
        "A hospital manager knows readmissions within 30 days should be low: a department far above the others is a warning sign.",
        "General knowledge: % means 'out of 100'. Domain knowledge: what is normal for that number in that sector."])
    m.grid(["Department", "Readmission rate", "Read with domain knowledge"],
           [[r.Department, pc(r.Readmission_Rate), "Highest: investigate" if r.Readmission_Rate == dp.Readmission_Rate.max() else ""]
            for r in dp.itertuples()], spans=[4, 3, 5], label="Mercyland departments, 2023")
    kinds = ["General knowledge", "Domain knowledge"]
    for s, a in [("Knowing that 50% means half", "General knowledge"),
                 ("Knowing that hotel bookings made through online agents cancel more often", "Domain knowledge"),
                 ("Knowing how to read a date like 2025-03-18", "General knowledge"),
                 ("Knowing that a semester has continuous assessment and exams", "Domain knowledge"),
                 ("Knowing that HMOs pay part of hospital bills in Nigeria", "Domain knowledge"),
                 ("Knowing how to add two numbers", "General knowledge")]:
        m.pick(f"General or domain knowledge? {s}", kinds, a, f"{a}.")
    name_q(m, "Which Mercyland department has the highest readmission rate? (Read the grid above.)",
           dp.Department[dp.Readmission_Rate.idxmax()], "The highest percentage.", extra="Data: the grid in tutor block 1.1.13 above.")


def x1114(m, k):
    st = W.table("tStores25")
    top = st.sort_values("Profit", ascending=False).reset_index(drop=True)
    practical(m, "test an assumption with data", [
        "ASSUMPTION: 'Our Lagos stores are always our two most profitable.'",
        f"DATA: on {DS} select {srng('Profit')} and read Maximum: {naira(st.Profit.max())}. Which row is it?",
        "CHECK: sort by eye (or Data › Sort, Largest to Smallest, then Undo) to see the top three.",
        "DECIDE: keep, change or drop the assumption, and say which number made you decide."])
    m.worked([("Top profit of any store", f"(status bar Maximum of {DS}!{srng('Profit')})", st.Profit.max(), "naira", top.Store_Name[0]),
              ("Lagos - Lekki profit", f"(click {DS}!F3)", st.Profit[1], "naira", "Lagos - Lekki")],
             label="Worked example: check the assumption with two numbers")
    name_q(m, "Which store has the second-highest profit?", top.Store_Name[1], "Second largest in column F.", data="tStores25")
    name_q(m, "Which store has the third-highest profit?", top.Store_Name[2], "Third largest in column F.", data="tStores25")
    lag = set(st.Store_Name[st.Store_Name.str.startswith("Lagos")])
    m.yn("Are the two Lagos stores the top two for profit?", "Yes" if lag == set(top.Store_Name[:2]) else "No",
         "Compare with your two answers above.", data="tStores25")
    for s, a in [("'I feel Abuja - Wuse is doing fine'", "Assumption"), ("'Abuja - Wuse lost ₦8.8m in FY2025'", "Evidence"),
                 ("'Customers prefer cash'", "Assumption"), ("'Lagos - Ikeja reached 103.1% of target'", "Evidence"),
                 ("'Weekends are always busiest'", "Assumption")]:
        m.pick(f"Assumption or evidence? {s}", ["Assumption", "Evidence"], a,
               "Backed by a number from the data." if a == "Evidence" else "A belief with no data shown.")


# ====================================================================== 1.2
T4 = ["Descriptive", "Diagnostic", "Predictive", "Prescriptive"]


def _types_pick(m, items):
    for s, a in items:
        m.pick(f"Which type of analytics? {s}", T4, a, f"{a}: see the table of the four types.")


def x121(m, k):
    st = W.table("tStores25")
    practical(m, "descriptive analytics on the 12 stores", [
        "Descriptive = summarise what happened. Four numbers describe FY2025 sales:",
        *sbar_steps(f"sheet {DS}", srng("Sales"), "Sum, Average, Maximum and Minimum"),
        "None of them says WHY: that is diagnostic analytics (next block)."])
    m.worked([("Total sales FY2025", SB, st.Sales.sum(), "naira", "Sum"), ("Average per store", SB, st.Sales.mean(), "naira", "Average"),
              ("Biggest store", SB, st.Sales.max(), "naira", "Maximum"), ("Smallest store", SB, st.Sales.min(), "naira", "Minimum")],
             label=f"Worked example: four descriptive numbers for {DS}!{srng('Sales')}")
    for stat, col, fmt in [("Average", "Target", "naira"), ("Average", "Profit", "naira"), ("Maximum", "Target", "naira"),
                           ("Minimum", "Orders", "int"), ("Minimum", "Profit", "naira")]:
        sb_q(m, stat, DS, srng(col), st[col], col, fmt, data="tStores25")
    _types_pick(m, [(f"'Total sales in 2025 were {nm(st.Sales.sum())}'", "Descriptive"), ("'12 stores, 1,687 orders'", "Descriptive")])


def x122(m, k):
    db = W.table("tDiscBand")
    t = m.table(db, "tDisc122", "SuperMart FY2025 Profit by Discount Band",
                fmts={"Lines": "int", "Sales": "naira", "Profit": "naira", "Margin": "pct"},
                label="Practice table: profit by discount band")
    i = int(db.Profit.idxmin())
    practical(m, "diagnose why profit is low", [
        "Diagnostic = find the cause. Split profit by discount band.",
        f"Select {t.rng('Profit')} and read Minimum: {naira(db.Profit[i])}. Read across: '{db.Discount_Band[i]}'.",
        f"Its margin ({t.cell(i, 'Margin')}) is {pc(db.Margin[i])}: the shop loses money on deep discounts. That is a cause."])
    m.worked([("Worst band profit", f"(status bar Minimum of {t.rng('Profit')})", db.Profit[i], "naira", db.Discount_Band[i]),
              ("Margin of the worst band", f"(click {t.cell(i, 'Margin')})", db.Margin[i], "pct", "")],
             label="Worked example: the cause sits in one band")
    for j in [x for x in range(len(db)) if x != i]:
        read_q(m, t, j, "Margin", db, "pct", data="tDisc122", label=f"the '{db.Discount_Band[j]}' band")
    tsb_q(m, "Sum", t, "Lines", db, fmt="int", data="tDisc122")
    tsb_q(m, "Sum", t, "Profit", db, data="tDisc122")
    _types_pick(m, [("'Profit fell because of discounts above 20%'", "Diagnostic"),
                    ("'Readmissions rose because of early discharges'", "Diagnostic")])


def x123(m, k):
    yrs = W.table("tYears")
    proj = pd.DataFrame({"Scenario": ["Low (half of 2025 growth)", "Base (2025 growth repeats)", "High (growth + 5 points)"],
                         "Growth_Assumed": [yrs.Growth[3] / 2, yrs.Growth[3], yrs.Growth[3] + 0.05]})
    proj["Sales_2026"] = yrs.Sales[3] * (1 + proj.Growth_Assumed)
    t = m.table(proj, "tForecast123", "SuperMart 2026 Sales Scenarios (simple projection from FY2025)",
                fmts={"Growth_Assumed": "pct", "Sales_2026": "naira"}, label="Practice table: three simple predictions for 2026")
    practical(m, "a simple prediction and its range", [
        f"Predictive = estimate what might happen. Start from FY2025 sales ({naira(yrs.Sales[3])}) and assume a growth rate.",
        f"BASE: if 2025's growth ({pc(yrs.Growth[3])}) repeats, 2026 sales are {naira(proj.Sales_2026[1])} (cell {t.cell(1, 'Sales_2026')}).",
        "LOW and HIGH show the range: a prediction is a guess with a reason, so always show a range and say what you assumed."])
    m.worked([("Base 2026 sales", f"(click {t.cell(1, 'Sales_2026')})", proj.Sales_2026[1], "naira", "An estimate, not a fact")],
             label="Worked example: a base case and a range")
    read_q(m, t, 0, "Sales_2026", proj, data="tForecast123", label="the Low scenario")
    read_q(m, t, 2, "Sales_2026", proj, data="tForecast123", label="the High scenario")
    read_q(m, t, 2, "Growth_Assumed", proj, "pct", data="tForecast123", label="the High scenario")
    m.tf("A prediction is certain to happen.", False, "It is an estimate; that is why we show a range.")
    _types_pick(m, [("'Next year sales should reach about ₦880m'", "Predictive"), ("'This student is likely to fail'", "Predictive")])


def x124(m, k):
    opt = pd.DataFrame({"Option": ["A: cap discounts at 20%", "B: cap discounts at 30%", "C: no change"],
                        "Profit_Gain": [31200000, 18400000, 0], "Customers_Lost_Pct": [0.04, 0.02, 0.0]})
    t = m.table(opt, "tOptions124", "Discount Cap Options and Expected Results (illustrative)",
                fmts={"Profit_Gain": "naira", "Customers_Lost_Pct": "pct"}, label="Practice table: three options to choose from")
    practical(m, "prescriptive: compare options and recommend one", [
        "Prescriptive = recommend what to do: list the options, compare the expected result of each, choose.",
        f"Select {t.rng('Profit_Gain')} and read Maximum: {naira(opt.Profit_Gain.max())}, option A.",
        "Check the cost: option A also loses the most customers (4%). Recommend A only if 4% is acceptable; say so."])
    m.worked([("Best expected gain", f"(status bar Maximum of {t.rng('Profit_Gain')})", opt.Profit_Gain.max(), "naira", "Option A")],
             label="Worked example: pick the option with the biggest gain, then check its cost")
    read_q(m, t, 1, "Profit_Gain", opt, data="tOptions124", label="option B")
    read_q(m, t, 0, "Customers_Lost_Pct", opt, "pct", data="tOptions124", label="option A")
    tsb_q(m, "Sum", t, "Profit_Gain", opt, data="tOptions124")
    name_q(m, "Which option would you recommend if losing 4% of customers is acceptable? Type A, B or C.", "A",
           "The biggest expected gain.", data="tOptions124")
    _types_pick(m, [("'Cap Furniture discounts at 20%'", "Prescriptive"), ("'Add two nurses to the night shift'", "Prescriptive")])


def x125(m, k):
    _types_pick(m, [("'How many orders did we get last month?'", "Descriptive"), ("'Why did online orders drop in March?'", "Diagnostic"),
                    ("'How many patients will we admit in December?'", "Predictive"), ("'Which courier should we drop?'", "Prescriptive"),
                    ("'What was the average final score?'", "Descriptive"), ("'Why do OTA bookings cancel more?'", "Diagnostic"),
                    ("'Which customers are likely to stop buying?'", "Predictive"), ("'Should we open on Sundays?'", "Prescriptive"),
                    ("A dashboard of last quarter's sales by store", "Descriptive"),
                    ("Comparing cancellation rates by channel to find the cause", "Diagnostic")])
    order = ["1st", "2nd", "3rd", "4th"]
    for tname, a in zip(T4, order):
        m.pick(f"In the usual order of difficulty and value, where does {tname} come?", order, a, f"{tname} is {a}.")


def x126(m, k):
    fa = W.table("tFaculty")
    t = m.table(fa, "tFac126", "Kingsway University Faculty Summary, 2024/2025 Semester 1",
                fmts={"Students": "int", "Avg_Score": "dec1", "At_Risk": "int", "At_Risk_Rate": "pct"},
                label="Practice table: one university table, four types of question")
    practical(m, "descriptive and diagnostic questions on the university table", [
        f"DESCRIPTIVE: how many students? Select {t.rng('Students')} and read Sum.",
        f"DIAGNOSTIC (first step): which faculty has the highest at-risk rate? Select {t.rng('At_Risk_Rate')}, read Maximum, read across.",
        "PREDICTIVE (idea): which students will be at risk next semester? PRESCRIPTIVE (idea): where should tutors go?"])
    m.worked([("Students in all faculties", f"(status bar Sum of {t.rng('Students')})", fa.Students.sum(), "int", "Descriptive"),
              ("Highest at-risk rate", f"(status bar Maximum of {t.rng('At_Risk_Rate')})", fa.At_Risk_Rate.max(), "pct",
               fa.Faculty[fa.At_Risk_Rate.idxmax()])], label="Worked example: two types on one table")
    tsb_q(m, "Sum", t, "At_Risk", fa, fmt="int", data="tFac126")
    tsb_q(m, "Minimum", t, "At_Risk_Rate", fa, fmt="pct", data="tFac126")
    tsb_q(m, "Minimum", t, "Avg_Score", fa, fmt="dec1", data="tFac126")
    name_q(m, "Which faculty has the highest at-risk RATE? Type its name.", fa.Faculty[fa.At_Risk_Rate.idxmax()],
           "The row with the Maximum.", data="tFac126")
    _types_pick(m, [("'Put extra tutors in the faculty with the highest at-risk rate'", "Prescriptive"),
                    (f"'{fa.Faculty[0]} has {fa.At_Risk[0]} at-risk students'", "Descriptive")])


# ====================================================================== 1.3
STAGES = ["Define the problem", "Collect data", "Clean and prepare", "Transform and organise", "Analyse", "Interpret",
          "Visualise", "Communicate"]


def x131(m, k):
    st = W.table("tStores25")
    practical(m, "write a SMART objective, then check it with the data", [
        "OBJECTIVE: 'List the stores below 100% of their FY2025 sales target, by Friday.' (S, M, A, R and T all present.)",
        f"Measurable: Attainment (Sales ÷ Target) is already column J of {DS}.",
        f"Ibadan - Ring Road ({DS}!J4) shows {pc(st.Attainment[2])}: below 100%, so Ibadan goes on the list."])
    m.worked([("Ibadan attainment", f"(click {DS}!J4)", st.Attainment[2], "pct", "Below 100%")],
             label="Worked example: measure the objective for one store")
    for i in (5, 8, 10):
        m.num(f"Same steps for {st.Store_Name[i]}: what attainment does {DS}!J{i + 2} show?", st.Attainment[i], f"Cell J{i + 2}.",
              fmt="pct", data="tStores25")
    m.num("How many stores are BELOW 100% and so go on the list?", int((st.Attainment < 1).sum()), "Count values under 100%.",
          data="tStores25")
    smart = ["Specific", "Measurable", "Achievable", "Relevant", "Time-bound"]
    for s, a in [("'by Friday'", "Time-bound"), ("'below 100% of target'", "Measurable"), ("'the 12 SuperMart stores'", "Specific"),
                 ("'using data we already have'", "Achievable"), ("'so managers can act before Q1'", "Relevant")]:
        m.pick(f"Which SMART letter does {s} cover?", smart, a, f"{a}.")


def x132(m, k):
    src = pd.DataFrame({"Source": ["Till / POS system", "Online shop database", "Student portal", "Hospital records system",
                                   "Customer survey", "Government statistics (NBS)"],
                        "Type": ["Internal", "Internal", "Internal", "Internal", "Primary", "External"],
                        "Rows": [9994, 11000, 5840, 12626, 420, 37]})
    t = m.table(src, "tSources132", "Example Data Sources and Their Size", fmts={"Rows": "int"},
                label="Practice table: where data comes from")
    practical(m, "list your sources and size them up", [
        f"Select {t.rng('Rows')} and read Sum: rows available from all sources.",
        "Read Maximum: the biggest source. Read Count: how many sources.",
        "Mark each source internal (inside the organisation), primary (you collect it) or external (from outside)."])
    m.worked([("Rows from all sources", f"(status bar Sum of {t.rng('Rows')})", src.Rows.sum(), "int", ""),
              ("Biggest source", f"(status bar Maximum of {t.rng('Rows')})", src.Rows.max(), "int", "Hospital records")],
             label="Worked example: size up your sources")
    tsb_q(m, "Minimum", t, "Rows", src, fmt="int", data="tSources132")
    tsb_q(m, "Count", t, "Source", src, fmt="int", data="tSources132")
    name_q(m, "Which source is EXTERNAL? Type it as shown.", "Government statistics (NBS)", "Read the Type column.", data="tSources132")
    for s, a in [("A survey you send to customers", "Primary"), ("The online shop's own order database", "Internal"),
                 ("Inflation figures from the NBS website", "External"), ("Student scores from the portal", "Internal")]:
        m.pick(f"Internal, primary or external? {s}", ["Internal", "Primary", "External"], a, f"{a}.")


def x133(m, k):
    ent = pd.DataFrame({"Item": ["Rice 50kg", "Vegetable oil 5L", "Sugar 1kg", "Tomato paste", "Bread"],
                        "Qty": [2, 3, 10, 24, 6], "Unit_Price": [78000, 14500, 1800, 450, 1200]})
    t = m.table(ent, "tEntry133", "Shop Purchase List (typed by hand)", fmts={"Qty": "int", "Unit_Price": "naira"},
                label="Practice table: five lines typed from a paper receipt")
    practical(m, "manual entry: type it, then check it", [
        "Five lines were typed from a paper receipt. Typing is fine for small data; for big data, import the file.",
        f"Check the typing: select {t.rng('Qty')} and read Sum. The receipt says 45 items. Same? Then the Qty column is right.",
        "If the Sum is different, one cell was mistyped: compare line by line with the receipt."])
    m.worked([("Items typed", f"(status bar Sum of {t.rng('Qty')})", ent.Qty.sum(), "int", "Matches the receipt's 45")],
             label="Worked example: check typed data with a total")
    tsb_q(m, "Count", t, "Item", ent, fmt="int", data="tEntry133")
    tsb_q(m, "Maximum", t, "Unit_Price", ent, data="tEntry133")
    tsb_q(m, "Sum", t, "Unit_Price", ent, data="tEntry133")
    for s, a in [("5 lines from a paper receipt", "Type by hand"), ("9,994 sales lines in a CSV file", "Import the file"),
                 ("A 12,626-row hospital export", "Import the file"), ("Three survey answers", "Type by hand")]:
        m.pick(f"Type it by hand or import it? {s}", ["Type by hand", "Import the file"], a, f"{a}.")


def x134(m, k):
    for s, a in [("A single CSV file of sales", "File"), ("Twelve monthly CSV files in one folder", "Folder"),
                 ("The SuperMart Online SQLite database", "Database"), ("An Excel workbook from a colleague", "File"),
                 ("The hospital's SQL server", "Database"), ("A new file added every month to the same place", "Folder")]:
        m.pick(f"File, folder or database connection? {s}", ["File", "Folder", "Database"], a, f"{a}.")
    m.tf("Connecting to a folder lets Excel pick up new monthly files when you refresh.", True, "That is why folders are used.")
    m.mc("Where in Excel do you start a connection?", ["Home › Paste", "Data › Get Data", "View › Zoom", "Insert › Shapes"], "B",
         "Data › Get Data.")


def x135(m, k):
    d = W.table("tDirtySales")
    n_all = int(d.Sales.notna().sum())
    n_num = int(pd.to_numeric(d.Sales, errors="coerce").notna().sum()) if d.Sales.dtype != object else \
        int(sum(isinstance(v, (int, float)) and not pd.isna(v) for v in d.Sales))
    practical(m, "a first data-quality check with the status bar", [
        "The status bar shows two counts: Count (every filled cell) and Numerical Count (real numbers only). "
        "Right-click the status bar and tick Numerical Count.",
        "On sheet Data_DirtySales click the Name Box (left of the Formula Bar), type G2:G3388 and press Enter: the whole Sales "
        "column is selected. (Ctrl+Shift+Down Arrow would stop at the first blank row, row 212: this data is untidy.)",
        f"Count shows {n_all:,} filled cells; Numerical Count shows {n_num:,}. The gap ({n_all - n_num}) are numbers stored as "
        "text: they must be cleaned before they can be added up."])
    m.worked([("Filled Sales cells", "(status bar Count of Data_DirtySales!G2:G3388)", n_all, "int", ""),
              ("Real numbers in Sales", "(status bar Numerical Count)", n_num, "int", "The rest are text")],
             label="Worked example: Count versus Numerical Count finds text-numbers")
    p_all = int(d.Profit.notna().sum())
    p_num = int(sum(isinstance(v, (int, float)) and not pd.isna(v) for v in d.Profit))
    m.num("Same steps on Profit: type I2:I3388 in the Name Box, press Enter. What Count does the status bar show?", p_all, "Filled cells.",
          data="tDirtySales")
    m.num("Keep Profit selected: what Numerical Count does it show?", p_num, "Numbers only.", data="tDirtySales")
    m.num("How many Sales cells are numbers stored as text? (Count minus Numerical Count for column G.)", n_all - n_num,
          f"{n_all} − {n_num}.", data="tDirtySales")
    for s in ["A store name typed three ways", "Removing duplicate rows", "Fixing ₦1,399,930 stored as text"]:
        m.pick(f"Which stage is this? {s}", STAGES, "Clean and prepare", "Clean and prepare.")


def x136(m, k):
    st = W.table("tStores25")
    srt = st.sort_values("Attainment", ascending=False).reset_index(drop=True)
    practical(m, "transform: a derived column, then sort", [
        f"On {DS}, column J (Attainment) was ADDED from two other columns (Sales ÷ Target). A derived column is a transformation.",
        "Sorting is another: click the arrow on the Attainment header › Sort Largest to Smallest.",
        f"The top row is now {srt.Store_Name[0]}. Put the order back: Store_ID arrow › Sort A to Z."])
    m.worked([("Top store after sorting by attainment", f"(read {DS}!B2 after sorting)", srt.Store_Name[0], "text", ""),
              ("Its attainment", f"(read {DS}!J2 after sorting)", srt.Attainment[0], "pct", "")],
             label="Worked example: sort, read, sort back")
    name_q(m, "Sort Attainment Largest to Smallest. Which store is SECOND?", srt.Store_Name[1], "Row 3 after sorting.",
           data="tStores25")
    name_q(m, "Which store is LAST after that sort?", srt.Store_Name[11], "Row 13 after sorting.", data="tStores25")
    srt2 = st.sort_values("Margin", ascending=False).reset_index(drop=True)
    name_q(m, "Now sort Margin Largest to Smallest. Which store is first?", srt2.Store_Name[0], "Highest margin.", data="tStores25")
    m.pick("Which stage is 'adding a Margin column'?", STAGES, "Transform and organise", "A derived column.")
    m.pick("Which stage is 'sorting stores by attainment'?", STAGES, "Transform and organise", "Re-ordering the data.")


def x137(m, k):
    st = W.table("tStores25")
    practical(m, "five analysis techniques on one table", [
        f"SUMMARISE: Average of Sales ({naira(st.Sales.mean())}). COMPARE: Sales against Target. RANK: sort by Sales.",
        "TREND: tYears by year. SEGMENT: by Zone (filter the Zone column to South-West and read Sum).",
        f"Try SEGMENT now: on {DS} filter Zone = South-West, select the visible Sales cells and read Sum."])
    sw = st[st.Zone == "South-West"]
    m.worked([("South-West sales (segment)", "(filter Zone, then status bar Sum)", sw.Sales.sum(), "naira", f"{len(sw)} stores")],
             label="Worked example: segment by zone with a filter")
    for z in sorted(set(st.Zone) - {"South-West"})[:3]:
        m.num(f"Same steps: filter Zone = {z}. What Sum of Sales does the status bar show?", st[st.Zone == z].Sales.sum(),
              "Filter, select the visible Sales cells, read Sum.", data="tStores25")
    tech = ["Summarise", "Compare", "Rank", "Trend", "Segment"]
    for s, a in [("Average sales per store", "Summarise"), ("Sales against target", "Compare"), ("Top 5 stores by profit", "Rank"),
                 ("Sales by year, 2022-2025", "Trend"), ("Sales by zone", "Segment")]:
        m.pick(f"Which technique? {s}", tech, a, f"{a}.")


def x138(m, k):
    hs = W.table("tHotelSeg")
    t = m.table(hs, "tHotel138", "Atlantic Pearl Hotel Bookings by Channel, 2023-2024",
                fmts={"Bookings": "int", "Cancelled": "int", "Cancel_Rate": "pct"}, label="Practice table: the same channels as a table")
    i = int(hs.Cancel_Rate.idxmax())
    practical(m, "interpret: say a rate in plain words", [
        f"{hs.Sales_Channel[i]} cancel rate ({t.cell(i, 'Cancel_Rate')}) is {pc(hs.Cancel_Rate[i])}.",
        f"Say it in words: 'About {round(hs.Cancel_Rate[i] * 10)} in 10 {hs.Sales_Channel[i]} bookings are cancelled.'",
        f"Compare before judging: select {t.rng('Cancel_Rate')} and read Minimum and Maximum."])
    m.worked([(f"{hs.Sales_Channel[i]} cancel rate", f"(click {t.cell(i, 'Cancel_Rate')})", hs.Cancel_Rate[i], "pct", "Highest"),
              ("Lowest cancel rate", f"(status bar Minimum of {t.rng('Cancel_Rate')})", hs.Cancel_Rate.min(), "pct",
               hs.Sales_Channel[hs.Cancel_Rate.idxmin()])], label="Worked example: a rate and its comparison")
    for j in [x for x in range(len(hs)) if x != i][:3]:
        read_q(m, t, j, "Cancel_Rate", hs, "pct", data="tHotel138", label=hs.Sales_Channel[j])
    tsb_q(m, "Sum", t, "Bookings", hs, fmt="int", data="tHotel138")
    name_q(m, "Which channel has the LOWEST cancel rate? Type its name.", hs.Sales_Channel[hs.Cancel_Rate.idxmin()],
           "Smallest Cancel_Rate.", data="tHotel138")


def x139(m, k):
    ch = ["Line chart", "Bar or column chart", "Pie chart (few slices)", "Table"]
    for s, a in [("Sales by year (a trend)", "Line chart"), ("Sales of 12 stores (comparison)", "Bar or column chart"),
                 ("Share of 3 categories in total sales", "Pie chart (few slices)"), ("Exact values for each store", "Table"),
                 ("Sales by month for 2025", "Line chart"), ("Cancel rate of 5 channels (comparison)", "Bar or column chart")]:
        m.pick(f"Best way to show it? {s}", ch, a, f"{a}.")
    m.tf("A chart title should state the finding, e.g. 'Lagos - Ikeja sold the most in FY2025'.", True, "Titles that state the finding help.")
    m.tf("A pie chart is good for 12 stores.", False, "Too many slices: use a bar chart.")


def x1310(m, k):
    parts = ["Finding", "Evidence", "Impact", "Recommendation"]
    for s, a in [("'Five stores lost money in FY2025'", "Finding"), ("'Abuja - Wuse lost ₦8.8m'", "Evidence"),
                 ("'The losses cut chain profit by ₦22.4m'", "Impact"), ("'Review the five stores' discounts this quarter'", "Recommendation"),
                 ("'OTA bookings cancel most often'", "Finding"), ("'Ask for a deposit on OTA bookings'", "Recommendation")]:
        m.pick(f"Which part of a finding is {s}?", parts, a, f"{a}.")
    m.mc("Who should a recommendation be written for?", ["The data", "The decision maker who will act on it", "The computer",
                                                         "Nobody"], "B", "Write for the person who decides.")


def x1311(m, k):
    d = W.table("tDirtySales")
    blank = int(d.isna().all(axis=1).sum())
    vc = d.Store_Name.dropna()
    low, cap = int((vc == "lagos - ikeja").sum()), int((vc == "LAGOS - IKEJA").sum())
    practical(m, "count quality problems before fixing them", [
        "Rule: count each problem first, so you can prove the fix worked.",
        "On Data_DirtySales press Ctrl+F, type lagos - ikeja, click Options, tick Match case and Match entire cell contents, "
        f"click Find All: the box says {low} cells found.",
        f"Repeat with LAGOS - IKEJA: {cap} cells. Write every count in a quality log: problem, count, fix, count after."])
    m.grid(["Problem", "Count found", "Fix"],
           [["Completely blank rows", blank, "Delete the rows (Module 1.6)"], ["'lagos - ikeja' (lower case)", low, "PROPER (Week 2)"],
            ["'LAGOS - IKEJA' (capitals)", cap, "PROPER (Week 2)"]], spans=[5, 3, 4], label="A small quality log for tDirtySales")
    for name in ["Lagos - Ikeja", "abuja - wuse", "ABUJA - WUSE"]:
        m.num(f"Same steps: Find All with Match case and Match entire cell contents for '{name}'. How many cells are found?",
              int((vc == name).sum()), "Find All shows the count at the bottom of the box.", data="tDirtySales")
    dims = ["Accurate", "Complete", "Consistent", "Timely", "Valid"]
    for s, a in [("A store name spelled three ways", "Consistent"), ("Empty Discount cells", "Complete"),
                 ("Sales of ₦-50 for a product", "Valid"), ("Last year's data used for this week's report", "Timely"),
                 ("A typo: ₦1,000 typed as ₦10,000", "Accurate")]:
        m.pick(f"Which quality dimension is broken? {s}", dims, a, f"{a}.")


def x1312(m, k):
    st = W.table("tStores25")
    right = st.Profit.sum() / st.Sales.sum()
    practical(m, "the 'average of percentages' mistake", [
        f"On {DS} select I2:I13 (Margin) and read Average: {pc(st.Margin.mean())}. This is the WRONG chain margin.",
        f"The right chain margin is total profit ÷ total sales: {nm(st.Profit.sum())} ÷ {nm(st.Sales.sum())} = {pc(right)}.",
        "They differ because a small store counts as much as a big one in the plain average. Never average percentages across groups."])
    m.worked([("Average of the 12 margins (WRONG)", f"(status bar Average of {DS}!I2:I13)", st.Margin.mean(), "pct", "Small stores weigh too much"),
              ("Chain margin (RIGHT)", "(total profit ÷ total sales)", right, "pct", "Formulas for this come in 1.8")],
             label="Worked example: never average percentages across groups")
    sb_q(m, "Average", DS, "J2:J13", st.Attainment, "Attainment (the WRONG way to get chain attainment)", "pct", data="tStores25")
    m.num(f"The RIGHT chain attainment is total sales ÷ total target. With Sum of Sales = {nm(st.Sales.sum())} and Sum of "
          f"Target = {nm(st.Target.sum())}, what is it? (A calculator is fine; give a %.)", st.Sales.sum() / st.Target.sum(),
          "Total sales ÷ total target.", fmt="pct", data="tStores25")
    mist = ["Averaging percentages", "Wrong time period", "Not checking for duplicates", "Confusing correlation with cause"]
    for s, a in [("Adding up the 12 stores' margins and dividing by 12", "Averaging percentages"),
                 ("Comparing 2025 sales with a 2024 target", "Wrong time period"),
                 ("Counting 3,387 rows as sales when 60 are repeats", "Not checking for duplicates"),
                 ("'Ice cream sales cause drowning'", "Confusing correlation with cause")]:
        m.pick(f"Which mistake is this? {s}", mist, a, f"{a}.")


# ====================================================================== 1.4
IND = ["Retail", "Education", "Healthcare", "Banking", "Government", "Marketing", "HR", "Logistics", "Mining"]


def _industry(m, s, a):
    m.pick(f"Which industry uses this measure? {s}", IND, a, f"{a}.")


def x141(m, k):
    pm = W.table("tPayMix")
    t = m.tables["tPayMix"]
    top = int(pm.Revenue.idxmax())
    practical(m, "retail: which payment method brings the most money?", [
        f"Select {t.rng('Revenue')} and read Sum: total online revenue {naira(pm.Revenue.sum())}.",
        f"Read Maximum: {naira(pm.Revenue[top])}. Read across: {pm.Payment_Method[top]}.",
        f"Its Share ({t.cell(top, 'Share')}) is {pc(pm.Share[top])}: the part of all orders it handles."])
    m.worked([("Total revenue", f"(status bar Sum of {t.rng('Revenue')})", pm.Revenue.sum(), "naira", ""),
              ("Top method revenue", f"(status bar Maximum of {t.rng('Revenue')})", pm.Revenue[top], "naira", pm.Payment_Method[top])],
             label="Worked example: totals and the top method")
    tsb_q(m, "Sum", t, "Orders", pm, fmt="int", data="tPayMix")
    tsb_q(m, "Minimum", t, "Orders", pm, fmt="int", data="tPayMix")
    for i in (1, 2):
        read_q(m, t, i, "Share", pm, "pct", data="tPayMix", label=pm.Payment_Method[i])
    _industry(m, "Basket size and average order value", "Retail")


def x142(m, k):
    fa = W.table("tFaculty")
    t = m.tables["tFaculty"]
    practical(m, "education: compare faculties", [
        f"Select {t.rng('Students')} and read Sum: students in the university ({fa.Students.sum():,}).",
        f"Select {t.rng('At_Risk_Rate')}: read Maximum and Minimum. The gap between them is the spread between faculties.",
        "Read across to name the faculties: that is where a tutoring programme should start."])
    m.worked([("Students", f"(status bar Sum of {t.rng('Students')})", fa.Students.sum(), "int", ""),
              ("Highest at-risk rate", f"(status bar Maximum of {t.rng('At_Risk_Rate')})", fa.At_Risk_Rate.max(), "pct",
               fa.Faculty[fa.At_Risk_Rate.idxmax()])], label="Worked example: size and spread")
    for i in (1, 2, 3):
        read_q(m, t, i, "At_Risk_Rate", fa, "pct", data="tFaculty", label=fa.Faculty[i])
    tsb_q(m, "Average", t, "Avg_Score", fa, fmt="dec1", data="tFaculty")
    _industry(m, "Pass rate and attendance", "Education")


def x143(m, k):
    dp = W.table("tDept23")
    t = m.tables["tDept23"]
    practical(m, "healthcare: busiest department and longest stays", [
        f"Select {t.rng('Admissions')} and read Sum: all 2023 admissions.",
        "Read Maximum and read across: the busiest department.",
        f"Select {t.rng('Avg_LOS')} and read Maximum: the longest average stay in days."])
    m.worked([("All admissions 2023", SB, dp.Admissions.sum(), "int", ""),
              ("Busiest department", SB, dp.Admissions.max(), "int", dp.Department[dp.Admissions.idxmax()]),
              ("Longest average stay", SB, dp.Avg_LOS.max(), "dec1", dp.Department[dp.Avg_LOS.idxmax()])],
             label="Worked example: totals and maximums")
    tsb_q(m, "Minimum", t, "Admissions", dp, fmt="int", data="tDept23")
    tsb_q(m, "Minimum", t, "Avg_LOS", dp, fmt="dec1", data="tDept23")
    tsb_q(m, "Maximum", t, "Readmission_Rate", dp, fmt="pct", data="tDept23")
    name_q(m, "Which department has the shortest average stay?", dp.Department[dp.Avg_LOS.idxmin()], "Smallest Avg_LOS.",
           data="tDept23")
    _industry(m, "Length of stay and readmissions", "Healthcare")


def _rated(m, df, name, title, fmts, label, steps, worked, reads, ask):
    t = m.table(df, name, title, fmts=fmts, label=label)
    practical(m, steps[0], steps[1](t))
    m.worked(worked(t), label="Worked example")
    for i, col, fmt, lab in reads:
        read_q(m, t, i, col, df, fmt, data=name, label=lab)
    ask(t)
    return t


def x144(m, k):
    loan = pd.DataFrame({"Loan_Type": ["Salary advance", "SME loan", "Mortgage", "Car loan"],
                         "Loans": [1200, 340, 85, 210], "Defaulted": [96, 51, 3, 17]})
    loan["Default_Rate"] = loan.Defaulted / loan.Loans
    t = m.table(loan, "tLoans144", "Example Bank Loan Book (illustrative)",
                fmts={"Loans": "int", "Defaulted": "int", "Default_Rate": "pct"}, label="Practice table: a small loan book")
    practical(m, "banking: which loans go bad most often?", [
        f"Select {t.rng('Default_Rate')} and read Maximum. Read across: the riskiest loan type.",
        f"Select {t.rng('Loans')} and read Sum: loans in the book.",
        "Note: the most loans (salary advances) is not the riskiest RATE. Always compare rates, not just counts."])
    m.worked([("Highest default rate", f"(status bar Maximum of {t.rng('Default_Rate')})", loan.Default_Rate.max(), "pct", "SME loan"),
              ("Loans in the book", f"(status bar Sum of {t.rng('Loans')})", loan.Loans.sum(), "int", "")],
             label="Worked example: a risk rate")
    for i in (0, 2, 3):
        read_q(m, t, i, "Default_Rate", loan, "pct", data="tLoans144", label=loan.Loan_Type[i])
    tsb_q(m, "Sum", t, "Defaulted", loan, fmt="int", data="tLoans144")
    name_q(m, "Which loan type has the LOWEST default rate?", "Mortgage", "3 of 85.", data="tLoans144")
    _industry(m, "Loan default rate and fraud alerts", "Banking")


def x145(m, k):
    pop = pd.DataFrame({"State": ["Lagos", "Kano", "Rivers", "Oyo", "FCT"],
                        "Schools": [1650, 2100, 980, 1400, 620], "Pupils": [1980000, 2730000, 1078000, 1610000, 868000]})
    pop["Pupils_per_School"] = pop.Pupils / pop.Schools
    t = m.table(pop, "tSchools145", "Example Public Primary Schools by State (illustrative)",
                fmts={"Schools": "int", "Pupils": "int", "Pupils_per_School": "int"}, label="Practice table: planning public services")
    practical(m, "government: where are schools most crowded?", [
        f"Select {t.rng('Pupils_per_School')} and read Maximum. Read across: the most crowded state.",
        "A higher number means more crowded schools: a reason to build there first, even if another state has more pupils."])
    m.worked([("Most pupils per school", f"(status bar Maximum of {t.rng('Pupils_per_School')})", pop.Pupils_per_School.max(), "int", "FCT")],
             label="Worked example: a load measure")
    for i in (0, 1, 2):
        read_q(m, t, i, "Pupils_per_School", pop, "int", data="tSchools145", label=pop.State[i])
    tsb_q(m, "Sum", t, "Schools", pop, fmt="int", data="tSchools145")
    name_q(m, "Which state has the MOST pupils in total (not per school)?", "Kano", "Largest Pupils value.", data="tSchools145")
    _industry(m, "Pupils per school and budget per citizen", "Government")


def x146(m, k):
    hs = W.table("tHotelSeg")
    t = m.tables["tHotelSeg"]
    practical(m, "marketing: which channel brings the most bookings?", [
        f"Select {t.rng('Bookings')} and read Sum (all bookings) and Maximum (the biggest channel).",
        "Then check its Cancel_Rate: a channel that brings many bookings but cancels a lot may not be the best one."])
    m.worked([("All bookings", SB, hs.Bookings.sum(), "int", ""),
              ("Biggest channel", SB, hs.Bookings.max(), "int", hs.Sales_Channel[hs.Bookings.idxmax()])],
             label="Worked example: channel size")
    for i in (0, 1, 2):
        read_q(m, t, i, "Bookings", hs, "int", data="tHotelSeg", label=hs.Sales_Channel[i])
    tsb_q(m, "Sum", t, "Cancelled", hs, fmt="int", data="tHotelSeg")
    _industry(m, "Campaign response rate and customer churn", "Marketing")


def x147(m, k):
    se = W.table("tSeniority")
    t = m.tables["tSeniority"]
    practical(m, "HR: compare pay across seniority levels", [
        f"Select {t.rng('Median_Salary')} and read Maximum and Minimum: top and bottom median pay.",
        f"Select {t.rng('People')} and read Sum: people in the survey."])
    m.worked([("Highest median salary", SB, se.Median_Salary.max(), "naira", se.Seniority[se.Median_Salary.idxmax()]),
              ("Lowest median salary", SB, se.Median_Salary.min(), "naira", se.Seniority[se.Median_Salary.idxmin()])],
             label="Worked example: a pay comparison")
    tsb_q(m, "Sum", t, "People", se, fmt="int", data="tSeniority")
    tsb_q(m, "Maximum", t, "Avg_Experience", se, fmt="dec1", data="tSeniority")
    tsb_q(m, "Minimum", t, "People", se, fmt="int", data="tSeniority")
    _industry(m, "Staff turnover and pay by level", "HR")


def x148(m, k):
    co = W.table("tCouriers")
    t = m.tables["tCouriers"]
    practical(m, "logistics: which courier delivers most reliably?", [
        f"Select {t.rng('Delivered_Rate')} and read Maximum (best) and Minimum (worst). Read across for the names.",
        f"Select {t.rng('Deliveries')} and read Sum: all deliveries."])
    m.worked([("Best delivered rate", SB, co.Delivered_Rate.max(), "pct", co.Courier[co.Delivered_Rate.idxmax()]),
              ("Worst delivered rate", SB, co.Delivered_Rate.min(), "pct", co.Courier[co.Delivered_Rate.idxmin()])],
             label="Worked example: reliability rates")
    for i in (1, 2, 3):
        read_q(m, t, i, "Delivered_Rate", co, "pct", data="tCouriers", label=co.Courier[i])
    tsb_q(m, "Sum", t, "Deliveries", co, fmt="int", data="tCouriers")
    _industry(m, "On-time delivery and cost per kilometre", "Logistics")


def x149(m, k):
    ore = pd.DataFrame({"Site": ["Site A", "Site B", "Site C", "Site D"], "Tonnes_Mined": [12000, 8500, 15000, 6000],
                        "Grade_Pct": [2.1, 3.4, 1.6, 4.0]})
    ore["Metal_Tonnes"] = ore.Tonnes_Mined * ore.Grade_Pct / 100
    t = m.table(ore, "tOre149", "Example Mine Production by Site (illustrative)",
                fmts={"Tonnes_Mined": "int", "Grade_Pct": "dec1", "Metal_Tonnes": "dec1"},
                label="Practice table: tonnes mined, ore grade (% metal in the rock) and metal recovered")
    practical(m, "mining: the biggest site is not always the best", [
        f"Select {t.rng('Tonnes_Mined')} and read Maximum: Site C mines the most rock.",
        f"Select {t.rng('Metal_Tonnes')} and read Maximum: Site B gives the most metal, because its grade is richer.",
        "Lesson: compare the measure that matters (metal), not just the biggest raw number (rock)."])
    m.worked([("Most rock mined", SB, ore.Tonnes_Mined.max(), "int", "Site C"), ("Most metal", SB, ore.Metal_Tonnes.max(), "dec1", "Site B")],
             label="Worked example: rock versus metal")
    for i in (0, 2, 3):
        read_q(m, t, i, "Metal_Tonnes", ore, "dec1", data="tOre149", label=ore.Site[i])
    tsb_q(m, "Sum", t, "Metal_Tonnes", ore, fmt="dec1", data="tOre149")
    _industry(m, "Ore grade and equipment downtime", "Mining")


def x1410(m, k):
    for s, a in [("A hospital adds night nurses after seeing more weekend admissions", "Healthcare"),
                 ("A university starts tutoring after spotting low attendance", "Education"),
                 ("A shop caps discounts after seeing losses on deep discounts", "Retail"),
                 ("A bank blocks a card after unusual spending is flagged", "Banking"),
                 ("A courier is dropped after poor delivery rates", "Logistics"),
                 ("A state builds schools where pupils per school is highest", "Government")]:
        m.pick(f"Which industry made this data-driven decision? {s}",
               ["Retail", "Education", "Healthcare", "Banking", "Government", "Logistics"], a, f"{a}.")
    m.open("Pick one industry above and describe one decision: the data, the measure and the action.",
           "Retail: data = sales lines by discount; measure = margin by discount band; action = cap discounts at 20%.")


EXTRAS = {"1.1.1": x111, "1.1.2": x112, "1.1.3": x113, "1.1.4": x114, "1.1.5": x115, "1.1.6": x116, "1.1.7": x117,
          "1.1.8": x118, "1.1.9": x119, "1.1.10": x1110, "1.1.11": x1111, "1.1.12": x1112, "1.1.13": x1113, "1.1.14": x1114,
          "1.2.1": x121, "1.2.2": x122, "1.2.3": x123, "1.2.4": x124, "1.2.5": x125, "1.2.6": x126,
          "1.3.1": x131, "1.3.2": x132, "1.3.3": x133, "1.3.4": x134, "1.3.5": x135, "1.3.6": x136, "1.3.7": x137,
          "1.3.8": x138, "1.3.9": x139, "1.3.10": x1310, "1.3.11": x1311, "1.3.12": x1312,
          "1.4.1": x141, "1.4.2": x142, "1.4.3": x143, "1.4.4": x144, "1.4.5": x145, "1.4.6": x146, "1.4.7": x147,
          "1.4.8": x148, "1.4.9": x149, "1.4.10": x1410}
