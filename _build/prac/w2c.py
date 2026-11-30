"""Week 2 tutor practicals, part C: 2.9 M language, 2.10 PivotTables, 2.11 PivotCharts."""
from datetime import date as D

import pandas as pd

from pkit import M, T
from w2a import grid

# ---------------------------------------------------------------------------------------------- 2.9
MT = [["Store", "Zone", "Sales"], ["Ikeja", "South-West", 146], ["Wuse", "North-Central", 43], ["Ewet", "South-South", 57],
      ["GRA", "South-South", 94]]


def code(lines, caption="M code (copy into the Advanced Editor)"):
    return dict(rows=[[caption]] + [[x] for x in lines], code=True, plain_header=True)


LET = ['let', '    Source = Excel.CurrentWorkbook(){[Name="tM"]}[Content],',
       '    Typed = Table.TransformColumnTypes(Source, {{"Sales", Int64.Type}}),', '    Big = Table.SelectRows(Typed, each [Sales] > 60)',
       'in', '    Big']
m29 = M("2.9 M Language", "Module 2.9 The M Language", [
    T("2.9.1", "What Is the M Language?", "Every Power Query click writes a line of M. Reading M shows exactly what a query does."),
    T("2.9.2", "Where M Runs and Why It Is Case-Sensitive", "M runs inside Power Query. Text.Upper works; text.upper is an error. "
      "'Lagos' and 'lagos' are different values in M.",
      data=[["M expression", "Result"], ['Text.Upper("lagos")', "LAGOS"], ['text.upper("lagos")', "Error: name not recognised"],
            ['"Lagos" = "lagos"', "false"]]),
    T("2.9.3", "Introduction to M Syntax", "Steps are name = expression, separated by commas, inside let … in.", data=[code(LET, "Syntax")]),
    T("2.9.4", "M Data Types", "Each column has a type: text, whole number, decimal, date, true/false.",
      data=[["Type", "M name", "Example"], ["Text", "type text", '"Ikeja"'], ["Whole number", "Int64.Type", "146"],
            ["Decimal", "type number", "2.5"], ["Date", "type date", "#date(2025,3,14)"], ["Logical", "type logical", "true"]]),
    T("2.9.5", "let Expressions and the Step Chain", "Each step uses the step before it. Run the code below on tM.",
      data=[dict(rows=MT, table="tM"), code(LET) | {"at": "G"}],
      steps=[("Data > Get Data > From Other Sources > Blank Query > Home > Advanced Editor > paste the code > Done",
              "2 rows: Ikeja 146 and GRA 94")], result=[["Store", "Zone", "Sales"], ["Ikeja", "South-West", 146], ["GRA", "South-South", 94]]),
    T("2.9.6", "The Power Query Formula Bar", "Edit one step directly in the formula bar.",
      steps=[("In the query from 2.9.5, click the step Big, change 60 to 50 in the formula bar, Enter", "3 rows: Ikeja, Ewet and GRA")]),
    T("2.9.7", "The Advanced Editor", "Home > Advanced Editor shows the whole query; add a comment with //.",
      steps=[("Home > Advanced Editor > add a line: // keep stores above 60", "The comment is saved with the query")]),
    T("2.9.8", "Basic M Functions", "Functions are Family.Action: Table.SelectRows, Text.Trim, List.Sum.",
      data=[["M expression", "Result"], ["List.Sum({146, 43, 57})", 246], ["List.Max({146, 43, 57})", 146], ["List.Count({146, 43, 57})", 3]]),
    T("2.9.9", "Text, Number and Date Functions in M", "Same ideas as Excel functions, different names.",
      data=[["M expression", "Result", "Excel twin"], ['Text.Trim("  Ikeja ")', "Ikeja", "TRIM"], ['Text.Proper("ADA OKAFOR")', "Ada Okafor", "PROPER"],
            ['Text.Start("LAG-0001", 3)', "LAG", "LEFT"], ["Number.Round(2.456, 1)", 2.5, "ROUND"], ["Date.Year(#date(2025,3,14))", 2025, "YEAR"]]),
    T("2.9.10", "Table Functions in M", "Table.* functions take a table and return a table.",
      data=[["M expression", "What it does"], ["Table.SelectRows(t, each [Sales] > 60)", "Filter rows"], ['Table.RemoveColumns(t, {"Zone"})', "Remove a column"],
            ['Table.Sort(t, {{"Sales", Order.Descending}})', "Sort"], ['Table.Group(t, {"Zone"}, {{"Total", each List.Sum([Sales]), type number}})', "Group By"]]),
    T("2.9.11", "Practical M Examples Across the Three Datasets", "Add a custom column with an if … then … else rule.",
      data=[dict(rows=[["Patient", "Days"], ["P01", 3], ["P02", 7], ["P03", 12]], table="tLOSm"),
            code(['= Table.AddColumn(Source, "Stay", each if [Days] > 5 then "Long" else "Short")'], "Custom column formula") | {"at": "F"}],
      steps=[("tLOSm > From Table/Range > Add Column > Custom Column: name Stay, formula: if [Days] > 5 then \"Long\" else \"Short\"",
              "Short, Long, Long")], result=[["Patient", "Days", "Stay"], ["P01", 3, "Short"], ["P02", 7, "Long"], ["P03", 12, "Long"]]),
])

# ---------------------------------------------------------------------------------------------- 2.10
PIV = [["Date", "Store", "Zone", "Category", "Sales", "Qty"],
       [D(2025, 1, 5), "Ikeja", "South-West", "Tech", 300, 2], [D(2025, 1, 12), "Wuse", "North-Central", "Furniture", 450, 1],
       [D(2025, 1, 20), "Ikeja", "South-West", "Furniture", 200, 4], [D(2025, 2, 3), "Ewet", "South-South", "Tech", 600, 3],
       [D(2025, 2, 14), "Ikeja", "South-West", "Tech", 150, 1], [D(2025, 2, 21), "Wuse", "North-Central", "Tech", 250, 2],
       [D(2025, 3, 2), "Ewet", "South-South", "Furniture", 350, 2], [D(2025, 3, 18), "Ikeja", "South-West", "Tech", 400, 3]]
df = pd.DataFrame(PIV[1:], columns=PIV[0])
df["Month"] = pd.to_datetime(df.Date).dt.strftime("%b")
FMT = {"Date": "date"}


def pv(rows=None, cols=None, val="Sales", agg="sum", data=df, total=True):
    t = data.pivot_table(index=rows, columns=cols, values=val, aggfunc=agg, sort=False, margins=total, margins_name="Grand Total", fill_value=None)
    t = t.reset_index()
    t.columns = [c if not isinstance(c, tuple) else c[-1] for c in t.columns]
    t.columns = [str(c) for c in t.columns]
    return t


def by_store():
    t = df.groupby("Store", sort=True).Sales.sum()
    return [["Row Labels", "Sum of Sales"]] + [[k, int(v)] for k, v in t.items()] + [["Grand Total", int(t.sum())]]


def by_store_cat():
    t = df.pivot_table(index="Store", columns="Category", values="Sales", aggfunc="sum")
    t = t.reindex(sorted(t.index))[sorted(t.columns)]
    out = [["Sum of Sales", *t.columns, "Grand Total"]]
    for k, r in t.iterrows():
        out.append([k, *[None if pd.isna(v) else int(v) for v in r], int(r.sum())])
    out.append(["Grand Total", *[int(t[c].sum()) for c in t.columns], int(t.values[~pd.isna(t.values)].sum())])
    return out


def by_month():
    order = ["Jan", "Feb", "Mar"]
    t = df.groupby("Month").Sales.sum().reindex(order)
    return [["Row Labels", "Sum of Sales"]] + [[k, int(v)] for k, v in t.items()] + [["Grand Total", int(t.sum())]]


def pct_store():
    t = df.groupby("Store", sort=True).Sales.sum()
    return [["Row Labels", "% of Grand Total"]] + [[k, round(v / t.sum(), 4)] for k, v in t.items()] + [["Grand Total", 1.0]]


TOTAL = int(df.Sales.sum())
TECH = int(df[df.Category == "Tech"].Sales.sum())
src = dict(rows=PIV, table="tPiv", fmts=FMT)


def ptopic(code, title, note, steps, result=None, table=None, **kw):
    blk = dict(src)
    if table:
        blk["table"] = table
    return T(code, title, note, data=[blk], steps=steps, result=result, **kw)


m210 = M("2.10 PivotTables", "Module 2.10 PivotTables", [
    T("2.10.1", "What Is a PivotTable?", "A PivotTable summarises a table by dragging fields: no formulas. Same answer as SUMIF, much faster.",
      data=[src], tasks=[("SUMIF check: Ikeja sales =SUMIF(C~1:C~n,\"Ikeja\",F~1:F~n)", "=SUMIF(C~1:C~n,\"Ikeja\",F~1:F~n)", "int")]),
    ptopic("2.10.2", "Why PivotTables Matter to Analysts", "Change the question by dragging, not rewriting formulas.",
           [("Insert > PivotTable > New Worksheet; tick Store and Sales", "Sales per store in 5 seconds")], by_store(), table="tPiv2"),
    ptopic("2.10.3", "PivotTable Data Requirements", "One header row, no blank rows or columns, one value per cell: a tidy table.",
           [("Click in the table > Insert > PivotTable", "Excel picks the whole table (tPiv3) automatically")], table="tPiv3"),
    T("2.10.4", "The Four PivotTable Areas", "Filters (top), Columns (across), Rows (down), Values (numbers).",
      data=[["Area", "Put here", "Example"], ["Rows", "Categories down the side", "Store"], ["Columns", "Categories across the top", "Category"],
            ["Values", "Numbers to summarise", "Sum of Sales"], ["Filters", "Whole-report filter", "Zone"]]),
    ptopic("2.10.5", "Creating a PivotTable", "Insert > PivotTable > New Worksheet.",
           [("Click in tPiv5 > Insert > PivotTable > OK", "An empty PivotTable and the Field List"),
            ("Drag Store to Rows, Sales to Values", "Sum of Sales per store")], by_store(), table="tPiv5"),
    ptopic("2.10.6", "Choosing the Data Source: Range, Table or Data Model", "Use a TABLE as the source so new rows are included on Refresh.",
           [("Insert > PivotTable: Table/Range shows tPiv6", "The source is the table name, not A1:F9"),
            ("Tick 'Add this data to the Data Model'", "Enables Distinct Count (Week 3)")], table="tPiv6"),
    ptopic("2.10.7", "Placing Fields in the Rows Area", "Rows lists each item down the side.",
           [("Drag Store to Rows, Sales to Values", "Ewet 950, Ikeja 1,050, Wuse 700")], by_store(), table="tPiv7"),
    ptopic("2.10.8", "Placing Fields in the Columns Area", "Columns splits each row across the top.",
           [("Store in Rows, Category in Columns, Sales in Values", "A grid: store by category")], by_store_cat(), table="tPiv8"),
    ptopic("2.10.9", "Adding Values and Choosing Aggregations", "Value Field Settings: Sum, Count, Average, Max, Min.",
           [("Sales in Values > click Sum of Sales > Value Field Settings > Average", "Average sale per store"),
            ("Add Sales again > Count", "Number of orders per store")],
           [["Row Labels", "Average of Sales", "Count of Sales"]] + [[k, round(float(g.Sales.mean()), 2), int(g.Sales.count())] for k, g in df.groupby("Store")]
           + [["Grand Total", round(float(df.Sales.mean()), 2), int(df.Sales.count())]], table="tPiv9"),
    ptopic("2.10.10", "Using Report Filters", "Filters area filters the whole PivotTable.",
           [("Store in Rows, Sales in Values, Category in Filters > choose Tech", f"Only Tech sales: total {TECH:,}")],
           [["Row Labels", "Sum of Sales"]] + [[k, int(v)] for k, v in df[df.Category == "Tech"].groupby("Store").Sales.sum().items()]
           + [["Grand Total", TECH]], table="tPiv10"),
    ptopic("2.10.11", "Grouping Dates", "Excel groups dates into Months, Quarters, Years.",
           [("Date in Rows, Sales in Values", "Excel groups by month automatically (or right-click a date > Group > Months)")], by_month(), table="tPiv11"),
    ptopic("2.10.12", "Grouping Numbers and Text", "Group numbers into bands; group text items by selecting them.",
           [("Qty in Rows, Count of Store in Values > right-click a Qty > Group: Start 1, End 4, By 2", "Bands 1-2 and 3-4"),
            ("Store in Rows > select Ikeja and Wuse > right-click > Group", "Group1 holds Ikeja and Wuse")],
           [["Qty band", "Orders"], ["1-2", int((df.Qty <= 2).sum())], ["3-4", int((df.Qty >= 3).sum())], ["Grand Total", len(df)]], table="tPiv12"),
    T("2.10.13", "The Default Summarisation Trap: Sum versus Count", "If a number column has a blank or text cell, the PivotTable "
      "uses COUNT instead of SUM. Always check the Values label.",
      data=[dict(rows=[["Store", "Sales"], ["Ikeja", 300], ["Wuse", None], ["Ewet", 600]], table="tTrap")],
      steps=[("tTrap > Insert > PivotTable > tick Sales", "It says 'Count of Sales' = 2, not 900"),
             ("Value Field Settings > Sum", "Sum of Sales = 900")],
      tasks=[("Correct total =SUM(tTrap[Sales])", "=SUM(tTrap[Sales])", "int")]),
    ptopic("2.10.14", "Show Values As: Percentages and Differences", "Show each store as a share of the total.",
           [("Store in Rows, Sales in Values > right-click a value > Show Values As > % of Grand Total", "Ewet 35.2%, Ikeja 38.9%, Wuse 25.9%")],
           pct_store(), table="tPiv14", result_fmts={"% of Grand Total": "pct"}),
    ptopic("2.10.15", "Number Formatting in PivotTables", "Format through Value Field Settings > Number Format so it survives refresh.",
           [("Value Field Settings > Number Format > Currency ₦, 0 decimals", "₦1,050 etc. and stays after Refresh")], table="tPiv15"),
    ptopic("2.10.16", "Sorting and Filtering Within PivotTables", "Sort by value; Top 10 filter.",
           [("Right-click a value > Sort > Largest to Smallest", "Ikeja 1,050, Ewet 950, Wuse 700"),
            ("Row Labels drop-down > Value Filters > Top 10 > Top 1", "Only Ikeja")], table="tPiv16"),
    T("2.10.17", "Refreshing PivotTables", "A PivotTable does NOT update by itself: Refresh after the data changes.",
      data=[dict(rows=[["Store", "Sales"], ["Ikeja", 300], ["Wuse", 450]], table="tRef")],
      steps=[("Build a PivotTable from tRef (Sum of Sales = 750)", "750"), ("Change Wuse to 500 here", "The PivotTable still shows 750"),
             ("Right-click the PivotTable > Refresh (or Alt+F5)", "800")]),
    ptopic("2.10.18", "Slicers and Timelines with PivotTables", "Slicers are filter buttons; Timelines filter dates.",
           [("PivotTable Analyze > Insert Slicer > Zone", "Buttons: North-Central, South-South, South-West"),
            ("Click South-West", "Only Ikeja: 1,050"), ("PivotTable Analyze > Insert Timeline > Date > click February", "February only")], table="tPiv18"),
])

# ---------------------------------------------------------------------------------------------- 2.11
SUM_ST = [["Store", "Sales"]] + [[k, int(v)] for k, v in df.groupby("Store").Sales.sum().items()]
m211 = M("2.11 PivotCharts", "Module 2.11 PivotCharts", [
    T("2.11.1", "What Is a PivotChart?", "A chart drawn from a PivotTable: it changes when the PivotTable changes."),
    ptopic("2.11.2", "Why Use a PivotChart?", "Filter the chart with the field buttons; no re-selecting data.",
           [("click in tChart2 > Insert > PivotChart > Clustered Column > OK; Store to Axis, Sales to Values", "A column per store")], by_store(), table="tChart2"),
    T("2.11.3", "Difference Between Normal Charts and PivotCharts", "A normal chart uses fixed cells (below). A PivotChart follows its PivotTable.",
      data=SUM_ST, chart=dict(type="column", cats="B~1:B~n", vals=["C~1:C~n"], title="Normal chart: sales by store")),
    ptopic("2.11.4", "Creating a PivotChart", "Insert > PivotChart creates the PivotTable and the chart together.",
           [("click in tChart4 > Insert > PivotChart > PivotChart > New Worksheet", "An empty PivotTable and chart"),
            ("Category to Axis, Sales to Values", "Two columns: Furniture 1,000 and Tech 1,700")],
           [["Row Labels", "Sum of Sales"], ["Furniture", int(df[df.Category == "Furniture"].Sales.sum())], ["Tech", TECH], ["Grand Total", TOTAL]], table="tChart4"),
    ptopic("2.11.5", "Understanding the PivotChart Interface", "Field buttons on the chart; PivotChart Analyze tab; Field List.",
           [("Click the chart > PivotChart Analyze > Field Buttons", "Show or hide the grey buttons on the chart")], table="tChart5"),
    ptopic("2.11.6", "PivotChart Fields and the Linked PivotTable", "Axis = Rows, Legend = Columns.",
           [("Store to Axis, Category to Legend, Sales to Values", "Stacked or clustered columns by store and category")], by_store_cat(), table="tChart6"),
    ptopic("2.11.7", "Bi-Directional Sync Between PivotTable and PivotChart", "Filter one, the other follows.",
           [("Filter the chart's Store button to Ikeja", "The PivotTable also shows only Ikeja"),
            ("Clear the filter in the PivotTable", "The chart shows all stores again")], table="tChart7"),
    ptopic("2.11.8", "Basic PivotChart Formatting", "Add a title that states the finding, data labels, remove clutter.",
           [("Chart > + > Chart Title: 'Ikeja sells the most'", "A finding as the title"), ("+ > Data Labels", "Values on the columns")], table="tChart8"),
    ptopic("2.11.9", "Changing Chart Types", "Design > Change Chart Type.",
           [("Change Chart Type > Bar", "Horizontal bars, easier to read long names"), ("Change Chart Type > Pie (with Category on the axis)",
                                                                                      "Furniture 37% / Tech 63%")], table="tChart9"),
    ptopic("2.11.10", "Filtering and Sorting in PivotCharts", "Sort the PivotTable to sort the chart.",
           [("In the PivotTable: right-click a value > Sort Largest to Smallest", "The chart columns re-order: Ikeja, Ewet, Wuse")], table="tChart10"),
    T("2.11.11", "Practical PivotChart Examples Using the Three Datasets", "One PivotChart per sector.",
      data=[dict(rows=[["Ward", "Days"], ["Iroko", 3], ["Obeche", 7], ["Iroko", 2], ["Mahogany", 12], ["Obeche", 4]], table="tWardPc")],
      steps=[("tWardPc > Insert > PivotChart > Column; Ward to Axis, Days to Values > Average", "Average stay: Iroko 2.5, Mahogany 12, Obeche 5.5")],
      result=[["Row Labels", "Average of Days"], ["Iroko", 2.5], ["Mahogany", 12], ["Obeche", 5.5], ["Grand Total", 5.6]]),
])

MODULES = [m29, m210, m211]
