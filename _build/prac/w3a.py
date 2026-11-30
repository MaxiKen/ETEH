"""Week 3 tutor practicals, part A: 3.1 databases, 3.2 SQL, 3.3 ODBC, 3.4 merge/append, 3.5 Data Model, 3.6 pivots & KPIs.

SQL results are produced by running the query on an in-memory SQLite copy of the tiny tables, so the expected
result grids are computed, never typed."""
import sqlite3
from datetime import date as D

import pandas as pd

from pkit import M, T
from w2a import grid

# ------------------------------------------------------------------------------------------- tiny database
CUST = [["customer_id", "name", "city"], ["C1", "Ada", "Lagos"], ["C2", "Bayo", "Abuja"], ["C3", "Chidi", "Lagos"], ["C4", "Dupe", "Uyo"]]
ORDS = [["order_id", "customer_id", "order_date", "category", "sales"],
        ["O1", "C1", "2025-01-05", "Tech", 300], ["O2", "C2", "2025-01-12", "Furniture", 450], ["O3", "C1", "2025-02-03", "Furniture", 200],
        ["O4", "C3", "2025-02-14", "Tech", 600], ["O5", "C1", "2025-03-02", "Tech", 150], ["O6", "C2", "2025-03-18", "Tech", 250]]


def _ins(table, rows):
    vals = ", ".join("(" + ", ".join(f"'{v}'" if isinstance(v, str) else str(v) for v in r) + ")" for r in rows[1:])
    return f"INSERT INTO {table} VALUES {vals};"


SETUP = ["CREATE TABLE customers (customer_id TEXT PRIMARY KEY, name TEXT, city TEXT);",
         "CREATE TABLE orders (order_id TEXT PRIMARY KEY, customer_id TEXT REFERENCES customers(customer_id),",
         "                     order_date TEXT, category TEXT, sales INTEGER);",
         _ins("customers", CUST), _ins("orders", ORDS)]
DB = sqlite3.connect(":memory:")
DB.executescript("\n".join(SETUP))


def run(q):
    stmts = [x for x in q.split(";") if x.strip()]
    for x in stmts[:-1]:
        DB.execute(x)
    cur = DB.execute(stmts[-1])
    return [[d[0] for d in cur.description]] + [list(r) for r in cur.fetchall()]


def code(lines, caption="SQL", at=None):
    lines = lines if isinstance(lines, list) else lines.split("\n")
    b = dict(rows=[[caption]] + [[x] for x in lines], code=True, plain_header=True)
    if at:
        b["at"] = at
    return b


def sql(c, title, note, q, see=None, tasks=None, extra=None):
    res = run(q)
    n = len(res) - 1
    data = [code(q)] + (extra or [])
    return T(c, title, note, data=data, tasks=tasks,
             steps=[("DB Browser > Execute SQL > paste the query > Run (F5)", see or f"{n} row{'s' * (n != 1)} (open the hidden grid below to check)")],
             result=res)


cust_tbl = dict(rows=CUST)
ord_tbl = dict(rows=ORDS)

m31 = M("3.1 Database Basics", "Module 3.1 Database Basics", [
    T("3.1.1", "What Is a Database?", "A database stores data in linked tables and answers questions about them. Our tiny shop has two tables.",
      data=[cust_tbl, dict(rows=ORDS, at="G")]),
    T("3.1.2", "Tables, Rows and Fields", "Table = one kind of thing. Row (record) = one item. Field (column) = one fact about it.",
      data=[cust_tbl], tasks=[("Rows (records) =ROWS(B~1:B~n)", "=ROWS(B~1:B~n)", "int"), ("Fields =COLUMNS(B~h:D~h)", "=COLUMNS(B~h:D~h)", "int")]),
    T("3.1.3", "Primary Keys", "A primary key is unique and never blank: one row per value.", data=[cust_tbl],
      tasks=[("Is customer_id unique? =ROWS(B~1:B~n)=ROWS(UNIQUE(B~1:B~n))", "=ROWS(B~1:B~n)=ROWS(UNIQUE(B~1:B~n))", "gen"),
             ("Is city a good key? =ROWS(D~1:D~n)=ROWS(UNIQUE(D~1:D~n))", "=ROWS(D~1:D~n)=ROWS(UNIQUE(D~1:D~n))", "gen")]),
    T("3.1.4", "Foreign Keys", "orders.customer_id points to customers.customer_id. Every value must exist on the other side.",
      data=[dict(rows=ORDS), dict(rows=CUST, at="H")],
      tasks=[("Does O1's customer exist? =COUNTIF(H~1:H~n2,C~1)>0", "=COUNTIF(H~1:H~n2,C~1)>0", "gen"),
             ("Orders whose customer is missing =SUMPRODUCT(--(COUNTIF(H~1:H~n2,C~1:C~n)=0))", "=SUMPRODUCT(--(COUNTIF(H~1:H~n2,C~1:C~n)=0))", "int")]),
    T("3.1.5", "Relational versus Flat Files", "A flat file repeats the customer's details on every order; a relational design stores them once.",
      data=[dict(rows=[["order_id", "name", "city", "sales"], ["O1", "Ada", "Lagos", 300], ["O3", "Ada", "Lagos", 200], ["O5", "Ada", "Lagos", 150]],
                 caption="Flat: Ada typed 3 times")],
      tasks=[("Times 'Lagos' is typed for Ada =COUNTIF(D~1:D~n,\"Lagos\")", "=COUNTIF(D~1:D~n,\"Lagos\")", "int")]),
    T("3.1.6", "Why Relational Databases?", "Change once, correct everywhere: if Ada moves to Abuja you edit ONE customers row, not every order."),
    T("3.1.7", "Relational Databases as Data Grows", "Flat files grow wide and repeat; related tables stay small and fast.",
      data=[["Orders", "Flat file: cells for name + city", "Relational: cells for name + city"], [6, 12, 8], [6000, 12000, 8]],
      tasks=[("Cells saved at 6,000 orders =C~2-D~2", "=C~2-D~2", "int")]),
    T("3.1.8", "How the SuperMart Online Tables Link", "Fact table in the middle (orders), lookups around it (customers, products, stores).",
      data=[["Table", "Key", "Links to"], ["orders", "order_id", "customers, products, stores"], ["customers", "customer_id", "orders"],
            ["products", "product_id", "orders"], ["stores", "store_id", "orders"]]),
    T("3.1.9", "Database Data Types", "SQLite types: TEXT, INTEGER, REAL. Dates are usually stored as TEXT 'yyyy-mm-dd'.",
      data=[["Field", "Type", "Example"], ["customer_id", "TEXT", "C1"], ["sales", "INTEGER", 300], ["unit_price", "REAL", 2.5],
            ["order_date", "TEXT", "2025-01-05"]]),
    sql("3.1.10", "Views", "A view is a saved query that behaves like a table.",
        "CREATE VIEW IF NOT EXISTS lagos_orders AS\nSELECT o.* FROM orders o JOIN customers c ON c.customer_id = o.customer_id\nWHERE c.city = 'Lagos';\nSELECT * FROM lagos_orders;",
        "4 orders from Lagos customers (Ada and Chidi)"),
    T("3.1.11", "Star Schema versus the Recording Design", "Recording design (OLTP) is many small tables for typing in data. "
      "Star schema is one fact table plus dimension tables for analysis.",
      data=[["", "Recording design", "Star schema"], ["Purpose", "Capture transactions", "Analyse"], ["Tables", "Many, normalised", "1 fact + dimensions"],
            ["Example", "orders, order_lines, payments", "fSales + dDate, dStore, dProduct"]]),
])

m32 = M("3.2 SQL with SQLite", "Module 3.2 SQL with SQLite", [
    T("3.2.1", "What Is SQL?", "SQL asks a database a question: which columns (SELECT), from where (FROM), which rows (WHERE)."),
    T("3.2.2", "What Is SQLite?", "SQLite is a whole database in one file. DB Browser for SQLite is the free tool we use.",
      data=[code(SETUP, "Setup script: creates the tiny shop database")],
      steps=[("DB Browser > New Database > save as shop.db > Cancel the table dialog > Execute SQL > paste the setup script > Run > Write Changes",
              "2 tables: customers (4 rows), orders (6 rows)")]),
    T("3.2.3", "Tools for Running SQLite Queries", "DB Browser (point and click), the sqlite3 command line, or Excel through ODBC."),
    T("3.2.4", "Look Around: the Database Structure Tab", "Database Structure lists tables, columns and types.",
      steps=[("Open shop.db > Database Structure > expand orders", "order_id TEXT, customer_id TEXT, order_date TEXT, category TEXT, sales INTEGER")]),
    T("3.2.5", "Browse Data: Look Before You Query", "Always look at the rows before writing a query.",
      data=[ord_tbl], steps=[("Browse Data > Table: orders", "The same 6 rows as above")]),
    sql("3.2.6", "SELECT and FROM", "Pick columns from a table.", "SELECT order_id, sales\nFROM orders;"),
    sql("3.2.7", "Filtering Rows with WHERE", "Keep rows that pass a test. Text goes in 'single quotes'.",
        "SELECT order_id, sales\nFROM orders\nWHERE category = 'Tech';", "4 Tech orders: O1, O4, O5, O6"),
    sql("3.2.8", "Combining Conditions: AND, OR, NOT", "AND = both true, OR = either, NOT = flip.",
        "SELECT order_id, category, sales\nFROM orders\nWHERE category = 'Tech' AND sales >= 250;", "O1 300, O4 600, O6 250"),
    sql("3.2.9", "Sorting with ORDER BY", "ASC smallest first, DESC largest first.", "SELECT order_id, sales\nFROM orders\nORDER BY sales DESC;",
        "O4 600 at the top, O5 150 at the bottom"),
    sql("3.2.10", "Limiting Rows with LIMIT", "LIMIT n keeps the first n rows: top-N with ORDER BY.",
        "SELECT order_id, sales\nFROM orders\nORDER BY sales DESC\nLIMIT 2;", "O4 600 and O2 450"),
    sql("3.2.11", "Aggregating with GROUP BY", "One row per group with SUM / COUNT / AVG.",
        "SELECT category, COUNT(*) AS orders, SUM(sales) AS total\nFROM orders\nGROUP BY category;",
        "Furniture 2 orders 650; Tech 4 orders 1,300",
        extra=[dict(rows=ORDS, at="J", caption="Excel twin")],
        tasks=[("Excel twin: Tech total =SUMIF(M~1:M~n2,\"Tech\",N~1:N~n2)", "=SUMIF(M~1:M~n2,\"Tech\",N~1:N~n2)", "int")]),
    sql("3.2.12", "Joining Two Tables on a Key", "JOIN … ON matches rows on the key.",
        "SELECT o.order_id, c.name, c.city, o.sales\nFROM orders o\nJOIN customers c ON c.customer_id = o.customer_id;",
        "6 orders, each with the customer's name and city"),
    sql("3.2.13", "Removing Duplicates with DISTINCT", "DISTINCT keeps one copy of each row.", "SELECT DISTINCT customer_id\nFROM orders;",
        "3 customers ordered: C1, C2, C3 (Dupe never ordered)"),
    sql("3.2.14", "Writing a Multi-Line Query", "One clause per line; order is always SELECT, FROM, JOIN, WHERE, GROUP BY, ORDER BY, LIMIT.",
        "SELECT c.city, SUM(o.sales) AS total\nFROM orders o\nJOIN customers c ON c.customer_id = o.customer_id\nWHERE o.category = 'Tech'\nGROUP BY c.city\nORDER BY total DESC;",
        "Lagos 1,050 then Abuja 250"),
    T("3.2.15", "From a Quick Query to Analysis in Excel", "Copy the result grid into Excel (or export CSV) and finish there.",
      data=run("SELECT category, SUM(sales) AS total FROM orders GROUP BY category"),
      steps=[("Run the 3.2.11 query > click the result grid > Ctrl+A > Ctrl+C > paste into Excel", "Two columns ready for a chart")],
      tasks=[("Tech share of total =C~2/SUM(C~1:C~n)", "=C~2/SUM(C~1:C~n)", "pct")]),
])

m33 = M("3.3 ODBC Connections", "Module 3.3 ODBC Connections", [
    T("3.3.1", "What Is ODBC?", "ODBC is a standard 'plug' that lets Excel talk to databases (SQLite, SQL Server, MySQL …)."),
    T("3.3.2", "ODBC Drivers", "Each database needs its driver. Install the SQLite3 ODBC driver (64-bit for 64-bit Excel).",
      steps=[("Windows search: ODBC Data Sources (64-bit) > Drivers tab", "SQLite3 ODBC Driver is listed")]),
    T("3.3.3", "Configuring a Connection in Excel", "Create a DSN once, reuse it.",
      steps=[("ODBC Data Sources > User DSN > Add > SQLite3 ODBC Driver > Data Source Name: shop > Database Name: browse to shop.db > OK", "DSN 'shop' appears"),
             ("Excel: Data > Get Data > From Other Sources > From ODBC > DSN: shop > OK", "The Navigator shows customers and orders")]),
    T("3.3.4", "Authentication and Credential Security", "SQLite has no password; server databases do. Never type passwords into the SQL text or the workbook.",
      steps=[("Data > Get Data > Data Source Settings", "Saved credentials live here, not in the file")]),
    T("3.3.5", "Importing a Whole Table versus Writing SQL", "Whole table = everything; SQL = only what you need.",
      data=[code("SELECT category, SUM(sales) AS total FROM orders GROUP BY category")],
      steps=[("From ODBC > DSN shop > Advanced options > paste the SQL > OK", "2 rows instead of 6")],
      result=run("SELECT category, SUM(sales) AS total FROM orders GROUP BY category")),
    T("3.3.6", "Refreshing Database Queries", "Data > Refresh All re-runs the query and pulls new rows.",
      data=[code("INSERT INTO orders VALUES ('O7','C4','2025-03-25','Tech',500);")],
      steps=[("Run the INSERT in DB Browser > Write Changes", "orders has 7 rows"), ("Excel > Data > Refresh All", "The loaded table now shows O7")]),
    T("3.3.7", "Troubleshooting ODBC Errors", "Most errors are one of three things.",
      data=[["Message", "Usual cause", "Fix"], ["Data source name not found", "32/64-bit mismatch", "Use the 64-bit ODBC tool and driver"],
            ["Unable to open database file", "Moved or renamed .db", "Edit the DSN path"], ["Database is locked", "DB Browser has unsaved changes", "Write Changes or close DB Browser"]]),
    T("3.3.8", "Another Route: Export a Table to CSV", "No driver? Export CSV and use Data > From Text/CSV.",
      steps=[("DB Browser > File > Export > Table(s) as CSV > orders", "orders.csv"), ("Excel > Data > From Text/CSV > orders.csv > Load", "6 rows in a table")]),
    T("3.3.9", "Analyse the Imported Table in Excel", "Once imported it is a normal Excel table.", data=[dict(rows=ORDS, table="tOrdersOdbc")],
      tasks=[("Total Tech sales =SUMIFS(tOrdersOdbc[sales],tOrdersOdbc[category],\"Tech\")", "=SUMIFS(tOrdersOdbc[sales],tOrdersOdbc[category],\"Tech\")", "int"),
             ("Orders by C1 =COUNTIF(tOrdersOdbc[customer_id],\"C1\")", "=COUNTIF(tOrdersOdbc[customer_id],\"C1\")", "int")]),
])

# ------------------------------------------------------------------------------------------- 3.4 merge / append
LO = [["order_id", "customer_id", "sales"], ["O1", "C1", 300], ["O2", "C2", 450], ["O3", "C9", 200]]
LC = [["customer_id", "name"], ["C1", "Ada"], ["C2", "Bayo"], ["C3", "Chidi"]]
dlo, dlc = pd.DataFrame(LO[1:], columns=LO[0]), pd.DataFrame(LC[1:], columns=LC[0])


def join(how):
    if how == "anti":
        return grid(dlo[~dlo.customer_id.isin(dlc.customer_id)])
    out = dlo.merge(dlc, on="customer_id", how=how, indicator=False)
    return grid(out)


def two(table1="tLeft", table2="tRight"):
    return [dict(rows=LO, table=table1), dict(rows=LC, table=table2, at="G")]


def mtopic(c, title, note, kind, t1, t2, see):
    return T(c, title, note, data=two(t1, t2),
             steps=[(f"Load {t1} and {t2} to Power Query (Close & Load To > Only Create Connection)", "Two connection-only queries"),
                    (f"Select {t1} > Home > Merge Queries > {t2}; click customer_id in both > Join Kind: {kind} > OK > expand name", see)],
             result=join({"Inner": "inner", "Left Outer": "left", "Full Outer": "outer", "Left Anti": "anti"}[kind]))


m34 = M("3.4 Merge & Append", "Module 3.4 Merge & Append", [
    T("3.4.1", "Merge versus Append", "Merge adds COLUMNS (like a lookup). Append adds ROWS (stacks tables).",
      data=[["", "Merge", "Append"], ["Adds", "Columns", "Rows"], ["Needs", "A matching key", "The same column names"], ["Excel twin", "XLOOKUP", "Copy-paste underneath"]]),
    mtopic("3.4.2", "Inner Join", "Only rows that match on both sides. C9 has no customer, so O3 disappears.", "Inner", "tLeft", "tRight", "2 rows: O1 Ada, O2 Bayo"),
    mtopic("3.4.3", "Left Outer Join", "All rows from the first table; blanks where nothing matches.", "Left Outer", "tLeft2", "tRight2", "3 rows; O3 has a blank name"),
    mtopic("3.4.4", "Full Outer Join", "Everything from both sides.", "Full Outer", "tLeft3", "tRight3", "4 rows: O3 with no name, Chidi with no order"),
    mtopic("3.4.5", "Left Anti Join", "Rows in the first table with NO match: the problem rows.", "Left Anti", "tLeft4", "tRight4", "1 row: O3 (customer C9 does not exist)"),
    T("3.4.6", "Expanding versus Aggregating After a Merge", "Expand = one row per match. Aggregate = one number per row (e.g. Sum).",
      data=[dict(rows=LC, table="tRight5"), dict(rows=[["customer_id", "sales"], ["C1", 300], ["C1", 200], ["C2", 450]], table="tSales5", at="F")],
      steps=[("Merge tRight5 with tSales5 on customer_id (Left Outer) > click the expand icon > Aggregate > Sum of sales", "Ada 500, Bayo 450, Chidi null")],
      result=[["customer_id", "name", "Sum of sales"], ["C1", "Ada", 500], ["C2", "Bayo", 450], ["C3", "Chidi", None]]),
    T("3.4.7", "The Cartesian Product Trap", "If the lookup key is NOT unique, rows multiply and totals inflate.",
      data=[dict(rows=[["customer_id", "sales"], ["C1", 300], ["C2", 450]]),
            dict(rows=[["customer_id", "name"], ["C1", "Ada"], ["C1", "Ada O."], ["C2", "Bayo"]], at="F", hl={(2, 0)})],
      tasks=[("Correct total =SUM(C~1:C~n)", "=SUM(C~1:C~n)", "int"), ("Times C1 appears in the lookup =COUNTIF(F~1:F~n2,\"C1\")", "=COUNTIF(F~1:F~n2,\"C1\")", "int")],
      steps=[("Merge left table with the right one on customer_id > expand name", "3 rows and a total of 1,050: O1 counted twice")]),
    T("3.4.8", "Appending Two Tables", "Same columns, stacked.",
      data=[dict(rows=[["store", "sales"], ["Ikeja", 300], ["Lekki", 200]], table="tJan"), dict(rows=[["store", "sales"], ["Ikeja", 350], ["Wuse", 150]], table="tFeb", at="E")],
      steps=[("Load both as connections > Home > Append Queries as New > tJan + tFeb", "4 rows")],
      result=[["store", "sales"], ["Ikeja", 300], ["Lekki", 200], ["Ikeja", 350], ["Wuse", 150]]),
    T("3.4.9", "Appending Three or More Tables", "Append > Three or more tables, or From Folder for many files.",
      data=[dict(rows=[["store", "sales"], ["Ikeja", 300]], table="tQtr1"), dict(rows=[["store", "sales"], ["Ikeja", 350]], table="tQtr2", at="E"),
            dict(rows=[["store", "sales"], ["Ikeja", 410]], table="tQtr3", at="H")],
      steps=[("Append Queries as New > Three or more tables > add tQtr1, tQtr2, tQtr3", "3 rows: 300, 350, 410")],
      result=[["store", "sales"], ["Ikeja", 300], ["Ikeja", 350], ["Ikeja", 410]]),
    T("3.4.10", "Cleaning Join Keys Before Merging", "' c1' and 'C1' do not match. Trim and Uppercase both keys first.",
      data=[dict(rows=[["customer_id", "sales"], [" c1", 300], ["C2 ", 450]]), dict(rows=LC, at="F")],
      tasks=[("Matches before cleaning =SUMPRODUCT(--(COUNTIF(F~1:F~n2,B~1:B~n)>0))", "=SUMPRODUCT(--(COUNTIF(F~1:F~n2,B~1:B~n)>0))", "int"),
             ("Cleaned key =UPPER(TRIM(B~1))", "=UPPER(TRIM(B~1))", "gen")],
      steps=[("Power Query: select customer_id > Transform > Format > Trim, then Uppercase > merge again", "Both rows now match")]),
])

# ------------------------------------------------------------------------------------------- 3.5 Data Model
FACT = [["date", "store_id", "sales"], [D(2025, 1, 5), "S1", 300], [D(2025, 1, 12), "S2", 450], [D(2025, 2, 3), "S1", 200], [D(2025, 2, 14), "S3", 600]]
DIM = [["store_id", "store", "zone"], ["S1", "Ikeja", "South-West"], ["S2", "Wuse", "North-Central"], ["S3", "Ewet", "South-South"]]
m35 = M("3.5 Data Model & Star", "Module 3.5 Data Model & Star Schema", [
    T("3.5.1", "What Is the Excel Data Model?", "A database inside the workbook: several tables joined by relationships, used by PivotTables.",
      data=[dict(rows=FACT, table="fSales", fmts={"date": "date"}), dict(rows=DIM, table="dStore", at="G")],
      steps=[("Click in fSales > Insert > PivotTable > tick 'Add this data to the Data Model' > OK", "Field List shows an 'All' tab"),
             ("Do the same for dStore (Data > Relationships comes next)", "Both tables are in the Data Model")]),
    T("3.5.2", "Relationships and Cardinality", "One store (dStore, unique) → many sales (fSales). One-to-many, from the dimension to the fact.",
      data=[dict(rows=FACT, fmts={"date": "date"}), dict(rows=DIM, at="G")],
      tasks=[("Is store_id unique on the 'one' side? =ROWS(G~1:G~n2)=ROWS(UNIQUE(G~1:G~n2))", "=ROWS(G~1:G~n2)=ROWS(UNIQUE(G~1:G~n2))", "gen"),
             ("Sales rows for S1 (the 'many' side) =COUNTIF(C~1:C~n,\"S1\")", "=COUNTIF(C~1:C~n,\"S1\")", "int")],
      steps=[("Data > Relationships > New: fSales[store_id] → dStore[store_id]", "Relationship created (many-to-one)")]),
    T("3.5.3", "Fact Tables in the Data Model", "Fact = events with numbers (one row per sale). Long and thin.", data=[dict(rows=FACT, fmts={"date": "date"})],
      tasks=[("Total sales =SUM(D~1:D~n)", "=SUM(D~1:D~n)", "int")]),
    T("3.5.4", "Dimension Tables in the Data Model", "Dimension = descriptions (store name, zone). Short and wide; used to slice the facts.", data=DIM),
    T("3.5.5", "The Date Table", "One row per day, no gaps, with Year / Month columns. Build it with SEQUENCE.",
      data=[dict(rows=[["Start", "Days"], [D(2025, 1, 1), 5]], fmts={"Start": "date"})],
      tasks=[dict(label="Dates =SEQUENCE(C~1,1,B~1)", formula="=SEQUENCE(C~1,1,B~1)", fmt="date", spill=True),
             ("Month name of the start =TEXT(B~1,\"mmm\")", "=TEXT(B~1,\"mmm\")", "gen")],
      steps=[("Power Pivot > Design > Date Table > New (or load your SEQUENCE table) > Mark as Date Table", "dDate with Year, Month, Day columns")]),
    T("3.5.6", "Hiding, Sorting and Arranging Model Fields", "Hide keys from users; sort Month by month number.",
      steps=[("Power Pivot > Diagram View > right-click fSales[store_id] > Hide from Client Tools", "store_id no longer shows in the Field List"),
             ("Data View > dDate > select Month > Sort by Column > MonthNumber", "Jan, Feb, Mar instead of Apr, Aug, Dec …")]),
    T("3.5.7", "Why Relationships Beat VLOOKUP Columns", "VLOOKUP copies the zone into every fact row; a relationship stores it once.",
      data=[dict(rows=FACT, fmts={"date": "date"}), dict(rows=DIM, at="G")],
      tasks=[("Old way: zone of row 1 =VLOOKUP(C~1,G~1:I~n2,3,FALSE)", "=VLOOKUP(C~1,G~1:I~n2,3,FALSE)", "gen"),
             ("Extra cells VLOOKUP adds (one per fact row) =ROWS(B~1:B~n)", "=ROWS(B~1:B~n)", "int")]),
])

# ------------------------------------------------------------------------------------------- 3.6 Data Model pivots and KPIs
SALES = [["date", "store", "zone", "customer", "sales", "returned"],
         [D(2024, 1, 10), "Ikeja", "South-West", "C1", 200, "No"], [D(2024, 2, 8), "Wuse", "North-Central", "C2", 300, "No"],
         [D(2025, 1, 5), "Ikeja", "South-West", "C1", 300, "No"], [D(2025, 1, 12), "Wuse", "North-Central", "C2", 450, "Yes"],
         [D(2025, 2, 3), "Ikeja", "South-West", "C3", 200, "No"], [D(2025, 2, 14), "Ewet", "South-South", "C1", 600, "No"],
         [D(2025, 3, 2), "Ewet", "South-South", "C4", 150, "No"]]
sdf = pd.DataFrame(SALES[1:], columns=SALES[0])
sdf["year"] = pd.to_datetime(sdf.date).dt.year
sdf["mon"] = pd.to_datetime(sdf.date).dt.month
SF = {"date": "date"}
s25 = sdf[sdf.year == 2025]


def stbl(name):
    return [dict(rows=SALES, table=name, fmts=SF)]


def by(col, val="sales", agg="sum", data=s25, total=True, lab="Sum of sales"):
    g = data.groupby(col)[val].agg(agg)
    out = [["Row Labels", lab]] + [[k, (round(float(v), 2) if agg == "mean" else int(v))] for k, v in g.items()]
    if total:
        tv = getattr(data[val], agg)() if agg != "nunique" else data[val].nunique()
        out.append(["Grand Total", round(float(tv), 2) if agg == "mean" else int(tv)])
    return out


A6 = M("3.6A Data Model Pivots", "Module 3.6 Data Model PivotTables (part A)", [
    T("3.6.1", "What Is Power Pivot?", "Power Pivot is the window for the Data Model: tables, relationships, Date table."),
    T("3.6.2", "Enabling the Power Pivot Add-in", "Turn it on once.",
      steps=[("File > Options > Add-ins > Manage: COM Add-ins > Go > tick Microsoft Power Pivot for Excel > OK", "A Power Pivot tab appears")]),
    T("3.6.3", "Adding Tables to the Data Model", "Power Pivot > Add to Data Model, or tick the box in Insert > PivotTable.", data=stbl("tSales3"),
      steps=[("Click in tSales3 > Power Pivot > Add to Data Model", "The Power Pivot window opens with tSales3")]),
    T("3.6.4", "A PivotTable from the Data Model", "Insert > PivotTable > From Data Model.", data=stbl("tSales4"),
      steps=[("Power Pivot window > Home > PivotTable > New Worksheet; store to Rows, sales to Values", "Sum of sales per store (all years)")],
      result=by("store", data=sdf)),
    T("3.6.5", "Fields from Several Related Tables", "With a relationship, Rows can come from the dimension and Values from the fact.",
      data=[dict(rows=FACT, table="fSales6", fmts={"date": "date"}), dict(rows=DIM, table="dStore6", at="G")],
      steps=[("Add both to the Data Model > Data > Relationships > fSales6[store_id] → dStore6[store_id]", "Relationship created"),
             ("PivotTable from the Data Model: dStore6[zone] to Rows, fSales6[sales] to Values", "North-Central 450, South-South 600, South-West 500")],
      result=[["Row Labels", "Sum of sales"], ["North-Central", 450], ["South-South", 600], ["South-West", 500], ["Grand Total", 1550]]),
    T("3.6.6", "Helper Columns with Custom Column", "Power Query > Add Column > Custom Column: Year = Date.Year([date]).", data=stbl("tSales6"),
      steps=[("tSales6 > From Table/Range > Add Column > Custom Column: name year, formula Date.Year([date])", "2024, 2024, 2025, …")],
      tasks=[("Excel twin for row 1 =YEAR(B~1)", "=YEAR(B~1)", "gen")]),
    T("3.6.7", "A Net / Not Net Flag with Conditional Column", "Conditional Column: if returned = Yes then 'Not net' else 'Net'.", data=stbl("tSales7"),
      steps=[("Add Column > Conditional Column: name flag; if returned equals Yes then Not net, else Net", "Only the Wuse 450 row is Not net")],
      tasks=[("Excel twin for the Wuse 2025 row =IF(G~4=\"Yes\",\"Not net\",\"Net\")", "=IF(G~4=\"Yes\",\"Not net\",\"Net\")", "gen")]),
    T("3.6.8", "Filtering the PivotTable to Net Sales", "Put flag in Filters and choose Net.", data=stbl("tSales8"),
      tasks=[("Net sales (all years) =SUMIFS(tSales8[sales],tSales8[returned],\"No\")", "=SUMIFS(tSales8[sales],tSales8[returned],\"No\")", "int")],
      steps=[("PivotTable: returned to Filters > No; sales to Values", "1,750")]),
    T("3.6.9", "Summarise Values By: Sum, Count and Average", "Value Field Settings > Summarise Values By.", data=stbl("tSales9"),
      steps=[("store to Rows; sales three times in Values: Sum, Count, Average", "Ewet 750 / 2 / 375 …")],
      result=[["Row Labels", "Sum of sales", "Count of sales", "Average of sales"]] +
             [[k, int(g.sales.sum()), int(g.sales.count()), round(float(g.sales.mean()), 2)] for k, g in sdf.groupby("store")] +
             [["Grand Total", int(sdf.sales.sum()), int(sdf.sales.count()), round(float(sdf.sales.mean()), 2)]]),
    T("3.6.10", "Distinct Count", "Distinct Count needs the Data Model (tick the box). It counts each customer once.", data=stbl("tSales10"),
      tasks=[("Excel twin: customers =ROWS(UNIQUE(tSales10[customer]))", "=ROWS(UNIQUE(tSales10[customer]))", "int"),
             ("Compare: Count of customer =COUNTA(tSales10[customer])", "=COUNTA(tSales10[customer])", "int")],
      steps=[("PivotTable with 'Add to Data Model' > customer to Values > Value Field Settings > Distinct Count", "4")]),
    T("3.6.11", "Show Values As: % of Grand Total", "Each zone as a share of all sales (2025).", data=stbl("tSales11"),
      steps=[("Filter year 2025; zone to Rows, sales to Values > Show Values As > % of Grand Total", "North-Central 26.5%, South-South 44.1%, South-West 29.4%")],
      result=[["Row Labels", "% of Grand Total"]] + [[k, round(v / s25.sales.sum(), 4)] for k, v in s25.groupby("zone").sales.sum().items()] + [["Grand Total", 1.0]],
      result_fmts={"% of Grand Total": "pct"}),
    T("3.6.12", "Ratios Beside the PivotTable", "Build ratios with normal formulas next to a PivotTable result.",
      data=[["Store", "Sales", "Orders"]] + [[k, int(g.sales.sum()), int(g.sales.count())] for k, g in s25.groupby("store")],
      tasks=[("Average order value, Ewet =C~1/D~1", "=C~1/D~1", "int"), ("Ikeja share of sales =C~2/SUM(C~1:C~n)", "=C~2/SUM(C~1:C~n)", "pct")]),
    T("3.6.13", "Bands with a Conditional Column", "Bands: < 250 Small, < 500 Medium, else Large.", data=stbl("tSales13"),
      steps=[("Add Column > Conditional Column: if sales < 250 then Small, else if sales < 500 then Medium, else Large", "Small, Medium, Medium, Medium, Small, Large, Small")],
      tasks=[("Excel twin for row 1 =IFS(F~1<250,\"Small\",F~1<500,\"Medium\",TRUE,\"Large\")", "=IFS(F~1<250,\"Small\",F~1<500,\"Medium\",TRUE,\"Large\")", "gen")]),
    T("3.6.14", "Group By in Power Query", "Transform > Group By makes a summary table before loading.", data=stbl("tSales14"),
      steps=[("Transform > Group By: store; new column total = Sum of sales; orders = Count Rows", "3 rows, one per store")],
      result=[["store", "total", "orders"]] + [[k, int(g.sales.sum()), int(len(g))] for k, g in sdf.groupby("store", sort=False)]),
])

MON = [["Month", "2024", "2025"], ["Jan", 200, 750], ["Feb", 300, 800], ["Mar", None, 150]]
B6 = M("3.6B KPIs & Time", "Module 3.6 KPIs and Time (part B)", [
    T("3.6.15", "Years and Months from the Date Table", "Put Year in Columns and Month in Rows (from the Date table, sorted).", data=stbl("tSales15"),
      steps=[("PivotTable: year to Columns, month to Rows, sales to Values", "Jan: 200 (2024), 750 (2025)")],
      result=MON + [["Grand Total", 500, 1700]]),
    T("3.6.16", "Year to Date with Running Total In", "Show Values As > Running Total In > Month.", data=MON,
      tasks=[("Excel twin: YTD 2025 at Feb =SUM($D$~1:D~2)", "=SUM($D$~1:D~2)", "int"), ("YTD 2025 at Mar =SUM($D$~1:D~3)", "=SUM($D$~1:D~3)", "int")],
      steps=[("In the 3.6.15 PivotTable: Value Field Settings > Show Values As > Running Total In > month", "2025: 750, 1,550, 1,700")]),
    T("3.6.17", "Growth on Last Year with % Difference From", "Show Values As > % Difference From > year: (Previous).", data=MON[:3],
      tasks=[("Jan growth =(D~1-C~1)/C~1", "=(D~1-C~1)/C~1", "pct"), ("Feb growth =(D~2-C~2)/C~2", "=(D~2-C~2)/C~2", "pct")]),
    T("3.6.18", "Share by Zone with % of Column Total", "% of Column Total: each zone's share inside each year.",
      data=[["Zone", "2024", "2025"], ["North-Central", 300, 450], ["South-South", None, 750], ["South-West", 200, 500]],
      tasks=[("South-West share in 2025 =D~3/SUM(D~1:D~n)", "=D~3/SUM(D~1:D~n)", "pct")]),
    T("3.6.19", "Naming and Formatting Value Fields", "Rename 'Sum of sales' to 'Sales (₦)' and set the number format in Value Field Settings.",
      steps=[("Value Field Settings > Custom Name: Sales (₦) > Number Format > Currency ₦ 0 dp", "Header and numbers stay after Refresh")]),
    T("3.6.20", "Retail KPIs", "Sales, orders, average order value, return rate.", data=stbl("tSales20"),
      tasks=[("Sales =SUM(tSales20[sales])", "=SUM(tSales20[sales])", "int"), ("Orders =ROWS(tSales20[sales])", "=ROWS(tSales20[sales])", "int"),
             ("Average order value =SUM(tSales20[sales])/ROWS(tSales20[sales])", "=SUM(tSales20[sales])/ROWS(tSales20[sales])", "dec2"),
             ("Return rate =COUNTIF(tSales20[returned],\"Yes\")/ROWS(tSales20[returned])", "=COUNTIF(tSales20[returned],\"Yes\")/ROWS(tSales20[returned])", "pct")]),
    T("3.6.21", "Hospital KPIs", "ALOS = bed-days ÷ discharges; readmission rate = readmitted ÷ discharges.",
      data=[["Patient", "Days", "Readmitted"], ["P1", 3, "No"], ["P2", 7, "Yes"], ["P3", 4, "No"], ["P4", 6, "No"]],
      tasks=[("ALOS =AVERAGE(C~1:C~n)", "=AVERAGE(C~1:C~n)", "dec1"), ("Readmission rate =COUNTIF(D~1:D~n,\"Yes\")/ROWS(D~1:D~n)", "=COUNTIF(D~1:D~n,\"Yes\")/ROWS(D~1:D~n)", "pct")]),
    T("3.6.22", "University KPIs", "Pass rate and average score.",
      data=[["Student", "Score"], ["S1", 72], ["S2", 48], ["S3", 65], ["S4", 39]],
      tasks=[("Pass rate (≥ 50) =COUNTIF(C~1:C~n,\">=50\")/COUNT(C~1:C~n)", "=COUNTIF(C~1:C~n,\">=50\")/COUNT(C~1:C~n)", "pct"),
             ("Average score =AVERAGE(C~1:C~n)", "=AVERAGE(C~1:C~n)", "dec1")]),
    T("3.6.23", "Checking a PivotTable", "Always tie the PivotTable Grand Total back to the source with SUM.", data=stbl("tSales23"),
      tasks=[("Source total =SUM(tSales23[sales])", "=SUM(tSales23[sales])", "int"), ("PivotTable says 2,200: difference =SUM(tSales23[sales])-2200", "=SUM(tSales23[sales])-2200", "int")]),
    T("3.6.24", "PivotTable and Power Query Quick Reference", "Where each thing lives.",
      data=[["Need", "Where"], ["Year / band / flag column", "Power Query > Add Column"], ["Summary before loading", "Power Query > Group By"],
            ["Distinct Count", "Data Model PivotTable > Value Field Settings"], ["YTD, growth, share", "Show Values As"], ["Ratios", "Formulas beside the PivotTable"]]),
])

MODULES = [m31, m32, m33, m34, m35, A6, B6]
