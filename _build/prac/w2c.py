"""Week 2 tutor practicals, part C: 2.9 M language, 2.10 PivotTables, 2.11 PivotCharts.

2.10 uses ONE long raw table (80 SuperMart orders, shown once in 2.10.1); 2.11 uses ONE hotel bookings table (shown once in
2.11.2). Later topics point back to it instead of repeating the data; their finished PivotTables are worked out with pandas."""
import pandas as pd

from pdata import FUEL, HOSP, HOTEL, RETAIL, blk, fmts_of, rows
from pkit import M, T


def grid(df):
    return rows(df)


def ng(x):
    return f"₦{x:,.0f}"


# ---------------------------------------------------------------------------------------------- 2.9
MT = HOSP.head(15)[["PatientID", "Ward", "Diagnosis", "LOS", "Bill"]]


def code(lines, caption="M code (copy into the Advanced Editor)"):
    return dict(rows=[[caption]] + [[x] for x in lines], code=True, plain_header=True)


LET = ['let', '    Source = Excel.CurrentWorkbook(){[Name="tM"]}[Content],',
       '    Typed = Table.TransformColumnTypes(Source, {{"LOS", Int64.Type}, {"Bill", Int64.Type}}),',
       '    Long = Table.SelectRows(Typed, each [LOS] > 7)', 'in', '    Long']
_long7 = MT[MT.LOS > 7]
_long5 = MT[MT.LOS > 5]
_los = MT.LOS.tolist()[:5]
_cm = HOSP.head(15)[["PatientID", "Ward", "Diagnosis", "LOS"]]
_cm_out = _cm.assign(Stay=["Long" if v > 7 else "Short" for v in _cm.LOS])
m29 = M("2.9 M Language", "Module 2.9 The M Language", [
    T("2.9.1", "What Is the M Language?", "Every Power Query click writes a line of M. Reading M shows exactly what a query does."),
    T("2.9.2", "Where M Runs and Why It Is Case-Sensitive", "M runs inside Power Query. Text.Upper works; text.upper is an error. "
      "'Lagos' and 'lagos' are different values in M.",
      data=[[["M expression", "Result"], ['Text.Upper("lagos")', "LAGOS"], ['text.upper("lagos")', "Error: name not recognised"],
             ['"Lagos" = "lagos"', "false"]]][0]),
    T("2.9.3", "Introduction to M Syntax", "Steps are name = expression, separated by commas, inside let … in.", data=[code(LET, "Syntax")]),
    T("2.9.4", "M Data Types", "Each column has a type: text (type text, \"Iroko\"), whole number (Int64.Type, 7), decimal (type number, 2.5), "
      "date (type date, #date(2025,3,14)), true/false (type logical, true)."),
    T("2.9.5", "let Expressions and the Step Chain", "Each step uses the step before it. Run the code on tM (15 admissions): it keeps "
      "stays longer than 7 days.",
      data=[blk(MT, table="tM"), code(LET)],
      steps=[("Data > Get Data > From Other Sources > Blank Query > Home > Advanced Editor > paste the code > Done",
              f"{len(_long7)} rows: the stays over 7 days")], result=grid(_long7), result_fmts=fmts_of(_long7)),
    T("2.9.6", "The Power Query Formula Bar", "Edit one step directly in the formula bar.",
      steps=[("In the query from 2.9.5, click the step Long, change 7 to 5 in the formula bar, Enter", f"{len(_long5)} rows")]),
    T("2.9.7", "The Advanced Editor", "Home > Advanced Editor shows the whole query; add a comment with //.",
      steps=[("Home > Advanced Editor > add a line: // keep stays over a week", "The comment is saved with the query")]),
    T("2.9.8", "Basic M Functions", "Functions are Family.Action: Table.SelectRows, Text.Trim, List.Sum. On the first five stays "
      f"({', '.join(map(str, _los))}):",
      data=[[["M expression", "Result"], [f"List.Sum({{{', '.join(map(str, _los))}}})", sum(_los)],
             [f"List.Max({{{', '.join(map(str, _los))}}})", max(_los)], [f"List.Count({{{', '.join(map(str, _los))}}})", len(_los)]]][0]),
    T("2.9.9", "Text, Number and Date Functions in M", "Same ideas as Excel functions, different names.",
      data=[[["M expression", "Result", "Excel twin"], ['Text.Trim("  Iroko ")', "Iroko", "TRIM"], ['Text.Proper("ADAEZE OKAFOR")', "Adaeze Okafor", "PROPER"],
             ['Text.Start("MSH-2001", 3)', "MSH", "LEFT"], ["Number.Round(5.66, 1)", 5.7, "ROUND"], ["Date.Year(#date(2025,3,14))", 2025, "YEAR"]]][0]),
    T("2.9.10", "Table Functions in M", "Table.* functions take a table and return a table.",
      data=[[["M expression", "What it does"], ["Table.SelectRows(t, each [LOS] > 7)", "Filter rows"], ['Table.RemoveColumns(t, {"Bill"})', "Remove a column"],
             ['Table.Sort(t, {{"LOS", Order.Descending}})', "Sort"], ['Table.Group(t, {"Ward"}, {{"Patients", each Table.RowCount(_), Int64.Type}})', "Group By"]]][0]),
    T("2.9.11", "Practical M Examples Across the Three Datasets", "Add a custom column with an if … then … else rule.",
      data=[blk(_cm, table="tLOSm"),
            code(['= Table.AddColumn(Source, "Stay", each if [LOS] > 7 then "Long" else "Short")'], "Custom column formula")],
      steps=[("tLOSm > From Table/Range > Add Column > Custom Column: name Stay, formula: if [LOS] > 7 then \"Long\" else \"Short\"",
              f"{(_cm.LOS > 7).sum()} Long, {(_cm.LOS <= 7).sum()} Short")], result=grid(_cm_out), result_fmts=fmts_of(_cm_out)),
])

# ---------------------------------------------------------------------------------------------- 2.10
SRC = RETAIL[["OrderID", "OrderDate", "Store", "Zone", "Category", "Product", "Qty", "Sales", "Payment"]]
df = SRC.copy()
df["Month"] = pd.to_datetime(df.OrderDate).dt.strftime("%b")
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
TOTAL = int(df.Sales.sum())
REF = "Use tSales (the 80 orders in 2.10.1)."


def piv(index, columns=None, val="Sales", agg="sum", data=None, label=None, order=None):
    d = df if data is None else data
    if columns is None:
        g = getattr(d.groupby(index)[val], agg)()
        if order:
            g = g.reindex(order)
        lab = label or f"{'Sum' if agg == 'sum' else agg.title()} of {val}"
        tot = getattr(d[val], agg)()
        conv = (lambda v: round(float(v), 2)) if agg == "mean" else (lambda v: int(v))
        return [["Row Labels", lab]] + [[k, conv(v)] for k, v in g.items()] + [["Grand Total", conv(tot)]]
    t = d.pivot_table(index=index, columns=columns, values=val, aggfunc=agg)
    out = [[f"Sum of {val}", *t.columns, "Grand Total"]]
    for k, r in t.iterrows():
        out.append([k, *[None if pd.isna(v) else int(v) for v in r], int(r.sum())])
    out.append(["Grand Total", *[int(t[c].sum()) for c in t.columns], int(t.sum().sum())])
    return out


by_store = piv("Store")
by_zone = piv("Zone")
st = df.groupby("Store").Sales.sum()
tech = df[df.Category == "Electronics"]
TECH = int(tech.Sales.sum())
sw = df[df.Zone == "South-West"]


def ref(code, title, note, steps, result=None, **kw):
    return T(code, title, f"{note} {REF}", steps=steps, result=result, **kw)


_trap = HOTEL.head(12)[["BookingID", "RoomType", "Status", "Revenue"]].astype(object).copy()
_trap.loc[[3, 8], "Revenue"] = None
_trap.loc[5, "Revenue"] = "n/a"
_trap_sum = int(sum(v for v in _trap.Revenue if isinstance(v, (int, float)) and v == v))
_fu = FUEL.head(10)
m210 = M("2.10 PivotTables", "Module 2.10 PivotTables", [
    T("2.10.1", "What Is a PivotTable?", "A PivotTable turns a long raw table (DATA, left: 80 orders) into a short summary (INFORMATION, right) "
      "by dragging fields: no formulas. The right-hand table is exactly what a PivotTable with Zone in Rows and Sales in Values shows.",
      data=[blk(SRC, table="tSales", caption="Raw data: {n} orders (tSales)"),
            dict(rows=by_zone, fmts={"Sum of Sales": "naira"}, caption="Summary: Sum of Sales by Zone")],
      tasks=[('SUMIF check: South-West =SUMIF(tSales[Zone],"South-West",tSales[Sales])', '=SUMIF(tSales[Zone],"South-West",tSales[Sales])', "naira"),
             ("Grand total =SUM(tSales[Sales])", "=SUM(tSales[Sales])", "naira")]),
    ref("2.10.2", "Why PivotTables Matter to Analysts", "Change the question by dragging, not rewriting formulas.",
        [("Click in tSales > Insert > PivotTable > New Worksheet; tick Store and Sales", "Sales per store in 5 seconds"),
         ("Untick Store, tick Category", "The same 80 orders, now by category")], by_store, result_fmts={"Sum of Sales": "naira"}),
    ref("2.10.3", "PivotTable Data Requirements", "One header row, no blank rows or columns, one value per cell: a tidy table.",
        [("Click in tSales > Insert > PivotTable", "Excel picks the whole table (tSales) automatically")]),
    T("2.10.4", "The Four PivotTable Areas", "Filters (top): a whole-report filter, e.g. Zone. Columns (across): categories across the top, "
      "e.g. Category. Rows (down): categories down the side, e.g. Store. Values: numbers to summarise, e.g. Sum of Sales."),
    ref("2.10.5", "Creating a PivotTable", "Insert > PivotTable > New Worksheet.",
        [("Click in tSales > Insert > PivotTable > OK", "An empty PivotTable and the Field List"),
         ("Drag Store to Rows, Sales to Values", "Sum of Sales per store")], by_store, result_fmts={"Sum of Sales": "naira"}),
    ref("2.10.6", "Choosing the Data Source: Range, Table or Data Model", "Use a TABLE as the source so new rows are included on Refresh.",
        [("Insert > PivotTable: Table/Range shows tSales", "The source is the table name, not a fixed range"),
         ("Tick 'Add this data to the Data Model'", "Enables Distinct Count (Week 3)")]),
    ref("2.10.7", "Placing Fields in the Rows Area", "Rows lists each item down the side.",
        [("Drag Zone to Rows, then Store under it, Sales to Values", "Zones with their stores indented underneath")], by_store,
        result_fmts={"Sum of Sales": "naira"}),
    ref("2.10.8", "Placing Fields in the Columns Area", "Columns splits each row across the top.",
        [("Store in Rows, Category in Columns, Sales in Values", "A grid: 8 stores × 4 categories")], piv("Store", "Category"),
        result_fmts={c: "naira" for c in ["Electronics", "Fashion", "Groceries", "Home", "Grand Total"]}),
    ref("2.10.9", "Adding Values and Choosing Aggregations", "Value Field Settings: Sum, Count, Average, Max, Min.",
        [("Sales in Values > click Sum of Sales > Value Field Settings > Average", "Average order value per store"),
         ("Add Sales again > Count", "Number of orders per store")],
        [["Row Labels", "Average of Sales", "Count of Sales"]] + [[k, round(float(g.Sales.mean()), 2), int(g.Sales.count())] for k, g in df.groupby("Store")]
        + [["Grand Total", round(float(df.Sales.mean()), 2), int(df.Sales.count())]], result_fmts={"Average of Sales": "naira"}),
    ref("2.10.10", "Using Report Filters", "Filters area filters the whole PivotTable.",
        [("Store in Rows, Sales in Values, Category in Filters > choose Electronics", f"Only Electronics: total {ng(TECH)}")],
        piv("Store", data=tech), result_fmts={"Sum of Sales": "naira"}),
    ref("2.10.11", "Grouping Dates", "Excel groups dates into Months, Quarters, Years.",
        [("OrderDate in Rows, Sales in Values", "Excel groups by month automatically (or right-click a date > Group > Months)")],
        piv("Month", order=MONTHS), result_fmts={"Sum of Sales": "naira"}),
    ref("2.10.12", "Grouping Numbers and Text", "Group numbers into bands; group text items by selecting them.",
        [("Qty in Rows, Count of OrderID in Values > right-click a Qty > Group: Start 1, End 8, By 2", "Bands 1-2, 3-4, 5-6, 7-8"),
         ("Store in Rows > select Ikeja and Lekki > right-click > Group", "Group1 holds the two Lagos stores")],
        [["Qty band", "Orders"]] + [[f"{a}-{a + 1}", int(df.Qty.between(a, a + 1).sum())] for a in (1, 3, 5, 7)] + [["Grand Total", len(df)]]),
    T("2.10.13", "The Default Summarisation Trap: Sum versus Count", "If a number column has a blank or text cell, the PivotTable "
      "uses COUNT instead of SUM. Always check the Values label. Hotel revenue with two blanks and one 'n/a':",
      data=[blk(_trap, table="tTrap", fmts={"Revenue": "naira"})],
      steps=[("tTrap > Insert > PivotTable > tick Revenue", f"It says 'Count of Revenue' = 10, not {ng(_trap_sum)}"),
             ("Value Field Settings > Sum", f"Sum of Revenue = {ng(_trap_sum)}")],
      tasks=[("Correct total =SUM(tTrap[Revenue])", "=SUM(tTrap[Revenue])", "naira")]),
    ref("2.10.14", "Show Values As: Percentages and Differences", "Show each store as a share of the total.",
        [("Store in Rows, Sales in Values > right-click a value > Show Values As > % of Grand Total",
          ", ".join(f"{k} {v / TOTAL:.1%}" for k, v in st.items()))],
        [["Row Labels", "% of Grand Total"]] + [[k, round(v / TOTAL, 4)] for k, v in st.items()] + [["Grand Total", 1.0]],
        result_fmts={"% of Grand Total": "pct"}),
    ref("2.10.15", "Number Formatting in PivotTables", "Format through Value Field Settings > Number Format so it survives refresh.",
        [("Value Field Settings > Number Format > Currency ₦, 0 decimals", f"{ng(st.iloc[0])} etc. and it stays after Refresh")]),
    ref("2.10.16", "Sorting and Filtering Within PivotTables", "Sort by value; Top 10 filter.",
        [("Right-click a value > Sort > Largest to Smallest", ", ".join(st.sort_values(ascending=False).index[:3]) + " …"),
         ("Row Labels drop-down > Value Filters > Top 10 > Top 3", "Only the three biggest stores")],
        [["Row Labels", "Sum of Sales"]] + [[k, int(v)] for k, v in st.sort_values(ascending=False).head(3).items()]
        + [["Grand Total", int(st.sort_values(ascending=False).head(3).sum())]], result_fmts={"Sum of Sales": "naira"}),
    T("2.10.17", "Refreshing PivotTables", "A PivotTable does NOT update by itself: Refresh after the data changes. Petrol pump prices:",
      data=[blk(_fu, table="tRef")],
      steps=[("Build a PivotTable from tRef: State in Rows, Average of PricePerLitre in Values", f"Grand Total {_fu.PricePerLitre.mean():,.1f}"),
             (f"Change {_fu.State[0]} {_fu.Month[0]} price here to 1100", "The PivotTable does not change"),
             ("Right-click the PivotTable > Refresh (or Alt+F5)", f"Grand Total {(_fu.PricePerLitre.sum() - _fu.PricePerLitre[0] + 1100) / len(_fu):,.1f}")]),
    ref("2.10.18", "Slicers and Timelines with PivotTables", "Slicers are filter buttons; Timelines filter dates.",
        [("PivotTable Analyze > Insert Slicer > Zone", "One button per zone"),
         ("Click South-West", f"Only Ikeja, Lekki and Bodija: {ng(sw.Sales.sum())}"),
         ("PivotTable Analyze > Insert Timeline > OrderDate > click March 2025", "March orders only")]),
])

# ---------------------------------------------------------------------------------------------- 2.11
HB = HOTEL[["BookingID", "CheckIn", "RoomType", "Channel", "Nights", "Rate", "Status", "Revenue"]]
REF2 = "Use tBookingsPC (the 50 bookings in 2.11.2)."
rev_room = HB.groupby("RoomType").Revenue.sum()
rev_ch = HB.groupby("Channel").Revenue.sum()
ROOM = [["Row Labels", "Sum of Revenue"]] + [[k, int(v)] for k, v in rev_room.items()] + [["Grand Total", int(HB.Revenue.sum())]]
SUM_RT = [["RoomType", "Revenue"]] + [[k, int(v)] for k, v in rev_room.items()]


def ref2(code, title, note, steps, result=None, **kw):
    return T(code, title, f"{note} {REF2}", steps=steps, result=result, **kw)


_rc = HB.pivot_table(index="RoomType", columns="Channel", values="Revenue", aggfunc="sum")
RC = [["Sum of Revenue", *_rc.columns, "Grand Total"]] + [[k, *[int(v) for v in r], int(r.sum())] for k, r in _rc.iterrows()] \
    + [["Grand Total", *[int(_rc[c].sum()) for c in _rc.columns], int(_rc.sum().sum())]]
_w = HOSP.head(40)[["PatientID", "Ward", "Diagnosis", "LOS", "Bill"]]
_wa = _w.groupby("Ward").LOS.mean()
m211 = M("2.11 PivotCharts", "Module 2.11 PivotCharts", [
    T("2.11.1", "What Is a PivotChart?", "A chart drawn from a PivotTable: it changes when the PivotTable changes."),
    T("2.11.2", "Why Use a PivotChart?", "Filter the chart with the field buttons; no re-selecting data. 50 Atlantic Pearl bookings:",
      data=[blk(HB, table="tBookingsPC", caption="Raw data: {n} bookings (tBookingsPC)")],
      steps=[("Click in tBookingsPC > Insert > PivotChart > Clustered Column > OK; RoomType to Axis, Revenue to Values", "A column per room type")],
      result=ROOM, result_fmts={"Sum of Revenue": "naira"}),
    T("2.11.3", "Difference Between Normal Charts and PivotCharts", "A normal chart uses fixed cells (the summary below, typed from the "
      "PivotTable). A PivotChart follows its PivotTable when you filter or refresh.",
      data=[dict(rows=SUM_RT, fmts={"Revenue": "naira"})], chart=dict(type="column", cats="{RoomType:}", vals=["{Revenue:}"], title="Normal chart: revenue by room type")),
    ref2("2.11.4", "Creating a PivotChart", "Insert > PivotChart creates the PivotTable and the chart together.",
         [("Click in tBookingsPC > Insert > PivotChart > PivotChart > New Worksheet", "An empty PivotTable and chart"),
          ("Channel to Axis, Revenue to Values", ", ".join(f"{k} {ng(v)}" for k, v in rev_ch.items()))],
         [["Row Labels", "Sum of Revenue"]] + [[k, int(v)] for k, v in rev_ch.items()] + [["Grand Total", int(HB.Revenue.sum())]],
         result_fmts={"Sum of Revenue": "naira"}),
    ref2("2.11.5", "Understanding the PivotChart Interface", "Field buttons on the chart; PivotChart Analyze tab; Field List.",
         [("Click the chart > PivotChart Analyze > Field Buttons", "Show or hide the grey buttons on the chart")]),
    ref2("2.11.6", "PivotChart Fields and the Linked PivotTable", "Axis = Rows, Legend = Columns.",
         [("RoomType to Axis, Channel to Legend, Revenue to Values", "Clustered columns by room type and channel")], RC,
         result_fmts={c: "naira" for c in RC[0][1:]}),
    ref2("2.11.7", "Bi-Directional Sync Between PivotTable and PivotChart", "Filter one, the other follows.",
         [("Filter the chart's Channel button to OTA", "The PivotTable also shows only OTA"),
          ("Clear the filter in the PivotTable", "The chart shows all channels again")]),
    ref2("2.11.8", "Basic PivotChart Formatting", "Add a title that states the finding, data labels, remove clutter.",
         [(f"Chart > + > Chart Title: '{rev_room.idxmax()} rooms earn the most'", "A finding as the title"), ("+ > Data Labels", "Values on the columns")]),
    ref2("2.11.9", "Changing Chart Types", "Design > Change Chart Type.",
         [("Change Chart Type > Bar", "Horizontal bars, easier to read long names"),
          ("Change Chart Type > Pie (RoomType on the axis)", ", ".join(f"{k} {v / rev_room.sum():.0%}" for k, v in rev_room.items()))]),
    ref2("2.11.10", "Filtering and Sorting in PivotCharts", "Sort the PivotTable to sort the chart.",
         [("In the PivotTable: right-click a value > Sort Largest to Smallest", "The columns re-order: " + ", ".join(rev_room.sort_values(ascending=False).index))]),
    T("2.11.11", "Practical PivotChart Examples Using the Three Datasets", "Hospital example: average length of stay by ward from 40 admissions.",
      data=[blk(_w, table="tWardPc")],
      steps=[("tWardPc > Insert > PivotChart > Column; Ward to Axis, LOS to Values > Average", ", ".join(f"{k} {v:.1f}" for k, v in _wa.items()))],
      result=[["Row Labels", "Average of LOS"]] + [[k, round(float(v), 2)] for k, v in _wa.items()] + [["Grand Total", round(float(_w.LOS.mean()), 2)]]),
])

MODULES = [m29, m210, m211]
