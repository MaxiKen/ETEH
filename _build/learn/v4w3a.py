"""Edition 4 · Week 3 · Modules 3.1 Database Fundamentals and 3.2 Introduction to SQL and SQLite.

Students explore SuperMart_Online.db in DB Browser for SQLite (Module_3.2_Files). Every number a query returns has a live
twin on the data sheets (tTransactions, tCustomers, tProducts, tSellers, tDeliveries, tStates, tLines), so the worked examples
and the Solutions sheet confirm it with Week 1-2 formulas.
"""
from __future__ import annotations

import pandas as pd

from v4w3k import CU, DV, L, N, P, SE, STS, TX, X, NETX, practical, q, slide

pi = P.set_index("product_id")
ci = CU.set_index("customer_id")
si = SE.set_index("seller_id")
D = pd.Timestamp


def m31(m, k):
    lines = TX.customer_id.value_counts()

    # 3.1.1
    slide(m, "3.1.1")
    practical(m, "Open the database and count its tables", [
        "Install DB Browser for SQLite (free, sqlitebrowser.org) and open it.",
        "File › Open Database Read Only › Week_3 › Module_3.2_Files › SuperMart_Online.db.",
        "Database Structure tab: count the tables (6) and the view (1).",
        "In Excel, each table you will use is already on a Data_ sheet. ROWS counts its records (worked example)."])
    m.worked([("Order lines (transactions)", "=ROWS(tTransactions)", len(TX), "int", "the largest table"),
              ("Customers", "=ROWS(tCustomers)", len(CU), "int", "")], label="Worked example: how big is each table?")
    m.num("Same steps: how many deliveries does the database hold?", len(DV), "ROWS of the table.", formula="=ROWS(tDeliveries)",
          data="tDeliveries")
    m.num("Same steps: how many sellers?", len(SE), "ROWS of the table.", formula="=ROWS(tSellers)", data="tSellers")
    m.num("Same steps: how many products?", len(P), "ROWS of the table.", formula="=ROWS(tProducts)", data="tProducts")
    m.num("Same steps: how many states are in the nigeria_states table?", len(STS), "ROWS of the table.", formula="=ROWS(tStates)",
          data="tStates")
    m.num("How many tables does SuperMart_Online.db hold (Database Structure › Tables)?", 6, "transactions, customers, products, "
          "sellers, deliveries, nigeria_states.", data="f32_smo")
    m.mc("You try to save an order for a product that does not exist. What does a database do?",
         ["Refuses it", "Saves it and warns nobody", "Turns it into text", "Deletes the product table"], "A", "It enforces its rules.")
    m.tf("A spreadsheet checks every entry against rules the way a database does.", False, "A sheet accepts anything you type.")

    # 3.1.2
    slide(m, "3.1.2")
    practical(m, "Find the fields and the grain", [
        "Open Data_Customers: row 1 holds the field names; every row below is one record (one customer).",
        "Click any cell and read its field name above it.",
        "In DB Browser, Database Structure › customers lists 16 fields with their types (the Data_ sheet shows 12 of them)."])
    m.worked([("Fields on Data_Transactions", "=COLUMNS(tTransactions)", TX.shape[1], "int", "all 15 fields"),
              ("Cells = rows × fields", "=ROWS(tTransactions)*COLUMNS(tTransactions)", TX.size, "int", "")],
             label="Worked example: fields and records")
    m.num("Same steps: how many fields are on Data_Products?", P.shape[1], "COLUMNS of the table.", formula="=COLUMNS(tProducts)",
          data="tProducts")
    m.num("Same steps: how many fields does tStates have?", STS.shape[1], "state and zone.", formula="=COLUMNS(tStates)", data="tStates")
    m.num("Same steps: cells in tCustomers (rows × fields).", CU.size, "Multiply.", formula="=ROWS(tCustomers)*COLUMNS(tCustomers)",
          data="tCustomers")
    m.short("Which field of tTransactions holds the date of the order?", "order_date", "Read the header row.", alts=("order date",),
            data="tTransactions")
    m.pick("What is the grain of tDeliveries (what one row means)?", ["One shipment", "One customer", "One product", "One day"],
           "One shipment", "One delivery per row.", data="tDeliveries")
    m.tf("Putting customer rows and order rows in the same table is good design.", False, "Never mix grains.")

    # 3.1.3
    slide(m, "3.1.3")
    practical(m, "Is the key unique?", [
        "DB Browser › Execute SQL › paste the query above › Ctrl+Enter: rows_ = distinct_ids means no duplicates.",
        "In Excel, COUNTIF of one key value must be 1: a key identifies exactly one record.",
        "A name is not a key: COUNTIF on a last name returns many rows (worked example)."])
    ln = CU.last_name.value_counts()
    m.worked([("How many rows hold TRX000001?", '=COUNTIF(tTransactions[transaction_id],"TRX000001")', 1, "int", "exactly one: a key"),
              ("How many customers are called Okafor?", '=COUNTIF(tCustomers[last_name],"Okafor")', int(ln["Okafor"]), "int",
               "a name is NOT a key")], label="Worked example: key versus name")
    m.num("Same steps: rows holding CUST00985 in tCustomers.", 1, "One customer, one row.", formula='=COUNTIF(tCustomers[customer_id],"CUST00985")',
          data="tCustomers")
    m.num("Same steps: rows holding SELL0019 in tSellers.", 1, "One seller, one row.", formula='=COUNTIF(tSellers[seller_id],"SELL0019")',
          data="tSellers")
    m.num("Same steps: customers with the last name Danjuma.", int(ln["Danjuma"]), "Many: names repeat.",
          formula='=COUNTIF(tCustomers[last_name],"Danjuma")', data="tCustomers")
    m.num("Same steps on a foreign key: rows of tTransactions holding CUST00985.", int(lines["CUST00985"]), "A customer has many order lines.",
          formula='=COUNTIF(tTransactions[customer_id],"CUST00985")', data="tTransactions")
    m.pick("Which column is the primary key of customers?", ["customer_id", "last_name", "state", "membership_tier"], "customer_id",
           "Unique and never empty.")
    m.mc("You insert a second row with transaction_id TRX000001. What happens?", ["UNIQUE constraint failed", "It is saved",
                                                                                  "The first row is deleted", "Excel opens"], "A",
         "The key refuses duplicates.")

    # 3.1.4
    slide(m, "3.1.4")
    practical(m, "Follow a foreign key", [
        "Data_Transactions: row 2 has product_id PROD00575.",
        "Find PROD00575 in Data_Products (Ctrl+F): its name is Dashboard Polish.",
        "Do it with a formula: INDEX + MATCH looks the key up in the products table (worked example)."])
    m.worked([("Does PROD00575 exist in products?", '=COUNTIF(tProducts[product_id],"PROD00575")', 1, "int", "1 = the link is valid"),
              ("Its product name", '=INDEX(tProducts[product_name],MATCH("PROD00575",tProducts[product_id],0))',
               pi.loc["PROD00575", "product_name"], "gen", "following the foreign key")], label="Worked example: one foreign key")
    for pid in ["PROD00018", "PROD00002"]:
        m.short(f"Same steps: the product name of {pid}.", pi.loc[pid, "product_name"], "INDEX + MATCH on product_id.", data="tProducts")
    m.num("Same steps: does product 'NOPE' exist? Use COUNTIF.", 0, "0: an order for it would be refused.",
          formula='=COUNTIF(tProducts[product_id],"NOPE")', data="tProducts")
    m.short("Same steps on sellers: store_name of SELL0194.", si.loc["SELL0194", "store_name"], "INDEX + MATCH on seller_id.", data="tSellers")
    m.num("How many order lines point at PROD00575?", int((TX.product_id == "PROD00575").sum()), "COUNTIF on the foreign key.",
          formula='=COUNTIF(tTransactions[product_id],"PROD00575")', data="tTransactions")
    m.pick("transactions.product_id must match which column?", ["products.product_id", "products.product_name", "sellers.seller_id",
                                                               "customers.customer_id"], "products.product_id", "The primary key it points to.")

    # 3.1.5
    slide(m, "3.1.5")
    practical(m, "Count the repeated copies", [
        "The view v_order_lines (Data_Lines) repeats the customer's tier and zone on every order line.",
        "Count CUST00985's order lines: a flat file repeats her details that many times.",
        "Flat cells = lines × details; relational cells = customers × details (worked example)."])
    m.worked([("Flat: customer cells (4 details × 11,000 lines)", "=11000*4", 44000, "int", ""),
              ("Relational: customer cells (4 × 2,500)", "=2500*4", 10000, "int", ""),
              ("Repeated copies", "=11000*4-2500*4", 34000, "int", "")], label="Worked example: flat versus relational")
    for cid in ["CUST01067", "CUST00689"]:
        m.num(f"Same steps: how many order lines does {cid} have (copies of her details in a flat file)?", int(lines[cid]),
              "COUNTIF on customer_id.", formula=f'=COUNTIF(tTransactions[customer_id],"{cid}")', data="tTransactions")
    m.num("Same steps with 6 customer details instead of 4: flat customer cells for 11,000 lines.", 66000, "=11000*6.", formula="=11000*6")
    m.num("Same steps: relational customer cells with 6 details for 2,500 customers.", 15000, "=2500*6.", formula="=2500*6")
    m.num("How many rows change in the relational design when CUST00985 moves?", 1, "One row in customers.")
    m.tf("In a flat file it is easy to change a repeated fact in some rows and miss others.", True, "That is the danger.")

    # 3.1.6
    slide(m, "3.1.6")
    practical(m, "One fact, one place", [
        "Find CUST00985 on Data_Customers: her state is stored once.",
        "Look it up from a key with VLOOKUP (state is column 6 of tCustomers).",
        "Every order line points to that one row through customer_id."])
    m.worked([("State of CUST00985", '=VLOOKUP("CUST00985",tCustomers,6,FALSE)', ci.loc["CUST00985", "state"], "gen", "stored once"),
              ("Her tier", '=VLOOKUP("CUST00985",tCustomers,8,FALSE)', ci.loc["CUST00985", "membership_tier"], "gen", "")],
             label="Worked example: one row per customer")
    for cid, col, nm in [("CUST00001", 6, "state"), ("CUST00002", 8, "membership_tier"), ("CUST01067", 7, "zone")]:
        m.short(f"Same steps: the {nm} of customer {cid}, with VLOOKUP column {col}.", str(ci.loc[cid, nm]), "VLOOKUP exact match.", data="tCustomers")
    m.mc("Which design refuses a wrong value through types, keys and links?", ["Relational tables", "One big sheet", "A PDF",
                                                                                "A photo of the sheet"], "A", "Rules are enforced.")
    m.yn("Does relational design make analysis in Excel harder?", "No", "The linked tables come into Excel and work together (3.3 to 3.5).")

    # 3.1.7
    slide(m, "3.1.7")
    practical(m, "Grow the business on paper", [
        "Relational customer cells = 2,500 customers × 4 details + 1 customer_id per order line.",
        "Flat customer cells = order lines × 4.",
        "Compare the order lines with Excel's row limit, 1,048,576."])
    m.worked([("Relational cells at 11,000 lines", "=2500*4+11000", 21000, "int", ""),
              ("Flat cells at 1,000,000 lines", "=1000000*4", 4000000, "int", "")], label="Worked example: as the rows grow")
    m.num("Same steps: relational customer cells at 100,000 order lines.", 110000, "=2500*4+100000.", formula="=2500*4+100000")
    m.num("Same steps: flat customer cells at 100,000 order lines.", 400000, "=100000*4.", formula="=100000*4")
    m.num("Same steps: relational customer cells at 5,000,000 lines.", 5010000, "=2500*4+5000000.", formula="=2500*4+5000000")
    m.num("How many rows over Excel's limit is 5,000,000?", 5000000 - 1048576, "=5000000-1048576.", formula="=5000000-1048576")
    m.mc("A business expects 5 million order lines a year. Where should the data live?",
         ["In a database, analysed in Excel through a connection", "In one Excel sheet", "In five Excel sheets", "In a PDF"], "A",
         "Beyond Excel's row limit.")

    # 3.1.8
    slide(m, "3.1.8")
    practical(m, "Walk the links", [
        "Row 2 of Data_Transactions: seller_id SELL0194.",
        "Look SELL0194 up in tSellers to get the store name.",
        "Do the same for customer_id → tCustomers, product_id → tProducts."])
    s1 = TX.seller_id.iloc[0]
    m.worked([("Seller of the first order line", "=INDEX(tTransactions[seller_id],1)", s1, "gen", ""),
              ("Its store name", "=INDEX(tSellers[store_name],MATCH(INDEX(tTransactions[seller_id],1),tSellers[seller_id],0))",
               si.loc[s1, "store_name"], "gen", "one foreign key followed")], label="Worked example: one line, its seller")
    p2 = TX.product_id.iloc[1]
    m.short("Same steps: the product name of the 2nd order line (follow product_id).", pi.loc[p2, "product_name"],
            "INDEX the 2nd product_id, then MATCH it in tProducts.", data="tTransactions")
    c3 = TX.customer_id.iloc[2]
    m.short("Same steps: the state of the customer on the 3rd order line.", ci.loc[c3, "state"], "Follow customer_id to tCustomers.",
            data="tTransactions")
    m.num("How many foreign keys does transactions have?", 4, "customer_id, product_id, seller_id, delivery_id.")
    m.pick("Which table does seller_id in products point to?", ["sellers", "customers", "deliveries", "nigeria_states"], "sellers", "Its own table.")
    m.pick("What is one row of deliveries?", ["One shipment", "One order line", "One state", "One store"], "One shipment", "Grain.")

    # 3.1.9
    slide(m, "3.1.9")
    practical(m, "Check the types", [
        "DB Browser › Execute SQL › run the typeof() query: integer, real, text.",
        "In Excel, COUNT counts only numbers: if it equals the rows, the column is numeric.",
        "MIN of quantity proves the CHECK (quantity > 0) rule (worked example)."])
    m.worked([("Numeric quantity cells", "=COUNT(tTransactions[quantity])", len(TX), "int", "INTEGER"),
              ("Smallest quantity", "=MIN(tTransactions[quantity])", int(TX.quantity.min()), "int", "CHECK quantity > 0 holds")],
             label="Worked example: types and rules")
    m.num("Same steps: the largest quantity on one line.", int(TX.quantity.max()), "MAX.", formula="=MAX(tTransactions[quantity])", data="tTransactions")
    m.num("Same steps: numeric total_price cells.", len(TX), "REAL: every cell is a number.", formula="=COUNT(tTransactions[total_price])",
          data="tTransactions")
    m.num("Same steps: the lowest product price.", int(P.price.min()), "MIN of price.", fmt=N, formula="=MIN(tProducts[price])", data="tProducts")
    m.pick("SQLite stores order_date as which type?", ["text", "integer", "real"], "text", "ISO text yyyy-mm-dd.")
    m.mc("Money stored as text. What goes wrong?", ["It cannot be summed", "It sorts faster", "It uses less space", "Nothing"], "A",
         "Give every column the right type.")

    # 3.1.10
    slide(m, "3.1.10")
    zl = L.customer_zone.value_counts()
    practical(m, "Query the view", [
        "DB Browser › Database Structure › Views › v_order_lines: right-click › Copy Create statement to read its SQL.",
        "Execute SQL: run the GROUP BY query above.",
        "In Excel, Data_Lines is the view imported: COUNTIF on customer_zone gives the same counts."])
    m.worked([(f"{zl.index[0]} lines in the view", f'=COUNTIF(tLines[customer_zone],"{zl.index[0]}")', int(zl.iloc[0]), "int", ""),
              ("All lines in the view", "=ROWS(tLines)", len(L), "int", "the view adds columns, not rows")],
             label="Worked example: the view in Excel")
    for z in ["South-South", "North-East", "North-West"]:
        m.num(f"Same steps: {z} lines.", int(zl[z]), "COUNTIF on customer_zone.", formula=f'=COUNTIF(tLines[customer_zone],"{z}")', data="tLines")
    m.yn("Does a view store its own copy of the data?", "No", "It runs its query each time.")
    m.num("How many more columns does tLines have than tTransactions?", L.shape[1] - TX.shape[1], "COLUMNS minus COLUMNS.",
          formula="=COLUMNS(tLines)-COLUMNS(tTransactions)", data="tLines")

    # 3.1.11
    slide(m, "3.1.11")
    sz = STS.zone.value_counts()
    practical(m, "Count the steps from an order to its zone", [
        "Recording design: transactions → customers (state) → nigeria_states (zone): two steps.",
        "Star: the zone sits on the customer dimension, one step from the facts.",
        "tStates lists the states in each zone (worked example)."])
    m.worked([("States in the South-West", '=COUNTIF(tStates[zone],"South-West")', int(sz["South-West"]), "int", "")],
             label="Worked example: the lookup chain's last table")
    for z in ["North-Central", "South-East"]:
        m.num(f"Same steps: states in the {z}.", int(sz[z]), "COUNTIF on zone.", formula=f'=COUNTIF(tStates[zone],"{z}")', data="tStates")
    m.pick("Which shape suits PivotTables best?", ["Star schema", "Recording design", "One flat PDF"], "Star schema", "One step from facts.")
    m.pick("Which shape suits taking orders?", ["Recording design", "Star schema"], "Recording design", "Each fact stored once.")
    m.num("How many dimension tables surround the fact in the star on the slide?", 5, "customers, products, sellers, deliveries, DimDate.")


def m32(m, k):
    gross = int(TX.total_price.sum())

    # 3.2.1
    slide(m, "3.2.1", code_label="SQL · SuperMart_Online.db")
    practical(m, "Run your first query", [
        "DB Browser › Open Database Read Only › SuperMart_Online.db › Execute SQL tab.",
        "Type the query above › Ctrl+Enter (or F5). Read the result grid.",
        "Check it in Excel: SUM of total_price on tTransactions (worked example)."])
    m.worked([("gross_value", "=SUM(tTransactions[total_price])", gross, N, "same as SUM(total_price) in SQL")],
             label="Worked example: the SQL answer, checked in Excel")
    m.num("Same steps: SELECT SUM(quantity) FROM transactions; What does it return?", int(TX.quantity.sum()), "SUM of quantity.",
          formula="=SUM(tTransactions[quantity])", data="f32_smo")
    m.num("Same steps: SELECT SUM(commission_amount) FROM transactions;", round(float(TX.commission_amount.sum()), 2), "SUM of commission (2 decimals: ₦143,638,048.75).",
          fmt="dec2", formula="=SUM(tTransactions[commission_amount])", data="f32_smo")
    m.num("Same steps: SELECT COUNT(*) FROM customers;", len(CU), "Rows.", formula="=COUNTA(tCustomers[last_name])", data="f32_smo")
    m.pick("Which SQL statement only reads data?", ["SELECT", "UPDATE", "DELETE", "INSERT"], "SELECT", "Never changes data.")
    m.tf("SQL is declarative: you say what you want, not how to get it.", True, "The database plans the work.")

    # 3.2.2
    slide(m, "3.2.2")
    practical(m, "Look at the files", [
        "Open Week_3 › Module_3.2_Files in File Explorer. Each .db file is a whole database.",
        "Right-click › Properties to see its size.",
        "Open Mercyland_Hospital.db in DB Browser too: Database Structure › admissions."])
    m.worked([("Size ratio of the two databases", "=18.9/5.4", 18.9 / 5.4, "dec1", "Mercyland is 3.5 times bigger")],
             label="Worked example: compare the two files")
    m.num("How many rows does the Mercyland admissions table hold? (SELECT COUNT(*) FROM admissions;)", 58856, "From the slide / DB Browser.",
          data="f32_mercy")
    m.num("Same steps: how many times more rows does admissions hold than transactions?", 58856 / 11000, "=58856/11000.",
          fmt="dec1", formula="=58856/11000")
    m.mc("How do you copy a SQLite database?", ["Copy the .db file", "Export every table", "Install a server", "Ask for a login"], "A",
         "One file holds it all.")
    m.tf("SQLite has user logins and permissions.", False, "Protect the file itself.")
    m.pick("What is SQLite called because nothing runs in the background?", ["Serverless", "Cloud-based", "Online", "Licensed"],
           "Serverless", "Self-contained.")

    # 3.2.3
    slide(m, "3.2.3")
    m.worked([("Rows returned by SELECT * FROM customers LIMIT 5", "(row count below the result grid)", 5, "int", "")],
             label="Worked example: read the row count")
    m.num("Same steps: rows returned by SELECT * FROM products LIMIT 12;", 12, "LIMIT caps the rows.", data="f32_smo")
    m.pick("Which key runs the query in DB Browser?", ["Ctrl+Enter", "Ctrl+S", "F2", "Alt+F4"], "Ctrl+Enter", "Or F5.")
    m.pick("Which tool is fast and scriptable?", ["sqlite3 command line", "DB Browser for SQLite", "Excel via ODBC"],
           "sqlite3 command line", "Repeat jobs.")
    m.pick("Which tool lands results in Excel?", ["Excel via ODBC", "DB Browser for SQLite", "sqlite3 command line"], "Excel via ODBC", "Module 3.3.")
    m.tf("Edits in Browse Data are saved only when you click Write Changes.", True, "Open read-only to explore.")

    # 3.2.4
    slide(m, "3.2.4")
    m.worked([("Columns of sellers on Data_Sellers", "=COLUMNS(tSellers)", SE.shape[1], "int", "the sheet shows 10 of its columns")],
             label="Worked example: count the columns")
    m.num("Database Structure › expand deliveries: the Data_ sheet shows how many of its columns? Use COLUMNS.", DV.shape[1],
          "COLUMNS of tDeliveries.", formula="=COLUMNS(tDeliveries)", data="tDeliveries")
    m.pick("What type is total_price?", ["REAL", "TEXT", "INTEGER", "DATE"], "REAL", "Money with decimals.")
    m.pick("What type is quantity?", ["INTEGER", "REAL", "TEXT"], "INTEGER", "Whole items.")
    m.pick("customer_id in transactions is a …", ["Foreign key to customers", "Primary key", "Date", "Number"], "Foreign key to customers", "It points.")
    m.tf("Opening the file read-only means nothing can be changed by accident.", True, "Safe exploring.")

    # 3.2.5
    slide(m, "3.2.5")
    practical(m, "Filter in Browse Data, then check", [
        "Browse Data › Table: customers › type Lagos in the filter box above state: read the row count at the bottom.",
        "Write the same question in Execute SQL: SELECT COUNT(*) FROM customers WHERE state = 'Lagos';",
        "Check in Excel with COUNTIF (worked example)."])
    f1, v1 = X("COUNTIFS", "tCustomers", [("state", "Lagos")])
    m.worked([("customers › state: Lagos", f1, v1, "int", "same number three ways")], label="Worked example: Browse Data = SQL = Excel")
    q(m, "Same steps: customers › state: Abia.", "COUNTIFS", "tCustomers", [("state", "Abia")], "Filter box or WHERE.")
    q(m, "Same steps: transactions › payment_method: USSD.", "COUNTIFS", "tTransactions", [("payment_method", "USSD")], "764 on the slide.")
    q(m, "Same steps: transactions › order_status: Returned.", "COUNTIFS", "tTransactions", [("order_status", "Returned")], "Filter.")
    q(m, "Same steps: products › category: Health.", "COUNTIFS", "tProducts", [("category", "Health")], "Filter.")
    q(m, "Same steps: sellers › account_status: Suspended.", "COUNTIFS", "tSellers", [("account_status", "Suspended")], "Filter.")
    m.pick("Browse Data or Execute SQL: which gives an answer you can repeat and share?", ["Execute SQL", "Browse Data"], "Execute SQL",
           "A saved query.")

    # 3.2.6
    slide(m, "3.2.6")
    practical(m, "SELECT a few columns", [
        "Execute SQL: run the query above. Four rows, four columns.",
        "Change LIMIT 4 to LIMIT 10 and run again.",
        "Check a row in Excel: INDEX on tProducts (worked example)."])
    m.worked([("4th product's name", "=INDEX(tProducts[product_name],4)", P.product_name.iloc[3], "gen", ""),
              ("4th product's price", "=INDEX(tProducts[price],4)", int(P.price.iloc[3]), N, "")], label="Worked example: one row of the result")
    m.short("Same steps: SELECT product_name FROM products LIMIT 5; the 5th name.", P.product_name.iloc[4], "INDEX(…,5).", data="f32_smo")
    m.num("Same steps: SELECT price FROM products LIMIT 6; the 6th price.", int(P.price.iloc[5]), "INDEX(…,6).", fmt=N,
          formula="=INDEX(tProducts[price],6)", data="f32_smo")
    m.short("Same steps: SELECT store_name FROM sellers LIMIT 1;", SE.store_name.iloc[0], "The first stored row.", data="f32_smo")
    m.pick("What does SELECT * return?", ["Every column", "Every row only", "Nothing", "Column names only"], "Every column", "All columns.")
    m.tf("Saved queries should name their columns rather than use SELECT *.", True, "Clear and stable.")

    # 3.2.7
    slide(m, "3.2.7")
    practical(m, "Filter rows with WHERE", [
        "Run the USSD query above.",
        "Change the condition: WHERE delivery_id IS NULL, then WHERE order_date LIKE '2025%'.",
        "Check each in Excel with COUNTIFS (worked example)."])
    f2, v2 = X("COUNTIFS", "tTransactions", [("order_date", ">=", D(2025, 1, 1)), ("order_date", "<=", D(2025, 12, 31))])
    m.worked([("WHERE delivery_id IS NULL", "=COUNTBLANK(tTransactions[delivery_id])", int(TX.delivery_id.isna().sum()), "int", "blank = NULL"),
              ("WHERE order_date LIKE '2025%'", f2, v2, "int", "dates in 2025")], label="Worked example: three WHERE conditions")
    q(m, "Same steps: WHERE payment_method = 'Card'.", "COUNTIFS", "tTransactions", [("payment_method", "Card")], "COUNTIFS.")
    q(m, "Same steps: WHERE order_date LIKE '2023%'.", "COUNTIFS", "tTransactions", [("order_date", ">=", D(2023, 1, 1)), ("order_date", "<=", D(2023, 12, 31))],
      "Dates in 2023.")
    q(m, "Same steps: WHERE quantity >= 5.", "COUNTIFS", "tTransactions", [("quantity", ">=", 5)], "\">=5\".")
    q(m, "Same steps: WHERE total_price > 1000000.", "COUNTIFS", "tTransactions", [("total_price", ">", 1000000)], "\">1000000\".")
    m.pick("Which condition finds missing values?", ["IS NULL", "= NULL", "= ''", "IS ZERO"], "IS NULL", "= NULL never matches.")
    m.tf("Text in a WHERE condition goes in single quotes.", True, "'USSD'.")

    # 3.2.8
    slide(m, "3.2.8")
    practical(m, "Brackets change the answer", [
        "Run the query above (with brackets): Gold or Platinum customers in the South-West.",
        "Remove the brackets and run again: a different, wrong number, and no error.",
        "Check in Excel: one COUNTIFS per tier, added (worked example)."])
    a_, b_ = (CU.membership_tier.eq("Gold") & CU.zone.eq("South-West")).sum(), (CU.membership_tier.eq("Platinum") & CU.zone.eq("South-West")).sum()
    m.worked([("(Gold OR Platinum) AND South-West",
               '=COUNTIFS(tCustomers[membership_tier],"Gold",tCustomers[zone],"South-West")+COUNTIFS(tCustomers[membership_tier],"Platinum",tCustomers[zone],"South-West")',
               int(a_ + b_), "int", "OR = add two COUNTIFS")], label="Worked example: AND / OR in Excel")
    for tiers, z in [(("Gold", "Platinum"), "South-South"), (("Silver", "Bronze"), "North-Central")]:
        v = int((CU.membership_tier.isin(tiers) & CU.zone.eq(z)).sum())
        m.num(f"Same steps: ({tiers[0]} OR {tiers[1]}) AND zone = '{z}'.", v, "Two COUNTIFS added.",
              formula=f'=COUNTIFS(tCustomers[membership_tier],"{tiers[0]}",tCustomers[zone],"{z}")+COUNTIFS(tCustomers[membership_tier],"{tiers[1]}",tCustomers[zone],"{z}")',
              data="tCustomers")
    q(m, "Same steps with AND only: Platinum AND South-East.", "COUNTIFS", "tCustomers", [("membership_tier", "Platinum"), ("zone", "South-East")], "Two criteria.")
    q(m, "NOT: customers whose zone is NOT 'South-West' (use \"<>South-West\").", "COUNTIFS", "tCustomers", [("zone", "<>", "South-West")], "\"<>\" means not.")
    m.mc("Without brackets, A OR B AND C means…", ["A OR (B AND C)", "(A OR B) AND C", "An error", "Nothing"], "A", "AND first.")

    # 3.2.9
    slide(m, "3.2.9")
    srt = TX.sort_values("total_price", ascending=False)
    practical(m, "Sort the biggest lines first", [
        "Run the ORDER BY … DESC LIMIT 3 query above.",
        "Change DESC to ASC to see the smallest lines.",
        "Check in Excel with LARGE / SMALL (worked example)."])
    m.worked([("Largest total_price", "=LARGE(tTransactions[total_price],1)", int(srt.total_price.iloc[0]), N, ""),
              ("3rd largest", "=LARGE(tTransactions[total_price],3)", int(srt.total_price.iloc[2]), N, "")],
             label="Worked example: ORDER BY DESC in Excel")
    m.num("Same steps: the 2nd largest total_price.", int(srt.total_price.iloc[1]), "LARGE(…,2).", fmt=N, formula="=LARGE(tTransactions[total_price],2)",
          data="f32_smo")
    m.num("Same steps with ASC: the smallest total_price.", int(TX.total_price.min()), "SMALL(…,1) or MIN.", fmt=N,
          formula="=SMALL(tTransactions[total_price],1)", data="f32_smo")
    m.num("Same steps on products: ORDER BY price DESC LIMIT 1.", int(P.price.max()), "MAX of price.", fmt=N, formula="=MAX(tProducts[price])",
          data="f32_smo")
    m.short("Same steps: the order_id of the largest line.", srt.order_id.iloc[0], "First row after sorting.", data="f32_smo")
    m.tf("Without ORDER BY, the row order of a result is guaranteed.", False, "Never assume.")

    # 3.2.10
    slide(m, "3.2.10")
    m.worked([("First stored row's total_price (LIMIT 1, no ORDER BY)", "=INDEX(tTransactions[total_price],1)", int(TX.total_price.iloc[0]), N, ""),
              ("True largest (ORDER BY … DESC LIMIT 1)", "=MAX(tTransactions[total_price])", int(TX.total_price.max()), N, "")],
             label="Worked example: LIMIT with and without ORDER BY")
    m.num("Same steps: SELECT quantity FROM transactions LIMIT 1; (no ORDER BY)", int(TX.quantity.iloc[0]), "First stored row.",
          formula="=INDEX(tTransactions[quantity],1)", data="f32_smo")
    m.num("Same steps: SELECT loyalty_points FROM customers ORDER BY loyalty_points DESC LIMIT 1;", int(CU.loyalty_points.max()), "MAX.",
          formula="=MAX(tCustomers[loyalty_points])", data="f32_smo")
    m.num("Same steps: the 5th highest loyalty_points (ORDER BY … DESC LIMIT 5, last row).", int(CU.loyalty_points.nlargest(5).iloc[-1]),
          "LARGE(…,5).", formula="=LARGE(tCustomers[loyalty_points],5)", data="f32_smo")
    m.mc("A colleague runs SELECT … LIMIT 10 with no ORDER BY and calls it 'top 10'. What is wrong?",
         ["The rows are not sorted, so they are not the top 10", "Nothing", "LIMIT must be 100", "SELECT must be lower case"], "A", "Sort first.")

    # 3.2.11
    slide(m, "3.2.11")
    pm = TX.groupby("payment_method").total_price.agg(["size", "sum"])
    practical(m, "One row per group", [
        "Run the GROUP BY payment_method query above.",
        "Change GROUP BY payment_method to GROUP BY order_status (and the SELECT column too).",
        "Check each group in Excel: COUNTIFS for lines, SUMIFS for value (worked example)."])
    f3, v3 = X("SUMIFS", "tTransactions", [("payment_method", "Paystack")], "total_price")
    m.worked([("Paystack value", f3, v3, N, "SUM(total_price) for one group")], label="Worked example: one group checked")
    q(m, "Same steps: Flutterwave value.", "SUMIFS", "tTransactions", [("payment_method", "Flutterwave")], "SUMIFS.", col="total_price", fmt=N)
    q(m, "Same steps: Bank Transfer lines.", "COUNTIFS", "tTransactions", [("payment_method", "Bank Transfer")], "COUNTIFS.")
    q(m, "Same steps grouped by order_status: Cancelled value.", "SUMIFS", "tTransactions", [("order_status", "Cancelled")], "SUMIFS.", col="total_price", fmt=N)
    q(m, "Same steps: the average total_price (AVG in SQL) for Cash on Delivery.", "AVERAGEIFS", "tTransactions", [("payment_method", "Cash on Delivery")], "AVERAGEIFS.",
      col="total_price", fmt="dec2")
    q(m, "Same steps: MAX(total_price) for USSD.", "MAXIFS", "tTransactions", [("payment_method", "USSD")], "MAXIFS.", col="total_price", fmt=N)
    m.mc("SELECT payment_method, order_status, COUNT(*) … GROUP BY payment_method. What is wrong?",
         ["order_status is neither grouped nor aggregated", "Nothing", "COUNT(*) is not allowed", "GROUP BY must come first"], "A",
         "Every SELECT column must be grouped or aggregated.")

    # 3.2.12
    slide(m, "3.2.12")
    practical(m, "Join transactions to products", [
        "Run the JOIN query above: each order line now shows its product name and category.",
        "In Excel the same match is INDEX + MATCH from the line's product_id (worked example).",
        "Data_Lines is the view: the join already done, so it holds category for every line."])
    p3 = TX.product_id.iloc[2]
    m.worked([("Category of the 3rd order line", f"=INDEX(tProducts[category],MATCH(INDEX(tTransactions[product_id],3),tProducts[product_id],0))",
               pi.loc[p3, "category"], "gen", "the JOIN, one row at a time")], label="Worked example: a join in Excel")
    p4, p5 = TX.product_id.iloc[3], TX.product_id.iloc[4]
    m.short("Same steps: the category of the 4th order line.", pi.loc[p4, "category"], "Follow product_id.", data="tTransactions")
    m.short("Same steps: the product name of the 5th order line.", pi.loc[p5, "product_name"], "Follow product_id.", data="tTransactions")
    q(m, "After the join, lines in the Electronics category (use tLines).", "COUNTIFS", "tLines", [("category", "Electronics")], "COUNTIFS on the view.")
    q(m, "Same steps: value of Fashion lines (tLines).", "SUMIFS", "tLines", [("category", "Fashion")], "SUMIFS.", col="total_price", fmt=N)
    m.pick("Join on…", ["the key (product_id)", "the product name", "the price", "the row number"], "the key (product_id)", "Names repeat.")

    # 3.2.13
    slide(m, "3.2.13")
    practical(m, "Count distinct values", [
        "Run the COUNT(DISTINCT …) query above.",
        "In Excel, =ROWS(UNIQUE(column)) or a PivotTable lists each value once: count its rows.",
        "For a single value, COUNTIF tells you how often it appears (worked example)."])
    cn = DV.courier_name.value_counts()
    m.worked([("Deliveries by Gokada", '=COUNTIF(tDeliveries[courier_name],"Gokada")', int(cn["Gokada"]), "int", "one of 8 couriers")],
             label="Worked example: one distinct value")
    q(m, "Same steps: deliveries by DHL Nigeria.", "COUNTIFS", "tDeliveries", [("courier_name", "DHL Nigeria")], "COUNTIFS.")
    q(m, "Same steps: deliveries by Red Star Express.", "COUNTIFS", "tDeliveries", [("courier_name", "Red Star Express")], "COUNTIFS.")
    m.num("SELECT COUNT(DISTINCT state) FROM deliveries;", int(DV.state.nunique()), "Distinct states.", data="f32_smo")
    m.num("SELECT COUNT(DISTINCT category) FROM products;", int(P.category.nunique()), "Seven categories.", data="f32_smo")
    m.mc("A result has duplicate rows. Should you just add DISTINCT?", ["No: find out why the duplicates appear", "Yes, always",
                                                                        "Only on Mondays", "Delete the table"], "A", "Treat the cause.")

    # 3.2.14
    slide(m, "3.2.14")
    practical(m, "Build the query one clause at a time", [
        "SELECT customer_zone, COUNT(*) FROM v_order_lines GROUP BY customer_zone; › run.",
        "Add WHERE order_status IN ('Delivered','Completed') › run.",
        "Add SUM(total_price), ORDER BY … DESC, LIMIT 4 › run.",
        "Check one zone in Excel: two SUMIFS added, one per status (worked example)."])
    fz, vz = NETX("tLines", [("customer_zone", "South-West")])
    m.worked([("South-West net_revenue", fz, vz, N, "Delivered + Completed")], label="Worked example: one zone checked")
    for z in ["South-South", "North-Central"]:
        fx, v = NETX("tLines", [("customer_zone", z)])
        m.num(f"Same steps: {z} net_revenue.", v, "Two SUMIFS added.", fmt=N, formula=fx, data="tLines")
    fx, v = NETX("tLines", [("customer_zone", "South-East")], count=True)
    m.num("Same steps: South-East orders (net lines).", v, "Two COUNTIFS added.", formula=fx, data="tLines")
    fx, v = NETX("tLines", [("customer_zone", "North-East")])
    m.num("Same steps: North-East net_revenue (the 6th zone).", v, "Two SUMIFS added.", fmt=N, formula=fx, data="tLines")
    m.pick("In which order are the clauses written?", ["SELECT → FROM → WHERE → GROUP BY → ORDER BY → LIMIT",
                                                      "FROM → SELECT → LIMIT → WHERE", "WHERE → SELECT → FROM", "LIMIT → ORDER BY → SELECT"],
           "SELECT → FROM → WHERE → GROUP BY → ORDER BY → LIMIT", "Read it as a sentence.")

    # 3.2.15
    slide(m, "3.2.15")
    practical(m, "One question, two places", [
        "Answer in DB Browser with SQL.", "Answer in Excel on the imported table.", "The two must agree."])
    f4, v4 = X("COUNTIFS", "tTransactions", [("order_status", "Cancelled")])
    m.worked([("Cancelled lines", f4, v4, "int", "SQL said 570")], label="Worked example: SQL = Excel")
    q(m, "Same steps: Delivered lines.", "COUNTIFS", "tTransactions", [("order_status", "Delivered")], "COUNTIFS.")
    q(m, "Same steps: Refunded payments.", "COUNTIFS", "tTransactions", [("payment_status", "Refunded")], "COUNTIFS on payment_status.")
    q(m, "Same steps: value of Completed lines.", "SUMIFS", "tTransactions", [("order_status", "Completed")], "SUMIFS.", col="total_price", fmt=N)
    m.short("Top payment method by lines (GROUP BY … ORDER BY … LIMIT 1).", "Paystack", "Most lines.")
    m.tf("If the SQL count and the Excel row count differ, the import is incomplete.", True, "Check after every import.")
