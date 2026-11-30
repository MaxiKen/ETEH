"""Week 3 PRACTICAL blocks and the real files they use (00_Tutor_Practicals/Week3_Data)."""
import os

import datakit as K
import w3a as A
import w3b as B

_n = {t: len(d) for t, d in A.TABLES.items()}
_tabs = ", ".join(f"{t} ({n})" for t, n in _n.items())
LOADTO = "Load ▾ > Load To… > Table > Existing worksheet =$A$1 > OK"
SETUP_SQL = "\n".join(A.SETUP)

P3 = {
    "3.2.2": dict(steps=None, about="The setup script inside Week3_Data\\shop_setup.sql: it creates the four tables of shop.db and their rows.",
                  practical=dict(sheet=False, file=["shop.db", "shop_setup.sql"], steps=[
        ("DB Browser for SQLite > Open Database > Week3_Data\\shop.db", f"Database Structure lists 4 tables: {_tabs} rows"),
        ("To show how it was built: New Database > save as shop_test.db > Cancel the table dialog > Execute SQL > Open SQL "
         "file > shop_setup.sql > Execute all (F5) > Write Changes (Ctrl+S)", "The same 4 tables appear in shop_test.db"),
        ("Close Database (Ctrl+F4), then delete shop_test.db", "shop.db stays clean for every SQL topic"),
    ])),
    "3.3.3": dict(steps=None, practical=dict(file="shop.db", steps=[
        ("Windows: ODBC Data Sources (64-bit) > User DSN > Add > SQLite3 ODBC Driver > Data Source Name: shop > Database "
         "Name: Browse to Week3_Data\\shop.db > OK", "The DSN 'shop' is listed"),
        ("Excel: Data > Get Data > From Other Sources > From ODBC > DSN: shop > OK", "The Navigator shows customers, orders, products, stores"),
        ("Tick orders > " + LOADTO, f"{_n['orders']} orders straight from the database"),
    ])),
    "3.3.5": dict(steps=None, practical=dict(file="shop.db", steps=[
        ("Data > Get Data > From Other Sources > From ODBC > DSN: shop > Advanced options > paste the SQL below > OK > Load ▾ > "
         "Load To… > Existing worksheet =$A$1", f"{len(A._odbc) - 1} rows (one per store) instead of {_n['orders']} orders"),
    ])),
    "3.3.6": dict(steps=None, practical=dict(file="shop.db", steps=[
        ("From ODBC > DSN: shop > tick orders > " + LOADTO, f"{_n['orders']} orders"),
        ("DB Browser > open shop.db > Execute SQL > run the INSERT below > Write Changes (Ctrl+S)",
         f"orders now has {_n['orders'] + 1} rows in the database"),
        ("Excel: Data > Refresh All", f"The table shows {_n['orders'] + 1} rows, including SM-1031"),
    ], close="Undo the demo: in DB Browser run DELETE FROM orders WHERE order_id = 'SM-1031'; > Write Changes. Then delete "
             "the sheet and the query")),
    "3.3.8": dict(steps=None, practical=dict(file=["shop.db", "orders.csv"], steps=[
        ("DB Browser > open shop.db > File > Export > Table(s) as CSV file > orders > Save (e.g. on the Desktop)",
         "A text file of the orders (a ready-made copy is Week3_Data\\orders.csv)"),
        ("Excel: Data > From Text/CSV > the exported file > " + LOADTO, f"{_n['orders']} rows in a table: no driver needed"),
    ])),
    "3.10.2": dict(steps=None, concept=("CSV into a database", "import an extract file as a table, so SQL can check it."),
                   practical=dict(sheet=False, file="visits.csv", steps=[
        ("Open visits.csv in Notepad", f"The Mercyland extract: a header and {len(B.EXT)} visit lines"),
        ("DB Browser > New Database > save as hospital.db > Cancel the table dialog", "An empty database"),
        ("File > Import > Table from CSV file > visits.csv > tick 'Column names in first line' > OK > Write Changes",
         f"Table visits with {len(B.EXT)} rows. Keep hospital.db for 3.10.3"),
    ])),
    "3.10.3": dict(steps=[(f"Run each check in DB Browser on hospital.db (3.10.2)",
                           f"{B._ndup} duplicated visit(s); {B._nblank} with no discharge; {B.EXT.ward.nunique()} ward spellings")],
                   practical=dict(file="visits.csv", steps=[
        ("Data > From Text/CSV > visits.csv > Transform Data", f"{len(B.EXT)} rows in the Power Query Editor"),
        ("Home > Remove Rows > Remove Duplicates; ward > Transform > Format > Trim; ward > Replace Values for each misspelling; "
         "discharge filter: untick (null)", f"{len(B.CLEAN)} clean visits; every step is listed in Applied Steps"),
        ("Home > Close & Load ▾ > Close & Load To… > Existing worksheet =$A$1", f"{len(B.CLEAN)} rows, the same as the result below"),
    ])),
}


def write(folder):
    j = lambda *p: os.path.join(folder, *p)  # noqa: E731
    K.write_sqlite(j("shop.db"), SETUP_SQL)
    with open(j("shop_setup.sql"), "w", encoding="utf-8", newline="\r\n") as fh:
        fh.write("-- SuperMart shop database: run in DB Browser > Execute SQL\n" + SETUP_SQL + "\n")
    K.write_csv(j("orders.csv"), A.ORD)
    K.write_csv(j("visits.csv"), B.EXT)
