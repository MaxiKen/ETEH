"""Edition 4 · Week 3 · Modules 3.3 ODBC Connections and 3.4 Merging and Appending in Power Query.

3.3: students connect Excel to SuperMart_Online.db (Module_3.2_Files) with the SQLite3 ODBC Driver, or use the CSV route;
every number that arrives is checked on the data sheets. 3.4: merges and appends are built in Power Query on the CSV files
in Module_3.4_Files; the row counts and totals are checked with COUNTIFS / SUMIFS on tTransactions, tCustomers, tDeliveries
and tDash (the FY2025 store lines, the same rows as the twelve monthly files).
"""
from __future__ import annotations

import pandas as pd

from common import W2D
from v4w3k import CU, DS, DV, L, N, P, SE, TX, X, practical, q, slide

D = pd.Timestamp
CONN = r"Driver={SQLite3 ODBC Driver};Database=C:\ETEH\ETEH_Bootcamp_Pack\01_Section_Examples\Week_3\Module_3.2_Files\SuperMart_Online.db;"
ZONE_SQL = ("SELECT customer_zone, COUNT(*) AS orders, SUM(total_price) AS net_revenue\nFROM v_order_lines\n"
            "WHERE order_status IN ('Delivered','Completed')\nGROUP BY customer_zone\nORDER BY net_revenue DESC;")


def m33(m, k):
    # 3.3.1
    slide(m, "3.3.1")
    practical(m, "Check what you have before connecting", [
        "File › Account › About Excel: note 32-bit or 64-bit (the driver must match).",
        "Windows search: ODBC Data Sources (64-bit) › Drivers tab: is SQLite3 ODBC Driver listed?",
        "If not, install it from ch-werner.de/sqliteodbc (the 64-bit installer for 64-bit Excel)."])
    m.worked([("Rows that come through the connection (transactions)", "=COUNTA(tTransactions[order_id])", len(TX), "int", "Excel › driver › database")],
             label="Worked example: what arrived")
    m.pick("Which layer translates Excel's request for the database?", ["ODBC driver", "Excel", "The database", "Windows Update"], "ODBC driver",
           "The adaptor.")
    m.pick("Which layer stores and answers?", ["The database", "ODBC driver", "Excel"], "The database", "SuperMart_Online.db.")
    m.tf("A connection copies the data once and never reads the database again.", False, "Every refresh reads it again.")
    m.num("Same steps: rows that would arrive for the sellers table.", len(SE), "ROWS of tSellers.", formula="=COUNTA(tSellers[seller_id])", data="tSellers")
    m.yn("Can one ODBC method reach SQLite, SQL Server and MySQL?", "Yes", "With the right driver for each.")

    # 3.3.2
    slide(m, "3.3.2")
    m.worked([("Bitness check", "(File › Account › About Excel)", "64-bit", "gen", "then install the 64-bit driver")],
             label="Worked example: match the bitness")
    m.pick("64-bit Excel needs which driver?", ["64-bit", "32-bit", "Either"], "64-bit", "Same bitness.")
    m.mc("64-bit Excel + 32-bit driver gives which message?", ["Data source name not found", "Connected", "#N/A", "Refresh complete"], "A",
         "The message does not mention bitness.")
    m.mc("You type 'SQLite ODBC Driver' instead of 'SQLite3 ODBC Driver'. Result?", ["Data source name not found", "It connects anyway",
                                                                                     "Excel renames it", "The file is deleted"], "A",
         "Copy the exact name.")
    m.pick("Where do you see the installed drivers?", ["ODBC Data Sources › Drivers tab", "Excel › Home tab", "Control Panel › Fonts",
                                                      "DB Browser › Browse Data"], "ODBC Data Sources › Drivers tab", "Windows tool.")
    m.tf("The most common ODBC failure is a 32/64-bit mismatch.", True, "Check bitness first.")

    # 3.3.3
    slide(m, "3.3.3")
    m.code(CONN, "Connection string (change the path to where your pack is)")
    m.code(ZONE_SQL, "SQL statement for Advanced options (the zone query from 3.2.14)")
    m.worked([("Rows of transactions loaded through the Navigator", "=COUNT(tTransactions[order_date])", len(TX), "int", "the whole table, dates typed"),
              ("Rows of the zone SQL statement", "(status bar after loading)", int(L.customer_zone.nunique()), "int", "one per zone")],
             label="Worked example: table versus SQL statement")
    m.num("Same steps: load the products table through the Navigator. How many rows arrive?", len(P), "ROWS of tProducts.",
          formula="=COUNTA(tProducts[product_id])", data="f32_smo")
    m.num("Same steps: SQL statement SELECT DISTINCT payment_method FROM transactions; How many rows arrive?", int(TX.payment_method.nunique()),
          "One per method.", data="f32_smo")
    m.num("Same steps: SQL statement SELECT * FROM customers WHERE zone = 'North-East'; How many rows?", int((CU.zone == "North-East").sum()),
          "COUNTIF on zone.", formula='=COUNTIF(tCustomers[zone],"North-East")', data="f32_smo")
    m.pick("Where do you paste your own SQL?", ["Advanced options › SQL statement", "The connection string", "A cell", "The Name Box"],
           "Advanced options › SQL statement", "From ODBC dialog.")
    m.tf("Loading every table 'just in case' is good practice.", False, "Each is re-read on every refresh.")

    # 3.3.4
    slide(m, "3.3.4")
    m.worked([("Passwords that belong in the workbook", "=0", 0, "int", "none: Power Query keeps them in its credential store")],
             label="Worked example: where credentials live")
    m.pick("Which method is preferred?", ["Windows authentication", "Password in connection string", "Password in a cell"],
           "Windows authentication", "Nothing stored in the file.")
    m.pick("Where does Power Query keep credentials?", ["In its credential store on your PC", "In cell A1", "In the file name", "In the SQL"],
           "In its credential store on your PC", "Data › Get Data › Data Source Settings.")
    m.mc("A colleague puts PWD=secret in the connection string. Risk?", ["Anyone with the file can read it", "None", "Excel encrypts it",
                                                                         "It speeds up refresh"], "A", "Never do it.")
    m.tf("SQLite needs a username and password.", False, "No logins: protect the file with folder permissions.")
    m.yn("Should a password ever be typed into a worksheet cell?", "No", "Never.")

    # 3.3.5
    slide(m, "3.3.5")
    m.worked([("Rows NOT transferred by approach B", "=11000-6", 10994, "int", "the database did the work")],
             label="Worked example: what query folding saves")
    m.num("Same steps: SQL statement returning one row per order_status. Rows not transferred?", len(TX) - TX.order_status.nunique(),
          "11,000 − 4.", formula=f"=11000-{TX.order_status.nunique()}")
    m.num("Same steps: SQL returning one row per category. Rows not transferred?", len(TX) - P.category.nunique(), "11,000 − 7.",
          formula=f"=11000-{P.category.nunique()}")
    m.num("Approach A on 2,000,000 rows, approach B returns 6. How many times fewer rows travel with B (to the nearest whole number)?",
          round(2000000 / 6), "=ROUND(2000000/6,0).", formula="=ROUND(2000000/6,0)")
    m.pick("Which approach leaves filtering and grouping to Excel?", ["A: import the whole table", "B: SQL statement"],
           "A: import the whole table", "B pushes it to the database.")
    m.tf("On a server with millions of rows, SQL pushdown is usually much faster.", True, "Only the answer travels.")

    # 3.3.6
    slide(m, "3.3.6")
    m.worked([("Refresh All shortcut", "(Data › Refresh All)", "Ctrl+Alt+F5", "gen", "re-runs every saved query")],
             label="Worked example: refreshing")
    m.pick("Which setting shows readers today's data when they open the file?", ["Refresh data when opening the file",
                                                                                "Enable background refresh", "Show Field List"],
           "Refresh data when opening the file", "Query Properties.")
    m.pick("Background refresh for big queries should be…", ["Off", "On"], "Off", "No half-loaded results.")
    m.mc("A refresh fails. What is on screen?", ["The old numbers", "Blank cells", "Zeros", "#REF!"], "A", "Read the status message.")
    m.tf("The SQL of an ODBC query is stored in the workbook, so anyone can refresh it.", True, "With the driver installed.")
    m.short("Which keyboard shortcut runs Data › Refresh All?", "Ctrl+Alt+F5", "Refresh All.", alts=("ctrl alt f5",))

    # 3.3.7
    slide(m, "3.3.7")
    f1, v1 = X("COUNTIFS", "tTransactions", [("order_date", ">=", D(2025, 1, 1))])
    m.worked([("Correct 2025 count", f1, v1, "int", "text compared with text in SQL"),
              ("What the number comparison returned", "(order_date >= 20250101)", len(TX), "int", "every row: wrong")],
             label="Worked example: the type-mismatch signature")
    q(m, "Same steps: orders dated 2024 (order_date LIKE '2024%').", "COUNTIFS", "tTransactions",
      [("order_date", ">=", D(2024, 1, 1)), ("order_date", "<", D(2025, 1, 1))], "Between 1 Jan 2024 and 31 Dec 2024.")
    q(m, "Same steps: orders on or after '2025-07-01'.", "COUNTIFS", "tTransactions", [("order_date", ">=", D(2025, 7, 1))], "Text compared with text.")
    q(m, "Same steps: orders before '2022-01-01'.", "COUNTIFS", "tTransactions", [("order_date", "<", D(2022, 1, 1))], "2020-2021.")
    m.mc("A WHERE condition returns zero rows or all rows, with no error. Likely cause?", ["A type mismatch", "A slow PC", "Too many columns",
                                                                                          "The driver is 64-bit"], "A", "Text vs number.")
    m.pick("'unable to open database file' points to…", ["the Database= path", "the driver bitness", "the SQL"], "the Database= path", "Check the path.")

    # 3.3.8
    slide(m, "3.3.8")
    m.worked([("Rows the CSV must deliver", "=COUNTA(tTransactions[transaction_id])", len(TX), "int", "check after loading")],
             label="Worked example: check the export")
    m.num("Same steps: export deliveries as CSV. How many data rows must arrive?", len(DV), "COUNTA of the key.",
          formula="=COUNTA(tDeliveries[delivery_id])", data="f34_deliveries")
    m.num("Same steps: export customers. Rows?", len(CU), "COUNTA of the key.", formula="=COUNTA(tCustomers[customer_id])", data="f34_customers")
    m.pick("Which route refreshes with Data › Refresh All?", ["ODBC connection", "CSV export"], "ODBC connection", "The CSV is a snapshot.")
    m.pick("When is the CSV route the right choice?", ["The driver cannot be installed (a Mac or a locked laptop)", "Always", "For daily reports"],
           "The driver cannot be installed (a Mac or a locked laptop)", "One-off analysis.")
    m.tf("A CSV export updates itself when the database changes.", False, "Export again.")

    # 3.3.9
    slide(m, "3.3.9")
    practical(m, "A PivotTable on the imported table", [
        "Click inside tTransactions › Insert › PivotTable › New Worksheet.",
        "order_status → Rows; transaction_id → Values (Count); total_price → Values (Sum).",
        "Compare the Grand Total with SELECT SUM(total_price) FROM transactions;"])
    f2, v2 = X("SUMIFS", "tTransactions", [("order_status", "Delivered")], "total_price")
    m.worked([("Delivered: Sum of total_price", f2, v2, N, "one PivotTable row")], label="Worked example: one row checked")
    q(m, "Same steps: Returned, Sum of total_price.", "SUMIFS", "tTransactions", [("order_status", "Returned")], "SUMIFS.", col="total_price", fmt=N)
    q(m, "Same steps: Completed, lines.", "COUNTIFS", "tTransactions", [("order_status", "Completed")], "COUNTIFS.")
    q(m, "Same steps with payment_method in Rows: Card, Sum of total_price.", "SUMIFS", "tTransactions", [("payment_method", "Card")], "SUMIFS.",
      col="total_price", fmt=N)
    q(m, "Same steps: Average of total_price for Delivered lines.", "AVERAGEIFS", "tTransactions", [("order_status", "Delivered")], "AVERAGEIFS.",
      col="total_price", fmt="dec2")
    m.tf("If the Grand Total differs from the SQL sum, the import is incomplete.", True, "Refresh and check.")


def m34(m, k):
    nod = TX.delivery_id.isna()
    # 3.4.1
    slide(m, "3.4.1")
    m.worked([("Rows after the merge (transactions + deliveries)", "=COUNTA(tTransactions[customer_id])", len(TX), "int", "merge adds columns"),
              ("Rows after the append (Jan + Feb)", "=155+107", 262, "int", "append adds rows")], label="Worked example: what each job gives")
    jm = DS.Order_Date.dt.month.value_counts()
    q(m, "Same steps: rows in the January file (check with tDash, the same FY2025 lines).", "COUNTIFS", "tDash",
      [("Order_Date", ">=", D(2025, 1, 1)), ("Order_Date", "<=", D(2025, 1, 31))], "Lines dated January 2025.", data="f34_month")
    m.num("Same steps: append March (238 rows) under January and February. Rows?", 155 + 107 + int(jm[3]), "=155+107+238.",
          formula=f"=155+107+{int(jm[3])}")
    m.pick("Which job adds columns?", ["Merge", "Append"], "Merge", "Side by side on a key.")
    m.pick("Which job adds rows?", ["Append", "Merge"], "Append", "Stacked.")
    m.mc("You append two tables whose columns have different names. Result?", ["A wrong table, with no error", "An error message",
                                                                              "Excel renames them", "Nothing happens"], "A", "Names must match.")

    # 3.4.2
    slide(m, "3.4.2")
    m.worked([("Rows kept by the inner merge (lines with a delivery_id)", "=COUNTA(tTransactions[delivery_id])", int((~nod).sum()), "int", ""),
              ("Value kept", '=SUMIFS(tTransactions[total_price],tTransactions[delivery_id],"<>")', int(TX[~nod].total_price.sum()), N, ""),
              ("Value dropped", '=SUM(tTransactions[total_price])-SUMIFS(tTransactions[total_price],tTransactions[delivery_id],"<>")',
               int(TX[nod].total_price.sum()), N, "lost without warning")], label="Worked example: what the inner join keeps")
    m.num("Same steps: rows dropped by the inner join.", int(nod.sum()), "COUNTBLANK of delivery_id.", formula="=ROWS(tTransactions)-COUNTA(tTransactions[delivery_id])",
          data="tTransactions")
    m.num("Same steps: quantity kept by the inner join.", int(TX[~nod].quantity.sum()), "SUMIFS on non-blank delivery_id.",
          formula='=SUMIFS(tTransactions[quantity],tTransactions[delivery_id],"<>")', data="tTransactions")
    m.num("Same steps: commission kept by the inner join (2 decimals).", round(float(TX[~nod].commission_amount.sum()), 2), "SUMIFS on non-blank delivery_id.", fmt="dec2",
          formula='=SUMIFS(tTransactions[commission_amount],tTransactions[delivery_id],"<>")', data="tTransactions")
    m.short("Read the Merge dialog: 'The selection matches … of 11,000 rows'. Type the number.", f"{int((~nod).sum())}", "Matches.",
            alts=(f"{int((~nod).sum()):,}",))
    m.mc("Why read the match count before clicking OK?", ["An inner join silently drops unmatched rows", "It is required by law",
                                                         "It speeds up the merge", "It renames the columns"], "A", "₦77m was dropped.")

    # 3.4.3
    slide(m, "3.4.3")
    practical(m, "Left outer: keep every order", [
        "Merge Queries as New: transactions on top, deliveries below, delivery_id in both, Join Kind: Left Outer (the default).",
        "Expand the deliveries column › tick courier_name only.",
        "Filter courier_name = null: the orders with no shipment."])
    m.worked([("All orders kept", "=COUNTA(tTransactions[product_id])", len(TX), "int", ""),
              ("courier_name = null after expanding", "(filter courier_name = null)", int(nod.sum()), "int", "")],
             label="Worked example: nothing is lost")
    q(m, "Same steps: orders with a courier (not null). Every one of them is Paid: count payment_status = Paid.", "COUNTIFS", "tTransactions",
      [("payment_status", "Paid")], "Paid lines = shipped lines.")
    cn = TX.merge(DV[["delivery_id", "courier_name"]], on="delivery_id", how="left").courier_name.value_counts()
    q(m, "After expanding courier_name: lines shipped by Gokada (tLines has courier_name already).", "COUNTIFS", "tLines",
      [("courier_name", "Gokada")], "COUNTIFS on the view.")
    q(m, "Same steps: lines shipped by ABC Transport (tLines has courier_name already).", "COUNTIFS", "tLines", [("courier_name", "ABC Transport")],
      "COUNTIFS on the view.")
    m.pick("Which table goes on top for a left outer join?", ["The main table you must not lose rows from", "The smaller table", "Either"],
           "The main table you must not lose rows from", "Left = kept.")
    m.tf("Left Outer is the default Join Kind in the Merge dialog.", True, "Default.")

    # 3.4.4
    slide(m, "3.4.4")
    dv_only = int((~DV.delivery_id.isin(TX.delivery_id)).sum())
    m.worked([("In both", "=COUNTA(tDeliveries[order_id])", len(DV), "int", ""),
              ("Orders only", "=ROWS(tTransactions)-COUNTA(tDeliveries[delivery_id])", len(TX) - len(DV), "int", ""),
              ("Deliveries only", "(filter the transactions delivery_id = null)", dv_only, "int", "no unknown shipments")],
             label="Worked example: reconcile both sides")
    m.num("Same steps: total rows of the full outer result.", len(TX) + dv_only, "In both + orders only + deliveries only.",
          formula=f"={len(DV)}+{len(TX) - len(DV)}+{dv_only}")
    m.num("Full outer merge customers (top) with transactions on customer_id: customers with no order (transactions side null).",
          len(set(CU.customer_id) - set(TX.customer_id)), "27 customers never ordered.", data="f34_customers")
    m.num("Check one of them: order lines for CUST00127.", 0, "0 lines: never ordered.", formula='=COUNTIF(tTransactions[customer_id],"CUST00127")',
          data="tTransactions")
    m.pick("Which join is the reconciliation join?", ["Full outer", "Inner", "Left anti", "Right outer"], "Full outer", "Everything from both sides.")
    m.mc("Why not use an inner join for a reconciliation?", ["It hides exactly the differences you look for", "It is slower",
                                                            "It needs a password", "It adds rows"], "A", "Unmatched rows vanish.")

    # 3.4.5
    slide(m, "3.4.5")
    f3, v3 = X("COUNTIFS", "tTransactions", [("order_status", "Cancelled"), ("payment_status", "Failed")])
    m.worked([("Cancelled + Failed (no delivery)", f3, v3, "int", "one Group By row")], label="Worked example: the exception list checked")
    q(m, "Same steps: Cancelled + Refunded orders.", "COUNTIFS", "tTransactions", [("order_status", "Cancelled"), ("payment_status", "Refunded")], "COUNTIFS.")
    q(m, "Same steps: value of Cancelled + Failed.", "SUMIFS", "tTransactions", [("order_status", "Cancelled"), ("payment_status", "Failed")], "SUMIFS.",
      col="total_price", fmt=N)
    q(m, "Same steps: value of Cancelled + Refunded.", "SUMIFS", "tTransactions", [("order_status", "Cancelled"), ("payment_status", "Refunded")], "SUMIFS.",
      col="total_price", fmt=N)
    m.num("Left anti: customers (top) against transactions on customer_id. How many rows?", 27, "Customers who never ordered.", data="f34_customers")
    m.mc("Every order with no delivery is a cancellation. What does that tell you?", ["The missing rows are explained, not errors",
                                                                                     "The merge is broken", "Delete them", "Use an inner join"],
         "A", "Investigate before calling them errors.")

    # 3.4.6
    slide(m, "3.4.6")
    tot = TX.groupby("customer_id").total_price.agg(["size", "sum"])
    m.worked([("CUST00985, aggregated: Sum of total_price", '=SUMIFS(tTransactions[total_price],tTransactions[customer_id],"CUST00985")',
               int(tot.loc["CUST00985", "sum"]), N, "1 row"),
              ("Rows after Expand", "=11000+27", 11027, "int", "every order line + 27 customers with none")],
             label="Worked example: expand versus aggregate")
    for cid in ["CUST01067", "CUST02297"]:
        m.num(f"Same steps: {cid} aggregated Sum of total_price.", int(tot.loc[cid, "sum"]), "SUMIFS on customer_id.", fmt=N,
              formula=f'=SUMIFS(tTransactions[total_price],tTransactions[customer_id],"{cid}")', data="tTransactions")
    m.num("Same steps: CUST01608 aggregated Count of transaction_id.", int(tot.loc["CUST01608", "size"]), "COUNTIF on customer_id.",
          formula='=COUNTIF(tTransactions[customer_id],"CUST01608")', data="tTransactions")
    m.pick("Which choice gives one row per customer?", ["Aggregate", "Expand"], "Aggregate", "Summarised.")
    m.mc("After Expand you sum loyalty_points (a customer column). What goes wrong?", ["Each customer's points repeat per order",
                                                                                      "Nothing", "It gives zero", "Excel refuses"], "A",
         "One-to-many repeats the one side.")

    # 3.4.7
    slide(m, "3.4.7")
    c = TX.groupby("customer_id").size()
    d = DV.groupby("customer_id").size()
    pairs = (c * d.reindex(c.index).fillna(0)).astype(int)
    m.worked([("CUST00985: orders × deliveries", '=COUNTIF(tTransactions[customer_id],"CUST00985")*COUNTIF(tDeliveries[customer_id],"CUST00985")',
               int(pairs["CUST00985"]), "int", "rows the wrong merge makes for one customer")], label="Worked example: why rows multiply")
    for cid in ["CUST01067", "CUST00689"]:
        m.num(f"Same steps: rows the customer_id merge makes for {cid}.", int(pairs[cid]), "Orders × deliveries.",
              formula=f'=COUNTIF(tTransactions[customer_id],"{cid}")*COUNTIF(tDeliveries[customer_id],"{cid}")', data="tTransactions")
    m.num("Total rows of the wrong merge (read the status bar).", int(pairs.sum()), "56,725 instead of 10,430.", data="f34_transactions")
    m.num("How many times more rows than the correct merge (1 decimal)?", round(pairs.sum() / len(DV), 1), "=56725/10430.", fmt="dec1",
          formula=f"=ROUND({int(pairs.sum())}/{len(DV)},1)")
    m.pick("Which is the right key for transactions + deliveries?", ["delivery_id", "customer_id", "owner_name", "state"], "delivery_id",
           "Unique on the deliveries side.")

    # 3.4.8
    slide(m, "3.4.8")
    m.worked([("Appended rows (Jan + Feb)", f"={int(jm[1])}+{int(jm[2])}", int(jm[1] + jm[2]), "int", "check: no new columns")],
             label="Worked example: check the append")
    q(m, "Same steps: rows in the February file (check with tDash).", "COUNTIFS", "tDash",
      [("Order_Date", ">=", D(2025, 2, 1)), ("Order_Date", "<=", D(2025, 2, 28))], "Lines dated February 2025.", data="f34_month")
    q(m, "Same steps: Sales in the appended Jan + Feb table.", "SUMIFS", "tDash", [("Order_Date", ">=", D(2025, 1, 1)), ("Order_Date", "<=", D(2025, 2, 28))],
      "SUMIFS on the date range.", col="Sales", fmt=N, data="f34_month")
    m.num("Same steps: append October (298) and November (459). Rows?", int(jm[10] + jm[11]), "=298+459.", formula=f"={int(jm[10])}+{int(jm[11])}")
    m.mc("One file names a column Sales_NGN, the other Sales. After the append…", ["Two half-empty columns appear", "They merge into one",
                                                                                  "An error stops it", "Excel picks one"], "A", "Matched by name.")
    m.tf("Column order matters in an append.", False, "Names matter, not order.")

    # 3.4.9
    slide(m, "3.4.9")
    m.worked([("Rows from the From Folder query", "=ROWS(tDash)", len(DS), "int", "= FY2025 POS lines")],
             label="Worked example: the folder query checked")
    q(m, "Same steps: Q1 2025 rows (January to March files).", "COUNTIFS", "tDash", [("Order_Date", ">=", D(2025, 1, 1)), ("Order_Date", "<=", D(2025, 3, 31))],
      "COUNTIFS on dates.", data="f34_month")
    q(m, "Same steps: Sales in the December file.", "SUMIFS", "tDash", [("Order_Date", ">=", D(2025, 12, 1)), ("Order_Date", "<=", D(2025, 12, 31))],
      "SUMIFS on dates.", col="Sales", fmt=N, data="f34_month")
    m.num("How many files are in the folder?", 12, "One per month.", data="f34_month")
    m.pick("Next month's file arrives. What do you do?", ["Drop it in the folder and Refresh All", "Build a 13th query", "Retype the data",
                                                         "Email IT"], "Drop it in the folder and Refresh All", "From Folder picks it up.")
    m.tf("From Folder appends files added later, on Refresh.", True, "Connect once.")

    # 3.4.10
    slide(m, "3.4.10")
    m.worked([("TRIM fixes a padded key", '=TRIM(" South-West  ")="South-West"', "TRUE", "gen", "Power Query: Format › Trim"),
              ("Before TRIM", '=" South-West"="South-West"', "FALSE", "gen", "fails an exact match")], label="Worked example: why keys fail")
    m.short('Same steps: =TRIM("North-Central  ")="North-Central". What does it return?', "TRUE", "Spaces removed.")
    m.short('Same steps: =PROPER("south-east")="South-East".', "TRUE", "Same case.")
    m.num("SuperMart_Sales_2025_DIRTY.csv: distinct non-blank Zone values before Trim (Power Query column profile).", 12, "Padded copies.",
          data="f34_dirty")
    m.num("Same file: rows that fail an exact match before Trim.", 268, "Leading or trailing spaces.", data="f34_dirty")
    m.mc("You clean the key in one table only. Result?", ["The merge still fails", "It works", "Excel fixes the other", "Rows double"], "A",
         "Clean both sides the same way.")
