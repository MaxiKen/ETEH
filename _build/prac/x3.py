"""Week 3 extras: pictures, extra summary tables, WHY IT MATTERS / COMMON MISTAKE / TIP, and module KEY POINTS.
Merged into w3.MODULES with pkit.apply_text(MODULES, x3, prefix="X")."""
import pics as P
import w3a as A
import w3b as B
from pdata import mblk

ng = lambda v: f"₦{v:,.0f}"                                  # noqa: E731


def FA(*parts, title=None, result=None):
    """Formula / SQL anatomy: plain strings are punctuation, (text, label) pairs are labelled parts."""
    return P.formula([(p, None) if isinstance(p, str) else p for p in parts], title, result=result)


# ------------------------------------------------------------------ data for extra tables and pictures
_os = A.ORD.merge(A.STOR[["store_id", "store", "zone"]], on="store_id")
_ost = _os.groupby("store").sales.sum().sort_values(ascending=False)
_sd = A.sdf.assign(ret=(A.sdf.returned == "Yes").astype(int), Year=A.sdf.year.astype(str))
_y = _sd.groupby("Year")
_hk = A._hk.assign(re=(A._hk.Readmitted == "Yes").astype(int))
_hw = _hk.groupby("Ward").LOS.mean()
_uk = A._uk.assign(ok=(A._uk.Total >= 50).astype(int))
_uf = _uk.groupby("Faculty").ok.mean()
_vis = B.VIS.assign(re=(B.VIS.readmit == "Yes").astype(int))
_kpi = B.KPI
_tgt = int(_kpi.Target.sum())
_h1 = int(_kpi.Sales.sum())
_gr = _y.sales.sum()

X31 = {
    "3.1.1": dict(
        pic=P.schema([("customers", ["customer_id*", "name", "city", "segment"]),
                      ("orders", ["order_id*", "customer_id", "order_date", "store_id", "sales"])],
                     [("customers", "orders", "1:many")], "A database = several linked tables",
                     note="Each fact is stored once and linked by keys"),
        why="Every company system (POS, banking, hospital records) stores data this way, so analysts must read it.",
        mistake="Thinking a database is just 'a big spreadsheet'; it is several tables joined by keys.",
        tip="Ask for the list of tables and their keys before asking for any data."),
    "3.1.2": dict(
        pic=P.sheet([["customer_id", "name", "city", "segment"], ["C001", "Chinedu Etim", "Lagos", "Retail"],
                     ["C002", "Folake Danjuma", "Lagos", "Retail"]], [(1, 0), (1, 1), (1, 2), (1, 3)],
                    "A row is one record; a column is one field", good=[(0, 2), (1, 2), (2, 2)],
                    note="Red: one record (one customer). Green: one field (city) for every customer."),
        why="Rows and fields are the words every database and SQL query uses.",
        mistake="Putting two facts in one field (e.g. 'Lagos - Retail').",
        tip="One row = one thing; one column = one fact about it."),
    "3.1.3": dict(
        pic=P.compare(("Good key: customer_id", ["C001, C002, C003 …", "Never repeats, never blank"]),
                      ("Bad key: city or name", ["Lagos appears 3 times", "Two people can share a name"]),
                      "A primary key identifies exactly one row", tone="goodbad"),
        why="Without a unique key, lookups and joins pick the wrong row or duplicate rows.",
        mistake="Using names as keys; names repeat and change spelling.",
        tip="Check uniqueness with =ROWS(UNIQUE(col))=ROWS(col)."),
    "3.1.4": dict(
        pic=P.schema([("orders", ["order_id*", "customer_id", "sales"]), ("customers", ["customer_id*", "name", "city"])],
                     [("orders", "customers", "many:1")], "Foreign key → primary key",
                     note="orders.customer_id points at customers.customer_id"),
        why="Foreign keys are how one table finds the details stored in another.",
        mistake="An order whose customer_id is not in customers (an orphan) silently disappears in an inner join.",
        tip="Count orphans with COUNTIF / a left anti join before you trust a report."),
    "3.1.5": dict(
        pic=P.compare(("Flat file", ["Customer name and city on every order", "Change of city = edit many rows",
                                     "Typos creep in"]),
                      ("Relational", ["Customer stored once", "Orders hold only customer_id", "Edit once, correct everywhere"]),
                      "Flat vs relational", tone="badgood"),
        why="Repeated details drift apart (the same customer with two spellings), breaking counts.",
        mistake="Flattening everything into one big sheet 'to make it easy'.",
        tip="Flat tables are fine for a final analysis extract; keep the source relational."),
    "3.1.6": dict(
        pic=P.cards([("Less repetition", "each fact once"), ("Consistency", "one edit fixes every order"),
                     ("Integrity", "keys stop orphans"), ("Scale", "millions of rows, many users")],
                    "Why relational databases", icons=["−", "=", "ID", "↑"]),
        why="These benefits are why every serious system uses a relational database.",
        mistake="Duplicating a customer table per branch; the copies soon disagree.",
        tip="Remember 'store once, link by key'."),
    "3.1.7": dict(
        pic=P.line(["1,000 orders", "10,000 orders", "60,000 orders"], [[3000, 30000, 180000], [36, 36, 36]],
                   "Customer details typed: flat file vs relational (12 customers)",
                   names=["Flat file: name, city, segment on every order", "Relational: 12 customers × 3 = 36 cells, once"],
                   marks={2: "180,000 vs 36"}),
        why="The flat file grows with every order; the relational customers table grows only with new customers.",
        mistake="Judging the design on a small sample, where both look the same.",
        tip="Imagine the table at 100× its size before choosing a design."),
    "3.1.8": dict(
        pic=P.schema([("orders", ["order_id*", "customer_id", "store_id", "product_id", "sales"]),
                      ("customers", ["customer_id*", "name", "city"]), ("stores", ["store_id*", "store", "zone"]),
                      ("products", ["product_id*", "product", "category"])],
                     [("orders", "customers"), ("orders", "stores"), ("orders", "products")],
                     "SuperMart Online: the fact table in the middle", star=True),
        why="Seeing the map tells you which table to join for each question (zone → stores, category → products).",
        mistake="Joining two lookup tables directly (customers to stores) when they only meet through orders.",
        tip="Draw this map on paper before writing a query."),
    "3.1.9": dict(
        pic=P.cards([("TEXT", "names, IDs, ISO dates"), ("INTEGER", "whole numbers: qty"), ("REAL", "decimals: price"),
                     ("NULL", "missing")], "SQLite data types", icons=["Aa", "#", "0.5", "∅"]),
        why="Types decide what sorting, maths and date filters will work.",
        mistake="Storing dates as '04/02/2025' text, which sorts wrongly; use '2025-02-04'.",
        tip="Store IDs and phone numbers as TEXT, as in Excel (2.5.17)."),
    "3.1.10": dict(
        pic=P.flow([("Saved query", "SELECT … JOIN … WHERE city='Lagos'"), ("View: lagos_orders", "looks like a table"),
                    ("Anyone", "SELECT * FROM lagos_orders")], "A view is a saved query"),
        why="Views let non-experts reuse a correct join without rewriting it.",
        mistake="Thinking a view stores a copy; it reruns the query on the current data.",
        tip="Name views after the question they answer."),
    "3.1.11": dict(
        pic=P.compare(("Recording design (OLTP)", ["Many small tables", "Fast to record one sale", "Hard to report from"]),
                      ("Star schema", ["One fact + a few dimensions", "Fast to summarise", "Built for reports"]),
                      "Record in one shape, report in another", tone="neutral"),
        why="The Data Model you build in 3.5 is a star schema; this is where it comes from.",
        mistake="Loading every OLTP table into a report model.",
        tip="Fact = what happened (sales); dimensions = who, what, where, when."),
}

X32 = {
    "3.2.1": dict(
        pic=P.compare(("The question", ["Show Lagos orders", "over ₦200,000"]),
                      ("The SQL", ["SELECT * FROM orders", "WHERE city = 'Lagos' AND sales > 200000"]),
                      "SQL reads almost like English", tone="neutral", mid="→"),
        why="SQL is the common language of databases; one query works in SQLite, MySQL, SQL Server or Postgres.",
        mistake="Thinking SQL changes data when you only SELECT; SELECT only reads.",
        tip="Say the question aloud first, then translate it clause by clause."),
    "3.2.2": dict(
        pic=P.flow([("Setup script", "CREATE TABLE + INSERT"), ("shop.db", "one file on disk"), ("DB Browser", "browse and query")],
                   "SQLite: the whole database is one file"),
        why="SQLite needs no server, so every learner can practise real SQL on a laptop.",
        mistake="Forgetting Write Changes (Ctrl+S) after running the script, losing the tables.",
        tip="Keep shop.db in the course folder so every exercise finds it."),
    "3.2.3": dict(
        pic=P.cards([("DB Browser for SQLite", "point and click, free"), ("sqlite3 command line", "fast, scriptable"),
                     ("Excel via ODBC", "results straight into a sheet (3.3)")], "Three ways to run the same SQL"),
        why="The query is the same whichever tool runs it, so the skill transfers.",
        mistake="Learning a tool's buttons instead of the SQL itself.",
        tip="Use DB Browser to write and test; use ODBC to refresh in Excel."),
    "3.2.4": dict(
        pic=P.path(["Open shop.db", "Database Structure tab", "expand orders"], "Look at the structure first",
                   result="exact table and column names"),
        why="Correct names avoid 'no such column' errors.",
        mistake="Guessing column names (OrderDate vs order_date).",
        tip="Drag a column name from the structure tree into the SQL editor."),
    "3.2.5": dict(
        pic=P.path(["Browse Data tab", "Table: orders", "scroll and filter"], "Browse before you query",
                   result="you know what the values look like"),
        why="Seeing real values tells you how to write filters (text dates, spelling, case).",
        mistake="Writing WHERE city = 'lagos' when the data says 'Lagos'.",
        tip="Note the date format and any odd values before querying."),
    "3.2.6": dict(
        pic=FA("SELECT ", ("order_id, sales", "which columns"), " FROM ", ("orders", "which table"), ";",
               title="SELECT … FROM"),
        why="Choosing columns keeps results small and readable.",
        mistake="SELECT * on huge tables, pulling every column across the network.",
        tip="List columns in the order you want them displayed."),
    "3.2.7": dict(
        pic=FA("SELECT * FROM orders ", "WHERE ", ("sales > 1000000", "condition: rows kept if TRUE"), ";",
               title="WHERE filters rows"),
        why="WHERE is how you ask for only the rows that matter.",
        mistake="Using double quotes for text values; SQL text uses single quotes: 'Lagos'.",
        tip="Test the condition on a small query before adding joins."),
    "3.2.8": dict(
        pic=FA("WHERE ", ("store_id = 'ST03'", "condition A"), " AND ", ("(qty > 2 OR sales > 500000)", "B, with brackets"),
               title="Combining conditions"),
        why="Real questions have several conditions; brackets make the logic exact.",
        mistake="Mixing AND and OR without brackets; AND is applied first and changes the answer.",
        tip="Always bracket OR groups."),
    "3.2.9": dict(
        pic=FA("SELECT * FROM orders ", "ORDER BY ", ("sales", "sort column"), " ", ("DESC", "largest first (ASC = smallest)"), ";",
               title="ORDER BY"),
        why="Sorting puts the extremes (biggest orders, oldest debts) on top.",
        mistake="Expecting rows to come back in any particular order without ORDER BY.",
        tip="Sort by several columns: ORDER BY store_id, sales DESC."),
    "3.2.10": dict(
        pic=FA("… ORDER BY sales DESC ", "LIMIT ", ("5", "how many rows"), ";", title="LIMIT",
               result="the top 5: SQL's version of LARGE"),
        why="Top-N lists answer 'who are our biggest…?' instantly.",
        mistake="LIMIT without ORDER BY returns any 5 rows, not the top 5.",
        tip="Use LIMIT 10 while testing a query on a big table."),
    "3.2.11": dict(
        pic=FA("SELECT ", ("store_id", "group"), ", ", ("SUM(sales)", "measure"), " FROM orders ", "GROUP BY ", ("store_id", "same group"),
               ";", title="GROUP BY"),
        why="GROUP BY is SQL's PivotTable: one row per group.",
        mistake="Selecting a column that is neither grouped nor aggregated.",
        tip="Every non-aggregated column in SELECT must appear in GROUP BY."),
    "3.2.12": dict(
        pic=P.venn("inner", "orders", "customers", "JOIN … ON matches rows by key",
                   note="ON o.customer_id = c.customer_id"),
        why="Joins bring names, cities and categories onto transactions: the foreign key at work.",
        mistake="Forgetting ON, which pairs every order with every customer.",
        tip="Use short aliases: FROM orders o JOIN customers c ON …"),
    "3.2.13": dict(
        pic=P.before_after([["customer_id"], ["C001"], ["C001"], ["C002"], ["C001"]], [["customer_id"], ["C001"], ["C002"]],
                           [(2, 0), (4, 0)], None, "DISTINCT keeps each value once", mid="SELECT DISTINCT"),
        why="Distinct counts answer 'how many customers?', not 'how many orders?'.",
        mistake="COUNT(customer_id) when you need COUNT(DISTINCT customer_id).",
        tip="SELECT COUNT(DISTINCT customer_id) FROM orders; gives the number directly."),
    "3.2.14": dict(
        pic=P.flow(["SELECT", "FROM / JOIN", "WHERE", "GROUP BY", "ORDER BY", "LIMIT"], "Clause order (always this order)",
                   colors="mono"),
        why="A fixed clause order makes any long query readable.",
        mistake="Putting WHERE after GROUP BY (use HAVING to filter groups).",
        tip="One clause per line, keywords in capitals."),
    "3.2.15": dict(
        pic=P.flow([("SQL", "pull the summary out"), ("Excel", "share, chart, explain")], "Each tool for what it does best"),
        more=[mblk(_os, "zone", [("Orders", "sales", "count", "int"), ("Sales", "sales", "sum", "naira")],
                   caption="Same 30 orders, grouped by zone (join stores, GROUP BY zone)", sort="Sales")],
        why=f"Grouping the same orders by zone shows South-West carries most of the sales; {_ost.index[0]} alone is "
            f"{ng(_ost.iloc[0])} of {ng(_ost.sum())}.",
        mistake="Exporting raw rows to Excel when SQL could return the summary.",
        tip="Let SQL aggregate; let Excel present."),
}

X33 = {
    "3.3.1": dict(
        pic=P.flow([("Excel", "asks for data"), ("ODBC driver", "the translator"), ("Database", "answers")],
                   "ODBC: a standard plug between Excel and databases"),
        why="Excel refreshes straight from the database: no more exported files.",
        mistake="Thinking ODBC is a database; it is only the connector.",
        tip="One ODBC setup works for every workbook on that PC."),
    "3.3.2": dict(
        pic=P.cards([("SQLite3 ODBC", "for .db files"), ("SQL Server", "company databases"), ("MySQL", "web systems"),
                     ("PostgreSQL", "analytics systems")], "Each database type needs its driver"),
        why="Without the right driver Excel cannot talk to the database.",
        mistake="Installing a 32-bit driver for 64-bit Excel (or the reverse).",
        tip="File > Account > About Excel shows whether Excel is 32- or 64-bit."),
    "3.3.3": dict(
        pic=P.path(["ODBC Data Sources (64-bit)", "Add", "SQLite3 ODBC Driver", "name: shop", "browse to shop.db"],
                   "Create a DSN once", result="Data > Get Data > From ODBC > shop"),
        why="A named DSN hides the file path, so workbooks keep working when shared.",
        mistake="Pointing the DSN at a file on your Desktop that others cannot reach.",
        tip="Use a shared network path for team DSNs."),
    "3.3.4": dict(
        pic=P.compare(("Password in the query", ["Travels with every copy", "Anyone can read it"]),
                      ("Data Source Settings", ["Stored per user on the PC", "Not inside the file"]),
                      "Keep credentials out of the workbook"),
        why="Leaked database passwords are a serious security and legal risk (see 4.13).",
        mistake="Emailing a workbook with a password typed into its connection string.",
        tip="Use read-only accounts for reporting connections."),
    "3.3.5": dict(
        pic=P.compare(("Import whole table", ["All 30 rows travel", "Filter later in Excel"]),
                      ("Send SQL", ["Only the 8 rows needed travel", "Database does the work"]),
                      "Ask the database for only what you need", tone="neutral"),
        why="On millions of rows, sending SQL is the difference between seconds and a frozen PC.",
        mistake="Importing a huge table and then deleting most of it in Excel.",
        tip="Advanced options > SQL statement in the From ODBC dialog."),
    "3.3.6": dict(
        pic=P.flow([("New order inserted", "SM-1031 in the database"), ("Refresh", "Data > Refresh All"),
                    ("Excel shows it", "no re-import")], "Live connection"),
        why="Reports stay current with one click.",
        mistake="Refreshing and not noticing the connection failed (old data still shown).",
        tip="Check the 'last refreshed' time in Queries & Connections."),
    "3.3.7": dict(
        pic=P.flow(["Read the message", "Match the usual cause", "Apply the fix", "Refresh again"],
                   "Troubleshoot in order", colors="mono"),
        why="A calm, step-by-step fix beats random retries.",
        mistake="Reinstalling everything when the file path simply changed.",
        tip="Copy the exact error text into your notes; most errors repeat."),
    "3.3.8": dict(
        pic=P.compare(("ODBC connection", ["Live: Refresh updates", "Needs a driver"]),
                      ("CSV export", ["Works anywhere", "A snapshot: re-export to update"]),
                      "Two routes from a database to Excel", tone="neutral"),
        why="When drivers cannot be installed, CSV export still gets the data out.",
        mistake="Forgetting that a CSV export is already out of date tomorrow.",
        tip="Put the export date in the file name: orders_2025-07-01.csv."),
    "3.3.9": dict(
        more=[mblk(_os, "store", [("Orders", "sales", "count", "int"), ("Sales", "sales", "sum", "naira"),
                                  ("Avg order", "sales", "mean", "naira")], caption="The imported orders, by store", sort="Sales")],
        why="Once imported, database rows are ordinary Excel data: every Week 1-2 skill applies.",
        mistake="Typing formulas inside a query's output table; they can shift on refresh.",
        tip="Build summaries on a separate sheet that points at the query table."),
}

X34 = {
    "3.4.1": dict(
        pic=P.compare(("Merge", ["Adds COLUMNS from another table", "Needs a matching key"]),
                      ("Append", ["Adds ROWS of the same shape", "Needs matching headers"]),
                      "Merge widens, append lengthens", tone="neutral"),
        why="Choosing the right one is the first decision when combining tables.",
        mistake="Appending a customer table under an order table.",
        tip="More facts per row → merge; more rows of the same facts → append."),
    "3.4.2": dict(pic=P.venn("inner", "Orders", "Customers", "Inner join", note="Unmatched orders are dropped"),
                  why="Inner joins give only complete, matched rows.",
                  mistake="Not noticing rows dropped: always compare row counts before and after.",
                  tip="Use inner joins only when unmatched rows truly do not matter."),
    "3.4.3": dict(pic=P.venn("left", "Orders", "Customers", "Left outer join", note="Every order kept; unknown customers show null"),
                  why="The safe default: no transaction is lost, missing details show as null.",
                  mistake="Treating null names as blanks to delete; they are orders needing a customer fix.",
                  tip="Filter the merged column for null to list the unmatched rows."),
    "3.4.4": dict(pic=P.venn("full", "Orders", "Customers", "Full outer join", note="Everything from both, matched where possible"),
                  why="Full joins show both kinds of gap at once: orders without customers and customers without orders.",
                  mistake="Summing a full join without noticing rows that have no sales.",
                  tip="Great for reconciliations (2.4.4)."),
    "3.4.5": dict(pic=P.venn("leftanti", "Orders", "Customers", "Left anti join", note="Only the orders with NO matching customer"),
                  why="Anti joins list exceptions: the rows that need fixing.",
                  mistake="Running a report without checking for anti-join rows first.",
                  tip="Right anti (customers with no orders) finds inactive customers."),
    "3.4.6": dict(
        pic=P.compare(("Expand", ["One row per matching order", "Customer rows repeat"]),
                      ("Aggregate", ["One row per customer", "Sum and count of their orders"]),
                      "After a merge: expand or aggregate?", tone="neutral"),
        why="Aggregate when you want one row per customer; expand when you need each order.",
        mistake="Expanding and then summing customer-level fields, which double-counts.",
        tip="Click the expand icon > choose Aggregate to sum inside the merge."),
    "3.4.7": dict(
        pic=P.flow([("10 orders", "customer C002 appears twice in the lookup"), ("Merge", "each C002 order matches 2 rows"),
                    ("More rows than orders", "sales inflated")], "The Cartesian trap"),
        why="Duplicate keys in a lookup table silently inflate totals.",
        mistake="Not comparing the row count after a merge with the row count before.",
        tip="Remove duplicates on the lookup key BEFORE merging."),
    "3.4.8": dict(pic=P.venn("append", "January", "February", "Append two tables", note="Rows stacked; columns matched by name"),
                  why="Monthly files become one table for analysis.",
                  mistake="Headers that differ slightly create extra half-empty columns.",
                  tip="Add a Month column before appending so you can tell rows apart."),
    "3.4.9": dict(
        pic=P.flow([("Jan", "8 rows"), ("Feb", "8 rows"), ("Mar", "8 rows"), ("Append 3+", "24 rows")], "Append three or more tables"),
        why="A quarter (or year) of files combine in one step.",
        mistake="Appending two at a time repeatedly, creating many extra queries.",
        tip="Use folder import (2.3.5) when files arrive every month."),
    "3.4.10": dict(
        pic=P.before_after([["customer_id"], [" c003"], ["C005 "], ["c001"]], [["customer_id"], ["C003"], ["C005"], ["C001"]],
                           [(1, 0), (2, 0), (3, 0)], None, "Clean keys before merging", mid="Trim + UPPERCASE"),
        why="Messy keys fail to match, so rows vanish from inner joins.",
        mistake="Cleaning only one of the two tables.",
        tip="Apply the same Trim + Uppercase to the key in both tables."),
}

X35 = {
    "3.5.1": dict(
        pic=P.schema([("fSales", ["order_id*", "order_date", "store_id", "product_id", "sales"]),
                      ("dStore", ["store_id*", "store", "zone"]), ("dProduct", ["product_id*", "product", "category"])],
                     [("fSales", "dStore", "many:1"), ("fSales", "dProduct", "many:1")], "The Data Model holds related tables"),
        why="Relationships replace VLOOKUP columns and let one PivotTable use fields from every table.",
        mistake="Thinking the Data Model is a separate program; it lives inside the workbook.",
        tip="Tick 'Add this data to the Data Model' when creating a PivotTable."),
    "3.5.2": dict(
        pic=P.schema([("fSales6", ["order_id*", "store_id", "sales"]), ("dStore6", ["store_id*", "store", "zone"])],
                     [("fSales6", "dStore6", "many:1")], "Cardinality: many orders to one store"),
        why="The 'one' side must have unique keys or the relationship cannot be created.",
        mistake="Creating the relationship the wrong way round (from the dimension to the fact).",
        tip="Drag from the fact table's key to the dimension's key in Diagram View."),
    "3.5.3": dict(
        pic=P.cards([("Many rows", "one per event"), ("Keys", "to each dimension"), ("Numbers", "qty, sales")],
                    "What a fact table holds", icons=["≡", "ID", "#"]),
        why="All totals come from the fact table; dimensions only describe them.",
        mistake="Putting descriptive text (store name) in the fact table as well.",
        tip="Name fact tables with f and dimensions with d (fSales, dStore)."),
    "3.5.4": dict(
        pic=P.cards([("dStore", "where: store, city, zone"), ("dProduct", "what: product, category"), ("dDate", "when: year, month"),
                     ("dCustomer", "who: name, segment")], "Dimensions describe facts"),
        why="Each dimension adds a way to slice the facts (by zone, category, month, segment).",
        mistake="Duplicate keys in a dimension, which break the relationship.",
        tip="Keep dimensions short and wide; facts long and narrow."),
    "3.5.5": dict(
        pic=P.sheet([["Date", "Year", "Month", "MonthNo"], ["2025-01-01", 2025, "Jan", 1], ["2025-01-02", 2025, "Jan", 1],
                     ["… every day …", "", "", ""]], None, "A Date table: one row per day, no gaps",
                    good=[(1, 0), (2, 0)], note="Mark it as the Date Table; sort Month by MonthNo."),
        why="A complete calendar lets time comparisons (YTD, last year) work even for days with no sales.",
        mistake="Using order dates as the calendar; days with no orders go missing.",
        tip="Start on 1 January of the first year and end on 31 December of the last."),
    "3.5.6": dict(
        pic=P.cards([("Hide IDs", "store_id, product_id"), ("Sort by Column", "Month by MonthNo"), ("Arrange", "Diagram View tidy")],
                    "Model housekeeping"),
        why="Users see only meaningful fields, in the right order.",
        mistake="Months sorted alphabetically: Apr, Aug, Dec…",
        tip="Right-click a field > Hide from Client Tools."),
    "3.5.7": dict(
        pic=P.compare(("VLOOKUP columns", ["A copy of store name on every row", "Breaks when columns move", "Big files"]),
                      ("Relationships", ["Store name stored once", "Joins at query time", "Small, fast models"]),
                      "Why relationships beat VLOOKUP", tone="badgood"),
        why="Relationships scale to millions of rows; lookup columns do not.",
        mistake="Adding lookup columns to a fact table that is already in the Data Model.",
        tip="Use VLOOKUP/XLOOKUP for small sheets, relationships for models."),
}

X36 = {
    "3.6.1": dict(
        pic=P.flow([("Power Pivot window", "tables, relationships, Date table"), ("Data Model", "inside the workbook"),
                    ("PivotTables", "read the model")], "Power Pivot looks after the model"),
        why="Power Pivot is where large, multi-table analysis is managed in Excel.",
        mistake="Expecting Power Pivot to be a different file; it is part of the workbook.",
        tip="Diagram View shows relationships at a glance."),
    "3.6.2": dict(
        pic=P.path(["File", "Options", "Add-ins", "COM Add-ins", "tick Power Pivot"], "Turn on Power Pivot once",
                   result="a Power Pivot tab on the ribbon"),
        why="The add-in unlocks the model window and measures.",
        mistake="Looking under Excel Add-ins instead of COM Add-ins.",
        tip="If it disappears, re-tick it in COM Add-ins."),
    "3.6.3": dict(
        pic=P.flow([("tSalesDM", "144 rows in a table"), ("Add to Data Model", "Power Pivot tab"), ("Model", "ready for PivotTables")],
                   "Adding a table to the model"),
        more=[mblk(_sd, "Year", [("Orders", "sales", "count", "int"), ("Sales", "sales", "sum", "naira")],
                   caption="The 144 orders by year: two half-years to compare")],
        why="Having two years in one table makes year-on-year comparisons possible (3.6.15-3.6.18).",
        mistake="Adding a plain range; convert it to a table first so it can grow.",
        tip="Name the table before adding it (tSalesDM); the model keeps that name."),
    "3.6.4": dict(
        pic=P.path(["Power Pivot", "Home", "PivotTable", "New Worksheet"], "PivotTable from the Data Model",
                   result="the familiar field list, with every model table"),
        why="All the 2.10 skills work unchanged on the model.",
        mistake="Creating a normal PivotTable from the range and missing the model features.",
        tip="The field list shows a 'More Tables' or 'All' tab when using the model."),
    "3.6.5": dict(
        why="Rows from one table and values from another: only possible because of the relationship.",
        mistake="A missing relationship gives the same total on every row (a warning bar appears).",
        tip="If every row shows the grand total, check the relationship."),
    "3.6.6": dict(
        pic=FA("= Date.Year(", ("[date]", "the date column"), ")", title="Custom column: Year (M)", result="2024 or 2025 on every row"),
        why="Helper columns turn a date into the groups reports need (year, month, quarter).",
        mistake="Adding the helper in the sheet beside the table; it is not in the model.",
        tip="Add helpers in Power Query so they refresh with the data."),
    "3.6.7": dict(
        pic=P.flow([("returned = Yes", "Not net"), ("otherwise", "Net")], "A flag column", colors=["#B03A2E", "#3D7A2A"]),
        why="A flag lets every report include or exclude returns with one filter.",
        mistake="Deleting returned orders from the data; you lose the return rate.",
        tip="Flags beat deletions: keep the rows, label them."),
    "3.6.8": dict(
        pic=P.waterfall(["Gross sales", "Returns"], [int(A.sdf.sales.sum()), -int(A.sdf.sales.sum() - A._net)],
                        "Gross to net (End = net sales)"),
        why="Net sales is the honest revenue figure; gross overstates it.",
        mistake="Reporting gross as 'sales' without saying returns are included.",
        tip="Label it clearly: 'Net sales (excl. returns)'."),
    "3.6.9": dict(
        pic=P.cards([("Sum", "how much"), ("Count", "how many"), ("Average", "how big per order")],
                    "Three questions from one field", icons=["∑", "#", "x̄"]),
        why="Total, volume and size together tell a store's real story.",
        mistake="Judging stores on total only; a store can lead on total but have small orders.",
        tip="Rename each value field so readers know which is which."),
    "3.6.10": dict(
        pic=P.compare(("Count", ["144 orders", "one per row"]), ("Distinct Count", [f"{A.sdf.customer_id.nunique()} customers",
                                                                                 "each counted once"]),
                      "Count vs Distinct Count", tone="neutral"),
        more=[mblk(_sd, "Year", [("Orders", "order_id", "count", "int"), ("Customers", "customer_id", "nunique", "int")],
                   caption="Orders vs distinct customers, by year")],
        why="Distinct customers is a core KPI (reach), different from orders (activity).",
        mistake="Adding distinct counts across years; customers who bought in both are counted twice.",
        tip="Distinct Count only appears when 'Add to Data Model' is ticked."),
    "3.6.11": dict(
        pic=P.pie(list(A._zone25.index), [int(v) for v in A._zone25.values], "2025 sales share by zone", hole=True),
        why="Share shows dependence: if most sales come from one zone, a problem there hurts the whole business.",
        mistake="Showing % of total with a filter on, then reading it as company share.",
        tip="Show the value and the % side by side."),
    "3.6.12": dict(
        pic=FA("= ", ("Sales", "from the PivotTable"), " / ", ("Orders", "from the PivotTable"), title="Ratio beside a PivotTable",
               result="average order value per store"),
        why="Ratios turn totals into comparable measures (per order, per customer, per m²).",
        mistake="GETPIVOTDATA formulas appear when clicking pivot cells; type the cell address instead if you want to fill down.",
        tip="PivotTable Analyze > Options > untick Generate GetPivotData."),
    "3.6.13": dict(
        pic=P.bars(["Small", "Medium", "Large"], [int(v) for v in A._band.value_counts().reindex(["Small", "Medium", "Large"])],
                   "Orders per band (all 144 orders)"),
        why="Bands turn hundreds of amounts into three groups a manager can act on.",
        mistake="Overlapping or gapped band edges (49,999 vs 50,000).",
        tip="Write the band rules in a small table and quote them in the report."),
    "3.6.14": dict(
        pic=P.flow([("144 rows", "orders"), ("Group By store", "Sum + Count"), ("8 rows", "loaded")], "Summarise before loading"),
        why="Loading 8 summary rows instead of millions keeps workbooks fast.",
        mistake="Grouping away detail you later need for drill-down.",
        tip="Keep a detail query (Connection only) and a grouped query for the report."),
    "3.6.15": dict(
        pic=P.line(B.MN, [[round(r[1] / 1e6, 2) for r in A.MON[1:]], [round(r[2] / 1e6, 2) for r in A.MON[1:]]],
                   "Monthly sales: 2024 vs 2025", names=["2024", "2025"], ylabel="₦ million"),
        why="Side-by-side years show seasonality and growth together.",
        mistake="Months sorted alphabetically; sort by month number.",
        tip="Year to Columns, Month to Rows is the classic layout."),
    "3.6.16": dict(
        pic=P.line(B.MN, [[round(v / 1e6, 2) for v in A._ym[2024].cumsum()], [round(v / 1e6, 2) for v in A._ym[2025].cumsum()]],
                   "Year to date: running totals", names=["2024 YTD", "2025 YTD"], ylabel="₦ million"),
        why="YTD shows progress towards an annual target at any point in the year.",
        mistake="Running Total In the wrong field (Year instead of Month).",
        tip="The last YTD value always equals the year total: use that as a check."),
    "3.6.17": dict(
        pic=FA("= (", ("This year", "2025"), " - ", ("Last year", "2024"), ") / ", ("Last year", "base"), title="Growth on last year",
               result=f"half-year growth {(_gr['2025'] / _gr['2024'] - 1):.1%}"),
        why="Growth on last year removes seasonality: compare January with January.",
        mistake="Comparing with the previous month, which mixes in seasonal swings.",
        tip="Show the % next to the values so readers see the size too."),
    "3.6.18": dict(
        pic=P.compare(("% of Grand Total", ["share of everything", "both years together"]),
                      ("% of Column Total", ["share inside each year", "compare mixes year to year"]),
                      "Which total is the base?", tone="neutral"),
        why="A zone's share can rise even when its sales fall, if others fall more.",
        mistake="Reading a % without knowing its base.",
        tip="Say the base in the label: '% of 2025 sales'."),
    "3.6.19": dict(
        pic=P.before_after([["Sum of sales"], ["11676465"]], [["Sales (₦)"], ["₦11,676,465"]], [(0, 0), (1, 0)], [(0, 0), (1, 0)],
                           "Name and format the value field", mid="Value Field Settings"),
        why="Readable headers and formats make the PivotTable presentable without retyping.",
        mistake="Renaming to exactly 'sales' (the field name), which Excel rejects; add a space or units.",
        tip="Formats set in Value Field Settings survive refresh."),
    "3.6.20": dict(
        pic=P.cards([("Sales", ng(A.sdf.sales.sum())), ("Orders", f"{len(A.sdf)}"),
                     ("Average order value", ng(A.sdf.sales.mean())), ("Return rate", f"{(A.sdf.returned == 'Yes').mean():.1%}")],
                    "Four retail KPIs (both years)", icons=["₦", "#", "x̄", "↩"]),
        more=[mblk(_sd, "Year", [("Orders", "sales", "count", "int"), ("Sales", "sales", "sum", "naira"),
                                 ("AOV", "sales", "mean", "naira"), ("Return rate", "ret", "mean", "pct")],
                   caption="The same four KPIs, by year")],
        why=f"Split by year, the KPIs tell a story: orders rose from {_y.size()['2024']} to {_y.size()['2025']}, average order "
            f"value rose and the return rate fell from {_y.ret.mean()['2024']:.1%} to {_y.ret.mean()['2025']:.1%}.",
        mistake="Reporting KPIs without a comparison (last year, target), so nobody knows if they are good.",
        tip="Every KPI needs a definition, a number and a comparison."),
    "3.6.21": dict(
        pic=FA("ALOS = ", ("bed-days", "SUM(LOS)"), " / ", ("discharges", "patients"), title="Average length of stay"),
        more=[mblk(_hk, "Ward", [("Patients", "LOS", "count", "int"), ("ALOS", "LOS", "mean", "dec2"),
                                 ("Readmission", "re", "mean", "pct")], caption="Hospital KPIs by ward")],
        why=f"The ward view shows where to act: Mahogany's ALOS is {_hw['Mahogany']:.1f} days (fractures), far above "
            f"Iroko's {_hw['Iroko']:.1f}.",
        mistake="Comparing ward rates built on 3 patients with rates built on 23; small groups swing wildly.",
        tip="Always show n (patients) next to a rate."),
    "3.6.22": dict(
        pic=FA("Pass rate = ", ('COUNTIF(Total,">=50")', "passed"), " / ", ("COUNT(Total)", "sat the exam"), title="Pass rate"),
        more=[mblk(_uk, "Faculty", [("Students", "Total", "count", "int"), ("Average", "Total", "mean", "dec1"),
                                    ("Pass rate", "ok", "mean", "pct")], caption="University KPIs by faculty")],
        why=f"The faculty view finds the problem: Law's pass rate is {_uf['Law']:.0%} while three faculties pass everyone.",
        mistake="Counting absent students (blank scores) as fails without saying so.",
        tip="Decide and state how blanks are treated before computing a rate."),
    "3.6.23": dict(
        pic=P.compare(("Stale PivotTable", [ng(A._pv), "built before the last 3 orders"]),
                      ("Source SUM", [ng(A.SALES.sales.sum()), "the truth"]), "Tie the Grand Total back to the source"),
        why="One quick SUM check catches stale or mis-filtered PivotTables before a meeting does.",
        mistake="Trusting the PivotTable because it 'looks right'.",
        tip="Keep a check cell: =GrandTotal - SUM(source) should be 0."),
    "3.6.24": dict(
        pic=P.tree("Need", [("New column", "Power Query > Add Column"), ("Summary first", "Group By"),
                            ("Distinct Count", "Data Model PivotTable"), ("YTD / growth / share", "Show Values As")],
                   "Where each thing lives"),
        why="Knowing where a feature lives saves hunting through menus.",
        mistake="Doing in formulas what Show Values As does in one click.",
        tip="Print the reference and keep it beside the keyboard."),
}

# ------------------------------------------------------------------ 3.7 charts
X37 = {
    "3.7.1": dict(
        pic=P.cards([("One message", "say it in the title"), ("Right type", "matches the question"), ("No clutter", "remove what does "
                     "not help"), ("Honest scale", "start bars at 0")], "What makes a chart effective"),
        why="A chart that makes its point in seconds is the whole reason to chart.",
        mistake="Titles like 'Sales by zone' that describe, instead of 'South-West sells the most' that tell.",
        tip="Write the title as the sentence you would say in the meeting."),
    "3.7.2": dict(
        pic=P.cards([("Chart title", "the message"), ("Axes", "categories and values"), ("Plot area", "where data is drawn"),
                     ("Legend", "names the series"), ("Data labels", "exact values")], "Chart anatomy"),
        why="Knowing part names lets you select and format exactly the right element.",
        mistake="Clicking repeatedly to hit a tiny element.",
        tip="Format > Current Selection dropdown lists every part."),
    "3.7.3": dict(
        why="Space inside the chart decides how readable labels are.",
        mistake="Shrinking the whole chart to fit, making text unreadable.",
        tip="Drag the plot area's corner handles, not the chart's."),
    "3.7.4": dict(
        pic=P.compare(("Axis starts at ₦1m", ["Small gaps look huge", "Misleading"]), ("Axis starts at ₦0", ["Bars in true proportion",
                                                                                                         "Honest"]),
                      "Bar charts must start at zero"),
        why="Truncated axes are the most common way charts mislead (sometimes on purpose).",
        mistake="Letting Excel choose a non-zero minimum on a column chart.",
        tip="Format Axis > Bounds > Minimum = 0."),
    "3.7.5": dict(
        why="Every line on the chart competes for attention; keep only those that help reading.",
        mistake="Heavy dark gridlines that look like data.",
        tip="Light grey major gridlines or none when you have data labels."),
    "3.7.6": dict(
        why="Legends are needed only when there are several series to tell apart.",
        mistake="A legend that repeats the single series name.",
        tip="Label lines directly at their end instead of using a legend."),
    "3.7.7": dict(
        why="Readers can quote exact numbers without a separate table.",
        mistake="Labels with too many digits (₦4,354,400.00); use ₦4.4m.",
        tip="Custom format ₦#,##0.0,,\"m\" shows millions."),
    "3.7.8": dict(
        why="An annotation points the eye at the one data point that matters.",
        mistake="Annotating everything, so nothing stands out.",
        tip="One annotation per chart is usually enough."),
    "3.7.9": dict(
        pic=P.cards([("Compare items", "column / bar"), ("Change over time", "line / area"), ("Share of a whole", "pie / doughnut"),
                     ("Relationship", "scatter"), ("Distribution", "histogram / box"), ("Build-up", "waterfall")],
                    "Start from the question", cols=3),
        why="The question decides the chart, not the gallery.",
        mistake="Picking a chart because it looks impressive (3D pie).",
        tip="If you cannot name the question, you do not need a chart."),
    "3.7.10": dict(why="Columns are the clearest way to compare a handful of categories.",
                   mistake="Too many categories (over ~8) squeezed into columns; use a bar chart.",
                   tip="Sort columns largest first unless the categories have a natural order."),
    "3.7.11": dict(why="Horizontal bars give long names room and rank naturally top to bottom.",
                   mistake="Leaving bars unsorted, making ranking hard.",
                   tip="Sort the data descending; then tick Categories in reverse order."),
    "3.7.12": dict(why="Lines show direction and turning points over time instantly.",
                   mistake="Using a line for categories with no order (zones).",
                   tip="Mark the lowest and highest points."),
    "3.7.13": dict(why="Areas emphasise volume over time.",
                   mistake="Stacked areas where the back series is hidden by the front one.",
                   tip="Use transparency or a line chart for several series."),
    "3.7.14": dict(why="A pie answers one question: how big is each part of the whole?",
                   mistake="More than 5 slices, or slices that do not add up to a whole.",
                   tip="Start the biggest slice at 12 o'clock."),
    "3.7.15": dict(why="The centre hole can hold the total, giving whole and parts together.",
                   mistake="Several rings (multi-series doughnuts) that nobody can read.",
                   tip="Put a text box with the total in the hole."),
    "3.7.16": dict(why="Scatter charts test whether two measures move together.",
                   mistake="Reading correlation as cause: spending more may not CAUSE more sales.",
                   tip="Add a trendline and show R² (see 4.4)."),
    "3.7.17": dict(why="Two measures with different units can share one chart.",
                   mistake="Two axes with no labels, so readers mix them up.",
                   tip="Colour each axis like its series."),
    "3.7.18": dict(
        pic_end=P.waterfall([r[0] for r in B.WF[1:-1]], [r[1] for r in B.WF[1:-1]], "What you should see (End = profit)"),
        why=f"A waterfall shows which cost takes the biggest bite: cost of goods eats {B.COGS / B.REV:.0%} of revenue.",
        mistake="Forgetting to set the last bar as a total (it floats).",
        tip="Double-click the last bar > Set as total."),
    "3.7.19": dict(
        pic_end=P.funnel([r[0] for r in B.FUN[1:]], [r[1] for r in B.FUN[1:]], "What you should see"),
        why="The funnel shows the stage where most people drop out, which is where to act.",
        mistake="Comparing stages that are not in sequence.",
        tip="Add conversion % beside each stage."),
    "3.7.20": dict(
        pic_end=P.treemap({z: dict(zip(g.Store, g.Sales.astype(int))) for z, g in B._tm.groupby("Zone")},
                          "What you should see"),
        why="A treemap shows both the size of each group and what is inside it.",
        mistake="Using it for small differences; areas are hard to compare precisely.",
        tip="Keep to two levels (zone → store)."),
    "3.7.21": dict(
        pic_end=P.hist(list(B.SCORES.Total), "What you should see: ≤50, then bands of 10", bins=[x + 0.5 for x in B._HB],
                       highlight=list(B._bins.index).index(B._topbin)),
        why="A histogram shows the shape of results: where most learners sit and how spread out they are.",
        mistake="Bins that are too wide or too narrow, hiding the shape.",
        tip="Format Axis > Bin width = 10 and Underflow bin = 50 for exam scores."),
    "3.7.22": dict(
        pic_end=P.box(list(B.LOS.LOS), "What you should see: length of stay", xlabel="days"),
        why=f"The box shows the typical stay ({B._md:.0f} days) and flags {len(B._out)} unusually long stays as dots.",
        mistake="Deleting the outlier dots; they are patients worth investigating.",
        tip="Box plots compare groups well: one box per ward."),
    "3.7.23": dict(
        pic_end=P.sparks([(k, [int(v) for v in r]) for k, r in B._sp.iterrows()], "What you should see", header=("Store", "Jan-Jun")),
        why="Sparklines show the trend of every row in one glance, inside the table.",
        mistake="Each sparkline with its own scale, so small stores look as volatile as big ones.",
        tip="Sparkline > Axis > Same for All Sparklines."),
}

X38 = {
    "3.8.1": dict(
        pic=P.compare(("Report", ["Many pages of tables", "Reader searches for the answer"]),
                      ("Dashboard", ["One screen", "Answer in under a minute"]), "Report vs dashboard", tone="neutral"),
        why="Managers have minutes, not hours; a dashboard respects that.",
        mistake="Cramming every chart you made onto one sheet.",
        tip="If it needs scrolling, it is too much."),
    "3.8.2": dict(
        pic=P.cards([("Most important top-left", "where the eye starts"), ("Few colours", "colour means something"),
                     ("Aligned grid", "calm and tidy"), ("Remove clutter", "no 3D, no heavy borders")], "Design principles"),
        why="Each rule removes friction between the reader and the answer.",
        mistake="Decorating with 3D, shadows and many colours.",
        tip="Show it to someone for 10 seconds; ask what they remember."),
    "3.8.3": dict(
        pic=P.flow(["Audience", "Their questions", "Decisions they make", "KPIs and charts"], "Plan backwards from decisions",
                   colors="mono"),
        why="Charts that do not support a decision are noise.",
        mistake="Starting with the data you have instead of the questions they ask.",
        tip="Write the three questions at the top of your plan."),
    "3.8.4": dict(
        pic=P.sheet([["KPI", "KPI", "KPI", "KPI"], ["Trend chart", "Trend chart", "Zone chart", "Zone chart"],
                     ["Top list", "Top list", "Slicers", "Slicers"]], None, "A 3-row grid",
                    good=[(0, 0), (0, 1), (0, 2), (0, 3)], note="Hold Alt while dragging to snap charts to cell edges."),
        why="An aligned grid makes the dashboard look professional and easy to scan.",
        mistake="Charts of slightly different sizes and positions.",
        tip="Format > Align and Distribute line up selected charts."),
    "3.8.5": dict(
        pic=P.cards([("Main", "teal: normal data"), ("Highlight", "gold: the point to notice"), ("Bad", "red: below target"),
                     ("Good", "green: on target")], "A colour system", colors=["#0E6E6E", "#C9A227", "#B03A2E", "#3D7A2A"]),
        why="When colours keep their meaning, readers decode every chart faster.",
        mistake="Using red for decoration, so it no longer signals a problem.",
        tip="Save the colours as a custom theme (Page Layout > Colours)."),
    "3.8.6": dict(
        pic=P.stack([("₦18.7m", "big number: 28-36 pt"), ("Sales H1 2025", "label: 11-12 pt"), ("−1.6% vs target", "comparison: 10 pt")],
                    "Size sets the reading order", pyramid=False),
        why="Hierarchy guides the eye: number, then label, then context.",
        mistake="Everything the same size, so nothing stands out.",
        tip="Use one font family, two or three sizes."),
    "3.8.7": dict(
        pic=P.cards([("Sales H1", ng(_h1)), ("vs target", f"{_h1 / _tgt - 1:+.1%}"), ("Orders", f"{int(_kpi.Orders.sum())}"),
                     ("Months on target", f"{len(_kpi) - len(B._miss)} of {len(_kpi)}")], "KPI cards from the monthly table",
                    icons=["₦", "±", "#", "✓"]),
        why="A card with a comparison tells the reader instantly whether the number is good.",
        mistake="A big number with no comparison or period.",
        tip="Link the shape to a cell (=C10) so the card updates."),
    "3.8.8": dict(
        pic=P.bars(list(_kpi.Month), list(_kpi.Sales), "Sales vs target (gold = missed)", hl=B._miss, fmt="m"),
        why="Matching chart to KPI (trend, target, share) makes each answer obvious.",
        mistake="Using a pie for monthly trend data.",
        tip="Add the target as a line series on a column chart."),
    "3.8.9": dict(
        pic=P.compare(("Filter dropdown", ["Hidden inside a menu", "'(Multiple Items)'"]), ("Slicer", ["Visible buttons",
                                                                                                 "Selected items highlighted"]),
                      "Slicers make filtering obvious", tone="badgood"),
        why="People who never open filter menus will click a slicer button.",
        mistake="Too many slicers crowding the dashboard.",
        tip="Slicer > Settings > Hide items with no data."),
    "3.8.10": dict(
        pic=P.tree("Zone slicer", [("PivotTable 1", "Sales by store"), ("PivotTable 2", "Sales by category")],
                   "Report Connections: one slicer, many PivotTables"),
        why="Every chart on the dashboard shows the same filtered view.",
        mistake="PivotTables built from different sources cannot share a slicer.",
        tip="Build all dashboard PivotTables from the same table or model."),
    "3.8.11": dict(
        pic=P.path(["PivotTable Analyze", "Insert Timeline", "OrderDate", "click FEB"], "Timeline",
                   result="only February shown"),
        why="Time filtering by clicking months is faster than date filters.",
        mistake="A date column stored as text, so Timeline is greyed out.",
        tip="Switch the timeline level to Quarters or Years with its dropdown."),
    "3.8.12": dict(
        why="Choosing the right filter type keeps working sheets compact and dashboards friendly.",
        mistake="Report filters on dashboards, which hide what is selected.",
        tip="Slicers for users, report filters for analysts."),
    "3.8.13": dict(
        pic=P.flow([("Summary number", "South-West total"), ("Double-click", "drill through"), ("New sheet", "the orders behind it")],
                   "Every number can be traced"),
        why="Drill-down builds trust: readers can see the rows behind a number.",
        mistake="Leaving drill-through sheets in the file; delete them after checking.",
        tip="Use +/- buttons to expand zones into stores."),
    "3.8.14": dict(
        pic=P.flow(["New sheet: Dashboard", "Hide gridlines + headings", "Cut-paste PivotCharts", "Add cards + slicers"],
                   "Assemble the dashboard", colors="mono"),
        why="A clean canvas makes the dashboard look like a product, not a worksheet.",
        mistake="Copying charts as pictures, which stops them updating.",
        tip="Keep the PivotTables on a hidden 'calc' sheet."),
    "3.8.15": dict(
        pic=P.path(["Set Print Area", "Landscape", "Fit to 1 page wide", "Export PDF"], "Print and PDF",
                   result="a one-page PDF"),
        why="Many managers read on phones; a clean one-page PDF is what they open.",
        mistake="Slicers and charts cut across two pages.",
        tip="Use Page Break Preview to check edges."),
    "3.8.16": dict(
        pic=P.cards([("Alt text", "describe the message"), ("Contrast", "dark text on light"), ("Not colour alone", "add labels or icons"),
                     ("Check Accessibility", "Review tab")], "Accessibility checklist"),
        why="Accessible dashboards reach everyone, including colour-blind and screen-reader users.",
        mistake="Red vs green as the only signal (about 1 in 12 men are red-green colour-blind).",
        tip="Add ▲ / ▼ symbols next to coloured numbers."),
    "3.8.17": dict(
        pic=P.cards([("Ties to source", "card = SUM of data"), ("Filters react", "every slicer button"), ("Refresh", "numbers stable"),
                     ("Labels", "titles, units, period")], "QA before sending", icons=["=", "⇄", "⟲", "Aa"]),
        why="One wrong number destroys trust in the whole dashboard.",
        mistake="Sending without clicking every slicer once.",
        tip="Keep a QA checklist sheet and tick it every release."),
}

X39 = {
    "3.9.1": dict(
        pic=P.sheet([["Sales", "Orders", "AOV", "Return rate"], ["Sales by month (line)", "", "Sales by zone (bar)", ""],
                     ["Top 5 products", "", "Slicers: Zone, Category", ""]], None, "Retail dashboard wireframe",
                    good=[(0, 0), (0, 1), (0, 2), (0, 3)]),
        why="A wireframe agreed before building saves rebuilding.",
        mistake="Building charts first and arranging them afterwards.",
        tip="Sketch on paper and get the manager to approve it."),
    "3.9.2": dict(
        pic=P.sheet([["Students", "Pass rate", "Average", "At risk"], ["Pass rate by faculty", "", "Score histogram", ""],
                     ["At-risk list", "", "Slicers: Level, Faculty", ""]], None, "University dashboard wireframe",
                    good=[(0, 3)]),
        why="The 'At risk' card turns the dashboard into action: who needs help now.",
        mistake="Showing averages only, which hide the students who are failing.",
        tip="Link the at-risk list to a FILTER formula so it updates."),
    "3.9.3": dict(
        pic=P.sheet([["Admissions", "ALOS", "Occupancy", "Readmission"], ["Admissions trend", "", "ALOS by ward", ""],
                     ["Box plot of stay", "", "Slicers: Ward, Month", ""]], None, "Hospital dashboard wireframe",
                    good=[(1, 2)]),
        why="Operations managers need beds, stays and readmissions on one screen.",
        mistake="Mixing clinical detail into an operations dashboard.",
        tip="Use the same KPI definitions as 3.6.21."),
}

X310 = {
    "3.10.1": dict(
        pic=P.cards([("Rows", "how many records"), ("Duplicates", "same visit twice"), ("Blanks", "missing discharge"),
                     ("Spellings", "ward variants")], "Profile before loading", icons=["#", "⊞", "□", "Aa"]),
        why="Profiling tells you what to fix before anything reaches a dashboard.",
        mistake="Loading straight into the dashboard and finding problems in the meeting.",
        tip="Record the profile numbers; they become the reconciliation in 3.10.5."),
    "3.10.2": dict(
        pic=P.flow([("Extract", "copy to Notepad"), ("visits.csv", "saved"), ("DB Browser", "Import > Table from CSV")],
                   "Get the extract into a database"),
        why="In a database the same checks can be written as reusable SQL.",
        mistake="Forgetting to tick 'Column names in first line'.",
        tip="Check the row count after import matches the extract."),
    "3.10.3": dict(
        pic=P.flow([("SQL", "find: duplicates, blanks, spellings"), ("Power Query", "fix: remove, trim, replace, filter"),
                    ("Clean table", "ready for KPIs")], "Find with SQL, fix with Power Query"),
        why="Finding and fixing are separate steps; each tool is best at one.",
        mistake="Fixing values by hand in the database.",
        tip="Keep the SQL checks; rerun them on next month's extract."),
    "3.10.4": dict(
        more=[mblk(_vis, "ward", [("Visits", "days", "count", "int"), ("ALOS", "days", "mean", "dec1"),
                                  ("Readmission", "re", "mean", "pct")], caption="KPIs by ward on the clean visits")],
        pic_end=P.bars(list(_vis.groupby("ward").days.mean().index), [round(v, 1) for v in _vis.groupby("ward").days.mean()],
                       "ALOS by ward (clean data)", hl="Mahogany", fmt="dec1"),
        why="The ward table shows Mahogany's long stays and Obeche's readmissions: two different problems for two teams.",
        mistake="Computing KPIs before cleaning; duplicates and blanks shift both numbers.",
        tip="Report n beside each ward rate; 2-5 visits per ward is a small sample."),
    "3.10.5": dict(
        pic=P.flow([(f"{len(B.EXT)} rows", "in the extract"), (f"− {B._ndup} duplicate(s)", "removed"),
                    (f"− {B._nblank} blank discharge", "removed"), (f"= {len(B.CLEAN)} admissions", "the dashboard card")],
                   "From extract to card: every row accounted for"),
        why="Every difference between source and dashboard is explained, so the number can be defended.",
        mistake="Changing the card to match the source without finding why they differed.",
        tip="Keep this reconciliation table on the QA sheet."),
}

KEY = {
    "3.1": ["A database is several tables linked by keys: store each fact once.",
            "Primary keys are unique; foreign keys point at them.",
            "Relational design avoids repetition and drift as data grows.",
            "Systems record in OLTP form; reports use a star schema."],
    "3.2": ["SQL: SELECT columns FROM table WHERE rows ORDER BY LIMIT.",
            "GROUP BY is SQL's PivotTable; JOIN … ON brings in details by key.",
            "Clause order is fixed; bracket OR conditions.",
            "Let SQL aggregate and Excel present."],
    "3.3": ["ODBC lets Excel refresh straight from a database through a driver.",
            "Create a DSN once; keep credentials out of the workbook.",
            "Send SQL to fetch only what you need; refresh to stay current."],
    "3.4": ["Merge adds columns by key; append adds rows of the same shape.",
            "Inner keeps matches, left keeps all left rows, anti finds exceptions.",
            "Check row counts after every merge; duplicate keys inflate totals.",
            "Clean keys in BOTH tables before merging."],
    "3.5": ["The Data Model holds related tables inside the workbook.",
            "Facts (many rows, numbers) link to dimensions (descriptions) many-to-one.",
            "A complete Date table makes time analysis work.",
            "Relationships beat VLOOKUP columns as data grows."],
    "3.6A": ["Add tables to the model; build PivotTables from it.",
             "Helper, flag and band columns belong in Power Query.",
             "Distinct Count (reach) differs from Count (activity).",
             "Ratios beside the PivotTable turn totals into comparable measures."],
    "3.6B": ["Year × month layouts, YTD and growth on last year come from Show Values As.",
             "Every KPI needs a definition, a number and a comparison.",
             "Split KPIs by group (year, ward, faculty) to find where to act.",
             "Tie every Grand Total back to the source."],
    "3.7": ["Start from the question: compare, trend, share, relationship, distribution.",
            "Title the message; start bars at zero; remove clutter.",
            "Newer charts (waterfall, funnel, treemap, histogram, box) show build-up, drop-off, hierarchy and shape."],
    "3.8": ["A dashboard answers its audience's questions on one screen.",
            "Grid, colour system and type hierarchy guide the eye.",
            "KPI cards need comparisons; slicers and timelines make filtering obvious.",
            "QA: tie to source, click every slicer, refresh, check labels."],
    "3.9": ["Wireframe first: cards on top, charts in the middle, detail and slicers below.",
            "Each blueprint answers its sector's key questions."],
    "3.10": ["Profile → load → check with SQL → clean in Power Query → KPIs → reconcile.",
             "Every difference between source and dashboard must be explained."],
}
