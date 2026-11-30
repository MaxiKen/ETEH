"""Week 3 workbook, modules 3.1 - 3.5 (edition 3): databases, SQL, ODBC, merging and appending, the Data Model.

Definitions and SQL come from the slide copy (wb3_common.DEF). The learner runs the SQL in DB Browser for SQLite; the worked
solution works the same number out with worksheet formulas on the Data_ sheets (tTransactions, tLines, ...), so every SQL
result on the slides has a live twin here. Cached values are computed in pandas.
"""
from __future__ import annotations

import pandas as pd

import w3_m3_5 as M35
from tutor import module_sheet as ModuleSheet
from t3common import NETS, N, dk, f, net, netn, tp

TX_DS = ("tTransactions", "Sheet Data_Transactions (A1)", "The transactions table: 11,000 order lines, 15 columns.")
LI_DS = ("tLines", "Sheet Data_Lines (A1)", "The v_order_lines view: the same 11,000 lines with category, customer zone and courier "
                                             "joined in SQL. Use it for 'by category' and 'by zone' questions.")


def build(b, D):
    m31(b, D)
    m32(b, D)
    m33(b, D)
    m34(b, D)
    m35(b, D)


# =====================================================================================================
def m31(b, D):
    TX, P, C, SE, DV, ST, L = D.TX, D.P, D.C, D.SE, D.DV, D.ST, D.L
    m = ModuleSheet(b, "3.1 Database Basics", "3.1  Database Fundamentals",
                    "Tutor walk-through after Module 3.1: tables, keys, why relational, the SuperMart table map, types, views and "
                    "the star schema, on SuperMart_Online.db", "3.1.1 - 3.1.11")
    m.dataset([TX_DS, ("tProducts / tCustomers / tSellers", "Sheets Data_Products, Data_Customers, Data_Sellers (A1)",
                       "The dimension tables: 800 products, 2,500 customers, 200 sellers."),
               ("tDeliveries / tStates", "Sheets Data_Deliveries, Data_States (A1)", "10,430 deliveries; 32 states with their zone."),
               ("SuperMart_Online.db", "Folder Module_3.2_Files", "The database itself: open it in DB Browser for SQLite.")])
    sizes = {"tTransactions": 11000, "tCustomers": len(C), "tProducts": len(P), "tSellers": len(SE), "tDeliveries": len(DV), "tStates": len(ST)}
    tp(m, "3.1.1",
       [("Order lines", "=ROWS(tTransactions)", len(TX), "int", "One row per order line."),
        ("Customers", "=ROWS(tCustomers)", len(C), "int", ""),
        ("Products", "=ROWS(tProducts)", len(P), "int", ""),
        ("Rows in all six tables", "=ROWS(tTransactions)+ROWS(tCustomers)+ROWS(tProducts)+ROWS(tSellers)+ROWS(tDeliveries)+ROWS(tStates)",
         sum(sizes.values()), "int", "Six related tables in one file.")],
       [("n", "How many deliveries does the database hold?", "=ROWS(tDeliveries)", len(DV), "int", "Deliveries"),
        ("n", "How many sellers?", "=ROWS(tSellers)", len(SE), "int", "Sellers")],
       steps=["Install DB Browser for SQLite (sqlitebrowser.org) and open it.",
              "Open Database Read Only › Module_3.2_Files › SuperMart_Online.db.",
              "Database Structure tab: read the 6 tables and the view.",
              "Browse Data tab: pick a table and scroll its rows."])
    tp(m, "3.1.2",
       [("Fields in tTransactions", "=COLUMNS(tTransactions)", 15, "int", "Each column is a field with one type."),
        ("Records (rows)", "=ROWS(tTransactions)", len(TX), "int", ""),
        ("Cells", "=ROWS(tTransactions)*COLUMNS(tTransactions)", len(TX) * 15, "int", "Rows × fields.")],
       [("n", "How many fields does tStates have?", "=COLUMNS(tStates)", 2, "int", "Fields in tStates"),
        ("t", "Which field of tTransactions holds the date of the order?", "order_date", None, None, ("order date",))],
       steps=["On Data_Transactions, row 1 holds the field names; every row below is one record.",
              "Click any cell and read the field name above it.", "In DB Browser, Database Structure › transactions lists the same fields with their types."])
    tp(m, "3.1.3",
       [("Rows", "=ROWS(tTransactions)", len(TX), "int", ""),
        ("Distinct transaction_id", "=COUNTA(UNIQUE(tTransactions[transaction_id]))", int(TX.transaction_id.nunique()), "int",
         "Equal to rows: the key is unique."),
        ("Duplicate keys", "=ROWS(tTransactions)-COUNTA(UNIQUE(tTransactions[transaction_id]))", 0, "int", "")],
       [("n", "How many distinct seller_id values are in tSellers?", "=COUNTA(UNIQUE(tSellers[seller_id]))",
         int(SE.seller_id.nunique()), "int", "Distinct seller_id"),
        ("t", "Is customer_id a valid primary key of tCustomers? Compare ROWS with the distinct count. (Yes / No)",
         "Yes" if C.customer_id.is_unique else "No", None, None, ("y",))],
       steps=["Run the SQL in DB Browser (Execute SQL tab, F5).", "Compare rows_ with distinct_ids: equal means no duplicates.",
              "Here, the worksheet twin compares ROWS with COUNTA(UNIQUE(...))."], code=True)
    no_sale = int((~P.product_id.isin(TX.product_id)).sum())
    tp(m, "3.1.4",
       [("Lines whose product_id is not in tProducts", "=SUMPRODUCT(--(COUNTIF(tProducts[product_id],tTransactions[product_id])=0))", 0, "int",
         "The SQL orphan check, done with COUNTIF."),
        ("Lines whose seller_id is not in tSellers", "=SUMPRODUCT(--(COUNTIF(tSellers[seller_id],tTransactions[seller_id])=0))", 0, "int", "")],
       [("n", "How many order lines point at a customer_id that is not in tCustomers?",
         "=SUMPRODUCT(--(COUNTIF(tCustomers[customer_id],tTransactions[customer_id])=0))", 0, "int", "Orphan customer lines"),
        ("n", "The other direction: how many products have never been ordered?",
         "=SUMPRODUCT(--(COUNTIF(tTransactions[product_id],tProducts[product_id])=0))", no_sale, "int", "Products never ordered")],
       steps=["Run the LEFT JOIN … IS NULL query: 0 means every line has a real product.",
              "The twin: COUNTIF counts each line's product_id in tProducts; a count of 0 is an orphan.",
              "Swap the tables to find products that were never ordered (not an error: just unsold)."], code=True)
    cust_lines = TX.groupby("customer_id").size()
    tp(m, "3.1.5",
       [("Customers", "=ROWS(tCustomers)", len(C), "int", "Relational: each customer's details stored once."),
        ("Order lines", "=ROWS(tTransactions)", len(TX), "int", "A flat file would repeat the customer's name, state and tier on each."),
        ("Most lines for one customer", "=MAX(COUNTIF(tTransactions[customer_id],tCustomers[customer_id]))", int(cust_lines.max()), "int",
         "A flat file repeats that customer's details this many times.")],
       [("n", "How many order lines does CUST00985 have? (In a flat file, their address appears that many times.)",
         '=COUNTIF(tTransactions[customer_id],"CUST00985")', int(cust_lines.get("CUST00985", 0)), "int", "Lines for CUST00985"),
        ("o", "A customer moves from Lagos to Abuja. How many cells change in the relational design, and why is a flat file worse?",
         "One cell (state in tCustomers). In a flat file every one of their order lines must change, and a missed row leaves two addresses.")],
       steps=["Open Data_Customers: one row per customer.", "Open Data_Transactions: customer_id only, no name or address.",
              "The relationship (customer_id) brings the details back when needed."])
    sw_bad = int(((C.state == "Lagos") & (C.zone != "South-West")).sum())
    pi = P.set_index("product_id")
    ci = C.set_index("customer_id")
    n985, n001 = int((TX.customer_id == "CUST00985").sum()), int((TX.customer_id == "CUST00001").sum())
    dk(m, "3.1.6",
       [("Order lines of CUST00985", '=COUNTIF(tTransactions[customer_id],"CUST00985")', n985, "int",
         "A flat sheet would repeat her name, tier and state on each of these rows."),
        ("Her state, stored once", '=XLOOKUP("CUST00985",tCustomers[customer_id],tCustomers[state])', ci.loc["CUST00985", "state"], None,
         "One row in customers; every order line points to it."),
        ("Rows to edit if she moves (relational)", '=COUNTIF(tCustomers[customer_id],"CUST00985")', 1, "int", "")],
       [("n", "How many order lines does customer CUST00001 have?", '=COUNTIF(tTransactions[customer_id],"CUST00001")', n001, "int",
         "Lines of CUST00001"),
        ("t", "CUST00001 moves to Lagos. How many rows of customers must change?", "1")])
    dk(m, "3.1.7",
       [("Flat: customer cells for 11,000 lines", "=11000*4", 44000, "int", "4 details copied onto every line."),
        ("Relational: customer cells", "=2500*4+11000", 21000, "int", "4 details × 2,500 customers, plus one customer_id per line."),
        ("Rows one Excel sheet can hold", "=ROWS(A:A)", 1048576, "int", "Beyond this, keep the data in a database.")],
       [("n", "For 200,000 order lines, how many customer cells does the relational design store?", "=2500*4+200000", 210000, "int",
         "Relational cells, 200,000 lines"),
        ("mc", "A business expects 5 million order lines a year. Where should the data live?",
         ["In a database, analysed in Excel through a connection", "In one Excel sheet", "In 5 Excel sheets", "In a PDF"], "A")])
    dk(m, "3.1.8",
       [("transactions rows (the centre)", "=ROWS(tTransactions)", len(TX), "int", ""),
        ("customers / products / sellers", '=ROWS(tCustomers)&" / "&ROWS(tProducts)&" / "&ROWS(tSellers)',
         f"{len(C)} / {len(P)} / {len(SE)}", None, "The dimension tables around it."),
        ("Line 1: its product's name, through product_id", "=XLOOKUP(INDEX(tTransactions[product_id],1),tProducts[product_id],tProducts[product_name])",
         pi.loc[TX.product_id[0], "product_name"], None, "Following one foreign key to its table.")],
       [("t", "How many foreign keys does transactions have? (customer_id, product_id …)", "4"),
        ("t", "Which table does seller_id in products point to?", "sellers"),
        ("n", "How many rows does the deliveries table hold?", "=ROWS(tDeliveries)", len(DV), "int", "Deliveries rows")])
    tp(m, "3.1.9",
       [("Numeric quantity cells", "=COUNT(tTransactions[quantity])", len(TX), "int", "INTEGER in SQLite."),
        ("Numeric total_price cells", "=COUNT(tTransactions[total_price])", len(TX), "int", "REAL."),
        ("Smallest quantity", "=MIN(tTransactions[quantity])", int(TX.quantity.min()), "int", "The CHECK (quantity > 0) rule holds.")],
       [("n", "What is the largest quantity on one line?", "=MAX(tTransactions[quantity])", int(TX.quantity.max()), "int", "Largest quantity"),
        ("t", "SQLite stores order_date as which type? (integer / real / text)", "text", None, None, ("TEXT",))],
       steps=["Run the typeof() query: integer, real, text.", "SQLite keeps dates as ISO text (YYYY-MM-DD), which sorts correctly.",
              "Power Query converted order_date to a date for this sheet (3.3.3)."], code=True)
    zl = L.groupby("customer_zone").size().sort_values(ascending=False)
    tp(m, "3.1.10",
       [(f"{zl.index[0]} lines", f'=COUNTIF(tLines[customer_zone],"{zl.index[0]}")', int(zl.iloc[0]), "int", "tLines is the view, imported."),
        (f"{zl.index[1]} lines", f'=COUNTIF(tLines[customer_zone],"{zl.index[1]}")', int(zl.iloc[1]), "int", ""),
        ("All lines in the view", "=ROWS(tLines)", len(L), "int", "Same as transactions: the view adds columns, not rows.")],
       [("n", "How many North-East lines does the view return?", '=COUNTIF(tLines[customer_zone],"North-East")', int(zl["North-East"]), "int",
         "North-East lines"),
        ("t", "Does a view store its own copy of the data? (Yes / No)", "No", None, None, ("n",))],
       steps=["Database Structure › Views › v_order_lines: right-click › Copy Create statement to read its SQL.",
              "Run the GROUP BY on the view as if it were a table.", "Data_Lines here is that view, imported through ODBC."], code=True)
    zone_of = dict(zip(D.ST.state, D.ST.zone))
    dk(m, "3.1.11",
       [("Line 1: customer", "=INDEX(tTransactions[customer_id],1)", TX.customer_id[0], None, "Step 1: the fact row."),
        ("Step 2: that customer's state", "=XLOOKUP(INDEX(tTransactions[customer_id],1),tCustomers[customer_id],tCustomers[state])",
         ci.loc[TX.customer_id[0], "state"], None, "customers."),
        ("Step 3: that state's zone", "=XLOOKUP(XLOOKUP(INDEX(tTransactions[customer_id],1),tCustomers[customer_id],tCustomers[state]),"
                                      "tStates[state],tStates[zone])", zone_of[ci.loc[TX.customer_id[0], "state"]], None,
         "nigeria_states: two steps from the order. A star keeps zone on the customer row: one step.")],
       [("mc", "Which shape suits PivotTables and the Data Model best?", ["The star schema", "The recording design",
                                                                       "One flat sheet", "A chain of lookups"], "A"),
        ("t", "In the SuperMart star, which table is the fact table?", "transactions", None, ("ttransactions",))])
    m.finish()


# =====================================================================================================
def m32(b, D):
    TX, P, C, DV, L, NT = D.TX, D.P, D.C, D.DV, D.L, D.NT
    m = ModuleSheet(b, "3.2 SQL with SQLite", "3.2  Introduction to SQL and SQLite",
                    "Tutor walk-through after Module 3.2: run each query in DB Browser for SQLite, then check it against the worksheet twin",
                    "3.2.1 - 3.2.15")
    m.dataset([TX_DS, LI_DS, ("tProducts / tCustomers / tDeliveries", "Data_ sheets (A1)", "Used in the WHERE, JOIN and DISTINCT examples."),
               ("ETEH_Week3_SQL_Examples.sql", "Folder Module_3.2_Files", "Every query on the slides; open it in DB Browser's Execute SQL tab.")])
    gross = f(TX.total_price.sum())
    tp(m, "3.2.1",
       [("order_lines (COUNT(*))", "=ROWS(tTransactions)", len(TX), "int", ""),
        ("gross_value (SUM(total_price))", "=SUM(tTransactions[total_price])", gross, N, "Same as the SQL result.")],
       [("n", "Write SELECT SUM(commission_amount) FROM transactions; What does it return?", "=SUM(tTransactions[commission_amount])",
         f(TX.commission_amount.sum()), N, "Total commission"),
        ("n", "SELECT AVG(total_price) FROM transactions; (round to the naira)", "=AVERAGE(tTransactions[total_price])", f(TX.total_price.mean()), N,
         "Average line value")],
       steps=["DB Browser › Execute SQL tab.", "Type the query; press F5 (or Ctrl+Enter) to run it.", "Read the result grid; compare with the twin below."],
       code=True)
    tp(m, "3.2.2",
       [("Tables in SuperMart_Online.db (rows)", "=ROWS(tTransactions)+ROWS(tCustomers)+ROWS(tProducts)+ROWS(tSellers)+ROWS(tDeliveries)+ROWS(tStates)",
         len(TX) + len(C) + len(P) + len(D.SE) + len(DV) + len(D.ST), "int", "One file, no server."),
        ("Mercyland 2023 admissions", "=ROWS(tAdm23)", len(D.A), "int", "Mercyland_Hospital.db, filtered to 2023.")],
       [("t", "Does SQLite need a database server running? (Yes / No)", "No", None, None, ("n",))],
       steps=["Find Module_3.2_Files › SuperMart_Online.db and Mercyland_Hospital.db.", "Each is one ordinary file: copy, email or back it up like a workbook.",
              "Open either in DB Browser; nothing to install on a server."])
    tp(m, "3.2.3",
       [("Rows any tool returns for SELECT COUNT(*) FROM transactions", "=ROWS(tTransactions)", len(TX), "int",
         "DB Browser, sqlite3 and Excel (ODBC) read the same file.")],
       [("n", "Run SELECT COUNT(*) FROM customers; in your tool. What do you get?", "=ROWS(tCustomers)", len(C), "int", "Customers")],
       steps=["DB Browser: point and click, best for learning.", "sqlite3 command line: sqlite3 SuperMart_Online.db, then type SQL.",
              "Excel: Data › Get Data › From Other Sources › From ODBC (3.3)."],
       do=[("Open SuperMart_Online.db in DB Browser and run SELECT COUNT(*) FROM customers;", "2,500")])
    dk(m, "3.2.4",
       [("Columns of transactions (Excel twin)", "=COLUMNS(tTransactions)", 15, "int", "DB Browser lists the same 15 columns."),
        ("Tables in the file", "=6", 6, "int", "transactions, customers, products, sellers, deliveries, nigeria_states.")],
       [("t", "What type does the Database Structure tab show for total_price?", "REAL"),
        ("t", "Which column is the primary key of customers?", "customer_id")],
       do=[("Open Database Read Only › SuperMart_Online.db › Database Structure tab › expand Tables.", "6 tables and 1 view."),
           ("Expand transactions and read the columns.", "transaction_id … order_date, each with its type.")])
    dk(m, "3.2.5",
       [("customers › state: Lagos (Excel twin)", '=COUNTIF(tCustomers[state],"Lagos")', int((C.state == "Lagos").sum()), "int", ""),
        ("transactions › payment_method: USSD", '=COUNTIF(tTransactions[payment_method],"USSD")', int((TX.payment_method == "USSD").sum()),
         "int", ""),
        ("transactions › order_status: Cancelled", '=COUNTIF(tTransactions[order_status],"Cancelled")',
         int((TX.order_status == "Cancelled").sum()), "int", "")],
       [("n", "In Browse Data, filter transactions › order_status to Returned. How many rows?",
         '=COUNTIF(tTransactions[order_status],"Returned")', int((TX.order_status == "Returned").sum()), "int", "Returned lines")])
    p4 = P.head(4)
    tp(m, "3.2.6",
       [("First product_id", "=INDEX(tProducts[product_id],1)", p4.product_id.iloc[0], "gen", "LIMIT 4 returns the first four rows."),
        ("Its name", "=INDEX(tProducts[product_name],1)", p4.product_name.iloc[0], "gen", ""),
        ("4th product's price", "=INDEX(tProducts[price],4)", f(p4.price.iloc[3]), N, "")],
       [("t", "Run the query. What is the product_name of the 3rd row?", p4.product_name.iloc[2], "=INDEX(tProducts[product_name],3)", "3rd product"),
        ("n", "SELECT price FROM products WHERE product_id = 'PROD00010'; What is it?",
         '=XLOOKUP("PROD00010",tProducts[product_id],tProducts[price])', f(P.set_index("product_id").price["PROD00010"]), N, "Price of PROD00010")],
       steps=["SELECT lists the columns, FROM names the table.", "Name columns rather than SELECT * so the result stays the same if the table changes.",
              "LIMIT keeps the preview small."], code=True)
    tp(m, "3.2.7",
       [("delivery_id IS NULL", "=COUNTBLANK(tTransactions[delivery_id])", int(TX.delivery_id.isna().sum()), "int", "NULL is a blank cell here."),
        ("delivery_id = NULL", "=0", 0, "int", "Never true in SQL: use IS NULL."),
        ("Cancelled lines", '=COUNTIF(tTransactions[order_status],"Cancelled")', int((TX.order_status == "Cancelled").sum()), "int",
         "The same 570: no delivery for cancelled orders.")],
       [("n", "SELECT COUNT(*) FROM transactions WHERE order_status = 'Returned';", '=COUNTIF(tTransactions[order_status],"Returned")',
         int((TX.order_status == "Returned").sum()), "int", "Returned lines"),
        ("n", "SELECT COUNT(*) FROM products WHERE category = 'Electronics' AND price > 500000;",
         '=COUNTIFS(tProducts[category],"Electronics",tProducts[price],">500000")', int(((P.category == "Electronics") & (P.price > 500000)).sum()),
         "int", "Electronics above ₦500k")],
       steps=["WHERE keeps rows where the condition is true.", "Text in single quotes: order_status = 'Returned'.",
              "Test for missing values with IS NULL / IS NOT NULL."], code=True)
    gp = C.membership_tier.isin(["Gold", "Platinum"])
    tp(m, "3.2.8",
       [("Gold or Platinum, South-West", '=COUNTIFS(tCustomers[membership_tier],"Gold",tCustomers[zone],"South-West")+'
                                         'COUNTIFS(tCustomers[membership_tier],"Platinum",tCustomers[zone],"South-West")',
         int((gp & (C.zone == "South-West")).sum()), "int", "Brackets: (Gold OR Platinum) AND South-West."),
        ("Without brackets", '=COUNTIF(tCustomers[membership_tier],"Gold")+COUNTIFS(tCustomers[membership_tier],"Platinum",tCustomers[zone],"South-West")',
         int(((C.membership_tier == "Gold") | ((C.membership_tier == "Platinum") & (C.zone == "South-West"))).sum()), "int",
         "AND binds first: every Gold customer slips in.")],
       [("n", "How many customers are NOT Bronze and live in Lagos?", '=COUNTIFS(tCustomers[membership_tier],"<>Bronze",tCustomers[state],"Lagos")',
         int(((C.membership_tier != "Bronze") & (C.state == "Lagos")).sum()), "int", "Lagos, not Bronze"),
        ("n", "Female customers who are Gold or Platinum?", '=COUNTIFS(tCustomers[gender],"Female",tCustomers[membership_tier],"Gold")+'
                                                         'COUNTIFS(tCustomers[gender],"Female",tCustomers[membership_tier],"Platinum")',
         int(((C.gender == "Female") & gp).sum()), "int", "Female Gold or Platinum")],
       steps=["AND: both true. OR: either true. NOT: reverses.", "AND is worked out before OR: always bracket OR groups.",
              "COUNTIFS is AND only, so an OR becomes two COUNTIFS added."], code=True)
    top = TX.sort_values("total_price", ascending=False)
    tp(m, "3.2.9",
       [("Largest line", "=LARGE(tTransactions[total_price],1)", f(top.total_price.iloc[0]), N, "ORDER BY total_price DESC, row 1."),
        ("Its order_id", "=XLOOKUP(LARGE(tTransactions[total_price],1),tTransactions[total_price],tTransactions[order_id])", top.order_id.iloc[0],
         "gen", ""),
        ("3rd largest", "=LARGE(tTransactions[total_price],3)", f(top.total_price.iloc[2]), N, "")],
       [("n", "ORDER BY total_price ASC LIMIT 1: what is the smallest line value?", "=SMALL(tTransactions[total_price],1)", f(TX.total_price.min()), N,
         "Smallest line"),
        ("n", "What is the 2nd largest line value?", "=LARGE(tTransactions[total_price],2)", f(top.total_price.iloc[1]), N, "2nd largest line")],
       steps=["ORDER BY column DESC = largest first; ASC (default) = smallest first.", "Sort on several columns: ORDER BY zone, total_price DESC.",
              "Without ORDER BY, row order is not guaranteed."], code=True)
    tp(m, "3.2.10",
       [("Rows without LIMIT", "=ROWS(tTransactions)", len(TX), "int", "SELECT * FROM transactions;"),
        ("Rows with LIMIT 10", "=MIN(10,ROWS(tTransactions))", 10, "int", "Preview only.")],
       [("n", "SELECT * FROM deliveries LIMIT 25; how many rows come back?", "=MIN(25,ROWS(tDeliveries))", 25, "int", "LIMIT 25"),
        ("n", "SELECT total_price FROM transactions ORDER BY total_price DESC LIMIT 1; what comes back?", "=MAX(tTransactions[total_price])",
         f(TX.total_price.max()), N, "Largest line value")],
       steps=["Add LIMIT n to preview a big table.", "Without ORDER BY, LIMIT returns the first stored rows, not the top ones.",
              "Use ORDER BY … DESC with LIMIT for a 'top n'."])
    cat = NT.groupby("category").total_price.agg(["size", "sum"]).sort_values("sum", ascending=False)
    tp(m, "3.2.11",
       [(f"{cat.index[0]}: lines", "=" + netn(category=cat.index[0]), int(cat["size"].iloc[0]), "int", "COUNT(*) for the group."),
        (f"{cat.index[0]}: revenue", "=" + net(category=cat.index[0]), f(cat["sum"].iloc[0]), N, "SUM(total_price)."),
        (f"{cat.index[1]}: revenue", "=" + net(category=cat.index[1]), f(cat["sum"].iloc[1]), N, "")],
       [("n", "Add GROUP BY on Food: what is Food's net revenue?", "=" + net(category="Food"), f(cat.loc["Food", "sum"]), N, "Food net revenue"),
        ("n", "How many net lines does Beauty have?", "=" + netn(category="Beauty"), int(cat.loc["Beauty", "size"]), "int", "Beauty net lines")],
       steps=["GROUP BY returns one row per group.", "Every selected column is either grouped or aggregated (COUNT, SUM, AVG).",
              "The twin: SUMIFS by category on tLines, Delivered + Completed."], code=True)
    pi = P.set_index("product_id")
    dk(m, "3.2.12",
       [(f"Line 1 ({TX.order_id[0]}): product name", "=XLOOKUP(INDEX(tTransactions[product_id],1),tProducts[product_id],tProducts[product_name])",
         pi.loc[TX.product_id[0], "product_name"], None, "The JOIN's work for one row, done by XLOOKUP."),
        ("Line 1: category", "=XLOOKUP(INDEX(tTransactions[product_id],1),tProducts[product_id],tProducts[category])",
         pi.loc[TX.product_id[0], "category"], None, "")],
       [("t", "Which category is the product on line 2 of transactions?", pi.loc[TX.product_id[1], "category"],
         "=XLOOKUP(INDEX(tTransactions[product_id],2),tProducts[product_id],tProducts[category])"),
        ("t", "Which column do transactions and products share for the JOIN?", "product_id")])
    sell = NT.groupby("seller_id").total_price.sum().sort_values(ascending=False)
    tp(m, "3.2.13",
       [("deliveries", "=ROWS(tDeliveries)", len(DV), "int", ""),
        ("couriers (COUNT DISTINCT)", "=COUNTA(UNIQUE(tDeliveries[courier_name]))", int(DV.courier_name.nunique()), "int", ""),
        ("states (COUNT DISTINCT)", "=COUNTA(UNIQUE(tDeliveries[state]))", int(DV.state.nunique()), "int", "")],
       [("n", "SELECT COUNT(DISTINCT zone) FROM deliveries;", "=COUNTA(UNIQUE(tDeliveries[zone]))", int(DV.zone.nunique()), "int", "Distinct zones"),
        ("n", "How many distinct customers placed at least one order? (COUNT(DISTINCT customer_id) FROM transactions)",
         "=COUNTA(UNIQUE(tTransactions[customer_id]))", int(TX.customer_id.nunique()), "int", "Distinct customers")],
       steps=["SELECT DISTINCT col returns each value once.", "COUNT(DISTINCT col) counts them.", "The twin: COUNTA(UNIQUE(...))."], code=True)
    zq = NT.groupby("customer_zone").total_price.agg(["size", "sum"]).sort_values("sum", ascending=False)
    dk(m, "3.2.14",
       [("South-West: orders (net lines)", "=" + netn(customer_zone="South-West"), int(zq.loc["South-West", "size"]), "int", "COUNT(*)."),
        ("South-West: net_revenue", "=" + net(customer_zone="South-West"), f(zq.loc["South-West", "sum"]), N, "SUM(total_price).")],
       [("n", "What is South-South's net_revenue in the result?", "=" + net(customer_zone="South-South"), f(zq.loc["South-South", "sum"]), N,
         "South-South net revenue"),
        ("t", "Which zone is 5th if you change LIMIT 4 to LIMIT 6?", zq.index[4])])
    st_ = TX.groupby("payment_method").size().sort_values(ascending=False)
    dk(m, "3.2.15",
       [("Order lines in total", "=ROWS(tTransactions)", len(TX), "int", "SELECT COUNT(*) FROM transactions;"),
        ("Cancelled lines", '=COUNTIF(tTransactions[order_status],"Cancelled")', int((TX.order_status == "Cancelled").sum()), "int", ""),
        (f"Top payment method ({st_.index[0]}) lines", f'=COUNTIF(tTransactions[payment_method],"{st_.index[0]}")', int(st_.iloc[0]), "int",
         "A PivotTable sorted largest first shows the same.")],
       [("n", "What is the total of total_price over all lines? (SELECT SUM(total_price) FROM transactions;)",
         "=SUM(tTransactions[total_price])", f(TX.total_price.sum()), N, "Sum of total_price")])
    m.finish()


# =====================================================================================================
def m33(b, D):
    TX, L, NT = D.TX, D.L, D.NT
    m = ModuleSheet(b, "3.3 ODBC Connections", "3.3  Connecting Excel to Databases with ODBC",
                    "Tutor walk-through after Module 3.3: install the driver, connect, import tables or SQL, refresh, troubleshoot, "
                    "the CSV route and a first PivotTable", "3.3.1 - 3.3.9")
    m.dataset([TX_DS, LI_DS, ("SQLite3 ODBC Driver", "ch-werner.de/sqliteodbc (64-bit for 64-bit Excel)", "The driver Excel needs to read .db files.")])
    tp(m, "3.3.1",
       [("Rows delivered through the connection", "=ROWS(tTransactions)", len(TX), "int", "Excel › ODBC driver › database file.")],
       [("t", "Which layer translates Excel's request into the database's own language? (Excel / driver / database)", "driver", None, None,
         ("odbc driver", "the driver"))],
       steps=["Excel (the app) asks for data.", "The ODBC driver translates the request for that database.", "The database returns rows."],
       do=[("Check Excel's bitness: File › Account › About Excel.", "'64-bit' or '32-bit' in the first line.")])
    tp(m, "3.3.2",
       [("Columns that arrived", "=COLUMNS(tTransactions)", 15, "int", "Proof the driver works.")],
       [("t", "64-bit Excel needs which driver bitness? (32-bit / 64-bit)", "64-bit", None, None, ("64", "64 bit"))],
       steps=["Download the SQLite3 ODBC Driver installer that matches Excel's bitness.", "Install it (admin rights may be needed).",
              "Open ODBC Data Sources (64-bit) › Drivers tab: 'SQLite3 ODBC Driver' is listed."],
       do=[("Open 'ODBC Data Sources (64-bit)' from the Start menu › Drivers tab.", "SQLite3 ODBC Driver appears with a version number.")])
    tp(m, "3.3.3",
       [("Rows of transactions loaded", "=ROWS(tTransactions)", len(TX), "int", "Navigator › transactions › Transform Data."),
        ("Dates after Power Query typing", "=COUNT(tTransactions[order_date])", len(TX), "int", "Text dates set to Date before loading.")],
       [("n", "Load the products table through ODBC. How many rows arrive?", "=ROWS(tProducts)", len(D.P), "int", "Products rows")],
       steps=["Data › Get Data › From Other Sources › From ODBC.", "Choose (None) for DSN, open Advanced options, paste the connection string.",
              "Navigator: tick transactions › Transform Data; set order_date to Date › Close & Load."],
       do=[("Connect to SuperMart_Online.db and load transactions as a table.", "A green table of 11,000 rows; Queries & Connections lists the query.")])
    tp(m, "3.3.4",
       [("Credentials stored in this workbook", "=0", 0, "int", "SQLite files have no password; server databases use Windows or database sign-in.")],
       [("t", "Where does Power Query keep the credentials you type? (in the workbook / on your PC)", "on your PC", None, None,
         ("pc", "my pc", "data source settings"))],
       steps=["Prefer Windows authentication on company servers.", "Never put a password in the connection string or SQL.",
              "Data › Get Data › Data Source Settings shows and clears saved credentials."])
    n25 = int(((NT.order_year == 2025)).sum())
    tp(m, "3.3.5",
       [("Whole table: rows that travel", "=ROWS(tTransactions)", len(TX), "int", ""),
        ("SQL query: 2025 net lines only", "=" + netn(order_year=2025), n25, "int", "WHERE in the SQL: the database filters before sending."),
        ("Share of the table", "=(" + netn(order_year=2025) + ")/ROWS(tTransactions)", n25 / len(TX), "pct", "")],
       [("n", "A query returns only Electronics net lines. How many rows travel?", "=" + netn(category="Electronics"), int((NT.category == "Electronics").sum()),
         "int", "Electronics net lines"),
        ("t", "Data_Lines holds a view imported through ODBC. Which view?", "v_order_lines", None, None, ())],
       steps=["From ODBC › Advanced options › SQL statement: paste a SELECT.", "The database runs the WHERE and GROUP BY; Excel receives the result.",
              "Import a whole table only when you need every row."])
    tp(m, "3.3.6",
       [("Rows now", "=ROWS(tTransactions)", len(TX), "int", "After a refresh, compare with the database's COUNT(*)."),
        ("Latest order date", "=MAX(tTransactions[order_date])", f((TX.order_date.max() - pd.Timestamp("1899-12-30")).days), "date",
         "A refresh brings later dates when the database grows.")],
       [("t", "Which button re-runs every query in the workbook? (Data tab)", "Refresh All", None, None, ("refresh all",))],
       steps=["Data › Refresh All, or right-click the table › Refresh.", "Query Properties: Refresh every n minutes / Refresh when opening the file.",
              "After refreshing, check the row count against the database."])
    year_in = 2024
    tp(m, "3.3.7",
       [("Lines in 2025 (right: compare dates as ISO text)", "=COUNTIF(tLines[order_year],2025)", int((L.order_year == 2025).sum()), "int",
         "WHERE order_date >= '2025-01-01' works on ISO text."),
        ("Lines matched by a dd/mm/yyyy text compare", "=0", 0, "int", "WHERE order_date >= '01/01/2025' compares text: wrong rows.")],
       [("t", "Error: 'Data source name not found and no default driver specified'. What is the usual cause? (driver bitness / wrong SQL)",
         "driver bitness", None, None, ("bitness", "32/64-bit driver", "wrong driver"))],
       steps=["'Data source name not found': driver missing or the wrong bitness.", "'unable to open database file': check the Database= path.",
              "Wrong numbers, no error: check date formats and filters in the SQL."])
    dk(m, "3.3.8",
       [("Data rows the CSV must load", "=ROWS(tTransactions)", len(TX), "int", "Check it after Close & Load."),
        ("Columns", "=COLUMNS(tTransactions)", 15, "int", "Column names come from the first line.")],
       [("t", "A CSV export is a snapshot. To get new orders into it you must … (refresh / export again)", "export again",
         None, ("export it again", "re-export"))],
       do=[("DB Browser › File › Export › Table(s) as CSV file › transactions › Save.", "SuperMart_Online_Transactions.csv is written."),
           ("Excel › Data › From Text/CSV › the file › Transform Data › Close & Load.", "A table of 11,000 rows.")])
    stt = TX.groupby("order_status").total_price.agg(["size", "sum"])
    dk(m, "3.3.9",
       [("Delivered lines", '=COUNTIF(tTransactions[order_status],"Delivered")', int(stt.loc["Delivered", "size"]), "int", "Count in the pivot."),
        ("Delivered: Sum of total_price", '=SUMIFS(tTransactions[total_price],tTransactions[order_status],"Delivered")',
         f(stt.loc["Delivered", "sum"]), N, "Sum in the pivot."),
        ("Grand Total", "=SUM(tTransactions[total_price])", f(TX.total_price.sum()), N, "Must equal SELECT SUM(total_price).")],
       [("n", "What is the Sum of total_price for Completed lines?", '=SUMIFS(tTransactions[total_price],tTransactions[order_status],"Completed")',
         f(stt.loc["Completed", "sum"]), N, "Completed total"),
        ("n", "How many lines are Returned?", '=COUNTIF(tTransactions[order_status],"Returned")', int(stt.loc["Returned", "size"]), "int",
         "Returned lines")],
       do=[("Click in tTransactions › Insert › PivotTable › New Worksheet.", "An empty pivot and its field list."),
           ("Rows: order_status; Values: total_price (Sum) and transaction_id (Count).", "Four statuses; Grand Total ₦1,394,713,700.")])
    m.finish()


# =====================================================================================================
def m34(b, D):
    TX, DV, C, SE, P, L = D.TX, D.DV, D.C, D.SE, D.P, D.L
    m = ModuleSheet(b, "3.4 Merge & Append", "3.4  Merging and Appending in Power Query",
                    "Tutor walk-through after Module 3.4: six join kinds with real row counts, fuzzy matching, expand or aggregate, the "
                    "Cartesian trap, appending files and cleaning join keys", "3.4.1 - 3.4.10")
    m.dataset([TX_DS, ("tDeliveries", "Sheet Data_Deliveries (A1)", "10,430 deliveries: the right-hand table in the join examples."),
               ("tMonthFiles / tZoneRaw", "On this sheet (3.4.8, 3.4.10)", "Small tables made for the exercises."),
               ("Module_3.4_Files", "Folder Module_3.4_Files", "The 4 SuperMart Online CSVs, the SuperMart_Monthly_Sales_2025 folder (12 CSVs) and "
                                                  "SuperMart_Sales_2025_DIRTY.csv for appending and key cleaning.")])
    has_del = TX.delivery_id.notna()
    tp(m, "3.4.1",
       [("Merge: transactions + deliveries (rows kept, left join)", "=ROWS(tTransactions)", len(TX), "int", "Merge adds columns."),
        ("Append: 12 monthly files (rows)", "=ROWS(tDash)", len(D.DS), "int", "Append adds rows: 3,312 FY2025 lines.")],
       [("t", "Stacking January's file under December's is a merge or an append?", "append", None, None, ("an append",)),
        ("t", "Adding the courier name to each order line is a merge or an append?", "merge", None, None, ("a merge",))],
       steps=["Merge: Home › Merge Queries; choose the second table and the key columns.", "Append: Home › Append Queries; choose the tables to stack.",
              "Ask: am I adding columns (merge) or rows (append)?"])
    inner_v = f(TX[has_del].total_price.sum())
    tp(m, "3.4.2",
       [("Inner join rows", "=COUNTA(tTransactions[delivery_id])", int(has_del.sum()), "int", "Only lines with a matching delivery."),
        ("Inner join value", '=SUMIF(tTransactions[delivery_id],"<>",tTransactions[total_price])', inner_v, N, ""),
        ("Lines dropped", "=ROWS(tTransactions)-COUNTA(tTransactions[delivery_id])", int((~has_del).sum()), "int", "The 570 cancellations.")],
       [("n", "What value do the dropped lines carry?", '=SUMIF(tTransactions[delivery_id],"",tTransactions[total_price])',
         f(TX[~has_del].total_price.sum()), N, "Value dropped by the inner join")],
       steps=["Merge Queries: transactions (top), deliveries (bottom), key delivery_id on both.", "Join Kind: Inner (only matching rows).",
              "Read the footer: 'The selection matches 10,430 of 11,000 rows'."], code=True)
    tp(m, "3.4.3",
       [("all_orders", "=ROWS(tTransactions)", len(TX), "int", "Left outer keeps every left row."),
        ("with_courier", "=COUNTA(tLines[courier_name])", int(L.courier_name.notna().sum()), "int", ""),
        ("courier_null", "=COUNTBLANK(tLines[courier_name])", int(L.courier_name.isna().sum()), "int", "null where no delivery matched.")],
       [("n", "How many order lines have a delivery_status of 'Delivered' after the left join?", '=COUNTIF(tLines[delivery_status],"Delivered")',
         int((L.delivery_status == "Delivered").sum()), "int", "delivery_status Delivered")],
       steps=["Same merge, Join Kind: Left Outer.", "Expand the new column: tick courier_name, delivery_status.",
              "Rows without a match show null: keep them, they are real orders."], code=True)
    tp(m, "3.4.4",
       [("Full outer rows", "=ROWS(tTransactions)+SUMPRODUCT(--(COUNTIF(tTransactions[delivery_id],tDeliveries[delivery_id])=0))",
         len(TX) + int((~DV.delivery_id.isin(TX.delivery_id)).sum()), "int", "Every row of both, matched where possible.")],
       [("n", "How many rows of a full outer join have no delivery? (left side only)", "=COUNTBLANK(tTransactions[delivery_id])",
         int((~has_del).sum()), "int", "Unmatched left rows")],
       steps=["Join Kind: Full Outer.", "Unmatched rows from either side carry null on the other side.",
              "Use it for reconciliation: what is in one system and not the other?"])
    canc = TX[~has_del].groupby("payment_status").total_price.agg(["size", "sum"])
    tp(m, "3.4.5",
       [("Left anti: lines with no delivery", "=COUNTBLANK(tTransactions[delivery_id])", int((~has_del).sum()), "int", ""),
        ("… Failed payments", '=COUNTIFS(tTransactions[delivery_id],"",tTransactions[payment_status],"Failed")', int(canc.loc["Failed", "size"]), "int", ""),
        ("… Refunded", '=COUNTIFS(tTransactions[delivery_id],"",tTransactions[payment_status],"Refunded")', int(canc.loc["Refunded", "size"]), "int", "")],
       [("n", "What value do the Refunded anti-join lines carry?", '=SUMIFS(tTransactions[total_price],tTransactions[delivery_id],"",tTransactions[payment_status],"Refunded")',
         f(canc.loc["Refunded", "sum"]), N, "Refunded, no delivery")],
       steps=["Join Kind: Left Anti returns left rows with no match.", "It is the fastest way to list exceptions.", "Group the result to explain it."], code=True)
    no_ord_c = int((~C.customer_id.isin(TX.customer_id)).sum())
    lines = TX.groupby("customer_id").size()
    tp(m, "3.4.6",
       [("Expand: rows after merging customers with transactions", "=ROWS(tTransactions)", len(TX), "int", "One row per order line."),
        ("Aggregate: rows (one per customer)", "=ROWS(tCustomers)", len(C), "int", "Count or Sum of the nested table."),
        ("Most lines for one customer", "=MAX(COUNTIF(tTransactions[customer_id],tCustomers[customer_id]))", int(lines.max()), "int", "")],
       [("n", "Aggregate (Sum of total_price) for CUST00985: what is it?", '=SUMIF(tTransactions[customer_id],"CUST00985",tTransactions[total_price])',
         f(TX[TX.customer_id == "CUST00985"].total_price.sum()), N, "CUST00985 total"),
        ("n", "Average order lines per customer who ordered?", "=ROWS(tTransactions)/COUNTA(UNIQUE(tTransactions[customer_id]))", f(len(TX) / TX.customer_id.nunique()),
         "dec1", "Lines per buyer")],
       steps=["After a merge, click the expand icon on the new column.", "Expand: one row per match (rows can multiply).",
              "Aggregate: one row kept; choose Sum, Count, Min, Max of the nested rows."])
    cart = int((TX.groupby("customer_id").size().reindex(DV.customer_id.unique()).fillna(0) *
                DV.groupby("customer_id").size()).sum())
    tp(m, "3.4.7",
       [("Left join on delivery_id (correct key)", "=ROWS(tTransactions)", len(TX), "int",
         f"Each line meets at most one delivery; the {int(TX.delivery_id.isna().sum())} cancelled lines keep a blank."),
        ("Join on customer_id (wrong key)", "=SUMPRODUCT(COUNTIF(tTransactions[customer_id],tDeliveries[customer_id]))", cart, "int",
         "Every line meets every delivery of the same customer.")],
       [("n", "How many times bigger is the wrong join than the transactions table? (1 decimal)",
         "=SUMPRODUCT(COUNTIF(tTransactions[customer_id],tDeliveries[customer_id]))/ROWS(tTransactions)", cart / len(TX), "dec1", "Blow-up factor")],
       steps=["Merge on a key that is unique on at least one side.", "Compare the row count after the merge with the left table.",
              "More rows than expected = a many-to-many (Cartesian) join."])
    mf = pd.DataFrame({"File": [M35.MFILES[i].name if hasattr(M35.MFILES[i], "name") else str(M35.MFILES[i]) for i in range(12)], "Rows": M35.MROWS})
    mf["File"] = mf.File.map(lambda s: str(s).replace("\\", "/").split("/")[-1])

    def month_table(mm):
        mm.h("tMonthFiles: Week2_Data_Files › SuperMart_Monthly_Sales_2025")
        mm.s.table(mf, "tMonthFiles", fmts={"Rows": "int"}, widths={"File": 34, "Rows": 9})
        mm.s.r += 1

    tp(m, "3.4.8",
       [("January + February rows", "=INDEX(tMonthFiles[Rows],1)+INDEX(tMonthFiles[Rows],2)", int(mf.Rows.iloc[0] + mf.Rows.iloc[1]), "int",
         "Append two: rows add up.")],
       [("n", "Append March and April. How many rows?", "=INDEX(tMonthFiles[Rows],3)+INDEX(tMonthFiles[Rows],4)", int(mf.Rows.iloc[2] + mf.Rows.iloc[3]),
         "int", "March + April")],
       steps=["Load January and February as queries (From Text/CSV › Transform).", "Home › Append Queries as New › Two tables.",
              "Check: rows = January + February."], extra=month_table)
    tp(m, "3.4.9",
       [("All 12 files", "=SUM(tMonthFiles[Rows])", int(mf.Rows.sum()), "int", "Append Queries › Three or more tables, or From Folder."),
        ("FY2025 lines in tDash", "=ROWS(tDash)", len(D.DS), "int", "Equal: nothing lost or doubled.")],
       [("n", "Which month has the most rows? Type its row count.", "=MAX(tMonthFiles[Rows])", int(mf.Rows.max()), "int", "Largest month"),
        ("n", "Rows in the second quarter (Apr-Jun)?", "=INDEX(tMonthFiles[Rows],4)+INDEX(tMonthFiles[Rows],5)+INDEX(tMonthFiles[Rows],6)",
         int(mf.Rows.iloc[3:6].sum()), "int", "Apr-Jun rows")],
       steps=["Data › Get Data › From File › From Folder › the monthly folder.", "Combine & Transform: one query appends every file.",
              "Next month, drop the new file in the folder and Refresh."], extra=None)
    zr = M35.ZRAW.value_counts().rename_axis("Zone_as_typed").reset_index(name="Rows")
    zr["Shown_as"] = zr.Zone_as_typed.map(lambda s: s.replace(" ", "·"))

    def zone_table(mm):
        mm.h("tZoneRaw: distinct Zone values in SuperMart_Sales_2025_DIRTY.csv (· marks a space)")
        mm.s.table(zr[["Zone_as_typed", "Shown_as", "Rows"]], "tZoneRaw", fmts={"Rows": "int"}, widths={"Zone_as_typed": 18, "Shown_as": 18})
        mm.s.r += 1

    tp(m, "3.4.10",
       [("Distinct values as typed", "=ROWS(tZoneRaw)", len(zr), "int", "Four real zones hidden behind stray spaces."),
        ("Rows that fail an exact match", "=SUMPRODUCT(tZoneRaw[Rows]*(TRIM(tZoneRaw[Zone_as_typed])<>tZoneRaw[Zone_as_typed]))", M35.Z_FAIL, "int",
         "Each would get null from the merge."),
        ("Distinct after TRIM", "=COUNTA(UNIQUE(TRIM(tZoneRaw[Zone_as_typed])))", 4, "int", "")],
       [("n", "How many rows have a leading space before 'South-West'?", '=SUMIF(tZoneRaw[Zone_as_typed]," South-West",tZoneRaw[Rows])',
         int(M35.ZRAW.eq(" South-West").sum()), "int", "Leading-space South-West"),
        ("n", "How many rows are clean already?", "=SUMPRODUCT(tZoneRaw[Rows]*(TRIM(tZoneRaw[Zone_as_typed])=tZoneRaw[Zone_as_typed]))",
         int(len(M35.ZRAW) - M35.Z_FAIL), "int", "Clean rows")],
       steps=["Before merging, select the key column › Transform › Format › Trim (and Clean).", "Match case too: Format › Capitalize Each Word, or Lowercase on both sides.",
              "Check the distinct count after cleaning."], extra=zone_table)
    m.finish()


# =====================================================================================================
def m35(b, D):
    TX, DD, L = D.TX, D.DD, D.L
    m = ModuleSheet(b, "3.5 Data Model & Star", "3.5  The Excel Data Model and Star Schema",
                    "Tutor walk-through after Module 3.5: load tables to the Data Model, relate them, add a date table, and see why "
                    "relationships beat lookup columns", "3.5.1 - 3.5.7")
    m.dataset([TX_DS, ("tProducts / tCustomers / tSellers", "Data_ sheets (A1)", "The dimensions."),
               ("tDimDate", "Sheet Data_DimDate (A1)", "One row per day 2020-2025: the date table.")])
    cat = D.NT.groupby("category").total_price.sum()
    tp(m, "3.5.1",
       [("Electronics net revenue (PivotTable from two related tables)", "=" + net(category="Electronics"), f(cat["Electronics"]), N,
         "category from tProducts, total_price from tTransactions.")],
       [("n", "Build the PivotTable (category on rows). What does Home show?", "=" + net(category="Home"), f(cat["Home"]), N, "Home net revenue")],
       steps=["Select tTransactions › Insert › PivotTable › tick 'Add this data to the Data Model'.", "Repeat for tProducts (Power Pivot › Add to Data Model).",
              "Relate them (3.5.2); the PivotTable field list shows both tables."],
       do=[("Insert a PivotTable from tTransactions with 'Add this data to the Data Model' ticked.", "The field list has an 'All' tab listing tables.")])
    tp(m, "3.5.2",
       [("product_id unique in tProducts (one side)", "=ROWS(tProducts)-COUNTA(UNIQUE(tProducts[product_id]))", 0, "int", "0 duplicates."),
        ("Lines whose product is missing (many side)", "=SUMPRODUCT(--(COUNTIF(tProducts[product_id],tTransactions[product_id])=0))", 0, "int", "")],
       [("t", "tProducts[product_id] to tTransactions[product_id] is which cardinality?", "one-to-many", None, None, ("1:*", "1 to many", "one to many")),
        ("n", "How many relationships connect tTransactions to tProducts, tCustomers, tSellers and tDimDate?", "=4", 4, "int", "Relationships")],
       steps=["Power Pivot › Diagram View.", "Drag tTransactions[product_id] onto tProducts[product_id].",
              "Repeat for customer_id, seller_id, and order_date › tDimDate[Date]."])
    tp(m, "3.5.3",
       [("Fact rows", "=ROWS(tTransactions)", len(TX), "int", "Many rows, keys and numbers."),
        ("Numeric fields in the fact", "=4", 4, "int", "quantity, unit_price, total_price, commission_amount.")],
       [("n", "Sum the fact's quantity column.", "=SUM(tTransactions[quantity])", int(TX.quantity.sum()), "int", "Total quantity")],
       steps=["Keep only keys, dates and numbers in the fact.", "Leave descriptions (names, categories) to the dimensions.",
              "One row per event at a stated grain: here, one order line."])
    tp(m, "3.5.4",
       [("Product categories", "=COUNTA(UNIQUE(tProducts[category]))", int(D.P.category.nunique()), "int", ""),
        ("Customer zones", "=COUNTA(UNIQUE(tCustomers[zone]))", int(D.C.zone.nunique()), "int", "")],
       [("n", "How many distinct subcategories does tProducts describe?", "=COUNTA(UNIQUE(tProducts[subcategory]))", int(D.P.subcategory.nunique()),
         "int", "Subcategories")],
       steps=["One row per member (product, customer, seller), with a unique key.", "Descriptive columns used to slice: category, zone, tier.",
              "Hide the key from report view once related (3.5.6)."])
    no_order = int((~DD.Date.isin(TX.order_date)).sum())
    tp(m, "3.5.5",
       [("Days in tDimDate", "=ROWS(tDimDate)", len(DD), "int", "Every day, none missing."),
        ("First date", "=MIN(tDimDate[Date])", f((DD.Date.min() - pd.Timestamp("1899-12-30")).days), "date", ""),
        ("Days with no order", "=SUMPRODUCT(--(COUNTIF(tTransactions[order_date],tDimDate[Date])=0))", no_order, "int",
         "Why the date table, not the order dates.")],
       [("n", "How many days does 2024 have in tDimDate?", "=COUNTIF(tDimDate[Year],2024)", int((DD.Year == 2024).sum()), "int", "Days in 2024"),
        ("n", "Are the dates unique? Type the duplicate count.", "=ROWS(tDimDate)-COUNTA(UNIQUE(tDimDate[Date]))", 0, "int", "Duplicate dates")],
       steps=["Power Pivot › Design › Date Table › New, or load tDimDate.", "Mark as Date Table, choosing the Date column.",
              "Relate tDimDate[Date] to tTransactions[order_date]; sort Month by Month_No."])
    tp(m, "3.5.6",
       [("Columns in tTransactions", "=COLUMNS(tTransactions)", 15, "int", "Hide the key columns so readers see only useful fields."),
        ("Key columns to hide", "=5", 5, "int", "customer_id, product_id, seller_id, delivery_id, order_id.")],
       [("t", "Month names sort Apr, Aug, Dec… How do you fix it? (Sort by Column …)", "Month_No", None, None, ("sort by month_no", "by month_no"))],
       steps=["In Power Pivot, right-click a key column › Hide from Client Tools.", "Select Month › Sort by Column › Month_No.",
              "Name and format the value fields in the PivotTable (3.6.19)."])
    tp(m, "3.5.7",
       [("Lookup columns needed without relationships", "=ROWS(tTransactions)*2", len(TX) * 2, "int",
         "Category and zone on 11,000 rows = 22,000 XLOOKUP cells."),
        ("With relationships", "=0", 0, "int", "The model looks them up when needed.")],
       [("t", "What does XLOOKUP('PROD00575', tProducts[product_id], tProducts[category]) return?",
         D.P.set_index("product_id").category["PROD00575"], '=XLOOKUP("PROD00575",tProducts[product_id],tProducts[category])', "Category of PROD00575")],
       steps=["A lookup column copies data into the fact: more size, more to refresh, more to break.",
              "A relationship stores nothing extra and works in both directions for filtering.", "Use the model for anything beyond a one-off check."])
    m.finish()
