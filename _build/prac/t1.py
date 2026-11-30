"""Week 1 explanation text: for every topic the CONCEPT (term + meaning), THE DATA (what the table is and why it is
there) and the CONCLUSION / IN PRACTICE line that links the result back to the concept.

{a0}, {a1} ... are filled with the calculated answer of task 0, 1 ... when the workbook is built, so a number quoted in
a conclusion always matches the cells. Other numbers are computed here from the same DataFrames."""
import w1 as W
from w1 import ng, n0, p1

H = W.H40
_ward = H.groupby("Ward").LOS.agg(["count", "mean", "sum"])
_r30 = W.RETAIL.head(30)
_pay = _r30.groupby("Payment").Sales.sum().sort_values(ascending=False)
_tomj = W._jan[W._jan.Item == "Tomatoes (basket)"].sort_values("Price")
_else = W.R60[W.R60.City != "Lagos"].Sales.mean()
_lag_small = int((W._lag.Sales < _else).sum())
_dx = H.groupby("Diagnosis").LOS.agg(["mean", "max"])

T11 = {
    "1.1.1": dict(
        concept=("Data", "raw facts recorded about something that happened: a sale, a patient, a delivery. Data has no "
                 "meaning or purpose attached yet; it is only the record."),
        about="25 sales orders exactly as SuperMart's tills recorded them. One row = one order; each column is one fact "
              "about that order (when, where, what, how many, how much).",
        link="The table holds {a0} orders and {a1} sales figures, but it answers no question on its own. Which store sells "
             "most? Is January good or bad? You cannot tell by looking. That is what makes it DATA: facts waiting to be "
             "processed."),
    "1.1.2": dict(
        concept=("Information", "data that has been processed (sorted, counted, totalled, compared) so that it answers a "
                 "question for someone."),
        about="Left: 60 raw orders (data). Right: the same 60 orders added up by store (information). Nothing new was "
              "collected; the right table is only the left table processed.",
        link="The 60 orders total {a0}. The summary turns them into 8 lines that answer 'which store sells most?' at a "
             "glance. The SUMIF check for Lekki ({a1}) proves each summary line comes straight from the raw rows: "
             "information is data with processing and a question added."),
    "1.1.3": dict(
        concept=[("Data vs information", "data is WHAT was recorded; information is WHAT IT MEANS for a question. The "
                  "difference is three things: processing, context and purpose."),
                 ("Same source, two views", "both come from the same rows. Information never contains facts that the "
                  "data did not have.")],
        about="Left: 60 raw orders, one row per sale (data). Right: total sales per category (information).",
        link="From 60 rows nobody can see a pattern. The short summary shows that Electronics alone brings {a0}, "
             "{a1} of all sales. That single sentence is information: it can drive a decision such as where to put "
             "stock and staff."),
    "1.1.4": dict(
        concept=("Data analytics", "the process of inspecting, cleaning, summarising and interpreting data to answer a "
                 "question and support a decision."),
        about="Left: 40 April deliveries from QuickDrop Logistics (raw data). Right: late deliveries counted per city "
              "(summary). The chart shows the summary.",
        link="{a0} of 40 deliveries were late, and the summary shows where they happen. The decision 'which city "
             "needs more riders?' is now answered by evidence instead of opinion. Raw rows → summary → chart → decision "
             "is the whole analytics process in miniature."),
    "1.1.5": dict(
        concept=("Why we analyse data", "to answer a real question with evidence, spot problems early and decide better "
                 "than guessing. Analysis turns a pile of records into a fact you can act on."),
        about="Left: 40 raw admissions at Mercyland Hospital, one row per patient (data). Right: the same 40 rows reduced "
              "to one line per ward: patients, average length of stay (LOS) and total bed-days (information). The "
              "question: do Mahogany (surgical) patients stay longer than average?",
        link=(f"The raw list cannot answer the question. The summary can: Mahogany patients stay {{a1}} days against {{a0}} "
              f"for the whole hospital, almost twice as long. Mahogany has only {int(_ward.loc['Mahogany', 'count'])} of "
              f"the 40 patients but uses {int(_ward.loc['Mahogany', 'sum'])} of the {int(H.LOS.sum())} bed-days. So the "
              "hospital should plan beds and nurses for Mahogany on longer stays, not on the overall average. That is "
              "why we analyse data: a question, the data, a summary, and a decision you can defend.")),
    "1.1.6": dict(
        concept=("Everyday analytics", "we analyse data all the time without calling it that: comparing prices, checking "
                 "traffic before leaving home, choosing the shortest queue."),
        about="January market prices for five food items in five markets across Nigeria (20 price records).",
        link=(f"A basket of tomatoes costs {{a0}} in {_tomj.Market.iloc[0]} and {{a1}} in {_tomj.Market.iloc[-1]}, a "
              f"difference of {ng(_tomj.Price.iloc[-1] - _tomj.Price.iloc[0])}. A trader who buys 10 baskets saves "
              f"{ng(10 * (_tomj.Price.iloc[-1] - _tomj.Price.iloc[0]))} just by comparing. That is analytics: a "
              "question, data and a comparison.")),
    "1.1.7": dict(
        concept=("Analytics in organisations", "businesses, hospitals, schools and governments track sales, stock, "
                 "customers and costs so that decisions (what to buy, where to spend, what to stop) rest on facts."),
        about="Left: 30 SuperMart orders with the payment method (raw data). Right: sales totalled by payment method "
              "(summary). The question: is it still worth paying for card machines?",
        link=(f"Transfers bring in {{a0}}, {{a1}} of sales, the biggest method. Card brings only "
              f"{ng(_pay['Card'])} ({_pay['Card'] / _pay.sum():.0%}). Management can now discuss reducing card machines "
              "with numbers in front of them, which is exactly what analytics is for in an organisation.")),
    "1.1.8": dict(
        concept=("Data analyst", "the person who turns a business question into numbers and a clear answer. The cycle: "
                 "ASK the question, COLLECT the data, CLEAN it, ANALYSE it, SHARE the answer."),
        link="Every topic on this sheet followed that cycle: 1.1.5 asked about Mahogany stays, used admission records, "
             "summarised them by ward and shared one sentence the hospital can act on."),
    "1.1.9": dict(
        concept=[("Data analyst", "explains what happened and why (Excel, SQL, Power BI)."),
                 ("Data scientist", "predicts what will happen (Python, R, machine learning)."),
                 ("Business analyst", "designs how a process should work (workshops, process maps, requirements).")],
        link="At SuperMart: the data analyst reports that transfers are 47% of sales; the data scientist forecasts next "
             "quarter's sales; the business analyst redesigns the checkout process around transfers."),
    "1.1.10": dict(
        concept=("Analytical thinking", "breaking a big, vague question into small steps that can each be checked with "
                 "data."),
        about="SuperMart's 12 monthly sales totals for 2024 (₦ millions) and advertising spend.",
        link="'Are our sales slowing down?' was too big to answer at once. In three small steps: first half {a0}, second "
             "half {a1}, change {a2}. Sales are not slowing; they grew. Each step could be checked on its own, which is "
             "the point of analytical thinking."),
    "1.1.11": dict(
        concept=("Asking the right questions", "before touching data, agree who needs the answer, what decision it "
                 "supports, what time period counts and what success looks like."),
        link="'Show me the sales' is not a question. 'Which store should get extra staff for the December rush, based on "
             "last December's sales?' is: it names the decision, the period and the measure."),
    "1.1.12": dict(
        concept=("Business problem → analytical question", "a business problem is a complaint ('too many students are "
                 "failing'). An analytical question is measurable ('what % of students scored below 50?')."),
        about="30 students from one university: attendance, continuous assessment (CA), exam, total out of 100 and grade.",
        link="Measured, the problem is {a0} students, {a1} of the class. Now the school can judge whether that is "
             "'too many' against a target, and can test causes (for example attendance) the same way."),
    "1.1.13": dict(
        concept=[("General knowledge", "what anyone knows (a hospital stay is usually days, not months)."),
                 ("Domain knowledge", "what someone who works in the field knows: what is normal and what is a red "
                  "flag.")],
        about="40 hospital admissions with diagnosis and length of stay (LOS) in days.",
        link=(f"The longest stay is {{a0}} days. Is that a problem? Domain knowledge says it depends: fractures average "
              f"{{a1}} days, hypertension {{a2}}. A {int(_dx.loc['Fracture', 'max'])}-day fracture stay is normal; the "
              "same stay for hypertension would need a question. Numbers need domain knowledge to be read correctly.")),
    "1.1.14": dict(
        concept=("Data-driven decision", "a decision based on checked evidence rather than an assumption, habit or the "
                 "loudest opinion."),
        about="60 SuperMart orders with store, city, zone, category and sales value.",
        link=(f"Lagos orders do average more: {{a0}} against {{a1}} elsewhere. But 'always the biggest' is false: "
              f"{_lag_small} of the {len(W._lag)} Lagos orders are smaller than the average order elsewhere. The data "
              "supports a weaker, more accurate statement, which is what checking assumptions is for.")),
}

_lr = W._lag_rain.set_index("Month").RainfallMm
_ss = W._ss

T12 = {
    "1.2.1": dict(
        concept=("Descriptive analytics", "summarises the past to say WHAT HAPPENED: totals, averages, counts, "
                 "percentages. It is the first and most common type of analysis."),
        about="30 bookings at the Atlantic Pearl Hotel: check-in date, room type, booking channel, nights, nightly rate, "
              "status and revenue.",
        link="Three numbers describe the month: {a0} in room revenue, {a1:dec1} nights per booking on average and {a2} "
             "cancellations. None of them says WHY or WHAT NEXT; that is the job of the other three types."),
    "1.2.2": dict(
        concept=("Diagnostic analytics", "looks for WHY IT HAPPENED by comparing groups (high vs low, before vs after, "
                 "this branch vs that branch)."),
        about="30 students with attendance (as a %), continuous assessment, exam, total and grade.",
        link="Students with attendance below 70% average {a0:dec1}; those at 70% or more average {a1:dec1}. Low "
             "attendance is a likely reason for weaker results. It is evidence, not proof: other causes could be checked "
             "the same way."),
    "1.2.3": dict(
        concept=("Predictive analytics", "uses a pattern in past data to estimate WHAT MIGHT HAPPEN next. The simplest "
                 "method: continue the trend."),
        about="SuperMart's 2024 monthly sales (₦ millions) and advertising spend. The chart shows the trend.",
        link="Sales rose by about {a0:dec2} million a month in 2024, so January 2025 is estimated at {a1:dec1} million. "
             "The estimate is only as good as the pattern: December's festive jump makes it optimistic, which is "
             "why predictions are always given with a caution."),
    "1.2.4": dict(
        concept=("Prescriptive analytics", "recommends WHAT SHOULD BE DONE. It turns a number into an action, usually with "
                 "a rule (IF this, THEN do that)."),
        about="SuperMart's 12 products with stock on hand, daily sales, supplier lead time (days) and the reorder level "
              "(daily sales × lead days).",
        link="The rule 'reorder when stock is below the reorder level' says {a0} for the Android phone and {a2} of the "
             "12 products need reordering now. The output is not a number to admire; it is a to-do list. That is what "
             "makes it prescriptive."),
    "1.2.5": dict(
        concept=("The four types together", "descriptive (what happened) → diagnostic (why) → predictive (what next) → "
                 "prescriptive (what to do). Each answer feeds the next question."),
        about="30 loans from a microfinance bank: branch, sector, amount, tenor, interest rate and status (Active, "
              "Repaid, Default).",
        link="Descriptive: {a0} loans defaulted. Diagnostic: manufacturing defaults at {a1}, worse than the book as a "
             "whole. Predictive: about {a2:dec0} of the next 100 loans may default. Prescriptive: the rate is below the "
             "15% trigger, so the action is '{a3}'. One dataset, four questions, one decision."),
    "1.2.6": dict(
        concept=("Same four types, any sector", "the four questions work on any dataset; only the subject changes."),
        about="Three small extracts: 15 retail orders (store, category, sales), 15 students (faculty, attendance, total) "
              "and 15 patients (ward, diagnosis, stay).",
        link="Descriptive answers: retail sales {a0}, average student total {a1}, average stay {a2} days. Next, say the "
             "other three aloud. Retail: why does one store sell more? what will next month sell? which store gets more "
             "stock? University and hospital follow the same pattern."),
}

T13 = {
    "1.3.1": dict(
        concept=("Objective", "one measurable sentence that says what the analysis must find, for whom and for what "
                 "period. Every later step is checked against it."),
        link="Weak: 'look at the hospital data'. Strong: 'Find the ward with the longest average stay this quarter so "
             "the matron can plan staff.' The strong version tells you which data, which calculation and when you are "
             "finished."),
    "1.3.2": dict(
        concept=("Data source", "where the data comes from: till/POS exports, forms, databases, web pages and PDFs, "
                 "sensors and apps."),
        link="Each source has typical problems: forms have typing errors, PDFs need extracting, POS exports change "
             "format. Knowing the source tells you what to check first."),
    "1.3.3": dict(
        concept=[("Manual data entry", "typing data by hand. It is slow and error-prone (extra zeros, wrong scale, typos)."),
                 ("Data import", "bringing data in from a file or system. Fewer typing errors, but it still needs checking.")],
        about="15 staff records typed in by hand. Two typing errors are tinted red: a salary with an extra zero and a "
              "rating of 7 on a 1-5 scale.",
        link="MAX finds a salary of {a0}, ten times a normal salary: an extra zero. COUNTIF finds {a1} rating above 5. "
             "Two quick formulas catch what the eye misses, which is why typed data is always checked before use."),
    "1.3.4": dict(
        concept=("Connecting to data", "Excel can read data directly from files, folders and databases (Data > Get "
                 "Data) instead of copying and pasting it."),
        link="A connection can be refreshed: next month's file loads with one click and no retyping. Week 2 (Power "
             "Query) covers this fully."),
    "1.3.5": dict(
        concept=("Data cleaning", "fixing problems in the data (extra spaces, inconsistent capitals, mixed formats) "
                 "before analysing it, so that the same thing is always written the same way."),
        about="12 rows from a registration form export: names and states with stray spaces and odd capitals, phone "
              "numbers typed in different formats.",
        link="After cleaning: '{a0}', '{a1}', '{a2}'. Without cleaning, ' lagos' and 'Lagos' would count as two "
             "different states and totals would be wrong. Cleaning comes before analysis for that reason."),
    "1.3.6": dict(
        concept=("Data transformation", "adding or reshaping columns so that the data can answer the question, for "
                 "example calculating Sales from Qty, UnitPrice and Discount."),
        about="15 orders with quantity, unit price and discount but no Sales column.",
        link="Sales = Qty × UnitPrice × (1 − Discount) gives {a0} for the first order and {a1} for the third. The raw "
             "export could not answer 'how much did we sell?' until this column existed."),
    "1.3.7": dict(
        concept=("Data analysis", "calculating the numbers that answer the objective: totals, averages, rates, "
                 "comparisons."),
        about="40 hospital admissions: ward, diagnosis, length of stay, bill, payer and whether the patient was "
              "readmitted.",
        link="Three questions, three numbers: patients stay {a0:dec1} days on average, the hospital billed {a1} and "
             "{a2} of patients came back. Each number answers a question asked in advance, not a number found by "
             "accident."),
    "1.3.8": dict(
        concept=("Interpretation", "saying what a number MEANS in plain words, usually by comparing it with a target, "
                 "a past value or another group."),
        about="The same 40 admissions (ward, diagnosis, stay). The hospital's target is a 5-day average stay.",
        link="'6.95' means nothing alone. Interpreted: 'Patients stay {a0:dec1} days longer than our 5-day target, and "
             "{a1} of 40 patients were over target.' The comparison turns the number into a message."),
    "1.3.9": dict(
        concept=("Data visualisation", "showing data as a picture (chart) so that the pattern is seen in seconds "
                 "instead of read row by row."),
        about="Lagos monthly rainfall, maximum temperature and humidity for one year. The chart shows rainfall only.",
        link=(f"The table needs reading; the chart is seen at once: rain peaks in June ({_lr['Jun']} mm), dips in "
              f"August ({_lr['Aug']} mm, the 'August break') and rises again in September ({_lr['Sep']} mm). Choose a "
              "chart when the message is a pattern.")),
    "1.3.10": dict(
        concept=("Communicating findings", "a finding is reported as FINDING + EVIDENCE + ACTION, in that order, in "
                 "plain words."),
        link=(f"'{_ss.index[0]} sold {ng(_ss.iloc[0])}, more than {_ss.iloc[0] / _ss.iloc[-1]:.0f}× {_ss.index[-1]} "
              f"({ng(_ss.iloc[-1])}) [finding + evidence]. Review {_ss.index[-1]}'s stock range and opening hours "
              "[action].' A manager can act on that sentence without opening the workbook.")),
    "1.3.11": dict(
        concept=("Data accuracy", "the data and the reported numbers agree with what really happened. The quickest "
                 "check: recalculate a total from the raw rows and compare."),
        about=f"Left: 20 mobile-money transactions from one agent. Right: the total the agent wrote on paper "
              f"({ng(W._reported)}).",
        link="The transactions add up to {a0}, {a1} more than the paper summary, so the check says {a2}. Someone must "
             "find the missing transactions before the report goes out. Never report a total you have not "
             "recalculated."),
    "1.3.12": dict(
        concept=("Common analysis mistakes", "typed totals, ranges that miss rows, averaging averages, and treating "
                 "blanks as zero."),
        about="20 IT help-desk tickets. The last ticket is easy to miss, and some tickets have a blank "
              "HoursToResolve (still open).",
        link="The short range counts {a0} tickets; the full column counts {a1}. One missed row is a silent error. "
             "AVERAGE skips the blank hours and gives {a2:dec1}; treating blanks as 0 would make resolution look "
             "faster than it is."),
}

T14 = {
    "1.4.1": dict(
        concept=[("KPI (key performance indicator)", "one number that shows how well something is going against a goal. "
                  "Every sector has its own."),
                 ("Average order value (AOV)", "retail KPI: total sales ÷ number of orders.")],
        about="40 SuperMart orders with store, category, quantity, sales and whether the customer is New or Returning.",
        link="AOV across all orders is {a0}; returning customers average {a1}, less per order. A loyal customer is not "
             "automatically a big spender: the KPI shows SuperMart where to aim promotions (for example bundles for "
             "returning customers)."),
    "1.4.2": dict(
        concept=("Education KPIs", "pass rate (share of students scoring 50 or more out of 100) and average attendance."),
        about="30 students with faculty, department, level, attendance (%), total score and grade.",
        link="The pass rate is {a0} but average attendance is only {a1}. A good pass rate can hide a problem: the "
             "university would watch attendance before it shows up in results (topic 1.2.2 showed the link)."),
    "1.4.3": dict(
        concept=[("Average length of stay (ALOS)", "hospital KPI: the average number of days a patient stays."),
                 ("Readmission rate", "share of patients who come back after discharge, a sign of care quality.")],
        about="40 admissions with admit and discharge dates, ward, length of stay (LOS) and readmission flag.",
        link="ALOS is {a0:dec1} days and {a1} of patients were readmitted. Together they balance each other: "
             "discharging patients faster improves ALOS, but if readmissions then rise, care got worse, not better."),
    "1.4.4": dict(
        concept=[("Default rate", "share of loans not being repaid (by count)."),
                 ("Money at risk", "the value of the defaulted loans (by naira).")],
        about="30 loans with branch, sector, amount, interest rate and status.",
        link="{a0} of loans are in default, holding {a1}. A bank watches both: a few large defaults can hurt more "
             "than many small ones, so count and value are reported side by side."),
    "1.4.5": dict(
        concept=("On-time rate", "public-sector KPI: share of applications finished within their target days. It "
                 "measures service to citizens, not profit."),
        about="30 permit applications with office, type, target days, days actually taken, completion flag and channel.",
        link="Only {a0} of 30 applications ({a1}) were finished on time. The office now has a baseline: it can set a "
             "goal, then use the same data to find which office or type is slowest."),
    "1.4.6": dict(
        concept=[("Conversion rate", "marketing KPI: leads ÷ clicks, how many interested people took the next step."),
                 ("Return on ad spend (ROAS)", "sales ÷ spend: naira of sales for every ₦1 of advertising.")],
        about="8 advertising campaigns with channel, spend, impressions, clicks, leads and sales.",
        link="Instagram converts {a0} of clicks into leads, and overall every ₦1 of advertising brought ₦{a1:dec2} of "
             "sales. ROAS above 1 means the campaigns paid for themselves; comparing ROAS by campaign shows where to move "
             "the budget."),
    "1.4.7": dict(
        concept=("People analytics", "using staff data (headcount, turnover, pay, ratings) to make HR decisions. "
                 "Turnover = leavers ÷ headcount."),
        about="30 staff records with department, grade, hire date, monthly salary, rating and status (Active or Left).",
        link="Turnover is {a0}: about one in six staff left. The average active salary is {a1}. Next questions: are "
             "leavers paid less than stayers? Are they from one department? HR can test both with the same table."),
    "1.4.8": dict(
        concept=("On-time delivery rate", "logistics KPI: share of deliveries arriving within the promised time."),
        about="40 deliveries with rider, city, distance, promised minutes, actual minutes and status.",
        link="Only {a0} of deliveries were on time, over an average trip of {a1:dec1} km. Half the promises are broken, "
             "which tells the company either to add riders or to promise more realistic times."),
    "1.4.9": dict(
        concept=[("Grade", "mining KPI: grams of gold per tonne of rock (g/t)."),
                 ("Weighted average", "an average where bigger items count more. Here each sample is weighted by its "
                  "tonnes.")],
        about="20 rock samples from two pits: borehole, depth, gold grade and tonnes represented by each sample.",
        link="The simple average says {a0:dec2} g/t; weighted by tonnes it is {a1:dec2} g/t. The richer samples "
             "represent more rock, so the simple average undervalues the deposit. In any sector, average a rate with "
             "weights when the items are different sizes."),
    "1.4.10": dict(
        concept=("Data-driven decision", "choosing by the measure that matches the goal, not by the most obvious "
                 "number."),
        about="SuperMart's 8 stores with city, total sales, number of staff and floor area.",
        link="Bodija has the biggest total, but each Bodija staff member handles {a0}; at Ogui it is {a1}. A "
             "self-checkout machine saves staff time, so it goes where staff are busiest per head: Ogui. The right "
             "measure changed the answer."),
}

T15 = {
    "1.5.1": dict(
        concept=("Microsoft Excel", "a spreadsheet program: a grid of cells that holds data, formulas that calculate "
                 "from the data, and charts that show it."),
        link="The answer {a0} came from a formula, not typing: change 25 to 30 and it updates. That live calculation is "
             "what separates a spreadsheet from a table in a document."),
    "1.5.2": dict(
        concept=("Excel version", "Excel 2016, 2019, 2021 and Microsoft 365 differ in which functions they have. This "
                 "course uses Excel 2021 (it has XLOOKUP, FILTER, UNIQUE and SORT)."),
        link="If a learner's file shows #NAME? on XLOOKUP, their Excel is older than 2021; this check explains it in "
             "seconds."),
    "1.5.3": dict(
        concept=("Platform", "where Excel runs: Windows desktop (every feature), Mac (no Power Pivot) or the web (lighter, "
                 "in a browser)."),
        link="Power Query and Power Pivot lessons in Weeks 2 and 3 need Windows desktop; reading and simple formulas work "
             "anywhere."),
    "1.5.4": dict(
        concept=("File format", "how a workbook is stored. .xlsx: formulas and formatting, no macros. .xlsm: also macros. "
                 ".xlsb: compact binary. .xls: the old 2003 format. .csv: values only, one sheet."),
        link="Saving as CSV keeps the numbers but loses formulas, formatting and extra sheets. Use .xlsx for work and CSV "
             "only to pass data to another system."),
    "1.5.5": dict(
        concept=("Saving safely", "save early with a clear name and folder: Ctrl+N new, Ctrl+O open, Ctrl+S save, F12 Save "
                 "As."),
        link="A name like 'SuperMart_Sales_2025-01.xlsx' says what, which and when. 'Book1 (3).xlsx' says nothing."),
    "1.5.6": dict(
        concept=[("AutoSave", "saves every change automatically (files on OneDrive/SharePoint)."),
                 ("AutoRecover", "keeps a recovery copy every few minutes in case Excel crashes."),
                 ("Version history", "earlier saved versions you can reopen.")],
        link="With AutoRecover at 5 minutes, a power cut costs at most 5 minutes of work."),
    "1.5.7": dict(
        concept=("Window anatomy", "the parts of the screen: title bar, ribbon, Name Box, formula bar, grid, sheet tabs, "
                 "status bar."),
        link="Naming the parts lets the class follow instructions like 'look at the formula bar' without confusion."),
    "1.5.8": dict(
        concept=("Ribbon", "the command area at the top. Tabs (Home, Insert, Data) hold groups; groups hold commands."),
        link="Knowing that sorting lives on Data > Sort & Filter means you can find any command by thinking 'which tab, "
             "which group?'."),
    "1.5.9": dict(
        concept=[("Quick Access Toolbar", "a small bar for the commands you use most, always visible."),
                 ("KeyTips", "letters that appear when you press Alt, so every command has a keyboard route.")],
        link="Alt, H, O, I autofits a column without touching the mouse: faster for repeated work."),
    "1.5.10": dict(
        concept=("Backstage view", "the File menu: open, save, print, share and the workbook's properties (title, "
                 "author, dates)."),
        link="Filling in Title and Author makes a shared file easier to find and trust."),
    "1.5.11": dict(
        concept=[("Name Box", "shows the address of the selected cell; type an address there to jump to it."),
                 ("Formula bar", "shows what is really in the cell: the formula, not the result.")],
        link="The cell shows {a0}; the formula bar shows =12*2. When a number looks wrong, the formula bar tells you "
             "how it was made."),
    "1.5.12": dict(
        concept=[("Cell address", "column letter + row number: C5 is column C, row 5."),
                 ("Active cell", "the selected cell, outlined in green; whatever you type goes there.")],
        link="Column H is column {a0} and D7 is in row {a1}. Every formula in this course points at cells by address, so "
             "reading addresses quickly matters."),
    "1.5.13": dict(
        concept=("Status bar", "the strip at the bottom that shows the Sum, Average and Count of whatever is selected, "
                 "with no formula."),
        about="20 rental listings with area, type, bedrooms, furnishing, distance to the business district and annual rent.",
        link="Selecting the rents gives the sum and average instantly. Use the status bar for a quick check; use a formula "
             "when the number must stay in the sheet."),
    "1.5.14": dict(
        concept=("Worksheet grid", "1,048,576 rows × 16,384 columns (A to XFD) on every sheet."),
        link="That is {a0} cells per sheet: room for any dataset in this course. Big data problems are usually about "
             "speed and tidiness, not running out of rows."),
    "1.5.15": dict(
        concept=("Keyboard navigation", "Ctrl+Arrow jumps to the edge of the data; Ctrl+Shift+Arrow selects to the edge; "
                 "Ctrl+Home goes to A1."),
        about="50 mobile-money transactions: long enough that scrolling is slow, which is the point.",
        link="Ctrl+Down lands on the last of the 50 rows in one key press. On a 10,000-row file the difference between "
             "scrolling and jumping is minutes."),
    "1.5.16": dict(
        concept=("Workbook structure", "a workbook is a file; worksheets are the tabs inside it. Insert, rename, colour "
                 "and order them so the file explains itself."),
        link="A common layout: Data, Calculations, Report tabs, in that order, with clear names."),
    "1.5.17": dict(
        concept=("Customising Excel", "File > Options changes defaults (font, sheets per workbook) and which ribbon tabs "
                 "are shown."),
        link="Showing the Developer tab is needed later for form controls; everything else is personal preference."),
}

T16 = {
    "1.6.1": dict(
        concept=[("Text, numbers and dates", "the three things you type most. Numbers align right, text aligns left."),
                 ("A real date", "Excel stores a date as a number (days since 1900) and only displays it as a date. Type "
                  "it as yyyy-mm-dd so Excel recognises it.")],
        about="10 hotel bookings that mix all three: a text ID, a check-in date, a room type and two numbers.",
        link="ISNUMBER says {a0} for the check-in: underneath it is a number, so Excel can subtract dates and count "
             "nights. ISTEXT says {a1} for the booking ID. If a date were stored as text, every date calculation on it "
             "would fail."),
    "1.6.2": dict(
        concept=("Data type", "what kind of value a cell holds. Excel has six: number, text, date/time (a number "
                 "underneath), logical (TRUE/FALSE), error and blank."),
        about="10 staff records chosen so that each column is a different type: name (text), hire date (date), salary "
              "(number), confirmed (TRUE/FALSE) and notes (mostly blank).",
        link="The four IS... checks answer {a0}, {a1}, {a2}, {a3}. Every function treats types differently (SUM skips "
             "text, COUNT counts numbers only), so knowing the type explains most surprising results."),
    "1.6.3": dict(
        concept=[("Edit (F2)", "changes part of a cell's content."),
                 ("Replace", "typing over a cell replaces everything in it."),
                 ("Clear (Delete)", "removes the content but keeps the formatting.")],
        about="12 customer records. Two city names are misspelt and one area needs clearing.",
        link="One typo in a city splits it into two groups in every later summary. Fixing data at the source is the "
             "first, simplest form of cleaning."),
    "1.6.4": dict(
        concept=("Rows and columns", "insert, delete, hide and resize them to organise the sheet. Hiding keeps the data; "
                 "deleting removes it."),
        about="15 rental listings, wide enough that hiding a column and resizing another makes a visible difference.",
        link="Hide a column you do not need to see; delete only what is truly wrong. Hidden data still feeds formulas, "
             "deleted data does not."),
    "1.6.5": dict(
        concept=[("Copy / cut / paste", "duplicate or move cells."),
                 ("Paste Special > Values", "pastes the result of a formula as a fixed number, with no formula behind "
                  "it.")],
        about="12 order lines with quantity and unit price.",
        link="The yellow cell holds a formula that shows {a0}; the pasted copy holds only the number. Paste values when "
             "you want to freeze a result (for example a month-end figure) so later changes cannot alter it."),
    "1.6.6": dict(
        concept=("AutoFill", "Excel continues a pattern (months, quarters, dates, codes, steps) from one or two examples "
                 "when you drag the fill handle."),
        about="Two example rows, one per pattern type: months, quarters, weekly dates, invoice numbers and a step of 5.",
        link="Two rows of examples become as many rows as you need, with no typing errors. Here a small table is enough "
             "because the pattern is the lesson."),
    "1.6.7": dict(
        concept=("Flash Fill (Ctrl+E)", "type one example of the result you want and Excel copies the pattern down the "
                 "column."),
        about="15 students with full names and matric numbers; FirstName and MatricYear are empty except for the first "
              "example.",
        link="One example fills 15 rows. Flash Fill is quick but static: if a name changes, it does not update, so use "
             "formulas when the data will change."),
    "1.6.8": dict(
        concept=("Number format (Ctrl+1)", "changes how a value LOOKS (commas, %, decimals), never the value itself."),
        about="12 loans with amounts and interest rates shown unformatted.",
        link="After formatting, the amount reads 6,300,000 and the rate reads as a %, but the cell still holds {a0}. "
             "Formatting is for readers; formulas always use the real value."),
    "1.6.9": dict(
        concept=("Formats for dates, money and percentages", "a date serial number, a plain rate and a decimal discount "
                 "become readable once formatted."),
        about="12 hotel bookings whose CheckIn shows as serial numbers and whose Rate and Discount are unformatted.",
        link="Same values, better looks: 45718 becomes a date, 63000 becomes ₦63,000, 0.1 becomes 10.0%. A reader "
             "should never have to guess what a number means."),
    "1.6.10": dict(
        concept=[("Alignment and Wrap Text", "control where text sits and let long headers wrap."),
                 ("The merge trap", "merged cells break sorting, filtering and copying. Center Across Selection looks "
                  "the same without merging.")],
        about="10 staff records with long headers that need a title above them.",
        link="The title looks centred but no cells are merged, so the list can still be sorted and filtered. Use merge "
             "only on reports that will never be sorted."),
    "1.6.11": dict(
        concept=[("Cell styles and themes", "ready-made, consistent formatting."),
                 ("Conditional formatting", "formatting that changes with the value, e.g. red when a total is below "
                  "50.")],
        about="25 students with CA, exam, total and grade.",
        link="The failing totals turn red without anyone searching for them, and they update if a mark changes. "
             "Conditional formatting points the eye at the exceptions."),
    "1.6.12": dict(
        concept=[("Freeze Panes", "keeps header rows (and left columns) visible while you scroll."),
                 ("Split", "divides the window into panes you scroll separately.")],
        about="40 support tickets: long enough that the header scrolls off the screen.",
        link="With the header frozen, ticket 40 still shows which column is Priority and which is CSAT. On long lists "
             "this prevents reading the wrong column."),
    "1.6.13": dict(
        concept=("Page setup", "decides how a sheet prints: fit to width, orientation and header rows repeated on every "
                 "page."),
        about="40 deliveries with 10 columns: too wide and too long for one page by default.",
        link="Fit to 1 page wide and repeat the header: every printed page is readable on its own."),
    "1.6.14": dict(
        concept=[("Find & Replace (Ctrl+H)", "changes every match at once."),
                 ("Go To Special", "selects cells by type, e.g. all blanks."),
                 ("Data validation", "limits what can be typed, e.g. a drop-down list.")],
        about="14 market vendors whose zones were typed as codes (SW, SE…), with 2 zones left blank.",
        link="Replace fixes the codes, Go To Special finds the blanks, validation stops the problem coming back. Fix the "
             "data, then protect it."),
}

T17 = {
    "1.7.1": dict(
        concept=("Formula", "an instruction that starts with = and calculates a result from values or cells, e.g. "
                 "=C5*D5."),
        about="10 order lines with quantity and unit price.",
        link="=Qty × UnitPrice gives {a0} for the first order. Change the quantity and the result follows, because the "
             "formula points at the cells instead of a typed number."),
    "1.7.2": dict(
        concept=("Function", "a ready-made formula with a name and brackets that does a common job: =SUM(range), "
                 "=AVERAGE(range)."),
        about="20 household electricity bills from different distribution companies (Discos).",
        link="One short function adds 20 bills: {a0}. Writing =G5+G6+... for 20 cells would be long and easy to get "
             "wrong."),
    "1.7.3": dict(
        concept=("Formula vs function", "every function is used inside a formula, but not every formula uses a "
                 "function. =A1+A2+A3 is a formula; =SUM(A1:A3) uses a function."),
        about="10 hotel bookings with revenue.",
        link="Both give {a0} and {a1}: the same answer. The function is shorter and keeps working when rows are "
             "inserted inside the range, so prefer functions for anything longer than a few cells."),
    "1.7.4": dict(
        concept=("The equal sign", "= tells Excel 'calculate this'. Without it Excel stores what you typed as text."),
        link="=5+3 shows {a0}; 5+3 without = stays as the text '5+3'. A missing = is one of the most common beginner "
             "errors."),
    "1.7.5": dict(
        concept=("Order of operations (BODMAS)", "Excel calculates Brackets first, then powers (^), then × and ÷, then "
                 "+ and −."),
        link="=2+3*4 gives {a0} but =(2+3)*4 gives {a1}. Same numbers, different answers: brackets decide the order, so "
             "use them whenever there is doubt."),
    "1.7.6": dict(
        concept=("Cell reference", "using a cell's address (D5) in a formula instead of typing its value, so the "
                 "result updates when the value changes."),
        about="SuperMart's 12 products with unit price and unit cost.",
        link="Profit per unit = price − cost = {a0}. Change the price and the profit changes by itself. A typed number "
             "would silently go out of date."),
    "1.7.7": dict(
        concept=[("Relative reference (D5)", "moves when the formula is copied."),
                 ("Absolute reference ($H$5)", "stays fixed. F4 adds the $ signs."),
                 ("Mixed ($H5 or H$5)", "fixes only the column or only the row.")],
        about="Left: 12 products with unit price. Right: one settings cell holding the VAT rate (7.5%).",
        link="VAT on the first product is {a0}; copied to the fifth it is {a1}. The price reference moved row by row; "
             "the $-locked rate did not. One rate cell feeds every product, so a VAT change is one edit."),
    "1.7.8": dict(
        concept=("Arithmetic formulas", "+ − × ÷ with cell references cover most everyday business calculations."),
        about="Payroll for 12 staff: monthly salary and bonus %.",
        link="Annual salary {a0}, bonus {a1}, difference between two salaries {a2}, daily rate {a3}. Four operators "
             "answer four payroll questions."),
    "1.7.9": dict(
        concept=("Core functions", "SUM, AVERAGE, MIN, MAX, COUNT, COUNTA. COUNT counts numbers only; COUNTA counts any "
                 "non-empty cell."),
        about="24 months of rainfall, temperature and humidity: 12 for Lagos and 12 for Kano.",
        link="Average {a0:dec1} mm, driest month {a1} mm (Kano's dry season), wettest {a2} mm, {a3} rainfall numbers "
             "and {a4} city labels. Five functions give a full first description of any number column."),
    "1.7.10": dict(
        concept=("Insert Function (fx)", "a dialog that finds a function by description and explains each argument "
                 "box."),
        about="20 farms with state, crop, hectares, fertiliser, rainfall, workers and yield.",
        link="fx builds =AVERAGE(...) on the yield column for you. Use it whenever you do not remember a function's "
             "arguments."),
    "1.7.11": dict(
        concept=("AutoSum (Alt+=)", "inserts SUM for the numbers above; its drop-down gives AVERAGE, COUNT, MAX and "
                 "MIN."),
        about="The same 20 electricity bills as 1.7.2.",
        link="Alt+= gives the bill total in one key press; COUNTA confirms {a0} meters. AutoSum is the fastest way to a "
             "first check of any column."),
    "1.7.12": dict(
        concept=("Formula errors", "#DIV/0! (divide by zero), #VALUE! (text where a number is needed), #NAME? (unknown "
                 "function name). Each error tells you its cause."),
        about="10 deliveries. One has 0 minutes recorded and one has 'n/a' typed in the minutes column.",
        link="A clean row gives {a0:dec1} km/h. The 0-minute row gives {a1}, the text row gives {a2}, and the typo SUMM "
             "gives {a3}. Read the error, find the cell, fix the data."),
    "1.7.13": dict(
        concept=("Copying formulas", "write the formula once and copy it down; relative references adjust for each "
                 "row."),
        about="15 orders with an empty Sales column.",
        link="One formula, {a0} for the first row, then a double-click fills all 15. The same formula on every row "
             "means the same rule on every row."),
    "1.7.14": dict(
        concept=("Same tools, any sector", "the same few formulas answer questions in retail, education and health."),
        about="Three small tables: SuperMart products (price and cost), 15 student totals and today's beds per ward.",
        link="Retail margin {a0}, pass rate {a1}, bed occupancy {a2}. Three sectors, the same pattern: a part divided "
             "by a whole."),
}

T18 = {
    "1.8.1": dict(
        concept=("Dataset", "a rectangle of related data: one header row, one record per row, one fact per column, no "
                 "gaps."),
        about="SuperMart's staff register: 20 staff, 11 columns. Look at its shape, not its numbers.",
        link="Every row is the same kind of thing (a staff member) and every column holds one kind of fact. That "
             "regular shape is what lets Excel sort, filter, total and summarise it."),
    "1.8.2": dict(
        concept=[("Record", "one row: everything known about ONE item (here, one staff member)."),
                 ("Variable", "one column: ONE fact recorded for every item (here, e.g. Dept or Salary).")],
        about="The same staff register: 20 records × 11 variables.",
        link="ROWS counts {a0} records and COLUMNS counts {a1} variables. When someone asks 'how big is the data?', "
             "answer in records × variables."),
    "1.8.3": dict(
        concept=[("Normal range", "cells that happen to sit together; Excel does not know they belong together."),
                 ("Excel table", "a named, structured block: banded rows, filter buttons, automatic growth and column "
                  "names usable in formulas.")],
        about="Left: 10 rental listings as a normal range. Right: the same 10 rows as an Excel table.",
        link="Same data, different behaviour: only the table knows its own size and column names. Topics 1.8.4-1.8.12 "
             "show what that buys you."),
    "1.8.4": dict(
        concept=("Ctrl+T", "turns the range around the selected cell into an Excel table in one step."),
        about="25 hotel bookings as a normal range, ready to convert.",
        link="One shortcut gives banding, filters and a Table Design tab. Make it a habit: data first goes into a "
             "table."),
    "1.8.5": dict(
        concept=("Table styles", "the table's look (colours, banding, bold first column) is changed from Table Design "
                 "without touching the data."),
        about="20 farms already stored as a table.",
        link="Style is presentation only; the values and formulas stay the same."),
    "1.8.6": dict(
        concept=("Structured reference", "a formula that uses the table and column name, e.g. tOrders[Sales], instead of "
                 "a cell range like G5:G34."),
        about="30 orders stored as an Excel table named tOrders.",
        link="=SUM(tOrders[Sales]) gives {a0} and reads like a sentence. Electronics alone is {a3}. If 10 more orders "
             "are added, every one of these formulas includes them automatically."),
    "1.8.7": dict(
        concept=("Sorting", "reorders the rows by one or more columns (A-Z, largest to smallest). Whole rows move "
                 "together."),
        about="20 students with faculty, total and grade.",
        link="Sorted by total, the top and bottom students are visible at once. Because the data is a table, each name "
             "stays with its own mark."),
    "1.8.8": dict(
        concept=[("Filtering", "hides the rows that do not match, without deleting anything."),
                 ("SUBTOTAL(109, ...)", "a SUM that counts only the visible rows.")],
        about="40 deliveries in a table named tFilter, with city, distance, fee and status.",
        link="Unfiltered, SUBTOTAL shows {a0}; filter to Ibadan and it drops to Ibadan's fees only. SUM would keep "
             "showing the full total, so use SUBTOTAL under filtered lists."),
    "1.8.9": dict(
        concept=("Duplicate", "the same record appearing more than once. It inflates every count and total."),
        about="18 mobile-money transactions in a table named tDup. The last three rows repeat earlier transactions.",
        link="Before cleaning the total is {a0}; after Remove Duplicates, 15 unique transactions remain and the "
             "total falls. Reporting the first number would overstate the agent's business."),
    "1.8.10": dict(
        concept=[("Auto-expansion", "a table grows when you type directly below or beside it."),
                 ("Calculated column", "a formula typed once in a table column fills the whole column.")],
        about="SuperMart's 12 products with price and cost, stored as a table.",
        link="One Margin formula fills 12 rows and also fills row 13 when a new product is added. No copying, no "
             "forgotten rows."),
    "1.8.11": dict(
        concept=[("Table name", "a meaningful name (tLoans) used in formulas and lookups."),
                 ("Total Row", "a built-in last row with Sum, Average, Count and so on per column.")],
        about="20 loans stored as a table.",
        link="tLoans tells any reader what the table holds, and the Total Row gives the loan book's value without "
             "writing a formula."),
    "1.8.12": dict(
        concept=("Why tables", "formulas, charts and PivotTables built on a table include new rows automatically; on a "
                 "normal range they do not."),
        about="Petrol prices per litre for 12 state-months, stored as a table named tGrow.",
        link="The average is {a0:dec1} now. Add a Kano row under the table and the average changes with no edit. On a "
             "normal range the formula would silently ignore the new row."),
}

_true_sw = int(W._vsw) + 4
T19 = {
    "1.9.1": dict(
        concept=("Tidy data", "every row is a record, every column is a variable, every cell holds one value. The 12 "
                 "laws on this sheet all protect that shape."),
        link="Tidy data works with sorting, filters, tables, formulas and PivotTables without extra effort; untidy data "
             "needs fixing first."),
    "1.9.2": dict(
        concept=("Law 1: one record per row", "each row describes exactly one thing."),
        about="Left: 20 students squeezed two per row (untidy). Right: the same students one per row (tidy).",
        link="From the tidy table one AVERAGE gives {a0:dec1}. From the untidy one you would need to combine two "
             "columns first, and you could not sort students by total at all."),
    "1.9.3": dict(
        concept=("Law 2: one variable per column", "a column holds one kind of fact. Months spread across columns "
                 "(wide) hide the variable 'Month'."),
        about="Tomato basket prices in five markets. Left: wide, one column per month (untidy). Right: long, one Month "
              "column and one Price column (tidy).",
        link="From the tidy table, AVERAGEIF on Month gives April's average ({a0}) and works for any month by changing "
             "one word. The wide table needs a different formula for every month."),
    "1.9.4": dict(
        concept=("Law 3: atomic values", "one value per cell. 'Ikeja, Lagos' holds two values (store and city)."),
        about="10 rows where Location holds 'Store, City' and Contact holds 'Name (Dept)'.",
        link="Split, the first location becomes '{a0}' and '{a1}'. Now you can filter by city or count by store; "
             "while combined, you could do neither."),
    "1.9.5": dict(
        concept=("Law 4: one header row", "exactly one row of column names. Two header rows (Sales / Q1) confuse tables, "
                 "filters and PivotTables."),
        about="Left: zone sales with two header rows (untidy). Right: the same data with one combined header row "
              "(tidy).",
        link="Ctrl+T on the left treats 'Q1' and 'Q2' as data. One header row (Sales_Q1, Sales_Q2) keeps every name "
             "meaningful."),
    "1.9.6": dict(
        concept=("Law 5: no spacer rows or blank columns", "a blank row or column tells Excel the data has ended."),
        about="14 hotel bookings with a blank row in the middle.",
        link="Ctrl+T stops at the blank row and selects only 7 bookings, so any total would miss half the data. "
             "Delete spacer rows; use formatting for space."),
    "1.9.7": dict(
        concept=("Law 6: ISO dates (yyyy-mm-dd)", "the one date format that is never ambiguous and that Excel always "
                 "recognises as a real date."),
        about="The same check-in dates typed eight different ways, beside the ISO version.",
        link="The typed value is a real date? {a0}. The ISO column gives month {a1} at once. Is 03/04/2025 March or "
             "April? ISO never leaves that question."),
    "1.9.8": dict(
        concept=("Law 7: blank vs zero", "a blank means 'unknown'; 0 means 'measured, and it was zero'. They are not "
                 "the same."),
        about="20 support tickets. Unresolved tickets have no satisfaction score: left column blank, right column 0.",
        link="With blanks the average is {a0}; with zeros it is {a1}. Typing 0 for 'unknown' made customers look "
             "less satisfied than they are."),
    "1.9.9": dict(
        concept=("Law 8: separate raw data from reports", "raw data lives on its own sheet, untouched; reports only "
                 "point at it with formulas."),
        link="When next month's data arrives, paste it into the raw sheet and every report updates. Mixing them means "
             "rebuilding the report by hand."),
    "1.9.10": dict(
        concept=("Law 9: controlled vocabulary", "every category is always spelt the same way. To Excel, 'SW', 'South "
                 "West' and 'South-West' are different values."),
        about="20 orders. Four zone entries (tinted) are spelt differently: 'SW' twice, 'South West' and 'south-west'.",
        link=(f"COUNTIF finds {{a0}} 'South-West' rows (it ignores case, so 'south-west' sneaks in); a loose pattern "
              f"finds {{a1}}; neither catches 'SW'. The true count is {_true_sw}. A drop-down list stops the problem "
              "at entry.")),
    "1.9.11": dict(
        concept=("Law 10: store calculations, not typed results", "a total should be a formula on the data, never a "
                 "number typed from a calculator."),
        about="Left: 12 agent transactions with fees. Right: the fee total someone typed last week.",
        link="The formula says {a0}; the typed value is out of date by {a1} because a fee was corrected. A formula "
             "cannot go stale."),
    "1.9.12": dict(
        concept=[("Law 11: no merged cells", "merges break sorting, filtering and copying."),
                 ("Law 12: document everything", "a data dictionary says what each column means, its type and its "
                  "source.")],
        about="A data dictionary for the staff register: one row per column.",
        link="Anyone opening the file next year knows that MonthlySalary is in naira and came from payroll. "
             "Documentation is what makes data reusable."),
}
