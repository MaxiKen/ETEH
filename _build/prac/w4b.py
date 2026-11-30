"""Week 4 tutor practicals, part B: 4.7 storytelling, 4.8 report writing, 4.9 presentations, 4.10 audit & protect,
4.11 AI co-pilots, 4.12 verifying AI, 4.13 ethics / PII / PHI, 4.14 benchmarks."""
from datetime import date as D

from pkit import M, T

ZS = [["Zone", "Q1", "Q2"], ["South-West", 980, 1050], ["South-South", 900, 950], ["North-Central", 760, 700], ["North-West", 400, 420]]


def prompt(lines, caption="Prompt"):
    lines = lines if isinstance(lines, list) else lines.split("\n")
    return dict(rows=[[caption]] + [[x] for x in lines], code=True, plain_header=True)


m47 = M("4.7 Storytelling", "Module 4.7 Data Storytelling", [
    T("4.7.1", "Why Storytelling Matters", "Numbers alone do not get action. A story says what happened, why it matters, what to do."),
    T("4.7.2", "The Three-Act Narrative", "Setup (context) → Conflict (the problem in the data) → Resolution (the recommendation).",
      data=[["Act", "Example"], ["Setup", "Q2 sales rose about 3% overall"], ["Conflict", "North-Central fell 8%: the only zone down"], ["Resolution", "Restock Wuse and review its pricing"]]),
    T("4.7.3", "The Headline Message", "One sentence a busy manager remembers. Work it out from the data.", data=ZS,
      tasks=[("Overall growth =SUM(D~1:D~n)/SUM(C~1:C~n)-1", "=SUM(D~1:D~n)/SUM(C~1:C~n)-1", "pct"), ("North-Central change =D~3/C~3-1", "=D~3/C~3-1", "pct")]),
    T("4.7.4", "Message Hierarchy", "Headline first, then 2-3 supporting points, then detail.",
      data=[["Level", "Text"], ["Headline", "Sales up 3%, but North-Central is falling"], ["Support 1", "South-West led growth (+7%)"],
            ["Support 2", "North-Central −8%, the only fall"], ["Detail", "Zone table in the appendix"]]),
    T("4.7.5", "Choosing Evidence for the Audience", "CEO: one KPI and the decision. Manager: zone chart. Analyst: the full table.",
      data=[["Audience", "Show"], ["CEO", "Headline + 1 chart"], ["Zone manager", "Chart by zone + store list"], ["Analyst", "Full table and method"]]),
    T("4.7.6", "Titles That State the Finding", "Replace 'Sales by zone' with what the chart proves.", data=ZS,
      chart=dict(type="column", cats="B~1:B~n", vals=["C~1:C~n", "D~1:D~n"], names=["Q1", "Q2"], title="North-Central is the only zone that fell in Q2", legend=True)),
    T("4.7.7", "Annotation and Callouts", "Point at the one bar that matters.", data=ZS,
      chart=dict(type="column", cats="B~1:B~n", vals=["D~1:D~n"], title="Q2 sales by zone"),
      steps=[("Click the North-Central bar twice > + > Data Label; Insert > Shapes > Callout: '−8% vs Q1'", "Eyes go straight to the problem")]),
    T("4.7.8", "Avoiding Misleading Presentations", "A value axis that does not start at 0 makes small differences look huge.", data=ZS,
      chart=dict(type="column", cats="B~1:B~n", vals=["D~1:D~n"], title="Axis from 0: honest"),
      steps=[("Copy the chart > double-click the value axis > Minimum 600", "North-West looks almost zero: misleading"), ("Set Minimum back to Auto (0)", "Honest again")]),
    T("4.7.9", "Structuring the Written Narrative", "Paragraph = point + evidence + so-what.",
      data=[["Part", "Text"], ["Point", "North-Central is falling."], ["Evidence", "Sales dropped from ₦760k to ₦700k (−8%) while every other zone grew."],
            ["So what", "Without action it will drag overall growth below 2% next quarter."]]),
])

m48 = M("4.8 Report Writing", "Module 4.8 Report Writing", [
    T("4.8.1", "Report Structure", "Title → executive summary → findings → recommendations → appendix (method, data).",
      data=[["Section", "Length"], ["Executive summary", "½ page"], ["Findings", "2-3 pages"], ["Recommendations", "½ page"], ["Appendix", "As needed"]]),
    T("4.8.2", "Writing the Executive Summary", "Answer first. 3-5 sentences with the key numbers.", data=ZS,
      tasks=[("Sentence built from the data =\"Q2 sales were ₦\"&TEXT(SUM(D~1:D~n),\"#,##0\")&\"k, up \"&TEXT(SUM(D~1:D~n)/SUM(C~1:C~n)-1,\"0%\")&\" on Q1.\"",
              "=\"Q2 sales were ₦\"&TEXT(SUM(D~1:D~n),\"#,##0\")&\"k, up \"&TEXT(SUM(D~1:D~n)/SUM(C~1:C~n)-1,\"0%\")&\" on Q1.\"", "gen")]),
    T("4.8.3", "Layout and White Space", "Margins, short paragraphs, one idea per block. White space is not wasted space."),
    T("4.8.4", "Table Design for Reports", "Right-align numbers, thousands separators, no heavy grid, totals in bold.", data=ZS,
      steps=[("Select B~h:D~n > Home > Comma Style > Decrease Decimal twice; Borders > No Border; Bottom Border under the header", "A clean report table")],
      tasks=[("Total Q2 for the bold total row =SUM(D~1:D~n)", "=SUM(D~1:D~n)", "int")]),
    T("4.8.5", "Page Setup for Reports", "Print area, orientation, fit to width, repeat header row.",
      steps=[("Page Layout > Print Titles > Rows to repeat at top: the header row", "Header on every printed page"),
             ("Page Layout > Width: 1 page; Margins: Narrow", "No columns spill onto page 2")]),
    T("4.8.6", "Exporting to PDF", "PDF fixes the layout for readers.", steps=[("File > Export > Create PDF/XPS > Options: Selection or Active sheet", "A PDF that looks the same on every device")]),
    T("4.8.7", "Version Control for Reports", "File names with date and version; never 'final_final2'.",
      data=[["Bad", "Good"], ["report final.xlsx", "ETEH_Q2_Sales_Report_2025-07-04_v1.xlsx"], ["report final2 (1).xlsx", "ETEH_Q2_Sales_Report_2025-07-06_v2.xlsx"]],
      tasks=[("Build a name =\"ETEH_Q2_Sales_Report_\"&TEXT(DATE(2025,7,4),\"yyyy-mm-dd\")&\"_v1.xlsx\"", "=\"ETEH_Q2_Sales_Report_\"&TEXT(DATE(2025,7,4),\"yyyy-mm-dd\")&\"_v1.xlsx\"", "gen")]),
    T("4.8.8", "Review Checklist for Reports", "Check before sending.", data=ZS,
      tasks=[("Totals tie: table total = headline figure (3,120)? =SUM(D~1:D~n)=3120", "=SUM(D~1:D~n)=3120", "gen")],
      steps=[("Review > Spelling (F7); Review > Check Accessibility", "No spelling or accessibility issues")]),
])

m49 = M("4.9 Presentations", "Module 4.9 Presentations", [
    T("4.9.1", "Presentation Structure", "Title → headline → 3 findings → recommendation → questions."),
    T("4.9.2", "One Message per Slide", "The slide title is the message; the chart proves it.",
      data=[["Slide title (weak)", "Slide title (one message)"], ["Zone results", "North-Central fell 8% in Q2"], ["Customer data", "Repeat customers bring 60% of sales"]]),
    T("4.9.3", "Building Charts for Projection", "Big fonts (≥ 14), few bars, high contrast, no gridlines.", data=ZS,
      chart=dict(type="bar", cats="B~1:B~n", vals=["D~1:D~n"], title="South-West leads Q2", labels=True),
      steps=[("Select the chart > Home > font size 14 > delete gridlines > Copy > PowerPoint: Paste Special > Picture (PNG)", "Sharp, readable on a projector")]),
    T("4.9.4", "Text Density on Slides", "No more than ~30 words per slide; say the rest aloud.",
      data=[["Slide text"], ["Sales grew 3% in Q2. South-West led (+7%). North-Central fell 8%. Action: restock Wuse."]],
      tasks=[("Words on the slide =LEN(TRIM(B~1))-LEN(SUBSTITUTE(B~1,\" \",\"\"))+1", "=LEN(TRIM(B~1))-LEN(SUBSTITUTE(B~1,\" \",\"\"))+1", "int")]),
    T("4.9.5", "Consistent Visual Identity", "Same fonts, colours and title position on every slide: use the slide master.",
      steps=[("PowerPoint > View > Slide Master > set title font and colours once", "Every slide follows")]),
    T("4.9.6", "Tables on Slides", "Max ~5 rows × 4 columns; highlight the row that matters.", data=ZS),
    T("4.9.7", "Handling Questions", "Pause, repeat the question, answer briefly, offer the appendix slide.",
      data=[["Question", "Prepared answer"], ["Why did North-Central fall?", "Stock-outs at Wuse in May (appendix slide 9)"], ["Is 3% good?", "Above the 2% target"]]),
    T("4.9.8", "Timing a Presentation", "About 1-2 minutes per slide.", data=[["Slides", "Minutes per slide"], [12, 1.5]],
      tasks=[("Talk time (minutes) =B~1*C~1", "=B~1*C~1", "dec1"), ("Slides for a 10-minute slot =ROUNDDOWN(10/C~1,0)", "=ROUNDDOWN(10/C~1,0)", "int")]),
    T("4.9.9", "Accessible and Robust Decks", "Alt text, contrast, fonts embedded, a PDF backup on a flash drive."),
    T("4.9.10", "Delivering the Analysis", "Start with the answer, look at the room, end with the decision you need."),
])

MOD = [["Item", "Value"], ["Units", 1200], ["Price", 500], ["Cost", 300], ["Fixed", 180000]]
m410 = M("4.10 Audit & Protect", "Module 4.10 Audit & Protect", [
    T("4.10.1", "Why Auditing Matters", "One wrong reference can change a decision. Audit before you share."),
    T("4.10.2", "Trace Precedents and Dependents", "Arrows show which cells feed a formula and which formulas use a cell.", data=MOD,
      tasks=[("Profit =C~1*(C~2-C~3)-C~4", "=C~1*(C~2-C~3)-C~4", "naira")],
      steps=[("Click your Profit cell > Formulas > Trace Precedents", "Blue arrows from C~1:C~4"), ("Click C~2 > Trace Dependents", "An arrow to Profit"),
             ("Formulas > Remove Arrows", "Arrows gone")]),
    T("4.10.3", "Show Formulas and Evaluate Formula", "Ctrl+` shows every formula; Evaluate Formula steps through one.", data=MOD,
      tasks=[("Margin per unit =C~2-C~3", "=C~2-C~3", "naira")],
      steps=[("Press Ctrl+` (the key above Tab)", "Formulas instead of results; press again to go back"),
             ("Click your Margin cell > Formulas > Evaluate Formula > Evaluate", "500 − 300 → 200")]),
    T("4.10.4", "Error Checking and Watch Window", "Green triangles flag problems; the Watch Window keeps key cells in view.",
      data=[["Item", "Value"], ["Q1", 300], ["Q2", "450"], ["Q3", 200]],
      tasks=[("=SUM(C~1:C~n) (text '450' is skipped!)", "=SUM(C~1:C~n)", "int"), ("Fixed =SUM(C~1,VALUE(C~2),C~3)", "=SUM(C~1,VALUE(C~2),C~3)", "int")],
      steps=[("Click C~2 > the warning icon > Convert to Number", "The SUM becomes 950"), ("Formulas > Watch Window > Add Watch > your SUM cell", "The total stays visible while you scroll")]),
    T("4.10.5", "Protecting Sheets and Workbooks", "Unlock input cells, then protect the sheet so formulas cannot be overwritten.", data=MOD,
      steps=[("Select C~1:C~4 > Ctrl+1 > Protection > untick Locked", "Inputs stay editable"),
             ("Review > Protect Sheet > (optional password) > OK", "Typing in a formula cell is refused; inputs still work"),
             ("Review > Protect Workbook > Structure", "Sheets cannot be added, deleted or renamed")]),
    T("4.10.6", "Recording a Macro", "Record repetitive formatting once, replay with one click. Save as .xlsm.",
      data=[["Store", "Sales"], ["Ikeja", 1050], ["Ewet", 950]],
      steps=[("View > Macros > Record Macro: name FormatTable, Use Relative References off > OK", "Recording starts"),
             ("Select B~h:C~n > bold header, Comma Style, AutoFit > View > Macros > Stop Recording", "Macro saved"),
             ("Clear the formats > View > Macros > View Macros > FormatTable > Run", "The formatting comes back in one click")]),
    T("4.10.7", "Documenting Automation", "Write what each macro does, who made it, and when.",
      data=[["Macro", "Does", "Author", "Date"], ["FormatTable", "Bold header, comma style, autofit on B:C", "Tutor", "2025-07-04"]]),
])

SCHEMA = ["Table tSales: Date (date), Store (text), Category (text), Qty (whole number), Sales (₦)",
          "Table tStores: Store (text, key), Zone (text)"]
m411 = M("4.11 AI Co-pilots", "Module 4.11 AI Co-pilots", [
    T("4.11.1", "What an AI Co-pilot Can and Cannot Do", "Can: draft formulas, SQL, text, explanations. Cannot: see your data unless you paste it, guarantee correctness, take responsibility."),
    T("4.11.2", "Prompt Structure for Analytical Tasks", "Role + context + task + format + constraints.",
      data=[prompt(["Role: You are an Excel 2021 analyst.", "Context: table tSales with columns Date, Store, Sales.",
                    "Task: write one formula for total Sales for Ikeja in March 2025.", "Format: the formula only, then one line explaining it.",
                    "Constraints: no Microsoft 365-only functions."])]),
    T("4.11.3", "Schema Prompts", "Describe the tables (names, columns, types), never paste real records.", data=[prompt(SCHEMA, "Schema to paste")]),
    T("4.11.4", "Generating Excel Formulas with AI", "Ask, then TEST the formula on data where you know the answer.",
      data=[dict(rows=[["Date", "Store", "Sales"], [D(2025, 3, 2), "Ikeja", 300], [D(2025, 3, 15), "Wuse", 200], [D(2025, 4, 1), "Ikeja", 400],
                       [D(2025, 3, 20), "Ikeja", 150]], fmts={"Date": "date"})],
      tasks=[("AI's answer, typed in: =SUMIFS(D~1:D~n,C~1:C~n,\"Ikeja\",B~1:B~n,\">=\"&DATE(2025,3,1),B~1:B~n,\"<=\"&DATE(2025,3,31))",
              "=SUMIFS(D~1:D~n,C~1:C~n,\"Ikeja\",B~1:B~n,\">=\"&DATE(2025,3,1),B~1:B~n,\"<=\"&DATE(2025,3,31))", "int"),
             ("Check by eye: 300 + 150 =300+150", "=300+150", "int")]),
    T("4.11.5", "Generating SQL with AI", "Give the schema; run the SQL on a copy; compare one number with Excel.",
      data=[prompt(["SELECT store, SUM(sales) AS total", "FROM orders", "WHERE order_date BETWEEN '2025-03-01' AND '2025-03-31'", "GROUP BY store;"], "AI's SQL")],
      steps=[("Run it in DB Browser on the shop.db copy from Week 3", "One row per store for March"), ("Check one store with SUMIFS in Excel", "Same number, or find out why not")]),
    T("4.11.6", "Explaining Code and Formulas with AI", "Paste a formula, ask 'explain step by step'. Then check the explanation with Evaluate Formula.",
      data=[prompt(["Explain step by step what this formula does:", "=IFERROR(INDEX(C2:C50,MATCH(F2,B2:B50,0)),\"not found\")"])]),
    T("4.11.7", "Using AI for Narrative and Communication", "Give it your numbers; ask for a 3-sentence summary; check every number it writes.",
      data=[prompt(["Write a 3-sentence executive summary for a regional manager.", "Facts: Q2 sales ₦3.12m, up 3% on Q1. North-Central fell 8%. South-West grew 7%.",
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

CT = [["Store", "Sales"], ["Ikeja", 1050], ["Ewet", 950], ["Wuse", 700], ["Kano", 420]]
m412 = M("4.12 Verify AI", "Module 4.12 Verifying AI Output", [
    T("4.12.1", "What a Hallucination Is", "Confident output that is false: a made-up number, function or source."),
    T("4.12.2", "Verification Protocol for AI Output", "Recalculate, reconcile, re-read.", data=CT,
      tasks=[("AI says total is 3,220. Recalculate =SUM(C~1:C~n)", "=SUM(C~1:C~n)", "int"), ("Gap =SUM(C~1:C~n)-3220", "=SUM(C~1:C~n)-3220", "int")]),
    T("4.12.3", "The Control Total Discipline", "Every transformed table must still add up to the source total.",
      data=[dict(rows=CT), dict(rows=[["Zone", "Sales"], ["South-West", 1050], ["South-South", 950], ["North-Central", 700]], at="F", caption="AI's zone summary")],
      tasks=[("Source total =SUM(C~1:C~n)", "=SUM(C~1:C~n)", "int"), ("Summary total =SUM(G~1:G~n2)", "=SUM(G~1:G~n2)", "int"),
             ("Ties? =SUM(C~1:C~n)=SUM(G~1:G~n2)", "=SUM(C~1:C~n)=SUM(G~1:G~n2)", "gen")]),
    T("4.12.4", "Spotting Plausible but Wrong Output", "Looks right, is wrong: the AI treated the missing Ewet value as 0 and divided by 3.",
      data=[["Store", "Sales"], ["Ikeja", 1050], ["Ewet", None], ["Wuse", 700]],
      tasks=[("Correct average =AVERAGE(C~1:C~n)", "=AVERAGE(C~1:C~n)", "dec1"), ("AI's average (blank as 0) =SUM(C~1:C~n)/3", "=SUM(C~1:C~n)/3", "dec1")]),
    T("4.12.5", "Provenance and Audit Trails for AI-Assisted Work", "Log the prompt, the tool, the date, what you changed and how you checked.",
      data=[["Date", "Tool", "Prompt (short)", "Used for", "Checked by"], ["2025-07-04", "AI assistant", "SUMIFS for Ikeja March", "Cell F12", "Control total + hand check"]]),
    T("4.12.6", "When to Discard AI Output Entirely", "Discard when it fails a control total, uses functions you lack, or you cannot explain it."),
    T("4.12.7", "Responsibility and Sign-Off", "The analyst signs off, not the AI. 'The AI said so' is never a defence."),
    T("4.12.8", "A Verification Checklist for AI-Assisted Analysis", "Tick every line before you share.",
      data=[["Check", "Done?"], ["Recalculated key numbers", None], ["Control totals tie", None], ["Functions exist in Excel 2021", None], ["No personal data was pasted", None], ["AI use logged", None]],
      tasks=[("Checks still open =COUNTBLANK(C~1:C~n)", "=COUNTBLANK(C~1:C~n)", "int")]),
])

PII = [["Name", "Phone", "Ward", "Diagnosis"], ["Ada Okafor", "08031234567", "Iroko", "Malaria"], ["Bayo Ade", "08059876543", "Obeche", "Asthma"],
       ["Chidi Eze", "07061112223", "Iroko", "Malaria"]]
m413 = M("4.13 Ethics PII PHI", "Module 4.13 Ethics, PII and PHI", [
    T("4.13.1", "Why Data Ethics Belongs in the Bootcamp", "Analysts handle real people's data. Mistakes harm people and break the law (Nigeria Data Protection Act 2023)."),
    T("4.13.2", "What Counts as Personal Data (PII)", "Anything that identifies a person: name, phone, email, address, ID numbers.", data=[dict(rows=PII, hl={(1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (3, 1)})]),
    T("4.13.3", "What Counts as Health Data (PHI)", "Health information linked to a person (diagnosis, ward stay) is extra-sensitive.", data=[dict(rows=PII, hl={(1, 3), (2, 3), (3, 3)})]),
    T("4.13.4", "Data Minimisation", "Keep only the columns the question needs. 'Cases by ward' needs Ward and Diagnosis only.", data=PII,
      steps=[("Delete the Name and Phone columns from the analysis copy", "Ward and Diagnosis are enough")]),
    T("4.13.5", "Anonymisation and Aggregation", "Mask, or better, aggregate. Hide small counts (< 5) so no one can be singled out.", data=PII,
      tasks=[("Masked name =LEFT(B~1,1)&\"***\"", "=LEFT(B~1,1)&\"***\"", "gen"), ("Masked phone =REPLACE(C~1,4,5,\"*****\")", "=REPLACE(C~1,4,5,\"*****\")", "gen"),
             ("Malaria cases in Iroko =COUNTIFS(D~1:D~n,\"Iroko\",E~1:E~n,\"Malaria\")", "=COUNTIFS(D~1:D~n,\"Iroko\",E~1:E~n,\"Malaria\")", "int"),
             ("Safe to publish? =IF(COUNTIFS(D~1:D~n,\"Iroko\",E~1:E~n,\"Malaria\")<5,\"<5\",COUNTIFS(D~1:D~n,\"Iroko\",E~1:E~n,\"Malaria\"))",
              "=IF(COUNTIFS(D~1:D~n,\"Iroko\",E~1:E~n,\"Malaria\")<5,\"<5\",COUNTIFS(D~1:D~n,\"Iroko\",E~1:E~n,\"Malaria\"))", "gen")]),
    T("4.13.6", "Consent, Purpose and Legal Basis", "Use data only for the purpose people were told, with a lawful basis.",
      data=[["Purpose", "OK?"], ["Patient care and hospital planning", "Yes: stated purpose"], ["Selling phone numbers to a marketer", "No"], ["Training an AI tool on records", "No, not without a legal basis"]]),
    T("4.13.7", "Bias and Fairness in Analysis", "Check results by group; a model or rule can treat groups unequally.",
      data=[["Group", "Applicants", "Approved"], ["Lagos", 200, 120], ["Kano", 100, 30]],
      tasks=[("Approval rate Lagos =D~1/C~1", "=D~1/C~1", "pct"), ("Approval rate Kano =D~2/C~2", "=D~2/C~2", "pct")]),
    T("4.13.8", "Retention and Secure Handling", "Keep it only as long as needed; password-protect files; never email raw records.",
      steps=[("File > Info > Protect Workbook > Encrypt with Password", "The file cannot be opened without the password")]),
    T("4.13.9", "Governance and Accountability", "Named data owner, access list, and a log of who used what.",
      data=[["Dataset", "Owner", "Access", "Review"], ["Patient visits", "Head of Records", "Analysts (read-only)", "Every 6 months"]]),
])

m414 = M("4.14 Benchmarks", "Module 4.14 Benchmarks", [
    T("4.14.1", "Beginner: understand benchmark fitness", "A benchmark is fit only if it matches your definition, period and population.",
      data=[["Check", "Ours", "Benchmark"], ["Metric", "ALOS (days)", "ALOS (days)"], ["Period", "2025 Q2", "2024 full year"], ["Population", "Adults, general wards", "All patients incl. maternity"]]),
    T("4.14.2", "Beginner: extract and verify the PDF", "Copy the benchmark figures, then re-add them to check the PDF's own total.",
      data=[["Ward type", "Benchmark ALOS", "PDF total row"], ["Medical", 5.2, None], ["Surgical", 4.8, None], ["Maternity", 2.5, 4.17]],
      tasks=[("Our average of the rows =AVERAGE(C~1:C~n)", "=AVERAGE(C~1:C~n)", "dec2"), ("Matches the PDF? =ROUND(AVERAGE(C~1:C~n),2)=D~3", "=ROUND(AVERAGE(C~1:C~n),2)=D~3", "gen")]),
    T("4.14.3", "Intermediate: reconcile time periods and definitions", "Convert to the same period before comparing.",
      data=[["Item", "Value"], ["Our monthly admissions", 410], ["Benchmark annual admissions", 4500]],
      tasks=[("Our annualised admissions =C~1*12", "=C~1*12", "int"), ("Gap vs benchmark =C~1*12/C~2-1", "=C~1*12/C~2-1", "pct")]),
    T("4.14.4", "Intermediate: uncertainty and missing data", "Report how much is missing; small samples are uncertain.",
      data=[["Ward", "ALOS"], ["Iroko", 4.5], ["Obeche", None], ["Mahogany", 6.1], ["Baobab", None]],
      tasks=[("Missing share =COUNTBLANK(C~1:C~n)/ROWS(C~1:C~n)", "=COUNTBLANK(C~1:C~n)/ROWS(C~1:C~n)", "pct"), ("Average of what we have =AVERAGE(C~1:C~n)", "=AVERAGE(C~1:C~n)", "dec2")]),
    T("4.14.5", "Advanced practical: benchmark decision memo", "Finding → comparison → caveat → decision, in four lines.",
      data=[["Line", "Memo"], ["Finding", "Our ALOS is 5.3 days"], ["Comparison", "Benchmark 4.8 days (surgical, 2024): we are 10% longer"],
            ["Caveat", "Benchmark includes day cases; 50% of our ward data is missing"], ["Decision", "Audit discharge delays in Mahogany before setting a target"]],
      tasks=[("Gap =5.3/4.8-1", "=5.3/4.8-1", "pct")]),
])

MODULES = [m47, m48, m49, m410, m411, m412, m413, m414]
