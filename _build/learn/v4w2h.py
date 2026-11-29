"""Edition 4 · Week 2 · Modules 2.10 PivotTables and 2.11 PivotCharts.

No PivotTable or PivotChart parts are written into the file (Excel 2019 repair risk). The tutor builds every pivot live on
tSM (sheet Data_SM); the expected result is shown as a small live table of SUMIFS / COUNTIFS, and students check each pivot
number they read with a SUMIFS / COUNTIFS / AVERAGEIFS / MAXIFS / MINIFS formula on the Solutions sheet. Charts on the 2.11
sheet are ordinary charts drawn from those live tables, so the file stays Excel 2019-safe.
"""
from __future__ import annotations

import pandas as pd

from v4w2k import A, N, SM, practical
from w2_fx import CVF

ZONES4 = ["South-West", "South-South", "North-Central", "South-East"]
YEARS = [2022, 2023, 2024, 2025]
CATS3 = ["Furniture", "Office Supplies", "Technology"]
SEEN: set = set()


def _rhs(op, v):
    if isinstance(v, pd.Timestamp):
        return f'"{op}"&DATE({v.year},{v.month},{v.day})'
    if isinstance(v, str):
        return f'"{v}"' if op == "=" else f'"{op}{v}"'
    return str(v) if op == "=" else f'"{op}{v}"'


def _mask(crits):
    m = pd.Series(True, index=SM.index)
    for c in crits:
        col, op, v = c if len(c) == 3 else (c[0], "=", c[1])
        s = SM[col]
        m &= {"=": s == v, ">=": s >= v, "<=": s <= v, "<": s < v, ">": s > v}[op]
    return m


def X(func, crits, col="Sales"):
    """(formula, value) for SUMIFS / COUNTIFS / AVERAGEIFS / MAXIFS / MINIFS on tSM. crits: (col, value) or (col, op, value)."""
    parts = []
    for c in crits:
        cc, op, v = c if len(c) == 3 else (c[0], "=", c[1])
        parts.append(f"tSM[{cc}],{_rhs(op, v)}")
    sub = SM[_mask(crits)]
    if func == "COUNTIFS":
        fx, val = f"=COUNTIFS({','.join(parts)})", len(sub)
    else:
        fx = f"={func}(tSM[{col}],{','.join(parts)})"
        val = {"SUMIFS": sub[col].sum(), "AVERAGEIFS": sub[col].mean(), "MAXIFS": sub[col].max(), "MINIFS": sub[col].min()}[func]
    assert fx not in SEEN, fx
    SEEN.add(fx)
    val = val.item() if hasattr(val, "item") else val
    return fx, val


def q(m, text, func, crits, why, col="Sales", fmt=N, extra_fx=None):
    fx, v = X(func, crits, col)
    m.num(text, v, why, fmt=fmt, formula=fx, data="tSM")
    return v


def D(y, mo, d):
    return pd.Timestamp(y, mo, d)


def qrange(y, qn):
    a = D(y, 3 * qn - 2, 1)
    b = (a + pd.offsets.QuarterEnd(0))
    return [("Order_Date", ">=", a), ("Order_Date", "<=", b)]


def mrange(y, mo):
    a = D(y, mo, 1)
    return [("Order_Date", ">=", a), ("Order_Date", "<=", a + pd.offsets.MonthEnd(0))]


def ztable(m, name, label, years=YEARS, col="Sales"):
    df = pd.DataFrame({"Zone": ZONES4})
    calc = {}
    for y in years:
        cached = [float(SM[(SM.Zone == z) & (SM.Year == y)][col].sum()) for z in ZONES4]
        calc[f"Y{y}"] = (f"=SUMIFS(tSM[{col}],tSM[Zone],[@Zone],tSM[Year],{y})", N, cached)
    return m.table(df, name, f"Expected pivot: Sum of {col} by Zone and Year", calc=calc, label=label)


# ====================================================================================================== 2.10
def m210(m, k):
    SEEN.clear()
    tot = int(SM.Sales.sum())
    zy = SM.pivot_table(index="Zone", columns="Year", values="Sales", aggfunc="sum")

    # 2.10.1
    m.sec("2.10.1", "What Is a PivotTable?")
    m.say("A PivotTable is an interactive SUMMARY of a table: it groups rows by the fields you choose and aggregates the values, without "
          "formulas. Like a till report at closing time: thousands of receipts, summarised by department in seconds.")
    ztable(m, "tPivZoneYear", f"What the pivot will show: Sum of Sales by Zone and Year from tSM ({len(SM):,} lines). Each cell here is a SUMIFS check")
    practical(m, "Your first pivot", [
        "Go to Data_SM and click any cell inside tSM.",
        "Insert › PivotTable › From Table/Range › Table/Range: tSM › New Worksheet › OK.",
        "In the field list drag Zone to Rows, Year to Columns and Sales to Values.",
        "Compare every number with the SUMIFS table above. A pivot cell = SUMIFS with the row and column items as criteria."])
    f1, v1 = X("SUMIFS", [("Zone", "South-West")])
    m.worked([("South-West, all four years (Grand Total column)", f1, v1, N, ""),
              ("Whole pivot (bottom-right Grand Total)", "=SUM(tSM[Sales])", tot, N, "")],
             label="Worked example: check the pivot with formulas")
    q(m, "Same steps: in your pivot read South-South, 2023. Check it with SUMIFS on Zone and Year.", "SUMIFS", [("Zone", "South-South"), ("Year", 2023)], "Row item + column item.")
    q(m, "Same steps: North-Central, 2024.", "SUMIFS", [("Zone", "North-Central"), ("Year", 2024)], "SUMIFS on Zone and Year.")
    q(m, "Same steps: South-East, 2022.", "SUMIFS", [("Zone", "South-East"), ("Year", 2022)], "SUMIFS on Zone and Year.")
    q(m, "Same steps: the Grand Total row for 2023 (all zones).", "SUMIFS", [("Year", 2023)], "One criterion only.")
    m.tf("A PivotTable needs you to type a formula in every cell.", False, "It aggregates without formulas.")

    # 2.10.2
    m.sec("2.10.2", "Why PivotTables Matter to Analysts")
    m.say("The same zone × year summary built twice: once with formulas (16 SUMIFS + 9 SUM), once as a pivot (3 drags). Same answer, "
          "different effort. Pivots are FAST (drag to rearrange), SAFE (no formulas to break), FLEXIBLE (double-click to drill down) and "
          "REFRESHABLE.")
    practical(m, "Drill down with a double-click", [
        "In your Zone × Year pivot double-click the South-West / 2025 cell.",
        "Excel opens a new sheet listing every line behind that number. Its row count is the COUNTIFS below.",
        "Delete the drill-down sheet when you have read it."])
    f2, v2 = X("COUNTIFS", [("Zone", "South-West"), ("Year", 2025)])
    m.worked([("Formulas in the hand-built grid", "=16+9", 25, "int", "16 SUMIFS + 9 SUM"),
              ("Lines behind South-West / 2025 (drill-down rows)", f2, v2, "int", "")],
             label="Worked example: the formula grid versus the drill-down")
    q(m, "Same steps: double-click South-East / 2022. How many lines open?", "COUNTIFS", [("Zone", "South-East"), ("Year", 2022)], "COUNTIFS on Zone and Year.", fmt="int")
    q(m, "Same steps: double-click South-South / 2024.", "COUNTIFS", [("Zone", "South-South"), ("Year", 2024)], "COUNTIFS.", fmt="int")
    q(m, "Same steps: double-click the 2024 Grand Total.", "COUNTIFS", [("Year", 2024)], "One criterion.", fmt="int")
    m.mc("A new store's lines are added to tSM. Which keeps up with one click?", ["The pivot (Refresh)", "A typed-in total",
                                                                                 "A picture of the table", "A copied-and-pasted summary"], "A",
         "Refresh re-reads the source.")
    m.pick("What does double-clicking a pivot value do?", ["Lists the rows behind it on a new sheet", "Deletes it", "Formats it", "Sorts it"],
           "Lists the rows behind it on a new sheet", "Drill down.")

    # 2.10.3
    m.sec("2.10.3", "PivotTable Data Requirements")
    m.say("A pivot is only as good as its source: ONE header row with every column named, no blank rows or columns, ONE record per row, "
          "CONSISTENT types per column, and the source is an Excel table. One text value in Sales and the pivot offers Count of Sales "
          "instead of Sum (2.10.13).")
    practical(m, "Check tSM before you pivot", [
        "Count the headers: COLUMNS(tSM).",
        "Count numbers in Sales: if COUNT equals the rows, there is no text and no blank.",
        "Count blanks in a key column with COUNTBLANK."])
    m.worked([("Headers in tSM", "=COLUMNS(tSM)", SM.shape[1], "int", "all named"),
              ("Numbers in Sales", "=COUNT(tSM[Sales])", len(SM), "int", "= rows: no text"),
              ("Blank Order_Date cells", "=COUNTBLANK(tSM[Order_Date])", 0, "int", "")],
             label="Worked example: is tSM ready?")
    m.num("Same steps: rows in tSM minus numbers in Quantity. Use ROWS and COUNT.", 0, "0 means every Quantity is a number.",
          formula="=ROWS(tSM)-COUNT(tSM[Quantity])", data="tSM")
    m.num("Same steps: blank Zone cells in tSM.", 0, "None.", formula="=COUNTBLANK(tSM[Zone])", data="tSM")
    m.num("Same steps: numbers in tSM[Profit].", len(SM), "Every line.", formula="=COUNT(tSM[Profit])", data="tSM")
    m.mc("Your source has two header rows (a title above the real headers). What happens?", ["The pivot uses the title row as field names",
                                                                                            "Nothing", "Excel deletes the title", "The pivot sums twice"],
         "A", "One header row only.")
    m.yn("Is a source with one record per row ready for a pivot (other checks passed)?", "Yes", "That is the rule.")

    # 2.10.4
    m.sec("2.10.4", "The Four PivotTable Areas")
    m.say("Drag fields into FOUR areas. ROWS and COLUMNS decide the grouping; VALUES are aggregated; FILTERS limit the data.")
    m.grid(["Area", "Field"], [["Filters", "Year = 2025"], ["Columns", "Category"], ["Rows", "Zone"], ["Values", "Sum of Sales"]], spans=[4, 8],
           label="The FY2025 Zone × Category pivot")
    practical(m, "Fill all four areas", [
        "New pivot on tSM. Year → Filters, Category → Columns, Zone → Rows, Sales → Values.",
        "Open the Year filter at the top › choose 2025 › OK.",
        "Each cell is SUMIFS with three criteria: zone, category and year."])
    f3, v3 = X("SUMIFS", [("Zone", "South-West"), ("Category", "Technology"), ("Year", 2025)])
    m.worked([("South-West, Technology, 2025", f3, v3, N, "")], label="Worked example: one cell of the four-area pivot")
    q(m, "Same steps: North-Central, Furniture, 2025.", "SUMIFS", [("Zone", "North-Central"), ("Category", "Furniture"), ("Year", 2025)], "Three criteria.")
    q(m, "Same steps: South-East, Office Supplies, 2025.", "SUMIFS", [("Zone", "South-East"), ("Category", "Office Supplies"), ("Year", 2025)], "Three criteria.")
    q(m, "Change the filter to 2024: South-South, Technology.", "SUMIFS", [("Zone", "South-South"), ("Category", "Technology"), ("Year", 2024)], "Year 2024.")
    m.pick("Which area limits the whole pivot without changing its layout?", ["Filters", "Rows", "Columns", "Values"], "Filters", "Report filter.")
    m.pick("Which area is aggregated (summed, counted…)?", ["Values", "Rows", "Columns", "Filters"], "Values", "Values.")

    # 2.10.5
    zs = SM.groupby("Zone").Sales.sum()
    m.sec("2.10.5", "Creating a PivotTable")
    m.say("Click any cell in tSM › Insert › PivotTable › From Table/Range › New Worksheet › OK, then drag fields. Rows sort A to Z by "
          "default, not by size.")
    practical(m, "Zone totals in four clicks", [
        "Click any cell in tSM.", "Insert › PivotTable › From Table/Range. Table/Range: tSM; New Worksheet › OK.",
        "Drag Zone to Rows and Sales to Values.", "Check North-Central with SUMIFS (worked example)."])
    f4, v4 = X("SUMIFS", [("Zone", "North-Central")])
    m.worked([("North-Central, all years", f4, v4, N, "first row (A to Z)")], label="Worked example: the first row of the pivot")
    q(m, "Same steps: South-East, all years.", "SUMIFS", [("Zone", "South-East")], "SUMIFS on Zone.")
    q(m, "Same steps: South-South, all years.", "SUMIFS", [("Zone", "South-South")], "SUMIFS on Zone.")
    q(m, "Same steps with Category in Rows: Technology, all years.", "SUMIFS", [("Category", "Technology")], "SUMIFS on Category.")
    q(m, "Same steps with Segment in Rows: Corporate, all years.", "SUMIFS", [("Segment", "Corporate")], "SUMIFS on Segment.")
    m.pick("In what order are the Zone rows shown by default?", ["A to Z", "Largest first", "Smallest first", "Random"], "A to Z",
           "Sort by value to rank.")

    # 2.10.6
    old = SM[SM.Year <= 2024]
    m.sec("2.10.6", "Choosing the Data Source: Range, Table or Data Model")
    m.say("Build on a TABLE, not a fixed range: a table grows with new rows and the pivot follows on Refresh. A Range has fixed edges and "
          "misses new rows; the Data Model links several tables and offers Distinct Count (Week 3).")
    m.grid(["Source", "Rows seen", "Total sales"], [["Fixed range (2022-2024 only)", f"{len(old):,}", naira_m(old.Sales.sum())],
                                                    ["Table tSM", f"{len(SM):,}", naira_m(tot)]], spans=[5, 3, 4],
           label="A pivot built before the 2025 lines were added")
    practical(m, "See a fixed range miss new rows", [
        "Insert › PivotTable › Table/Range: type the address of the 2022-2024 rows only (e.g. Data_SM!$A$1:$V$" + str(len(old) + 1) + ").",
        "Sales to Values: the total is the 2022-2024 figure. The 2025 lines are outside the range.",
        "PivotTable Analyze › Change Data Source › type tSM › OK: the total jumps to every line."])
    f5, v5 = X("COUNTIFS", [("Year", "<=", 2024)])
    f6, v6 = X("SUMIFS", [("Year", "<=", 2024)])
    m.worked([("Rows the fixed range saw", f5, v5, "int", ""), ("Sales the fixed range saw", f6, v6, N, "")],
             label="Worked example: what the range missed")
    q(m, "Same steps: lines in 2022 only.", "COUNTIFS", [("Year", 2022)], "COUNTIFS on Year.", fmt="int")
    q(m, "Same steps: sales the range missed (the 2025 lines).", "SUMIFS", [("Year", ">=", 2025)], "Year ≥ 2025.")
    q(m, "Same steps: lines from 2023 onwards.", "COUNTIFS", [("Year", ">=", 2023)], "Year ≥ 2023.", fmt="int")
    m.pick("Which source offers Distinct Count?", ["Data Model", "Range", "Table", "Any source"], "Data Model", "Add this data to the Data Model.")
    m.tf("A pivot on a table sees new rows after Refresh.", True, "The table grows.")

    # 2.10.7
    m.sec("2.10.7", "Placing Fields in the Rows Area")
    m.say("Each field in Rows adds a LEVEL. The outer field groups the inner one. Drag to reorder; click − or + to collapse; Design › "
          "Report Layout › Tabular Form for a flat table.")
    practical(m, "Two levels in Rows", [
        "New pivot on tSM, Year → Filters = 2025.", "Drag Zone to Rows, then Category under it.",
        "South-West shows a subtotal with three categories beneath."])
    f7, v7 = X("SUMIFS", [("Zone", "South-West"), ("Year", 2025)])
    f8, v8 = X("SUMIFS", [("Zone", "South-West"), ("Category", "Furniture"), ("Year", 2025)])
    m.worked([("South-West subtotal, 2025", f7, v7, N, ""), ("    Furniture under it", f8, v8, N, "")], label="Worked example: two levels")
    q(m, "Same steps: South-South subtotal, 2025.", "SUMIFS", [("Zone", "South-South"), ("Year", 2025)], "Zone + year.")
    q(m, "Same steps: South-South › Office Supplies, 2025.", "SUMIFS", [("Zone", "South-South"), ("Category", "Office Supplies"), ("Year", 2025)], "Three criteria.")
    q(m, "Swap the levels (Category outer, Zone inner), year 2023: Furniture › South-East.", "SUMIFS",
      [("Category", "Furniture"), ("Zone", "South-East"), ("Year", 2023)], "Same numbers, different nesting.")
    m.pick("Which layout gives a flat table with every label repeated?", ["Tabular Form + Repeat All Item Labels", "Compact Form", "Outline Form",
                                                                         "Show in Columns"], "Tabular Form + Repeat All Item Labels", "Design › Report Layout.")

    # 2.10.8
    m.sec("2.10.8", "Placing Fields in the Columns Area")
    m.say("Columns spread a field ACROSS the top. Keep it short: Year gives 4 value columns, Quarter within Year 16, Month over all years 48 "
          "(too wide). Put the field with MORE items in Rows and the one with fewer in Columns.")
    practical(m, "Quarters across the top", [
        "Pivot on tSM: Zone → Rows, Order_Date → Columns (Excel groups it), Sales → Values.",
        "Right-click a date heading › Group › tick Quarters and Years.",
        "Each cell is SUMIFS with a date range for the quarter."])
    f9, v9 = X("SUMIFS", [("Zone", "South-West")] + qrange(2025, 4))
    m.worked([("Value columns for Quarter within Year", "=4*4", 16, "int", ""),
              ("South-West, Q4 2025", f9, v9, N, "1 Oct to 31 Dec")], label="Worked example: a quarter column")
    q(m, "Same steps: South-West, Q3 2025.", "SUMIFS", [("Zone", "South-West")] + qrange(2025, 3), "1 Jul to 30 Sep.")
    q(m, "Same steps: South-South, Q1 2024.", "SUMIFS", [("Zone", "South-South")] + qrange(2024, 1), "1 Jan to 31 Mar.")
    m.num("Sub_Category in Columns: how many value columns (excluding Grand Total)? Read the pivot.", int(SM.Sub_Category.nunique()),
          "One per sub-category.", data="tSM")
    m.pick("Zone (4 items) and Store_Name (12 items): which goes in Columns?", ["Zone", "Store_Name"], "Zone", "Fewer items across the top.")

    # 2.10.9
    s25 = SM[SM.Year == 2025]
    m.sec("2.10.9", "Adding Values and Choosing Aggregations")
    m.say("Value Field Settings › Summarize Values By changes Sum to Count, Average, Max, Min and others. Distinct Count needs 'Add this "
          "data to the Data Model' when the pivot is created.")
    practical(m, "Sales in Values four times", [
        "Pivot on tSM, Year → Filters = 2025. Drag Sales into Values four times.",
        "Right-click each › Value Field Settings › Sum, Count, Average, Max.",
        "Check each with the matching …IFS function."])
    fa, va = X("AVERAGEIFS", [("Year", 2025)])
    fm, vm = X("MAXIFS", [("Year", 2025)])
    m.worked([("Average of Sales, 2025", fa, va, "dec2", ""), ("Max of Sales, 2025", fm, vm, N, "")], label="Worked example: other aggregations")
    q(m, "Same steps: Average of Sales for 2022.", "AVERAGEIFS", [("Year", 2022)], "AVERAGEIFS.", fmt="dec2")
    q(m, "Same steps: Max of Profit, 2025.", "MAXIFS", [("Year", 2025)], "MAXIFS on Profit.", col="Profit")
    q(m, "Same steps: Min of Profit, 2024.", "MINIFS", [("Year", 2024)], "MINIFS on Profit.", col="Profit")
    q(m, "Same steps: Count of Sales, 2023.", "COUNTIFS", [("Year", 2023)], "Count = lines.", fmt="int")
    q(m, "Same steps: Average of Quantity, 2025.", "AVERAGEIFS", [("Year", 2025)], "AVERAGEIFS on Quantity.", col="Quantity", fmt="dec2")
    m.num("Data Model pivot: Distinct Count of Order_ID for 2024. Read it.", int(SM[SM.Year == 2024].Order_ID.nunique()), "Distinct orders.", data="tSM")

    # 2.10.10
    m.sec("2.10.10", "Using Report Filters")
    m.say("A field in FILTERS limits the whole pivot to the items you choose. PivotTable Analyze › Options › Show Report Filter Pages makes "
          "one sheet per item.")
    practical(m, "A store pivot for one year", [
        "Pivot on tSM: Store_Name → Rows, Sales and Profit → Values, Year → Filters.",
        "Filter Year = 2025.", "Tick 'Select Multiple Items' to choose several years."])
    fi, vi = X("SUMIFS", [("Store_Name", "Lagos - Ikeja"), ("Year", 2025)])
    m.worked([("Lagos - Ikeja Sales, filter 2025", fi, vi, N, "the top store")], label="Worked example: one filtered row")
    q(m, "Same steps: Port Harcourt - GRA Profit, 2025.", "SUMIFS", [("Store_Name", "Port Harcourt - GRA"), ("Year", 2025)], "Profit.", col="Profit")
    q(m, "Same steps: Lagos - Lekki Sales, 2025.", "SUMIFS", [("Store_Name", "Lagos - Lekki"), ("Year", 2025)], "Sales.")
    q(m, "Change the filter to 2024: Lagos - Ikeja Sales.", "SUMIFS", [("Store_Name", "Lagos - Ikeja"), ("Year", 2024)], "Year 2024.")
    q(m, "Filter 2023: Abuja - Garki Profit.", "SUMIFS", [("Store_Name", "Abuja - Garki"), ("Year", 2023)], "Profit.", col="Profit")
    m.num("Show Report Filter Pages on Year: how many new sheets?", 4, "One per year.", data="tSM")

    # 2.10.11
    m.sec("2.10.11", "Grouping Dates")
    m.say("Drop a date field into Rows and Excel groups it by Years, Quarters and Months. Right-click › Group to change; Days with 7 for "
          "weeks. Dates stored as TEXT cannot be grouped: fix them first (2.5.9, 2.6.6).")
    practical(m, "FY2025 by quarter", [
        "Pivot on tSM: Order_Date → Rows, Sales → Values.", "Right-click a date › Group › Quarters and Years › OK.",
        "Collapse to 2025: four quarters."])
    fq, vq = X("SUMIFS", qrange(2025, 1))
    m.worked([("Q1 2025", fq, vq, N, "1 Jan to 31 Mar")], label="Worked example: a quarter checked")
    q(m, "Same steps: Q2 2025.", "SUMIFS", qrange(2025, 2), "1 Apr to 30 Jun.")
    q(m, "Same steps: Q3 2025.", "SUMIFS", qrange(2025, 3), "1 Jul to 30 Sep.")
    q(m, "Same steps: Q4 2024.", "SUMIFS", qrange(2024, 4), "1 Oct to 31 Dec 2024.")
    q(m, "Group by Months instead: March 2025.", "SUMIFS", mrange(2025, 3), "1 to 31 Mar.")
    m.mc("Right-click › Group says 'Cannot group that selection'. Most likely cause?", ["Some dates are text", "Too many rows",
                                                                                       "The pivot is sorted", "The file is .xlsx"], "A", "Fix text dates.")

    # 2.10.12
    m.sec("2.10.12", "Grouping Numbers and Text")
    m.say("Right-click a NUMBER field in Rows › Group to make equal bands (Starting at, Ending at, By). Unequal bands need a helper column. "
          "Select TEXT items › Group Selection to combine them.")
    practical(m, "Line-size bands", [
        "Pivot on tSM, Year filter 2025: Sales → Rows, Sales → Values as Count.",
        "For unequal bands add a helper column in tSM with nested IF, then put it in Rows.",
        "Check each band with COUNTIFS."])
    fb, vb = X("COUNTIFS", [("Year", 2025), ("Sales", "<", 50000)])
    m.worked([("Lines under ₦50k, 2025", fb, vb, "int", ""),
              ("Helper band for a ₦120,000 line", '=IF(120000<50000,"Under 50k",IF(120000<200000,"50k-200k","200k+"))', "50k-200k", "gen", "")],
             label="Worked example: one band")
    q(m, "Same steps: lines ₦50k to under ₦200k, 2025.", "COUNTIFS", [("Year", 2025), ("Sales", ">=", 50000), ("Sales", "<", 200000)], "Two Sales criteria.", fmt="int")
    q(m, "Same steps: lines ₦200k to under ₦1m, 2025.", "COUNTIFS", [("Year", 2025), ("Sales", ">=", 200000), ("Sales", "<", 1000000)], "Two Sales criteria.", fmt="int")
    q(m, "Same steps: lines of ₦1m and above, 2025.", "COUNTIFS", [("Year", 2025), ("Sales", ">=", 1000000)], "One Sales criterion.", fmt="int")
    q(m, "Sum of Sales in the ₦1m-and-above band, 2025.", "SUMIFS", [("Year", 2025), ("Sales", ">=", 1000000)], "SUMIFS, same criteria.")
    m.pick("Select Lagos - Ikeja and Lagos - Lekki in Rows › Group Selection. What appears?", ["A new group (Group1) holding both",
                                                                                              "They are deleted", "They are summed into Ikeja"],
           "A new group (Group1) holding both", "Rename it Lagos.")

    # 2.10.13
    m.sec("2.10.13", "The Default Summarisation Trap: Sum versus Count")
    m.say("If any cell in a numeric field is TEXT or BLANK, the pivot defaults to COUNT. The numbers look plausible but they are line counts. "
          "In the raw dirty file 234 Sales values are text, so a pivot on it defaults to Count of Sales. Always read the field caption.")
    practical(m, "See the trap", [
        "Pivot on tDirty25 (Data_Dirty25): Zone → Rows, Sales → Values. The caption says Count of Sales.",
        "Pivot on tSM, Year 2025: Zone → Rows, Sales → Values: Sum of Sales.",
        "Change the clean pivot to Count to see both: counts are lines, not naira."])
    fc, vc = X("COUNTIFS", [("Zone", "North-Central"), ("Year", 2025)])
    m.worked([("North-Central Count of Sales, 2025", fc, vc, "int", "lines, not naira")], label="Worked example: what Count really counts")
    q(m, "Same steps: South-East Count of Sales, 2025.", "COUNTIFS", [("Zone", "South-East"), ("Year", 2025)], "Lines.", fmt="int")
    q(m, "Same steps: South-South Count of Sales, 2025.", "COUNTIFS", [("Zone", "South-South"), ("Year", 2025)], "Lines.", fmt="int")
    q(m, "Same steps: North-Central Count of Sales, 2024.", "COUNTIFS", [("Zone", "North-Central"), ("Year", 2024)], "Lines.", fmt="int")
    m.mc("A pivot shows 'Count of Sales: 1,095'. What does 1,095 mean?", ["1,095 lines", "₦1,095", "₦1,095 thousand", "1,095 customers"], "A",
         "Count = lines.")
    m.pick("Which caption warns that text slipped into a number column?", ["Count of Sales", "Sum of Sales", "Average of Sales"], "Count of Sales",
           "The default changed.")

    # 2.10.14
    m.sec("2.10.14", "Show Values As: Percentages and Differences")
    m.say("Value Field Settings › Show Values As turns totals into % of Grand Total, % of Row Total, Difference From a previous item, "
          "Running Total or Rank. Add Sales twice to show the value AND the %.")
    practical(m, "% of row and difference from last year", [
        "Zone × Year pivot. Add Sales a second time.", "Second field › Show Values As › % of Row Total.",
        "Add Sales a third time › Show Values As › Difference From › Base field Year › Base item (previous)."])
    fs = '=SUMIFS(tSM[Sales],tSM[Zone],"South-West",tSM[Year],2025)/SUMIFS(tSM[Sales],tSM[Zone],"South-West")'
    fd = '=SUMIFS(tSM[Sales],tSM[Zone],"South-West",tSM[Year],2025)-SUMIFS(tSM[Sales],tSM[Zone],"South-West",tSM[Year],2024)'
    sw = zy.loc["South-West"]
    m.worked([("South-West 2025, % of Row Total", fs, sw[2025] / sw.sum(), "pct", ""),
              ("South-West, Difference From 2024", fd, int(sw[2025] - sw[2024]), N, "")], label="Worked example: two Show Values As")
    for z in ["South-South", "North-Central"]:
        r = zy.loc[z]
        m.num(f"Same steps: {z} 2025, % of Row Total.", r[2025] / r.sum(), "2025 ÷ all four years.", fmt="pct",
              formula=f'=SUMIFS(tSM[Sales],tSM[Zone],"{z}",tSM[Year],2025)/SUMIFS(tSM[Sales],tSM[Zone],"{z}")', data="tSM")
    r = zy.loc["South-East"]
    m.num("Same steps: South-East, Difference From 2024 (the 2025 cell).", int(r[2025] - r[2024]), "2025 − 2024.", fmt=N,
          formula='=SUMIFS(tSM[Sales],tSM[Zone],"South-East",tSM[Year],2025)-SUMIFS(tSM[Sales],tSM[Zone],"South-East",tSM[Year],2024)', data="tSM")
    m.num("% of Column Total: South-West's share of 2025 sales.", sw[2025] / zy[2025].sum(), "South-West 2025 ÷ all zones 2025.", fmt="pct",
          formula='=SUMIFS(tSM[Sales],tSM[Zone],"South-West",tSM[Year],2025)/SUMIFS(tSM[Sales],tSM[Year],2025)', data="tSM")
    m.pick("Which Show Values As gives each year's share of the zone's four years?", ["% of Row Total", "% of Column Total", "% of Grand Total",
                                                                                      "Running Total In"], "% of Row Total", "The row is the zone.")

    # 2.10.15
    ik = SM[(SM.Store_Name == "Lagos - Ikeja") & (SM.Year == 2025)]
    m.sec("2.10.15", "Number Formatting in PivotTables")
    m.say("Format through Value Field Settings › Number Format, NOT the Home tab: the format then survives refresh and re-layout.")
    m.grid(["Field", "Format code", "Shows"], [["Sum of Sales", "₦#,##0", f"₦{int(ik.Sales.sum()):,}"], ["Margin", "0.0%", f"{ik.Profit.sum() / ik.Sales.sum():.1%}"],
                                               ["Lines", "#,##0", f"{len(s25):,}"], ["Sales in millions", "₦#,##0.0,,\"m\"", f"₦{ik.Sales.sum() / 1e6:.1f}m"]],
           spans=[4, 4, 4], label="FY2025 store pivot for a board report")
    practical(m, "Format that survives refresh", [
        "Right-click Sum of Sales › Value Field Settings › Number Format › Custom › ₦#,##0 › OK.",
        "Refresh: the format stays. Compare a cell formatted from the Home tab: it can be lost on refresh or re-layout.",
        "TEXT shows what a code does (worked example)."])
    m.worked([("₦ millions code on Ikeja's 2025 sales", f'=TEXT({int(ik.Sales.sum())},"#,##0.0,,")', f"{ik.Sales.sum() / 1e6:,.1f}", "gen", "two commas = millions"),
              ("Ikeja margin, 2025", '=SUMIFS(tSM[Profit],tSM[Store_Name],"Lagos - Ikeja",tSM[Year],2025)/' + fi[1:], ik.Profit.sum() / ik.Sales.sum(), "pct", "")],
             label="Worked example: format codes")
    m.short('Same steps: =TEXT(93922995,"#,##0.0,,"). What does it show?', "93.9", "Millions, one decimal.")
    m.short('Same steps: =TEXT(70819092,"#,##0,"). What does it show?', "70,819", "One comma = thousands.")
    m.short('Same steps: =TEXT(0.2007,"0.0%").', "20.1%", "Percent, one decimal.")
    m.mc("You format pivot cells from the Home tab, then refresh. What can happen?", ["The format is lost", "The values double",
                                                                                     "The pivot is deleted", "Nothing ever"], "A", "Use Value Field Settings.")

    # 2.10.16
    st = SM[SM.Year == 2025].groupby("Store_Name")[["Sales", "Profit"]].sum()
    names = sorted(st.index)
    df16 = pd.DataFrame({"Store_Name": names})
    m.sec("2.10.16", "Sorting and Filtering Within PivotTables")
    m.say("Sort by a value to RANK; use Value Filters › Top 10 for the top or bottom N. Label Filters handle text rules.")
    t16 = m.table(df16, "tStore25", "Expected pivot: FY2025 Sales and Profit by store",
                  calc={"Sales": ('=SUMIFS(tSM[Sales],tSM[Store_Name],[@Store_Name],tSM[Year],2025)', N, [float(st.Sales[n]) for n in names]),
                        "Profit": ('=SUMIFS(tSM[Profit],tSM[Store_Name],[@Store_Name],tSM[Year],2025)', N, [float(st.Profit[n]) for n in names])},
                  label="What the FY2025 store pivot shows (live SUMIFS)")
    srt = st.sort_values("Sales", ascending=False)
    lo = st.sort_values("Profit")
    practical(m, "Rank the stores", [
        "Store pivot, Year 2025. Right-click a Sales value › Sort › Largest to Smallest.",
        "Row filter › Value Filters › Top 10 › Bottom 2 by Sum of Profit.",
        "Check with LARGE / SMALL / INDEX-MATCH on tStore25."])
    m.worked([("Top sales", "=MAX(tStore25[Sales])", int(srt.Sales.iloc[0]), N, srt.index[0]),
              ("Which store", "=INDEX(tStore25[Store_Name],MATCH(MAX(tStore25[Sales]),tStore25[Sales],0))", srt.index[0], "gen", "")],
             label="Worked example: rank with formulas", )
    m.num("Same steps: 2nd highest sales (LARGE).", int(srt.Sales.iloc[1]), srt.index[1] + ".", fmt=N, formula="=LARGE(tStore25[Sales],2)", data="tStore25")
    m.num("Same steps: the biggest loss (lowest Profit).", int(lo.Profit.iloc[0]), lo.index[0] + ".", fmt=N, formula="=MIN(tStore25[Profit])", data="tStore25")
    m.short("Same steps: which store has the biggest loss?", lo.index[0], "INDEX-MATCH on MIN(Profit).",
            )
    m.num("Same steps: 2nd biggest loss (SMALL).", int(lo.Profit.iloc[1]), lo.index[1] + ".", fmt=N, formula="=SMALL(tStore25[Profit],2)", data="tStore25")
    m.num("Value Filter 'Sum of Profit less than 0': how many stores remain?", int((st.Profit < 0).sum()), "COUNTIF < 0.",
          formula='=COUNTIF(tStore25[Profit],"<0")', data="tStore25")

    # 2.10.17
    m.sec("2.10.17", "Refreshing PivotTables")
    m.say("A pivot keeps a COPY of its source (the pivot cache). It does not update until you refresh: right-click › Refresh (Alt+F5) or "
          "Data › Refresh All (Ctrl+Alt+F5). Every pivot on the same source shares one cache.")
    practical(m, "December's file arrives", [
        "Imagine the pivot was built when tSM held only Jan-Nov 2025 for FY2025.",
        "The December lines are appended to tSM. The pivot still shows the old total.",
        "Data › Refresh All: the FY2025 total now includes December."])
    jn = [("Order_Date", ">=", D(2025, 1, 1)), ("Order_Date", "<=", D(2025, 11, 30))]
    fj, vj = X("SUMIFS", jn)
    fjc, vjc = X("COUNTIFS", jn)
    m.worked([("Jan-Nov 2025 lines (before refresh)", fjc, vjc, "int", ""), ("Jan-Nov 2025 sales", fj, vj, N, "")],
             label="Worked example: the pivot before refresh")
    q(m, "Same steps: December 2025 sales (what the refresh adds).", "SUMIFS", mrange(2025, 12), "1 to 31 Dec.")
    q(m, "Same steps: December 2025 lines.", "COUNTIFS", mrange(2025, 12), "1 to 31 Dec.", fmt="int")
    q(m, "Same steps for FY2024: Jan-Nov 2024 sales.", "SUMIFS", [("Order_Date", ">=", D(2024, 1, 1)), ("Order_Date", "<=", D(2024, 11, 30))], "1 Jan to 30 Nov 2024.")
    m.pick("Which shortcut refreshes every pivot and query in the workbook?", ["Ctrl+Alt+F5", "Alt+F5", "F9", "Ctrl+S"], "Ctrl+Alt+F5", "Refresh All.")
    m.tf("Refreshing one pivot also refreshes other pivots built on the same source.", True, "They share one cache.")

    # 2.10.18
    m.sec("2.10.18", "Slicers and Timelines with PivotTables")
    m.say("A SLICER is a set of filter buttons for one field. A TIMELINE is a slider for a date field by year, quarter, month or day. "
          "Slicer › Report Connections lets one slicer control several pivots.")
    practical(m, "A Zone slicer and an Order_Date timeline", [
        "Click the Zone × Year pivot › PivotTable Analyze › Insert Slicer › Zone.",
        "Insert Timeline › Order_Date. Set the timeline to QUARTERS.",
        "Slicer › Report Connections: tick every pivot it should control."])
    fsl, vsl = X("SUMIFS", [("Zone", "South-East")] + qrange(2025, 4))
    m.worked([("Slicer South-East, timeline Q4 2025", fsl, vsl, N, "")], label="Worked example: a slicer + timeline selection")
    q(m, "Same steps: slicer North-Central, timeline Q2 2025.", "SUMIFS", [("Zone", "North-Central")] + qrange(2025, 2), "Zone + quarter.")
    q(m, "Same steps: Category slicer Furniture, timeline year 2023.", "SUMIFS", [("Category", "Furniture"), ("Year", 2023)], "Category + year.")
    q(m, "Same steps: Segment slicer Home Office, timeline December 2025.", "SUMIFS", [("Segment", "Home Office")] + mrange(2025, 12), "Segment + month.")
    m.pick("Which tool filters a DATE field with a slider?", ["Timeline", "Slicer", "Report filter", "Label filter"], "Timeline", "Dates only.")
    m.pick("How does one slicer control two pivots?", ["Slicer › Report Connections", "Copy the slicer", "Group the pivots", "Refresh All"],
           "Slicer › Report Connections", "Tick each pivot.")


def naira_m(v):
    return f"₦{v / 1e6:,.1f}m"


# ====================================================================================================== 2.11
def m211(m, k):
    zy = SM.pivot_table(index="Zone", columns="Year", values="Sales", aggfunc="sum")
    zp = SM.pivot_table(index="Zone", columns="Year", values="Profit", aggfunc="sum")

    # 2.11.1
    m.sec("2.11.1", "What Is a PivotChart?")
    m.say("A PivotChart is a chart whose data comes from a PivotTable. Its axis, legend and values ARE the pivot's fields. Change the pivot "
          "and the chart changes; filter the chart and the pivot filters too.")
    t = ztable(m, "tChZoneYear", "The pivot behind the chart: Sales by Zone, 2022 and 2025 (live SUMIFS)", years=[2022, 2025])
    m.chart("column", [{"name": "2022", "categories": t.ref("Zone"), "values": t.ref("Y2022")},
                       {"name": "2025", "categories": t.ref("Zone"), "values": t.ref("Y2025")}],
            "Sales by zone, 2022 vs 2025 (what the PivotChart shows)", y_fmt='#,##0,,"m"')
    practical(m, "Your first PivotChart", [
        "Pivot on tSM: Zone → Rows, Year → Columns, Sales → Values.",
        "Click inside it › PivotTable Analyze › PivotChart › Clustered Column › OK.",
        "Year button on the chart › untick 2023 and 2024: the chart matches the picture above."])
    m.worked([("South-West 2025 bar", "=" + t.cell(0, "Y2025"), int(zy.loc["South-West", 2025]), N, "tallest bar"),
              ("Growth of South-West, 2022 → 2025", "=" + t.cell(0, "Y2025") + "/" + t.cell(0, "Y2022") + "-1",
               zy.loc["South-West", 2025] / zy.loc["South-West", 2022] - 1, "pct", "")], label="Worked example: read the bars")
    for z in ["South-South", "North-Central"]:
        q(m, f"Same steps with Profit in Values: the {z} 2025 bar.", "SUMIFS", [("Zone", z), ("Year", 2025)], "Profit bar.", col="Profit")
    r = zy.loc["South-East"]
    m.num("Same steps: growth of South-East, 2022 → 2025.", r[2025] / r[2022] - 1, "2025 ÷ 2022 − 1.", fmt="pct",
          formula="=" + t.cell(3, "Y2025") + "/" + t.cell(3, "Y2022") + "-1", data="tChZoneYear")
    m.tf("Filtering a PivotChart also filters its PivotTable.", True, "One object seen twice.")

    # 2.11.2
    m.sec("2.11.2", "Why Use a PivotChart?")
    m.say("Patterns that are hard to see in a table jump out of a chart. Q4 is the biggest quarter every year, at 37-39% of annual sales: "
          "plan stock and staff for the fourth quarter.")
    qs = SM.assign(Q=SM.Order_Date.dt.quarter).pivot_table(index="Year", columns="Q", values="Sales", aggfunc="sum")
    dfq = pd.DataFrame({"Year": YEARS})
    calc = {}
    for qq in range(1, 5):
        calc[f"Q{qq}"] = (f"=SUMIFS(tSM[Sales],tSM[Year],[@Year],tSM[Order_Date],\">=\"&DATE([@Year],{3 * qq - 2},1),"
                          f"tSM[Order_Date],\"<\"&DATE([@Year],{3 * qq + 1},1))", N, [float(qs.loc[y, qq]) for y in YEARS])
    tq = m.table(dfq, "tChQuarter", "Expected pivot: Sales by Year and Quarter", fmts={"Year": "gen"}, calc=calc,
                 label="The pivot behind the chart: Year × Quarter (live SUMIFS)")
    m.chart("column", [{"name": f"Q{qq}", "categories": tq.ref("Year"), "values": tq.ref(f"Q{qq}")} for qq in range(1, 5)],
            "Q4 is the biggest quarter every year", y_fmt='#,##0,,"m"')
    practical(m, "See the Q4 pattern", [
        "Pivot on tSM: Order_Date → Columns grouped by Quarters, Year → Rows, Sales → Values.",
        "PivotChart › Clustered Column. The gold-coloured Q4 column is tallest in every year.",
        "Q4 share = Q4 ÷ the year's total (worked example)."])
    y25 = qs.loc[2025]
    m.worked([("Q4 share of 2025", f"={tq.cell(3, 'Q4')}/SUM({tq.cell(3, 'Q1')}:{tq.cell(3, 'Q4')})", y25[4] / y25.sum(), "pct", "")],
             label="Worked example: Q4's share")
    for i, y in enumerate(YEARS[:3]):
        yy = qs.loc[y]
        m.num(f"Same steps: Q4 share of {y}.", yy[4] / yy.sum(), "Q4 ÷ year.", fmt="pct",
              formula=f"={tq.cell(i, 'Q4')}/SUM({tq.cell(i, 'Q1')}:{tq.cell(i, 'Q4')})", data="tChQuarter")
    m.num("Same steps: Q1 share of 2025.", y25[1] / y25.sum(), "Q1 ÷ year.", fmt="pct",
          formula=f"={tq.cell(3, 'Q1')}/SUM({tq.cell(3, 'Q1')}:{tq.cell(3, 'Q4')})", data="tChQuarter")
    m.open("Write a one-sentence chart title that states the finding of the Year × Quarter chart.",
           "Q4 brings in 37-39% of sales every year: plan stock and staff for October to December.")

    # 2.11.3
    m.sec("2.11.3", "Difference Between Normal Charts and PivotCharts")
    m.say("A normal chart is drawn from FIXED cells. A PivotChart is drawn from a pivot, so it follows new data and filters. Normal charts "
          "offer scatter, histogram and map types; PivotCharts do not.")
    m.grid(["", "Normal chart", "PivotChart"], [["Bars shown after December is added", "11 (Jan-Nov)", "12"],
                                                ["Field buttons", "No", "Yes"], ["Scatter, histogram, map", "Available", "Not available"]],
           spans=[5, 3, 4], label="FY2025 sales by month, after December is added")
    practical(m, "Compare the two", [
        "Normal chart: select a fixed block of Jan-Nov monthly totals › Insert › Column.",
        "PivotChart: pivot on tSM by month (filter 2025) › PivotChart.",
        "Add December: the PivotChart gains a bar after Refresh; the normal chart does not."])
    jn = [("Year", 2025), ("Order_Date", "<", D(2025, 12, 1))]
    fj, vj = X("SUMIFS", jn)
    m.worked([("Total behind the normal chart (Jan-Nov 2025)", fj, vj, N, ""), ("Bars after refresh", "=11+1", 12, "int", "")],
             label="Worked example: what each chart shows")
    q(m, "Same steps for FY2024: total behind a Jan-Nov normal chart.", "SUMIFS", [("Year", 2024), ("Order_Date", "<", D(2024, 12, 1))], "Year 2024, before 1 Dec.")
    q(m, "Same steps: the December 2024 bar the normal chart misses.", "SUMIFS", mrange(2024, 12), "1 to 31 Dec 2024.")
    m.pick("You need a scatter of Discount against Profit. Which chart?", ["Normal chart", "PivotChart"], "Normal chart", "PivotCharts have no scatter.")
    m.tf("A normal chart adds a bar automatically when new months are appended below its fixed range.", False, "Fixed cells.")

    # 2.11.4
    cs = SM[SM.Year == 2025].groupby("Category").Profit.sum()
    m.sec("2.11.4", "Creating a PivotChart")
    m.say("Click inside the pivot › PivotTable Analyze › PivotChart › choose a type › OK. Or Insert › PivotChart from the table directly: "
          "pivot and chart together.")
    practical(m, "Pivot and chart together", [
        "Click any cell in tSM › Insert › PivotChart › New Worksheet › OK.",
        "Category → Axis, Profit → Values, Year → Filters = 2025.", "Check each bar with SUMIFS."])
    fcp, vcp = X("SUMIFS", [("Category", "Technology"), ("Year", 2025)], col="Profit")
    m.worked([("Technology profit bar, 2025", fcp, vcp, N, "")], label="Worked example: one bar")
    q(m, "Same steps: Furniture profit bar, 2025.", "SUMIFS", [("Category", "Furniture"), ("Year", 2025)], "SUMIFS on Profit.", col="Profit")
    q(m, "Same steps: Office Supplies profit bar, 2025.", "SUMIFS", [("Category", "Office Supplies"), ("Year", 2025)], "SUMIFS on Profit.", col="Profit")
    q(m, "Change the filter to 2022: Technology profit bar.", "SUMIFS", [("Category", "Technology"), ("Year", 2022)], "Year 2022.", col="Profit")
    m.pick("Which route builds the pivot and the chart in one go?", ["Insert › PivotChart", "Insert › Column chart", "Home › Format as Table",
                                                                    "Data › Refresh All"], "Insert › PivotChart", "Both at once.")

    # 2.11.5
    m.sec("2.11.5", "Understanding the PivotChart Interface")
    m.say("A PivotChart has the parts of a normal chart plus FIELD BUTTONS and its own ribbon tabs: PivotChart Analyze (Refresh, Field List, "
          "Field Buttons), Design and Format (chart type, styles, colours).")
    m.grid(["Part", "What it does here"], [["PivotChart Analyze tab", "Refresh, Field List, Field Buttons"], ["Design and Format tabs", "Change Chart Type, styles, colours"],
                                           ["Field list", "Axis = Zone, Legend = Year"], ["Field buttons", "Zone and Year drop-downs on the chart"],
                                           ["Plot area", "16 bars, one colour per year"]], spans=[4, 8], label="The Zone × Year chart")
    practical(m, "Find every part", [
        "Click the Zone × Year PivotChart: the PivotChart Analyze, Design and Format tabs appear.",
        "PivotChart Analyze › Field Buttons › Hide All, then show them again.", "Count the bars: zones × years."])
    m.worked([("Bars in the Zone × Year chart", "(count them: 4 zones × 4 years)", 16, "int", "4 zones × 4 years")], label="Worked example: count the bars")
    m.num("Same steps with Category (3) on the axis and Year (4) in the legend: how many bars?", 12, "3 × 4.", formula="=3*4")
    m.num("Same steps with Segment (3) on the axis and Zone (4) in the legend, Year filter 2025: how many bars?", 12, "3 × 4.")
    m.pick("Which tab holds the Field Buttons switch?", ["PivotChart Analyze", "Design", "Format", "Home"], "PivotChart Analyze", "Show/Hide.")
    m.pick("Which tab changes the chart type?", ["Design", "PivotChart Analyze", "Data", "View"], "Design", "Change Chart Type.")

    # 2.11.6
    m.sec("2.11.6", "PivotChart Fields and the Linked PivotTable")
    m.say("The chart's areas have chart names, but they ARE the pivot's areas: Axis (Categories) = Rows, Legend (Series) = Columns, "
          "Values = Values, Filters = Filters. Deleting the PivotTable turns the chart into a static chart.")
    m.grid(["Chart area", "Pivot area", "Field used"], [["Axis (Categories)", "Rows", "Zone"], ["Legend (Series)", "Columns", "Year"],
                                                        ["Values", "Values", "Sum of Sales"], ["Filters", "Filters", "(none)"]], spans=[4, 4, 4],
           label="Chart area ↔ pivot area")
    practical(m, "Move a field and watch both", [
        "Drag Segment into Legend (Series) in the chart field list: the pivot gains Segment in Columns.",
        "Year → Filters = 2025. Each bar is SUMIFS with zone, segment and year."])
    fsg, vsg = X("SUMIFS", [("Zone", "South-West"), ("Segment", "Consumer"), ("Year", 2025)])
    m.worked([("South-West, Consumer bar, 2025", fsg, vsg, N, "")], label="Worked example: a Segment bar")
    q(m, "Same steps: South-South, Corporate, 2025.", "SUMIFS", [("Zone", "South-South"), ("Segment", "Corporate"), ("Year", 2025)], "Three criteria.")
    q(m, "Same steps: North-Central, Home Office, 2025.", "SUMIFS", [("Zone", "North-Central"), ("Segment", "Home Office"), ("Year", 2025)], "Three criteria.")
    m.pick("Legend (Series) in the chart is which pivot area?", ["Columns", "Rows", "Values", "Filters"], "Columns", "Series = Columns.")
    m.mc("You delete the PivotTable behind a PivotChart. What happens?", ["The chart becomes static with fixed values", "The chart is deleted",
                                                                         "Excel rebuilds the pivot", "Nothing changes"], "A", "No pivot, no link.")

    # 2.11.7
    m.sec("2.11.7", "Bi-Directional Sync Between PivotTable and PivotChart")
    m.say("Filter on the chart and the pivot filters; filter the pivot and the chart redraws. They are ONE object seen twice. A slicer "
          "connected to the pivot drives the chart too.")
    practical(m, "Filter from the chart", [
        "Zone field button on the chart › tick South-West only › OK.", "The pivot now shows South-West only.",
        "Clear the filter on either one to restore both."])
    m.worked([("South-West profit, all years (pivot after the chart filter)",
               X("SUMIFS", [("Zone", "South-West")], col="Profit")[0], int(zp.loc["South-West"].sum()), N, "")], label="Worked example: one zone left")
    q(m, "Same steps with South-East ticked: South-East profit, all years.", "SUMIFS", [("Zone", "South-East")], "Profit.", col="Profit")
    q(m, "Same steps, then Year button = 2022 only: South-East profit.", "SUMIFS", [("Zone", "South-East"), ("Year", 2022)], "Profit.", col="Profit")
    m.tf("A slicer connected to the pivot also filters its PivotChart.", True, "Same object.")
    m.pick("How do you restore both views?", ["Clear the filter on either one", "Delete the chart", "Refresh twice", "Undo the pivot"],
           "Clear the filter on either one", "They are linked.")

    # 2.11.8
    m.sec("2.11.8", "Basic PivotChart Formatting")
    m.say("Format for the reader: a title that STATES THE FINDING, a clean axis and no clutter. Column and bar charts start at 0: an axis "
          "starting above 0 exaggerates differences.")
    m.grid(["Setting", "Value used"], [["Title", "South-West leads FY2025 sales"], ["Axis number format", "₦#,##0,,\"m\""],
                                       ["Axis minimum", "0 (never truncate a column chart)"], ["Field buttons", "Hidden for printing"]],
           spans=[4, 8], label="FY2025 zone chart for a board pack")
    practical(m, "Format for the board pack", [
        "Click the chart title › type the finding.", "Right-click the vertical axis › Format Axis › Minimum 0 › Number › Custom ₦#,##0,,\"m\".",
        "PivotChart Analyze › Field Buttons › Hide All."])
    v = int(zy.loc["South-West", 2025])
    m.worked([("Axis label for South-West 2025", f'=TEXT({v},"#,##0,,")&"m"', f"{v / 1e6:,.0f}m", "gen", "two commas = millions")],
             label="Worked example: the axis format")
    vv = int(zy.loc["North-Central", 2025])
    m.short(f'Same steps: =TEXT({vv},"#,##0,,")&"m". What does it show?', f"{vv / 1e6:,.0f}m", "Millions.")
    vv = int(zy.loc["South-East", 2022])
    m.short(f'Same steps: =TEXT({vv},"#,##0.0,,")&"m".', f"{vv / 1e6:,.1f}m", "Millions, one decimal.")
    m.mc("Two bars are ₦122.9m and ₦147.1m; the axis starts at ₦120m. What is wrong?", ["The gap looks far bigger than it is", "Nothing",
                                                                                         "The bars are the wrong colour", "The title is too long"], "A",
         "Start columns at 0.")
    m.pick("Which title is best for a board pack?", ["South-West leads FY2025 sales", "Chart 1", "Sum of Sales by Zone", "Sales"],
           "South-West leads FY2025 sales", "State the finding.")

    # 2.11.9
    dep = A.Department.value_counts()
    m.sec("2.11.9", "Changing Chart Types")
    m.say("Design › Change Chart Type. Choose by the SHAPE of the data, not by looks: clustered column to compare and trend, BAR for long "
          "labels and ranking, PIE only for a few parts of one whole, LINE for months in sequence.")
    dfd = pd.DataFrame({"Department": list(dep.index)})
    td = m.table(dfd, "tChDept", "Expected pivot: Mercyland admissions by department 2023",
                 calc={"Admissions": ("=COUNTIF(tAdm23[Department],[@Department])", "int", [int(x) for x in dep.values])},
                 label="The pivot behind the bar chart: Count of Episode_ID by Department (tAdm23, live COUNTIF)")
    m.chart("bar", [{"name": "Admissions", "categories": td.ref("Department"), "values": td.ref("Admissions")}],
            "Internal Medicine has the most admissions", legend=False)
    practical(m, "Ranked departments as a bar chart", [
        "Pivot on tAdm23 (Data_Adm23): Department → Rows, Episode_ID → Values (Count). Sort largest to smallest.",
        "PivotChart › Bar. Long department names read easily on a bar chart.",
        "Design › Change Chart Type › Pie: five slices work, twelve would not."])
    m.worked([("Internal Medicine admissions", "=" + td.cell(0, "Admissions"), int(dep.iloc[0]), "int", ""),
              ("Times the next department", "=" + td.cell(0, "Admissions") + "/" + td.cell(1, "Admissions"), dep.iloc[0] / dep.iloc[1], "dec1", "")],
             label="Worked example: read the bar chart")
    m.num(f"Same steps: {dep.index[2]} admissions.", int(dep.iloc[2]), "Third bar.", formula="=" + td.cell(2, "Admissions"), data="tChDept")
    m.num(f"Same steps: {dep.index[1]} as times {dep.index[4]}.", dep.iloc[1] / dep.iloc[4], "Divide.", fmt="dec2",
          formula="=" + td.cell(1, "Admissions") + "/" + td.cell(4, "Admissions"), data="tChDept")
    m.pick("Months in sequence: which chart?", ["Line", "Pie", "Bar", "Doughnut"], "Line", "Trend over time.")
    m.pick("12 stores' share of sales: which chart?", ["Sorted bar", "Pie", "Line", "Area"], "Sorted bar", "Too many slices for a pie.")
    m.pick("Five grades that add to 100%: which chart can work?", ["Pie", "Line", "Scatter", "Area"], "Pie", "Few parts of one whole.")

    # 2.11.10
    z25 = zy[2025].sort_values(ascending=False)
    m.sec("2.11.10", "Filtering and Sorting in PivotCharts")
    m.say("Use the FIELD BUTTONS to filter and sort. Sorting the pivot sorts the chart.")
    practical(m, "Sort and filter from the chart", [
        "Zone field button › More Sort Options › Descending (Z to A) by Sum of Sales.",
        "Year button › tick 2025 only.", "The bars now run from the biggest zone to the smallest."])
    m.worked([("First bar after sorting (2025)", "=MAX(" + t.rng("Y2025") + ")", int(z25.iloc[0]), N, z25.index[0])],
             label="Worked example: the first bar")
    m.num("Same steps: the 3rd bar (LARGE).", int(z25.iloc[2]), z25.index[2] + ".", fmt=N, formula="=LARGE(" + t.rng("Y2025") + ",3)", data="tChZoneYear")
    m.num("Same steps: the last bar.", int(z25.iloc[-1]), z25.index[-1] + ".", fmt=N, formula="=MIN(" + t.rng("Y2025") + ")", data="tChZoneYear")
    m.short("Same steps: which zone is the 2nd bar?", z25.index[1], "Second largest.")
    m.pick("You sort the PivotTable largest to smallest. What happens to the chart?", ["It sorts too", "Nothing", "It is deleted", "It reverses"],
           "It sorts too", "Same object.")

    # 2.11.11
    g = CVF["grades"]
    m.sec("2.11.11", "Practical PivotChart Examples Using the Three Datasets")
    m.say("One PivotChart per dataset, each type chosen for its data: SuperMart column (zones over years), Mercyland bar (ranked "
          "departments), Kingsway pie (five grades of one whole).")
    order = sorted(g, key=lambda x: -g[x])
    tg = m.table(pd.DataFrame({"Grade": order, "Share": [g[x] for x in order]}), "tChGrade", "Kingsway grade shares (from the CSV pivot)",
                 fmts={"Share": "pct"}, label="Kingsway grades: % of students (Module_2.11_Files › Kingsway_Student_Results.csv)")
    m.chart("pie", [{"name": "Share", "categories": tg.ref("Grade"), "values": tg.ref("Share"), "labels": True, "label_fmt": "0.0%"}],
            "Most Kingsway students earn a B")
    practical(m, "Three charts, one per dataset", [
        "SuperMart: Zone × Year pivot on tSM › Clustered Column.",
        "Mercyland: Department pivot on tAdm23 › Bar (2.11.9).",
        "Kingsway: Data › From Text/CSV › Module_2.11_Files › Kingsway_Student_Results.csv › Load To PivotTable. Grade → Rows, Matric_No → "
        "Values (Count) › Show Values As % of Grand Total › PivotChart › Pie."])
    m.worked([("Grade B share", "=" + tg.cell(0, "Share"), g["B"], "pct", ""),
              ("Kingsway students (Count of Matric_No)", "(Grand Total of the pivot)", CVF["n"], "int", "")],
             label="Worked example: read the pie")
    m.num("Same steps: Grade A + Grade B share together.", g["A"] + g["B"], "Add two slices.", fmt="pct",
          formula="=" + tg.cell(0, "Share") + "+" + tg.cell(1, "Share"), data="tChGrade")
    m.num("Same steps: Kingsway students with grade C (Count, not %).", int(round(g["C"] * CVF["n"])), "Count of Matric_No for C.")
    m.num("Same steps on Mercyland: Surgery and Paediatrics admissions together.", int(dep["Surgery"] + dep["Paediatrics"]), "Two bars added.",
          formula='=COUNTIF(tAdm23[Department],"Surgery")+COUNTIF(tAdm23[Department],"Paediatrics")', data="tAdm23")
    m.num("Same steps on SuperMart: South-West sales growth 2022 → 2025 in naira.", int(zy.loc["South-West", 2025] - zy.loc["South-West", 2022]),
          "2025 − 2022.", fmt=N, formula="=" + t.cell(0, "Y2025") + "-" + t.cell(0, "Y2022"), data="tChZoneYear")
    m.open("Pick one of the three charts and write the finding a manager should act on, in one sentence.",
           "South-West grew from ₦147.9m to ₦250.1m (2022-2025): protect its stock and staffing first.")
