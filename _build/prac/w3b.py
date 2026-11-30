"""Week 3 tutor practicals, part B: 3.7 chart types, 3.8 dashboard build, 3.9 blueprints, 3.10 files to dashboards.

xlsxwriter draws the classic charts (column, bar, line, area, pie, doughnut, scatter, combo). The newer Excel chart
types (waterfall, funnel, treemap, histogram, box & whisker) and sparklines are inserted live by the tutor from the
small data block: that is exactly the click being taught."""
from datetime import date as D

from pkit import M, T

ZONE = [["Zone", "Sales"], ["South-West", 1050], ["South-South", 950], ["North-Central", 700], ["North-West", 420]]
MONTH = [["Month", "Sales"], ["Jan", 950], ["Feb", 1000], ["Mar", 750], ["Apr", 1120], ["May", 1260], ["Jun", 1180]]
col_zone = dict(type="column", cats="B~1:B~n", vals=["C~1:C~n"], title="South-West sells the most")


def ch(c, title, note, data, chart=None, steps=None, tasks=None, **kw):
    return T(c, title, note, data=data, chart=chart, steps=steps, tasks=tasks, **kw)


m37 = M("3.7 Chart Types", "Module 3.7 Chart Types", [
    ch("3.7.1", "What Makes a Chart Effective", "One message, the right chart type, a title that says the finding, no clutter.", ZONE, col_zone),
    ch("3.7.2", "Chart Anatomy Overview", "Chart area, plot area, axes, gridlines, legend, data labels, title.", ZONE, col_zone,
       steps=[("Click the chart > Format tab > Current Selection drop-down", "Every part of the chart is listed by name")]),
    ch("3.7.3", "Chart Area and Plot Area", "Chart area = the whole box. Plot area = where the bars are drawn.", ZONE, col_zone,
       steps=[("Click the chart's white edge", "Chart Area selected (8 handles around the box)"), ("Click inside, between the bars", "Plot Area selected (an inner box)")]),
    ch("3.7.4", "Category and Value Axes", "Category axis = labels (zones). Value axis = numbers. Start the value axis at 0 for columns.", ZONE,
       dict(col_zone, title="Sales by zone", x_title="Zone", y_title="Sales (₦)"),
       steps=[("Double-click the value axis > Axis Options > Minimum: 0", "Bars are compared fairly")]),
    ch("3.7.5", "Gridlines and Tick Marks", "Light gridlines help reading; delete them if you add data labels.", ZONE, col_zone,
       steps=[("Click a gridline > Delete", "Cleaner chart"), ("Chart + > Gridlines > tick to bring back", "Gridlines return")]),
    ch("3.7.6", "The Legend", "Needed only with 2+ series. With one series, delete it and say it in the title.",
       [["Month", "2024", "2025"], ["Jan", 200, 750], ["Feb", 300, 800], ["Mar", 250, 150]],
       dict(type="column", cats="B~1:B~n", vals=["C~1:C~n", "D~1:D~n"], names=["2024", "2025"], title="2025 beat 2024 in Jan and Feb", legend=True)),
    ch("3.7.7", "Data Labels, Data Tables and Value Readability", "Data labels put the number on the bar.", ZONE,
       dict(col_zone, labels=True), steps=[("Chart + > Data Table", "A table of values under the axis (use rarely)")]),
    ch("3.7.8", "Titles, Subtitles and Annotations", "Title = the finding. Subtitle = what and when. Annotate the one point that matters.", MONTH,
       dict(type="line", cats="B~1:B~n", vals=["C~1:C~n"], title="May was the best month"),
       steps=[("Click the May point twice > + > Data Label", "Only May is labelled")]),
    T("3.7.9", "Choosing the Right Chart Type", "Pick by the question.",
      data=[["Question", "Chart"], ["Compare items", "Column / bar"], ["Change over time", "Line"], ["Part of a whole (≤ 5 parts)", "Pie / doughnut"],
            ["Relationship between two numbers", "Scatter"], ["Distribution", "Histogram / box"], ["What adds up to the total", "Waterfall"]]),
    ch("3.7.10", "Column Chart", "Compare a few items; vertical bars.", ZONE, col_zone),
    ch("3.7.11", "Bar Chart", "Long labels or many items; horizontal bars. Sort largest at the top.", ZONE,
       dict(type="bar", cats="B~1:B~n", vals=["C~1:C~n"], title="Sales by zone"),
       steps=[("Double-click the category axis > Categories in reverse order", "South-West at the top")]),
    ch("3.7.12", "Line Chart", "Change over time.", MONTH, dict(type="line", cats="B~1:B~n", vals=["C~1:C~n"], title="Sales rose after March")),
    ch("3.7.13", "Area Chart", "Like a line, filled: shows volume over time.", MONTH, dict(type="area", cats="B~1:B~n", vals=["C~1:C~n"], title="Monthly sales volume")),
    ch("3.7.14", "Pie Chart", "Parts of one whole; 5 slices or fewer.", ZONE, dict(type="pie", cats="B~1:B~n", vals=["C~1:C~n"], title="Share of sales", labels="pct"),
       tasks=[("South-West share =C~1/SUM(C~1:C~n)", "=C~1/SUM(C~1:C~n)", "pct")]),
    ch("3.7.15", "Doughnut Chart", "A pie with a hole: put the total in the middle.", ZONE,
       dict(type="doughnut", cats="B~1:B~n", vals=["C~1:C~n"], title="Share of sales", labels="pct"),
       tasks=[("Total for the centre label =SUM(C~1:C~n)", "=SUM(C~1:C~n)", "int")]),
    ch("3.7.16", "Scatter Chart", "Two numbers per item: does one rise with the other?",
       [["Store", "Ad spend", "Sales"], ["Ikeja", 50, 1050], ["Ewet", 40, 950], ["Wuse", 30, 700], ["Kano", 20, 420], ["Jos", 25, 560]],
       dict(type="scatter", cats="C~1:C~n", vals=["D~1:D~n"], title="More ad spend, more sales", trend=True, x_title="Ad spend", y_title="Sales"),
       tasks=[("Correlation =CORREL(C~1:C~n,D~1:D~n)", "=CORREL(C~1:C~n,D~1:D~n)", "dec2")]),
    ch("3.7.17", "Combo Chart with Secondary Axis", "Two different scales: sales (columns) and margin % (line, right axis).",
       [dict(rows=[["Month", "Sales", "Margin"], ["Jan", 950, 0.12], ["Feb", 1000, 0.15], ["Mar", 750, 0.09], ["Apr", 1120, 0.14]], fmts={"Margin": "pct0"})],
       dict(type="column", cats="B~1:B~n", vals=["C~1:C~n"], names=["Sales"], title="Sales and margin", combo=dict(vals="D~1:D~n", name="Margin", axis="Margin"))),
    ch("3.7.18", "Waterfall Chart", "Shows how a start value moves to an end value.",
       [["Step", "Amount"], ["Revenue", 1000], ["Cost of goods", -450], ["Staff", -200], ["Rent", -100], ["Profit", 250]],
       steps=[("Select B~h:C~n > Insert > Waterfall", "Up and down bars"), ("Click the Profit bar twice > right-click > Set as total", "Profit stands on the axis")],
       tasks=[("Check profit =SUM(C~1:C~4)", "=SUM(C~1:C~4)", "int")]),
    ch("3.7.19", "Funnel Chart", "Stages that get smaller.",
       [["Stage", "People"], ["Visited", 1000], ["Added to cart", 300], ["Checked out", 120], ["Paid", 100]],
       steps=[("Select B~h:C~n > Insert > Funnel", "Widest bar on top")], tasks=[("Visit-to-paid rate =C~4/C~1", "=C~4/C~1", "pct")]),
    ch("3.7.20", "Treemap Chart", "Nested rectangles sized by value.",
       [["Zone", "Store", "Sales"], ["South-West", "Ikeja", 650], ["South-West", "Lekki", 400], ["South-South", "Ewet", 950], ["North-Central", "Wuse", 700]],
       steps=[("Select B~h:D~n > Insert > Treemap", "One box per store, grouped by zone")]),
    ch("3.7.21", "Histogram Chart", "How values are spread: counts per bin.",
       [["Score"], [45], [52], [58], [61], [64], [67], [70], [72], [78], [85]],
       steps=[("Select B~h:B~n > Insert > Histogram > double-click the axis > Bin width 10", "Bins with counts (most scores in the 60s and 70s)")],
       tasks=[("Excel twin: scores 60-69 =COUNTIFS(B~1:B~n,\">=60\",B~1:B~n,\"<70\")", "=COUNTIFS(B~1:B~n,\">=60\",B~1:B~n,\"<70\")", "int")]),
    ch("3.7.22", "Box and Whisker Chart", "Median, quartiles and outliers in one picture.",
       [["Days"], [2], [3], [3], [4], [5], [5], [6], [7], [21]],
       steps=[("Select B~h:B~n > Insert > Box and Whisker", "A box from 3 to 6 and a dot at 21 (outlier)")],
       tasks=[("Median =MEDIAN(B~1:B~n)", "=MEDIAN(B~1:B~n)", "dec1"), ("Q1 =QUARTILE.INC(B~1:B~n,1)", "=QUARTILE.INC(B~1:B~n,1)", "dec1"),
              ("Q3 =QUARTILE.INC(B~1:B~n,3)", "=QUARTILE.INC(B~1:B~n,3)", "dec1")]),
    ch("3.7.23", "Sparklines", "A tiny chart in one cell, one per row.",
       [["Store", "Jan", "Feb", "Mar", "Apr", "Trend"], ["Ikeja", 300, 350, 410, 380, None], ["Ewet", 600, 500, 450, 420, None], ["Wuse", 200, 260, 300, 350, None]],
       steps=[("Select G~1:G~n > Insert > Line (Sparklines) > Data Range C~1:F~n > OK", "A small trend line in each Trend cell"),
              ("Sparkline tab > tick High Point", "The best month is marked")]),
])

KP = [["Month", "Sales", "Orders", "Target"], ["Jan", 950, 19, 900], ["Feb", 1000, 20, 1000], ["Mar", 750, 16, 950]]
m38 = M("3.8 Dashboard Build", "Module 3.8 Dashboard Build", [
    T("3.8.1", "What Is a Dashboard?", "One screen that answers a few key questions at a glance, and lets the user filter."),
    T("3.8.2", "Dashboard Design Principles", "Most important top-left; few colours; same scale for things compared; no 3-D.",
      data=[["Do", "Don't"], ["3-5 KPIs at the top", "15 KPIs"], ["One accent colour", "Rainbow colours"], ["Titles that state findings", "'Chart 3'"]]),
    T("3.8.3", "Planning: Audience, Questions and Decisions", "Write down who reads it, what they ask, what they decide.",
      data=[["Audience", "Question", "Decision"], ["Regional manager", "Which zone is behind target?", "Where to send stock"],
            ["CEO", "Are we growing?", "Budget for next quarter"]]),
    T("3.8.4", "Grid and Layout", "Use a grid: KPI cards in row 1, two charts in row 2, detail table in row 3.",
      steps=[("Select columns B:Q > set width 3; hold Alt while dragging charts", "Charts snap to the cell grid")]),
    T("3.8.5", "Colour System", "Grey for context, one brand colour for the data, red/green only for good/bad.",
      data=[["Use", "Colour", "Hex"], ["Main data", "Teal", "#0E6E6E"], ["Context", "Grey", "#BFBFBF"], ["Bad", "Red", "#C00000"], ["Good", "Green", "#2E7D32"]]),
    T("3.8.6", "Typography and Label Hierarchy", "Title 18, KPI number 24 bold, labels 10 grey. Never more than 2 fonts."),
    T("3.8.7", "KPI Cards", "Big number + label + comparison.", data=KP,
      tasks=[("Sales Q1 =SUM(C~1:C~n)", "=SUM(C~1:C~n)", "int"), ("vs target =SUM(C~1:C~n)/SUM(E~1:E~n)-1", "=SUM(C~1:C~n)/SUM(E~1:E~n)-1", "pct"),
             ("Card text =\"₦\"&TEXT(SUM(C~1:C~n),\"#,##0\")&\" sales\"", "=\"₦\"&TEXT(SUM(C~1:C~n),\"#,##0\")&\" sales\"", "gen")],
      steps=[("Insert > Shapes > Rectangle > click in the formula bar > type = then click the card-text cell > Enter", "The shape shows the live number")]),
    T("3.8.8", "Selecting the Right Chart per KPI", "Trend → line; vs target → column + target line; share → doughnut.", data=KP,
      chart=dict(type="column", cats="B~1:B~n", vals=["C~1:C~n"], names=["Sales"], title="March missed target", combo=dict(vals="E~1:E~n", name="Target", y2=False))),
    T("3.8.9", "Slicers", "Clickable filter buttons for PivotTables and tables.",
      data=[dict(rows=[["Zone", "Store", "Sales"], ["South-West", "Ikeja", 650], ["South-West", "Lekki", 400], ["South-South", "Ewet", 950]], table="tSlice")],
      steps=[("Click in tSlice > Table Design > Insert Slicer > Zone", "Two buttons"), ("Click South-South", "Only Ewet shows")]),
    T("3.8.10", "Connecting One Slicer to Multiple PivotTables", "Report Connections makes one slicer drive several PivotTables.",
      data=[dict(rows=[["Zone", "Store", "Sales"], ["South-West", "Ikeja", 650], ["South-West", "Lekki", 400], ["South-South", "Ewet", 950]], table="tSlice2")],
      steps=[("Make two PivotTables from tSlice2 (by Store, by Zone) > insert a Zone slicer on one", "Slicer filters only one PivotTable"),
             ("Right-click the slicer > Report Connections > tick both", "Both PivotTables follow the slicer")]),
    T("3.8.11", "Timelines", "A date slider for PivotTables.",
      data=[dict(rows=[["Date", "Sales"], [D(2025, 1, 5), 300], [D(2025, 2, 3), 200], [D(2025, 3, 2), 150]], table="tTime", fmts={"Date": "date"})],
      steps=[("PivotTable from tTime > PivotTable Analyze > Insert Timeline > Date", "A month bar"), ("Click Feb", "200")]),
    T("3.8.12", "Report Filters versus Slicers", "Same filtering; slicers are visible and clickable, filters are compact.",
      data=[["", "Report filter", "Slicer"], ["Shows what is selected", "Only '(Multiple Items)'", "Yes, highlighted"], ["Drives several PivotTables", "No", "Yes"]]),
    T("3.8.13", "Interaction Design and Drill-Down", "Double-click a PivotTable number to see the rows behind it; +/- to expand levels.",
      data=[dict(rows=[["Zone", "Store", "Sales"], ["South-West", "Ikeja", 650], ["South-West", "Lekki", 400], ["South-South", "Ewet", 950]], table="tDrill")],
      steps=[("PivotTable from tDrill: Zone then Store in Rows > double-click the South-West total", "A new sheet with the 2 South-West rows")]),
    T("3.8.14", "Assembling the Dashboard Sheet", "New sheet 'Dashboard': cards, charts, slicers; hide gridlines and headings.",
      steps=[("View > untick Gridlines and Headings", "A clean canvas"), ("Cut each PivotChart (Ctrl+X) and paste on Dashboard", "Charts keep working")]),
    T("3.8.15", "Printing, PDF Export and Page Setup", "Set the print area and fit to one page before exporting.",
      steps=[("Select the dashboard > Page Layout > Print Area > Set; Orientation Landscape; Width 1 page", "Preview shows one page"),
             ("File > Export > Create PDF/XPS", "A one-page PDF")]),
    T("3.8.16", "Accessibility", "Alt text on charts, enough contrast, do not rely on colour alone.",
      steps=[("Right-click a chart > Edit Alt Text > 'Column chart: South-West highest at ₦1,050'", "Screen readers can describe the chart"),
             ("Review > Check Accessibility", "A list of issues to fix")]),
    T("3.8.17", "Dashboard QA Checklist", "Check before you send.", data=KP,
      tasks=[("KPI total ties to source =SUM(C~1:C~n)=2700", "=SUM(C~1:C~n)=2700", "gen")],
      steps=[("Click every slicer button once", "Every chart reacts, no blanks"), ("Data > Refresh All", "Numbers unchanged")]),
])

m39 = M("3.9 Blueprints", "Module 3.9 Dashboard Blueprints", [
    T("3.9.1", "Blueprint 1: SuperMart Retail Sales Dashboard", "Cards: Sales, Orders, AOV, Return rate. Charts: monthly line, zone bar. Slicers: Zone, Category.",
      data=[["Row", "Left", "Right"], ["1", "KPI cards ×4", ""], ["2", "Sales by month (line)", "Sales by zone (bar)"], ["3", "Top 5 products (table)", "Slicers"]]),
    T("3.9.2", "Blueprint 2: Kingsway University Progression Dashboard", "Cards: Students, Pass rate, Average score, At risk. Charts: pass rate by faculty, score histogram.",
      data=[["Row", "Left", "Right"], ["1", "KPI cards ×4", ""], ["2", "Pass rate by faculty (column)", "Score distribution (histogram)"], ["3", "At-risk list", "Slicers: Level, Faculty"]]),
    T("3.9.3", "Blueprint 3: Mercyland Hospital Operations Dashboard", "Cards: Admissions, ALOS, Occupancy, Readmission. Charts: admissions trend, ALOS by ward.",
      data=[["Row", "Left", "Right"], ["1", "KPI cards ×4", ""], ["2", "Admissions by month (line)", "ALOS by ward (bar)"], ["3", "Box plot of stay", "Slicers: Ward, Month"]]),
])

EXT = [["visit_id", "ward", "admit", "discharge", "readmit"],
       ["V1", "Iroko", "2025-03-01", "2025-03-04", "No"], ["V2", "Obeche", "2025-03-02", "2025-03-09", "Yes"],
       ["V2", "Obeche", "2025-03-02", "2025-03-09", "Yes"], ["V3", "iroko ", "2025-03-05", "2025-03-07", "No"], ["V4", "Mahogany", "2025-03-06", None, "No"]]
m310 = M("3.10 Files to Dashboards", "Module 3.10 From Files to Dashboards", [
    T("3.10.1", "Beginner: profile the extract before loading", "Count rows, duplicates and blanks first.", data=EXT,
      tasks=[("Rows =ROWS(B~1:B~n)", "=ROWS(B~1:B~n)", "int"), ("Duplicate visit_ids =ROWS(B~1:B~n)-ROWS(UNIQUE(B~1:B~n))", "=ROWS(B~1:B~n)-ROWS(UNIQUE(B~1:B~n))", "int"),
             ("Blank discharge dates =COUNTBLANK(E~1:E~n)", "=COUNTBLANK(E~1:E~n)", "int"), ("Ward spellings (there are only 3 wards) =ROWS(UNIQUE(C~1:C~n))", "=ROWS(UNIQUE(C~1:C~n))", "int")]),
    T("3.10.2", "Beginner: import the extract into DB Browser", "Save as CSV, then File > Import > Table from CSV file.",
      steps=[("Copy B~h:F~n to Notepad (tab-separated) > save visits.csv", "A text file"),
             ("DB Browser > File > Import > Table from CSV > visits.csv > tick 'Column names in first line'", "Table visits with 5 rows")]),
    T("3.10.3", "Intermediate: simple SQL checks, then clean in Power Query", "Find problems with SQL, fix them in Power Query.",
      data=[dict(rows=[["SQL check"], ["SELECT visit_id, COUNT(*) FROM visits GROUP BY visit_id HAVING COUNT(*) > 1;"],
                       ["SELECT * FROM visits WHERE discharge IS NULL OR discharge = '';"]], code=True, plain_header=True)],
      steps=[("Run each check in DB Browser", "V2 appears twice; V4 has no discharge"),
             ("Power Query: Remove Duplicates; ward > Trim > Capitalize Each Word; filter out blank discharge", "3 clean visits")],
      result=[["visit_id", "ward", "admit", "discharge", "readmit"], ["V1", "Iroko", "2025-03-01", "2025-03-04", "No"],
              ["V2", "Obeche", "2025-03-02", "2025-03-09", "Yes"], ["V3", "Iroko", "2025-03-05", "2025-03-07", "No"]]),
    T("3.10.4", "Intermediate: hospital KPIs with a PivotTable", "On the clean rows: ALOS and readmission rate.",
      data=[dict(rows=[["visit_id", "ward", "days", "readmit"], ["V1", "Iroko", 3, "No"], ["V2", "Obeche", 7, "Yes"], ["V3", "Iroko", 2, "No"]], table="tVisits")],
      tasks=[("ALOS =AVERAGE(tVisits[days])", "=AVERAGE(tVisits[days])", "dec2"),
             ("Readmission rate =COUNTIF(tVisits[readmit],\"Yes\")/ROWS(tVisits[readmit])", "=COUNTIF(tVisits[readmit],\"Yes\")/ROWS(tVisits[readmit])", "pct")],
      steps=[("PivotTable: ward to Rows, days to Values > Average", "Iroko 2.5, Obeche 7")]),
    T("3.10.5", "Advanced practical: reconcile a governed dashboard", "The dashboard card must equal the source. If not, find the gap.",
      data=[["Source", "Value"], ["Rows in extract", 5], ["Duplicates removed", 1], ["Blank discharge removed", 1], ["Dashboard admissions card", 3]],
      tasks=[("Expected card =C~1-C~2-C~3", "=C~1-C~2-C~3", "int"), ("Reconciles? =C~1-C~2-C~3=C~4", "=C~1-C~2-C~3=C~4", "gen")]),
])

MODULES = [m37, m38, m39, m310]
