"""Week 1 tutor practicals: Foundations (modules 1.1 - 1.9).

Data comes from pdata.py (realistic, varied datasets). Numbers quoted in notes and steps are computed from the same
DataFrames, so the text always agrees with the cells."""
from datetime import date as D

import pandas as pd

from pdata import (CAMP, DELIV, FARM, FUEL, GOV, HOSP, HOTEL, INV, LOANS, MARKET, MINE, MOMO, MONTHLY, POWER, PRODUCTS, RAIN,
                   RENT, RETAIL, STAFF, STORES, TELCO, UNIV, blk, mblk, sblk)
from pkit import M, T


def n0(x):
    return f"{x:,.0f}"


def ng(x):
    return f"₦{x:,.0f}"


def p1(x):
    return f"{x:.1%}"


def addf(col, k, first=1):
    """=C5+C6+... for k rows of a column token."""
    return "=" + "+".join(f"{{{col}@{i}}}" for i in range(first, first + k))


# ---------------------------------------------------------------------------------------------- frequently used slices
R_COLS = ["OrderID", "OrderDate", "Store", "Category", "Product", "Qty", "UnitPrice", "Sales"]
R60 = RETAIL.head(60)
H40 = HOSP.head(40)
U30 = UNIV.head(30)

# ---------------------------------------------------------------------------------------------- 1.1
_cat = R60.groupby("Category").Sales.sum().sort_values(ascending=False)
_late = DELIV[DELIV.Status == "Late"].groupby("City").size()
_mah = H40[H40.Ward == "Mahogany"].LOS.mean()
_jan = MARKET[MARKET.Month == "Jan"]
_tom = _jan[_jan.Item == "Tomatoes (basket)"].sort_values("Price")
Y24 = MONTHLY[MONTHLY.Year == 2024].reset_index(drop=True)
_h1, _h2 = Y24.Sales_m[:6].sum(), Y24.Sales_m[6:].sum()
_lag = R60[R60.City == "Lagos"]

m11 = M("1.1 Intro to Analytics", "Module 1.1 Introduction to Data Analytics", [
    T("1.1.1", "What is Data?", "Data = raw facts with no context yet. Below are 25 raw sales orders from SuperMart: each row is one order. "
      "On its own the list answers nothing; it is just recorded facts.",
      data=[blk(RETAIL, R_COLS, 25)],
      tasks=[("How many orders are recorded? =COUNTA({OrderID:})", "=COUNTA({OrderID:})", "int"),
             ("How many numbers are in the Sales column? =COUNT({Sales:})", "=COUNT({Sales:})", "int")]),
    T("1.1.2", "What is Information?", "Information = data processed so it answers a question. Left: 60 raw orders (data). "
      "Right: the same orders summed by store (information). The question 'which store sells most?' is answered in 8 lines.",
      data=[blk(R60, ["OrderID", "OrderDate", "Store", "Category", "Qty", "Sales"], caption="Data: {n} raw orders"),
            sblk(R60, "Store", "Sales", caption="Information: total by store", sort=True)],
      tasks=[("Total of all 60 orders =SUM({Sales:})", "=SUM({Sales:})", "naira"),
             ("Check one summary line: Lekki =SUMIF({Store:},\"Lekki\",{Sales:})", '=SUMIF({Store:},"Lekki",{Sales:})', "naira")]),
    T("1.1.3", "Difference Between Data and Information", "Same 60 orders, two views. The raw rows are DATA (what was recorded). "
      f"The category summary is INFORMATION (what it means): {_cat.index[0]} brings in {ng(_cat.iloc[0])}, "
      f"{_cat.iloc[0] / _cat.sum():.0%} of all sales. The difference is processing, context and purpose.",
      data=[blk(R60, ["OrderID", "Store", "Category", "Product", "Qty", "UnitPrice", "Sales"], caption="DATA: {n} raw orders"),
            sblk(R60, "Category", "Sales", caption="INFORMATION: sales by category", sort=True)],
      tasks=[(f"{_cat.index[0]} total =SUMIF({{Category:}},\"{_cat.index[0]}\",{{Sales:}})", f'=SUMIF({{Category:}},"{_cat.index[0]}",{{Sales:}})', "naira"),
             (f"{_cat.index[0]} share of all sales", f'=SUMIF({{Category:}},"{_cat.index[0]}",{{Sales:}})/SUM({{Sales:}})', "pct")]),
    T("1.1.4", "What is Data Analytics?", "Analytics = inspecting, cleaning and summarising data to support a decision. "
      "Decision for QuickDrop Logistics: which city needs more riders? Count late deliveries per city (right) and chart them.",
      data=[blk(DELIV, ["DeliveryID", "Date", "Rider", "City", "Km", "PromisedMins", "ActualMins", "Status"], caption="April deliveries ({n})"),
            dict(rows=[["City", "Late"]] + [[c, int(_late.get(c, 0))] for c in sorted(DELIV.City.unique())], caption="Late by city")],
      tasks=[('Late deliveries in total =COUNTIF({Status:},"Late")', '=COUNTIF({Status:},"Late")', "int"),
             ('Late in Lagos =COUNTIFS({City:},"Lagos",{Status:},"Late")', '=COUNTIFS({City:},"Lagos",{Status:},"Late")', "int")],
      chart=dict(type="column", cats="{2:City:}", vals=["{2:Late:}"], title="Late deliveries by city")),
    T("1.1.5", "Why Do We Analyse Data?", "To answer questions, spot problems early and decide better than guessing. "
      "Question at Mercyland Hospital: do Mahogany (surgical) patients stay longer than average?",
      data=[blk(H40, ["PatientID", "AdmitDate", "Ward", "Age", "Diagnosis", "LOS", "Bill"], caption="Raw data: {n} admissions"),
            mblk(H40, "Ward", [("Patients", "LOS", "count", "int"), ("Avg stay (days)", "LOS", "mean", "dec1"),
                               ("Bed-days used", "LOS", "sum", "int")], caption="Summary: the same 40 rows by ward")],
      tasks=[("Average stay, all patients =AVERAGE({LOS:})", "=AVERAGE({LOS:})", "dec1"),
             ('Average stay, Mahogany =AVERAGEIF({Ward:},"Mahogany",{LOS:})', '=AVERAGEIF({Ward:},"Mahogany",{LOS:})', "dec1")]),
    T("1.1.6", "Data Analytics in Everyday Life", "We analyse every day: comparing prices before shopping. January prices from five "
      f"markets: where is a basket of tomatoes cheapest? (Answer: {_tom.Market.iloc[0]}.)",
      data=[blk(_jan, ["Month", "Market", "State", "Item", "Price"], fmts={"Price": "naira"})],
      tasks=[('Cheapest tomato basket =MINIFS({Price:},{Item:},"Tomatoes (basket)")', '=MINIFS({Price:},{Item:},"Tomatoes (basket)")', "naira"),
             ('Dearest tomato basket =MAXIFS({Price:},{Item:},"Tomatoes (basket)")', '=MAXIFS({Price:},{Item:},"Tomatoes (basket)")', "naira")]),
    T("1.1.7", "Data Analytics in Business and Organisations", "Businesses track sales, stock and customers. Here: how much of "
      "SuperMart's money now comes by bank transfer? (It decides whether to keep paying for card machines.)",
      data=[blk(RETAIL, ["OrderID", "Store", "Category", "Sales", "Payment", "Customer"], 30, caption="Raw data: {n} orders"),
            mblk(RETAIL.head(30), "Payment", [("Orders", "Sales", "count", "int"), ("Sales", "Sales", "sum", "naira")],
                 caption="Summary: sales by payment method", sort="Sales")],
      tasks=[('Sales paid by transfer =SUMIF({Payment:},"Transfer",{Sales:})', '=SUMIF({Payment:},"Transfer",{Sales:})', "naira"),
             ("Transfer share of all sales", '=SUMIF({Payment:},"Transfer",{Sales:})/SUM({Sales:})', "pct")]),
    T("1.1.8", "The Role of a Data Analyst", "The analyst turns a business question into numbers and a clear answer: "
      "ask, collect, clean, analyse, share."),
    T("1.1.9", "Data Analyst vs Data Scientist vs Business Analyst",
      "Data analyst: what happened and why (Excel, SQL, Power BI). Data scientist: what will happen (Python, R, machine learning). "
      "Business analyst: how the process should work (workshops, process maps, requirements)."),
    T("1.1.10", "Analytical Thinking and Problem-Solving", "Break a big question into small checkable steps. "
      "'Are our sales slowing down?' becomes: total Jan-Jun, total Jul-Dec, difference, % change. 2024 monthly sales (₦ millions):",
      data=[blk(Y24, ["Month", "Year", "MonthNo", "Sales_m", "AdSpend"], fmts={"Month": "mon", "AdSpend": "naira"})],
      tasks=[("Step 1: Jan-Jun total =SUM({Sales_m@1}:{Sales_m@6})", "=SUM({Sales_m@1}:{Sales_m@6})", "dec1"),
             ("Step 2: Jul-Dec total =SUM({Sales_m@7}:{Sales_m@12})", "=SUM({Sales_m@7}:{Sales_m@12})", "dec1"),
             ("Step 3: % change, second half vs first", "=SUM({Sales_m@7}:{Sales_m@12})/SUM({Sales_m@1}:{Sales_m@6})-1", "pct")]),
    T("1.1.11", "Asking the Right Questions Before Analysing Data", "Before touching data ask: who needs the answer, what decision, "
      "what time period, what counts as success?"),
    T("1.1.12", "Understanding Business Problems and Translating Them into Analytical Questions",
      "Problem: 'Too many students are failing.' Analytical question: 'What % of students scored below 50 (out of 100)?'",
      data=[blk(U30, ["MatricNo", "Name", "Faculty", "Level", "Attendance", "CA", "Exam", "Total", "Grade"])],
      tasks=[('Students below 50 =COUNTIF({Total:},"<50")', '=COUNTIF({Total:},"<50")', "int"),
             ("As a % of all students", '=COUNTIF({Total:},"<50")/COUNT({Total:})', "pct")]),
    T("1.1.13", "General Knowledge and Domain Knowledge", "Domain knowledge tells you what is normal. A 12-day stay is a red flag for "
      "malaria but normal for a fracture. Compare the average stay by diagnosis.",
      data=[blk(H40, ["PatientID", "Ward", "Age", "Sex", "Diagnosis", "LOS"])],
      tasks=[("Longest stay =MAX({LOS:})", "=MAX({LOS:})", "int"),
             ('Average stay, Fracture =AVERAGEIF({Diagnosis:},"Fracture",{LOS:})', '=AVERAGEIF({Diagnosis:},"Fracture",{LOS:})', "dec1"),
             ('Average stay, Hypertension =AVERAGEIF({Diagnosis:},"Hypertension",{LOS:})', '=AVERAGEIF({Diagnosis:},"Hypertension",{LOS:})', "dec1")]),
    T("1.1.14", "Making Decisions Based on Data Rather Than Assumptions", "Assumption: 'Lagos orders are always the biggest.' "
      "Check it: compare the average order in Lagos with the average everywhere else.",
      data=[blk(R60, ["OrderID", "Store", "City", "Zone", "Category", "Sales"])],
      tasks=[('Average Lagos order =AVERAGEIF({City:},"Lagos",{Sales:})', '=AVERAGEIF({City:},"Lagos",{Sales:})', "naira"),
             ('Average order elsewhere =AVERAGEIF({City:},"<>Lagos",{Sales:})', '=AVERAGEIF({City:},"<>Lagos",{Sales:})', "naira")]),
])

# ---------------------------------------------------------------------------------------------- 1.2
_inv = INV.copy()
_ln = LOANS.head(30)
_dr = (_ln.Status == "Default").groupby(_ln.Sector).mean()
_wsec = _dr.idxmax()
m12 = M("1.2 Types of Analytics", "Module 1.2 Types of Analytics", [
    T("1.2.1", "Descriptive Analytics: What Happened", "Summarise the past: totals, averages, counts. Atlantic Pearl Hotel, 30 bookings.",
      data=[blk(HOTEL, ["BookingID", "CheckIn", "RoomType", "Channel", "Nights", "Rate", "Status", "Revenue"], 30)],
      tasks=[("Total room revenue =SUM({Revenue:})", "=SUM({Revenue:})", "naira"),
             ("Average nights per booking =AVERAGE({Nights:})", "=AVERAGE({Nights:})", "dec1"),
             ('Bookings cancelled =COUNTIF({Status:},"Cancelled")', '=COUNTIF({Status:},"Cancelled")', "int")]),
    T("1.2.2", "Diagnostic Analytics: Why It Happened", "Compare groups to find a reason. Did students with low attendance score lower?",
      data=[blk(U30, ["MatricNo", "Faculty", "Attendance", "CA", "Exam", "Total", "Grade"])],
      tasks=[('Average total, attendance below 70% =AVERAGEIF({Attendance:},"<0.7",{Total:})', '=AVERAGEIF({Attendance:},"<0.7",{Total:})', "dec1"),
             ('Average total, attendance 70% or more =AVERAGEIF({Attendance:},">=0.7",{Total:})', '=AVERAGEIF({Attendance:},">=0.7",{Total:})', "dec1")]),
    T("1.2.3", "Predictive Analytics: What Might Happen", "Use the pattern to estimate the future. Simple trend: next month = last month "
      "+ the average monthly increase over the year. 2024 sales, ₦ millions.",
      data=[blk(Y24, ["Month", "Sales_m", "AdSpend"], fmts={"Month": "mon", "AdSpend": "naira"})],
      tasks=[("Average monthly increase =({Sales_m@12}-{Sales_m@1})/11", "=({Sales_m@12}-{Sales_m@1})/11", "dec2"),
             ("Estimate for Jan 2025 ={Sales_m@12}+({Sales_m@12}-{Sales_m@1})/11", "={Sales_m@12}+({Sales_m@12}-{Sales_m@1})/11", "dec1")],
      chart=dict(type="line", cats="{Month:}", vals=["{Sales_m:}"], title="Monthly sales 2024 (₦m)")),
    T("1.2.4", "Prescriptive Analytics: What Should Be Done", "Recommend an action. Rule: if stock is below the reorder level "
      "(daily sales × lead days), reorder now.",
      data=[blk(_inv, ["ProductID", "Product", "Category", "Stock", "DailySales", "LeadDays", "ReorderLevel"])],
      tasks=[(f"Action for {_inv.Product[0]} =IF({{Stock@1}}<{{ReorderLevel@1}},\"Reorder\",\"OK\")", '=IF({Stock@1}<{ReorderLevel@1},"Reorder","OK")', "gen"),
             (f"Action for {_inv.Product[4]}", '=IF({Stock@5}<{ReorderLevel@5},"Reorder","OK")', "gen"),
             ("How many products need reordering? =SUMPRODUCT(--({Stock:}<{ReorderLevel:}))", "=SUMPRODUCT(--({Stock:}<{ReorderLevel:}))", "int")]),
    T("1.2.5", "Practical Examples of Each Type", "One loan book, four questions. Descriptive: how many loans defaulted? Diagnostic: is "
      f"{_wsec.lower()} worse than average? Predictive: of the next 100 loans, how many may default? Prescriptive: tighten lending if the rate is above 15%.",
      data=[blk(_ln, ["LoanID", "Branch", "Sector", "LoanAmount", "TenorMonths", "InterestRate", "Status"])],
      tasks=[('Descriptive: defaults =COUNTIF({Status:},"Default")', '=COUNTIF({Status:},"Default")', "int"),
             (f"Diagnostic: {_wsec.lower()} default rate", f'=COUNTIFS({{Sector:}},"{_wsec}",{{Status:}},"Default")/COUNTIF({{Sector:}},"{_wsec}")', "pct"),
             ("Predictive: expected defaults in the next 100 loans", '=COUNTIF({Status:},"Default")/COUNTA({LoanID:})*100', "dec1"),
             ("Prescriptive: action", '=IF(COUNTIF({Status:},"Default")/COUNTA({LoanID:})>0.15,"Tighten lending","Keep policy")', "gen")]),
    T("1.2.6", "Applying the Four Types to Retail, University and Hospital Datasets", "Three sectors, three datasets. One descriptive "
      "number each; then say aloud the diagnostic, predictive and prescriptive question you would ask next.",
      data=[blk(RETAIL, ["Store", "Category", "Sales"], 15, caption="Retail"),
            blk(UNIV, ["Faculty", "Attendance", "Total"], 15, caption="University"),
            blk(HOSP, ["Ward", "Diagnosis", "LOS"], 15, caption="Hospital")],
      tasks=[("Retail: total sales =SUM({1:Sales:})", "=SUM({1:Sales:})", "naira"),
             ("University: average total =AVERAGE({2:Total:})", "=AVERAGE({2:Total:})", "dec1"),
             ("Hospital: average stay =AVERAGE({3:LOS:})", "=AVERAGE({3:LOS:})", "dec1")]),
])

# ---------------------------------------------------------------------------------------------- 1.3
_st = STAFF.head(15).copy()
_st.loc[6, "MonthlySalary"] = _st.loc[6, "MonthlySalary"] * 10
_st.loc[11, "Rating"] = 7
MESSY = pd.DataFrame([["  adaeze OKAFOR ", "lagos ", " 0803 555 1201", "computer science"],
                      ["BABATUNDE  adeyemi", " Oyo", "08055512 02", "ECONOMICS "], ["chinedu eze", "Enugu  ", "0806-555-1203", " Law"],
                      ["  DAMILOLA ogunleye", "OGUN", "0807 555 1204 ", "mass comm"], ["emeka   NWOSU", " anambra", "0808 555 1205", "Civil Eng"],
                      ["funmilayo bakare ", "Lagos", "0809-555-1206", " english"], ["GARBA musa", "kano ", "0810 555 1207", "HISTORY"],
                      ["hauwa  bello", "Kaduna", "0811 555 1208", "microbiology "], ["  ifeoma obi", "ENUGU", "0812555 1209", "electrical eng"],
                      ["JIDE balogun ", " oyo ", "0813 555 1210", "Economics"], ["kemi ADEOLA", "Lagos ", "0814-555-1211", "LAW"],
                      ["lawal  SANI", "kwara", "0815 555 1212 ", " computer science"]],
                     columns=["Name", "State", "Phone", "Dept"])
_r15 = RETAIL.head(15)
_mo20 = MOMO.head(20)
_reported = int(_mo20.Amount.sum()) - 15800
_tk = TELCO.head(20)
_lag_rain = RAIN[RAIN.City == "Lagos"]
_ss = R60.groupby("Store").Sales.sum().sort_values(ascending=False)
m13 = M("1.3 Analytics Process", "Module 1.3 The Data Analytics Process", [
    T("1.3.1", "Understanding the Problem and Defining Objectives", "Write the objective as one measurable sentence: "
      "'Find the ward with the longest average stay this quarter.'"),
    T("1.3.2", "Data Collection and Sources", "Where data comes from: till/POS exports (daily sales), forms (student registration), "
      "databases (patient records), web pages and PDFs (published price lists), sensors and apps (meters, mobile money)."),
    T("1.3.3", "Manual Data Entry and Data Import", "Typing makes mistakes. Two typed errors are tinted red: a salary with an extra zero "
      "and a rating of 7 on a 1-5 scale. Find them with MAX and COUNTIF.",
      data=[blk(_st, ["StaffID", "Name", "Dept", "Grade", "Location", "MonthlySalary", "Rating"], hl=[(7, "MonthlySalary"), (12, "Rating")])],
      tasks=[("Largest salary (believable?) =MAX({MonthlySalary:})", "=MAX({MonthlySalary:})", "naira"),
             ('Ratings outside 1-5 =COUNTIF({Rating:},">5")', '=COUNTIF({Rating:},">5")', "int")]),
    T("1.3.4", "Connecting to Files, Folders and Databases", "Excel can pull data from files (Data > Get Data). "
      "Week 2 covers this fully.",
      steps=[("Data tab > Get Data", "The list of sources: From File, From Database, From Other Sources")]),
    T("1.3.5", "Data Cleaning and Preparation", "Fix problems before analysing. This registration export has extra spaces, odd capitals "
      "and mixed phone formats.",
      data=[blk(MESSY)],
      tasks=[("Clean the first name =PROPER(TRIM({Name@1}))", "=PROPER(TRIM({Name@1}))", "gen"),
             ("Clean the first state =PROPER(TRIM({State@1}))", "=PROPER(TRIM({State@1}))", "gen"),
             ('Phone digits only =SUBSTITUTE(SUBSTITUTE(TRIM({Phone@3}),"-","")," ","")', '=SUBSTITUTE(SUBSTITUTE(TRIM({Phone@3}),"-","")," ","")', "text")]),
    T("1.3.6", "Data Transformation and Organisation", "Add columns so the data answers the question. Each order needs a Sales value: "
      "Qty × UnitPrice × (1 - Discount).",
      data=[blk(_r15, ["OrderID", "Product", "Qty", "UnitPrice", "Discount"])],
      tasks=[("Sales for the first order ={Qty@1}*{UnitPrice@1}*(1-{Discount@1})", "={Qty@1}*{UnitPrice@1}*(1-{Discount@1})", "naira"),
             ("Sales for the third order", "={Qty@3}*{UnitPrice@3}*(1-{Discount@3})", "naira")]),
    T("1.3.7", "Data Analysis", "Calculate the numbers that answer the question: how long do patients stay, what do they pay, "
      "how many come back?", data=[blk(H40, ["PatientID", "Ward", "Diagnosis", "LOS", "Bill", "Payer", "Readmitted"])],
      tasks=[("Average stay (days) =AVERAGE({LOS:})", "=AVERAGE({LOS:})", "dec1"), ("Total billed =SUM({Bill:})", "=SUM({Bill:})", "naira"),
             ('Readmission rate =COUNTIF({Readmitted:},"Yes")/COUNTA({PatientID:})', '=COUNTIF({Readmitted:},"Yes")/COUNTA({PatientID:})', "pct")]),
    T("1.3.8", "Interpretation of Results", f"Say what the number means in plain words. The average stay is {H40.LOS.mean():.1f} days. "
      "Is that good? Compare it with the hospital's 5-day target and say it as a sentence.",
      data=[blk(H40, ["PatientID", "Ward", "Diagnosis", "LOS"])],
      tasks=[("Average stay minus the 5-day target =AVERAGE({LOS:})-5", "=AVERAGE({LOS:})-5", "dec1"),
             ('Patients over target =COUNTIF({LOS:},">5")', '=COUNTIF({LOS:},">5")', "int")]),
    T("1.3.9", "Data Visualisation and Presentation", "A chart shows the pattern faster than a table: Lagos rainfall peaks in June, "
      "dips in August (the 'August break') and rises again in September.",
      data=[blk(_lag_rain, ["City", "Month", "RainfallMm", "MaxTempC", "Humidity"])],
      chart=dict(type="column", cats="{Month:}", vals=["{RainfallMm:}"], title="Lagos monthly rainfall (mm)")),
    T("1.3.10", "Communicating Findings and Recommendations", f"Finding + evidence + action. Example from 60 orders: "
      f"'{_ss.index[0]} sold {ng(_ss.iloc[0])}, {_ss.iloc[0] / _ss.iloc[-1]:.1f}× {_ss.index[-1]} ({ng(_ss.iloc[-1])}). "
      f"Review {_ss.index[-1]}'s stock range and opening hours.'"),
    T("1.3.11", "Accuracy and Data Quality", f"Check totals before you report. The agent's paper summary says {ng(_reported)}. "
      "Does it agree with the transactions?",
      data=[blk(_mo20, ["TxnID", "DateTime", "Agent", "Type", "Amount", "Fee"]),
            dict(rows=[["Check", "Value"], ["Reported total", _reported]], fmts={"Value": "naira"}, caption="Agent's paper summary")],
      tasks=[("Total of the transactions =SUM({Amount:})", "=SUM({Amount:})", "naira"),
             ("Difference from the reported total =SUM({Amount:})-{2:Value@1}", "=SUM({Amount:})-{2:Value@1}", "naira"),
             ("Do they match? =SUM({Amount:})={2:Value@1}", "=SUM({Amount:})={2:Value@1}", "gen")]),
    T("1.3.12", "Common Mistakes in Data Analysis", "Typical mistakes: typed totals, wrong ranges, averaging averages, treating blanks as "
      "zero. Here the first range misses the last ticket.",
      data=[blk(_tk, ["TicketID", "Opened", "Category", "Priority", "HoursToResolve", "Resolved"])],
      tasks=[("Wrong: =COUNTA({TicketID@1}:{TicketID@19})", "=COUNTA({TicketID@1}:{TicketID@19})", "int"),
             ("Right: =COUNTA({TicketID:})", "=COUNTA({TicketID:})", "int"),
             ("Blanks are skipped by AVERAGE =AVERAGE({HoursToResolve:})", "=AVERAGE({HoursToResolve:})", "dec1")]),
])

# ---------------------------------------------------------------------------------------------- 1.4
_r40 = RETAIL.head(40)
_kpi = R60.groupby("Store").agg(Sales=("Sales", "sum")).reset_index().merge(STORES[["Store", "City", "FloorSqm"]], on="Store")
_kpi["Staff"] = [16, 6, 12, 14, 5, 8, 10, 7][:len(_kpi)]
_kpi = _kpi[["Store", "City", "Sales", "Staff", "FloorSqm"]]
_best = (_kpi.Sales / _kpi.Staff).idxmax()
_big = _kpi.Sales.idxmax()
m14 = M("1.4 Industry Applications", "Module 1.4 Industry Applications", [
    T("1.4.1", "Retail and E-commerce", "Retail KPI: average order value (AOV) = sales ÷ orders.",
      data=[blk(_r40, ["OrderID", "OrderDate", "Store", "Category", "Qty", "Sales", "Customer"])],
      tasks=[("AOV, all stores =SUM({Sales:})/COUNTA({OrderID:})", "=SUM({Sales:})/COUNTA({OrderID:})", "naira"),
             ('AOV, returning customers =AVERAGEIF({Customer:},"Returning",{Sales:})', '=AVERAGEIF({Customer:},"Returning",{Sales:})', "naira")]),
    T("1.4.2", "Education and Universities", "University KPIs: pass rate (total 50+) and average attendance.",
      data=[blk(U30, ["MatricNo", "Faculty", "Dept", "Level", "Attendance", "Total", "Grade"])],
      tasks=[('Pass rate =COUNTIF({Total:},">=50")/COUNT({Total:})', '=COUNTIF({Total:},">=50")/COUNT({Total:})', "pct"),
             ("Average attendance =AVERAGE({Attendance:})", "=AVERAGE({Attendance:})", "pct")]),
    T("1.4.3", "Healthcare and Hospitals", "Hospital KPIs: average length of stay (ALOS) and readmission rate.",
      data=[blk(H40, ["PatientID", "AdmitDate", "DischargeDate", "Ward", "LOS", "Readmitted"])],
      tasks=[("ALOS (days) =AVERAGE({LOS:})", "=AVERAGE({LOS:})", "dec1"),
             ('Readmission rate', '=COUNTIF({Readmitted:},"Yes")/COUNTA({PatientID:})', "pct")]),
    T("1.4.4", "Banking and Finance", "Bank KPIs: default rate (by count) and money at risk (by value).",
      data=[blk(_ln, ["LoanID", "Branch", "Sector", "LoanAmount", "InterestRate", "Status"])],
      tasks=[('Default rate =COUNTIF({Status:},"Default")/COUNTA({LoanID:})', '=COUNTIF({Status:},"Default")/COUNTA({LoanID:})', "pct"),
             ('Money in defaulted loans =SUMIF({Status:},"Default",{LoanAmount:})', '=SUMIF({Status:},"Default",{LoanAmount:})', "naira")]),
    T("1.4.5", "Government and Public Administration", "Public KPI: share of applications finished within their target days.",
      data=[blk(GOV)],
      tasks=[("Finished on time =SUMPRODUCT(--({DaysTaken:}<={TargetDays:}))", "=SUMPRODUCT(--({DaysTaken:}<={TargetDays:}))", "int"),
             ("On-time rate", "=SUMPRODUCT(--({DaysTaken:}<={TargetDays:}))/COUNTA({AppID:})", "pct")]),
    T("1.4.6", "Marketing and Customer Management", "Marketing KPIs: conversion (leads ÷ clicks) and return on ad spend (sales ÷ spend).",
      data=[blk(CAMP)],
      tasks=[("Instagram conversion ={Leads@2}/{Clicks@2}", "={Leads@2}/{Clicks@2}", "pct"),
             ("Return on spend, all campaigns =SUM({Sales:})/SUM({Spend:})", "=SUM({Sales:})/SUM({Spend:})", "dec2")]),
    T("1.4.7", "Human Resources (People Analytics)", "HR KPIs: staff turnover (leavers ÷ headcount) and average salary of active staff.",
      data=[blk(STAFF, ["StaffID", "Name", "Dept", "Grade", "HireDate", "MonthlySalary", "Rating", "Status"])],
      tasks=[('Turnover =COUNTIF({Status:},"Left")/COUNTA({StaffID:})', '=COUNTIF({Status:},"Left")/COUNTA({StaffID:})', "pct"),
             ('Average salary, active staff =AVERAGEIF({Status:},"Active",{MonthlySalary:})', '=AVERAGEIF({Status:},"Active",{MonthlySalary:})', "naira")]),
    T("1.4.8", "Logistics and Transportation", "Logistics KPIs: on-time delivery rate and average minutes late.",
      data=[blk(DELIV, ["DeliveryID", "Date", "Rider", "City", "Km", "PromisedMins", "ActualMins", "Status"])],
      tasks=[('On-time rate =COUNTIF({Status:},"On time")/COUNTA({DeliveryID:})', '=COUNTIF({Status:},"On time")/COUNTA({DeliveryID:})', "pct"),
             ("Average distance (km) =AVERAGE({Km:})", "=AVERAGE({Km:})", "dec1")]),
    T("1.4.9", "Geology, Mining and Natural Resources", "Mining KPI: average gold grade (grams per tonne). A simple average treats a "
      "small sample like a big one; the weighted average uses tonnes.",
      data=[blk(MINE, fmts={"GoldGperT": "dec2"})],
      tasks=[("Simple average grade =AVERAGE({GoldGperT:})", "=AVERAGE({GoldGperT:})", "dec2"),
             ("Weighted by tonnes =SUMPRODUCT({GoldGperT:},{Tonnes:})/SUM({Tonnes:})", "=SUMPRODUCT({GoldGperT:},{Tonnes:})/SUM({Tonnes:})", "dec2")]),
    T("1.4.10", "Real-World Data-Driven Decisions", "Which store gets the new self-checkout machine? The one with the highest sales "
      f"per staff member, not the biggest total. (Answer: {_kpi.Store[_best]}.)", data=[blk(_kpi)],
      tasks=[(f"Sales per staff, {_kpi.Store[_big]} (biggest total)", f"={{Sales@{_big + 1}}}/{{Staff@{_big + 1}}}", "naira"),
             (f"Sales per staff, {_kpi.Store[_best]} (the winner)", f"={{Sales@{_best + 1}}}/{{Staff@{_best + 1}}}", "naira")]),
])

# ---------------------------------------------------------------------------------------------- 1.5
_rent20 = RENT.head(20)
m15 = M("1.5 Excel Interface", "Module 1.5 The Excel Interface", [
    T("1.5.1", "What Microsoft Excel Is", "A grid of cells for data, formulas and charts. Type two numbers in any empty cells, then a "
      "formula that adds them.", tasks=[("=25+40", "=25+40", "int")]),
    T("1.5.2", "Excel Editions: 2016, 2019, 2021 and Microsoft 365", "This course uses Excel 2021. Check yours.",
      steps=[("File > Account > About Excel", "The version and build number")]),
    T("1.5.3", "Excel Platforms: Web, Desktop and Mac", "Desktop has every feature (Power Query, Power Pivot). "
      "Excel for the web is lighter; Mac lacks Power Pivot."),
    T("1.5.4", "Excel File Formats: .xlsx, .xlsm, .xls, .xlsb and .csv", ".xlsx keeps formulas and formatting but no macros; .xlsm also keeps "
      "macros; .xlsb is a compact binary workbook; .xls is the old 2003 format; .csv keeps values only (no formulas, formatting or sheets).",
      steps=[("File > Save As > choose CSV UTF-8", "Excel warns that some features may be lost")]),
    T("1.5.5", "Creating, Opening and Saving Workbooks Safely", "Ctrl+N new, Ctrl+O open, Ctrl+S save, F12 Save As.",
      steps=[("Press F12", "The Save As window opens: pick a folder and a clear file name")]),
    T("1.5.6", "AutoSave, AutoRecover and Version History", "Set AutoRecover to every 5 minutes.",
      steps=[("File > Options > Save", "'Save AutoRecover information every … minutes': set 5")]),
    T("1.5.7", "Excel Window Anatomy", "Point to each part on screen: title bar, ribbon, Name Box, formula bar, grid, sheet tabs, status bar."),
    T("1.5.8", "The Ribbon: Tabs, Groups and Galleries", "Tabs hold groups; groups hold commands.",
      steps=[("Click Home, then Insert, then Data", "Each tab shows different groups (e.g. Home > Number group)"),
             ("Press Ctrl+F1", "The ribbon hides; press again to show it")]),
    T("1.5.9", "Quick Access Toolbar and KeyTips", "Press Alt to see KeyTips letters.",
      steps=[("Press Alt, then H", "Letters appear on every Home command"), ("Right-click Sort A to Z > Add to Quick Access Toolbar",
                                                                            "The icon appears on the Quick Access Toolbar")]),
    T("1.5.10", "Backstage View and Workbook Properties", "File opens Backstage view.",
      steps=[("File > Info", "Properties on the right: Title, Author, Last Modified")]),
    T("1.5.11", "Name Box and Formula Bar", "The Name Box shows the address; the formula bar shows what is really in the cell.",
      tasks=[("Type =12*2 here, then click the cell and read the formula bar", "=12*2", "int")],
      steps=[("Type G2 in the Name Box and press Enter", "The cursor jumps to G2")]),
    T("1.5.12", "Column Headers, Row Headers and the Active Cell", "Columns are letters, rows are numbers; C5 = column C, row 5.",
      tasks=[("Which column number is column H? =COLUMN(H1)", "=COLUMN(H1)", "int"), ("Which row is cell D7 in? =ROW(D7)", "=ROW(D7)", "int")]),
    T("1.5.13", "Status Bar and View Modes", "Select numbers and read Sum, Average and Count on the status bar. 20 rent listings.",
      data=[blk(_rent20)],
      steps=[("Select {AnnualRent:}", f"Status bar: Average {ng(_rent20.AnnualRent.mean())}, Count 20, Sum {ng(_rent20.AnnualRent.sum())}"),
             ("View > Page Layout, then View > Normal", "The sheet as printed pages, then back to normal")]),
    T("1.5.14", "The Grid: 1,048,576 Rows × 16,384 Columns", "Jump to the very edges of the grid.",
      tasks=[("Total cells in one sheet =1048576*16384", "=1048576*16384", "int")],
      steps=[("Press Ctrl+Down Arrow on an empty column", "Row 1,048,576"), ("Press Ctrl+Right Arrow on an empty row", "Column XFD")]),
    T("1.5.15", "Navigating Efficiently", "On a long list, Ctrl+Arrow jumps to the end of the data; Ctrl+Home goes to A1; "
      "Ctrl+Shift+Arrow selects. 50 mobile-money transactions:",
      data=[blk(MOMO)],
      steps=[("Click {TxnID@1} and press Ctrl+Down Arrow", "The cursor lands on the last transaction ({TxnID@50})"),
             ("Click {TxnID@1} and press Ctrl+Shift+Down Arrow", "{TxnID:} is selected"),
             ("Press Ctrl+Right Arrow from {TxnID@1}", "The cursor jumps to the last column ({Channel@1})")]),
    T("1.5.16", "Worksheets, Sheet Tabs and Workbook Structure", "Insert, rename, colour and move sheets.",
      steps=[("Shift+F11", "A new sheet appears"), ("Double-click its tab, type Practice, Enter", "The sheet is renamed"),
             ("Right-click the tab > Tab Colour", "The tab gets a colour")]),
    T("1.5.17", "Customising the Excel Interface", "Options to change default font, sheets per workbook, ribbon tabs.",
      steps=[("File > Options > Customize Ribbon > tick Developer", "A Developer tab appears on the ribbon")]),
])

# ---------------------------------------------------------------------------------------------- 1.6
_bk = HOTEL.head(10)[["BookingID", "CheckIn", "RoomType", "Nights", "Guests"]]
TYPES = pd.DataFrame({"Name": STAFF.Name.head(10), "HireDate": STAFF.HireDate.head(10), "MonthlySalary": STAFF.MonthlySalary.head(10),
                      "Confirmed": [True, True, False, True, True, False, True, True, True, False],
                      "Notes": [None, "On leave", None, None, "Acting HOD", None, None, None, "Transfer", None]})
CONTACTS = pd.DataFrame([["Adaeze Okafor", "Lagoss", "0803 555 1201", "Ikeja"], ["Babatunde Adeyemi", "Ibadan", "0805 555 1202", "Bodija"],
                         ["Chinedu Eze", "Enugu", "0806 555 1203", "Ogui"], ["Damilola Ogunleye", "Abeokuta", "0807 555 1204", "Kuto"],
                         ["Emeka Nwosu", "Onitsha", "0808 555 1205", "Main Market"], ["Funmilayo Bakare", "Lagos", "0809 555 1206", "Lekki"],
                         ["Garba Musa", "Kano", "0810 555 1207", "Sabon Gari"], ["Hauwa Bello", "Kadunna", "0811 555 1208", "Barnawa"],
                         ["Ifeoma Obi", "Enugu", "0812 555 1209", "Independence Layout"], ["Jide Balogun", "Ibadan", "0813 555 1210", "Ring Road"],
                         ["Kemi Adeola", "Abuja", "0814 555 1211", "Wuse 2"], ["Lawal Sani", "Ilorin", "0815 555 1212", "GRA"]],
                        columns=["Customer", "City", "Phone", "Area"])
_r12 = RETAIL.head(12)
FILLSEED = [["Month", "Quarter", "WeekStart", "InvoiceNo", "Step5"], ["Jan", "Q1", D(2025, 1, 6), "INV-0001", 5],
            ["Feb", "Q2", D(2025, 1, 13), "INV-0002", 10]]
_fl = UNIV.head(15)[["Name", "MatricNo", "Dept"]].copy()
_fl.insert(1, "FirstName", [_fl.Name.iloc[0].split()[0]] + [None] * 14)
_fl["MatricYear"] = ["22"] + [None] * 14
_raw = LOANS.head(12)[["LoanID", "Sector", "LoanAmount", "InterestRate", "TenorMonths"]]
_hraw = HOTEL.head(12)[["BookingID", "CheckIn", "Rate", "Nights"]].copy()
_hraw["CheckIn"] = [(pd.Timestamp(d) - pd.Timestamp(1899, 12, 30)).days for d in _hraw.CheckIn]
_hraw["Discount"] = [0.1, 0, 0.05, 0, 0.125, 0, 0, 0.1, 0.05, 0, 0.15, 0]
_u25 = UNIV.head(25)
SURVEY = pd.DataFrame([["Iya Basira Foods", "Oyo", "SW", 25000], ["Mama Nkechi Stores", "Enugu", "SE", 18000],
                       ["Alhaji Sule Grains", "Kano", "NW", 30000], ["Bisi Fabrics", "Lagos", "South-West", 22000],
                       ["Emeka Spare Parts", "Anambra", "SE", 27000], ["Tunde Phones", "Lagos", "SW", 35000],
                       ["Hajia Fati Spices", "Kaduna", None, 15000], ["Ofonime Seafood", "Akwa Ibom", "SS", 20000],
                       ["Mallam Bala Tea", "Kano", "NW", 9000], ["Yinka Prints", "Ogun", "SW", 16000], ["Ada Hair Salon", "Enugu", "South-East", 19000],
                       ["Osas Electronics", "Edo", "SS", 28000], ["Kemi Bakery", "Oyo", None, 21000], ["Aminu Leather", "Kano", "NW", 17000]],
                      columns=["Vendor", "State", "Zone", "StallFee"])
_sw_n = int((SURVEY.Zone == "SW").sum())
_blank_n = int(SURVEY.Zone.isna().sum())
_tk40 = TELCO
_cf = int((_u25.Total < 50).sum())
m16 = M("1.6 Working with Data", "Module 1.6 Working with Data", [
    T("1.6.1", "Entering Text, Numbers and Dates", "Numbers align right, text left. Type dates as yyyy-mm-dd so Excel stores a real date. "
      "A hotel booking list mixes all three.", data=[blk(_bk)],
      tasks=[("Is the check-in date a number underneath? =ISNUMBER({CheckIn@1})", "=ISNUMBER({CheckIn@1})", "gen"),
             ("Is the booking ID text? =ISTEXT({BookingID@1})", "=ISTEXT({BookingID@1})", "gen")]),
    T("1.6.2", "The Six Excel Data Types", "Number, text, date/time, logical (TRUE/FALSE), error, blank. This staff list has five of them; "
      "the sixth (an error) appears in 1.7.12.", data=[blk(TYPES)],
      tasks=[("=ISTEXT({Name@1})", "=ISTEXT({Name@1})", "gen"), ("=ISNUMBER({HireDate@1})", "=ISNUMBER({HireDate@1})", "gen"),
             ("=ISLOGICAL({Confirmed@1})", "=ISLOGICAL({Confirmed@1})", "gen"), ("=ISBLANK({Notes@1})", "=ISBLANK({Notes@1})", "gen")]),
    T("1.6.3", "Editing, Replacing and Clearing Cell Contents", "F2 edits in the cell; typing replaces; Delete clears contents only. "
      "Two cities are misspelt.", data=[blk(CONTACTS, hl=[(1, "City"), (8, "City")])],
      steps=[("Click {City@1}, press F2, fix the spelling to Lagos, Enter", "Lagos"),
             ("Click {City@8} and just type Kaduna, Enter", "The old text is replaced"),
             ("Select {Area@12}, press Delete", "The value is gone; the border stays")]),
    T("1.6.4", "Inserting, Deleting, Hiding and Resizing Rows and Columns", "Ctrl+Shift+= inserts, Ctrl+- deletes.",
      data=[blk(RENT, n=15)],
      steps=[("Select row {3}, press Ctrl+Shift+=", "A blank row appears above the third listing"), ("Press Ctrl+Z", "Undone"),
             ("Right-click the {Furnished} column header > Hide", "The Furnished column disappears; letters skip one"),
             ("Double-click the border to the right of the {Area} column header", "The Area column fits its longest name")]),
    T("1.6.5", "Copy, Cut, Paste and Paste Special", "Paste Special > Values turns formulas into fixed numbers.",
      data=[blk(_r12, ["OrderID", "Product", "Qty", "UnitPrice"])],
      tasks=[("Line value for the first order ={Qty@1}*{UnitPrice@1}", "={Qty@1}*{UnitPrice@1}", "naira")],
      steps=[("Copy the yellow answer, right-click another cell > Paste Values (123)",
              f"The number {ng(_r12.Qty.iloc[0] * _r12.UnitPrice.iloc[0])} with no formula behind it")]),
    T("1.6.6", "AutoFill, Series and Custom Lists", "Excel continues a pattern from one or two examples. Each column below is a "
      "different kind of pattern.", data=[dict(rows=FILLSEED, fmts={"WeekStart": "date"})],
      steps=[("Select {Month@1}:{Step5@2}, drag the fill handle down 6 rows",
              "Mar…Aug, Q3 Q4 Q1…, weekly dates, INV-0003…, 15, 20, 25 …"),
             ("Home > Fill > Series, Step 5, Stop 100 (on the Step5 column)", "5, 10, 15 … 100")]),
    T("1.6.7", "Flash Fill (Ctrl+E)", "Type one example and Excel copies the pattern down the column.", data=[blk(_fl)],
      steps=[("Click {FirstName@2}, press Ctrl+E", "Every first name fills in"),
             ("Click {MatricYear@2}, press Ctrl+E", "22 fills down (taken from KU/22/…)")]),
    T("1.6.8", "Formatting Cells with Ctrl+1", "Ctrl+1 opens Format Cells. Formatting changes the look, not the value. These loan "
      "figures are unformatted.", data=[blk(_raw, fmts={"LoanAmount": "gen", "InterestRate": "gen"})],
      tasks=[("The real value is unchanged ={LoanAmount@1}", "={LoanAmount@1}", "gen")],
      steps=[("Select {LoanAmount:}, Ctrl+1 > Number > 0 decimals, tick 1000 separator", f"{n0(_raw.LoanAmount.iloc[0])} …"),
             ("Select {InterestRate:}, Ctrl+1 > Percentage, 0 decimals", f"{_raw.InterestRate.iloc[0]:.0%} …")]),
    T("1.6.9", "Formatting Dates, Currency, Percentages and Decimals", "The CheckIn column shows date serial numbers and the other columns "
      "are plain. Same values, better looks.", data=[blk(_hraw, fmts={"CheckIn": "gen", "Rate": "gen", "Discount": "gen"})],
      steps=[("Select {CheckIn:} > Ctrl+1 > Custom > yyyy-mm-dd", f"{HOTEL.CheckIn.iloc[0]:%Y-%m-%d} …"),
             ("Select {Rate:} > Ctrl+1 > Currency, symbol ₦, 0 decimals", f"{ng(_hraw.Rate.iloc[0])} …"),
             ("Select {Discount:} > Home > % button, then Increase Decimal once", "10.0%, 0.0%, 5.0% …")]),
    T("1.6.10", "Alignment, Wrap Text and the Merge-Cell Trap", "A title over a table: use Center Across Selection, not Merge, so sorting "
      "and copying still work.", data=[blk(STAFF, ["StaffID", "Name", "Dept", "Location", "MonthlySalary"], 10)],
      steps=[("Insert a row above the header, type 'Finance & HR staff list' in its first cell", "The title sits above the table"),
             ("Select the title across the table width > Ctrl+1 > Alignment > Center Across Selection", "Centred title, no merged cells"),
             ("Select the header row > Home > Wrap Text", "Long headers wrap instead of spilling")]),
    T("1.6.11", "Cell Styles, Themes and Conditional Formatting Basics", "Highlight totals below 50 in red.",
      data=[blk(_u25, ["MatricNo", "Name", "Faculty", "CA", "Exam", "Total", "Grade"])],
      steps=[("Select {Total:} > Home > Conditional Formatting > Highlight Cells Rules > Less Than 50",
              f"{_cf} totals turn red"),
             ("Home > Cell Styles > Heading 1 on the header row", "The header gets the theme style")]),
    T("1.6.12", "Freeze Panes and Split", "On a long list the header scrolls away. Freeze it. 40 support tickets:",
      data=[blk(_tk40)],
      steps=[("Click {TicketID@1} > View > Freeze Panes > Freeze Panes", "Everything above and left of that cell stays on screen while you scroll"),
             ("Scroll down to ticket 40", "The header row is still visible"), ("View > Split", "Four panes you can scroll separately")]),
    T("1.6.13", "Printing and Page Setup", "Fit a wide list to one page and repeat the header row on every page.",
      data=[blk(DELIV)],
      steps=[("Ctrl+P", "Print preview: the last columns fall onto a second page"), ("Page Layout > Width: 1 page", "All 10 columns fit across one page"),
             ("Page Layout > Print Titles > Rows to repeat: the header row", "The header prints on every page")]),
    T("1.6.14", "Find & Replace, Go To Special and Data Validation", "Market vendor survey: zones were typed as codes, some are blank.",
      data=[blk(SURVEY)],
      steps=[("Select {Zone:}, Ctrl+H: find SW, replace South-West, tick 'Match entire cell contents'", f"{_sw_n} replacements"),
             ("F5 > Special > Blanks", f"The {_blank_n} empty Zone cells are selected"),
             ("Data > Data Validation > List: South-West,South-East,South-South,North-West", "A drop-down appears in the cell")]),
])

# ---------------------------------------------------------------------------------------------- 1.7
_pr = PRODUCTS.copy()
_inv10 = RETAIL.head(10)[["OrderID", "Product", "Qty", "UnitPrice"]]
_pw = POWER.head(20)
_h10 = HOTEL.head(10)[["BookingID", "RoomType", "Nights", "Rate", "Revenue"]]
_s12 = STAFF.head(12)
_rain24 = RAIN[RAIN.City.isin(["Lagos", "Kano"])]
_farm20 = FARM.head(20)
_err = DELIV.head(10)[["DeliveryID", "Rider", "Km", "ActualMins"]].copy().astype(object)
_err.loc[3, "ActualMins"] = 0
_err.loc[6, "ActualMins"] = "n/a"
_r15b = RETAIL.head(15)[["OrderID", "Product", "Qty", "UnitPrice"]].copy()
_r15b["Sales"] = None
BEDS = pd.DataFrame([["Iroko", 20, 17], ["Obeche", 24, 22], ["Mahogany", 16, 11], ["Baobab", 12, 9]], columns=["Ward", "Beds", "Occupied"])
m17 = M("1.7 Formulas & Functions", "Module 1.7 Formulas and Functions", [
    T("1.7.1", "What is a Formula?", "A formula starts with = and calculates from cells. Line value = Qty × UnitPrice.",
      data=[blk(_inv10)], tasks=[("Line value, first order ={Qty@1}*{UnitPrice@1}", "={Qty@1}*{UnitPrice@1}", "naira")]),
    T("1.7.2", "What is a Function?", "A function is a ready-made formula with a name and brackets: =SUM(range). 20 electricity bills.",
      data=[blk(_pw)], tasks=[("Total billed =SUM({Bill:})", "=SUM({Bill:})", "naira")]),
    T("1.7.3", "Difference Between a Formula and a Function", "Both give the same total; the function is shorter and does not break "
      "when rows are added.", data=[blk(_h10)],
      tasks=[("Formula: add each cell", addf("Revenue", 10), "naira"), ("Function: =SUM({Revenue:})", "=SUM({Revenue:})", "naira")]),
    T("1.7.4", "The Equal Sign and Formula Structure", "Without = Excel stores text. Type 5+3 in one cell and =5+3 in another.",
      tasks=[("=5+3", "=5+3", "int")], steps=[("Type 5+3 (no =) in any cell", "Excel shows the text 5+3, no calculation")]),
    T("1.7.5", "Arithmetic Operators and Order of Operations (BODMAS)", "Brackets first, then ^, then * /, then + -.",
      tasks=[("=2+3*4", "=2+3*4", "int"), ("=(2+3)*4", "=(2+3)*4", "int"), ("=2^3", "=2^3", "int"), ("=10/4", "=10/4", "dec2")]),
    T("1.7.6", "Cell References and Reference Types", "Point at cells, never type the numbers in, so results update when prices change.",
      data=[blk(_pr)], tasks=[("Profit per unit, first product ={UnitPrice@1}-{UnitCost@1}", "={UnitPrice@1}-{UnitCost@1}", "naira")],
      steps=[("Change {UnitPrice@1} to 150000", "The profit updates to ₦32,000 by itself")]),
    T("1.7.7", "Relative, Absolute and Mixed References (F4)", "VAT (7.5%) lives in ONE cell on the right. $ locks it so the formula "
      "can be copied down every product.",
      data=[blk(_pr, ["ProductID", "Product", "Category", "UnitPrice"]),
            dict(rows=[["Setting", "Rate"], ["VAT", 0.075]], fmts={"Rate": "pct"}, caption="Settings")],
      tasks=[("VAT on the first product ={UnitPrice@1}*${2:Rate}${2:1}", "={UnitPrice@1}*${2:Rate}${2:1}", "naira2"),
             ("VAT on the fifth product (same formula copied down)", "={UnitPrice@5}*${2:Rate}${2:1}", "naira2")]),
    T("1.7.8", "Basic Math Formulas", "Add, subtract, multiply, divide with cell references. Payroll for 12 staff.",
      data=[blk(_s12, ["StaffID", "Name", "Dept", "MonthlySalary", "Bonus"])],
      tasks=[("Annual salary, first person ={MonthlySalary@1}*12", "={MonthlySalary@1}*12", "naira"),
             ("Bonus amount ={MonthlySalary@1}*{Bonus@1}", "={MonthlySalary@1}*{Bonus@1}", "naira"),
             ("Difference between the first two salaries ={MonthlySalary@1}-{MonthlySalary@2}", "={MonthlySalary@1}-{MonthlySalary@2}", "naira"),
             ("Daily rate (22 working days) ={MonthlySalary@1}/22", "={MonthlySalary@1}/22", "naira")]),
    T("1.7.9", "Core Built-in Functions", "SUM, AVERAGE, MIN, MAX, COUNT on 24 months of rainfall (Lagos and Kano). COUNT counts "
      "numbers, COUNTA counts anything.", data=[blk(_rain24)],
      tasks=[("=AVERAGE({RainfallMm:})", "=AVERAGE({RainfallMm:})", "dec1"), ("=MIN({RainfallMm:})", "=MIN({RainfallMm:})", "int"),
             ("=MAX({RainfallMm:})", "=MAX({RainfallMm:})", "int"), ("=COUNT({RainfallMm:})", "=COUNT({RainfallMm:})", "int"),
             ("=COUNTA({City:})", "=COUNTA({City:})", "int")]),
    T("1.7.10", "Using Insert Function (fx)", "fx helps you find a function and fill its boxes. Average farm yield:", data=[blk(_farm20)],
      steps=[("Click an empty cell > fx next to the formula bar > search 'average' > OK", "The Function Arguments box"),
             ("Number1: select {YieldTonnes:} > OK", f"{_farm20.YieldTonnes.mean():.2f}")]),
    T("1.7.11", "AutoSum and the Six Essential Functions", "Alt+= inserts SUM. The AutoSum drop-down gives Average, Count, Max, Min.",
      data=[blk(_pw)], steps=[("Click the cell just below the last Bill and press Alt+=", f"=SUM(…) appears; Enter gives {ng(_pw.Bill.sum())}"),
                              ("AutoSum drop-down > Max on the kWh column", f"{_pw.kWh.max()}")],
      tasks=[("COUNTA counts the meter numbers (text) =COUNTA({MeterNo:})", "=COUNTA({MeterNo:})", "int")]),
    T("1.7.12", "Understanding Formula Errors", "Each error has a cause. Speed = Km ÷ hours. One delivery has 0 minutes and one has 'n/a' "
      "typed in.", data=[blk(_err, hl=[(4, "ActualMins"), (7, "ActualMins")], fmts={"ActualMins": "gen"})],
      tasks=[("Speed (km/h), first delivery ={Km@1}/({ActualMins@1}/60)", "={Km@1}/({ActualMins@1}/60)", "dec1"),
             dict(label="#DIV/0!: ={Km@4}/({ActualMins@4}/60) (0 minutes)", formula="={Km@4}/({ActualMins@4}/60)", ans="#DIV/0!"),
             dict(label="#VALUE!: ={Km@7}/({ActualMins@7}/60) (text in a number column)", formula="={Km@7}/({ActualMins@7}/60)", ans="#VALUE!"),
             dict(label="#NAME?: =SUMM({Km:}) (misspelt function)", formula=None, ans="#NAME?")]),
    T("1.7.13", "Copying and Extending Formulas Across Data", "Write once, double-click the fill handle to copy down all 15 rows.",
      data=[blk(_r15b, fmts={"Sales": "naira"})],
      tasks=[("Sales for the first order (put it in {Sales@1}) ={Qty@1}*{UnitPrice@1}", "={Qty@1}*{UnitPrice@1}", "naira")],
      steps=[("Type the formula in {Sales@1}, then double-click its fill handle", f"All 15 fill; the last is {ng(_r15b.Qty.iloc[-1] * _r15b.UnitPrice.iloc[-1])}")]),
    T("1.7.14", "Practical Multi-Sector Calculations", "One calculation per sector, each on its own data.",
      data=[blk(_pr, ["Product", "UnitPrice", "UnitCost"], caption="Retail: products"),
            blk(UNIV, ["Name", "Total"], 15, caption="University: 15 students"),
            dict(rows=[list(BEDS.columns)] + BEDS.values.tolist(), caption="Hospital: beds today")],
      tasks=[("Retail: overall margin =1-SUM({1:UnitCost:})/SUM({1:UnitPrice:})", "=1-SUM({1:UnitCost:})/SUM({1:UnitPrice:})", "pct"),
             ('University: pass rate =COUNTIF({2:Total:},">=50")/COUNT({2:Total:})', '=COUNTIF({2:Total:},">=50")/COUNT({2:Total:})', "pct"),
             ("Hospital: bed occupancy =SUM({3:Occupied:})/SUM({3:Beds:})", "=SUM({3:Occupied:})/SUM({3:Beds:})", "pct")]),
])

# ---------------------------------------------------------------------------------------------- 1.8
_s20 = STAFF.head(20)
_u20 = UNIV.head(20)
_u20s = _u20.sort_values("Total", ascending=False)
_ib = DELIV[DELIV.City == "Ibadan"]
_dup = pd.concat([MOMO.head(15), MOMO.iloc[[2, 7, 11]]]).reset_index(drop=True)
_ln20 = LOANS.head(20)
_fuel12 = FUEL[FUEL.State.isin(["Lagos", "FCT"])].reset_index(drop=True)
m18 = M("1.8 Excel Tables", "Module 1.8 Excel Tables", [
    T("1.8.1", "What is a Dataset?", "A dataset is a rectangle of related data: one header row, one record per row, one fact per column. "
      "A staff register:", data=[blk(_s20)]),
    T("1.8.2", "Rows as Records, Columns as Variables", "Each row = one staff member (a record); each column = one fact about them "
      "(a variable).", data=[blk(_s20)],
      tasks=[("Number of records =ROWS({StaffID:})", "=ROWS({StaffID:})", "int"),
             ("Number of variables =COLUMNS({StaffID}{h}:{Status}{h})", "=COLUMNS({StaffID}{h}:{Status}{h})", "int")]),
    T("1.8.3", "Normal Range vs Excel Table", "Left: a normal range. Right: the same rows as an Excel table (banded, filter buttons, a name).",
      data=[blk(RENT, ["Area", "Type", "Bedrooms", "AnnualRent"], 10, caption="Normal range"),
            blk(RENT, ["Area", "Type", "Bedrooms", "AnnualRent"], 10, table="tCompare", caption="Excel table")]),
    T("1.8.4", "Converting a Range to a Table with Ctrl+T", "Click inside the data and press Ctrl+T.",
      data=[blk(HOTEL, ["BookingID", "CheckIn", "RoomType", "Channel", "Nights", "Rate", "Status"], 25)],
      steps=[("Click {BookingID@1} > Ctrl+T > tick 'My table has headers' > OK", "Banded rows, filter buttons, Table Design tab")]),
    T("1.8.5", "Creating and Formatting Excel Tables", "Change the style and banding from Table Design.",
      data=[blk(_farm20, table="tStyle")],
      steps=[("Click in the table > Table Design > pick another style", "New colours, same data"),
             ("Table Design > untick Banded Rows; tick First Column", "Stripes disappear; FarmID turns bold")]),
    T("1.8.6", "Table Headers and Structured References", "Formulas can use table and column names instead of addresses. "
      "The table is called tOrders.", data=[blk(RETAIL, ["OrderID", "OrderDate", "Store", "Category", "Qty", "Sales"], 30, table="tOrders")],
      tasks=[("=SUM(tOrders[Sales])", "=SUM(tOrders[Sales])", "naira"), ("=AVERAGE(tOrders[Qty])", "=AVERAGE(tOrders[Qty])", "dec2"),
             ("=COUNTA(tOrders[OrderID])", "=COUNTA(tOrders[OrderID])", "int"),
             ('=SUMIFS(tOrders[Sales],tOrders[Category],"Electronics")', '=SUMIFS(tOrders[Sales],tOrders[Category],"Electronics")', "naira")]),
    T("1.8.7", "Sorting Data", "Sort students from the highest total to the lowest.",
      data=[blk(_u20, ["MatricNo", "Name", "Faculty", "Total", "Grade"], table="tSort")],
      steps=[("Total filter button > Sort Largest to Smallest", f"{_u20s.Name.iloc[0]} ({_u20s.Total.iloc[0]}) first, {_u20s.Name.iloc[-1]} ({_u20s.Total.iloc[-1]}) last")],
      result=[["Name", "Total"]] + _u20s[["Name", "Total"]].values.tolist()),
    T("1.8.8", "Filtering Data", "Show only one city's deliveries; SUBTOTAL counts only the visible rows.",
      data=[blk(DELIV, ["DeliveryID", "Date", "Rider", "City", "Km", "Fee", "Status"], table="tFilter")],
      steps=[("City filter button > tick only Ibadan > OK", f"{len(_ib)} rows show")],
      tasks=[(f"=SUBTOTAL(109,tFilter[Fee]): {ng(DELIV.Fee.sum())} now; after the Ibadan filter it shows {ng(_ib.Fee.sum())}",
              "=SUBTOTAL(109,tFilter[Fee])", "naira")]),
    T("1.8.9", "Removing Duplicates", "The agent's export repeated three transactions at the bottom. Data > Remove Duplicates keeps the first copy.",
      data=[blk(_dup, ["TxnID", "DateTime", "Agent", "Type", "Amount", "Fee"], table="tDup", hl=[(16, "TxnID"), (17, "TxnID"), (18, "TxnID")])],
      steps=[("Click in the table > Data > Remove Duplicates > OK", "3 duplicate values found and removed; 15 unique values remain")],
      tasks=[("Total before removing duplicates =SUM(tDup[Amount])", "=SUM(tDup[Amount])", "naira")]),
    T("1.8.10", "Auto-Expansion and Calculated Columns", "Type next to or below a table and it grows; a formula in one row fills the "
      "whole column.", data=[blk(_pr, ["ProductID", "Product", "UnitPrice", "UnitCost"], table="tCalc")],
      steps=[("Type Margin in the cell right of UnitCost's header", "The table grows to include the new column"),
             ("In the first Margin cell type =[@UnitPrice]-[@UnitCost] and press Enter",
              f"All 12 rows fill: {ng(_pr.UnitPrice[0] - _pr.UnitCost[0])}, {ng(_pr.UnitPrice[1] - _pr.UnitCost[1])} …"),
             ("Type P13 under the last ProductID", "The table grows one row; the Margin formula copies down")]),
    T("1.8.11", "Table Design, Total Row and Naming Tables", "Name the table and switch on the Total Row.",
      data=[blk(_ln20, ["LoanID", "Branch", "Sector", "LoanAmount", "TenorMonths", "Status"], table="tTotal")],
      steps=[("Table Design > Table Name: type tLoans > Enter", "The table has a meaningful name"),
             ("Table Design > tick Total Row", f"A Total row appears; pick Sum under LoanAmount: {ng(_ln20.LoanAmount.sum())}")]),
    T("1.8.12", "Why Excel Tables Are Better Than Normal Ranges", "Formulas on a table include new rows automatically.",
      data=[blk(_fuel12, table="tGrow")],
      tasks=[("Average petrol price =AVERAGE(tGrow[PricePerLitre])", "=AVERAGE(tGrow[PricePerLitre])", "dec1")],
      steps=[("Type Kano, Jan, 1010 in the row under the table", "The table grows and the average changes with no edit")]),
])

# ---------------------------------------------------------------------------------------------- 1.9
_t20 = UNIV.head(20)[["Name", "Faculty", "Total"]].reset_index(drop=True)
_wide = []
for i in range(0, 20, 2):
    a, b = _t20.iloc[i], _t20.iloc[i + 1]
    _wide.append([a.Name, int(a.Total), b.Name, int(b.Total)])
_tm = MARKET[MARKET.Item == "Tomatoes (basket)"]
_tw = _tm.pivot(index="Market", columns="Month", values="Price")[["Jan", "Feb", "Mar", "Apr"]].reset_index()
LOC = pd.DataFrame([["SM-1001", "Ikeja, Lagos", "Adaeze Okafor (Sales)"], ["SM-1002", "Lekki, Lagos", "Babatunde Adeyemi (IT)"],
                    ["SM-1003", "Bodija, Ibadan", "Chinedu Eze (Finance)"], ["SM-1004", "Wuse, Abuja", "Damilola Ogunleye (HR)"],
                    ["SM-1005", "Garki, Abuja", "Emeka Nwosu (Sales)"], ["SM-1006", "Trans-Amadi, Port Harcourt", "Funmilayo Bakare (Operations)"],
                    ["SM-1007", "Ogui, Enugu", "Garba Musa (Finance)"], ["SM-1008", "Sabon Gari, Kano", "Hauwa Bello (IT)"],
                    ["SM-1009", "Ikeja, Lagos", "Ifeoma Obi (HR)"], ["SM-1010", "Bodija, Ibadan", "Jide Balogun (Sales)"]],
                   columns=["Ref", "Location", "Contact"])
_q = RETAIL.assign(Q=pd.to_datetime(RETAIL.OrderDate).dt.quarter).groupby(["Zone", "Q"]).Sales.sum().unstack().fillna(0)
HDR2 = [["Zone", "Sales", "Sales"], [None, "Q1", "Q2"]] + [[z, int(r[1]), int(r[2])] for z, r in _q.iterrows()]
_h15 = HOTEL.head(14)[["BookingID", "CheckIn", "RoomType", "Nights", "Revenue"]].astype(object)
_gap = pd.concat([_h15.iloc[:7], pd.DataFrame([[None] * 5], columns=_h15.columns), _h15.iloc[7:]]).reset_index(drop=True)
DATES = pd.DataFrame([["AP-5001", "03/04/2025", D(2025, 4, 3)], ["AP-5002", "2025-04-05", D(2025, 4, 5)], ["AP-5003", "5 Apr 2025", D(2025, 4, 5)],
                      ["AP-5004", "04/07/2025", D(2025, 7, 4)], ["AP-5005", "12/04/2025", D(2025, 4, 12)], ["AP-5006", "April 15, 2025", D(2025, 4, 15)],
                      ["AP-5007", "2025/04/18", D(2025, 4, 18)], ["AP-5008", "20.04.2025", D(2025, 4, 20)], ["AP-5009", "06/05/2025", D(2025, 5, 6)],
                      ["AP-5010", "2025-05-09", D(2025, 5, 9)]], columns=["BookingID", "CheckIn_as_typed", "CheckIn_ISO"])
_cs = TELCO.head(20)[["TicketID", "Category", "Resolved", "CSAT"]].copy()
_cs = _cs.rename(columns={"CSAT": "CSAT_blank"})
_cs["CSAT_zero"] = _cs.CSAT_blank.fillna(0)
VOC = RETAIL.head(20)[["OrderID", "Store", "Zone", "Sales"]].copy()
VOC.loc[[2, 9], "Zone"] = "SW"
VOC.loc[5, "Zone"] = "South West"
VOC.loc[14, "Zone"] = "south-west"
_vsw = int((VOC.Zone == "South-West").sum())
_fee = MOMO.head(12)[["TxnID", "Agent", "Type", "Amount", "Fee"]]
_typed = int(_fee.Fee.sum()) - 25
DICT = [["Column", "Meaning", "Type", "Source"], ["StaffID", "Unique staff number", "Text", "HR system"],
        ["Name", "Full name", "Text", "HR system"], ["Dept", "Department", "Text (list)", "HR system"],
        ["Grade", "Salary grade level GL07-GL14", "Text (list)", "HR system"], ["HireDate", "First day at work", "Date yyyy-mm-dd", "Offer letter"],
        ["Location", "Office city", "Text (list)", "HR system"], ["MonthlySalary", "Gross monthly pay in ₦", "Number", "Payroll, Jun 2025"],
        ["Bonus", "Bonus as % of salary", "Percent", "Payroll"], ["Rating", "Appraisal score 1-5", "Whole number", "Appraisal 2024"],
        ["Status", "Active or Left", "Text (list)", "HR system"]]
m19 = M("1.9 Tidy Data Laws", "Module 1.9 Tidy Data Laws", [
    T("1.9.1", "The Tidy Data Foundation", "Tidy = every row a record, every column a variable, every cell one value. "
      "Tidy data works with sorting, filters, tables and PivotTables."),
    T("1.9.2", "Law 1: One Record per Row", "Untidy: two students squeezed into each row. Tidy: one student per row. Only the tidy "
      "layout lets you AVERAGE, sort or filter in one step.",
      data=[dict(rows=[["Student 1", "Total 1", "Student 2", "Total 2"]] + _wide, caption="Untidy (2 per row)"),
            blk(_t20, caption="Tidy (1 per row)")],
      tasks=[("Average total from the tidy layout =AVERAGE({2:Total:})", "=AVERAGE({2:Total:})", "dec1")]),
    T("1.9.3", "Law 2: One Variable per Column", "Untidy (wide): months are spread across columns. Tidy (long): one Month column and one "
      "Price column. Tomato basket prices:",
      data=[dict(rows=[list(_tw.columns)] + _tw.values.tolist(), fmts={m: "naira" for m in ["Jan", "Feb", "Mar", "Apr"]},
                 caption="Untidy (wide)"),
            blk(_tm, ["Month", "Market", "Price"], caption="Tidy (long)")],
      tasks=[('April average, from the tidy table =AVERAGEIF({2:Month:},"Apr",{2:Price:})', '=AVERAGEIF({2:Month:},"Apr",{2:Price:})', "naira")]),
    T("1.9.4", "Law 3: Atomic Values (One Value per Cell)", "'Ikeja, Lagos' holds two values (store and city); 'Name (Dept)' holds two "
      "more. Split them.", data=[blk(LOC)],
      tasks=[('Store from the first location =LEFT({Location@1},FIND(",",{Location@1})-1)', '=LEFT({Location@1},FIND(",",{Location@1})-1)', "gen"),
             ('City =TRIM(MID({Location@1},FIND(",",{Location@1})+1,50))', '=TRIM(MID({Location@1},FIND(",",{Location@1})+1,50))', "gen")],
      steps=[("Select {Location:} > Data > Text to Columns > Delimited > Comma", "Store and City in separate columns"),
             ("Select {Contact:} > Text to Columns > Delimited > Other: (", "Name and 'Dept)' split; then Ctrl+H to remove the ')'")]),
    T("1.9.5", "Law 4: One Header Row", "Two header rows (Sales / Q1) break tables and PivotTables. Combine them into one header row.",
      data=[dict(rows=HDR2, fmts={"Sales": "naira"}, caption="Untidy: 2 header rows"),
            dict(rows=[["Zone", "Sales_Q1", "Sales_Q2"]] + [r for r in HDR2[2:]], fmts={"Sales_Q1": "naira", "Sales_Q2": "naira"},
                 caption="Tidy: 1 header row")],
      steps=[("Click in the untidy block > Ctrl+T", "Excel treats only the first row as headers; 'Q1' and 'Q2' become data")]),
    T("1.9.6", "Law 5: No Spacer Rows or Blank Columns", "A blank row splits the data: Ctrl+T, sorting and Ctrl+Arrow stop at it.",
      data=[blk(_gap)],
      steps=[("Click {BookingID@1} > Ctrl+T", "Excel only selects down to the blank row (7 bookings)"),
             ("Cancel, delete the blank row, try again", "All 14 bookings are selected")]),
    T("1.9.7", "Law 6: ISO Dates (yyyy-mm-dd)", "The same check-in dates typed eight different ways. Is 03/04/2025 March or April? "
      "yyyy-mm-dd is never ambiguous, and a real date is a number.", data=[blk(DATES, fmts={"CheckIn_as_typed": "text"})],
      tasks=[("Is the typed value a real date? =ISNUMBER({CheckIn_as_typed@1})", "=ISNUMBER({CheckIn_as_typed@1})", "gen"),
             ("Month from the ISO column =MONTH({CheckIn_ISO@1})", "=MONTH({CheckIn_ISO@1})", "int")]),
    T("1.9.8", "Law 7: Missing Values: Blank vs Zero", "Unresolved tickets have no satisfaction score. Blank = unknown; 0 = measured as "
      "zero. Typing 0 for 'unknown' drags the average down.", data=[blk(_cs, fmts={"CSAT_blank": "gen", "CSAT_zero": "gen"})],
      tasks=[("Average with blanks =AVERAGE({CSAT_blank:})", "=AVERAGE({CSAT_blank:})", "dec2"),
             ("Average with zeros =AVERAGE({CSAT_zero:})", "=AVERAGE({CSAT_zero:})", "dec2")]),
    T("1.9.9", "Law 8: Separate Raw Data from Reports", "Keep raw data on its own sheet; reports only point to it."),
    T("1.9.10", "Law 9: Control Your Vocabulary", "'South-West', 'SW', 'South West' and 'south-west' are four different zones to Excel's "
      "filters and PivotTables.", data=[blk(VOC, hl=[(3, "Zone"), (10, "Zone"), (6, "Zone"), (15, "Zone")])],
      tasks=[('Rows spelt exactly "South-West" =COUNTIF({Zone:},"South-West")', '=COUNTIF({Zone:},"South-West")', "int"),
             ('Rows starting with S and containing West =COUNTIF({Zone:},"s*west")', '=COUNTIF({Zone:},"s*west")', "int")],
      steps=[("Data > Data Validation > List: South-West,South-South,South-East,North-Central,North-West", "Only allowed spellings can be entered")]),
    T("1.9.11", "Law 10: Store Calculations, Not Typed Results", f"Someone typed the fee total as {ng(_typed)} last week; a fee was "
      "corrected since. A typed total goes stale; a formula stays right.",
      data=[blk(_fee), dict(rows=[["Line", "Value"], ["Typed total", _typed]], fmts={"Value": "naira"}, caption="Report", hl={(1, 1)})],
      tasks=[("Formula total =SUM({Fee:})", "=SUM({Fee:})", "naira"), ("Stale by =SUM({Fee:})-{2:Value@1}", "=SUM({Fee:})-{2:Value@1}", "naira")]),
    T("1.9.12", "Laws 11 and 12: No Merged Cells; Document Everything", "Unmerge cells; keep a data dictionary (README sheet) saying "
      "what each column means, its type and where it came from. Example for the staff register:",
      data=[dict(rows=DICT)],
      steps=[("Select merged cells > Home > Merge & Center (click to unmerge)", "Each cell is separate again")]),
])

MODULES = [m11, m12, m13, m14, m15, m16, m17, m18, m19]

from pkit import apply_text  # noqa: E402
import t1  # noqa: E402

apply_text(MODULES, t1)
import x1  # noqa: E402

apply_text(MODULES, x1, prefix="X")

import p1  # noqa: E402

apply_text(MODULES, p1.P1)

import keep  # noqa: E402

keep.apply(MODULES, keep.KEEP1)

import i1  # noqa: E402

apply_text(MODULES, i1.LIVE)
