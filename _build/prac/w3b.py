"""Week 3 tutor practicals, part B: 3.7 chart types, 3.8 dashboard build, 3.9 blueprints, 3.10 files to dashboards.

xlsxwriter draws the classic charts (column, bar, line, area, pie, doughnut, scatter, combo). The newer Excel chart
types (waterfall, funnel, treemap, histogram, box & whisker) and sparklines are inserted live by the tutor from the
data block: that is exactly the click being taught. Every chart title and every 'you should see' number is computed."""
from datetime import date as D

import pandas as pd

from pdata import CAMP, HOSP, PRODUCTS, RETAIL, UNIV, blk, fmts_of, rows
from pkit import M, T
from w3a import MON

NF = {"Sales": "naira"}


def ng(x):
    return f"₦{x:,.0f}"


R = RETAIL.copy()
R["Mon"] = pd.to_datetime(R.OrderDate).dt.strftime("%b")
MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
_z = R.groupby("Zone").Sales.sum().sort_values(ascending=False)
ZONE = [["Zone", "Sales"]] + [[k, int(v)] for k, v in _z.items()]
_m = R.groupby("Mon").Sales.sum().reindex(MN)
MONTH = [["Month", "Sales"]] + [[k, int(v)] for k, v in _m.items()]
TOPZ, BEST, WORST = _z.index[0], _m.idxmax(), _m.idxmin()
zone_blk = dict(rows=ZONE, fmts=NF)
mon_blk = dict(rows=MONTH, fmts=NF)
col_zone = dict(type="column", cats="B~1:B~n", vals=["C~1:C~n"], title=f"{TOPZ} sells the most")


def ch(c, title, note, data, chart=None, steps=None, tasks=None, **kw):
    return T(c, title, note, data=data, chart=chart, steps=steps, tasks=tasks, **kw)


# legend / combo / waterfall / treemap / sparklines / distributions
_cost = R.Product.map(dict(zip(PRODUCTS.Product, PRODUCTS.UnitCost))) * R.Qty
_mm = pd.DataFrame({"Sales": R.groupby("Mon").Sales.sum(), "Cost": _cost.groupby(R.Mon).sum()}).reindex(MN)
MARG = [["Month", "Sales", "Margin"]] + [[k, int(r.Sales), round(1 - r.Cost / r.Sales, 4)] for k, r in _mm.iterrows()]
REV, COGS = int(R.Sales.sum()), int(_cost.sum())
WF = [["Step", "Amount"], ["Revenue", REV], ["Cost of goods", -COGS], ["Staff", -950000], ["Rent", -420000], ["Logistics", -180000]]
WF.append(["Profit", sum(r[1] for r in WF[1:])])
FUN = [["Stage", "Visitors"], ["Visited site", 48000], ["Viewed a product", 21500], ["Added to cart", 6200], ["Checked out", 2300], ["Paid", 1840]]
_tm = R.groupby(["Zone", "Store"]).Sales.sum().reset_index().sort_values(["Zone", "Sales"], ascending=[True, False])
_sp = R.pivot_table(index="Store", columns="Mon", values="Sales", aggfunc="sum").reindex(columns=MN).fillna(0).astype(int)
SPARK = [["Store", *MN, "Trend"]] + [[k, *[int(v) for v in r], None] for k, r in _sp.iterrows()]
_up = [k for k, r in _sp.iterrows() if r.iloc[-1] > r.iloc[0]]
SCORES = UNIV[["MatricNo", "Faculty", "Total"]]
# Excel histogram with Bin width 10 and Underflow bin 50: bars <=50, (50,60], (60,70], (70,80] (right-closed, like Excel)
_HB = [40, 50, 60, 70, 80]
_bins = pd.cut(SCORES.Total, _HB, right=True, include_lowest=True).value_counts().sort_index()
_topbin = _bins.idxmax()
assert int((_bins == _bins.max()).sum()) == 1
_tl, _tr = int(_topbin.left), int(_topbin.right)
LOS = HOSP[["PatientID", "Ward", "LOS"]]
_q1, _md, _q3 = (float(LOS.LOS.quantile(q)) for q in (0.25, 0.5, 0.75))
_out = LOS.LOS[LOS.LOS > _q3 + 1.5 * (_q3 - _q1)]
_prod = R.groupby("Product").Sales.sum().sort_values(ascending=False)
_corr = CAMP[["Spend", "Sales"]].corr().iloc[0, 1]
DIST = [["Range", "What it is"], ["Q1 to Q3", "the middle half of patients"], ["Line in the box", "the median stay"]]

m37 = M("3.7 Chart Types", "Module 3.7 Chart Types", [
    ch("3.7.1", "What Makes a Chart Effective", "One message, the right chart type, a title that says the finding, no clutter. SuperMart "
       "sales by zone, Jan-Jun 2025 (from 80 orders):", [zone_blk], col_zone),
    ch("3.7.2", "Chart Anatomy Overview", "Chart area, plot area, axes, gridlines, legend, data labels, title.", [zone_blk], col_zone,
       steps=[("Click the chart > Format tab > Current Selection drop-down", "Every part of the chart is listed by name")]),
    ch("3.7.3", "Chart Area and Plot Area", "Chart area = the whole box. Plot area = where the bars are drawn.", [zone_blk], col_zone,
       steps=[("Click the chart's white edge", "Chart Area selected (8 handles around the box)"), ("Click inside, between the bars", "Plot Area selected (an inner box)")]),
    ch("3.7.4", "Category and Value Axes", "Category axis = labels (zones). Value axis = numbers. Start the value axis at 0 for columns.", [zone_blk],
       dict(col_zone, title="Sales by zone", x_title="Zone", y_title="Sales (₦)"),
       steps=[("Double-click the value axis > Axis Options > Minimum: 0", "Bars are compared fairly")]),
    ch("3.7.5", "Gridlines and Tick Marks", "Light gridlines help reading; delete them if you add data labels.", [zone_blk], col_zone,
       steps=[("Click a gridline > Delete", "Cleaner chart"), ("Chart + > Gridlines > tick to bring back", "Gridlines return")]),
    ch("3.7.6", "The Legend", "Needed only with 2+ series. With one series, delete it and say it in the title.",
       [dict(rows=MON, fmts={"2024": "naira", "2025": "naira"})],
       dict(type="column", cats="B~1:B~n", vals=["C~1:C~n", "D~1:D~n"], names=["2024", "2025"],
            title=f"2025 beat 2024 in {sum(r[2] > r[1] for r in MON[1:])} of 6 months", legend=True)),
    ch("3.7.7", "Data Labels, Data Tables and Value Readability", "Data labels put the number on the bar.", [zone_blk],
       dict(col_zone, labels=True), steps=[("Chart + > Data Table", "A table of values under the axis (use rarely)")]),
    ch("3.7.8", "Titles, Subtitles and Annotations", "Title = the finding. Subtitle = what and when. Annotate the one point that matters.", [mon_blk],
       dict(type="line", cats="B~1:B~n", vals=["C~1:C~n"], title=f"{BEST} was the best month"),
       steps=[(f"Click the {BEST} point twice > + > Data Label", f"Only {BEST} is labelled ({ng(_m.max())})")]),
    T("3.7.9", "Choosing the Right Chart Type", "Pick by the question.",
      data=[["Question", "Chart"], ["Compare items", "Column / bar"], ["Change over time", "Line"], ["Part of a whole (≤ 5 parts)", "Pie / doughnut"],
            ["Relationship between two numbers", "Scatter"], ["Distribution", "Histogram / box"], ["What adds up to the total", "Waterfall"]]),
    ch("3.7.10", "Column Chart", "Compare a few items; vertical bars.", [zone_blk], col_zone),
    ch("3.7.11", "Bar Chart", "Long labels or many items; horizontal bars. Sort largest at the top. Sales by product:",
       [dict(rows=[["Product", "Sales"]] + [[k, int(v)] for k, v in _prod.items()], fmts=NF)],
       dict(type="bar", cats="B~1:B~n", vals=["C~1:C~n"], title=f"{_prod.index[0]} and {_prod.index[1]} lead sales"),
       steps=[("Double-click the category axis > Categories in reverse order", "The biggest product moves to the top")]),
    ch("3.7.12", "Line Chart", "Change over time.", [mon_blk], dict(type="line", cats="B~1:B~n", vals=["C~1:C~n"], title=f"Lowest month: {WORST}")),
    ch("3.7.13", "Area Chart", "Like a line, filled: shows volume over time.", [mon_blk], dict(type="area", cats="B~1:B~n", vals=["C~1:C~n"], title="Monthly sales volume")),
    ch("3.7.14", "Pie Chart", "Parts of one whole; 5 slices or fewer.", [zone_blk], dict(type="pie", cats="B~1:B~n", vals=["C~1:C~n"], title="Share of sales", labels="pct"),
       tasks=[(f"{TOPZ} share =C~1/SUM(C~1:C~n)", "=C~1/SUM(C~1:C~n)", "pct")]),
    ch("3.7.15", "Doughnut Chart", "A pie with a hole: put the total in the middle.", [zone_blk],
       dict(type="doughnut", cats="B~1:B~n", vals=["C~1:C~n"], title="Share of sales", labels="pct"),
       tasks=[("Total for the centre label =SUM(C~1:C~n)", "=SUM(C~1:C~n)", "naira")]),
    ch("3.7.16", "Scatter Chart", "Two numbers per item: does one rise with the other? Eight marketing campaigns:",
       [blk(CAMP, ["Campaign", "Spend", "Sales"])],
       dict(type="scatter", cats="C~1:C~n", vals=["D~1:D~n"], title=f"More spend, more sales (r = {_corr:.2f})", trend=True, x_title="Spend (₦)", y_title="Sales (₦)"),
       tasks=[("Correlation =CORREL(C~1:C~n,D~1:D~n)", "=CORREL(C~1:C~n,D~1:D~n)", "dec2")]),
    ch("3.7.17", "Combo Chart with Secondary Axis", "Two different scales: sales (columns, ₦) and gross margin % (line, right axis).",
       [dict(rows=MARG, fmts={"Sales": "naira", "Margin": "pct"})],
       dict(type="column", cats="B~1:B~n", vals=["C~1:C~n"], names=["Sales"], title="Sales and gross margin", combo=dict(vals="D~1:D~n", name="Margin", axis="Margin"))),
    ch("3.7.18", "Waterfall Chart", "Shows how a start value moves to an end value: Jan-Jun 2025 revenue to profit.", [dict(rows=WF, fmts={"Amount": "naira"})],
       steps=[("Select B~h:C~n > Insert > Waterfall", "Up and down bars"), ("Click the Profit bar twice > right-click > Set as total", f"Profit stands on the axis at {ng(WF[-1][1])}")],
       tasks=[("Check profit =SUM(C~1:C~5)", "=SUM(C~1:C~5)", "naira")]),
    ch("3.7.19", "Funnel Chart", "Stages that get smaller: SuperMart Online visitors, March 2025.", [dict(rows=FUN, fmts={"Visitors": "int"})],
       steps=[("Select B~h:C~n > Insert > Funnel", "Widest bar on top")],
       tasks=[("Visit-to-paid rate =C~5/C~1", "=C~5/C~1", "pct"), ("Cart-to-paid rate =C~5/C~3", "=C~5/C~3", "pct")]),
    ch("3.7.20", "Treemap Chart", "Nested rectangles sized by value: stores inside zones.", [blk(_tm)],
       steps=[("Select B~h:D~n > Insert > Treemap", f"One box per store, grouped by zone; {TOPZ} is the biggest block")]),
    ch("3.7.21", "Histogram Chart", "How values are spread: counts per bin. 50 students' total marks:", [blk(SCORES)],
       steps=[("Select D~h:D~n > Insert > Histogram > double-click the axis > Bin width 10; tick Underflow bin: 50",
               f"Bars ≤50, (50, 60], (60, 70], (70, 80]; the tallest is ({_tl}, {_tr}] with {_bins.max()} students")],
       tasks=[(f'Excel twin: scores {_tl + 1}-{_tr} =COUNTIFS(D~1:D~n,">{_tl}",D~1:D~n,"<={_tr}")',
               f'=COUNTIFS(D~1:D~n,">{_tl}",D~1:D~n,"<={_tr}")', "int")]),
    ch("3.7.22", "Box and Whisker Chart", "Median, quartiles and outliers in one picture: length of stay of 60 patients.", [blk(LOS)],
       steps=[("Select D~h:D~n > Insert > Box and Whisker",
               f"A box from about {_q1:g} to {_q3:g} days, median {_md:g}" + (f"; dots above the whisker for the {len(_out)} longest stays" if len(_out) else ""))],
       tasks=[("Median =MEDIAN(D~1:D~n)", "=MEDIAN(D~1:D~n)", "dec1"), ("Q1 =QUARTILE.INC(D~1:D~n,1)", "=QUARTILE.INC(D~1:D~n,1)", "dec1"),
              ("Q3 =QUARTILE.INC(D~1:D~n,3)", "=QUARTILE.INC(D~1:D~n,3)", "dec1")]),
    ch("3.7.23", "Sparklines", "A tiny chart in one cell, one per row: each store's monthly sales.",
       [dict(rows=SPARK, fmts={m: "int" for m in MN})],
       steps=[("Select I~1:I~n > Insert > Line (Sparklines) > Data Range C~1:H~n > OK", "A small trend line in each Trend cell"),
              ("Sparkline tab > tick High Point", "Each store's best month is marked"),
              ("Read the lines", f"{len(_up)} of {len(SPARK) - 1} stores ended June higher than January")]),
])

KPI = pd.DataFrame({"Month": MN, "Sales": [int(v) for v in _m], "Orders": [int(v) for v in R.groupby("Mon").size().reindex(MN)],
                    "Target": [3000000, 3000000, 3000000, 3000000, 3500000, 3500000]})
KP = rows(KPI)
_miss = [m for m, s, t in zip(KPI.Month, KPI.Sales, KPI.Target) if s < t]
SL = R.head(24)[["OrderID", "Zone", "Store", "Category", "Sales"]]
_slz = SL.Zone.value_counts()
_pick = _slz.index[-1]
TM = R.head(30)[["OrderID", "OrderDate", "Store", "Sales"]]
_feb = TM[pd.to_datetime(TM.OrderDate).dt.month == 2]
_sw = SL[SL.Zone == "South-West"]
m38 = M("3.8 Dashboard Build", "Module 3.8 Dashboard Build", [
    T("3.8.1", "What Is a Dashboard?", "One screen that answers a few key questions at a glance, and lets the user filter."),
    T("3.8.2", "Dashboard Design Principles", "Most important top-left; few colours; same scale for things compared; no 3-D.",
      data=[["Do", "Don't"], ["3-5 KPIs at the top", "15 KPIs"], ["One accent colour", "Rainbow colours"], ["Titles that state findings", "'Chart 3'"]]),
    T("3.8.3", "Planning: Audience, Questions and Decisions", "Write down who reads it, what they ask, what they decide.",
      data=[["Audience", "Question", "Decision"], ["Regional manager", "Which zone is behind target?", "Where to send stock"],
            ["CEO", "Are we growing?", "Budget for next quarter"], ["Store manager", "Which products sell slowly?", "What to discount"]]),
    T("3.8.4", "Grid and Layout", "Use a grid: KPI cards in row 1, two charts in row 2, detail table in row 3.",
      steps=[("Select columns B:Q > set width 3; hold Alt while dragging charts", "Charts snap to the cell grid")]),
    T("3.8.5", "Colour System", "Grey for context, one brand colour for the data, red/green only for good/bad.",
      data=[["Use", "Colour", "Hex"], ["Main data", "Teal", "#0E6E6E"], ["Context", "Grey", "#BFBFBF"], ["Bad", "Red", "#C00000"], ["Good", "Green", "#2E7D32"]]),
    T("3.8.6", "Typography and Label Hierarchy", "Title 18, KPI number 24 bold, labels 10 grey. Never more than 2 fonts."),
    T("3.8.7", "KPI Cards", "Big number + label + comparison. Monthly sales against target:", data=[blk(KPI)],
      tasks=[("Sales H1 =SUM(C~1:C~n)", "=SUM(C~1:C~n)", "naira"), ("vs target =SUM(C~1:C~n)/SUM(E~1:E~n)-1", "=SUM(C~1:C~n)/SUM(E~1:E~n)-1", "pct"),
             ('Card text ="₦"&TEXT(SUM(C~1:C~n),"#,##0")&" sales"', '="₦"&TEXT(SUM(C~1:C~n),"#,##0")&" sales"', "gen")],
      steps=[("Insert > Shapes > Rectangle > click in the formula bar > type = then click the card-text cell > Enter", "The shape shows the live number")]),
    T("3.8.8", "Selecting the Right Chart per KPI", "Trend → line; vs target → column + target line; share → doughnut.", data=[blk(KPI)],
      chart=dict(type="column", cats="B~1:B~n", vals=["C~1:C~n"], names=["Sales"],
                 title=(f"{len(_miss)} month(s) missed target: {', '.join(_miss)}" if _miss else "Every month hit target"),
                 combo=dict(vals="E~1:E~n", name="Target", y2=False))),
    T("3.8.9", "Slicers", "Clickable filter buttons for PivotTables and tables. 3.8.10 and 3.8.13 use this table too.",
      data=[blk(SL, table="tSlice")],
      steps=[("Click in tSlice > Table Design > Insert Slicer > Zone", f"{SL.Zone.nunique()} buttons"),
             (f"Click {_pick}", f"Only {_slz[_pick]} order{'s' * bool(_slz[_pick] != 1)} show")]),
    T("3.8.10", "Connecting One Slicer to Multiple PivotTables", "Report Connections makes one slicer drive several PivotTables. Use tSlice (3.8.9).",
      steps=[("Make two PivotTables from tSlice (Sales by Store, Sales by Category) > insert a Zone slicer on one", "Slicer filters only one PivotTable"),
             ("Right-click the slicer > Report Connections > tick both", "Both PivotTables follow the slicer")]),
    T("3.8.11", "Timelines", "A date slider for PivotTables.", data=[blk(TM, table="tTime")],
      steps=[("PivotTable from tTime (Sales in Values) > PivotTable Analyze > Insert Timeline > OrderDate", "A month bar"),
             ("Click FEB", f"{ng(_feb.Sales.sum())} from {len(_feb)} orders")]),
    T("3.8.12", "Report Filters versus Slicers", "Same filtering; slicers are visible and clickable, filters are compact.",
      data=[["", "Report filter", "Slicer"], ["Shows what is selected", "Only '(Multiple Items)'", "Yes, highlighted"], ["Drives several PivotTables", "No", "Yes"]]),
    T("3.8.13", "Interaction Design and Drill-Down", "Double-click a PivotTable number to see the rows behind it; +/- to expand levels. Use tSlice (3.8.9).",
      steps=[("PivotTable from tSlice: Zone then Store in Rows, Sales in Values > double-click the South-West total",
              f"A new sheet with the {len(_sw)} South-West orders ({ng(_sw.Sales.sum())})")]),
    T("3.8.14", "Assembling the Dashboard Sheet", "New sheet 'Dashboard': cards, charts, slicers; hide gridlines and headings.",
      steps=[("View > untick Gridlines and Headings", "A clean canvas"), ("Cut each PivotChart (Ctrl+X) and paste on Dashboard", "Charts keep working")]),
    T("3.8.15", "Printing, PDF Export and Page Setup", "Set the print area and fit to one page before exporting.",
      steps=[("Select the dashboard > Page Layout > Print Area > Set; Orientation Landscape; Width 1 page", "Preview shows one page"),
             ("File > Export > Create PDF/XPS", "A one-page PDF")]),
    T("3.8.16", "Accessibility", "Alt text on charts, enough contrast, do not rely on colour alone.",
      steps=[(f"Right-click a chart > Edit Alt Text > 'Column chart: {TOPZ} highest at {ng(_z.iloc[0])}'", "Screen readers can describe the chart"),
             ("Review > Check Accessibility", "A list of issues to fix")]),
    T("3.8.17", "Dashboard QA Checklist", f"Check before you send: the Sales card must equal the source total ({ng(REV)}).", data=[blk(KPI)],
      tasks=[(f"KPI total ties to source =SUM(C~1:C~n)={REV}", f"=SUM(C~1:C~n)={REV}", "gen")],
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

# ------------------------------------------------------------------------------------------- 3.10 hospital extract
_h = HOSP.head(16)
EXT = pd.DataFrame({"visit_id": [f"V{101 + i}" for i in range(16)], "ward": _h.Ward.tolist(), "admit": [str(d) for d in _h.AdmitDate],
                    "discharge": [str(d) for d in _h.DischargeDate], "readmit": _h.Readmitted.tolist()}).astype(object)
_iro = EXT.index[EXT.ward == "Iroko"][0]
_mah = EXT.index[EXT.ward == "Mahogany"][0] if (EXT.ward == "Mahogany").any() else EXT.index[EXT.ward == "Obeche"][0]
_good_m = EXT.ward[_mah]
EXT.loc[_iro, "ward"] = "Iroko "
EXT.loc[_mah, "ward"] = {"Mahogany": "Mahogony", "Obeche": "Obechi"}[_good_m]
EXT.loc[11, "discharge"] = None
EXT = pd.concat([EXT.iloc[:6], EXT.iloc[[2]], EXT.iloc[6:13], EXT.iloc[[9]], EXT.iloc[13:]]).reset_index(drop=True)
_spell = {"Iroko ": "Iroko", "Mahogony": "Mahogany", "Obechi": "Obeche"}
CLEAN = EXT.drop_duplicates().assign(ward=lambda d: d.ward.map(lambda w: _spell.get(w, w)))
CLEAN = CLEAN[CLEAN.discharge.notna()].reset_index(drop=True)
VIS = pd.DataFrame({"visit_id": CLEAN.visit_id, "ward": CLEAN.ward,
                    "days": [(pd.Timestamp(b) - pd.Timestamp(a)).days for a, b in zip(CLEAN.admit, CLEAN.discharge)], "readmit": CLEAN.readmit})
_alos = VIS.groupby("ward").days.mean()
_ndup = len(EXT) - len(EXT.drop_duplicates())
_nblank = int(EXT.discharge.isna().sum())
m310 = M("3.10 Files to Dashboards", "Module 3.10 From Files to Dashboards", [
    T("3.10.1", "Beginner: profile the extract before loading", f"Count rows, duplicates and blanks first. Mercyland has {HOSP.Ward.nunique()} wards.",
      data=[blk(EXT, caption="visits extract ({n} rows)")],
      tasks=[("Rows =ROWS({visit_id:})", "=ROWS({visit_id:})", "int"), ("Duplicate visit_ids =ROWS({visit_id:})-ROWS(UNIQUE({visit_id:}))", "=ROWS({visit_id:})-ROWS(UNIQUE({visit_id:}))", "int"),
             ("Blank discharge dates =COUNTBLANK({discharge:})", "=COUNTBLANK({discharge:})", "int"),
             ("Ward spellings =ROWS(UNIQUE({ward:}))", "=ROWS(UNIQUE({ward:}))", "int")]),
    T("3.10.2", "Beginner: import the extract into DB Browser", "Save as CSV, then File > Import > Table from CSV file.",
      steps=[("Copy the 3.10.1 extract (header + rows) to Notepad > save visits.csv", "A text file"),
             ("DB Browser > File > Import > Table from CSV > visits.csv > tick 'Column names in first line'", f"Table visits with {len(EXT)} rows")]),
    T("3.10.3", "Intermediate: simple SQL checks, then clean in Power Query", "Find problems with SQL, fix them in Power Query.",
      data=[dict(rows=[["SQL check"], ["SELECT visit_id, COUNT(*) FROM visits GROUP BY visit_id HAVING COUNT(*) > 1;"],
                       ["SELECT * FROM visits WHERE discharge IS NULL OR discharge = '';"],
                       ["SELECT ward, COUNT(*) FROM visits GROUP BY ward;"]], code=True, plain_header=True)],
      steps=[("Run each check in DB Browser", f"{_ndup} duplicated visit(s); {_nblank} with no discharge; {EXT.ward.nunique()} ward spellings"),
             ("Power Query: Remove Duplicates; ward > Trim and Replace Values for the misspelling; filter out blank discharge", f"{len(CLEAN)} clean visits")],
      result=rows(CLEAN), result_fmts=fmts_of(CLEAN)),
    T("3.10.4", "Intermediate: hospital KPIs with a PivotTable", "On the clean rows: ALOS and readmission rate.", data=[blk(VIS, table="tVisits")],
      tasks=[("ALOS =AVERAGE(tVisits[days])", "=AVERAGE(tVisits[days])", "dec2"),
             ('Readmission rate =COUNTIF(tVisits[readmit],"Yes")/ROWS(tVisits[readmit])', '=COUNTIF(tVisits[readmit],"Yes")/ROWS(tVisits[readmit])', "pct")],
      steps=[("PivotTable: ward to Rows, days to Values > Average", ", ".join(f"{k} {v:.1f}" for k, v in _alos.items()))]),
    T("3.10.5", "Advanced practical: reconcile a governed dashboard", "The dashboard card must equal the source. If not, find the gap.",
      data=[["Source", "Value"], ["Rows in extract", len(EXT)], ["Duplicates removed", _ndup], ["Blank discharge removed", _nblank],
            ["Dashboard admissions card", len(CLEAN)]],
      tasks=[("Expected card =C~1-C~2-C~3", "=C~1-C~2-C~3", "int"), ("Reconciles? =C~1-C~2-C~3=C~4", "=C~1-C~2-C~3=C~4", "gen")]),
])

MODULES = [m37, m38, m39, m310]
