"""Week 1 tutor practicals: Foundations (modules 1.1 - 1.9)."""
from datetime import date as D

from pkit import M, T

SALES = [["Day", "Sales"], ["Mon", 120], ["Tue", 95], ["Wed", 140], ["Thu", 80], ["Fri", 165]]
STORES = [["Store", "City", "Zone", "Sales_m"], ["Ikeja", "Lagos", "South-West", 146], ["Lekki", "Lagos", "South-West", 70],
          ["Wuse", "Abuja", "North-Central", 43], ["Rayfield", "Jos", "North-Central", 66], ["Ewet", "Uyo", "South-South", 57],
          ["GRA", "Port Harcourt", "South-South", 94]]
STU = [["Student", "Dept", "Score", "Attendance"], ["Ada", "Maths", 72, 0.91], ["Bayo", "Physics", 48, 0.62],
       ["Chidi", "Maths", 65, 0.85], ["Dupe", "Biology", 81, 0.95], ["Emeka", "Physics", 39, 0.55]]
PAT = [["Patient", "Ward", "Days", "Bill"], ["P01", "Iroko", 3, 85000], ["P02", "Obeche", 7, 210000], ["P03", "Iroko", 2, 60000],
       ["P04", "Mahogany", 12, 455000], ["P05", "Obeche", 4, 120000]]
F_STU = {"Attendance": "pct0"}
F_PAT = {"Bill": "naira"}

# ---------------------------------------------------------------------------------------------- 1.1
m11 = M("1.1 Intro to Analytics", "Module 1.1 Introduction to Data Analytics", [
    T("1.1.1", "What is Data?", "Data = raw facts with no context yet: numbers, words, dates. Below is data: five sales figures.",
      data=SALES, tasks=[("How many values are in the list? =COUNT(C~1:C~n)", "=COUNT(C~1:C~n)", "int")]),
    T("1.1.2", "What is Information?", "Information = data processed so it answers a question. One formula turns the list into a fact.",
      data=SALES, tasks=[("Total sales for the week", "=SUM(C~1:C~n)", "int"), ("Best day's sales", "=MAX(C~1:C~n)", "int")]),
    T("1.1.3", "Difference Between Data and Information", "Data: 120, 95, 140... Information: 'Friday was the best day at 165'. "
      "The difference is context and purpose.", data=SALES,
      tasks=[("Average daily sales (information)", "=AVERAGE(C~1:C~n)", "int")]),
    T("1.1.4", "What is Data Analytics?", "Analytics = inspecting, cleaning and summarising data to support a decision. "
      "Example decision: which day needs more staff?", data=SALES,
      tasks=[("Which day had the highest sales? (look at the answer, then find it in the table)", "=MAX(C~1:C~n)", "int")],
      chart=dict(type="column", cats="B~1:B~n", vals=["C~1:C~n"], title="Sales by day")),
    T("1.1.5", "Why Do We Analyse Data?", "To answer questions, spot problems early and make better decisions than guessing. "
      "Question: is Thursday a weak day?", data=SALES,
      tasks=[("Thursday minus the daily average", "=C~4-AVERAGE(C~1:C~n)", "dec1")]),
    T("1.1.6", "Data Analytics in Everyday Life", "We analyse daily: comparing prices, checking a phone data bundle, planning fuel. "
      "Here: which shop is cheapest for a 50kg bag of rice?",
      data=[["Shop", "Price"], ["Mile 12", 72000], ["Oyingbo", 68500], ["Supermarket", 79000]],
      tasks=[("Cheapest price", "=MIN(C~1:C~n)", "naira")]),
    T("1.1.7", "Data Analytics in Business and Organisations", "Businesses use analytics to track sales, stock and customers. "
      "Here: share of each store in total sales.", data=STORES[:4],
      tasks=[("Ikeja's share of total sales", "=E~1/SUM(E~1:E~n)", "pct")]),
    T("1.1.8", "The Role of a Data Analyst", "The analyst turns a business question into numbers and a clear answer: "
      "ask, collect, clean, analyse, share."),
    T("1.1.9", "Data Analyst vs Data Scientist vs Business Analyst",
      "Data analyst: what happened and why (Excel, SQL, dashboards). Data scientist: predictive models (Python, ML). "
      "Business analyst: processes and requirements.",
      data=[["Role", "Main question", "Typical tools"], ["Data Analyst", "What happened? Why?", "Excel, SQL, Power BI"],
            ["Data Scientist", "What will happen?", "Python, R, ML"], ["Business Analyst", "How should the process work?", "Workshops, BPMN"]]),
    T("1.1.10", "Analytical Thinking and Problem-Solving", "Break a big question into small checkable steps. "
      "'Are sales falling?' becomes: total this week, total last week, difference.",
      data=[["Week", "Sales"], ["Last week", 640], ["This week", 600]],
      tasks=[("Change from last week", "=C~2-C~1", "int"), ("Change as a %", "=(C~2-C~1)/C~1", "pct")]),
    T("1.1.11", "Asking the Right Questions Before Analysing Data", "Before touching data ask: who needs the answer, what decision, "
      "what time period, what counts as success?"),
    T("1.1.12", "Understanding Business Problems and Translating Them into Analytical Questions",
      "Problem: 'Too many students are failing.' Question: 'What % of students scored below 50?'", data=STU, fmts=F_STU,
      tasks=[("Students below 50", "=COUNTIF(D~1:D~n,\"<50\")", "int"), ("As a % of all students", "=COUNTIF(D~1:D~n,\"<50\")/COUNT(D~1:D~n)", "pct")]),
    T("1.1.13", "General Knowledge and Domain Knowledge", "Domain knowledge tells you what is normal. A hospital stay of 12 days "
      "may be normal in one ward and a red flag in another.", data=PAT,
      tasks=[("Longest stay (days)", "=MAX(D~1:D~n)", "int")]),
    T("1.1.14", "Making Decisions Based on Data Rather Than Assumptions", "Assumption: 'Lagos stores sell the most.' Check it.",
      data=STORES, tasks=[("Total sales of the two Lagos stores", "=E~1+E~2", "int"), ("Total of all other stores", "=SUM(E~3:E~n)", "int")]),
])
for t in m11["topics"]:
    if t.get("fmts"):
        t["data"] = [dict(rows=t["data"], fmts=t.pop("fmts"))]

# ---------------------------------------------------------------------------------------------- 1.2
m12 = M("1.2 Types of Analytics", "Module 1.2 Types of Analytics", [
    T("1.2.1", "Descriptive Analytics: What Happened", "Summarise the past: totals, averages, counts.",
      data=SALES, tasks=[("Total sales this week", "=SUM(C~1:C~n)", "int")]),
    T("1.2.2", "Diagnostic Analytics: Why It Happened", "Compare groups to find a reason. Did low attendance go with low scores?",
      data=[dict(rows=STU, fmts=F_STU)],
      tasks=[("Average score when attendance is below 70%", "=AVERAGEIF(E~1:E~n,\"<0.7\",D~1:D~n)", "dec1"),
             ("Average score when attendance is 70% or more", "=AVERAGEIF(E~1:E~n,\">=0.7\",D~1:D~n)", "dec1")]),
    T("1.2.3", "Predictive Analytics: What Might Happen", "Use the pattern to estimate the future. Simple trend: next month = "
      "this month + the average monthly increase.", data=[["Month", "Sales"], ["Jan", 100], ["Feb", 110], ["Mar", 120], ["Apr", 130]],
      tasks=[("Estimate for May", "=C~n+AVERAGE(C~2-C~1,C~3-C~2,C~4-C~3)", "int")],
      chart=dict(type="line", cats="B~1:B~n", vals=["C~1:C~n"], title="Sales trend")),
    T("1.2.4", "Prescriptive Analytics: What Should Be Done", "Recommend an action. Rule: if stock is below the reorder level, reorder.",
      data=[["Item", "Stock", "Reorder at"], ["Rice", 12, 20], ["Beans", 35, 15], ["Oil", 8, 10]],
      tasks=[("Action for Rice", "=IF(C~1<D~1,\"Reorder\",\"OK\")", "gen"), ("Action for Beans", "=IF(C~2<D~2,\"Reorder\",\"OK\")", "gen")]),
    T("1.2.5", "Practical Examples of Each Type", "One dataset, four questions.",
      data=[["Type", "Question on the sales list"], ["Descriptive", "What were total sales?"], ["Diagnostic", "Why was Thursday low?"],
            ["Predictive", "What will next Monday be?"], ["Prescriptive", "Should we add staff on Friday?"]]),
    T("1.2.6", "Applying the Four Types to Retail, University and Hospital Datasets", "Same four types, three sectors.",
      data=[["Sector", "Descriptive", "Predictive"], ["Retail", "Sales last month", "Sales next month"],
            ["University", "Pass rate this term", "Who may fail next term"], ["Hospital", "Average length of stay", "Beds needed next week"]]),
])

# ---------------------------------------------------------------------------------------------- 1.3
m13 = M("1.3 Analytics Process", "Module 1.3 The Data Analytics Process", [
    T("1.3.1", "Understanding the Problem and Defining Objectives", "Write the objective as one measurable sentence: "
      "'Find the ward with the longest average stay this month.'"),
    T("1.3.2", "Data Collection and Sources", "Where data comes from: forms, sales tills, exports, databases, web pages.",
      data=[["Source", "Example"], ["Till / POS", "Daily sales"], ["Form", "Student registration"], ["Database", "Patient records"],
            ["Web / PDF", "Published price list"]]),
    T("1.3.3", "Manual Data Entry and Data Import", "Type small data; import big data. Typing errors are common: spot the typed mistake.",
      data=[dict(rows=[["Day", "Sales"], ["Mon", 120], ["Tue", 95], ["Wed", 1400], ["Thu", 80]], hl={(3, 1)})],
      tasks=[("Largest value (is it believable?)", "=MAX(C~1:C~n)", "int")]),
    T("1.3.4", "Connecting to Files, Folders and Databases", "Excel can pull data from files (Data > Get Data). "
      "Week 2 covers this fully.",
      steps=[("Data tab > Get Data", "The list of sources: From File, From Database, From Other Sources")]),
    T("1.3.5", "Data Cleaning and Preparation", "Fix problems before analysing. Here a name has extra spaces and odd capitals.",
      data=[["Raw name"], ["  ada OKAFOR "], ["BAYO  ade"]],
      tasks=[("Clean the first name: =PROPER(TRIM(B~1))", "=PROPER(TRIM(B~1))", "gen")]),
    T("1.3.6", "Data Transformation and Organisation", "Reshape or add columns so the data answers the question. Add a Total column.",
      data=[["Item", "Price", "Qty"], ["Rice", 45000, 2], ["Oil", 12500, 3]],
      tasks=[("Total for Rice", "=C~1*D~1", "naira"), ("Total for Oil", "=C~2*D~2", "naira")]),
    T("1.3.7", "Data Analysis", "Calculate the numbers that answer the question.", data=[dict(rows=PAT, fmts=F_PAT)],
      tasks=[("Average stay (days)", "=AVERAGE(D~1:D~n)", "dec1"), ("Total billed", "=SUM(E~1:E~n)", "naira")]),
    T("1.3.8", "Interpretation of Results", "Say what the number means in plain words. Average stay 5.6 days: "
      "is that high? Compare with a target of 5 days.", data=[dict(rows=PAT, fmts=F_PAT)],
      tasks=[("Average stay minus the 5-day target", "=AVERAGE(D~1:D~n)-5", "dec1")]),
    T("1.3.9", "Data Visualisation and Presentation", "A chart shows the pattern faster than a table.", data=STORES,
      chart=dict(type="bar", cats="B~1:B~n", vals=["E~1:E~n"], title="Sales by store (₦m)")),
    T("1.3.10", "Communicating Findings and Recommendations", "Finding + evidence + action. Example: 'Ikeja sells twice "
      "Lekki (146 vs 70). Copy Ikeja's opening hours at Lekki.'"),
    T("1.3.11", "Accuracy and Data Quality", "Check totals add up before you report.", data=SALES,
      tasks=[("Total by SUM", "=SUM(C~1:C~n)", "int"), ("Total by adding each cell", "=C~1+C~2+C~3+C~4+C~5", "int"),
             ("Do they match?", "=SUM(C~1:C~n)=C~1+C~2+C~3+C~4+C~5", "gen")]),
    T("1.3.12", "Common Mistakes in Data Analysis", "Typical mistakes: typed totals, wrong ranges, averaging percentages, "
      "ignoring blanks. Here the range misses the last row.", data=SALES,
      tasks=[("Wrong: =SUM(C~1:C~4)", "=SUM(C~1:C~4)", "int"), ("Right: =SUM(C~1:C~n)", "=SUM(C~1:C~n)", "int")]),
])

# ---------------------------------------------------------------------------------------------- 1.4
m14 = M("1.4 Industry Applications", "Module 1.4 Industry Applications", [
    T("1.4.1", "Retail and E-commerce", "Retail KPI: average order value = sales ÷ orders.",
      data=[["Store", "Sales", "Orders"], ["Ikeja", 1460000, 292], ["Lekki", 700000, 175]],
      tasks=[("Average order value, Ikeja", "=C~1/D~1", "naira")]),
    T("1.4.2", "Education and Universities", "University KPI: pass rate.", data=[dict(rows=STU, fmts=F_STU)],
      tasks=[("Pass rate (score 50+)", "=COUNTIF(D~1:D~n,\">=50\")/COUNT(D~1:D~n)", "pct")]),
    T("1.4.3", "Healthcare and Hospitals", "Hospital KPI: average length of stay (ALOS).", data=[dict(rows=PAT, fmts=F_PAT)],
      tasks=[("ALOS (days)", "=AVERAGE(D~1:D~n)", "dec1")]),
    T("1.4.4", "Banking and Finance", "Bank KPI: loan default rate.",
      data=[["Loans", "Defaulted"], [400, 18]], tasks=[("Default rate", "=C~1/B~1", "pct")]),
    T("1.4.5", "Government and Public Administration", "Public KPI: share of applications processed on time.",
      data=[["Applications", "On time"], [1250, 1040]], tasks=[("On-time rate", "=C~1/B~1", "pct")]),
    T("1.4.6", "Marketing and Customer Management", "Marketing KPI: conversion rate = buyers ÷ visitors.",
      data=[["Campaign", "Visitors", "Buyers"], ["Radio", 5000, 150], ["Instagram", 8000, 320]],
      tasks=[("Instagram conversion rate", "=D~2/C~2", "pct")]),
    T("1.4.7", "Human Resources (People Analytics)", "HR KPI: staff turnover = leavers ÷ average headcount.",
      data=[["Headcount", "Leavers"], [80, 6]], tasks=[("Turnover", "=C~1/B~1", "pct")]),
    T("1.4.8", "Logistics and Transportation", "Logistics KPI: on-time delivery rate.",
      data=[["Deliveries", "Late"], [240, 30]], tasks=[("On-time rate", "=1-C~1/B~1", "pct")]),
    T("1.4.9", "Geology, Mining and Natural Resources", "Mining KPI: average ore grade across samples.",
      data=[["Sample", "Grade_%"], ["S1", 2.1], ["S2", 1.8], ["S3", 2.6]], tasks=[("Average grade %", "=AVERAGE(C~1:C~n)", "dec2")]),
    T("1.4.10", "Real-World Data-Driven Decisions", "Data changes a decision. Which store gets the new freezer? The one with the "
      "highest sales per staff member.", data=[["Store", "Sales_m", "Staff"], ["Ikeja", 146, 12], ["Rayfield", 66, 4]],
      tasks=[("Sales per staff, Ikeja", "=C~1/D~1", "dec1"), ("Sales per staff, Rayfield", "=C~2/D~2", "dec1")]),
])

# ---------------------------------------------------------------------------------------------- 1.5
m15 = M("1.5 Excel Interface", "Module 1.5 The Excel Interface", [
    T("1.5.1", "What Microsoft Excel Is", "A grid of cells for data, formulas and charts. Type a number, then a formula that uses it.",
      data=[["Value"], [25], [40]], tasks=[("Add the two values", "=B~1+B~2", "int")]),
    T("1.5.2", "Excel Editions: 2016, 2019, 2021 and Microsoft 365", "This course uses Excel 2021. Check yours.",
      steps=[("File > Account > About Excel", "The version and build number")]),
    T("1.5.3", "Excel Platforms: Web, Desktop and Mac", "Desktop has every feature (Power Query, Power Pivot). "
      "Excel for the web is lighter; Mac lacks Power Pivot."),
    T("1.5.4", "Excel File Formats: .xlsx, .xlsm, .xls, .xlsb and .csv", "Save the same sheet two ways and compare.",
      data=[["Format", "Keeps formulas?", "Keeps formatting?", "Macros?"], [".xlsx", "Yes", "Yes", "No"], [".xlsm", "Yes", "Yes", "Yes"],
            [".csv", "No (values only)", "No", "No"], [".xlsb", "Yes", "Yes", "Yes"]],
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
      data=[["Value", "Double"], [12, None]], tasks=[("Double the value (then click it and read the formula bar)", "=B~1*2", "int")],
      steps=[("Type G2 in the Name Box and press Enter", "The cursor jumps to G2")]),
    T("1.5.12", "Column Headers, Row Headers and the Active Cell", "Columns are letters, rows are numbers; C5 = column C, row 5.",
      tasks=[("Which column number is column H? =COLUMN(H1)", "=COLUMN(H1)", "int"), ("Which row is cell D7 in? =ROW(D7)", "=ROW(D7)", "int")]),
    T("1.5.13", "Status Bar and View Modes", "Select numbers and read Sum, Average and Count on the status bar.", data=SALES,
      steps=[("Select C~1:C~n", "Status bar: Average 120, Count 5, Sum 600"),
             ("View > Page Layout, then View > Normal", "The sheet as printed pages, then back to normal")]),
    T("1.5.14", "The Grid: 1,048,576 Rows × 16,384 Columns", "Jump to the very edges of the grid.",
      tasks=[("Total cells in one sheet =1048576*16384", "=1048576*16384", "int")],
      steps=[("Press Ctrl+Down Arrow on an empty column", "Row 1,048,576"), ("Press Ctrl+Right Arrow on an empty row", "Column XFD")]),
    T("1.5.15", "Navigating Efficiently", "Ctrl+Arrow jumps to the end of data; Ctrl+Home goes to A1; Ctrl+Shift+Arrow selects.",
      data=SALES, steps=[("Click B~1 and press Ctrl+Down Arrow", "The cursor lands on the last day (B~n)"),
                         ("Click B~1 and press Ctrl+Shift+Down Arrow", "B~1:B~n is selected")]),
    T("1.5.16", "Worksheets, Sheet Tabs and Workbook Structure", "Insert, rename, colour and move sheets.",
      steps=[("Shift+F11", "A new sheet appears"), ("Double-click its tab, type Practice, Enter", "The sheet is renamed"),
             ("Right-click the tab > Tab Colour", "The tab gets a colour")]),
    T("1.5.17", "Customising the Excel Interface", "Options to change default font, sheets per workbook, ribbon tabs.",
      steps=[("File > Options > Customize Ribbon > tick Developer", "A Developer tab appears on the ribbon")]),
])

# ---------------------------------------------------------------------------------------------- 1.6
m16 = M("1.6 Working with Data", "Module 1.6 Working with Data", [
    T("1.6.1", "Entering Text, Numbers and Dates", "Numbers align right, text left. Type a date as yyyy-mm-dd so Excel knows it is a date.",
      data=[dict(rows=[["Type", "Example"], ["Text", "Lagos"], ["Number", 2500], ["Date", D(2025, 3, 14)]])],
      tasks=[("Is the date really a number? =ISNUMBER(C~3)", "=ISNUMBER(C~3)", "gen")]),
    T("1.6.2", "The Six Excel Data Types", "Number, text, date/time, logical (TRUE/FALSE), error, blank.",
      data=[dict(rows=[["Value", "Type"], [42, "Number"], ["Abuja", "Text"], [D(2025, 1, 1), "Date"], [True, "Logical"]])],
      tasks=[("=ISTEXT(B~2)", "=ISTEXT(B~2)", "gen"), ("=ISLOGICAL(B~4)", "=ISLOGICAL(B~4)", "gen")]),
    T("1.6.3", "Editing, Replacing and Clearing Cell Contents", "F2 edits in the cell; typing replaces; Delete clears contents only.",
      data=[["City"], ["Lagoss"], ["Abuja"]],
      steps=[("Click B~1, press F2, fix the spelling to Lagos, Enter", "Lagos"), ("Select B~2, press Delete", "The value is gone, the format stays")]),
    T("1.6.4", "Inserting, Deleting, Hiding and Resizing Rows and Columns", "Ctrl+Shift+= inserts, Ctrl+- deletes.",
      data=SALES, steps=[("Select row ~3, press Ctrl+Shift+=", "A blank row appears above Tue"), ("Press Ctrl+Z", "Undone"),
                         ("Double-click the border between column headers B and C", "Column B fits its content")]),
    T("1.6.5", "Copy, Cut, Paste and Paste Special", "Paste Special > Values turns formulas into fixed numbers.",
      data=[["Price", "Qty", "Total"], [500, 4, None]], tasks=[("Total = Price × Qty", "=B~1*C~1", "int")],
      steps=[("Copy the yellow answer, right-click another cell > Paste Values (123)", "The number 2,000 with no formula")]),
    T("1.6.6", "AutoFill, Series and Custom Lists", "Drag the fill handle to continue a pattern.",
      data=[["Month", "Number"], ["Jan", 1], ["Feb", 2]],
      steps=[("Select B~1:C~2, drag the fill handle down 4 rows", "Mar, Apr, May, Jun and 3, 4, 5, 6"),
             ("Home > Fill > Series, Step 5, Stop 50", "5, 10, 15 … 50")]),
    T("1.6.7", "Flash Fill (Ctrl+E)", "Type one example and Excel copies the pattern.",
      data=[["Full name", "First name"], ["Ada Okafor", "Ada"], ["Bayo Adeyemi", None], ["Chidi Eze", None]],
      steps=[("Click C~2, press Ctrl+E", "Bayo and Chidi fill in")]),
    T("1.6.8", "Formatting Cells with Ctrl+1", "Ctrl+1 opens Format Cells. Formatting changes the look, not the value.",
      data=[["Value"], [1234.5]], tasks=[("The real value is still: =B~1", "=B~1", "gen")],
      steps=[("Select B~1, Ctrl+1 > Number > 2 decimals, thousands separator", "1,234.50")]),
    T("1.6.9", "Formatting Dates, Currency, Percentages and Decimals", "Same value, four looks.",
      data=[dict(rows=[["Value", "As date", "As naira", "As %"], [45731, 45731, 45731, 0.125]], fmts={"As date": "date", "As naira": "naira", "As %": "pct"})],
      steps=[("Ctrl+1 on B~1 > Date > yyyy-mm-dd", "2025-03-15")]),
    T("1.6.10", "Alignment, Wrap Text and the Merge-Cell Trap", "Use Center Across Selection instead of Merge.",
      data=[["Title across B:D", None, None], ["A", "B", "C"]],
      steps=[("Select B~h:D~h > Ctrl+1 > Alignment > Center Across Selection", "Centred title, no merged cells (sorting still works)")]),
    T("1.6.11", "Cell Styles, Themes and Conditional Formatting Basics", "Highlight scores below 50 in red.",
      data=[dict(rows=STU, fmts=F_STU)],
      steps=[("Select D~1:D~n > Home > Conditional Formatting > Highlight Cells Rules > Less Than 50", "48 and 39 turn red")]),
    T("1.6.12", "Freeze Panes and Split", "Keep headers visible while scrolling.",
      steps=[("Click any cell in a long list > View > Freeze Panes > Freeze Top Row", "Row 1 stays on screen while you scroll")]),
    T("1.6.13", "Printing and Page Setup", "Fit to one page wide and repeat the header row.",
      steps=[("Ctrl+P", "Print preview"), ("Page Layout > Width: 1 page", "All columns fit across one page"),
             ("Page Layout > Print Titles > Rows to repeat: the header row", "The header prints on every page")]),
    T("1.6.14", "Find & Replace, Go To Special and Data Validation", "Ctrl+H replaces; F5 > Special finds blanks; Data Validation "
      "limits entries.", data=[["Zone"], ["SW"], ["South-West"], [None], ["SW"]],
      steps=[("Select B~1:B~n, Ctrl+H: find SW, replace South-West, tick 'Match entire cell contents'", "Two replacements"),
             ("F5 > Special > Blanks", "The empty cell is selected"),
             ("Data > Data Validation > List: South-West,South-South", "A drop-down appears in the cell")]),
])

# ---------------------------------------------------------------------------------------------- 1.7
PRICE = [["Item", "Price", "Qty"], ["Rice", 45000, 2], ["Beans", 30000, 1], ["Oil", 12500, 3], ["Garri", 8000, 5]]
F_PR = {"Price": "naira"}
m17 = M("1.7 Formulas & Functions", "Module 1.7 Formulas and Functions", [
    T("1.7.1", "What is a Formula?", "A formula starts with = and calculates.", data=[["A", "B"], [8, 5]],
      tasks=[("Add them: =B~1+C~1", "=B~1+C~1", "int")]),
    T("1.7.2", "What is a Function?", "A function is a ready-made formula with a name and brackets: =SUM(range).",
      data=SALES, tasks=[("=SUM(C~1:C~n)", "=SUM(C~1:C~n)", "int")]),
    T("1.7.3", "Difference Between a Formula and a Function", "Both give the same total; the function is shorter and safer.",
      data=SALES, tasks=[("Formula: =C~1+C~2+C~3+C~4+C~5", "=C~1+C~2+C~3+C~4+C~5", "int"), ("Function: =SUM(C~1:C~n)", "=SUM(C~1:C~n)", "int")]),
    T("1.7.4", "The Equal Sign and Formula Structure", "Without = Excel stores text. Type 5+3 in one cell and =5+3 in another.",
      tasks=[("=5+3", "=5+3", "int")], steps=[("Type 5+3 (no =) in any cell", "Excel shows the text 5+3, no calculation")]),
    T("1.7.5", "Arithmetic Operators and Order of Operations (BODMAS)", "Brackets first, then ^, then * /, then + -.",
      tasks=[("=2+3*4", "=2+3*4", "int"), ("=(2+3)*4", "=(2+3)*4", "int"), ("=2^3", "=2^3", "int"), ("=10/4", "=10/4", "dec2")]),
    T("1.7.6", "Cell References and Reference Types", "Point at cells, never type the numbers in, so results update.",
      data=[dict(rows=PRICE[:3], fmts=F_PR)], tasks=[("Rice total =C~1*D~1", "=C~1*D~1", "naira")],
      steps=[("Change Rice's price to 50000", "The total updates to ₦100,000 by itself")]),
    T("1.7.7", "Relative, Absolute and Mixed References (F4)", "$C$~h locks a cell when copying. VAT rate is in one cell.",
      data=[dict(rows=[["Item", "Price", "VAT rate"], ["Rice", 45000, 0.075], ["Oil", 12500, None]], fmts={"Price": "naira", "VAT rate": "pct"})],
      tasks=[("VAT on Rice: =C~1*$D$~1", "=C~1*$D$~1", "naira2"), ("VAT on Oil (copied down, $ keeps the rate): =C~2*$D$~1", "=C~2*$D$~1", "naira2")]),
    T("1.7.8", "Basic Math Formulas", "Add, subtract, multiply, divide with cell references.", data=[dict(rows=PRICE, fmts=F_PR)],
      tasks=[("Rice: Price × Qty", "=C~1*D~1", "naira"), ("Rice price minus Beans price", "=C~1-C~2", "naira"),
             ("Price of one Oil divided by 2", "=C~3/2", "naira")]),
    T("1.7.9", "Core Built-in Functions", "SUM, AVERAGE, MIN, MAX, COUNT.", data=SALES,
      tasks=[("=AVERAGE(C~1:C~n)", "=AVERAGE(C~1:C~n)", "int"), ("=MIN(C~1:C~n)", "=MIN(C~1:C~n)", "int"),
             ("=MAX(C~1:C~n)", "=MAX(C~1:C~n)", "int"), ("=COUNT(C~1:C~n)", "=COUNT(C~1:C~n)", "int")]),
    T("1.7.10", "Using Insert Function (fx)", "fx helps you find a function and fill its boxes.", data=SALES,
      steps=[("Click an empty cell > fx next to the formula bar > search 'average' > OK", "The Function Arguments box"),
             ("Number1: select C~1:C~n > OK", "120")]),
    T("1.7.11", "AutoSum and the Six Essential Functions", "Alt+= inserts SUM. The drop-down gives Average, Count, Max, Min.",
      data=SALES, steps=[("Click C~n below the last value (one row down) and press Alt+=", "=SUM(C~1:C~n) appears; Enter gives 600")],
      tasks=[("=COUNTA(B~1:B~n) counts the day names (text)", "=COUNTA(B~1:B~n)", "int")]),
    T("1.7.12", "Understanding Formula Errors", "Each error has a cause. Read the message, then fix the cause.",
      data=[["Value", "Zero", "Text"], [10, 0, "ten"]],
      tasks=[dict(label="#DIV/0!: =B~1/C~1 (dividing by zero)", formula="=B~1/C~1", ans="#DIV/0!"),
             dict(label="#VALUE!: =B~1+D~1 (adding text)", formula="=B~1+D~1", ans="#VALUE!"),
             dict(label="#NAME?: =SUMM(B~1) (misspelt function)", formula=None, ans="#NAME?")]),
    T("1.7.13", "Copying and Extending Formulas Across Data", "Write once, double-click the fill handle to copy down.",
      data=[dict(rows=[["Item", "Price", "Qty", "Total"], ["Rice", 45000, 2, None], ["Beans", 30000, 1, None], ["Oil", 12500, 3, None]],
                 fmts={"Price": "naira", "Total": "naira"})],
      tasks=[("Total for Rice in E~1: =C~1*D~1", "=C~1*D~1", "naira")],
      steps=[("Type the formula in E~1, then double-click its fill handle", "E~2 = ₦30,000, E~3 = ₦37,500")]),
    T("1.7.14", "Practical Multi-Sector Calculations", "One calculation per sector.",
      data=[["Sector", "Numerator", "Denominator"], ["Retail: margin", 186, 1460], ["University: pass rate", 3, 5], ["Hospital: occupancy", 52, 60]],
      tasks=[("Retail margin", "=C~1/D~1", "pct"), ("Pass rate", "=C~2/D~2", "pct"), ("Bed occupancy", "=C~3/D~3", "pct")]),
])

# ---------------------------------------------------------------------------------------------- 1.8
m18 = M("1.8 Excel Tables", "Module 1.8 Excel Tables", [
    T("1.8.1", "What is a Dataset?", "A dataset is a rectangle of related data: one header row, one record per row.", data=STORES),
    T("1.8.2", "Rows as Records, Columns as Variables", "Each row = one store; each column = one fact about it.", data=STORES,
      tasks=[("Number of records =ROWS(B~1:B~n)", "=ROWS(B~1:B~n)", "int"), ("Number of variables =COLUMNS(B~h:E~h)", "=COLUMNS(B~h:E~h)", "int")]),
    T("1.8.3", "Normal Range vs Excel Table", "Left: normal range. Right: Excel table (banded, filter buttons, a name).",
      data=[dict(rows=[["Store", "Sales"], ["Ikeja", 146], ["Lekki", 70]]),
            dict(rows=[["Store", "Sales"], ["Ikeja", 146], ["Lekki", 70]], at="E", table="tCompare")]),
    T("1.8.4", "Converting a Range to a Table with Ctrl+T", "Click inside the data and press Ctrl+T.", data=STORES,
      steps=[("Click B~1 > Ctrl+T > tick 'My table has headers' > OK", "Banded rows, filter buttons, Table Design tab")]),
    T("1.8.5", "Creating and Formatting Excel Tables", "Change the style and banding from Table Design.",
      data=[dict(rows=STORES, table="tStyle")],
      steps=[("Click in the table > Table Design > pick another style", "New colours, same data"),
             ("Table Design > untick Banded Rows", "Stripes disappear")]),
    T("1.8.6", "Table Headers and Structured References", "Formulas can use table and column names: =SUM(tStores[Sales_m]).",
      data=[dict(rows=STORES, table="tStores")],
      tasks=[("=SUM(tStores[Sales_m])", "=SUM(tStores[Sales_m])", "int"), ("=AVERAGE(tStores[Sales_m])", "=AVERAGE(tStores[Sales_m])", "dec1"),
             ("=COUNTA(tStores[Store])", "=COUNTA(tStores[Store])", "int")]),
    T("1.8.7", "Sorting Data", "Sort largest to smallest by sales.", data=[dict(rows=STORES, table="tSort")],
      steps=[("Sales_m filter button > Sort Largest to Smallest", "Ikeja (146) first, Wuse (43) last")],
      result=[["Store", "Sales_m"], ["Ikeja", 146], ["GRA", 94], ["Lekki", 70], ["Rayfield", 66], ["Ewet", 57], ["Wuse", 43]]),
    T("1.8.8", "Filtering Data", "Show only one zone.", data=[dict(rows=STORES, table="tFilter")],
      steps=[("Zone filter button > tick only South-South > OK", "2 rows: Ewet and GRA")],
      tasks=[("=SUBTOTAL(109,tFilter[Sales_m]): 476 now; after the South-South filter it shows 151", "=SUBTOTAL(109,tFilter[Sales_m])", "int")]),
    T("1.8.9", "Removing Duplicates", "Data > Remove Duplicates keeps the first copy.",
      data=[dict(rows=[["Order", "Store", "Amount"], ["O1", "Ikeja", 500], ["O2", "Lekki", 300], ["O1", "Ikeja", 500], ["O3", "Wuse", 200]],
                 table="tDup", )],
      steps=[("Click in the table > Data > Remove Duplicates > OK", "1 duplicate removed, 3 unique values remain")],
      tasks=[("Total before removing duplicates", "=SUM(tDup[Amount])", "int")]),
    T("1.8.10", "Auto-Expansion and Calculated Columns", "Type below a table and it grows; a formula in one row fills the whole column.",
      data=[dict(rows=[["Item", "Price", "Qty"], ["Rice", 45000, 2], ["Oil", 12500, 3]], table="tCalc", fmts={"Price": "naira"})],
      steps=[("Type Total in E~h (next to Qty)", "The table grows to include the new column"),
             ("In E~1 type =[@Price]*[@Qty] and press Enter", "Both rows fill: ₦90,000 and ₦37,500"),
             ("Type Beans in B~3 (under the last row)", "The table grows one row; the Total formula copies down")]),
    T("1.8.11", "Table Design, Total Row and Naming Tables", "Name the table and switch on the Total Row.",
      data=[dict(rows=STORES, table="tTotal")],
      steps=[("Table Design > Table Name: type tZoneSales > Enter", "The table has a meaningful name"),
             ("Table Design > tick Total Row", "A Total row appears; pick Sum under Sales_m: 476")]),
    T("1.8.12", "Why Excel Tables Are Better Than Normal Ranges", "Formulas on a table include new rows automatically.",
      data=[dict(rows=[["Day", "Sales"], ["Mon", 120], ["Tue", 95]], table="tGrow")],
      tasks=[("=SUM(tGrow[Sales])", "=SUM(tGrow[Sales])", "int")],
      steps=[("Type Wed and 140 under the table", "The SUM becomes 355 with no edit")]),
])

# ---------------------------------------------------------------------------------------------- 1.9
m19 = M("1.9 Tidy Data Laws", "Module 1.9 Tidy Data Laws", [
    T("1.9.1", "The Tidy Data Foundation", "Tidy = every row a record, every column a variable, every cell one value. "
      "Tidy data works with sorting, filters, tables and PivotTables."),
    T("1.9.2", "Law 1: One Record per Row", "Untidy: two students in one row. Tidy: one each.",
      data=[dict(rows=[["Student 1", "Score 1", "Student 2", "Score 2"], ["Ada", 72, "Bayo", 48]], caption="Untidy"),
            dict(rows=[["Student", "Score"], ["Ada", 72], ["Bayo", 48]], at="H", caption="Tidy")],
      tasks=[("Average from the tidy layout =AVERAGE(I~1:I~2)", "=AVERAGE(I~1:I~2)", "int")]),
    T("1.9.3", "Law 2: One Variable per Column", "Untidy: months as columns. Tidy: a Month column and a Sales column.",
      data=[dict(rows=[["Store", "Jan", "Feb"], ["Ikeja", 12, 14]], caption="Untidy (wide)"),
            dict(rows=[["Store", "Month", "Sales"], ["Ikeja", "Jan", 12], ["Ikeja", "Feb", 14]], at="G", caption="Tidy (long)")]),
    T("1.9.4", "Law 3: Atomic Values (One Value per Cell)", "Split 'Ikeja, Lagos' into Store and City.",
      data=[["Location", "Store", "City"], ["Ikeja, Lagos", None, None], ["Wuse, Abuja", None, None]],
      tasks=[("Store from B~1: =LEFT(B~1,FIND(\",\",B~1)-1)", "=LEFT(B~1,FIND(\",\",B~1)-1)", "gen")],
      steps=[("Select B~1:B~2 > Data > Text to Columns > Delimited > Comma", "Store and City in separate columns")]),
    T("1.9.5", "Law 4: One Header Row", "Two header rows break tables and PivotTables. Combine them into one.",
      data=[dict(rows=[["Sales", "Sales"], ["2024", "2025"], [100, 120]], no_header=False, caption="Untidy: 2 header rows"),
            dict(rows=[["Sales_2024", "Sales_2025"], [100, 120]], at="F", caption="Tidy: 1 header row")]),
    T("1.9.6", "Law 5: No Spacer Rows or Blank Columns", "A blank row splits the data: Ctrl+T and sorting stop at it.",
      data=[dict(rows=[["Day", "Sales"], ["Mon", 120], [None, None], ["Tue", 95]])],
      steps=[("Click B~1 > Ctrl+T", "Excel only selects down to the blank row"), ("Delete the blank row, try again", "The whole list is selected")]),
    T("1.9.7", "Law 6: ISO Dates (yyyy-mm-dd)", "03/04/2025: March or April? yyyy-mm-dd is never ambiguous.",
      data=[dict(rows=[["Date"], [D(2025, 4, 3)]], fmts={"Date": "date"})],
      tasks=[("Month number =MONTH(B~1)", "=MONTH(B~1)", "int")]),
    T("1.9.8", "Law 7: Missing Values: Blank vs Zero", "Blank = unknown; 0 = measured as zero. They change the average.",
      data=[["Blank version", "Zero version"], [10, 10], [None, 0], [20, 20]],
      tasks=[("Average with a blank", "=AVERAGE(B~1:B~n)", "int"), ("Average with a zero", "=AVERAGE(C~1:C~n)", "dec1")]),
    T("1.9.9", "Law 8: Separate Raw Data from Reports", "Keep raw data on its own sheet; reports only point to it."),
    T("1.9.10", "Law 9: Control Your Vocabulary", "'South-West', 'SW' and 'South West' count as three different zones.",
      data=[["Zone"], ["South-West"], ["SW"], ["South West"], ["South-West"]],
      tasks=[("Rows exactly 'South-West' =COUNTIF(B~1:B~n,\"South-West\")", "=COUNTIF(B~1:B~n,\"South-West\")", "int")],
      steps=[("Data > Data Validation > List: South-West,South-South,North-Central", "Only allowed spellings can be entered")]),
    T("1.9.11", "Law 10: Store Calculations, Not Typed Results", "A typed total goes stale; a formula stays right.",
      data=[dict(rows=[["Day", "Sales"], ["Mon", 120], ["Tue", 95], ["Typed total", 200]], hl={(3, 1)})],
      tasks=[("Formula total =SUM(C~1:C~2)", "=SUM(C~1:C~2)", "int")]),
    T("1.9.12", "Laws 11 and 12: No Merged Cells; Document Everything", "Unmerge cells; add a notes row or a README sheet "
      "saying source, date and meaning of each column.",
      data=[["Column", "Meaning", "Source"], ["Sales_m", "Sales in ₦ millions", "POS export, 2025"]],
      steps=[("Select merged cells > Home > Merge & Center (click to unmerge)", "Each cell is separate again")]),
])

MODULES = [m11, m12, m13, m14, m15, m16, m17, m18, m19]
