"""Week 3 tutor sections, module 3.6 in two parts (edition 3.5): Power Pivot and Data Model PivotTables, then KPIs and time.

No DAX. Each topic shows the slide (definition, steps, M code where Power Query writes it, the slide's table) and then a live
"worked" check: the same number the PivotTable shows, worked out with SUMIFS / COUNTIFS on tLines (the imported view, where
category, zone, year and month are already columns) or on tTransactions. Two small helper tables built from formulas act as
"a PivotTable in formulas": tCatNet (one row per category, 3.6A) and tYearNet (one row per year, 3.6B).
Net revenue = total_price on lines whose order_status is Delivered or Completed (the sale_type flag of 3.6.7).
"""
from __future__ import annotations

import pandas as pd
from xlsxwriter.utility import xl_rowcol_to_cell as A

from tutor import module_sheet as ModuleSheet
from t3common import N, dk, f, net, netn
from xlhelp import LAST_COL

CATS = ["Electronics", "Home", "Fashion", "Automotive", "Food", "Health", "Beauty"]
ZONES = ["South-West", "South-South", "North-Central", "South-East", "North-West", "North-East"]
MODEL = ("Data Model (your copy)", "Power Pivot › Manage", "tTransactions, tProducts, tCustomers and tDimDate, related as in 3.5.")
TWIN = ("tLines / tTransactions", "Sheets Data_Lines, Data_Transactions (A1)", "Source of every live check on this sheet: the PivotTable's "
                                                                              "numbers worked out with SUMIFS / COUNTIFS.")


def netd(d0, d1, t="tLines"):
    """Net revenue between two dates (inclusive), as SUMIFS on order_date."""
    a, b_ = pd.Timestamp(d0), pd.Timestamp(d1)
    rng = (f',{t}[order_date],">="&DATE({a.year},{a.month},{a.day}),{t}[order_date],"<="&DATE({b_.year},{b_.month},{b_.day})')
    return f'SUMIFS({t}[total_price],{t}[order_status],"Delivered"{rng})+SUMIFS({t}[total_price],{t}[order_status],"Completed"{rng})'


def build(b, D):
    m36a(b, D)
    m36b(b, D)


# =====================================================================================================
def m36a(b, D):
    TX, L, NT, C, P = D.TX, D.L, D.NT, D.C, D.P
    m = ModuleSheet(b, "3.6A Data Model Pivots")
    m.dataset([MODEL, TWIN, ("tCatNet", "On this sheet (3.6.8)", "One row per category with formula columns: a PivotTable in formulas.")])
    NETV, NETN, GROSS = f(NT.total_price.sum()), len(NT), f(TX.total_price.sum())
    allc = L.groupby("category").total_price.sum()
    cat = NT.groupby("category").total_price.agg(["size", "sum"])

    dk(m, "3.6.1",
       [("Fact rows (tTransactions)", "=ROWS(tTransactions)", len(TX), "int", ""),
        ("Dimension rows (customers + products)", "=ROWS(tCustomers)+ROWS(tProducts)", len(C) + len(P), "int", ""),
        ("Calendar rows (tDimDate)", "=ROWS(tDimDate)", len(D.DD), "int", ""),
        ("Rows one sheet can hold", "=ROWS(A:A)", 1048576, "int", "The Data Model has no such limit.")],
       [("n", "How many rows will the Data Model hold for tTransactions, tCustomers, tProducts and tDimDate together?",
         "=ROWS(tTransactions)+ROWS(tCustomers)+ROWS(tProducts)+ROWS(tDimDate)", len(TX) + len(C) + len(P) + len(D.DD), "int",
         "Rows in the model")],
       note="Save a copy of this workbook as Week3_Model.xlsx and build the model there; this sheet only checks the numbers.")
    dk(m, "3.6.2",
       ex=[("t", "Which dialog turns the Power Pivot tab on? (File › Options › Add-ins › Manage: …)", "COM Add-ins", None,
            ("com add-ins", "com")),
           ("mc", "Which task needs the Power Pivot tab?", ["Drawing relationships in Diagram View", "Loading a table with Power Query",
                                                           "Inserting a PivotTable from the Data Model", "Refreshing a query"], "A")],
       do=[("Enable the Power Pivot add-in (File › Options › Add-ins › COM Add-ins › Go).", "A Power Pivot tab with Manage on the ribbon.")])
    dk(m, "3.6.3",
       [("tTransactions rows to load", "=ROWS(tTransactions)", len(TX), "int", "Power Query › Close & Load To › Add to the Data Model."),
        ("tDimDate rows to load", "=ROWS(tDimDate)", len(D.DD), "int", "")],
       [("n", "After loading tCustomers to the model, how many rows does Power Pivot show for it?", "=ROWS(tCustomers)", len(C), "int",
         "tCustomers rows"),
        ("mc", "Which route keeps the cleaning steps and re-runs them on refresh?", ["Power Query › Data Model",
                                                                                  "Power Pivot › Add to Data Model",
                                                                                  "PivotTable › Add to Data Model", "Copy and paste"], "A")],
       do=[("Load tTransactions, tProducts, tCustomers and tDimDate with Close & Load To › Only Create Connection + Add to the Data "
            "Model.", "Power Pivot › Manage shows four tabs."),
           ("Diagram View: drag product_id, customer_id and order_date › Date to relate them.", "Three 1-to-many lines into tTransactions.")])
    dk(m, "3.6.4",
       [(f"{c}: Sum of total_price", f'=SUMIFS(tLines[total_price],tLines[category],"{c}")', f(allc[c]), N, "")
        for c in CATS[:3]] + [("Grand Total", "=SUM(tTransactions[total_price])", GROSS, N, "All 11,000 lines.")],
       [("n", "What does the PivotTable show for Automotive (all lines)?", '=SUMIFS(tLines[total_price],tLines[category],"Automotive")',
         f(allc["Automotive"]), N, "Automotive total"),
        ("n", "And for Beauty?", '=SUMIFS(tLines[total_price],tLines[category],"Beauty")', f(allc["Beauty"]), N, "Beauty total")])
    ez = L[L.category == "Electronics"].groupby("customer_zone").total_price.sum()
    dk(m, "3.6.5",
       [(f"Electronics, {z}", f'=SUMIFS(tLines[total_price],tLines[category],"Electronics",tLines[customer_zone],"{z}")', f(ez[z]), N,
         "Category from tProducts, zone from tCustomers.") for z in ZONES[:2]] +
       [("Electronics, all zones", '=SUMIFS(tLines[total_price],tLines[category],"Electronics")', f(allc["Electronics"]), N, "")],
       [("n", "Filter category = Electronics: what does North-East show?",
         '=SUMIFS(tLines[total_price],tLines[category],"Electronics",tLines[customer_zone],"North-East")', f(ez["North-East"]), N,
         "Electronics, North-East"),
        ("n", "Filter category = Home: what does South-West show?",
         '=SUMIFS(tLines[total_price],tLines[category],"Home",tLines[customer_zone],"South-West")',
         f(L[(L.category == "Home") & (L.customer_zone == "South-West")].total_price.sum()), N, "Home, South-West")])
    t0 = TX.iloc[0]
    dk(m, "3.6.6",
       [(f"{t0.transaction_id}: quantity × unit_price", f"=INDEX(tTransactions[quantity],1)*INDEX(tTransactions[unit_price],1)",
         f(t0.quantity * t0.unit_price), N, "The new column on row 1."),
        ("… its total_price (given)", "=INDEX(tTransactions[total_price],1)", f(t0.total_price), N, "Equal: the column is right."),
        ("Rows where line_value ≠ total_price", "=SUMPRODUCT(--(tTransactions[quantity]*tTransactions[unit_price]<>tTransactions[total_price]))",
         int((TX.quantity * TX.unit_price != TX.total_price).sum()), "int", "Checked on all 11,000 rows.")],
       [("n", "What would line_value be on row 2 of tTransactions?", "=INDEX(tTransactions[quantity],2)*INDEX(tTransactions[unit_price],2)",
         f(TX.quantity.iloc[1] * TX.unit_price.iloc[1]), N, "line_value, row 2"),
        ("t", "In the Custom Column dialog, how do you write the quantity column? (with brackets)", "[quantity]")])
    dk(m, "3.6.7",
       [("Net lines (Delivered or Completed)", "=" + netn(t="tTransactions"), NETN, "int", ""),
        ("Not net lines", "=ROWS(tTransactions)-(" + netn(t="tTransactions") + ")", len(TX) - NETN, "int", "Cancelled and Returned."),
        ("Net: Sum of total_price", "=" + net(t="tTransactions"), NETV, N, "")],
       [("n", "What is the Sum of total_price for the Not net lines?", "=SUM(tTransactions[total_price])-(" + net(t="tTransactions") + ")",
         f(TX.total_price.sum() - NT.total_price.sum()), N, "Not net total")])

    @m.later
    def _flag_table():
        F = m.L.b.F
        hdr = F["hdr"]
        m.ws.merge_range(m.r, 1, m.r, 3, "order_status", hdr)
        m.ws.merge_range(m.r, 4, m.r, 5, "sale_type (type it)", hdr)
        m.ws.merge_range(m.r, 6, m.r, LAST_COL, "Check (live)", hdr)
        m.r += 1
        for st, ans in [("Delivered", "Net"), ("Cancelled", "Not net"), ("Completed", "Net"), ("Returned", "Not net")]:
            c = A(m.r, 4)
            m.ws.merge_range(m.r, 1, m.r, 3, st, F["lab"])
            m.ws.merge_range(m.r, 4, m.r, 5, "", m.X["in"])
            m.ws.merge_range(m.r, 6, m.r, LAST_COL, "", m.X["chk"])
            m.ws.write_formula(m.r, 6, f'=IF({c}="","",IF(TRIM(LOWER({c}))="{ans.lower()}","✓ right","✗ use the rule of 3.6.7"))',
                               m.X["chk"], "")
            m.r += 1
        m.r += 1

    def cat_table(mm):
        df = pd.DataFrame({"category": CATS})
        nl = [int(cat.loc[c, "size"]) for c in CATS]
        nv = [f(cat.loc[c, "sum"]) for c in CATS]
        calc = {"Net_Lines": ('COUNTIFS(tLines[category],[@category],tLines[order_status],"Delivered")+'
                              'COUNTIFS(tLines[category],[@category],tLines[order_status],"Completed")', "int", nl),
                "Net_Revenue": ('SUMIFS(tLines[total_price],tLines[category],[@category],tLines[order_status],"Delivered")+'
                                'SUMIFS(tLines[total_price],tLines[category],[@category],tLines[order_status],"Completed")', N, nv),
                "Average": ("[@Net_Revenue]/[@Net_Lines]", N, [v / n for v, n in zip(nv, nl)]),
                "Share": ("[@Net_Revenue]/SUM([Net_Revenue])", "pct", [v / NETV for v in nv])}
        mm.h("tCatNet: the PivotTable 'Rows: category, Filter: sale_type = Net' worked out with formulas")
        mm.s.table(df, "tCatNet", calc=calc)
        mm.s.r += 1

    dk(m, "3.6.8",
       [("Electronics: net revenue", '=XLOOKUP("Electronics",tCatNet[category],tCatNet[Net_Revenue])', f(cat.loc["Electronics", "sum"]), N,
         "Row of tCatNet."),
        ("Grand Total (net)", "=SUM(tCatNet[Net_Revenue])", NETV, N, "Down from ₦1,394,713,700 with no filter.")],
       [("n", "With sale_type = Net, what does Beauty show?", '=XLOOKUP("Beauty",tCatNet[category],tCatNet[Net_Revenue])',
         f(cat.loc["Beauty", "sum"]), N, "Beauty net revenue"),
        ("n", "How many net lines are behind Fashion's cell?", '=XLOOKUP("Fashion",tCatNet[category],tCatNet[Net_Lines])',
         int(cat.loc["Fashion", "size"]), "int", "Fashion net lines")], extra=cat_table)
    mx = 'MAX(MAXIFS(tLines[total_price],tLines[order_status],"Delivered"),MAXIFS(tLines[total_price],tLines[order_status],"Completed"))'
    mn = 'MIN(MINIFS(tLines[total_price],tLines[order_status],"Delivered"),MINIFS(tLines[total_price],tLines[order_status],"Completed"))'
    dk(m, "3.6.9",
       [("Sum", "=" + net(), NETV, N, ""), ("Count", "=" + netn(), NETN, "int", "Lines, not orders."),
        ("Average", f"=({net()})/({netn()})", NETV / NETN, N, "Sum ÷ Count."),
        ("Max", "=" + mx, f(NT.total_price.max()), N, ""), ("Min", "=" + mn, f(NT.total_price.min()), N, "")],
       [("n", "Summarise by Average for Electronics (net lines). What is it?", '=XLOOKUP("Electronics",tCatNet[category],tCatNet[Average])',
         f(cat.loc["Electronics", "sum"] / cat.loc["Electronics", "size"]), N, "Electronics average"),
        ("n", "Summarise by Count for Home (net lines). What is it?", '=XLOOKUP("Home",tCatNet[category],tCatNet[Net_Lines])',
         int(cat.loc["Home", "size"]), "int", "Home net lines")])
    dch = L[L.category == "Home"].customer_id.nunique()
    dk(m, "3.6.10",
       [("Count of customer_id", "=COUNTA(tTransactions[customer_id])", len(TX), "int", "Order lines."),
        ("Distinct Count of customer_id", "=COUNTA(UNIQUE(tTransactions[customer_id]))", int(TX.customer_id.nunique()), "int", "Buyers."),
        ("Home: distinct buyers", '=COUNTA(UNIQUE(FILTER(tLines[customer_id],tLines[category]="Home")))', int(dch), "int",
         "A buyer of Home and Fashion counts once in each row, once in the total.")],
       [("n", "How many different customers bought Electronics (all lines)?",
         '=COUNTA(UNIQUE(FILTER(tLines[customer_id],tLines[category]="Electronics")))',
         int(L[L.category == "Electronics"].customer_id.nunique()), "int", "Electronics buyers"),
        ("mc", "Distinct Count is missing from Value Field Settings. Why?", ["The PivotTable is not on the Data Model",
                                                                            "The field is text", "There are blanks", "Excel is 32-bit"], "A")])
    dk(m, "3.6.11",
       [(f"{c}: share", f'=XLOOKUP("{c}",tCatNet[category],tCatNet[Share])', f(cat.loc[c, "sum"] / NETV), "pct", "") for c in CATS[:2]] +
       [("All shares together", "=SUM(tCatNet[Share])", 1.0, "pct", "Must be 100%.")],
       [("n", "What is Fashion's share of net revenue?", '=XLOOKUP("Fashion",tCatNet[category],tCatNet[Share])',
         f(cat.loc["Fashion", "sum"] / NETV), "pct", "Fashion share"),
        ("n", "What is Health's share?", '=XLOOKUP("Health",tCatNet[category],tCatNet[Share])', f(cat.loc["Health", "sum"] / NETV),
         "pct", "Health share")])
    dk(m, "3.6.12",
       [("Net revenue (Sum)", "=SUM(tCatNet[Net_Revenue])", NETV, N, ""), ("Net lines (Count)", "=SUM(tCatNet[Net_Lines])", NETN, "int", ""),
        ("AOV = revenue ÷ lines", "=SUM(tCatNet[Net_Revenue])/SUM(tCatNet[Net_Lines])", NETV / NETN, N, "Right."),
        ("Average of the 7 averages", "=AVERAGE(tCatNet[Average])", f(NT.groupby("category").total_price.mean().mean()), N, "Wrong.")],
       [("n", "Work out Electronics' AOV by dividing its two totals.",
         '=XLOOKUP("Electronics",tCatNet[category],tCatNet[Net_Revenue])/XLOOKUP("Electronics",tCatNet[category],tCatNet[Net_Lines])',
         f(cat.loc["Electronics", "sum"] / cat.loc["Electronics", "size"]), N, "Electronics AOV")])
    bands = [("Large", 200000, None), ("Medium", 50000, 200000), ("Small", None, 50000)]
    bd = {}
    for nm, lo, hi in bands:
        s = NT
        if lo is not None:
            s = s[s.total_price >= lo]
        if hi is not None:
            s = s[s.total_price < hi]
        bd[nm] = (len(s), f(s.total_price.sum()))
    dk(m, "3.6.13",
       [("Large (≥ ₦200,000): lines", "=" + netn(total_price=">=200000"), bd["Large"][0], "int", ""),
        ("Medium (₦50,000 to below ₦200,000): lines", "=" + netn(total_price=">=50000") + "-(" + netn(total_price=">=200000") + ")",
         bd["Medium"][0], "int", ""),
        ("Small (below ₦50,000): lines", "=" + netn(total_price="<50000"), bd["Small"][0], "int", "")],
       [("n", "What is the Sum of total_price of the Large band?", "=" + net(total_price=">=200000"), bd["Large"][1], N, "Large band total"),
        ("t", "Which test must come first in the Conditional Column? (Large / Small)", "Large")])

    @m.later
    def _band_table():
        F = m.L.b.F
        hdr = F["hdr"]
        m.ws.merge_range(m.r, 1, m.r, 3, "total_price", hdr)
        m.ws.merge_range(m.r, 4, m.r, 5, "size_band (type it)", hdr)
        m.ws.merge_range(m.r, 6, m.r, LAST_COL, "Check (live)", hdr)
        m.r += 1
        for v in (650000, 120000, 9500, 200000, 49999, 50000):
            ans = "Large" if v >= 200000 else "Medium" if v >= 50000 else "Small"
            c = A(m.r, 4)
            m.ws.merge_range(m.r, 1, m.r, 3, f"₦{v:,}", F["lab"])
            m.ws.merge_range(m.r, 4, m.r, 5, "", m.X["in"])
            m.ws.merge_range(m.r, 6, m.r, LAST_COL, "", m.X["chk"])
            m.ws.write_formula(m.r, 6, f'=IF({c}="","",IF(TRIM(LOWER({c}))="{ans.lower()}","✓ right","✗ test the largest threshold first"))',
                               m.X["chk"], "")
            m.r += 1
        m.r += 1

    top4 = cat.sort_values("sum", ascending=False)
    dk(m, "3.6.14",
       [(f"Group By row: {c}, net_revenue", f'=XLOOKUP("{c}",tCatNet[category],tCatNet[Net_Revenue])', f(top4.loc[c, "sum"]), N, "")
        for c in top4.index[:2]] + [("Rows in the grouped table", "=ROWS(tCatNet)", 7, "int", "One per category.")],
       [("n", "What is Automotive's lines value in the Group By result?", '=XLOOKUP("Automotive",tCatNet[category],tCatNet[Net_Lines])',
         int(cat.loc["Automotive", "size"]), "int", "Automotive lines"),
        ("mc", "Readers must re-slice the summary with a slicer. Use …", ["A PivotTable", "Group By", "Copy and paste", "Remove Rows"], "A")])
    m.finish()


# =====================================================================================================
def m36b(b, D):
    TX, NT, DS, DSS, A_, CEN, CV = D.TX, D.NT, D.DS, D.DSS, D.A, D.CEN, D.CV
    m = ModuleSheet(b, "3.6B KPIs & Time")
    m.dataset([MODEL, TWIN, ("tYearNet", "On this sheet (3.6.15)", "One row per year with formula columns: net revenue, lines, growth."),
               ("tDash / tDashStores", "Sheets Data_Dash, Data_DashStores (A1)", "SuperMart Stores FY2025: the retail KPIs."),
               ("tAdm23 / tCensus", "Sheets Data_Adm23, Data_Census (A1)", "Mercyland 2023 admissions and the daily bed census."),
               ("tCV", "Sheet Data_CV (A1)", "Kingsway University 2024/25 students.")])
    NETV = f(NT.total_price.sum())
    yr = NT.groupby("order_year").total_price.agg(["size", "sum"])
    YEARS = list(yr.index)

    def year_table(mm):
        df = pd.DataFrame({"Year": YEARS})
        nv = [f(yr.loc[y, "sum"]) for y in YEARS]
        calc = {"Net_Revenue": ('SUMIFS(tLines[total_price],tLines[order_year],[@Year],tLines[order_status],"Delivered")+'
                                'SUMIFS(tLines[total_price],tLines[order_year],[@Year],tLines[order_status],"Completed")', N, nv),
                "Lines": ('COUNTIFS(tLines[order_year],[@Year],tLines[order_status],"Delivered")+'
                          'COUNTIFS(tLines[order_year],[@Year],tLines[order_status],"Completed")', "int", [int(yr.loc[y, "size"]) for y in YEARS]),
                "Growth": ('IFERROR([@Net_Revenue]/XLOOKUP([@Year]-1,[Year],[Net_Revenue])-1,"")', "pct",
                           [""] + [nv[i] / nv[i - 1] - 1 for i in range(1, len(nv))])}
        mm.h("tYearNet: the PivotTable 'Rows: Year, Filter: sale_type = Net' worked out with formulas")
        mm.s.table(df, "tYearNet", fmts={"Year": "gen"}, calc=calc)
        mm.s.r += 1

    dk(m, "3.6.15",
       [(f"{y}: net revenue", f'=XLOOKUP({y},tYearNet[Year],tYearNet[Net_Revenue])', f(yr.loc[y, "sum"]), N, "") for y in (2024, 2025)] +
       [("All years", "=SUM(tYearNet[Net_Revenue])", NETV, N, "Equals the net total.")],
       [("n", "What does 2023 show for net revenue?", "=XLOOKUP(2023,tYearNet[Year],tYearNet[Net_Revenue])", f(yr.loc[2023, "sum"]), N,
         "2023 net revenue"),
        ("n", "How many net lines in 2022?", "=XLOOKUP(2022,tYearNet[Year],tYearNet[Lines])", int(yr.loc[2022, "size"]), "int",
         "2022 net lines")], extra=year_table)
    n25 = NT[NT.order_year == 2025]
    ytd = n25.groupby("order_month").total_price.sum().cumsum()
    dk(m, "3.6.16",
       [("YTD to March 2025", "=" + netd("2025-01-01", "2025-03-31"), f(ytd["2025-03"]), N, "Jan + Feb + Mar."),
        ("YTD to June 2025", "=" + netd("2025-01-01", "2025-06-30"), f(ytd["2025-06"]), N, ""),
        ("YTD to December 2025", "=" + netd("2025-01-01", "2025-12-31"), f(ytd["2025-12"]), N, "Equals the 2025 total.")],
       [("n", "What is the year-to-date figure at the end of September 2025?", "=" + netd("2025-01-01", "2025-09-30"), f(ytd["2025-09"]), N,
         "YTD Sep 2025"),
        ("t", "In Running Total In, which Base field restarts the total each year: Month or Year?", "Month")])
    dk(m, "3.6.17",
       [("2025 net revenue", "=XLOOKUP(2025,tYearNet[Year],tYearNet[Net_Revenue])", f(yr.loc[2025, "sum"]), N, ""),
        ("2024 net revenue", "=XLOOKUP(2024,tYearNet[Year],tYearNet[Net_Revenue])", f(yr.loc[2024, "sum"]), N, ""),
        ("% Difference From (previous)", "=XLOOKUP(2025,tYearNet[Year],tYearNet[Net_Revenue])/XLOOKUP(2024,tYearNet[Year],tYearNet[Net_Revenue])-1",
         f(yr.loc[2025, "sum"] / yr.loc[2024, "sum"] - 1), "pct", "(this year ÷ last year) − 1.")],
       [("n", "What is 2024's growth on 2023?", "=XLOOKUP(2024,tYearNet[Year],tYearNet[Growth])", f(yr.loc[2024, "sum"] / yr.loc[2023, "sum"] - 1),
         "pct", "2024 growth"),
        ("n", "What is the Difference From (in naira) for 2023?",
         "=XLOOKUP(2023,tYearNet[Year],tYearNet[Net_Revenue])-XLOOKUP(2022,tYearNet[Year],tYearNet[Net_Revenue])",
         f(yr.loc[2023, "sum"] - yr.loc[2022, "sum"]), N, "2023 difference")])
    zs = NT.groupby("customer_zone").total_price.sum()
    dk(m, "3.6.18",
       [(f"{z}: share", f"=({net(customer_zone=z)})/({net()})", f(zs[z] / zs.sum()), "pct", "") for z in ZONES[:2]],
       [("n", "What is North-East's share of net revenue?", f"=({net(customer_zone='North-East')})/({net()})", f(zs["North-East"] / zs.sum()),
         "pct", "North-East share"),
        ("mc", "Years are on Columns. Which setting makes each year add up to 100%?", ["% of Column Total", "% of Grand Total",
                                                                                     "% of Row Total", "Running Total In"], "A")])
    dk(m, "3.6.19",
       ex=[("t", "Which dialog sets a value field's custom name and number format?", "Value Field Settings"),
           ("mc", "You format the cells of a PivotTable by hand and refresh it. What happens?", ["The format can be lost",
                                                                                               "It stays for ever", "The data changes",
                                                                                               "The PivotTable is deleted"], "A")],
       do=[("Rename 'Sum of total_price' to Net revenue with Number Format ₦#,##0.", "The header reads Net revenue; values show ₦."),
           ("Set the growth field to 0.0%.", "Growth shows 23.8% for 2025.")])
    sales, profit, orders = f(DS.Sales.sum()), f(DS.Profit.sum()), int(DS.Order_ID.nunique())
    dk(m, "3.6.20",
       [("Sales", "=SUM(tDash[Sales])", sales, N, "Sum of Sales."),
        ("Margin %", "=SUM(tDash[Profit])/SUM(tDash[Sales])", profit / sales, "pct", "Profit ÷ Sales."),
        ("Orders (distinct)", "=COUNTA(UNIQUE(tDash[Order_ID]))", orders, "int", "Distinct Count of Order_ID."),
        ("Basket value", "=SUM(tDash[Sales])/COUNTA(UNIQUE(tDash[Order_ID]))", sales / orders, N, "Sales ÷ orders."),
        ("Target attainment", "=SUM(tDash[Sales])/SUM(tDashStores[Target])", sales / f(DSS.Target.sum()), "pct", "")],
       [("n", "Units per basket: Sum of Quantity ÷ orders. What is it?", "=SUM(tDash[Quantity])/COUNTA(UNIQUE(tDash[Order_ID]))",
         f(DS.Quantity.sum() / orders), "dec1", "Units per basket"),
        ("n", "What is the total profit?", "=SUM(tDash[Profit])", profit, N, "Profit")])
    dk(m, "3.6.21",
       [("Admissions 2023", "=ROWS(tAdm23)", len(A_), "int", "Count of rows."),
        ("Average LOS (days)", "=AVERAGE(tAdm23[LOS_Days])", f(A_.LOS_Days.mean()), "dec1", ""),
        ("Median LOS (days)", "=MEDIAN(tAdm23[LOS_Days])", f(A_.LOS_Days.median()), "dec1", "Lower: a few long stays pull the average up."),
        ("30-day readmission rate", '=COUNTIF(tAdm23[Readmitted_30d],"Yes")/ROWS(tAdm23)', f((A_.Readmitted_30d == "Yes").mean()), "pct", ""),
        ("Average occupancy (census)", "=AVERAGE(tCensus[Occupancy_Pct])", f(CEN.Occupancy_Pct.mean()), "pct", "From the daily census.")],
       [("n", "What is the cost per admission (average bill) in 2023?", "=AVERAGE(tAdm23[Bill_Amount_NGN])", f(A_.Bill_Amount_NGN.mean()), N,
         "Cost per admission"),
        ("n", "How many 2023 admissions were readmitted within 30 days?", '=COUNTIF(tAdm23[Readmitted_30d],"Yes")',
         int((A_.Readmitted_30d == "Yes").sum()), "int", "Readmissions")],
       note="The slide shows May 2019 to May 2024; this sheet uses the 2023 admissions, so the numbers differ a little.")
    risk = int(((CV.Final_Score < 62) | (CV.Lecture_Attendance_Pct < 65)).sum())
    dk(m, "3.6.22",
       [("Enrolment", "=ROWS(tCV)", len(CV), "int", ""),
        ("Average exam score", "=AVERAGE(tCV[Final_Score])", f(CV.Final_Score.mean()), "dec1", ""),
        ("Grade A rate (70+)", '=COUNTIF(tCV[Final_Score],">=70")/ROWS(tCV)', f((CV.Final_Score >= 70).mean()), "pct", ""),
        ("At-risk students", '=COUNTIF(tCV[At_Risk],"Yes")', int((CV.At_Risk == "Yes").sum()), "int",
         "Score below 62 or attendance below 65%.")],
       [("n", "What is the average lecture attendance (%)?", "=AVERAGE(tCV[Lecture_Attendance_Pct])", f(CV.Lecture_Attendance_Pct.mean()),
         "dec1", "Average attendance"),
        ("n", "What share of students is at risk?", '=COUNTIF(tCV[At_Risk],"Yes")/ROWS(tCV)', risk / len(CV), "pct", "At-risk share")])
    dk(m, "3.6.23",
       [("PivotTable Grand Total (net)", "=SUM(tYearNet[Net_Revenue])", NETV, N, "What the pivot shows."),
        ("SUMIFS on the source", "=" + net(t="tTransactions"), NETV, N, "Independent check."),
        ("Difference", "=SUM(tYearNet[Net_Revenue])-(" + net(t="tTransactions") + ")", 0, N, "Must be 0.")],
       [("t", "Every year shows ₦1,256,619,400. What is missing? (relationship / filter)", "relationship", None, ("a relationship",)),
        ("n", "Check 2020: what should the 2020 row show once the date table is related?", "=XLOOKUP(2020,tYearNet[Year],tYearNet[Net_Revenue])",
         f(yr.loc[2020, "sum"]), N, "2020 net revenue")])
    dk(m, "3.6.24",
       [("Total", "=SUM(tTransactions[total_price])", f(TX.total_price.sum()), N, "Values › Sum."),
        ("Net total", "=" + net(t="tTransactions"), NETV, N, "sale_type flag in Filters."),
        ("Growth 2025", "=XLOOKUP(2025,tYearNet[Year],tYearNet[Growth])", f(yr.loc[2025, "sum"] / yr.loc[2024, "sum"] - 1), "pct",
         "% Difference From (previous)."),
        ("Unique buyers", "=COUNTA(UNIQUE(tTransactions[customer_id]))", int(TX.customer_id.nunique()), "int", "Distinct Count.")],
       [("mc", "You need each category's share of the total. Which setting?", ["Show Values As › % of Grand Total", "Running Total In",
                                                                             "Distinct Count", "Group By"], "A"),
        ("mc", "You need a Small / Medium / Large column. Where do you make it?", ["Power Query › Conditional Column",
                                                                                 "Value Field Settings", "A slicer", "Show Values As"], "A")])
    m.finish()
