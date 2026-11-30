"""Week 3 tutor practicals, part A: 3.1 databases, 3.2 SQL, 3.3 ODBC, 3.4 merge/append, 3.5 Data Model, 3.6 pivots & KPIs.

The SuperMart shop database (customers 12, products 12, stores 8, orders 30) is built from pdata. SQL results are produced by
running each query on an in-memory SQLite copy, so every result grid and every number in the text is computed, never typed."""
import random
import sqlite3
from datetime import date as D

import pandas as pd

from pdata import HOSP, PRODUCTS, RETAIL, STORES, UNIV, _retail, blk, fmts_of, names, rows
from pkit import M, T


def grid(df):
    return rows(df)


def ng(x):
    return f"₦{x:,.0f}"


# ------------------------------------------------------------------------------------------- the shop database
_rng = random.Random(303)
_cities = ["Lagos", "Lagos", "Ibadan", "Abuja", "Abuja", "Port Harcourt", "Enugu", "Kano", "Lagos", "Abuja", "Port Harcourt", "Uyo"]
CUST = pd.DataFrame({"customer_id": [f"C{i:03d}" for i in range(1, 13)], "name": names(_rng, 12), "city": _cities,
                     "segment": [_rng.choice(["Retail", "Retail", "Corporate"]) for _ in range(12)],
                     "joined": [f"{_rng.choice([2022, 2023, 2024])}-{_rng.randint(1, 12):02d}-{_rng.randint(1, 28):02d}" for _ in range(12)]})
PROD = PRODUCTS.rename(columns={"ProductID": "product_id", "Product": "product", "Category": "category", "UnitPrice": "unit_price",
                                "UnitCost": "unit_cost"})
STOR = STORES.rename(columns={"StoreID": "store_id", "Store": "store", "City": "city", "Zone": "zone", "Opened": "opened",
                              "FloorSqm": "floor_sqm"})
_r = RETAIL.head(30)
_wts = [6, 4, 3, 3, 2, 2, 2, 2, 2, 2, 2]   # C012 (Uyo) never orders
ORD = pd.DataFrame({"order_id": _r.OrderID, "customer_id": _rng.choices(list(CUST.customer_id[:11]), weights=_wts, k=30),
                    "order_date": [str(d) for d in _r.OrderDate], "store_id": _r.Store.map(dict(zip(STORES.Store, STORES.StoreID))),
                    "product_id": _r.Product.map(dict(zip(PRODUCTS.Product, PRODUCTS.ProductID))), "qty": _r.Qty, "sales": _r.Sales,
                    "returned": "No"}).reset_index(drop=True)
ORD.loc[_rng.sample(range(30), 3), "returned"] = "Yes"
_TYPES = {"customers": "customer_id TEXT PRIMARY KEY, name TEXT, city TEXT, segment TEXT, joined TEXT",
          "products": "product_id TEXT PRIMARY KEY, product TEXT, category TEXT, unit_price INTEGER, unit_cost INTEGER",
          "stores": "store_id TEXT PRIMARY KEY, store TEXT, city TEXT, zone TEXT, opened INTEGER, floor_sqm INTEGER",
          "orders": "order_id TEXT PRIMARY KEY, customer_id TEXT REFERENCES customers(customer_id), order_date TEXT, "
                    "store_id TEXT REFERENCES stores(store_id), product_id TEXT REFERENCES products(product_id), qty INTEGER, "
                    "sales INTEGER, returned TEXT"}
TABLES = {"customers": CUST, "products": PROD, "stores": STOR, "orders": ORD}


def _lit(v):
    v = v.item() if hasattr(v, "item") else v
    return "'" + str(v).replace("'", "''") + "'" if isinstance(v, str) else str(v)


SETUP = []
for _t, _df in TABLES.items():
    SETUP.append(f"CREATE TABLE {_t} ({_TYPES[_t]});")
for _t, _df in TABLES.items():
    SETUP += [f"INSERT INTO {_t} VALUES ({', '.join(_lit(v) for v in r)});" for r in _df.itertuples(index=False)]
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


def _fmt(v):
    return f"{v:,}" if isinstance(v, int) and abs(v) >= 1000 else str(v)


def first(res, k=3):
    """Short 'you should see' text from a result grid."""
    n = len(res) - 1
    lead = "; ".join(" ".join(_fmt(v) for v in r) for r in res[1:k + 1])
    return f"{n} row{'s' * (n != 1)}: {lead}{' …' if n > k else ''}"


def rfmts(res):
    return {h: "naira" for h in res[0] if str(h).lower() in ("sales", "total", "net_sales", "unit_price", "avg_sale")}


def sql(c, title, note, q, see=None, tasks=None, extra=None, k=3):
    res = run(q)
    data = [code(q)] + (extra or [])
    return T(c, title, note, data=data, tasks=tasks, steps=[("DB Browser > Execute SQL > paste the query > Run (F5)", see or first(res, k))],
             result=res, result_fmts=rfmts(res))


SF = {"sales": "naira", "unit_price": "naira", "unit_cost": "naira"}
_flat = ORD.merge(CUST, on="customer_id")[["order_id", "order_date", "name", "city", "segment", "sales"]].sort_values("order_id")
_top = ORD.customer_id.value_counts()
_topc = _top.index[0]
_topn = CUST.set_index("customer_id").name[_topc]
_lag = ORD.merge(CUST, on="customer_id").query("city == 'Lagos'")
_never = sorted(set(CUST.customer_id) - set(ORD.customer_id))
m31 = M("3.1 Database Basics", "Module 3.1 Database Basics", [
    T("3.1.1", "What Is a Database?", "A database stores data in linked tables and answers questions about them. SuperMart's shop "
      "database has four tables: customers, products, stores and orders (two shown here).",
      data=[blk(CUST, table="tCustomers", caption="customers ({n} rows)"), blk(ORD, table="tOrders", caption="orders ({n} rows)", fmts=SF)]),
    T("3.1.2", "Tables, Rows and Fields", "Table = one kind of thing. Row (record) = one item. Field (column) = one fact about it.",
      data=[blk(CUST)], tasks=[("Rows (records) =ROWS({customer_id:})", "=ROWS({customer_id:})", "int"),
                              ("Fields =COLUMNS({customer_id}{h}:{joined}{h})", "=COLUMNS({customer_id}{h}:{joined}{h})", "int")]),
    T("3.1.3", "Primary Keys", "A primary key is unique and never blank: one row per value.", data=[blk(CUST)],
      tasks=[("Is customer_id unique? =ROWS({customer_id:})=ROWS(UNIQUE({customer_id:}))", "=ROWS({customer_id:})=ROWS(UNIQUE({customer_id:}))", "gen"),
             ("Is city a good key? =ROWS({city:})=ROWS(UNIQUE({city:}))", "=ROWS({city:})=ROWS(UNIQUE({city:}))", "gen")]),
    T("3.1.4", "Foreign Keys", "orders.customer_id points to customers.customer_id. Every value must exist on the other side.",
      data=[blk(ORD, ["order_id", "customer_id", "order_date", "sales"], fmts=SF), blk(CUST, ["customer_id", "name", "city"])],
      tasks=[("Does the first order's customer exist? =COUNTIF({2:customer_id:},{customer_id@1})>0", "=COUNTIF({2:customer_id:},{customer_id@1})>0", "gen"),
             ("Orders whose customer is missing =SUMPRODUCT(--(COUNTIF({2:customer_id:},{customer_id:})=0))",
              "=SUMPRODUCT(--(COUNTIF({2:customer_id:},{customer_id:})=0))", "int"),
             ("Customers with no order yet =SUMPRODUCT(--(COUNTIF({customer_id:},{2:customer_id:})=0))",
              "=SUMPRODUCT(--(COUNTIF({customer_id:},{2:customer_id:})=0))", "int")]),
    T("3.1.5", "Relational versus Flat Files", f"A flat file repeats the customer's details on every order. Here {_topn} is typed "
      f"{_top.iloc[0]} times, with the city and segment each time; a relational design stores them once.",
      data=[blk(_flat, caption="Flat file: orders with customer details copied in", fmts=SF)],
      tasks=[(f'Times "{_topn}" is typed =COUNTIF({{name:}},"{_topn}")', f'=COUNTIF({{name:}},"{_topn}")', "int"),
             ("Customer cells in the flat file (name, city, segment) =ROWS({name:})*3", "=ROWS({name:})*3", "int")]),
    T("3.1.6", "Why Relational Databases?", f"Change once, correct everywhere: if {_topn} moves city you edit ONE customers row, "
      f"not {_top.iloc[0]} order rows."),
    T("3.1.7", "Relational Databases as Data Grows", "Flat files grow wide and repeat; related tables stay small.",
      data=[[["Orders", "Customers", "Flat file: customer cells", "Relational: customer cells"], [30, 12, 90, 36], [60000, 4000, 180000, 12000]]][0],
      tasks=[("Cells saved at 60,000 orders =D~2-E~2", "=D~2-E~2", "int")]),
    T("3.1.8", "How the SuperMart Online Tables Link", "Fact table in the middle (orders), lookups around it (customers, products, stores).",
      data=[[["Table", "Rows", "Key", "Links to"], ["orders", len(ORD), "order_id", "customers, products, stores"], ["customers", len(CUST), "customer_id", "orders"],
             ["products", len(PROD), "product_id", "orders"], ["stores", len(STOR), "store_id", "orders"]]][0]),
    T("3.1.9", "Database Data Types", "SQLite types: TEXT, INTEGER, REAL. Dates are usually stored as TEXT 'yyyy-mm-dd'.",
      data=[[["Field", "Type", "Example"], ["customer_id", "TEXT", CUST.customer_id[0]], ["qty", "INTEGER", int(ORD.qty[0])],
             ["sales", "INTEGER", int(ORD.sales[0])], ["avg price", "REAL", 2.5], ["order_date", "TEXT", ORD.order_date[0]]]][0]),
    sql("3.1.10", "Views", "A view is a saved query that behaves like a table.",
        "CREATE VIEW IF NOT EXISTS lagos_orders AS\nSELECT o.* FROM orders o JOIN customers c ON c.customer_id = o.customer_id\nWHERE c.city = 'Lagos';\n"
        "SELECT * FROM lagos_orders;", f"{len(_lag)} orders from Lagos customers"),
    T("3.1.11", "Star Schema versus the Recording Design", "Recording design (OLTP) is many small tables for typing in data. "
      "Star schema is one fact table plus dimension tables for analysis.",
      data=[[["", "Recording design", "Star schema"], ["Purpose", "Capture transactions", "Analyse"], ["Tables", "Many, normalised", "1 fact + dimensions"],
             ["Example", "orders, order_lines, payments", "fSales + dDate, dStore, dProduct"]]][0]),
])

_q11 = run("SELECT store_id, COUNT(*) AS orders, SUM(sales) AS total FROM orders GROUP BY store_id")
_sid = _q11[1][0]
m32 = M("3.2 SQL with SQLite", "Module 3.2 SQL with SQLite", [
    T("3.2.1", "What Is SQL?", "SQL asks a database a question: which columns (SELECT), from where (FROM), which rows (WHERE)."),
    T("3.2.2", "What Is SQLite?", "SQLite is a whole database in one file. DB Browser for SQLite is the free tool we use.",
      data=[code(SETUP, "Setup script: creates the SuperMart shop database")],
      steps=[("DB Browser > New Database > save as shop.db > Cancel the table dialog > Execute SQL > paste the setup script > Run > Write Changes",
              ", ".join(f"{t} ({len(d)} rows)" for t, d in TABLES.items()))]),
    T("3.2.3", "Tools for Running SQLite Queries", "DB Browser (point and click), the sqlite3 command line, or Excel through ODBC."),
    T("3.2.4", "Look Around: the Database Structure Tab", "Database Structure lists tables, columns and types.",
      steps=[("Open shop.db > Database Structure > expand orders", ", ".join(f"{r[1]} {r[2]}" for r in DB.execute("PRAGMA table_info(orders)")))]),
    T("3.2.5", "Browse Data: Look Before You Query", "Always look at the rows before writing a query.",
      steps=[("Browse Data > Table: orders", f"{len(ORD)} rows, from {ORD.order_id.iloc[0]} to {ORD.order_id.iloc[-1]} (shown in 3.1.1)")]),
    sql("3.2.6", "SELECT and FROM", "Pick columns from a table.", "SELECT order_id, order_date, sales\nFROM orders;"),
    sql("3.2.7", "Filtering Rows with WHERE", "Keep rows that pass a test. Text goes in 'single quotes'.",
        "SELECT order_id, product_id, qty, sales\nFROM orders\nWHERE store_id = 'ST01';"),
    sql("3.2.8", "Combining Conditions: AND, OR, NOT", "AND = both true, OR = either, NOT = flip.",
        "SELECT order_id, store_id, sales, returned\nFROM orders\nWHERE sales >= 200000 AND NOT returned = 'Yes';"),
    sql("3.2.9", "Sorting with ORDER BY", "ASC smallest first, DESC largest first.", "SELECT order_id, product_id, sales\nFROM orders\nORDER BY sales DESC;"),
    sql("3.2.10", "Limiting Rows with LIMIT", "LIMIT n keeps the first n rows: top-N with ORDER BY.",
        "SELECT order_id, product_id, sales\nFROM orders\nORDER BY sales DESC\nLIMIT 5;", k=5),
    sql("3.2.11", "Aggregating with GROUP BY", "One row per group with SUM / COUNT / AVG.",
        "SELECT store_id, COUNT(*) AS orders, SUM(sales) AS total\nFROM orders\nGROUP BY store_id;",
        extra=[blk(ORD, ["order_id", "store_id", "sales"], caption="Excel twin: the orders", fmts=SF)],
        tasks=[(f'Excel twin: {_sid} total =SUMIF({{2:store_id:}},"{_sid}",{{2:sales:}})', f'=SUMIF({{2:store_id:}},"{_sid}",{{2:sales:}})', "naira"),
               (f'{_sid} orders =COUNTIF({{2:store_id:}},"{_sid}")', f'=COUNTIF({{2:store_id:}},"{_sid}")', "int")]),
    sql("3.2.12", "Joining Two Tables on a Key", "JOIN … ON matches rows on the key.",
        "SELECT o.order_id, c.name, c.city, o.sales\nFROM orders o\nJOIN customers c ON c.customer_id = o.customer_id;"),
    sql("3.2.13", "Removing Duplicates with DISTINCT", "DISTINCT keeps one copy of each row.", "SELECT DISTINCT customer_id\nFROM orders\nORDER BY customer_id;",
        f"{ORD.customer_id.nunique()} customers have ordered ({', '.join(_never)} never ordered)"),
    sql("3.2.14", "Writing a Multi-Line Query", "One clause per line; order is always SELECT, FROM, JOIN, WHERE, GROUP BY, ORDER BY, LIMIT.",
        "SELECT c.city, COUNT(*) AS orders, SUM(o.sales) AS net_sales\nFROM orders o\nJOIN customers c ON c.customer_id = o.customer_id\n"
        "WHERE o.returned = 'No'\nGROUP BY c.city\nORDER BY net_sales DESC;"),
    T("3.2.15", "From a Quick Query to Analysis in Excel", "Copy the result grid into Excel (or export CSV) and finish there. The result of "
      "a store query, pasted:",
      data=[dict(rows=run("SELECT s.store, SUM(o.sales) AS total FROM orders o JOIN stores s ON s.store_id = o.store_id GROUP BY s.store ORDER BY total DESC"),
                 fmts={"total": "naira"})],
      steps=[("Run the query > click the result grid > Ctrl+A > Ctrl+C > paste into Excel", "Two columns ready for a chart")],
      tasks=[("Top store's share of total =C~1/SUM(C~1:C~n)", "=C~1/SUM(C~1:C~n)", "pct")]),
])

_odbc = run("SELECT store_id, SUM(sales) AS total FROM orders GROUP BY store_id")
m33 = M("3.3 ODBC Connections", "Module 3.3 ODBC Connections", [
    T("3.3.1", "What Is ODBC?", "ODBC is a standard 'plug' that lets Excel talk to databases (SQLite, SQL Server, MySQL …)."),
    T("3.3.2", "ODBC Drivers", "Each database needs its driver. Install the SQLite3 ODBC driver (64-bit for 64-bit Excel).",
      steps=[("Windows search: ODBC Data Sources (64-bit) > Drivers tab", "SQLite3 ODBC Driver is listed")]),
    T("3.3.3", "Configuring a Connection in Excel", "Create a DSN once, reuse it.",
      steps=[("ODBC Data Sources > User DSN > Add > SQLite3 ODBC Driver > Data Source Name: shop > Database Name: browse to shop.db > OK", "DSN 'shop' appears"),
             ("Excel: Data > Get Data > From Other Sources > From ODBC > DSN: shop > OK", "The Navigator shows customers, orders, products, stores")]),
    T("3.3.4", "Authentication and Credential Security", "SQLite has no password; server databases do. Never type passwords into the SQL text or the workbook.",
      steps=[("Data > Get Data > Data Source Settings", "Saved credentials live here, not in the file")]),
    T("3.3.5", "Importing a Whole Table versus Writing SQL", "Whole table = everything; SQL = only what you need.",
      data=[code("SELECT store_id, SUM(sales) AS total FROM orders GROUP BY store_id")],
      steps=[("From ODBC > DSN shop > Advanced options > paste the SQL > OK", f"{len(_odbc) - 1} rows instead of {len(ORD)}")],
      result=_odbc, result_fmts={"total": "naira"}),
    T("3.3.6", "Refreshing Database Queries", "Data > Refresh All re-runs the query and pulls new rows.",
      data=[code(f"INSERT INTO orders VALUES ('SM-1031','{_never[0]}','2025-03-01','ST07','P03',2,76000,'No');")],
      steps=[("Run the INSERT in DB Browser > Write Changes", f"orders has {len(ORD) + 1} rows"),
             ("Excel > Data > Refresh All", f"The loaded table now shows SM-1031 ({_never[0]}'s first order)")]),
    T("3.3.7", "Troubleshooting ODBC Errors", "Most errors are one of three things.",
      data=[[["Message", "Usual cause", "Fix"], ["Data source name not found", "32/64-bit mismatch", "Use the 64-bit ODBC tool and driver"],
             ["Unable to open database file", "Moved or renamed .db", "Edit the DSN path"], ["Database is locked", "DB Browser has unsaved changes", "Write Changes or close DB Browser"]]][0]),
    T("3.3.8", "Another Route: Export a Table to CSV", "No driver? Export CSV and use Data > From Text/CSV.",
      steps=[("DB Browser > File > Export > Table(s) as CSV > orders", "orders.csv"), ("Excel > Data > From Text/CSV > orders.csv > Load", f"{len(ORD)} rows in a table")]),
    T("3.3.9", "Analyse the Imported Table in Excel", "Once imported it is a normal Excel table.", data=[blk(ORD, table="tOrdersOdbc", fmts=SF)],
      tasks=[(f'Sales at {_sid} =SUMIFS(tOrdersOdbc[sales],tOrdersOdbc[store_id],"{_sid}")', f'=SUMIFS(tOrdersOdbc[sales],tOrdersOdbc[store_id],"{_sid}")', "naira"),
             (f'Orders by {_topc} =COUNTIF(tOrdersOdbc[customer_id],"{_topc}")', f'=COUNTIF(tOrdersOdbc[customer_id],"{_topc}")', "int"),
             ('Returned orders =COUNTIF(tOrdersOdbc[returned],"Yes")', '=COUNTIF(tOrdersOdbc[returned],"Yes")', "int")]),
])

# ------------------------------------------------------------------------------------------- 3.4 merge / append
LO = ORD[["order_id", "customer_id", "order_date", "sales"]].head(12).copy()
LO.loc[[4, 9], "customer_id"] = ["C099", "C077"]          # two orders keyed to customers that do not exist
LC = CUST[["customer_id", "name", "city", "segment"]]


def join(how):
    if how == "anti":
        return LO[~LO.customer_id.isin(LC.customer_id)]
    return LO.merge(LC, on="customer_id", how=how).sort_values(["order_id"], na_position="last")


def two(t1, t2):
    return [blk(LO, table=t1, caption="Orders extract", fmts=SF), blk(LC, table=t2, caption="Customers")]


def mtopic(c, title, note, kind, t1, t2):
    out = join({"Inner": "inner", "Left Outer": "left", "Full Outer": "outer", "Left Anti": "anti"}[kind])
    return T(c, title, note, data=two(t1, t2),
             steps=[(f"Load {t1} and {t2} to Power Query (Close & Load To > Only Create Connection)", "Two connection-only queries"),
                    (f"Select {t1} > Home > Merge Queries > {t2}; click customer_id in both > Join Kind: {kind} > OK > expand name, city, segment",
                     f"{len(out)} rows")],
             result=grid(out), result_fmts=fmts_of(out))


_nm = len(LO[~LO.customer_id.isin(LC.customer_id)])
_agg = LC[["customer_id", "name"]].merge(ORD.groupby("customer_id").sales.agg(["sum", "count"]).reset_index(), how="left")
_agg.columns = ["customer_id", "name", "Sum of sales", "Count of orders"]
_dupe = pd.concat([LC.head(6), LC.iloc[[1]].assign(name=LC.name[1] + " (old)")]).sort_values("customer_id")
_o6 = ORD[["order_id", "customer_id", "sales"]].head(10)
_inflate = _o6.merge(_dupe, on="customer_id")
_rm = RETAIL.copy()
_rm["Month"] = pd.to_datetime(_rm.OrderDate).dt.month
_mcols = ["OrderID", "OrderDate", "Store", "Category", "Sales"]
JAN, FEB, MAR = (_rm[_rm.Month == m][_mcols].head(8) for m in (1, 2, 3))
_q1 = pd.concat([JAN, FEB, MAR])
_dirty = ORD[["order_id", "customer_id", "sales"]].head(8).copy()
_dirty["customer_id"] = [" " + _dirty.customer_id[0].lower(), _dirty.customer_id[1] + " ", _dirty.customer_id[2], _dirty.customer_id[3].lower(),
                         _dirty.customer_id[4], " " + _dirty.customer_id[5], _dirty.customer_id[6], _dirty.customer_id[7]]
_clean_ok = sum(k in set(LC.customer_id) for k in _dirty.customer_id)
_exact_ok = sum(k.strip().upper() == k for k in _dirty.customer_id)
m34 = M("3.4 Merge & Append", "Module 3.4 Merge & Append", [
    T("3.4.1", "Merge versus Append", "Merge adds COLUMNS (like a lookup). Append adds ROWS (stacks tables).",
      data=[[["", "Merge", "Append"], ["Adds", "Columns", "Rows"], ["Needs", "A matching key", "The same column names"], ["Excel twin", "XLOOKUP", "Copy-paste underneath"]]][0]),
    mtopic("3.4.2", "Inner Join", f"Only rows that match on both sides. {_nm} orders point to customers that do not exist (C099, C077), so they "
           "disappear.", "Inner", "tLeft", "tRight"),
    mtopic("3.4.3", "Left Outer Join", "All rows from the first table; blanks where nothing matches.", "Left Outer", "tLeft2", "tRight2"),
    mtopic("3.4.4", "Full Outer Join", "Everything from both sides: orders with no customer AND customers with no order.", "Full Outer", "tLeft3", "tRight3"),
    mtopic("3.4.5", "Left Anti Join", "Rows in the first table with NO match: the problem rows to fix.", "Left Anti", "tLeft4", "tRight4"),
    T("3.4.6", "Expanding versus Aggregating After a Merge", "Expand = one row per match. Aggregate = one number per customer (e.g. Sum).",
      data=[blk(LC, ["customer_id", "name"], table="tRight5", caption="Customers"),
            blk(ORD, ["order_id", "customer_id", "sales"], table="tSales5", caption="All 30 orders", fmts=SF)],
      steps=[("Merge tRight5 with tSales5 on customer_id (Left Outer) > click the expand icon > Aggregate > Sum of sales and Count of order_id",
              f"{len(LC)} rows, one per customer; {_never[0]} shows null")],
      result=grid(_agg), result_fmts={"Sum of sales": "naira"}),
    T("3.4.7", "The Cartesian Product Trap", f"If the lookup key is NOT unique, rows multiply and totals inflate. {LC.customer_id[1]} appears twice "
      "in this customer list (an old record was never deleted).",
      data=[blk(_o6, caption="Orders", fmts=SF), blk(_dupe, ["customer_id", "name", "city"], caption="Customers (with a duplicate)",
                                                   hl=[(i + 1, "customer_id") for i in range(len(_dupe)) if _dupe.customer_id.iloc[i] == LC.customer_id[1]])],
      tasks=[("Correct total =SUM({sales:})", "=SUM({sales:})", "naira"),
             (f'Times {LC.customer_id[1]} appears in the lookup =COUNTIF({{2:customer_id:}},"{LC.customer_id[1]}")', f'=COUNTIF({{2:customer_id:}},"{LC.customer_id[1]}")', "int")],
      steps=[("Merge the orders with the customer list on customer_id > expand name",
              f"{len(_inflate)} rows instead of {len(_o6[_o6.customer_id.isin(_dupe.customer_id)])}; total {ng(_inflate.sales.sum())} "
              f"instead of {ng(_o6[_o6.customer_id.isin(_dupe.customer_id)].sales.sum())}")]),
    T("3.4.8", "Appending Two Tables", "Same columns, stacked: January and February extracts.",
      data=[blk(JAN, table="tJan", caption="January"), blk(FEB, table="tFeb", caption="February")],
      steps=[("Load both as connections > Home > Append Queries as New > tJan + tFeb", f"{len(JAN) + len(FEB)} rows, January first")],
      result=grid(pd.concat([JAN, FEB])), result_fmts=fmts_of(JAN)),
    T("3.4.9", "Appending Three or More Tables", "Append > Three or more tables, or From Folder for many files.",
      data=[blk(t, ["OrderID", "Store", "Sales"], table=n, caption=c) for t, n, c in ((JAN, "tQtr1", "Jan"), (FEB, "tQtr2", "Feb"), (MAR, "tQtr3", "Mar"))],
      steps=[("Append Queries as New > Three or more tables > add tQtr1, tQtr2, tQtr3", f"{len(_q1)} rows, total {ng(_q1.Sales.sum())}")],
      result=grid(_q1[["OrderID", "Store", "Sales"]]), result_fmts={"Sales": "naira"}),
    T("3.4.10", "Cleaning Join Keys Before Merging", "' c003' and 'C003' do not match in Power Query. Trim and Uppercase both keys first.",
      data=[blk(_dirty, caption="Orders with messy keys", fmts=SF), blk(LC, ["customer_id", "name"], caption="Customers")],
      tasks=[dict(label="Keys already clean =SUMPRODUCT(--EXACT({customer_id:},UPPER(TRIM({customer_id:}))))",
                  formula="=SUMPRODUCT(--EXACT({customer_id:},UPPER(TRIM({customer_id:}))))", fmt="int", ans=_exact_ok),
             ("Cleaned key, first row =UPPER(TRIM({customer_id@1}))", "=UPPER(TRIM({customer_id@1}))", "gen")],
      steps=[("Merge before cleaning", f"Only {_exact_ok} of {len(_dirty)} rows find a name"),
             ("Power Query: select customer_id > Transform > Format > Trim, then Uppercase > merge again", f"All {len(_dirty)} rows match")]),
])

# ------------------------------------------------------------------------------------------- 3.5 Data Model
FACT = ORD[["order_id", "order_date", "store_id", "product_id", "qty", "sales"]].copy()
FACT["order_date"] = pd.to_datetime(FACT.order_date).dt.date
DIM = STOR
_s1 = int((FACT.store_id == "ST01").sum())
m35 = M("3.5 Data Model & Star", "Module 3.5 Data Model & Star Schema", [
    T("3.5.1", "What Is the Excel Data Model?", "A database inside the workbook: several tables joined by relationships, used by PivotTables.",
      data=[blk(FACT, table="fSales", caption="Fact: orders"), blk(DIM, table="dStore", caption="Dimension: stores")],
      steps=[("Click in fSales > Insert > PivotTable > tick 'Add this data to the Data Model' > OK", "Field List shows an 'All' tab"),
             ("Do the same for dStore (Data > Relationships comes next)", "Both tables are in the Data Model")]),
    T("3.5.2", "Relationships and Cardinality", "One store (dStore, unique) → many sales (fSales). One-to-many, from the dimension to the fact.",
      data=[blk(FACT, ["order_id", "store_id", "sales"]), blk(DIM, ["store_id", "store", "zone"])],
      tasks=[("Is store_id unique on the 'one' side? =ROWS({2:store_id:})=ROWS(UNIQUE({2:store_id:}))", "=ROWS({2:store_id:})=ROWS(UNIQUE({2:store_id:}))", "gen"),
             ('Sales rows for ST01 (the \'many\' side) =COUNTIF({store_id:},"ST01")', '=COUNTIF({store_id:},"ST01")', "int")],
      steps=[("Data > Relationships > New: fSales[store_id] → dStore[store_id]", "Relationship created (many-to-one)")]),
    T("3.5.3", "Fact Tables in the Data Model", "Fact = events with numbers (one row per sale). Long and thin, only keys and numbers.",
      data=[blk(FACT)], tasks=[("Total sales =SUM({sales:})", "=SUM({sales:})", "naira"), ("Units sold =SUM({qty:})", "=SUM({qty:})", "int")]),
    T("3.5.4", "Dimension Tables in the Data Model", "Dimension = descriptions (store name, zone, product category). Short and wide; used to slice the facts.",
      data=[blk(DIM, caption="dStore"), blk(PROD, caption="dProduct")]),
    T("3.5.5", "The Date Table", "One row per day, no gaps, with Year / Month columns. Build it with SEQUENCE.",
      data=[dict(rows=[["Start", "Days"], [D(2025, 1, 1), 14]], fmts={"Start": "date"})],
      tasks=[dict(label="Dates =SEQUENCE(C~1,1,B~1)", formula="=SEQUENCE(C~1,1,B~1)", fmt="date", spill=True),
             ('Month name of the start =TEXT(B~1,"mmm")', '=TEXT(B~1,"mmm")', "gen")],
      steps=[("Power Pivot > Design > Date Table > New (or load your SEQUENCE table) > Mark as Date Table", "dDate with Year, Month, Day columns")]),
    T("3.5.6", "Hiding, Sorting and Arranging Model Fields", "Hide keys from users; sort Month by month number.",
      steps=[("Power Pivot > Diagram View > right-click fSales[store_id] > Hide from Client Tools", "store_id no longer shows in the Field List"),
             ("Data View > dDate > select Month > Sort by Column > MonthNumber", "Jan, Feb, Mar instead of Apr, Aug, Dec …")]),
    T("3.5.7", "Why Relationships Beat VLOOKUP Columns", f"VLOOKUP copies the zone into every fact row ({len(FACT)} copies); a relationship stores "
      f"it once per store ({len(DIM)}).",
      data=[blk(FACT, ["order_id", "store_id", "sales"]), blk(DIM, ["store_id", "store", "zone"])],
      tasks=[("Old way: zone of row 1 =VLOOKUP({store_id@1},{2:store_id}{2:1}:{2:zone}{2:n},3,FALSE)", "=VLOOKUP({store_id@1},{2:store_id}{2:1}:{2:zone}{2:n},3,FALSE)", "gen"),
             ("Extra cells VLOOKUP adds (one per fact row) =ROWS({order_id:})", "=ROWS({order_id:})", "int")]),
])

# ------------------------------------------------------------------------------------------- 3.6 Data Model pivots and KPIs
_rng6 = random.Random(606)
_y24 = _retail(64, seed=12)
_y24["OrderDate"] = [D(2024, d.month, d.day) for d in _y24.OrderDate]
_y24["OrderID"] = [f"SM-{101 + i:04d}" for i in range(len(_y24))]
S2 = pd.concat([_y24, RETAIL]).reset_index(drop=True)
SALES = pd.DataFrame({"order_id": S2.OrderID, "date": S2.OrderDate, "store": S2.Store, "zone": S2.Zone, "category": S2.Category,
                      "customer_id": [f"C{_rng6.randint(1, 30):03d}" for _ in range(len(S2))], "sales": S2.Sales,
                      "returned": [("Yes" if _rng6.random() < 0.07 else "No") for _ in range(len(S2))]})
sdf = SALES.copy()
sdf["year"] = pd.to_datetime(sdf.date).dt.year
sdf["mon"] = pd.to_datetime(sdf.date).dt.month
s25 = sdf[sdf.year == 2025]
MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
REF = f"Use tSalesDM (the {len(SALES)} orders in 3.6.3)."


def by(col, val="sales", agg="sum", data=sdf, lab="Sum of sales"):
    g = data.groupby(col)[val].agg(agg)
    conv = (lambda v: round(float(v), 2)) if agg == "mean" else int
    tv = getattr(data[val], agg)() if agg != "nunique" else data[val].nunique()
    return [["Row Labels", lab]] + [[k, conv(v)] for k, v in g.items()] + [["Grand Total", conv(tv)]]


def ref(c, title, note, **kw):
    return T(c, title, f"{note} {REF}", **kw)


_ret = sdf.index[sdf.returned == "Yes"][0] + 1
_net = int(sdf[sdf.returned == "No"].sales.sum())
_zone25 = s25.groupby("zone").sales.sum()
_st25 = s25.groupby("store").sales.agg(["sum", "count"]).reset_index()
_st25.columns = ["Store", "Sales", "Orders"]
_band = pd.cut(sdf.sales, [0, 49999, 199999, 10 ** 9], labels=["Small", "Medium", "Large"])
_gb = sdf.groupby("store").sales.agg(["sum", "count"]).reset_index()
_gb.columns = ["store", "total", "orders"]
_fz = FACT.merge(DIM, on="store_id").groupby("zone").sales.sum()
A6 = M("3.6A Data Model Pivots", "Module 3.6 Data Model PivotTables (part A)", [
    T("3.6.1", "What Is Power Pivot?", "Power Pivot is the window for the Data Model: tables, relationships, Date table."),
    T("3.6.2", "Enabling the Power Pivot Add-in", "Turn it on once.",
      steps=[("File > Options > Add-ins > Manage: COM Add-ins > Go > tick Microsoft Power Pivot for Excel > OK", "A Power Pivot tab appears")]),
    T("3.6.3", "Adding Tables to the Data Model", "Power Pivot > Add to Data Model. tSalesDM holds two years of orders (Jan-Jun 2024 and "
      "Jan-Jun 2025); every 3.6 topic uses it.", data=[blk(SALES, table="tSalesDM", caption="Raw data: {n} orders, 2024 and 2025 (tSalesDM)")],
      steps=[("Click in tSalesDM > Power Pivot > Add to Data Model", f"The Power Pivot window opens with {len(SALES)} rows")]),
    ref("3.6.4", "A PivotTable from the Data Model", "Insert > PivotTable > From Data Model.",
        steps=[("Power Pivot window > Home > PivotTable > New Worksheet; store to Rows, sales to Values", "Sum of sales per store (both years)")],
        result=by("store"), result_fmts={"Sum of sales": "naira"}),
    T("3.6.5", "Fields from Several Related Tables", "With a relationship, Rows can come from the dimension and Values from the fact.",
      data=[blk(FACT, ["order_id", "store_id", "sales"], table="fSales6"), blk(DIM, ["store_id", "store", "zone"], table="dStore6")],
      steps=[("Add both to the Data Model > Data > Relationships > fSales6[store_id] → dStore6[store_id]", "Relationship created"),
             ("PivotTable from the Data Model: dStore6[zone] to Rows, fSales6[sales] to Values", ", ".join(f"{k} {ng(v)}" for k, v in _fz.items()))],
      result=[["Row Labels", "Sum of sales"]] + [[k, int(v)] for k, v in _fz.items()] + [["Grand Total", int(_fz.sum())]], result_fmts={"Sum of sales": "naira"}),
    ref("3.6.6", "Helper Columns with Custom Column", "Power Query > Add Column > Custom Column: Year = Date.Year([date]).",
        steps=[("tSalesDM > From Table/Range > Add Column > Custom Column: name year, formula Date.Year([date])", f"2024 for the first {len(_y24)} rows, then 2025")],
        tasks=[("Excel twin for row 1 =YEAR(INDEX(tSalesDM[date],1))", "=YEAR(INDEX(tSalesDM[date],1))", "gen")]),
    ref("3.6.7", "A Net / Not Net Flag with Conditional Column", "Conditional Column: if returned = Yes then 'Not net' else 'Net'.",
        steps=[("Add Column > Conditional Column: name flag; if returned equals Yes then Not net, else Net",
                f"{(sdf.returned == 'Yes').sum()} rows are Not net")],
        tasks=[(f'Excel twin for order {sdf.order_id[_ret - 1]} (row {_ret}) =IF(INDEX(tSalesDM[returned],{_ret})="Yes","Not net","Net")',
                f'=IF(INDEX(tSalesDM[returned],{_ret})="Yes","Not net","Net")', "gen")]),
    ref("3.6.8", "Filtering the PivotTable to Net Sales", "Put flag (or returned) in Filters and choose Net (No).",
        tasks=[('Net sales (both years) =SUMIFS(tSalesDM[sales],tSalesDM[returned],"No")', '=SUMIFS(tSalesDM[sales],tSalesDM[returned],"No")', "naira")],
        steps=[("PivotTable: returned to Filters > No; sales to Values", ng(_net))]),
    ref("3.6.9", "Summarise Values By: Sum, Count and Average", "Value Field Settings > Summarise Values By.",
        steps=[("store to Rows; sales three times in Values: Sum, Count, Average", "One row per store with three numbers")],
        result=[["Row Labels", "Sum of sales", "Count of sales", "Average of sales"]] +
               [[k, int(g.sales.sum()), int(g.sales.count()), round(float(g.sales.mean()), 2)] for k, g in sdf.groupby("store")] +
               [["Grand Total", int(sdf.sales.sum()), int(sdf.sales.count()), round(float(sdf.sales.mean()), 2)]],
        result_fmts={"Sum of sales": "naira", "Average of sales": "naira"}),
    ref("3.6.10", "Distinct Count", "Distinct Count needs the Data Model (tick the box). It counts each customer once.",
        tasks=[("Excel twin: customers =ROWS(UNIQUE(tSalesDM[customer_id]))", "=ROWS(UNIQUE(tSalesDM[customer_id]))", "int"),
               ("Compare: Count of customer_id =COUNTA(tSalesDM[customer_id])", "=COUNTA(tSalesDM[customer_id])", "int")],
        steps=[("PivotTable with 'Add to Data Model' > customer_id to Values > Value Field Settings > Distinct Count", str(sdf.customer_id.nunique()))]),
    ref("3.6.11", "Show Values As: % of Grand Total", "Each zone as a share of 2025 sales.",
        steps=[("Filter year 2025; zone to Rows, sales to Values > Show Values As > % of Grand Total",
                ", ".join(f"{k} {v / _zone25.sum():.1%}" for k, v in _zone25.items()))],
        result=[["Row Labels", "% of Grand Total"]] + [[k, round(v / _zone25.sum(), 4)] for k, v in _zone25.items()] + [["Grand Total", 1.0]],
        result_fmts={"% of Grand Total": "pct"}),
    T("3.6.12", "Ratios Beside the PivotTable", "Build ratios with normal formulas next to a PivotTable result (2025, by store).",
      data=[blk(_st25)],
      tasks=[(f"Average order value, {_st25.Store[0]} =C~1/D~1", "=C~1/D~1", "naira"),
             (f"{_st25.Store[1]} share of sales =C~2/SUM(C~1:C~n)", "=C~2/SUM(C~1:C~n)", "pct")]),
    ref("3.6.13", "Bands with a Conditional Column", "Bands: under ₦50,000 Small, under ₦200,000 Medium, else Large.",
        steps=[("Add Column > Conditional Column: if sales < 50000 then Small, else if sales < 200000 then Medium, else Large",
                ", ".join(f"{k} {v}" for k, v in _band.value_counts().reindex(["Small", "Medium", "Large"]).items()) + " orders")],
        tasks=[('Excel twin for row 1 =IFS(INDEX(tSalesDM[sales],1)<50000,"Small",INDEX(tSalesDM[sales],1)<200000,"Medium",TRUE,"Large")',
                '=IFS(INDEX(tSalesDM[sales],1)<50000,"Small",INDEX(tSalesDM[sales],1)<200000,"Medium",TRUE,"Large")', "gen")]),
    ref("3.6.14", "Group By in Power Query", "Transform > Group By makes a summary table before loading.",
        steps=[("Transform > Group By: store; new column total = Sum of sales; orders = Count Rows", f"{len(_gb)} rows, one per store")],
        result=grid(_gb), result_fmts={"total": "naira"}),
])

_ym = sdf.pivot_table(index="mon", columns="year", values="sales", aggfunc="sum").reindex(range(1, 7))
MON = [["Month", "2024", "2025"]] + [[MN[m - 1], int(r[2024]), int(r[2025])] for m, r in _ym.iterrows()]
_zy = sdf.pivot_table(index="zone", columns="year", values="sales", aggfunc="sum").fillna(0)
ZY = [["Zone", "2024", "2025"]] + [[k, int(r[2024]), int(r[2025])] for k, r in _zy.iterrows()]
_hk = HOSP.head(40)[["PatientID", "Ward", "Diagnosis", "LOS", "Readmitted"]]
_uk = UNIV.head(30)[["MatricNo", "Faculty", "Level", "Total", "Grade"]]
_late = SALES.tail(3)
_pv = int(SALES.sales.sum() - _late.sales.sum())
B6 = M("3.6B KPIs & Time", "Module 3.6 KPIs and Time (part B)", [
    ref("3.6.15", "Years and Months from the Date Table", "Put Year in Columns and Month in Rows (from the Date table, sorted).",
        steps=[("PivotTable: year to Columns, month to Rows, sales to Values", f"Jan: {ng(MON[1][1])} (2024), {ng(MON[1][2])} (2025)")],
        result=MON + [["Grand Total", int(_ym[2024].sum()), int(_ym[2025].sum())]], result_fmts={"2024": "naira", "2025": "naira"}),
    T("3.6.16", "Year to Date with Running Total In", "Show Values As > Running Total In > Month. The PivotTable from 3.6.15:",
      data=[dict(rows=MON, fmts={"2024": "naira", "2025": "naira"})],
      tasks=[("Excel twin: YTD 2025 at Feb =SUM($D$~1:D~2)", "=SUM($D$~1:D~2)", "naira"), ("YTD 2025 at Jun =SUM($D$~1:D~6)", "=SUM($D$~1:D~6)", "naira")],
      steps=[("In the 3.6.15 PivotTable: Value Field Settings > Show Values As > Running Total In > month",
              "2025: " + ", ".join(ng(v) for v in _ym[2025].cumsum()[:3]) + " …")]),
    T("3.6.17", "Growth on Last Year with % Difference From", "Show Values As > % Difference From > year: (Previous).",
      data=[dict(rows=MON, fmts={"2024": "naira", "2025": "naira"})],
      tasks=[("Jan growth =(D~1-C~1)/C~1", "=(D~1-C~1)/C~1", "pct"), ("Half-year growth =(SUM(D~1:D~n)-SUM(C~1:C~n))/SUM(C~1:C~n)",
                                                                    "=(SUM(D~1:D~n)-SUM(C~1:C~n))/SUM(C~1:C~n)", "pct")]),
    T("3.6.18", "Share by Zone with % of Column Total", "% of Column Total: each zone's share inside each year.",
      data=[dict(rows=ZY, fmts={"2024": "naira", "2025": "naira"})],
      tasks=[(f"{ZY[1][0]} share in 2025 =D~1/SUM(D~1:D~n)", "=D~1/SUM(D~1:D~n)", "pct"),
             (f"{ZY[1][0]} share in 2024 =C~1/SUM(C~1:C~n)", "=C~1/SUM(C~1:C~n)", "pct")]),
    T("3.6.19", "Naming and Formatting Value Fields", "Rename 'Sum of sales' to 'Sales (₦)' and set the number format in Value Field Settings.",
      steps=[("Value Field Settings > Custom Name: Sales (₦) > Number Format > Currency ₦ 0 dp", "Header and numbers stay after Refresh")]),
    ref("3.6.20", "Retail KPIs", "Sales, orders, average order value, return rate.",
        tasks=[("Sales =SUM(tSalesDM[sales])", "=SUM(tSalesDM[sales])", "naira"), ("Orders =ROWS(tSalesDM[sales])", "=ROWS(tSalesDM[sales])", "int"),
               ("Average order value =SUM(tSalesDM[sales])/ROWS(tSalesDM[sales])", "=SUM(tSalesDM[sales])/ROWS(tSalesDM[sales])", "naira"),
               ('Return rate =COUNTIF(tSalesDM[returned],"Yes")/ROWS(tSalesDM[returned])', '=COUNTIF(tSalesDM[returned],"Yes")/ROWS(tSalesDM[returned])', "pct")]),
    T("3.6.21", "Hospital KPIs", "ALOS = bed-days ÷ discharges; readmission rate = readmitted ÷ discharges. 40 Mercyland discharges:",
      data=[blk(_hk)],
      tasks=[("ALOS =AVERAGE({LOS:})", "=AVERAGE({LOS:})", "dec2"), ('Readmission rate =COUNTIF({Readmitted:},"Yes")/ROWS({Readmitted:})',
                                                                   '=COUNTIF({Readmitted:},"Yes")/ROWS({Readmitted:})', "pct")]),
    T("3.6.22", "University KPIs", "Pass rate and average score. 30 Kingsway students:", data=[blk(_uk)],
      tasks=[('Pass rate (≥ 50) =COUNTIF({Total:},">=50")/COUNT({Total:})', '=COUNTIF({Total:},">=50")/COUNT({Total:})', "pct"),
             ("Average score =AVERAGE({Total:})", "=AVERAGE({Total:})", "dec1")]),
    ref("3.6.23", "Checking a PivotTable", f"Always tie the PivotTable Grand Total back to the source with SUM. A PivotTable built before the "
        f"last {len(_late)} orders were added (and never refreshed) says {ng(_pv)}.",
        tasks=[("Source total =SUM(tSalesDM[sales])", "=SUM(tSalesDM[sales])", "naira"),
               (f"Difference =SUM(tSalesDM[sales])-{_pv}", f"=SUM(tSalesDM[sales])-{_pv}", "naira")],
        steps=[("Right-click the PivotTable > Refresh", "The Grand Total now equals the SUM; difference 0")]),
    T("3.6.24", "PivotTable and Power Query Quick Reference", "Where each thing lives.",
      data=[[["Need", "Where"], ["Year / band / flag column", "Power Query > Add Column"], ["Summary before loading", "Power Query > Group By"],
             ["Distinct Count", "Data Model PivotTable > Value Field Settings"], ["YTD, growth, share", "Show Values As"], ["Ratios", "Formulas beside the PivotTable"]]][0]),
])

MODULES = [m31, m32, m33, m34, m35, A6, B6]
