"""Edition 4 · Week 3 · Modules 3.5 The Excel Data Model and Star Schema and 3.6A Power Pivot and Data Model PivotTables.

Students build the model and the PivotTables in Excel (Power Query, Data › Relationships, Insert › PivotTable › From Data Model);
every number the PivotTable shows is checked on the data sheets with SUMIFS / COUNTIFS / INDEX-MATCH. tLines (the v_order_lines
view) already carries category, membership_tier and customer_zone, so it stands in for 'the related tables' in the checks.
"""
from __future__ import annotations

import pandas as pd

from v4w3k import CU, DD, L, N, NETX, P, SE, TX, X, practical, q, slide

NETL = L[L.order_status.isin(["Delivered", "Completed"])]


def _net(cat=None, col="total_price"):
    d = NETL if cat is None else NETL[NETL.category == cat]
    return d[col]


def m35(m, k):
    # 3.5.1
    slide(m, "3.5.1")
    practical(m, "A PivotTable that uses two tables", [
        "Insert › PivotTable › From Data Model (tTransactions and tProducts are in the model, related on product_id).",
        "tProducts › category → Rows; tTransactions › total_price → Values; transaction_id → Values (Count).",
        "Check one row against the order-lines view (tLines carries category already)."])
    f, v = X("SUMIFS", "tLines", [("category", "Electronics")], "total_price")
    m.worked([("Electronics: gross value", f, v, N, "one PivotTable row, checked")], label="Worked example: one row checked")
    q(m, "Same steps: Home, gross value.", "SUMIFS", "tLines", [("category", "Home")], "SUMIFS on category.", col="total_price", fmt=N)
    q(m, "Same steps: Fashion, lines.", "COUNTIFS", "tLines", [("category", "Fashion")], "COUNTIFS on category.")
    q(m, "Same steps: Beauty, gross value.", "SUMIFS", "tLines", [("category", "Beauty")], "SUMIFS.", col="total_price", fmt=N)
    q(m, "Same steps: Health, total quantity.", "SUMIFS", "tLines", [("category", "Health")], "SUMIFS on quantity.", col="quantity")
    m.tf("The Data Model lets one PivotTable use fields from several related tables.", True, "That is its job.")
    m.pick("What does the Data Model replace?", ["Copying lookup columns into the fact table", "PivotTables", "Power Query", "Charts"],
           "Copying lookup columns into the fact table", "Relate, don't copy.")

    # 3.5.2
    slide(m, "3.5.2")
    m.worked([("Rows for PROD00001 in tProducts (the 'one' side)", '=COUNTIF(tProducts[product_id],"PROD00001")', 1, "int", "unique: OK"),
              ("Rows for PROD00001 in tTransactions (the 'many' side)", '=COUNTIF(tTransactions[product_id],"PROD00001")',
               int((TX.product_id == "PROD00001").sum()), "int", "repeats: fine")], label="Worked example: test the key on both sides")
    for pid in ["PROD00002", "PROD00003"]:
        m.num(f"Same steps: lines for {pid} on the many side.", int((TX.product_id == pid).sum()), "COUNTIF on tTransactions.",
              formula=f'=COUNTIF(tTransactions[product_id],"{pid}")', data="tTransactions")
    m.num("Same steps: rows for CUST02297 on the 'one' side (tCustomers).", 1, "Unique key.", formula='=COUNTIF(tCustomers[customer_id],"CUST02297")',
          data="tCustomers")
    m.pick("Cardinality of transactions[customer_id] → customers?", ["Many-to-one", "One-to-one", "Many-to-many"], "Many-to-one", "Many lines per customer.")
    m.pick("Cardinality of transactions[delivery_id] → deliveries?", ["One-to-one", "Many-to-one", "Many-to-many"], "One-to-one", "One shipment per line.")
    m.mc("Excel refuses a relationship. The most likely cause?", ["The key repeats on the 'one' side", "The table is too long",
                                                                  "A column is hidden", "The file is xlsx"], "A", "Fix the duplicates first.")

    # 3.5.3
    slide(m, "3.5.3")
    m.worked([("Units sold (fact numeric column, from the order-lines view)", "=SUM(tLines[quantity])", int(L.quantity.sum()), "int", "PivotTable Values")],
             label="Worked example: the numbers a fact table adds up")
    m.num("Same steps: total commission_amount in tLines (2 decimals).", round(float(L.commission_amount.sum()), 2), "SUM.", fmt="dec2", formula="=SUM(tLines[commission_amount])",
          data="tLines")
    q(m, "Same steps: units on Returned lines.", "SUMIFS", "tTransactions", [("order_status", "Returned")], "SUMIFS on status.", col="quantity")
    q(m, "Same steps: units sold in 2025 order lines.", "SUMIFS", "tTransactions", [("order_date", ">=", pd.Timestamp(2025, 1, 1))], "SUMIFS on date.",
      col="quantity")
    m.pick("What is the grain of tTransactions?", ["One order line", "One customer", "One month", "One product"], "One order line", "One row = one line.")
    m.tf("Mixing order lines and monthly totals in one fact table is fine.", False, "One grain per fact table.")

    # 3.5.4
    slide(m, "3.5.4")
    f, v = X("COUNTIFS", "tCustomers", [("membership_tier", "Gold")])
    m.worked([("Gold customers (dimension column used to slice)", f, v, "int", "")], label="Worked example: a dimension column")
    q(m, "Same steps: Platinum customers.", "COUNTIFS", "tCustomers", [("membership_tier", "Platinum")], "COUNTIFS.")
    q(m, "Same steps: products in category Electronics.", "COUNTIFS", "tProducts", [("category", "Electronics")], "COUNTIFS.")
    q(m, "Same steps: sellers in store_zone South-West.", "COUNTIFS", "tSellers", [("store_zone", "South-West")], "COUNTIFS.")
    q(m, "Same steps: Bronze customers in Lagos.", "COUNTIFS", "tCustomers", [("membership_tier", "Bronze"), ("state", "Lagos")], "Two conditions.")
    m.pick("Which is the unique key of the sellers dimension?", ["seller_id", "store_zone", "rating", "store_name"], "seller_id", "One row each.")
    m.tf("Dimensions are usually long and narrow.", False, "Short and wide.")

    # 3.5.5
    slide(m, "3.5.5")
    m.worked([("Days in DimDate", "=ROWS(tDimDate)", len(DD), "int", "no gaps"),
              ("Days with no order (given 1,996 order days)", "=ROWS(tDimDate)-1996", len(DD) - 1996, "int", "still shown")],
             label="Worked example: check the calendar")
    for yr in [2024, 2023]:
        q(m, f"Same steps: days in {yr} in DimDate.", "COUNTIFS", "tDimDate", [("Year", "=", yr)], "One per day.")
    q(m, "Same steps: February days in 2024 (a leap year).", "COUNTIFS", "tDimDate", [("Year", "=", 2024), ("Month", "Feb")], "29.")
    q(m, "Same steps: Sundays in DimDate.", "COUNTIFS", "tDimDate", [("Weekday", "Sun")], "Weekday column.")
    m.num("Order lines dated 25 Dec 2024.", int((TX.order_date == pd.Timestamp(2024, 12, 25)).sum()), "COUNTIFS on one date.",
          formula="=COUNTIFS(tTransactions[order_date],DATE(2024,12,25))", data="tTransactions")
    m.mc("Why not use order_date from the fact table as the calendar?", ["Days with no orders disappear", "It is too long", "It has no years",
                                                                         "Excel forbids it"], "A", "196 days missing.")

    # 3.5.6
    slide(m, "3.5.6")
    m.worked([("Month_No for Apr (what Sort by Column uses)", '=INDEX(tDimDate[Month_No],MATCH("Apr",tDimDate[Month],0))', 4, "int", "")],
             label="Worked example: the sort key behind a month name")
    for mn, no in [("Sep", 9), ("Feb", 2), ("Dec", 12)]:
        m.num(f"Same steps: Month_No for {mn}.", no, "INDEX/MATCH.", formula=f'=INDEX(tDimDate[Month_No],MATCH("{mn}",tDimDate[Month],0))',
              data="tDimDate")
    m.short("Without Sort by Column, which month name sorts first?", "Apr", "Alphabetical.", alts=("april",))
    m.pick("Key columns such as customer_id in the field list should be…", ["Hidden from Client Tools", "Renamed", "Deleted"],
           "Hidden from Client Tools", "Users see clean fields.")

    # 3.5.7
    slide(m, "3.5.7")
    m.worked([("VLOOKUP category for PROD00001", '=VLOOKUP("PROD00001",tProducts,3,FALSE)', P.loc[P.product_id == "PROD00001", "category"].iloc[0],
               "gen", "one copied cell"),
              ("Extra cells for one lookup column", "=ROWS(tTransactions)*1", len(TX), "int", "one per fact row")],
             label="Worked example: the cost of lookup columns")
    for pid in ["PROD00002", "PROD00003"]:
        m.short(f"Same steps: the category of {pid}, with VLOOKUP column 3.", P.loc[P.product_id == pid, "category"].iloc[0], "Exact match.")
    m.num("Same steps: extra cells for tier, state and zone lookup columns.", 3 * len(TX), "3 × 11,000.", formula="=3*ROWS(tTransactions)",
          data="tTransactions")
    m.num("Extra cells for the same three columns with relationships.", 0, "Stored once in tCustomers.")
    m.mc("A VLOOKUP column was not filled down for new rows. What shows?", ["Blanks nobody notices", "An error message", "The right values",
                                                                            "A warning bar"], "A", "Relationships avoid it.")


def m36a(m, k):
    # 3.6.1
    slide(m, "3.6.1")
    m.worked([("Fact rows in the model", "=COUNTA(tTransactions[transaction_id])", len(TX), "int", ""),
              ("Rows Excel's grid can hold", "=1048576", 1048576, "int", "Power Pivot is not limited by it")], label="Worked example: our model")
    m.num("Same steps: rows of the three dimensions customers + products + sellers.", len(CU) + len(P) + len(SE), "Add the three.",
          formula="=ROWS(tCustomers)+ROWS(tProducts)+ROWS(tSellers)")
    m.pick("Which table is the fact table?", ["tTransactions", "tCustomers", "tDimDate", "tProducts"], "tTransactions", "Events at one grain.")
    m.tf("Power Pivot changes the source data on refresh.", False, "It reads it again.")
    m.tf("In this course you use Power Pivot without learning a new formula language.", True, "Power Query + PivotTables.")

    # 3.6.2
    slide(m, "3.6.2")
    m.worked([("Path to the add-in", "(File › Options › Add-ins › COM Add-ins › Go)", "Microsoft Power Pivot for Excel", "gen", "tick it")],
             label="Worked example: switch the tab on")
    m.pick("Which Manage list holds Power Pivot?", ["COM Add-ins", "Excel Add-ins", "Actions", "Disabled Items"], "COM Add-ins", "COM.")
    m.yn("Do you need the Power Pivot tab to add tables through Power Query?", "No", "The Data Model is always there.")
    m.yn("Do you need it for Mark as Date Table?", "Yes", "Power Pivot tab.")
    m.yn("Do you need it to draw relationships in Diagram View?", "Yes", "Power Pivot tab.")
    m.tf("Every Excel edition includes Power Pivot.", False, "Check before class.")

    # 3.6.3
    slide(m, "3.6.3")
    m.worked([("Best route", "(Close & Load To › Add this data to the Data Model)", "Power Query", "gen", "steps kept on refresh")],
             label="Worked example: loading to the model")
    m.pick("Which route keeps the cleaning steps?", ["Power Query › Data Model", "Power Pivot › Add to Data Model", "PivotTable › Add to Data Model"],
           "Power Query › Data Model", "Steps re-run.")
    m.mc("A table is loaded to a sheet AND to the model. Problem?", ["Memory doubles and users are confused", "None", "It will not refresh",
                                                                     "Excel deletes one"], "A", "Load once.")
    m.pick("In Close & Load To, choose…", ["Only Create Connection + Add to Data Model", "Table on a new sheet", "PivotChart only"],
           "Only Create Connection + Add to Data Model", "No sheet copy.")
    m.tf("Quick tests can use PivotTable › Add this data to the Data Model.", True, "No cleaning steps kept.")

    # 3.6.4
    slide(m, "3.6.4")
    m.worked([("Grand Total (all lines)", "=SUM(tLines[total_price])", int(L.total_price.sum()), N, "matches the PivotTable")],
             label="Worked example: the total checked")
    q(m, "Same steps: Automotive, Sum of total_price.", "SUMIFS", "tLines", [("category", "Automotive")], "SUMIFS.", col="total_price", fmt=N)
    q(m, "Same steps: Food, Sum of total_price.", "SUMIFS", "tLines", [("category", "Food")], "SUMIFS.", col="total_price", fmt=N)
    q(m, "Same steps with membership_tier in Rows: Gold, Sum of total_price.", "SUMIFS", "tLines", [("membership_tier", "Gold")], "SUMIFS.",
      col="total_price", fmt=N)
    m.mc("Every row shows the same total. Why?", ["The tables are not related", "The data is wrong", "Values is empty", "The file is read-only"],
         "A", "Build the relationship.")

    # 3.6.5
    slide(m, "3.6.5")
    f, v = X("SUMIFS", "tLines", [("category", "Electronics"), ("customer_zone", "South-West")], "total_price")
    m.worked([("Electronics, South-West", f, v, N, "fields from two dimensions + the fact")], label="Worked example: one cell checked")
    q(m, "Same steps: Electronics, North-Central.", "SUMIFS", "tLines", [("category", "Electronics"), ("customer_zone", "North-Central")], "Two filters.",
      col="total_price", fmt=N)
    q(m, "Same steps: Home, South-South.", "SUMIFS", "tLines", [("category", "Home"), ("customer_zone", "South-South")], "Two filters.",
      col="total_price", fmt=N)
    q(m, "Same steps: Fashion, Platinum tier.", "SUMIFS", "tLines", [("category", "Fashion"), ("membership_tier", "Platinum")], "Two filters.",
      col="total_price", fmt=N)
    q(m, "Same steps: Electronics lines in North-East.", "COUNTIFS", "tLines", [("category", "Electronics"), ("customer_zone", "North-East")], "Count.")
    m.pick("A yellow 'Relationships between tables may be needed' bar means…", ["A table you used is not related", "The PivotTable is full",
                                                                               "Refresh failed"], "A table you used is not related", "Relate it.")

    # 3.6.6
    slide(m, "3.6.6")

    def lv(tid):
        r = TX[TX.transaction_id == tid].iloc[0]
        return int(r.quantity * r.unit_price)
    m.worked([("line_value for TRX004782", '=INDEX(tTransactions[quantity],MATCH("TRX004782",tTransactions[transaction_id],0))*'
               'INDEX(tTransactions[unit_price],MATCH("TRX004782",tTransactions[transaction_id],0))', lv("TRX004782"), N, "= total_price")],
             label="Worked example: check the new column on one row")
    for tid in ["TRX000001", "TRX000250", "TRX010999"]:
        m.num(f"Same steps: line_value for {tid}.", lv(tid), "quantity × unit_price.", fmt=N,
              formula=f'=INDEX(tTransactions[quantity],MATCH("{tid}",tTransactions[transaction_id],0))*'
                      f'INDEX(tTransactions[unit_price],MATCH("{tid}",tTransactions[transaction_id],0))', data="tTransactions")
    m.mc("Custom Column formula for quantity × unit_price?", ["[quantity] * [unit_price]", "=B2*C2", "SUM(quantity)", "quantity x unit_price"], "A",
         "Square brackets.")
    m.tf("A new column should be checked against one you trust.", True, "line_value = total_price.")

    # 3.6.7
    slide(m, "3.6.7")
    fn, vn = NETX("tTransactions", count=True)
    m.worked([("Net lines (Delivered + Completed)", fn, vn, "int", "sale_type = Net")], label="Worked example: the flag checked")
    m.num("Same steps: Not net lines.", len(TX) - vn, "Cancelled + Returned.", formula='=COUNTIFS(tTransactions[order_status],"Cancelled")+'
          'COUNTIFS(tTransactions[order_status],"Returned")', data="tTransactions")
    fs, vs = NETX("tTransactions")
    m.num("Same steps: Net, Sum of total_price.", vs, "Delivered + Completed.", fmt=N, formula=fs, data="tTransactions")
    fq, vq = NETX("tTransactions", col="quantity")
    m.num("Same steps: Net, Sum of quantity.", vq, "Delivered + Completed.", formula=fq, data="tTransactions")
    m.pick("Returned → sale_type?", ["Not net", "Net"], "Not net", "Only Delivered/Completed are Net.")
    m.mc("Why write the rule once in Power Query?", ["Every PivotTable then agrees", "It is faster to type", "PivotTables cannot filter",
                                                     "It hides data"], "A", "One definition.")

    # 3.6.8
    slide(m, "3.6.8")
    fe, ve = NETX("tLines", [("category", "Electronics")])
    m.worked([("Electronics, sale_type = Net", fe, ve, N, "")], label="Worked example: a filtered row checked")
    for cat in ["Home", "Fashion", "Beauty"]:
        f, v = NETX("tLines", [("category", cat)])
        m.num(f"Same steps: {cat}, net Sum of total_price.", v, "Delivered + Completed.", fmt=N, formula=f, data="tLines")
    f, v = NETX("tLines", [("category", "Health")], count=True)
    m.num("Same steps: Health, net lines.", v, "Count, two statuses.", formula=f, data="tLines")
    m.tf("With the Net filter on, the Grand Total falls to ₦1,256,619,400.", True, "Cancelled/returned left out.")

    # 3.6.9
    slide(m, "3.6.9")
    fa = ('=(SUMIFS(tTransactions[total_price],tTransactions[order_status],"Delivered")+SUMIFS(tTransactions[total_price],'
          'tTransactions[order_status],"Completed"))/(COUNTIFS(tTransactions[order_status],"Delivered")+COUNTIFS(tTransactions[order_status],"Completed"))')
    m.worked([("Average (net) = Sum ÷ Count", "=ROUND(" + fa[1:] + ",0)", round(vs / vn), N, "126,688")], label="Worked example: Average checked")
    f, v = X("MAXIFS", "tTransactions", [("order_status", "Delivered")], "total_price")
    m.num("Same steps: Max of total_price on Delivered lines.", v, "MAXIFS.", fmt=N, formula=f, data="tTransactions")
    f, v = X("MINIFS", "tTransactions", [("order_status", "Completed")], "total_price")
    m.num("Same steps: Min of total_price on Completed lines.", v, "MINIFS.", fmt=N, formula=f, data="tTransactions")
    for cat in ["Electronics", "Beauty"]:
        f, v = X("AVERAGEIFS", "tLines", [("category", cat), ("order_status", "Delivered")], "total_price")
        m.num(f"Same steps: {cat}, Average of total_price on Delivered lines (2 decimals).", round(v, 2), "AVERAGEIFS.", fmt="dec2",
              formula=f"=ROUND({f[1:]},2)", data="tLines")
    m.mc("Count of total_price counts…", ["Lines (rows)", "Customers", "Orders", "Products"], "A", "Rows.")

    # 3.6.10
    slide(m, "3.6.10")
    m.worked([("Distinct buyers (customers with at least one line)", '=COUNTIFS(tCustomers[total_orders],">0")', int((CU.total_orders > 0).sum()),
               "int", "= Distinct Count of customer_id")], label="Worked example: Distinct Count checked another way")
    q(m, "Same steps: customers who never ordered.", "COUNTIFS", "tCustomers", [("total_orders", "=", 0)], "2,500 − 2,473.")
    q(m, "Same steps: customers with 10 or more lines.", "COUNTIFS", "tCustomers", [("total_orders", ">=", 10)], "COUNTIFS.")
    m.num("Distinct customers who bought Health (Distinct Count, Health row).", int(L[L.category == "Health"].customer_id.nunique()),
          "Read the PivotTable.", data="tLines")
    m.pick("Distinct Count is offered only when…", ["The PivotTable is built on the Data Model", "The data is sorted", "There are no blanks"],
           "The PivotTable is built on the Data Model", "Add this data to the Data Model.")
    m.mc("The 7 category distinct counts add to 8,203, not 2,473. Why?", ["One customer is counted in each category they bought",
                                                                          "A bug", "Blanks", "Rounding"], "A", "Distinct counts do not add.")

    # 3.6.11
    slide(m, "3.6.11")
    m.worked([("Electronics share of net revenue (%)", f"=ROUND(100*({fe[1:]})/({fs[1:]}),1)", round(100 * ve / vs, 1), "dec1", "51.6%")],
             label="Worked example: one share checked")
    for cat in ["Home", "Automotive", "Food"]:
        v = _net(cat).sum()
        f = (f'=ROUND(100*(SUMIFS(tLines[total_price],tLines[category],"{cat}",tLines[order_status],"Delivered")+'
             f'SUMIFS(tLines[total_price],tLines[category],"{cat}",tLines[order_status],"Completed"))/{int(vs)},1)')
        m.num(f"Same steps: {cat} share of net revenue (%, 1 decimal).", round(100 * v / vs, 1), "Category ÷ total.", fmt="dec1", formula=f,
              data="tLines")
    m.num("All seven shares add to (%)", 100, "Always 100.")
    m.pick("Show Values As for each category's share?", ["% of Grand Total", "% of Column Total", "Running Total In", "Rank"],
           "% of Grand Total", "Share of the whole.")

    # 3.6.12
    slide(m, "3.6.12")
    m.worked([("AOV = net revenue ÷ net lines", f"=ROUND({int(vs)}/{vn},0)", round(vs / vn), N, "divide the two totals")],
             label="Worked example: a ratio beside the PivotTable")
    for cat in ["Electronics", "Fashion"]:
        s, n = _net(cat).sum(), len(_net(cat))
        m.num(f"Same steps: {cat} average order value, net revenue ÷ net lines, to the whole naira.", round(s / n), "Divide its two totals.", fmt=N,
              formula=f"=ROUND({int(s)}/{n},0)")
    av = NETL.groupby("category").total_price.mean().mean()
    m.num("The wrong way: average of the 7 category averages (whole naira).", round(av), "Not the AOV.", fmt=N)
    m.mc("Which is the right AOV?", ["Total revenue ÷ total lines", "Average of the category averages", "Max ÷ Min", "Sum ÷ 7"], "A",
         "Never average the averages.")
    m.pick("Clicking a PivotTable cell inside a formula writes…", ["GETPIVOTDATA", "VLOOKUP", "INDIRECT", "OFFSET"], "GETPIVOTDATA",
           "Keeps working when the PivotTable moves.")

    # 3.6.13
    slide(m, "3.6.13")
    fl, vl = NETX("tTransactions", [("total_price", ">=", 200000)], count=True)
    m.worked([("Large net lines (≥ ₦200,000)", fl, vl, "int", "")], label="Worked example: the band checked")
    f, v = NETX("tTransactions", [("total_price", "<", 50000)], count=True)
    m.num("Same steps: Small net lines (< ₦50,000).", v, "COUNTIFS × 2 statuses.", formula=f, data="tTransactions")
    f, v = NETX("tTransactions", [("total_price", ">=", 200000)])
    m.num("Same steps: Large, Sum of total_price.", v, "SUMIFS × 2.", fmt=N, formula=f, data="tTransactions")
    f, v = NETX("tTransactions", [("total_price", ">=", 50000), ("total_price", "<", 200000)], count=True)
    m.num("Same steps: Medium net lines.", v, "Between the thresholds.", formula=f, data="tTransactions")
    m.mc("You put 'total_price ≥ 50000 → Medium' first. Result?", ["Large lines are labelled Medium", "It works", "An error", "Blank bands"], "A",
         "Largest threshold first.")

    # 3.6.14
    slide(m, "3.6.14")
    fa2, va2 = NETX("tLines", [("category", "Automotive")])
    m.worked([("Automotive net_revenue", fa2, va2, N, "one Group By row")], label="Worked example: a Group By row checked")
    for cat in ["Food", "Health"]:
        f, v = NETX("tLines", [("category", cat)], col="quantity")
        m.num(f"Same steps: {cat}, net quantity.", v, "SUMIFS × 2.", formula=f, data="tLines")
    f, v = NETX("tLines", [("category", "Automotive")], count=True)
    m.num("Same steps: Automotive, lines.", v, "Count rows.", formula=f, data="tLines")
    m.pick("When do you prefer Group By to a PivotTable?", ["You need a fixed summary table to load, merge or chart",
                                                           "Readers must re-slice", "Always"], "You need a fixed summary table to load, merge or chart",
           "A PivotTable re-slices.")
    m.tf("A Group By table follows slicers.", False, "It updates on Refresh only.")
