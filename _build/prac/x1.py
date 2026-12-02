"""Week 1 extras: pictures, extra summary tables, WHY IT MATTERS / COMMON MISTAKE / TIP, and module KEY POINTS.
Merged into w1.MODULES with pkit.apply_text(MODULES, x1, prefix="X")."""
import pandas as pd

import pics as P
import w1 as A
from pdata import mblk

ng = lambda v: f"₦{v:,.0f}"                                  # noqa: E731

# ------------------------------------------------------------------ data behind the extra tables and pictures
R60, H40, U30, STAFF = A.R60, A.H40, A.U30, A.STAFF
R30 = A.RETAIL.head(30)
R40 = A.RETAIL.head(40)
DL = A.DELIV.head(40).assign(Late=lambda d: (d.Status == "Late").astype(int))
H40x = H40.assign(AgeBand=pd.cut(H40.Age, [0, 17, 39, 59, 120], labels=["0-17", "18-39", "40-59", "60+"]).astype(str),
                  Readmit=(H40.Readmitted == "Yes").astype(int))
R60m = R60.assign(Month=pd.to_datetime(R60.OrderDate).dt.strftime("%Y-%m"))
HOT30 = A.HOTEL.head(30)
U30x = U30.assign(AttendanceBand=["Below 70%" if a < 0.7 else "70% or more" for a in U30.Attendance],
                  Below50=(U30.Total < 50).astype(int))
STAFFx = STAFF.assign(Left=(STAFF.Status == "Left").astype(int))

_ward = H40.groupby("Ward").LOS.mean()
_diag = H40.groupby("Diagnosis").LOS.mean()
_mah_frac = int(((H40.Ward == "Mahogany") & (H40.Diagnosis == "Fracture")).sum())
_mah_n = int((H40.Ward == "Mahogany").sum())
_store = R60.groupby("Store").Sales.sum().sort_values(ascending=False)
_month = R60m.groupby("Month").Sales.sum()
_cat60 = R60.groupby("Category").Sales.agg(["size", "sum", "mean"])
_rider = DL.groupby("Rider").Late.sum().sort_values(ascending=False)
_rider_n = DL.groupby("Rider").size()
_pay = R30.groupby("Payment").Sales.sum().sort_values(ascending=False)
_cust30 = R30.groupby("Customer").Sales.sum()
_room = HOT30.groupby("RoomType").Revenue.sum().sort_values(ascending=False)
_chan = HOT30.groupby("Channel").Revenue.sum().sort_values(ascending=False)
_att = U30x.groupby("AttendanceBand").Total.mean()
_fac = U30x.groupby("Faculty").Below50.sum()
_aov = R40.groupby("Customer").Sales.mean()
_dept = STAFFx.groupby("Dept").agg(n=("Left", "size"), left=("Left", "sum"))
_kpi = A._kpi.assign(PerStaff=lambda d: d.Sales / d.Staff).sort_values("PerStaff", ascending=False)

TOTAL_LOS = "Avg stay (days)"

X11 = {
    "1.1.1": dict(
        pic=P.cards([("Numbers", "₦45,000 · 3 units · 12 km"), ("Text", "Ikeja · Electronics · Transfer"),
                     ("Dates and times", "2025-01-04 · 09:15"), ("Yes / No", "Returned: TRUE / FALSE")],
                    "Data is recorded facts: four everyday kinds", icons=["#", "Aa", "◷", "✓"]),
        why="Every report, dashboard and decision in this course starts as rows like these. If the raw facts are "
            "wrong or missing, every answer built on them is wrong too.",
        mistake="Calling a raw list 'the analysis'. A table of orders is only the starting material; nobody can act on "
                "25 rows without summarising them first.",
        tip="Before any calculation, say in one sentence what ONE row is (here: one order). It prevents most later errors."),
    "1.1.2": dict(
        pic=P.flow([("Data", f"{len(R60)} order rows"), ("Group + total", "add up Sales for each Store"),
                    ("Information", f"{len(_store)} lines: {_store.index[0]} sells most")], "How data becomes information"),
        more=[mblk(R60m, "Month", [("Orders", "Sales", "count", "int"), ("Sales", "Sales", "sum", "naira")],
                   caption="Information 2: the same orders by month", under=True)],
        pic_end=P.bars(list(_store.index), list(_store.values), "Information as a picture: sales by store",
                       hl=0, fmt="naira", horizontal=True),
        why=f"The same raw rows can answer many questions. By store, {_store.index[0]} leads; by month, January is the "
            f"busiest ({ng(_month.max())}). Each summary is new information from the same data.",
        mistake="Summarising by the wrong column: totals by Category cannot answer 'which store?'. Decide the question "
                "first, then choose the column to group by.",
        tip="Check that every summary adds back to the raw total. Both summaries here add up to the same 60 orders."),
    "1.1.3": dict(
        pic=P.compare(("DATA", ["Raw, detailed, many rows", "Recorded as it happened", "Hard to read at a glance",
                                "Answers no question by itself"]),
                      ("INFORMATION", ["Processed, short", "Grouped, totalled, compared", "Read in seconds",
                                       "Answers a specific question"]),
                      "Same source, two views", tone="neutral"),
        more=[mblk(R60, "Category", [("Orders", "Sales", "count", "int"), ("Avg order", "Sales", "mean", "naira")],
                   caption="Information 2: how big is a typical order?", under=True)],
        why=f"Information 2 explains Information 1: Electronics is big because its orders are big "
            f"({ng(_cat60.loc['Electronics', 'mean'])} average), not only because there are more of them.",
        mistake="Thinking information means 'less data'. A summary is useful only if it answers a question someone asked.",
        tip="Name every summary after the question it answers ('Which category earns most?'), not after its columns."),
    "1.1.4": dict(
        pic=P.flow(["Ask a question", "Collect data", "Clean it", "Analyse", "Share the finding", "Decide"],
                   "Data analytics: from question to decision"),
        more=[mblk(DL, "Rider", [("Deliveries", "Late", "count", "int"), ("Late", "Late", "sum", "int")],
                   caption="Information 2: late deliveries by rider", sort="Late", under=True)],
        why=f"The city summary says WHERE lateness happens; the rider summary says WHO is involved "
            f"({_rider.index[0]}: {_rider.iloc[0]} late of {_rider_n[_rider.index[0]]}). Two summaries give the manager "
            "two different actions: re-plan routes, or coach riders.",
        mistake="Stopping at the count (19 late). Analytics only finishes when the result points to a decision.",
        tip="When a number looks bad, summarise it a second way (by place, by person, by time) before deciding why."),
    "1.1.5": dict(
        pic=P.flow([("Raw data", f"{len(H40)} admission rows: nobody sees a pattern"),
                    ("Summary 1", "by ward: Mahogany stays longest"),
                    ("Summary 2", f"by diagnosis: fractures stay {_diag['Fracture']:.1f} days"),
                    ("Decision", "plan Mahogany beds and physiotherapy")], "Why we analyse: raw → summaries → decision"),
        more=[mblk(H40x, "Diagnosis", [("Patients", "LOS", "count", "int"), (TOTAL_LOS, "LOS", "mean", "dec2")],
                   caption="Summary 2: the same 40 rows by diagnosis", under=True),
              mblk(H40x, "AgeBand", [("Patients", "LOS", "count", "int"), (TOTAL_LOS, "LOS", "mean", "dec2")],
                   caption="Summary 3: by age band", under=True)],
        pic_end=P.bars(list(_ward.index), [round(v, 2) for v in _ward.values], "Average stay by ward (days)",
                       hl="Mahogany", fmt="dec1", ref=(round(H40.LOS.mean(), 2), f"all wards {H40.LOS.mean():.2f}")),
        link="The raw list cannot answer the question. The summaries can: Mahogany patients stay {a1} days against "
             "{a0} for the hospital. " + f"Summary 2 explains why: all {_mah_frac} of Mahogany's {_mah_n} patients are "
             f"fractures, which average {_diag['Fracture']:.1f} days. Summary 3 shows age matters less. That chain "
             "(what, then why) is exactly why we analyse data.",
        why="Without analysis the manager would guess, for example blame the Mahogany staff. The summaries show the "
            "long stays come from the type of patient, which needs a different decision (beds and therapy, not "
            "discipline).",
        mistake="Stopping at the first summary. 'Mahogany is slow' is a what; the diagnosis summary gives the why.",
        tip="Read a summary in three steps: the biggest number, the smallest number, then the one that is different."),
    "1.1.6": dict(
        pic=P.cards([("Market", "Compare prices before buying in bulk"), ("Transport", "Pick the route with the "
                     "least traffic at 8 a.m."), ("Phone data", "Which bundle gives most GB per naira?"),
                     ("Health", "Track blood pressure readings week by week")], "Analytics you already do every day"),
        why="Learners already analyse: comparing two prices is analytics. The course just makes it faster, bigger "
            "and repeatable.",
        mistake="Comparing prices from different months or markets as if they were the same thing. Like with like.",
        tip="Ask the class for one decision they made this week using numbers; it makes the idea stick."),
    "1.1.7": dict(
        pic=P.cards([("Retail", "stock, pricing, payment mix"), ("Banks", "loan defaults, fraud"),
                     ("Hospitals", "bed use, length of stay"), ("Government", "service speed, budgets")],
                    "Every organisation runs on summaries"),
        more=[mblk(R30, "Category", [("Orders", "Sales", "count", "int"), ("Sales", "Sales", "sum", "naira")],
                   caption="Summary 2: by category", sort="Sales", under=True),
              mblk(R30, "Customer", [("Orders", "Sales", "count", "int"), ("Sales", "Sales", "sum", "naira")],
                   caption="Summary 3: new vs returning customers", under=True)],
        pic_end=P.pie(list(_pay.index), list(_pay.values), "Payment mix of the 30 orders", hole=True,
                      sub="Transfer is the biggest slice: keep transfers fast and reliable."),
        why=f"Three summaries, three departments: finance reads the payment mix, buyers read the category list "
            f"(Electronics {ng(R30[R30.Category == 'Electronics'].Sales.sum())}), marketing reads new vs returning "
            f"(new customers bring {ng(_cust30['New'])}).",
        mistake="Giving every manager the same table. Each department needs the summary that matches its decision.",
        tip="One raw table, many summaries: never copy-paste the raw data into a new sheet per department."),
    "1.1.8": dict(
        pic=P.cycle(["Ask", "Collect", "Clean", "Analyse", "Visualise", "Recommend"], "What a data analyst does",
                    centre="Better decisions"),
        why="Employers hire analysts to turn questions into evidence. Knowing the full cycle shows a learner where "
            "each later topic fits.",
        mistake="Thinking the job is only charts. Most of the time goes into asking the right question and cleaning data.",
        tip="When a manager asks for 'a report', first ask: 'What decision will you make with it?'"),
    "1.1.9": dict(
        pic=P.cards([("Data analyst", "What happened and why? Reports, dashboards, KPIs. Tools: Excel, SQL, Power BI."),
                     ("Data scientist", "What will happen? Models and forecasts. Tools: Python, statistics, machine learning."),
                     ("Business analyst", "What should change? Processes and requirements. Tools: interviews, process maps.")],
                    "Three roles, three questions", icons=["▦", "∿", "⚙"]),
        why="Learners often ask which career to aim for. All three use the same foundations taught in this course.",
        mistake="Treating the titles as fixed. In small companies one person often does all three jobs.",
        tip="Look at real job adverts: the tools listed tell you which role it really is."),
    "1.1.10": dict(
        pic=P.tree("Are sales slowing down?", [("Step 1", "Compare first half vs second half of the year"),
                                              ("Step 2", "Find the weakest month"),
                                              ("Step 3", "Check whether ad spend moved with sales")],
                   "Analytical thinking: break a big question into small ones"),
        why="Big questions feel impossible; small ones each have a formula. This habit is the core of every exercise.",
        mistake="Jumping to a conclusion from one number (one bad month) without checking the trend.",
        tip="Write the sub-questions down before opening Excel. Each one should be answerable with one formula."),
    "1.1.11": dict(
        pic=P.compare(("Vague", ["'Show me the sales'", "No time period", "No decision attached"]),
                      ("Sharp", ["'Which store needs extra staff for December?'", "Uses last December's data",
                                 "Leads to a staffing decision"]), "A good question is specific and leads to a decision"),
        why="A sharp question tells you which data, which columns and which period to use, saving hours of work.",
        mistake="Starting to analyse before agreeing the question with the person who asked.",
        tip="Use the checklist: Who decides? What decision? Which period? What would change their mind?"),
    "1.1.12": dict(
        pic=P.flow([("Business problem", "'Too many students are failing'"), ("Measurable question",
                     "How many scored below 50?"), ("Metric", "count and % of class"),
                    ("Answer", "3 students, 10%")], "Translate the problem into something you can count"),
        more=[mblk(U30x, "Faculty", [("Students", "Below50", "count", "int"), ("Below 50", "Below50", "sum", "int"),
                                     ("Avg total", "Total", "mean", "dec1")], caption="Summary: where are they?")],
        why=f"The faculty summary turns 'too many' into a target: {int(_fac.get('Law', 0))} of the 3 are in Law, so "
            "support can start there.",
        mistake="Accepting words like 'many', 'often' or 'too slow' without a number and a threshold.",
        tip="Ask 'compared with what?' A rate (10%) means more than a count (3) when classes differ in size."),
    "1.1.13": dict(
        pic=P.compare(("General knowledge", ["Excel, formulas, charts", "Works in any sector",
                                             "Tells you HOW to calculate"]),
                      ("Domain knowledge", ["How hospitals, banks, schools work", "Sector-specific",
                                            "Tells you what is NORMAL"]),
                      "You need both", tone="neutral", mid="+"),
        why="The number 21 days means nothing until someone who knows hospitals says whether it is normal for that "
            "diagnosis.",
        mistake="Flagging every big number as a problem. A fracture staying long is normal; malaria staying long is not.",
        tip="Spend ten minutes with someone who works in the sector before analysing their data."),
    "1.1.14": dict(
        pic=P.compare(("Assumption", ["'Lagos orders are always the biggest'", "Based on feeling", "Never checked"]),
                      ("Data", ["Lagos averages more", "but 6 of 17 Lagos orders are below average",
                                "Checked in one formula"]), "Test the belief before acting on it"),
        why="Decisions based on assumptions waste money: stock, staff or adverts go to the wrong place.",
        mistake="Using data only to confirm what you already believed. Look for the rows that disagree.",
        tip="Rephrase every 'always' or 'never' as a question and count the exceptions."),
}

X12 = {
    "1.2.1": dict(
        pic=P.flow([("Descriptive", "What happened?"), ("Diagnostic", "Why did it happen?"),
                    ("Predictive", "What might happen?"), ("Prescriptive", "What should we do?")],
                   "The four types of analytics: each builds on the one before"),
        more=[mblk(HOT30, "RoomType", [("Bookings", "Nights", "count", "int"), ("Nights", "Nights", "sum", "int"),
                                       ("Revenue", "Revenue", "sum", "naira")], caption="Summary 1: by room type",
                   sort="Revenue"),
              mblk(HOT30, "Channel", [("Bookings", "Nights", "count", "int"), ("Revenue", "Revenue", "sum", "naira")],
                   caption="Summary 2: by booking channel", sort="Revenue", under=True)],
        why=f"Descriptive summaries are the base of everything else: {_room.index[0]} rooms earn most and "
            f"{_chan.index[0]} brings the most revenue. You cannot explain or predict what you have not described.",
        mistake="Mixing cancelled and stayed bookings when describing revenue. Describe each status separately.",
        tip="A good description fits in three numbers: a total, an average and a rate."),
    "1.2.2": dict(
        pic=P.flow([("What happened?", "some students scored low"), ("Compare groups", "attendance below vs above 70%"),
                    ("Why?", "low attendance goes with low marks")], "Diagnostic: compare groups to find the cause"),
        more=[mblk(U30x, "AttendanceBand", [("Students", "Total", "count", "int"), ("Avg total", "Total", "mean", "dec1")],
                   caption="Summary 1: by attendance band"),
              mblk(U30x, "Faculty", [("Students", "Total", "count", "int"), ("Avg total", "Total", "mean", "dec1")],
                   caption="Summary 2: by faculty", under=True)],
        pic_end=P.bars(list(_att.index), [round(v, 1) for v in _att.values], "Average total by attendance band",
                       hl="Below 70%", fmt="dec1"),
        why="Diagnosis tells you what to fix. Without it, the school might change the exam instead of tackling "
            "attendance.",
        mistake="Treating a difference between groups as proof of cause. Weak students may also attend less for other reasons.",
        tip="Always compare at least two groups; a single average explains nothing."),
    "1.2.3": dict(
        pic=P.line([d.strftime("%b") for d in A.Y24.Month], list(A.Y24.Sales_m), "2024 monthly sales (₦ millions)",
                   marks={11: "December peak"}, ylabel="₦m"),
        why="Planning stock, staff and cash needs an estimate of next month. Prediction turns history into a plan.",
        mistake="Treating a prediction as a promise. It is a best guess that assumes the pattern continues.",
        tip="Always say the estimate AND the reason: 'about ₦X million, because sales rise about ₦Y million a month'."),
    "1.2.4": dict(
        pic=P.flow([("Rule", "stock below reorder level?"), ("Check", "Stock vs Reorder for each product"),
                    ("Action", "REORDER or OK"), ("Result", "no empty shelves")], "Prescriptive: data that says what to do"),
        why="Prescriptive analytics turns analysis into an action list that staff can follow without interpretation.",
        mistake="Writing a rule nobody can act on. 'Stock is low' is a description; 'Reorder 40 units today' is a prescription.",
        tip="Every prescriptive output should be a verb: reorder, call, review, approve."),
    "1.2.5": dict(
        pic=P.cards([("Descriptive", "How many loans defaulted?"), ("Diagnostic", "Which sector defaults most?"),
                     ("Predictive", "What default rate next quarter?"), ("Prescriptive", "Keep or tighten the policy?")],
                    "One loan book, four questions", icons=["1", "2", "3", "4"]),
        why="Real projects use all four types in a row. Seeing them on one dataset shows how they connect.",
        mistake="Skipping straight to prescription ('tighten lending') without describing and diagnosing first.",
        tip="Label each result in your report with its type; readers then know how certain it is."),
    "1.2.6": dict(
        why="The same four questions work in any sector; only the column names change. That makes the skills portable "
            "between jobs.",
        mistake="Thinking each sector needs different Excel skills. The formulas are identical; the domain knowledge differs.",
        tip="When you meet a new dataset, write one question of each type for it before starting."),
}

X13 = {
    "1.3.1": dict(
        pic=[P.cycle(["Define", "Collect", "Clean", "Transform", "Analyse", "Interpret", "Visualise", "Communicate"],
                     "The analytics process (module 1.3 follows it step by step)", centre="Objective"),
             P.compare(("Weak objective", ["'Look at the hospital data'"]),
                       ("Strong objective", ["'Find the ward with the longest average stay this quarter so the matron "
                                             "can plan beds'"]), "Step 1: define the objective")],
        why="A clear objective decides which data to collect and when you are finished. Without it analysis never ends.",
        mistake="Collecting all the data 'just in case' before deciding the question.",
        tip="A strong objective names the measure, the group, the period and who will use the answer."),
    "1.3.2": dict(
        pic=P.cards([("Forms and surveys", "typing errors, blanks"), ("POS / system exports", "format changes"),
                     ("PDF reports", "need extracting"), ("Databases", "need access rights"),
                     ("Spreadsheets from others", "hidden formulas, merged cells")], "Common data sources and their usual problems"),
        why="Knowing the source predicts the cleaning work. A PDF needs extraction; a form needs spelling checks.",
        mistake="Trusting a file because it came from 'the system'. Exports have errors too.",
        tip="Record where each file came from and when (a source line on the sheet)."),
    "1.3.3": dict(
        pic=P.compare(("Manual entry", ["Small data, typed by people", "Typing errors (extra zero, wrong code)",
                                        "Needs checks like MAX and COUNTIF"]),
                      ("Import", ["Large data from a file or system", "No retyping, fewer errors",
                                  "Can be refreshed next month"]), "Two ways data gets into Excel", tone="neutral"),
        why="One extra zero in a salary changes the payroll average. Quick checks catch such errors before reporting.",
        mistake="Assuming typed data is correct because it looks neat.",
        tip="After any manual entry, run MAX, MIN and COUNTBLANK on the key columns."),
    "1.3.4": dict(
        pic=P.path(["Data", "Get Data", "From File", "From Workbook / Text/CSV"], "Connect instead of copy",
                   result="A query that refreshes with one click"),
        why="Connected data updates itself; copied data goes stale and must be pasted again every month.",
        mistake="Opening the source file and copy-pasting each month: slow and easy to paste the wrong range.",
        tip="Keep monthly files in one folder with the same layout; Week 2 shows how to load the whole folder at once."),
    "1.3.5": dict(
        pic=P.before_after([["Name", "State"]] + [[r[0], r[1]] for r in A.MESSY.values.tolist()[:4]],
                           [["Name", "State"]] + [[" ".join(str(r[0]).split()).title(), str(r[1]).strip().title()]
                                                  for r in A.MESSY.values.tolist()[:4]],
                           [(i, j) for i in range(1, 5) for j in range(2)], [(i, j) for i in range(1, 5) for j in range(2)],
                           "Cleaning makes the same values look the same", mid="TRIM + PROPER"),
        why="Excel treats ' lagos' and 'Lagos' as different. Uncleaned data splits one group into many and gives wrong counts.",
        mistake="Cleaning by retyping. Use formulas or Power Query so the steps can be repeated on new data.",
        tip="Clean in a new column, check it, then paste values or load it; keep the original untouched."),
    "1.3.6": dict(
        pic=P.formula([("Sales = ", None), ("Qty", "how many"), (" × ", None), ("UnitPrice", "price each"),
                       (" × (1 − ", None), ("Discount", "share taken off"), (")", None)], "Transformation: build the column you need"),
        why="Raw exports rarely contain the measure you need; transformation creates it once, consistently, for every row.",
        mistake="Forgetting the brackets: Qty × Price × 1 − Discount subtracts the discount from the total instead of applying it.",
        tip="Test a new column on one row by hand before trusting the other rows."),
    "1.3.7": dict(
        pic=P.flow([("Question", "How long do patients stay?"), ("Function", "AVERAGE"), ("Number", "6.95 days")],
                   "Analysis: each question gets one formula and one number"),
        why="Analysis is where the question gets its numeric answer; everything before it prepares, everything after explains.",
        mistake="Calculating many numbers nobody asked for. Every number should answer a question from step 1.",
        tip="Put the question in words next to each formula; reviewers can then check you answered it."),
    "1.3.8": dict(
        pic=P.compare(("Number alone", ["'6.95'"]), ("Interpreted", ["'Patients stay about 2 days longer than our "
                                                                      "5-day target, mainly in Mahogany'"]),
                      "Interpretation adds meaning: compared with what, and so what?"),
        why="Managers act on meaning, not on decimals. Interpretation links the number to a target or comparison.",
        mistake="Reporting more decimals to sound precise. Round to what matters for the decision.",
        tip="Use the pattern: number + comparison + reason + so what."),
    "1.3.9": dict(
        why="People see a pattern in a chart in seconds that would take minutes to find in a table.",
        mistake="Choosing a chart before knowing the message. Decide what the reader should notice first.",
        tip="Write the chart title as the finding ('Rain peaks in June'), not as the topic ('Rainfall')."),
    "1.3.10": dict(
        pic=P.flow([("Finding", "Bodija sold 5.6× Garki"), ("Evidence", "₦3,310,450 vs ₦596,400"),
                    ("Recommendation", "Review Garki's stock and opening hours")], "Communicate: finding → evidence → action"),
        why="A finding nobody acts on is wasted work. The recommendation is what managers remember.",
        mistake="Ending with a chart and no recommendation, leaving the reader to guess what to do.",
        tip="Lead with the recommendation in the first sentence; put the evidence after it."),
    "1.3.11": dict(
        pic=P.flow([("Source rows", "add up the transactions"), ("Control figure", "the agent's paper total"),
                    ("Compare", "difference = 0?"), ("Report or investigate", "only report when it ties")],
                   "Accuracy check: reconcile before you report"),
        why="One unreconciled difference destroys trust in the whole report, even if everything else is right.",
        mistake="Reporting the system total without checking it against any other figure.",
        tip="Keep a small 'checks' area on every sheet with TRUE/FALSE tests that must all be TRUE."),
    "1.3.12": dict(
        pic=P.cards([("Short ranges", "a formula misses the last rows"), ("Text numbers", "SUM skips them silently"),
                     ("Blanks as zeros", "averages drop"), ("Duplicates", "totals inflate"),
                     ("Wrong period", "comparing different months")], "Five silent mistakes", icons=["↕", "Aa", "0", "⊞", "◷"]),
        why="These mistakes produce believable but wrong numbers, which are more dangerous than obvious errors.",
        mistake="Checking a formula only by looking at it. Check the result against a count or a hand calculation.",
        tip="Use whole-column table references (tTickets[Hours]) so new rows are never missed."),
}

X14 = {
    "1.4.1": dict(
        pic=P.formula([("AOV = ", None), ("total sales", "money in"), (" ÷ ", None), ("number of orders", "how many orders")],
                      "Average order value (AOV)"),
        more=[mblk(R40, "Customer", [("Orders", "Sales", "count", "int"), ("Sales", "Sales", "sum", "naira"),
                                     ("AOV", "Sales", "mean", "naira")], caption="Summary: AOV by customer type")],
        why=f"Retailers grow either by more orders or by bigger orders. Here new customers spend {ng(_aov['New'])} per "
            f"order and returning ones {ng(_aov['Returning'])}: a loyalty offer could aim to raise basket size.",
        mistake="Comparing total sales of two groups of different size. Compare AOV (a per-order figure) instead.",
        tip="Most retail KPIs are a total divided by a count; name both parts when you report one."),
    "1.4.2": dict(
        pic=P.cards([("Pass rate", "students passing ÷ students"), ("Attendance", "classes attended ÷ classes held"),
                     ("Average score", "mean total mark")], "Three education KPIs"),
        why="Universities are judged on results; attendance is the early warning that predicts them.",
        mistake="Reporting only the pass rate. A high pass rate can hide low attendance that will hurt next year.",
        tip="Pair every outcome KPI (pass rate) with a driver KPI (attendance)."),
    "1.4.3": dict(
        pic=P.cards([("ALOS", "total bed-days ÷ patients. Lower frees beds."),
                     ("Readmission rate", "patients back within 30 days ÷ patients. Lower means safer discharge.")],
                    "Two hospital KPIs that balance each other"),
        more=[mblk(H40x, "Ward", [("Patients", "LOS", "count", "int"), ("ALOS", "LOS", "mean", "dec2"),
                                  ("Readmission", "Readmit", "mean", "pct")], caption="Summary: both KPIs by ward")],
        why="Pushing ALOS down by discharging early can raise readmissions. Watching both by ward shows whether a ward "
            "is fast AND safe.",
        mistake="Celebrating a short ALOS without checking readmissions in the same ward.",
        tip="Report balancing KPIs side by side, never one without the other."),
    "1.4.4": dict(
        pic=P.compare(("Count view", ["Default rate = defaulted loans ÷ loans", "Treats every loan the same"]),
                      ("Money view", ["Money at risk = sum of defaulted amounts", "Big loans weigh more"]),
                      "Banks watch defaults two ways", tone="neutral"),
        why="A bank can survive many small defaults but not one huge one; the money view shows that risk.",
        mistake="Reporting the default rate alone; 10% of loans could be 2% or 40% of the money.",
        tip="Use COUNTIF for the rate and SUMIF for the money; report both together."),
    "1.4.5": dict(
        pic=P.formula([("On-time rate = ", None), ("finished within target", "COUNTIFS days ≤ target"), (" ÷ ", None),
                       ("all applications", "COUNTA")], "Public service KPI"),
        why="Citizens judge government by speed. A measured baseline lets an office set and track a realistic goal.",
        mistake="Measuring only completed applications and ignoring the ones still waiting.",
        tip="Publish the baseline before setting the target, so progress can be shown honestly."),
    "1.4.6": dict(
        pic=P.flow([("Impressions", "people who saw the ad"), ("Clicks", "people who clicked"), ("Leads", "people who "
                     "signed up"), ("Sales", "money earned")], "Marketing funnel: each stage has its own rate"),
        why="ROAS tells the marketing team which channel returns the most naira per naira spent.",
        mistake="Judging a campaign by clicks alone; clicks that never become sales cost money.",
        tip="Conversion rate = next stage ÷ this stage. Calculate it for each step to find the leak."),
    "1.4.7": dict(
        pic=P.formula([("Turnover = ", None), ("staff who left", "COUNTIF Status = Left"), (" ÷ ", None),
                       ("all staff", "COUNTA")], "People analytics: turnover"),
        more=[mblk(STAFFx, "Dept", [("Staff", "Left", "count", "int"), ("Left", "Left", "sum", "int"),
                                    ("Avg salary", "MonthlySalary", "mean", "naira")], caption="Summary: by department")],
        why=f"Turnover by department shows where to look first: Sales lost {int(_dept.loc['Sales', 'left'])} of "
            f"{int(_dept.loc['Sales', 'n'])} staff and pays the second-lowest average salary.",
        mistake="Publishing people data with names in a summary. Report by group, never by person.",
        tip="Compare leavers with stayers (salary, rating, grade) before guessing why people left."),
    "1.4.8": dict(
        pic=P.formula([("On-time rate = ", None), ("ActualMins ≤ PromisedMins", "COUNTIF on Status"), (" ÷ ", None),
                       ("deliveries", "COUNTA")], "Logistics KPI"),
        why="A broken delivery promise loses the customer. The on-time rate shows how often the promise holds.",
        mistake="Counting failed deliveries as 'not late'. Decide how each status is treated before calculating.",
        tip="Look at the rate by city and by rider; the overall rate hides where the problem is."),
    "1.4.9": dict(
        pic=P.formula([("=SUMPRODUCT(", None), ("GoldGperT", "grade of each sample"), (",", None),
                       ("Tonnes", "weight of each sample"), (")/SUM(", None), ("Tonnes", "total weight"), (")", None)],
                      "Weighted average: big samples count more"),
        why="Mining decisions involve millions of naira; a simple average can over- or under-state the gold in the ground.",
        mistake="Using AVERAGE when rows represent different sizes (tonnes, students per class, beds per ward).",
        tip="Whenever rows have different weights, ask: 'Should a big one count more?' If yes, use SUMPRODUCT ÷ SUM."),
    "1.4.10": dict(
        pic=P.bars(list(_kpi.Store), [round(v) for v in _kpi.PerStaff], "Sales per staff member by store",
                   hl=0, fmt="naira", horizontal=True),
        why="Choosing by the biggest total would put the machine where it helps least; per-staff sales show where "
            "staff are most stretched.",
        mistake="Ranking by totals when the units differ in size. Divide by staff, floor space or customers first.",
        tip="Before any 'which is best?' question, decide the fair per-unit measure."),
}

X15 = {
    "1.5.1": dict(
        pic=P.cards([("Store", "rows and columns of data"), ("Calculate", "formulas that update themselves"),
                     ("Summarise", "tables, PivotTables"), ("Show", "charts and dashboards")], "What Excel does",
                    icons=["▦", "=", "∑", "▮"]),
        why="Excel is the most common analytics tool in Nigerian offices; almost every analyst job expects it.",
        mistake="Typing results instead of formulas, which turns Excel into a paper notebook.",
        tip="If a number can be calculated from other cells, it should be a formula."),
    "1.5.2": dict(
        pic=P.cards([("2016 / 2019", "no XLOOKUP, FILTER, UNIQUE"), ("2021", "dynamic arrays, XLOOKUP (this course)"),
                     ("Microsoft 365", "everything in 2021 plus newer functions")], "Excel versions in short"),
        why="A formula that works in class can show #NAME? on an older office laptop; knowing the version explains it.",
        mistake="Sending a file with XLOOKUP to someone on Excel 2016 without warning them.",
        tip="File > Account > About Excel tells you the version in two clicks."),
    "1.5.3": dict(
        pic=P.cards([("Windows desktop", "everything, incl. Power Query and Power Pivot"),
                     ("Mac desktop", "most features; Power Pivot missing"), ("Excel for the web", "viewing, simple "
                     "formulas, sharing")], "Platforms"),
        why="Weeks 2 and 3 need Windows desktop features; learners should know early if their laptop can do them.",
        mistake="Assuming the web version can do everything the desktop version can.",
        tip="Use the web version for sharing and quick edits; do the analysis on desktop."),
    "1.5.4": dict(
        pic=P.cards([(".xlsx", "normal workbook"), (".xlsm", "with macros"), (".xls", "very old format"),
                     (".xlsb", "binary, large files"), (".csv", "plain text, one sheet, no formulas")], "File formats",
                    icons=["▦", "⚙", "◴", "⚡", "≡"]),
        why="Saving in the wrong format can silently delete formulas, formatting and extra sheets.",
        mistake="Saving a working file as CSV and losing every formula when it is closed.",
        tip="Work in .xlsx; export CSV only when another system asks for it."),
    "1.5.5": dict(
        pic=P.compare(("Bad names", ["Book1 (3).xlsx", "final_final2.xlsx", "data new.xlsx"]),
                      ("Good names", ["SuperMart_Sales_2025-01.xlsx", "Hospital_Admissions_Q1_v2.xlsx"]),
                      "A file name says what, which and when"),
        why="Clear names save time hunting for files and prevent sending the wrong version.",
        mistake="Overwriting the only copy of raw data while editing it.",
        tip="Use yyyy-mm-dd in file names so files sort in date order."),
    "1.5.6": dict(
        pic=P.cards([("AutoSave", "saves every few seconds (OneDrive/SharePoint files)"), ("AutoRecover", "rescue "
                     "copy after a crash or power cut"), ("Version history", "go back to an earlier copy")],
                    "Three safety nets", icons=["☁", "⟲", "◷"]),
        why="Power cuts are common; AutoRecover set to 5 minutes limits the damage to 5 minutes of work.",
        mistake="Relying on AutoRecover instead of saving. It is a rescue copy, not a backup.",
        tip="Press Ctrl+S out of habit after every important change."),
    "1.5.7": dict(
        pic=P.stack([("Title bar + Quick Access Toolbar", "file name, Save, Undo"), ("Ribbon", "tabs → groups → commands"),
                     ("Name Box + Formula bar", "where you are and what the cell holds"), ("Grid", "columns A, B, C… "
                     "and rows 1, 2, 3…"), ("Sheet tabs", "one workbook, many sheets"), ("Status bar", "quick sum, "
                     "average, count; zoom")], "The Excel window from top to bottom", pyramid=False),
        why="When everyone knows the names of the parts, instructions in class are followed without confusion.",
        mistake="Confusing the Name Box (address) with the Formula bar (content).",
        tip="Point at each part on the projector while naming it."),
    "1.5.8": dict(
        pic=P.tree("Ribbon", [("Tab", "Home, Insert, Data…"), ("Group", "e.g. Sort & Filter on the Data tab"),
                              ("Command", "e.g. Sort A→Z"), ("Gallery", "a picture list, e.g. Table Styles")],
                   "How the ribbon is organised"),
        why="Knowing the structure lets you find any command by asking 'which tab, which group?'",
        mistake="Hunting through every tab. Most data commands live on Data; most formatting on Home.",
        tip="Ctrl+F1 hides or shows the ribbon to give more room on a small laptop screen."),
    "1.5.9": dict(
        pic=P.path(["Alt", "H (Home)", "O (Format)", "I (AutoFit)"], "KeyTips: the keyboard path to a command",
                   result="Column width fits the content"),
        why="Keyboard paths are much faster than the mouse on repeated jobs.",
        mistake="Holding the keys down together. Press Alt, release, then press each letter in turn.",
        tip="Add your three most-used commands to the Quick Access Toolbar; they get Alt+1, Alt+2, Alt+3."),
    "1.5.10": dict(
        pic=P.path(["File", "Info", "Properties", "Title / Author / Tags"], "Backstage view", result="The file is "
                   "easier to find and trust"),
        why="Shared files with a title and author are easier to search for and to trust.",
        mistake="Sharing files that still carry personal information in their properties.",
        tip="File > Info > Check for Issues > Inspect Document removes hidden personal data before sharing."),
    "1.5.11": dict(
        pic=P.compare(("The cell shows", ["24"]), ("The formula bar shows", ["=12*2"]),
                      "The cell shows the result; the formula bar shows how it was made", tone="neutral", mid="≠"),
        why="When a number looks wrong, the formula bar shows whether it was typed or calculated, and from what.",
        mistake="Overtyping a formula cell with a number, which silently breaks the link to the data.",
        tip="Type a cell address in the Name Box and press Enter to jump straight to it."),
    "1.5.12": dict(
        pic=P.sheet([["", "A", "B", "C", "D"], ["1", "", "", "", ""], ["2", "", "", "", ""], ["3", "", "", "B3", ""]],
                    {(3, 3): "#FFF2A8"}, "A cell address = column letter + row number",
                    note="The active cell has a thick border; its address (here B3) appears in the Name Box."),
        why="Every formula points at cells by address; reading addresses fluently is the basis of all formulas.",
        mistake="Writing the row first (3B). The column letter always comes first.",
        tip="COLUMN() and ROW() tell you a cell's number when columns go past Z (AA, AB…)."),
    "1.5.13": dict(
        why="The status bar gives instant checks (sum, average, count) without writing a formula.",
        mistake="Reporting a status-bar figure; it disappears when you click elsewhere. Use a formula for anything kept.",
        tip="Right-click the status bar to add Minimum, Maximum and Numerical Count."),
    "1.5.14": dict(
        pic=P.cards([("Rows", "1,048,576"), ("Columns", "16,384 (A to XFD)"), ("Cells per sheet", "about 17 billion")],
                    "The size of one worksheet", icons=["↕", "↔", "▦"]),
        why="Excel can hold every dataset in this course; slow files are usually caused by formulas, not size.",
        mistake="Splitting data across many sheets because it 'looks big'. Keep one tidy table.",
        tip="Ctrl+Down and Ctrl+Right jump to the edge of the data, not of the sheet, when data is present."),
    "1.5.15": dict(
        pic=P.cards([("Ctrl + Arrow", "jump to the edge of the data"), ("Ctrl + Shift + Arrow", "select to the edge"),
                     ("Ctrl + Home / End", "first / last used cell"), ("Ctrl + Page Down", "next sheet")],
                    "Four navigation shortcuts", icons=["→", "⇥", "⇱", "⇟"]),
        why="On 10,000 rows, shortcuts take one second where scrolling takes a minute and invites mistakes.",
        mistake="Ctrl+Down stops early at a blank cell; it does not mean the data ends there.",
        tip="Practise one shortcut a day until it is automatic."),
    "1.5.16": dict(
        pic=P.flow([("Data", "raw, untouched"), ("Calculations", "formulas that read the data"),
                    ("Report", "summaries and charts")], "A clean workbook layout, left to right"),
        why="A predictable layout lets anyone open the file and know where to look and what not to touch.",
        mistake="Mixing raw data, workings and the final report on one sheet.",
        tip="Colour the tabs: grey for data, blue for calculations, green for reports."),
    "1.5.17": dict(
        pic=P.path(["File", "Options", "Customize Ribbon", "tick Developer"], "Show the Developer tab",
                   result="Form controls and macros available"),
        why="The Developer tab is needed later for form controls and macros.",
        mistake="Changing so many settings that the learner's Excel no longer matches the tutor's screen.",
        tip="Customize Ribbon > Reset > Reset all customizations puts the ribbon and Quick Access Toolbar back to normal. "
            "Other File > Options changes must be undone one by one, so note each one you make."),
}

X16 = {
    "1.6.1": dict(
        pic=P.cards([("Text", "left-aligned by default"), ("Numbers", "right-aligned by default"),
                     ("Dates", "right-aligned: a number underneath")], "Alignment tells you the type",
                    icons=["⇤", "⇥", "⇥"]),
        why="If a date or number sits on the left, Excel stored it as text and calculations will fail.",
        mistake="Typing dates as 03/04/2025 on a computer set to another date order, creating text or the wrong date.",
        tip="Type dates as yyyy-mm-dd; every Excel reads that the same way."),
    "1.6.2": dict(
        pic=P.cards([("Text", "names, codes"), ("Number", "amounts, counts"), ("Date / time", "numbers formatted as dates"),
                     ("Logical", "TRUE / FALSE"), ("Error", "#DIV/0!, #N/A…"), ("Blank", "nothing at all")],
                    "The six types of value", cols=3),
        why="SUM skips text, COUNT counts only numbers, AVERAGE ignores blanks: every function depends on the type.",
        mistake="Phone numbers or IDs stored as numbers lose their leading zero. Store codes as text.",
        tip="ISTEXT, ISNUMBER, ISBLANK and ISLOGICAL tell you the true type of any cell."),
    "1.6.3": dict(
        pic=P.cards([("F2", "edit inside the cell"), ("Ctrl + H", "replace a typo everywhere"),
                     ("Delete", "clear contents, keep formats"), ("Clear All", "remove contents and formats")],
                    "Edit, replace, clear", icons=["✎", "⇄", "⌫", "✖"]),
        why="A single misspelt city becomes a separate group in every later summary.",
        mistake="Replace All on a short word (e.g. 'Ib') changes it inside other words too.",
        tip="Tick 'Match entire cell contents' in Replace when fixing whole values."),
    "1.6.4": dict(
        pic=P.compare(("Hide", ["Data stays", "Formulas still use it", "Unhide any time"]),
                      ("Delete", ["Data is gone", "Formulas pointing at it show #REF!", "Only Undo brings it back"]),
                      "Hide vs delete", tone="goodbad"),
        why="Deleting a column that a formula uses breaks that formula; hiding does not.",
        mistake="Deleting columns 'to tidy up' before checking whether any formula refers to them.",
        tip="Select and Ctrl+0 hides a column; Ctrl+Shift+0 may be blocked by Windows, so use right-click > Unhide."),
    "1.6.5": dict(
        pic=P.compare(("Paste", ["Copies the formula", "Result changes when the source changes"]),
                      ("Paste Special > Values", ["Copies only the number", "Frozen: never changes"]),
                      "Paste vs Paste Values", tone="neutral"),
        why="Paste Values freezes a result before sending a file, so the reader cannot break or see the formulas.",
        mistake="Pasting values over your only working formulas.",
        tip="Ctrl+Alt+V opens Paste Special; then V and Enter pastes values."),
    "1.6.6": dict(
        pic=P.before_after([["Month", "InvoiceNo"], ["Jan", "INV-0001"], ["Feb", "INV-0002"]],
                           [["Month", "InvoiceNo"], ["Jan", "INV-0001"], ["Feb", "INV-0002"], ["Mar", "INV-0003"],
                            ["Apr", "INV-0004"], ["May", "INV-0005"]], None, [(3, 0), (3, 1), (4, 0), (4, 1), (5, 0), (5, 1)],
                           "AutoFill continues the pattern", labels=("Two examples", "Drag the fill handle"), mid="drag"),
        why="Series typed by hand get skipped or duplicated; AutoFill produces them without errors.",
        mistake="Dragging one number: Excel copies it instead of counting. Give two examples to set the step.",
        tip="Double-click the fill handle to fill down as far as the column next to it goes."),
    "1.6.7": dict(
        pic=P.before_after([["Name", "FirstName"], ["Adaeze Okafor", "Adaeze"], ["Babatunde Adeyemi", ""],
                            ["Chinedu Eze", ""]],
                           [["Name", "FirstName"], ["Adaeze Okafor", "Adaeze"], ["Babatunde Adeyemi", "Babatunde"],
                            ["Chinedu Eze", "Chinedu"]], [(2, 1), (3, 1)], [(2, 1), (3, 1)],
                           "Flash Fill copies your pattern", labels=("Type one example", "Ctrl+E"), mid="Ctrl+E"),
        why="Flash Fill splits and joins text in seconds without formulas.",
        mistake="Using Flash Fill on data that will change; the results do not update.",
        tip="Check a few odd rows (middle names, extra spaces); Flash Fill guesses and can guess wrong."),
    "1.6.8": dict(
        pic=P.compare(("What the cell holds", ["6300000", "0.185"]), ("What the format shows", ["6,300,000", "18.5%"]),
                      "Formatting changes the look, never the value", tone="neutral", mid="→"),
        why="Readers misread raw numbers; formats make sizes and rates obvious while calculations stay exact.",
        mistake="Typing '18.5%' as text or rounding the value itself instead of its display.",
        tip="Ctrl+Shift+1 = thousands separator, Ctrl+Shift+5 = percentage, Ctrl+Shift+3 = date."),
    "1.6.9": dict(
        pic=P.before_after([["CheckIn", "Rate", "Discount"], ["45658", "63000", "0.1"]],
                           [["CheckIn", "Rate", "Discount"], ["2025-01-01", "₦63,000", "10.0%"]], [(1, 0), (1, 1), (1, 2)],
                           [(1, 0), (1, 1), (1, 2)], "Same values, readable formats"),
        why="A reader should never have to decode a serial number or count zeros.",
        mistake="Changing the value to make it look right (typing 10 instead of 0.1 for 10%).",
        tip="Check the formula bar after formatting: the stored value must not have changed."),
    "1.6.10": dict(
        pic=P.compare(("Merge & Center", ["Looks tidy", "Breaks sorting, filtering, copying", "Selects wrong ranges"]),
                      ("Center Across Selection", ["Looks the same", "Cells stay separate",
                                                    "Sort and filter keep working"]), "The merge trap"),
        why="Merged cells are the most common reason a sort or filter refuses to work on a shared file.",
        mistake="Merging cells inside a data table.",
        tip="Ctrl+1 > Alignment > Horizontal: Center Across Selection."),
    "1.6.11": dict(
        pic=P.sheet([["Name", "Total", "Grade"], ["Ada", 72, "A"], ["Bola", 44, "F"], ["Chidi", 58, "C"],
                     ["Dayo", 39, "F"]], [(2, 1), (4, 1)], "Conditional formatting highlights the rule",
                    note="Rule: Total < 50 → red. The colours move by themselves when a mark changes."),
        why="Highlighting rules find problems instantly in long lists and keep finding them as data changes.",
        mistake="Colouring cells by hand; the colour stays even when the value is corrected.",
        tip="Home > Conditional Formatting > Manage Rules shows every rule on the sheet."),
    "1.6.12": dict(
        why="On long lists, a frozen header means you always know which column you are reading.",
        mistake="Freezing at the wrong cell. Excel freezes everything above and to the left of the selected cell.",
        tip="Select the cell below the header and to the right of the ID column, then Freeze Panes."),
    "1.6.13": dict(
        pic=P.path(["Page Layout", "Width: 1 page", "Print Titles", "Rows to repeat: header"], "Print a long table well",
                   result="Every page readable on its own"),
        why="Printed reports are still common in meetings; a table split across pages is hard to read.",
        mistake="Printing without preview and getting one column on a page by itself.",
        tip="Ctrl+P shows the preview; check page count before printing."),
    "1.6.14": dict(
        pic=P.cards([("Find & Replace", "fix a wrong code everywhere"), ("Go To Special", "select all blanks, errors "
                     "or formulas"), ("Data validation", "stop bad entries happening")], "Fix the data, then protect it",
                    icons=["⇄", "◎", "✓"]),
        why="Fixing errors once is not enough; validation stops the same errors coming back next week.",
        mistake="Adding validation after the bad data is already in; it does not check existing cells.",
        tip="Data > Data Validation > Circle Invalid Data marks existing bad entries."),
}

X18 = {
    "1.8.1": dict(
        pic=P.formula([("=", "starts every formula"), ("C5", "a cell reference"), ("*", "an operator"),
                       ("D5", "another reference")], "Formula anatomy", result="Qty × UnitPrice for one order"),
        why="Formulas recalculate when inputs change; that is what makes Excel better than a calculator.",
        mistake="Typing the numbers (=3*45000) instead of the cell addresses; the result no longer follows the data.",
        tip="Click the cells while building a formula instead of typing their addresses."),
    "1.8.2": dict(
        pic=P.formula([("=", None), ("SUM", "function name"), ("(", None), ("G5:G24", "argument: the range"), (")", None)],
                      "Function anatomy", result="Adds 20 bills in one step"),
        why="Functions do long or tricky calculations in a few characters and are hard to get wrong.",
        mistake="Leaving a space between the function name and the bracket, or forgetting the closing bracket.",
        tip="Type =SU and press Tab to accept the suggestion; Excel adds the opening bracket."),
    "1.8.3": dict(
        pic=P.compare(("Formula", ["=E5+E6+E7+…", "Any calculation you write", "Long and fragile"]),
                      ("Function", ["=SUM(E5:E14)", "A ready-made calculation", "Short, survives inserted rows"]),
                      "Same answer, different robustness", tone="neutral"),
        why="Functions keep working when rows are inserted inside the range; long + chains do not.",
        mistake="Thinking a formula and a function are rivals. Most formulas contain functions.",
        tip="If you type more than three + signs, use SUM."),
    "1.8.4": dict(
        pic=P.compare(("Without =", ["5+3", "Excel stores text"]), ("With =", ["=5+3", "Excel calculates 8"]),
                      "The equal sign switches calculation on"),
        why="A missing = is the most common beginner error; the cell silently shows text.",
        mistake="Starting with a space before = (' =5+3'), which also makes text.",
        tip="If a formula shows as text, check the cell is not formatted as Text, then re-enter it."),
    "1.8.5": dict(
        pic=P.stack([("Brackets ( )", "first"), ("Powers ^", "second"), ("× and ÷", "third, left to right"),
                     ("+ and −", "last, left to right")], "Order of operations", pyramid=False),
        why="Without brackets, the answer can be wrong but believable (VAT, discounts, averages).",
        mistake="=A1+B1/2 halves only B1. Write =(A1+B1)/2 to average two cells.",
        tip="When unsure, add brackets; they never hurt."),
    "1.8.6": dict(
        pic=P.compare(("Typed number", ["=45000-30000", "Wrong when the price changes"]),
                      ("Cell reference", ["=D5-E5", "Updates by itself"]), "Point at the data, don't copy it"),
        why="References keep results linked to the data, so one correction fixes every result.",
        mistake="Referring to the wrong row after sorting part of a table.",
        tip="Double-click a formula cell: each reference is coloured to match its box on the sheet."),
    "1.8.7": dict(
        pic=P.cards([("Relative D5", "moves when copied: D6, D7…"), ("Absolute $H$5", "never moves: always the VAT rate"),
                     ("Mixed $H5 / H$5", "column or row locked")], "Reference types (press F4 to cycle)",
                    icons=["⇣", "⚓", "⇢"]),
        why="One fixed setting (a VAT rate) used by many rows needs an absolute reference; otherwise copies point at blanks.",
        mistake="Copying =D5*H5 down and getting zeros because H5 moved to H6, H7…",
        tip="Put rates and settings in labelled cells and lock them with F4."),
    "1.8.8": dict(
        pic=P.cards([("+", "add"), ("−", "subtract"), ("*", "multiply"), ("/", "divide"), ("^", "power")],
                    "Arithmetic operators", icons=["+", "−", "×", "÷", "xⁿ"]),
        why="Most business measures (annual pay, margin, daily rate) are one operator applied to two columns.",
        mistake="Using x for multiply. Excel needs *.",
        tip="Annual = monthly * 12; daily rate = monthly / working days."),
    "1.8.9": dict(
        pic=P.cards([("SUM", "total"), ("AVERAGE", "mean"), ("MIN / MAX", "smallest / largest"),
                     ("COUNT", "how many numbers"), ("COUNTA", "how many non-empty")], "Core functions"),
        why="These five answer most first questions about any dataset: how much, typical, extremes, how many.",
        mistake="Using COUNT on a text column (it returns 0). Use COUNTA for text.",
        tip="Run all five on a new column as a quick health check."),
    "1.8.10": dict(
        pic=P.path(["Formulas", "Insert Function (fx)", "search 'average'", "fill the boxes"], "Insert Function",
                   result="Excel writes =AVERAGE(...)"),
        why="fx explains each argument, so learners can use functions they have never seen.",
        mistake="Closing the dialog before checking the preview result at the bottom.",
        tip="Shift+F3 opens Insert Function from the keyboard."),
    "1.8.11": dict(
        pic=P.path(["Click under the column", "Alt + =", "check the range", "Enter"], "AutoSum",
                   result="=SUM(...) of the column above"),
        why="AutoSum is the fastest route to a total and guesses the range for you.",
        mistake="Accepting AutoSum's guess when a blank cell stopped it early.",
        tip="The AutoSum arrow also offers Average, Count, Max and Min."),
    "1.8.12": dict(
        pic=P.cards([("#DIV/0!", "dividing by zero or a blank"), ("#VALUE!", "text where a number is needed"),
                     ("#NAME?", "misspelt function or missing quotes"), ("#REF!", "a referenced cell was deleted"),
                     ("#N/A", "lookup found no match")], "Read the error: it tells you the cause", cols=5),
        why="Every error code names its cause; reading it saves time guessing.",
        mistake="Hiding all errors with IFERROR before understanding them; real problems disappear.",
        tip="Click the warning icon next to an error cell for Excel's explanation."),
    "1.8.13": dict(
        why="One formula filled down guarantees every row is calculated the same way.",
        mistake="Editing one row's formula by hand, so that row silently follows a different rule.",
        tip="Ctrl+D fills the formula from the cell above into the selection."),
    "1.8.14": dict(
        pic=P.formula([("Rate = ", None), ("part", "margin · passes · occupied beds"), (" ÷ ", None),
                       ("whole", "price · students · beds")], "One pattern in three sectors"),
        why="Recognising 'part ÷ whole' lets learners compute KPIs in any sector without new skills.",
        mistake="Dividing the wrong way round (whole ÷ part), giving rates above 100%.",
        tip="Format the result as % immediately; a value above 100% is a warning sign."),
}

X17 = {
    "1.7.1": dict(
        pic=P.sheet([["StaffID", "Name", "Dept", "MonthlySalary"], ["ST001", "Adaeze Okafor", "IT", 450000],
                     ["ST002", "Bola Ade", "HR", 320000], ["ST003", "Chidi Obi", "Sales", 280000]],
                    good=[(2, j) for j in range(4)], title="A dataset: every row the same kind of thing",
                    note="One highlighted row = one staff member (a record). Each column = one fact about them (a variable)."),
        why="Every tool in Excel (sort, filter, tables, PivotTables) expects this regular shape.",
        mistake="Adding notes, totals or blank rows inside the dataset.",
        tip="Keep notes and totals outside the table, to the side or on another sheet."),
    "1.7.2": dict(
        why="Describing data as 'n records × k variables' tells anyone its size and shape at once.",
        mistake="Counting the header row as a record.",
        tip="ROWS(table) and COLUMNS(table) give the shape and update when the table grows."),
    "1.7.3": dict(
        pic=P.compare(("Normal range", ["Just cells", "Formulas must be extended by hand", "No name"]),
                      ("Excel table", ["Knows its size and headers", "Grows with new rows", "Has a name (tRent)"]),
                      "Range vs table", tone="neutral"),
        why="Tables remove a whole class of errors: ranges that are too short after new data is added.",
        mistake="Building reports on ranges like A2:F21 that miss next month's rows.",
        tip="Look for the Table Design tab: if it appears when you click inside, it is a table."),
    "1.7.4": dict(
        pic=P.path(["Click inside the data", "Ctrl + T", "tick 'My table has headers'", "OK"], "Make a table",
                   result="Banding, filters and Table Design tab"),
        why="Turning data into a table first makes every later step (formulas, PivotTables, charts) safer.",
        mistake="Leaving 'My table has headers' unticked, so Excel adds Column1, Column2 and treats headers as data.",
        tip="Rename the table straight away (Table Design > Table Name)."),
    "1.7.5": dict(
        why="A consistent style makes tables readable and recognisable across a workbook.",
        mistake="Thinking a style change alters the data. It is presentation only.",
        tip="Pick one light style for the whole workbook; dark styles print badly."),
    "1.7.6": dict(
        pic=P.formula([("=SUM(", None), ("tOrders", "table name"), ("[Sales]", "column name"), (")", None)],
                      "Structured reference: reads like a sentence"),
        why="Structured references never go stale: when 10 orders are added, the total includes them automatically.",
        mistake="Renaming a column header and forgetting that formulas update the name automatically (they do; don't retype them).",
        tip="Type tOrders[ and Excel lists the columns to choose from."),
    "1.7.7": dict(
        why="Sorting shows top and bottom performers instantly; in a table each row stays together.",
        mistake="Sorting one selected column only, which scrambles names against marks.",
        tip="Sort from the header filter arrow so Excel always sorts the whole table."),
    "1.7.8": dict(
        pic=P.compare(("SUM", ["Adds ALL rows", "Ignores the filter"]), ("SUBTOTAL(109, …)", ["Adds VISIBLE rows only",
                                                                                            "Follows the filter"]),
                      "Totals under a filter", tone="neutral"),
        why="Managers filter to one city and expect totals to follow; SUBTOTAL does, SUM does not.",
        mistake="Reading a SUM under a filtered list and reporting it as the filtered total.",
        tip="The table Total Row uses SUBTOTAL automatically."),
    "1.7.9": dict(
        pic=P.before_after([["TxnID", "Amount"], ["TX1001", "15,000"], ["TX1002", "8,500"], ["TX1001", "15,000"]],
                           [["TxnID", "Amount"], ["TX1001", "15,000"], ["TX1002", "8,500"]], [(3, 0), (3, 1)], None,
                           "Remove Duplicates keeps the first copy", mid="Remove Duplicates"),
        why="Duplicated rows inflate totals and counts; a repeated transaction looks like extra money.",
        mistake="Removing duplicates on the wrong columns, e.g. Amount only, deleting different transactions of the same value.",
        tip="Copy the raw data first, or work in Power Query, so removed rows can be checked."),
    "1.7.10": dict(
        why="Calculated columns fill themselves for every row, including rows added later.",
        mistake="Overwriting one cell of a calculated column, creating an inconsistent row (Excel flags it with a green triangle).",
        tip="Type the formula once in the first row; Excel offers to fill the whole column."),
    "1.7.11": dict(
        why="A named table explains itself in every formula; the Total Row gives answers without writing formulas.",
        mistake="Leaving default names like Table1, which say nothing in formulas.",
        tip="Name tables with a t prefix and a plural noun: tLoans, tOrders, tStaff."),
    "1.7.12": dict(
        pic=P.cards([("Auto-expand", "new rows included"), ("Readable formulas", "tFuel[PricePerLitre]"),
                     ("Calculated columns", "fill themselves"), ("Built-in filters + Total Row", "quick answers")],
                    "Why tables beat ranges", icons=["↓", "Aa", "ƒ", "∑"]),
        why="Reports built on tables update when data is added; reports on ranges silently go wrong.",
        mistake="Typing a new row with a blank row between it and the table; the table does not grow.",
        tip="Press Tab in the last cell of a table to start a new row."),
}

X19 = {
    "1.9.1": dict(
        pic=P.cards([("1", "One record per row"), ("2", "One variable per column"), ("3", "One value per cell"),
                     ("4", "One header row"), ("5", "No spacer rows or columns"), ("6", "ISO dates"),
                     ("7", "Blank ≠ zero"), ("8", "Raw data apart from reports"), ("9", "Controlled vocabulary"),
                     ("10", "Store calculations"), ("11", "No merged cells"), ("12", "Document everything")],
                    "The 12 tidy data laws (one topic each)", cols=6),
        why="Tidy data works with every Excel tool straight away; untidy data must be fixed before each analysis.",
        mistake="Designing sheets for printing (pretty) instead of for analysis (tidy).",
        tip="Keep a tidy data sheet and build any pretty report from it."),
    "1.9.2": dict(
        pic=P.before_after([["Student 1", "Total 1", "Student 2", "Total 2"], ["Ada", 72, "Bola", 58]],
                           [["Name", "Total"], ["Ada", 72], ["Bola", 58]], [(1, 2), (1, 3)], [(2, 0), (2, 1)],
                           "Law 1: one record per row"),
        why="Functions, sorting and filters work down columns; two records per row breaks all of them.",
        mistake="Placing two months or two people side by side to 'save space'.",
        tip="If a header has a number at the end (Total 1, Total 2), the data is probably not tidy."),
    "1.9.3": dict(
        pic=P.before_after([["Market", "Jan", "Feb"], ["Wuse", "18,000", "19,500"]],
                           [["Month", "Market", "Price"], ["Jan", "Wuse", "18,000"], ["Feb", "Wuse", "19,500"]],
                           [(0, 1), (0, 2)], [(1, 0), (2, 0)], "Law 2: one variable per column (wide → long)"),
        why="Long data lets one formula or PivotTable handle any month; wide data needs a new formula per column.",
        mistake="Adding a new column every month, so every formula and chart must be edited.",
        tip="Power Query's Unpivot (Week 2) turns wide tables long in one click."),
    "1.9.4": dict(
        pic=P.before_after([["Location"], ["Ikeja, Lagos"]], [["Store", "City"], ["Ikeja", "Lagos"]], [(1, 0)],
                           [(1, 0), (1, 1)], "Law 3: one value per cell", mid="Text to Columns"),
        why="Combined values cannot be filtered or counted by each part.",
        mistake="Splitting on a space when some values contain spaces (Port Harcourt). Split on the comma.",
        tip="TEXTBEFORE / TEXTAFTER or Text to Columns split by a delimiter."),
    "1.9.5": dict(
        pic=P.before_after([["Zone", "Sales", "Sales"], ["", "Q1", "Q2"]], [["Zone", "Sales_Q1", "Sales_Q2"]],
                           [(1, 1), (1, 2)], [(0, 1), (0, 2)], "Law 4: one header row"),
        why="Tables, filters and PivotTables read only one header row; a second one becomes data.",
        mistake="Using merged 'group' headers above the real headers.",
        tip="Combine the two header lines into one name with an underscore (Sales_Q1)."),
    "1.9.6": dict(
        pic=P.sheet([["BookingID", "Nights"], ["HB-001", 3], ["HB-002", 2], ["", ""], ["HB-003", 4]], [(3, 0), (3, 1)],
                    "Law 5: a blank row cuts the data in two",
                    note="Ctrl+T, sorting and Ctrl+Down all stop at the blank row; everything below it is missed."),
        why="Spacer rows make tools select only part of the data, so totals silently miss rows.",
        mistake="Adding blank rows between groups to make the sheet easier to read.",
        tip="Use formatting (a border or band colour) for visual separation instead of blank rows."),
    "1.9.7": dict(
        pic=P.compare(("Ambiguous", ["03/04/2025", "3 April or March 4?"]), ("ISO", ["2025-04-03", "Year-month-day, one meaning"]),
                      "Law 6: ISO dates"),
        why="Mixed date orders silently put events in the wrong month.",
        mistake="Accepting dates that sit on the left of the cell: they are text, not dates.",
        tip="ISNUMBER on a date cell must be TRUE; otherwise it is text."),
    "1.9.8": dict(
        pic=P.compare(("Blank", ["Means unknown", "AVERAGE skips it", "Honest average"]),
                      ("Zero", ["Means measured as zero", "AVERAGE counts it", "Average dragged down"]),
                      "Law 7: blank vs zero", tone="goodbad"),
        why="Typing 0 for 'unknown' makes customers, students or patients look worse than they are.",
        mistake="Filling blanks with 0 to 'complete' the table.",
        tip="If a value is unknown, leave it blank and report how many are missing (COUNTBLANK)."),
    "1.9.9": dict(
        pic=P.flow([("Raw data sheet", "pasted or loaded, never edited"), ("Calculations", "formulas read the raw data"),
                    ("Report sheet", "summaries and charts only")], "Law 8: keep raw data apart from reports"),
        why="Next month, paste new data into the raw sheet and every report updates without rebuilding.",
        mistake="Sorting or deleting rows in the raw data to make a report look right.",
        tip="Protect the raw sheet once loaded so nobody edits it by accident."),
    "1.9.10": dict(
        pic=P.before_after([["Zone"], ["South-West"], ["SW"], ["South West"], ["south-west"]],
                           [["Zone"], ["South-West"], ["South-West"], ["South-West"], ["South-West"]],
                           [(2, 0), (3, 0), (4, 0)], [(2, 0), (3, 0), (4, 0)], "Law 9: one spelling per category",
                           mid="Replace + validation list"),
        why="Four spellings mean four groups in every filter, PivotTable and chart, so totals split.",
        mistake="Fixing spellings once without adding a validation list, so they creep back.",
        tip="Keep the allowed values in a small list table and point the validation at it."),
    "1.9.11": dict(
        pic=P.compare(("Typed result", ["Total: 425", "Goes stale when a row changes"]),
                      ("Formula", ["=SUM(tMoMo[Fee])", "Always current"]), "Law 10: store calculations, not typed results"),
        why="A typed total looks right until someone corrects a row; then the report quietly disagrees with the data.",
        mistake="Copying a total from a calculator into the sheet.",
        tip="If a number in a report can be calculated, it must be a formula."),
    "1.9.12": dict(
        pic=P.compare(("Merged cells", ["Break sort, filter, copy", "Hide which column is which"]),
                      ("Data dictionary", ["Column · meaning · type · source", "Anyone can use the file next year"]),
                      "Laws 11 and 12: no merges, document everything", tone="badgood", mid="&"),
        why="Documentation keeps a file usable after its author leaves; merges make it unusable today.",
        mistake="Keeping the meaning of columns only in your head.",
        tip="Add a 'README' sheet with the data dictionary and the source of each table."),
}

KEY = {
    "1.1": ["Data is recorded facts; information is data processed to answer a question.",
            "The same raw data can be summarised in several ways; each summary answers a different question.",
            "Analytics runs from a question to a decision: ask, collect, clean, analyse, share, decide.",
            "A first summary tells you WHAT happened; a second summary often tells you WHY (1.1.5: fractures in Mahogany).",
            "Turn vague problems into measurable questions with a number and a threshold.",
            "Domain knowledge tells you what is normal; test assumptions with data before acting."],
    "1.2": ["Descriptive: what happened. Diagnostic: why. Predictive: what next. Prescriptive: what to do.",
            "Each type builds on the one before; you cannot explain what you have not described.",
            "Diagnosis compares groups; prediction assumes the pattern continues; prescription ends in an action verb.",
            "The four types work in any sector: only the column names change."],
    "1.3": ["Define → collect → clean → transform → analyse → interpret → visualise → communicate.",
            "A strong objective names the measure, the group, the period and the user of the answer.",
            "Clean with repeatable steps, never by retyping; keep the original data untouched.",
            "Interpretation = number + comparison + reason + so what.",
            "Reconcile totals before reporting; silent mistakes (short ranges, text numbers, duplicates) look believable."],
    "1.4": ["Most KPIs are a part divided by a whole, or a total divided by a count.",
            "Pair balancing KPIs: ALOS with readmission, pass rate with attendance, default rate with money at risk.",
            "Compare groups fairly: per order, per staff member, per tonne.",
            "Use a weighted average when rows represent different sizes."],
    "1.5": ["Excel stores, calculates, summarises and shows data; formulas keep results live.",
            "Know your version and platform: XLOOKUP needs 2021; Power Query needs Windows desktop.",
            "Work in .xlsx; CSV keeps values only.",
            "Name files with what, which and when (yyyy-mm-dd); turn on AutoRecover.",
            "The cell shows the result; the formula bar shows how it was made."],
    "1.6": ["Alignment hints at the type: text left, numbers and dates right.",
            "Formatting changes the look, never the stored value.",
            "Hide rather than delete when formulas might depend on a column.",
            "Paste Values freezes results; Flash Fill is fast but static.",
            "Avoid merged cells; use Center Across Selection. Validation stops bad entries returning."],
    "1.7": ["A dataset is records (rows) × variables (columns).",
            "Ctrl+T turns a range into a table that grows, names itself and fills calculated columns.",
            "Structured references (tOrders[Sales]) never go stale.",
            "SUBTOTAL(109, …) follows filters; SUM does not.",
            "Remove duplicates carefully, on the columns that define a duplicate."],
    "1.8": ["Every formula starts with =; functions are ready-made calculations inside formulas.",
            "Brackets decide the order of operations.",
            "Point at cells, never type numbers that live in the data.",
            "F4 locks references: $H$5 stays put when copied.",
            "Error codes name their cause: #DIV/0!, #VALUE!, #NAME?, #REF!, #N/A."],
    "1.9": ["Tidy data: one record per row, one variable per column, one value per cell, one header row.",
            "No spacer rows, ISO dates, blank means unknown (not zero).",
            "Keep raw data apart from reports; reports point at the raw data.",
            "Control vocabulary with validation lists; store calculations, not typed results.",
            "No merged cells, and document every column."],
}
