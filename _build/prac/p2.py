"""Week 2 PRACTICAL blocks and the real files they use (00_Tutor_Practicals/Week2_Data)."""
import json
import os

import numpy as np
import pandas as pd

import datakit as K
import w2a as A
from pdata import HOSP, HOTEL, MOMO, RETAIL, STORES

LOADTO = "Load ▾ > Load To… > Table > Existing worksheet =$A$1 > OK"
CLOSE_LOAD = "Home > Close & Load ▾ > Close & Load To… > Table > Existing worksheet =$A$1 > OK"

# ------------------------------------------------------------------------------------------- frames for the files
BOOK = HOTEL.head(25)[["BookingID", "BookedOn", "CheckIn", "Nights", "RoomType", "Channel", "Rate", "Status"]]
PAT = HOSP.head(20)[["PatientID", "AdmitDate", "Ward", "Age", "Diagnosis", "LOS", "Bill"]]
NAIRA = pd.DataFrame([["Bódìjà", "Ìbàdàn", "Rice 50kg", 76500], ["Ọjà Ọba", "Ìbàdàn", "Garri (paint)", 3000],
                      ["Mile 12", "Lagos", "Tomatoes (basket)", 38000], ["Ọ̀yìngbò", "Lagos", "Palm oil 5L", 9800],
                      ["Kuto", "Abẹ́òkúta", "Beans (paint)", 4200], ["Wuse", "Abuja", "Yam (tuber)", 3600]],
                     columns=["Market", "City", "Item", "Price (₦)"])
_newag = MOMO[MOMO.Agent == "AG-58 Aba Rd"][["TxnID", "Type", "Amount", "Fee"]].head(5).reset_index(drop=True)
_fu0 = A._fu.iloc[0]
_nstores = len(STORES)

# ---- a full year of SuperMart orders for PivotTables at real size (same stores, products and prices as the sheets)
_rng = np.random.default_rng(2025)
_prices = RETAIL.groupby(["Category", "Product"]).UnitPrice.first().reset_index()
_st = STORES.set_index("Store")
_sw = np.array([0.20, 0.16, 0.11, 0.14, 0.08, 0.12, 0.09, 0.10])            # Ikeja ... Sabon Gari (order of STORES)
_season = np.array([0.95, 0.85, 0.95, 1.10, 0.95, 0.90, 0.90, 0.95, 1.00, 1.00, 1.15, 1.55])
_days = pd.date_range("2025-01-01", "2025-12-31")
_dw = np.array([_season[d.month - 1] * (1.25 if d.dayofweek >= 5 else 1.0) for d in _days])
_n = 2400
_d = _rng.choice(len(_days), _n, p=_dw / _dw.sum())
_s = _rng.choice(len(STORES), _n, p=_sw)
_pw = np.array([0.08, 0.06, 0.03, 0.10, 0.10, 0.07, 0.16, 0.12, 0.13, 0.05, 0.03, 0.07])
_p = _rng.choice(len(_prices), _n, p=_pw / _pw.sum())
_q = _rng.choice([1, 2, 3, 4, 5, 6], _n, p=[0.38, 0.27, 0.15, 0.10, 0.06, 0.04])
_disc = _rng.choice([0.0, 0.05, 0.10], _n, p=[0.64, 0.16, 0.20])
BIG = pd.DataFrame({"OrderDate": _days[_d], "Store": STORES.Store.values[_s]}).assign(
    City=lambda x: x.Store.map(_st.City), Zone=lambda x: x.Store.map(_st.Zone),
    Category=_prices.Category.values[_p], Product=_prices.Product.values[_p], Qty=_q,
    UnitPrice=_prices.UnitPrice.values[_p], Discount=_disc,
    Payment=_rng.choice(["Transfer", "POS", "Card", "Cash"], _n, p=[0.41, 0.24, 0.18, 0.17]))
BIG = BIG.sort_values(["OrderDate", "Store"], kind="stable").reset_index(drop=True)
BIG["Sales"] = (BIG.Qty * BIG.UnitPrice * (1 - BIG.Discount)).round(-1).astype(int)
BIG.insert(0, "OrderID", [f"SM-{25001 + i}" for i in range(_n)])
BIG["OrderDate"] = BIG.OrderDate.dt.strftime("%Y-%m-%d")
BIG = BIG[["OrderID", "OrderDate", "Store", "City", "Zone", "Category", "Product", "Qty", "UnitPrice", "Discount", "Sales", "Payment"]]
_bs = BIG.groupby("Store").Sales.sum().sort_values(ascending=False)
_bm = BIG.groupby(BIG.OrderDate.str[5:7]).Sales.sum()
_mname = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
_top_m, _low_m = _mname[int(_bm.idxmax()) - 1], _mname[int(_bm.idxmin()) - 1]

# ---- orders.json: the same 15 orders as orders.csv, nested inside a record (what an API returns)
ORDERS_JSON = {"source": "SuperMart Nigeria order API", "exported": "2025-07-01",
               "orders": [{k: (v.isoformat() if hasattr(v, "isoformat") else (int(v) if isinstance(v, (int, np.integer)) else str(v)))
                           for k, v in row.items()} for row in A._csv.to_dict("records")]}
_n_ord, _n_ordc = len(A._csv), A._csv.shape[1]
_pg_rows = len(A.PAGED)
_pg_true = int(A.PAGED[~A.PAGED.TxnID.isin(["TOTAL", "TxnID"])].Amount.astype(int).sum())
_pg_n = int((~A.PAGED.TxnID.isin(["TOTAL", "TxnID"])).sum())
_long_n = len(A.BUL) * 4

P2 = {
    "2.1.2": dict(practical=dict(file=["orders.csv", "orders.json", "hotel_bookings.xlsx", "market_bulletin.pdf"], steps=[
        ("Open Week2_Data in File Explorer > View > Show > tick File name extensions",
         "Every name now ends in its format: .csv, .txt, .json, .xlsx, .xls, .pdf, .html"),
        ("Right-click orders.csv > Open with > Notepad", f"Plain text: a header line and {_n_ord} lines of values separated by commas. No formulas, no formatting"),
        ("Open orders.json in Notepad", f"The same {_n_ord} orders, but nested: braces {{ }} around each order, every value labelled with its field "
         "name, and the orders inside a list [ ]"),
        ("Open hotel_bookings.xlsx in Notepad, then close it without saving",
         "Unreadable characters starting with PK: an .xlsx is a zipped package of sheets, styles and tables, not plain text"),
        ("Double-click market_bulletin.pdf", "A printed page: you can read the table but cannot click a cell. Excel has to extract it (module 2.4)"),
        ("Back in Excel: Data > Get Data > From File > From JSON > orders.json",
         "The Power Query Editor shows one Record: source, exported, and orders = List"),
        ("Click List next to orders > To Table > OK > click the expand icon on Column1 > untick 'Use original column name as prefix' > OK, "
         "then " + CLOSE_LOAD, f"{_n_ord} rows, {_n_ordc} columns: the nested file is now a flat table"),
    ])),
    "2.2.5": dict(practical=dict(file="orders.csv", steps=[
        ("Data > From Text/CSV > orders.csv", "A preview window with three buttons: Load, Load ▾ and Transform Data"),
        ("Click Transform Data", f"The Power Query Editor opens: the query 'orders' in the Queries pane, {_n_ord} rows and {_n_ordc} columns, and "
         "Applied Steps Source, Promoted Headers, Changed Type"),
        (CLOSE_LOAD, f"{_n_ord} orders in a green table; the editor closes"),
        ("Reopen it: Data > Queries & Connections > double-click 'orders'", "The same editor, with the same steps: the query is saved in the workbook"),
        ("Close the editor (top-right X; Keep if asked), then Data > Get Data > Launch Power Query Editor",
         "A third way in. Ask: 'Which route will you use most?' (from a file: Transform Data; later: double-click the query)"),
    ])),
    "2.2.10": dict(steps=None, practical=dict(file="orders.csv", steps=[
        ("Data > From Text/CSV > orders.csv > Load ▾ > Load To…",
         "The Import Data box: Table, PivotTable Report, PivotChart, Only Create Connection, and a tick box 'Add this data to the Data Model'"),
        ("Table > Existing worksheet =$A$1 > OK", f"{_n_ord} rows in a green table. Queries & Connections says 'orders: {_n_ord} rows loaded'"),
        ("In Queries & Connections right-click orders > Load To… > Only Create Connection > OK > OK to the data-loss warning",
         "The table disappears from the sheet; the pane now says 'Connection only'. The query and its steps are still there"),
        ("Right-click orders > Load To… > Only Create Connection and tick Add this data to the Data Model > OK",
         f"'{_n_ord} rows loaded' again, but no sheet: the rows live in the Data Model. Data > Manage Data Model shows them"),
        ("Ask: 'One million rows, used only in a PivotTable. Which choice?'",
         "Connection only + Data Model: a sheet holds at most 1,048,576 rows; the Data Model has no such limit"),
    ])),
    "2.4.3": dict(practical=dict(file="market_bulletin.pdf", steps=[
        ("Data > Get Data > From File > From PDF > market_bulletin.pdf > Table001 > Transform Data",
         f"The bulletin as it was printed: {len(A.BUL)} rows; Market, Item, Jan, Feb, Mar, Apr. Wide: one column per month"),
        ("Click Market, Ctrl+click Item > Transform > Unpivot Columns ▾ > Unpivot Other Columns",
         f"{_long_n} rows: Market, Item, Attribute, Value. Each price now has its own row"),
        ("Double-click the Attribute header > type Month; Value > Price. Check Price is a whole number (123 icon)",
         "Market | Item | Month | Price: tidy, ready for a PivotTable or a chart"),
        (CLOSE_LOAD, f"{_long_n} tidy rows on the new sheet, the same as the result below"),
        ("Ask: 'Next month's PDF adds a May column. What breaks?'",
         "Nothing: Unpivot OTHER Columns keeps Market and Item and turns every other column into rows, so May is picked up on Refresh"),
    ])),
    "2.5.14": dict(practical=dict(file="paged_export.csv", steps=[
        ("Open paged_export.csv in Notepad", "The export prints the header again on each page and a TOTAL line after each page"),
        ("Data > From Text/CSV > paged_export.csv > Transform Data",
         f"{_pg_rows} rows. Amount shows ABC (text), because the repeated 'Amount' header lines are text"),
        ("TxnID filter arrow > untick TOTAL and TxnID > OK", f"{_pg_n} rows: only the real transactions"),
        ("Amount type icon > Whole Number, then " + CLOSE_LOAD, f"{_pg_n} transactions; numbers now line up on the right"),
        ("In an empty cell: =SUM of the Amount column", f"₦{_pg_true:,}: the right total, half of the wrong SUM in the task below (₦{2 * _pg_true:,}). Next month's export is cleaned by Refresh"),
    ])),
    "2.5.17": dict(practical=dict(file=["customers_bank.csv", "naira_prices.csv"], steps=[
        ("Data > From Text/CSV > customers_bank.csv > Transform Data",
         "Phone shows 8031234567 and AccountNo 123456789: the zeros are already gone"),
        ("In Applied Steps click Changed Type and read the formula bar",
         "{\"Phone\", Int64.Type}: Power Query guessed the types and turned the IDs into whole numbers"),
        ("Delete Changed Type (the X beside it)", "08031234567 and 0123456789 are back: every column is text again"),
        ("Set only OpenedOn: type icon > Using Locale… > Date, English (United Kingdom) > OK, then " + CLOSE_LOAD,
         "Phones and accounts stay text with their zeros; =LEN on any phone gives 11"),
        ("Data > From Text/CSV > naira_prices.csv: look at File Origin before loading",
         "If you see 'â‚¦', the encoding is wrong: choose 65001: Unicode (UTF-8) here, before loading. Then Cancel"),
    ])),
    "2.1.3": dict(steps=None, about="The same 25 bookings that sit in Week2_Data\\hotel_bookings.xlsx as the table tBookings.",
                  practical=dict(file=["hotel_bookings.xlsx", "hotel_bookings_2003.xls"], steps=[
        ("Data > Get Data > From File > From Workbook > hotel_bookings.xlsx > Import",
         "The Navigator lists the sheet 'Bookings' AND the table 'tBookings' (table icon)"),
        ("Click tBookings > " + LOADTO, "25 bookings in a green query table; BookedOn and CheckIn arrive as real dates"),
        ("Repeat with hotel_bookings_2003.xls (the old format) and click its sheet",
         "Only the sheet 'Bookings' is listed: .xls files have no tables. Power Query uses the first row as headers"),
    ])),
    "2.1.4": dict(steps=None, about="What is inside Week2_Data\\orders.csv, line by line: a header line and 15 order lines.",
                  practical=dict(file="orders.csv", steps=[
        ("Right-click orders.csv in File Explorer > Open with > Notepad", "Plain text: commas between values, no formatting"),
        ("Data > From Text/CSV > orders.csv > Import", "A preview: Delimiter Comma detected; OrderDate already shown as dates"),
        (LOADTO, "15 rows, 8 columns in a green table"),
    ])),
    "2.1.5": dict(steps=None, about="What is inside Week2_Data\\admissions.txt: the hospital export, values separated by pipes.",
                  practical=dict(file="admissions.txt", steps=[
        ("Data > From Text/CSV > admissions.txt > Import", "If Excel guesses wrong, everything sits in one column"),
        ("Delimiter: --Custom-- > type | > " + LOADTO, "Six columns, PatientID to Bill, 12 rows"),
    ])),
    "2.1.6": dict(steps=None, about="What is inside Week2_Data\\customers.csv. Addresses contain commas and are wrapped in quotes.",
                  practical=dict(file="customers.csv", steps=[
        ("Open customers.csv in Notepad", "\"12 Allen Avenue, Ikeja\": the quotes wrap an address that contains a comma"),
        ("Data > From Text/CSV > customers.csv > " + LOADTO,
         "5 columns. Each address stays in ONE cell: Power Query reads the quotes as a text qualifier"),
    ])),
    "2.1.7": dict(steps=None, about="What is inside Week2_Data\\customers_bank.csv: phones and account numbers with leading zeros, "
                                    "and dd/mm dates.",
                  practical=dict(file="customers_bank.csv", steps=[
        ("First, the WRONG way: double-click customers_bank.csv in File Explorer",
         "It opens as its own workbook: 08031234567 shows as 8031234567, 0001234567 as 1234567, and on a US-format PC "
         "03/04/2025 becomes 4 March. Close it without saving"),
        ("Back on the new sheet: Data > From Text/CSV > customers_bank.csv > Transform Data", "The Power Query Editor"),
        ("Click the 123 icon on Phone > Text > Replace current; the same for AccountNo",
         "08031234567 and 0001234567 keep their zeros"),
        ("Click the icon on OpenedOn > Using Locale… > Date, English (United Kingdom) > OK, then " + CLOSE_LOAD,
         "03/04/2025 arrives as 3 April 2025: every value survives"),
    ])),
    "2.1.8": dict(steps=None, about="What is inside Week2_Data\\eu_prices.csv: semicolon-separated, comma decimals, saved in UTF-8.",
                  practical=dict(file=["eu_prices.csv", "naira_prices.csv"], steps=[
        ("Data > From Text/CSV > eu_prices.csv > Delimiter: Semicolon > Transform Data",
         "Price shows 7800050 or an error: the comma was not read as a decimal point"),
        ("Price: click its type icon > Using Locale… > Decimal Number, German (Germany); same for Discount > " + CLOSE_LOAD,
         "Price 78000.5 and Discount 0.05"),
        ("Data > From Text/CSV > naira_prices.csv > File Origin: 1252: Western European (Windows)",
         "'Price (â‚¦)' and 'BÃ³dÃ¬jÃ ': the bytes are read with the wrong encoding"),
        ("File Origin: 65001: Unicode (UTF-8)", "'Price (₦)' and 'Bódìjà', 'Abẹ́òkúta' are correct. Load is not needed: Cancel"),
    ])),
    "2.3.1": dict(steps=None, about="The same 20 admissions that sit in Week2_Data\\patients.xlsx as the table tPatients.", practical=dict(file="patients.xlsx", steps=[
        ("Data > Get Data > From File > From Workbook > patients.xlsx > Import",
         "Navigator: the sheet 'Admissions' and the table 'tPatients'. Prefer the table: clean headers, exact size"),
        ("Tick tPatients > Transform Data", "The Power Query Editor with 20 rows, 7 columns"),
        (CLOSE_LOAD, "20 patients on the new sheet"),
    ])),
    "2.3.2": dict(steps=None, about="What is inside Week2_Data\\momo_week.csv: one mobile-money agent's week.",
                  practical=dict(file="momo_week.csv", steps=[
        ("Data > From Text/CSV > momo_week.csv > Transform Data",
         "Applied Steps: Source, Promoted Headers, Changed Type. DateTime was detected as date/time"),
        (CLOSE_LOAD, f"{len(A._mm)} transactions on the new sheet"),
    ])),
    "2.3.3": dict(steps=None, about="What is inside Week2_Data\\abuja_weather.txt: 12 months of readings separated by tabs.",
                  practical=dict(file="abuja_weather.txt", steps=[
        ("Data > From Text/CSV > abuja_weather.txt", "Delimiter: Tab is detected (pick it yourself if not)"),
        (LOADTO, "5 columns, 12 months"),
    ])),
    "2.3.4": dict(steps=None, practical=dict(file="orders_jan_feb.xlsx", steps=[
        ("Data > Get Data > From File > From Workbook > orders_jan_feb.xlsx > tick 'Select multiple items' > tJanA and tFebA "
         "> Transform Data", f"Two queries: tJanA ({len(A.JANA)} rows) and tFebA ({len(A.FEBA)} rows)"),
        ("Home > Append Queries ▾ > Append Queries as New > tJanA + tFebA > OK", f"Append1 with {len(A._app)} rows"),
        ("Select Append1 > " + CLOSE_LOAD, "January and February in one table"),
    ], close="Delete the sheet, then delete the three queries in Data > Queries & Connections")),
    "2.3.5": dict(steps=None, practical=dict(file=["Agents (folder of 3 CSV files)", "Agents_new\\aba_rd.csv"], steps=[
        ("Data > Get Data > From File > From Folder > Week2_Data\\Agents > Open", "The three files are listed"),
        ("Combine ▾ > Combine & Transform Data > OK (sample file: first file)",
         f"{len(A._comb)} rows with a Source.Name column; a Helper Queries group appears"),
        (CLOSE_LOAD, f"{len(A._comb)} transactions from three agents"),
        ("In File Explorer copy Agents_new\\aba_rd.csv into the Agents folder > Data > Refresh All",
         f"{len(A._comb) + len(_newag)} rows: the fourth agent arrives with no extra work"),
    ], close="Move aba_rd.csv back to Agents_new (ready for the next class). Delete the sheet and every query, including "
             "the Helper Queries group")),
    "2.3.6": dict(steps=None, practical=dict(file="momo_week.csv", steps=[
        ("Data > From Text/CSV > momo_week.csv > " + LOADTO, f"{len(A._mm)} transactions"),
        ("In File Explorer move momo_week.csv into a new folder Week2_Data\\moved > Data > Refresh All",
         "An error: the query cannot find the file at its old path"),
        ("Data > Get Data > Data Source Settings > select the old path > Change Source… > Browse to the moved file > OK > "
         "Close > Refresh All", "The data loads again: the path was changed once, in one place"),
    ], close="Move momo_week.csv back to Week2_Data. Delete the sheet and the query")),
    "2.3.7": dict(steps=None, about="The same 12 petrol prices that are in Week2_Data\\fuel_prices.csv (state, month, price per litre).", practical=dict(file="fuel_prices.csv", steps=[
        ("Data > From Text/CSV > fuel_prices.csv > " + LOADTO, f"12 rows; {_fu0.State} {_fu0.Month} is ₦{_fu0.PricePerLitre:,}"),
        (f"Open fuel_prices.csv in Notepad, change {_fu0.PricePerLitre} on the {_fu0.State},{_fu0.Month} line to 1000 > Save",
         "The source changed; the sheet still shows the old value"),
        ("Data > Refresh All", f"{_fu0.State} {_fu0.Month} now shows 1000: the output follows the source"),
    ], close=f"In Notepad set the price back to {_fu0.PricePerLitre} and save. Delete the sheet and the query")),
    "2.4.1": dict(steps=None, concept=("Web import", "From Web reads the HTML tables on a web page, a live site or a saved .html "
                                    "file, into Excel."), practical=dict(file="store_directory.html", steps=[
        ("Right-click store_directory.html > Open with > your browser", "A SuperMart web page with two tables: stores and opening hours"),
        ("In File Explorer right-click the file > Copy as path. Excel: Data > From Web > paste the path (remove the quotes) > OK",
         "The Navigator lists Table 1, Table 2 and Document"),
        ("Click Table 1 > " + LOADTO, f"{_nstores} stores with StoreID, City, Zone, Opened and FloorSqm"),
        ("Online version (internet needed): From Web > https://en.wikipedia.org/wiki/List_of_Nigerian_states_by_population",
         "The same Navigator for a live public page"),
    ])),
    "2.4.2": dict(steps=None, about="The bulletin inside Week2_Data\\market_bulletin.pdf: 12 market-item rows, January to April. "
                                    "This is what From PDF should return.", practical=dict(file="market_bulletin.pdf", steps=[
        ("Open market_bulletin.pdf", "A one-page bulletin: food prices in 3 markets, January to April"),
        ("Data > Get Data > From File > From PDF > market_bulletin.pdf", "Navigator: Table001 (Page 1) and Page001"),
        ("Click Table001 > Transform Data", "Market, Item, Jan, Feb, Mar, Apr. Check that the months are whole numbers"),
        (CLOSE_LOAD, f"{len(A.BUL)} rows: the PDF is now data"),
    ])),
    "2.4.4": dict(practical=dict(file="bank_statement.pdf", steps=[
        ("Open bank_statement.pdf", f"{len(A.STMT)} transactions and a closing total of ₦{A.STMT.Amount.sum():,}"),
        ("Data > Get Data > From File > From PDF > bank_statement.pdf > Table001 > " + LOADTO,
         "The statement as a table. The Total row comes in too: filter it out before comparing with the ledger below"),
    ])),
    "2.10.5": dict(practical=dict(file="supermart_sales_2025.csv", steps=[
        ("Data > From Text/CSV > supermart_sales_2025.csv > Load ▾ > Load To… > PivotTable Report > Existing worksheet "
         "=$A$1 > OK", f"An empty PivotTable over {_n:,} orders (a full year)"),
        ("Drag Store to Rows and Sales to Values; sort largest to smallest",
         f"{_nstores} stores; {_bs.index[0]} first with ₦{_bs.iloc[0] / 1e6:,.1f} million"),
        ("Drag OrderDate to Columns", f"Excel groups by month: {_top_m} is the busiest month, {_low_m} the quietest"),
    ])),
}


def _html(path):
    hours = [["Ikeja", "8am-9pm", "8am-9pm", "12pm-7pm"], ["Lekki", "8am-9pm", "8am-10pm", "12pm-8pm"],
             ["Bodija", "8am-8pm", "8am-8pm", "Closed"], ["Wuse", "8am-9pm", "9am-9pm", "1pm-7pm"],
             ["Garki", "8am-8pm", "9am-8pm", "Closed"], ["Trans-Amadi", "8am-9pm", "8am-9pm", "1pm-7pm"],
             ["Ogui", "8am-8pm", "8am-8pm", "Closed"], ["Sabon Gari", "7am-8pm", "7am-8pm", "10am-6pm"]]
    tr = lambda r, tag="td": "<tr>" + "".join(f"<{tag}>{v}</{tag}>" for v in r) + "</tr>"  # noqa: E731
    t1 = tr(STORES.columns, "th") + "".join(tr(r) for r in STORES.values.tolist())
    t2 = tr(["Store", "Mon-Fri", "Saturday", "Sunday"], "th") + "".join(tr(r) for r in hours)
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>SuperMart Nigeria - Store Directory</title>
<style>body{{font-family:Segoe UI,Arial,sans-serif;margin:32px;color:#222}}h1{{color:#1F3A5F}}nav a{{margin-right:16px}}
table{{border-collapse:collapse;margin:12px 0 28px}}th,td{{border:1px solid #999;padding:6px 12px}}th{{background:#1F3A5F;color:#fff}}</style>
</head><body>
<nav><a href="#">Home</a><a href="#">Stores</a><a href="#">Careers</a><a href="#">Contact</a></nav>
<h1>Store Directory</h1>
<p>SuperMart runs {_nstores} stores in five zones. Floor space is in square metres. Last updated 1 July 2025.</p>
<h2>Our stores</h2>
<table>{t1}</table>
<h2>Opening hours</h2>
<table>{t2}</table>
<p>Public holidays: 10am-6pm at all stores.</p>
</body></html>
"""
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)


def write(folder):
    j = lambda *p: os.path.join(folder, *p)  # noqa: E731
    K.write_xlsx(j("hotel_bookings.xlsx"), [dict(name="Bookings", df=BOOK, table="tBookings", fmts={"Rate": "naira"})])
    K.write_xls(j("hotel_bookings_2003.xls"), [dict(name="Bookings", df=BOOK)])
    K.write_csv(j("orders.csv"), A._csv)
    K.write_csv(j("admissions.txt"), A._txt, sep="|")
    K.write_csv(j("customers.csv"), A.ADDR)
    K.write_csv(j("customers_bank.csv"), A.SAFE)
    K.write_lines(j("eu_prices.csv"), A.EU)
    K.write_csv(j("naira_prices.csv"), NAIRA)
    K.write_xlsx(j("patients.xlsx"), [dict(name="Admissions", df=PAT, table="tPatients", fmts={"Bill": "naira"})])
    K.write_csv(j("momo_week.csv"), A._mm)
    K.write_csv(j("abuja_weather.txt"), A._wx, sep="\t")
    K.write_xlsx(j("orders_jan_feb.xlsx"), [dict(name="January", df=A.JANA, table="tJanA", fmts={"Sales": "naira"}),
                                            dict(name="February", df=A.FEBA, table="tFebA", fmts={"Sales": "naira"})])
    for f, d in A.FOLDER.items():
        K.write_csv(j("Agents", f), d)
    K.write_csv(j("Agents_new", "aba_rd.csv"), _newag)
    K.write_csv(j("fuel_prices.csv"), A._fu)
    _html(j("store_directory.html"))
    K.write_pdf(j("market_bulletin.pdf"), "Monthly Food Price Bulletin, January to April 2025",
                "Average retail price in naira (₦) from field checks in three markets: Mile 12 (Lagos), Bodija (Ibadan) "
                "and Wuse (Abuja).", list(A.BUL.columns),
                [[r[0], r[1]] + [K.money(v) for v in r[2:]] for r in A.BUL.values.tolist()],
                notes=["Prices are the average of three readings per market per month. Units: basket, tuber, paint (about 2.5 kg) "
                       "or bag as shown.", "Fictional data prepared for the ETEH Bootcamp."],
                org="MARKET WATCH NIGERIA", widths=[70, 130, 60, 60, 60, 60])
    st = A.STMT.copy()
    st["Date"] = pd.to_datetime(st.DateTime).dt.strftime("%Y-%m-%d")
    st["Time"] = pd.to_datetime(st.DateTime).dt.strftime("%H:%M")
    K.write_pdf(j("bank_statement.pdf"), "Statement of Account: SuperMart Agent Collections",
                "Account 0123456789  ·  Period 5 to 11 May 2025  ·  Currency NGN (₦)",
                ["Date", "Time", "TxnID", "Type", "Amount"],
                [[a, b, c, d, K.money(e)] for a, b, c, d, e in st[["Date", "Time", "TxnID", "Type", "Amount"]].values.tolist()],
                footer_rows=[["", "", "", "Total", K.money(st.Amount.sum())]],
                notes=["Unity Trust Bank Plc (fictional). Please report any discrepancy within 14 days."],
                org="UNITY TRUST BANK", widths=[80, 50, 80, 90, 90])
    K.write_csv(j("supermart_sales_2025.csv"), BIG)
    with open(j("orders.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(ORDERS_JSON, indent=2, ensure_ascii=False) + "\n")
    K.write_csv(j("paged_export.csv"), A.PAGED)
