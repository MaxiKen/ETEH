"""Week 2 tutor practicals, part A: 2.1 - 2.7 (external data, Power Query, Excel cleaning).

Every cleaning topic has its own small dataset that contains exactly the problem being taught."""
from datetime import date as D

import pandas as pd

from pdata import (DELIV, FARM, FUEL, GOV, HOSP, HOTEL, LOANS, MARKET, MOMO, POWER, RAIN, RENT, RETAIL, STAFF, STORES, TELCO, UNIV,
                   blk, csv_lines, fmts_of, rows)
from pkit import M, T


def grid(df):
    return rows(df)


def frame(r):
    return pd.DataFrame(r[1:], columns=r[0])


def ng(x):
    return f"₦{x:,.0f}"


NOTEPAD = "Copy the grey lines, paste into Notepad, save as {f} (Encoding: UTF-8) on the Desktop"

# ---------------------------------------------------------------------------------------------- 2.1
_csv = RETAIL.head(15)[["OrderID", "OrderDate", "Store", "Category", "Product", "Qty", "UnitPrice", "Sales"]]
_txt = HOSP.head(12)[["PatientID", "AdmitDate", "Ward", "Diagnosis", "LOS", "Bill"]]
ADDR = pd.DataFrame([["C-101", "Adaeze Okafor", "12 Allen Avenue, Ikeja", "Lagos", 45000], ["C-102", "Babatunde Adeyemi", "4 Ring Road, Challenge", "Oyo", 38500],
                     ["C-103", "Chinedu Eze", "7 Zik Avenue, Uwani", "Enugu", 52000], ["C-104", "Hauwa Bello", "21 Ahmadu Bello Way, Kaduna North", "Kaduna", 61000],
                     ["C-105", "Mfon Etim", "3 Oron Road, Uyo", "Akwa Ibom", 29900], ["C-106", "Garba Musa", "15 Murtala Mohammed Way, Kano", "Kano", 47250],
                     ["C-107", "Ngozi Uche", "9 Aba Road, Port Harcourt", "Rivers", 33000], ["C-108", "Tunde Ojo", "2 Adeola Odeku St, Victoria Island", "Lagos", 88000]],
                    columns=["CustomerID", "Name", "Address", "State", "LastOrder"])
SAFE = pd.DataFrame([["Adaeze Okafor", "08031234567", "0123456789", "03/04/2025"], ["Babatunde Adeyemi", "07045551202", "0034567812", "14/04/2025"],
                     ["Chinedu Eze", "09055501203", "1209876543", "05/05/2025"], ["Hauwa Bello", "08105551208", "0056781234", "12/05/2025"],
                     ["Mfon Etim", "08025551299", "2087654321", "01/06/2025"], ["Garba Musa", "07065551207", "0098765432", "09/06/2025"],
                     ["Ngozi Uche", "09125551210", "3012345678", "11/06/2025"], ["Tunde Ojo", "08135551211", "0001234567", "30/06/2025"],
                     ["Kemi Adeola", "08145551211", "0441234567", "02/07/2025"], ["Lawal Sani", "07015551212", "0712345678", "07/07/2025"]],
                    columns=["Customer", "Phone", "AccountNo", "OpenedOn"])
EU = ["Product;Category;Price;Discount", "Rice 50kg;Groceries;78000,50;0,05", "Vegetable oil 5L;Groceries;16500,00;0,00",
      "Blender;Electronics;38000,75;0,10", "Ankara 6 yards;Fashion;15000,00;0,00", "Gas cooker;Home;120000,25;0,05",
      "Power bank;Electronics;18500,00;0,10", "Sneakers;Fashion;32000,00;0,00", "Standing fan;Home;42000,90;0,05"]
m21 = M("2.1 External Formats", "Module 2.1 External Data and File Formats", [
    T("2.1.1", "What Is External Data?", "External data lives outside this workbook: CSV exports, other workbooks, databases, web pages, PDFs. "
      "We bring it in with Data > Get Data so it can be refreshed."),
    T("2.1.2", "Common Data File Formats", "Know what each format keeps. .xlsx: an Excel workbook (formulas, formatting, many sheets). "
      ".csv: comma-separated text, values only. .txt: text with any delimiter (tab, pipe). .json: nested web/API data. "
      ".pdf: a printed page; tables must be extracted."),
    T("2.1.3", "Importing from .xlsx and .xls Workbooks", "Import a table from another workbook. Here THIS workbook is the source: "
      "the hotel bookings table tBookings.", data=[blk(HOTEL, ["BookingID", "BookedOn", "CheckIn", "Nights", "RoomType", "Channel", "Rate", "Status"], 25,
                                                        table="tBookings")],
      steps=[("Save this file. Data > Get Data > From File > From Workbook > pick this file", "The Navigator lists every sheet and table"),
             ("Click tBookings > Load", "A new sheet with the 25 bookings as a green query table")]),
    T("2.1.4", "Importing from CSV Files", "A CSV is plain text: one row per line, commas between values. A SuperMart POS export:",
      data=[csv_lines(_csv, caption="orders.csv")],
      steps=[(NOTEPAD.format(f="orders.csv"), "A small file orders.csv"),
             ("Data > From Text/CSV > orders.csv > Load", "A table with 15 rows and 8 columns; OrderDate is a real date")]),
    T("2.1.5", "Importing from TXT Files", "Text files often use a pipe | or tab instead of commas. The hospital system exports with pipes:",
      data=[csv_lines(_txt, sep="|", caption="admissions.txt")],
      steps=[(NOTEPAD.format(f="admissions.txt"), "admissions.txt"),
             ("Data > From Text/CSV > admissions.txt > Delimiter: --Custom-- |", "Six columns: PatientID … Bill, 12 rows")]),
    T("2.1.6", "Understanding Delimiters and Text Qualifiers", "Addresses contain commas. Quotes (\") keep a comma inside a value together.",
      data=[csv_lines(ADDR, caption="customers.csv")],
      steps=[("Select the grey lines > Data > Text to Columns > Delimited > Comma, Text qualifier \" > Finish",
              "5 columns. '12 Allen Avenue, Ikeja' stays in ONE cell because of the quotes")]),
    T("2.1.7", "Importing Data into Excel Safely", "Use Get Data (not double-clicking the CSV) so Excel does not damage phone numbers, "
      "account numbers and dd/mm dates.", data=[csv_lines(SAFE, caption="customers_bank.csv")],
      steps=[(NOTEPAD.format(f="customers_bank.csv") + ", then double-click it", "Phones lose the leading 0 (8031234567); 0001234567 becomes 1234567; "
              "03/04/2025 may be read as 4 March"),
             ("Data > From Text/CSV > Transform Data > set Phone and AccountNo to Text; OpenedOn: Using Locale > Date, English (United Kingdom)",
              "08031234567, 0001234567 and 2025-04-03 all survive")]),
    T("2.1.8", "Locale and Encoding Traps (UTF-8, Windows-1252)", "European-style files use ; between values and a comma as the decimal "
      "point. Wrong encoding garbles symbols: ₦ becomes â‚¦.",
      data=[dict(rows=[["eu_prices.csv"]] + [[x] for x in EU], plain_header=True)],
      steps=[(NOTEPAD.format(f="eu_prices.csv"), "eu_prices.csv"),
             ("Data > From Text/CSV > Delimiter: Semicolon > Transform > Price and Discount: Using Locale > Decimal Number, German",
              "Price 78000.5 and Discount 0.05: the comma is read as a decimal point"),
             ("In the import window change File Origin to 1252", "Any ₦ or accented letters show wrong; set it back to 65001: Unicode (UTF-8)")]),
])

# ---------------------------------------------------------------------------------------------- 2.2
_dl = DELIV.head(25)
_csat_valid = TELCO.CSAT.notna().mean()
m22 = M("2.2 Power Query Intro", "Module 2.2 Introduction to Power Query", [
    T("2.2.1", "What Is Power Query?", "Power Query (Data > Get & Transform) imports and cleans data with recorded steps that "
      "repeat on Refresh."),
    T("2.2.2", "Why Use Power Query: The Case for Automation", "Clean once, refresh forever. Trimming names, fixing types and removing "
      "blank rows by hand must be redone every month; in Power Query they happen automatically on Refresh."),
    T("2.2.3", "Power Query vs Traditional Excel Cleaning", "Excel formulas: helper columns, copy formulas down each month, the formulas are "
      "the audit trail. Power Query: no helper columns, one Refresh, Applied Steps are the audit trail. Neither changes the source."),
    T("2.2.4", "The ETL Cycle in Power Query", "Extract (Get Data) > Transform (Editor) > Load (Close & Load)."),
    T("2.2.5", "Opening the Power Query Editor", "Load a table into Power Query: 25 deliveries.", data=[blk(_dl, table="tPQ")],
      steps=[("Click in tPQ > Data > From Table/Range", "The Power Query Editor opens showing 25 rows, 10 columns")]),
    T("2.2.6", "Power Query Editor Interface Anatomy", "Ribbon, Queries pane (left), formula bar, data preview, Query Settings (right).",
      steps=[("In the editor: View > tick Formula Bar", "The M formula of the current step appears above the data")]),
    T("2.2.7", "Queries, Applied Steps and Query Settings", "Every click becomes a step you can rename, delete or reorder. Use the tPQ query.",
      steps=[("Right-click Rating > Remove", "A step 'Removed Columns' appears in Applied Steps"),
             ("Click the X next to that step", "Rating comes back"), ("Query Settings > Name: Deliveries_Clean", "The query is renamed")]),
    T("2.2.8", "Data Preview, Column Quality, Distribution and Profile", "View > Column quality shows Valid / Error / Empty. 40 support "
      "tickets; unresolved tickets have no score.", data=[blk(TELCO, table="tProfile")],
      steps=[("Load tProfile into Power Query > View > tick Column quality and Column distribution",
              f"CSAT: {_csat_valid:.0%} valid, {1 - _csat_valid:.0%} empty"),
             ("View > Column profile, click Category", "Counts per category: Data is the most common")]),
    T("2.2.9", "Managing Queries: Groups, Duplicate, Reference", "Duplicate copies every step; Reference starts from the result.",
      steps=[("Queries pane > right-click the query > Reference", "A new query whose Source is the first query"),
             ("Right-click > Move To Group > New Group 'Staging'", "Queries are organised in a folder")]),
    T("2.2.10", "Loading Data into Excel and the Data Model", "Close & Load To chooses Table, PivotTable, Connection only, or Data Model.",
      steps=[("Home > Close & Load > Close & Load To… > Only Create Connection, tick Add to Data Model",
              "The query appears in Queries & Connections; no new sheet")]),
])

# ---------------------------------------------------------------------------------------------- 2.3
_mm = MOMO.head(15).copy()
_wx = RAIN[RAIN.City == "Abuja"][["City", "Month", "RainfallMm", "MaxTempC", "Humidity"]]
_r = RETAIL.copy()
_r["Mon"] = pd.to_datetime(_r.OrderDate).dt.month
_cols = ["OrderID", "OrderDate", "Store", "Category", "Qty", "Sales"]
JANA, FEBA = _r[_r.Mon == 1][_cols].reset_index(drop=True), _r[_r.Mon == 2][_cols].reset_index(drop=True)
_app = pd.concat([JANA, FEBA]).reset_index(drop=True)
_ag = MOMO.copy()
_ag["Day"] = pd.to_datetime(_ag.DateTime).dt.day
FOLDER = {f: _ag[_ag.Agent == a][["TxnID", "Type", "Amount", "Fee"]].head(5).reset_index(drop=True)
          for f, a in [("ojota.csv", "AG-14 Ojota"), ("yaba.csv", "AG-22 Yaba"), ("kubwa.csv", "AG-31 Kubwa")]}
_comb = pd.concat([d.assign(**{"Source.Name": f})[["Source.Name", "TxnID", "Type", "Amount", "Fee"]] for f, d in FOLDER.items()]).reset_index(drop=True)
_fu = FUEL.head(12)
m23 = M("2.3 Connect & Combine", "Module 2.3 Connecting to and Combining Sources", [
    T("2.3.1", "Connecting to Excel Workbooks", "From Workbook lists sheets AND tables; prefer tables (they have clean headers).",
      data=[blk(HOSP, ["PatientID", "AdmitDate", "Ward", "Age", "Diagnosis", "LOS", "Bill"], 20, table="tPatients")],
      steps=[("Save. Data > Get Data > From File > From Workbook > this file", "Navigator shows tPatients with a table icon"),
             ("Tick tPatients > Transform Data", "The Power Query Editor with 20 rows")]),
    T("2.3.2", "Connecting to CSV Files", "From Text/CSV detects the delimiter and types. A mobile-money agent export:",
      data=[csv_lines(_mm, caption="momo_week.csv")],
      steps=[(NOTEPAD.format(f="momo_week.csv"), "momo_week.csv"), ("Data > From Text/CSV > momo_week.csv > Transform Data",
                                                                   "Applied Steps: Source, Promoted Headers, Changed Type (DateTime detected)")]),
    T("2.3.3", "Connecting to Text Files", "Pick the delimiter yourself when it is not a comma. A weather-station file uses tabs:",
      data=[csv_lines(_wx, sep="\t", caption="abuja_weather.txt")],
      steps=[(NOTEPAD.format(f="abuja_weather.txt"), "A tab-delimited file"), ("From Text/CSV > Delimiter: Tab", "5 columns, 12 months")]),
    T("2.3.4", "Importing Multiple Worksheets from One Workbook", "January and February orders sit in two tables. Load both, then append.",
      data=[blk(JANA, table="tJanA", caption="tJanA ({n} orders)"), blk(FEBA, table="tFebA", caption="tFebA ({n} orders)")],
      steps=[("Save. From Workbook > this file > tick 'Select multiple items' > tJanA and tFebA > Transform", "Two queries"),
             ("Home > Append Queries as New > tJanA + tFebA", f"One query with {len(_app)} rows")],
      result=grid(_app), result_fmts=fmts_of(_app)),
    T("2.3.5", "Combining Files from a Folder", "Every file in a folder with the same columns becomes one table. Three agents send a file each.",
      data=[csv_lines(d, caption=f) for f, d in FOLDER.items()],
      steps=[("Save the three files (ojota.csv, yaba.csv, kubwa.csv) in a new folder 'Agents'", "3 files in one folder"),
             ("Data > Get Data > From File > From Folder > Agents > Combine > Combine & Transform", f"{len(_comb)} rows plus a Source.Name column"),
             ("Add a fourth agent's file to the folder, then Data > Refresh All", "The new agent appears with no extra work")],
      result=grid(_comb), result_fmts=fmts_of(_comb)),
    T("2.3.6", "File Paths and Source Settings", "When a file moves, change the path once.",
      steps=[("Data > Get Data > Data Source Settings > select the file > Change Source", "Browse to the new location; every query using it updates")]),
    T("2.3.7", "Refreshing Queries After Source Changes", "Change the source, refresh, and the output follows. Petrol prices:",
      data=[blk(_fu, table="tSrc")],
      steps=[("Load tSrc to a new sheet with From Table/Range > Close & Load", "A green output table"),
             (f"Change {_fu.State[0]} {_fu.Month[0]}'s price here to 1000, then Data > Refresh All", "The output shows 1000")]),
])

# ---------------------------------------------------------------------------------------------- 2.4
_bm = MARKET[MARKET.Market.isin(["Mile 12", "Bodija", "Wuse"])]
BUL = _bm.pivot_table(index=["Market", "Item"], columns="Month", values="Price", sort=False).reset_index()[["Market", "Item", "Jan", "Feb", "Mar", "Apr"]]
BUL = BUL.astype({m: int for m in ["Jan", "Feb", "Mar", "Apr"]})
_long = BUL.melt(id_vars=["Market", "Item"], var_name="Month", value_name="Price")
_long = _long.sort_values(["Market", "Item"], kind="stable").reset_index(drop=True)
STMT = MOMO.head(15)[["TxnID", "DateTime", "Type", "Amount"]].reset_index(drop=True)
LEDG = STMT.copy()
LEDG.loc[6, "Amount"] = LEDG.loc[6, "Amount"] + 9000
LEDG = LEDG.drop(index=11).reset_index(drop=True)
m24 = M("2.4 Web & PDF Sources", "Module 2.4 Web and PDF Sources", [
    T("2.4.1", "Beginner: Inspect the Store Directory Web Page", "From Web reads HTML tables from a page (internet needed).",
      steps=[("Data > From Web > https://en.wikipedia.org/wiki/List_of_Nigerian_states_by_population > OK",
              "The Navigator lists the tables on the page"), ("Click a table > Load", "The table arrives as an Excel table")]),
    T("2.4.2", "Beginner: Import and Extract the PDF Bulletin", "A market price bulletin (₦, monthly) is usually shared as a PDF. Make the PDF "
      "from this block, then read it back with From PDF.", data=[blk(BUL, fmts={m: "naira" for m in ["Jan", "Feb", "Mar", "Apr"]})],
      steps=[("Select the bulletin block > File > Export > Create PDF > Options: Selection > Publish as bulletin.pdf", "A one-table PDF"),
             ("Data > Get Data > From File > From PDF > bulletin.pdf", "Navigator shows Table001 (Page 1)")]),
    T("2.4.3", "Intermediate: Tidy and Normalise the Bulletin", "PDF tables are usually wide (months as columns). Unpivot them into "
      "Market | Item | Month | Price.", data=[blk(BUL, table="tBul")],
      steps=[("tBul > From Table/Range > select Market and Item > Transform > Unpivot Other Columns", "Market, Item, Attribute, Value"),
             ("Rename Attribute to Month, Value to Price", f"{len(_long)} tidy rows")],
      result=grid(_long), result_fmts={"Price": "naira"}),
    T("2.4.4", "Intermediate: Reconcile the PDF to the Ledger", "The bank statement came as a PDF (left). Prove it matches the company "
      "ledger (right): compare counts and totals, then find the differences.",
      data=[blk(STMT, caption="Bank statement (from PDF)"), blk(LEDG, caption="Company ledger")],
      tasks=[("Statement total =SUM({1:Amount:})", "=SUM({1:Amount:})", "naira"), ("Ledger total =SUM({2:Amount:})", "=SUM({2:Amount:})", "naira"),
             ("Transactions missing from the ledger =SUMPRODUCT(--(COUNTIF({2:TxnID:},{1:TxnID:})=0))",
              "=SUMPRODUCT(--(COUNTIF({2:TxnID:},{1:TxnID:})=0))", "int"),
             (f"Ledger amount for {STMT.TxnID[6]} minus the statement", f'=SUMIF({{2:TxnID:}},"{STMT.TxnID[6]}",{{2:Amount:}})-{{1:Amount@7}}', "naira")]),
])

# ---------------------------------------------------------------------------------------------- 2.5
DIRTY = pd.DataFrame([["SM-1001", "  adaeze okafor ", "Lagos", 312000, D(2025, 1, 3), "Electronics"],
                      ["SM-1002", "Babatunde Adeyemi", "lagos", "95000", "14/01/2025", "Groceries"],
                      ["SM-1002", "Babatunde Adeyemi", "lagos", "95000", "14/01/2025", "Groceries"],
                      ["SM-1003", "N/A", "Abj", -48000, D(2025, 1, 15), "Fashion"],
                      ["SM-1004", "Chinedu Eze", "Enugu", 1450000, D(2025, 1, 16), "Elec"],
                      ["SM-1005", "Hauwa Bello", "Kaduna", None, D(2025, 1, 18), "Home"],
                      ["SM-1006", "GARBA MUSA", "Kano", 78000, D(2025, 1, 19), "Groceries"],
                      ["SM-1007", "Ngozi Uche", "Port Harcourt", 64000, "2025.01.21", "Fashion"],
                      ["SM-1008", "Tunde Ojo", "Lagos ", 120000, D(2025, 1, 22), "Home"],
                      ["SM-1009", "Kemi Adeola", "Ibadan", 38000, D(2025, 1, 24), "Electronics"]],
                     columns=["OrderID", "Customer", "City", "Amount", "OrderDate", "Category"])
DIRTY_HL = [(1, "Customer"), (2, "City"), (2, "Amount"), (2, "OrderDate"), (3, "OrderID"), (4, "Customer"), (4, "City"), (4, "Amount"),
            (5, "Amount"), (5, "Category"), (6, "Amount"), (7, "Customer"), (8, "OrderDate"), (9, "City")]
P1 = [["#", "Problem", "Example from 2.5.1", "Topic"], [1, "Duplicate records", "SM-1002 twice", "2.5.4"], [2, "Missing values", "Amount blank", "2.5.11"],
      [3, "Placeholder values", "'N/A' as a name", "2.5.11"], [4, "Blank rows / empty columns", "spacer rows", "2.5.13"],
      [5, "Repeated headers, total rows", "TOTAL row in an export", "2.5.14"], [6, "Extra spaces", "'  adaeze okafor '", "2.5.7"],
      [7, "Inconsistent case", "'lagos', 'GARBA MUSA'", "2.5.8"], [8, "Inconsistent spellings", "'Abj', 'Elec'", "2.5.8"],
      [9, "Hidden characters", "line break in a name", "2.5.7"], [10, "Garbled characters", "'â‚¦' for ₦", "2.5.17"]]
P2 = [["#", "Problem", "Example", "Topic"], [11, "Numbers stored as text", "'95000' left-aligned", "2.5.6"], [12, "Percent as text", "'21%'", "2.5.6"],
      [13, "Dates as text, mixed formats", "14/01/2025, 2025.01.21", "2.5.9"], [14, "Day and month swapped", "03/04 = 3 Apr or 4 Mar?", "2.5.10"],
      [15, "Leading zeros lost / E+", "0803… > 803…", "2.5.17"], [16, "Impossible values", "Amount -48,000", "2.5.12"],
      [17, "Keying errors, outliers", "1,450,000 for a blender", "2.5.12"], [18, "Mixed units", "'500 kg' and '1.2 t'", "2.5.16"],
      [19, "Combined values", "'Okafor, Adaeze'", "2.5.15"], [20, "Codes not in lookup", "'ST5' vs 'ST05'", "2.5.18"]]
_hd = HOSP.head(15)[["PatientID", "AdmitDate", "Ward", "Diagnosis", "Bill"]]
DUPS = pd.concat([_hd.iloc[:6], _hd.iloc[[2]], _hd.iloc[6:11], _hd.iloc[[8]], _hd.iloc[11:], _hd.iloc[[13]]]).reset_index(drop=True)
_dup_rows = [7, 13, 18]
_cat = RETAIL.head(16)[["OrderID", "Product", "Category", "Sales"]].copy()
_cat.loc[[1, 5, 9, 12], "Category"] = "Elec"
_n_elec = int((_cat.Category == "Elec").sum())
NTXT = LOANS.head(12)[["LoanID", "Sector", "LoanAmount", "InterestRate"]].copy().astype(object)
for i in [1, 4, 7, 10]:
    NTXT.loc[i, "LoanAmount"] = str(NTXT.loc[i, "LoanAmount"])
NTXT["InterestRate"] = [f"{v:.0%}" for v in LOANS.head(12).InterestRate]
_num_only = sum(v for v in NTXT.LoanAmount if not isinstance(v, str))
SP = pd.DataFrame([["  Adaeze Okafor ", "0803 555 1201", " Lagos"], ["Babatunde  Adeyemi", "0805 555 1202", "Oyo  "],
                   ["Chinedu\nEze", "0806 555 1203", "Enugu"], ["   Damilola Ogunleye", "0807 555 1204", "Ogun"],
                   ["Emeka Nwosu   ", "0808 555 1205", " Anambra "], ["Funmilayo   Bakare", "0809 555 1206", "Lagos"],
                   ["Garba Musa", "0810 555 1207", "Kano"], ["Hauwa\nBello", "0811 555 1208", "Kaduna"], [" Ifeoma Obi ", "0812 555 1209", "Enugu"],
                   ["Jide Balogun", "0813 555 1210", "Oyo"], ["Kemi  Adeola ", "0814 555 1211", " Lagos"], ["Lawal Sani", "0815 555 1212", "Kwara"]],
                  columns=["Customer", "Phone", "State"])
PAYER = HOSP.head(15)[["PatientID", "Ward", "Bill"]].copy()
PAYER["Payer"] = ["HMO", "hmo", "NHIA", "H.M.O", "Nhia", "Out of pocket", "HMO", "out-of-pocket", "NHIA", "Hmo", "OUT OF POCKET", "HMO",
                  "nhia", "HMO", "Out-of-pocket"]
_hmo_exact = int((PAYER.Payer == "HMO").sum())
_hmo_ci = int(PAYER.Payer.str.upper().eq("HMO").sum())
TD = GOV.head(12)[["AppID", "Office", "Type"]].copy()
TD["Submitted_text"] = [d.strftime("%d/%m/%Y") for d in GOV.head(12).Submitted]
SWAP = HOTEL.head(10)[["BookingID", "RoomType", "Nights"]].copy()
_true = [D(2025, 4, 3), D(2025, 4, 5), D(2025, 5, 7), D(2025, 6, 1), D(2025, 6, 11), D(2025, 7, 2), D(2025, 8, 9), D(2025, 9, 12), D(2025, 10, 6),
         D(2025, 11, 4)]
SWAP["CheckIn_imported"] = [D(d.year, d.day, d.month) for d in _true]
MISS = DELIV.head(15)[["DeliveryID", "Rider", "City", "Status"]].copy()
MISS["Rating"] = [5, None, "N/A", 4, 3, "-", 0, 5, None, 4, "N/A", 2, 5, "-", 3]
IMP = HOSP.head(15)[["PatientID", "Ward", "Age", "LOS", "Bill"]].copy()
IMP.loc[3, "Age"] = 230
IMP.loc[8, "LOS"] = -2
IMP.loc[11, "Bill"] = IMP.loc[11, "Bill"] * 100
_bl = RENT.head(12)[["ListingID", "Area", "Type", "Bedrooms", "AnnualRent"]].astype(object).copy()
_bl.insert(3, "Unused", None)
BLANKS = pd.concat([_bl.iloc[:4], pd.DataFrame([[None] * 6], columns=_bl.columns), _bl.iloc[4:8],
                    pd.DataFrame([[None] * 6], columns=_bl.columns), pd.DataFrame([[None] * 6], columns=_bl.columns), _bl.iloc[8:]]).reset_index(drop=True)
_pg = MOMO.head(12)[["TxnID", "Agent", "Type", "Amount"]].astype(object)
PAGED = []
for k in range(0, 12, 4):
    part = _pg.iloc[k:k + 4]
    if k:
        PAGED.append(["TxnID", "Agent", "Type", "Amount"])
    PAGED += part.values.tolist()
    PAGED.append(["TOTAL", None, None, int(part.Amount.sum())])
PAGED = pd.DataFrame(PAGED, columns=["TxnID", "Agent", "Type", "Amount"])
_true_total = int(_pg.Amount.sum())
NAMES = STAFF.head(10)[["StaffID", "Name", "Location"]].copy()
NAMES["FullName"] = [f"{n.split()[1]}, {n.split()[0]}" for n in NAMES.Name]
NAMES["Office"] = [{"Lagos": "Ikeja - Lagos", "Abuja": "Wuse - FCT", "Port Harcourt": "GRA - Rivers", "Kano": "Nassarawa - Kano"}[c] for c in NAMES.Location]
NAMES = NAMES[["StaffID", "FullName", "Office"]]
UNITS = FARM.head(12)[["FarmID", "State", "Crop"]].copy()
UNITS["Delivered"] = ["850 kg", "1.2 t", "640 kg", "2.5 t", "975 kg", "0.8 t", "1.1 t", "720 kg", "3 t", "455 kg", "1.75 t", "990 kg"]
ZEROS = SAFE[["Customer"]].copy()
ZEROS["Phone_number"] = [int(p) for p in SAFE.Phone]
ZEROS["AccountNo_number"] = [int(a) for a in SAFE.AccountNo]
CODES = RETAIL.head(12)[["OrderID", "Sales"]].copy()
CODES.insert(1, "StoreID", ["ST01", "ST5", "st02", "ST03 ", "ST4", "ST06", "ST7", "ST08", "ST01", "st05", "ST2", "ST03"])
_ok_codes = int(CODES.StoreID.isin(STORES.StoreID).sum())
CLEAN = RETAIL.head(20)[["OrderID", "OrderDate", "Store", "Category", "Qty", "Sales"]]
m25 = M("2.5 Excel Cleaning", "Module 2.5 Cleaning Data with Excel", [
    T("2.5.1", "Understanding Dirty Data", "A real export, ten orders. Every red cell has a problem: spaces, case, duplicates, text numbers, "
      "text dates, placeholders, abbreviations, impossible and missing values. Name each one.", data=[blk(DIRTY, hl=DIRTY_HL, fmts={"OrderDate": "date"})],
      tasks=[("How many Amount cells are real numbers? =COUNT({Amount:})", "=COUNT({Amount:})", "int"),
             ("SUM silently skips the text one =SUM({Amount:})", "=SUM({Amount:})", "naira")]),
    T("2.5.2", "The 20 Common Data Quality Problems (1 to 10)", "Missing, repeated and messy text. Reference list:", data=[dict(rows=P1)]),
    T("2.5.3", "The 20 Common Data Quality Problems (11 to 20)", "Types, values and structure. Reference list:", data=[dict(rows=P2)]),
    T("2.5.4", "Removing Duplicates", "The ward clerk entered three admissions twice (red). Find duplicates with COUNTIF, then remove them.",
      data=[blk(DUPS, hl=[(i, "PatientID") for i in _dup_rows])],
      tasks=[("Times the first red ID appears =COUNTIF({PatientID:},{PatientID@7})", "=COUNTIF({PatientID:},{PatientID@7})", "int"),
             ("Total billed with duplicates left in =SUM({Bill:})", "=SUM({Bill:})", "naira"),
             ("Duplicate rows =ROWS({PatientID:})-ROWS(UNIQUE({PatientID:}))", "=ROWS({PatientID:})-ROWS(UNIQUE({PatientID:}))", "int")],
      steps=[("Select the whole block > Data > Remove Duplicates > OK", f"3 duplicate values removed; 15 unique values remain; total {ng(_hd.Bill.sum())}")]),
    T("2.5.5", "Finding and Replacing Values", f"Some tills typed 'Elec' instead of 'Electronics' ({_n_elec} rows). Ctrl+H changes every copy at once.",
      data=[blk(_cat, hl=[(i + 1, "Category") for i in [1, 5, 9, 12]])],
      tasks=[('Count of "Elec" before replacing =COUNTIF({Category:},"Elec")', '=COUNTIF({Category:},"Elec")', "int"),
             ('Electronics sales BEFORE the fix =SUMIF({Category:},"Electronics",{Sales:})', '=SUMIF({Category:},"Electronics",{Sales:})', "naira")],
      steps=[("Select {Category:} > Ctrl+H > Find Elec, Replace Electronics, tick 'Match entire cell contents' > Replace All",
              f"{_n_elec} replacements; the Electronics SUMIF jumps up")]),
    T("2.5.6", "Fixing Numbers Stored as Text", "Four loan amounts arrived as text (left-aligned) and every rate is text like '21%'. "
      "SUM ignores text.", data=[blk(NTXT, fmts={"LoanAmount": "int", "InterestRate": "text"})],
      tasks=[("SUM skips the text amounts =SUM({LoanAmount:})", "=SUM({LoanAmount:})", "naira"),
             ("Convert one: =VALUE({LoanAmount@2})", "=VALUE({LoanAmount@2})", "naira"),
             ("Percent text to a number: =VALUE({InterestRate@1})", "=VALUE({InterestRate@1})", "pct0"),
             ("True total =SUMPRODUCT(--{LoanAmount:})", "=SUMPRODUCT(--{LoanAmount:})", "naira")],
      steps=[("Select {LoanAmount:} > click the green warning triangle > Convert to Number", "They move right and SUM now gives the true total")]),
    T("2.5.7", "Cleaning Text with TRIM and CLEAN", "Names were pasted from WhatsApp: extra spaces and line breaks. TRIM removes extra spaces; "
      "CLEAN removes non-printing characters.", data=[blk(SP)],
      tasks=[("=TRIM({Customer@1})", "=TRIM({Customer@1})", "gen"), ("Length before =LEN({Customer@1})", "=LEN({Customer@1})", "int"),
             ("Length after =LEN(TRIM({Customer@1}))", "=LEN(TRIM({Customer@1}))", "int"),
             ("Line break to a space =TRIM(SUBSTITUTE({Customer@3},CHAR(10),\" \"))", '=TRIM(SUBSTITUTE({Customer@3},CHAR(10)," "))', "gen")]),
    T("2.5.8", "Standardising Categorical Values", "The Payer column has 10 spellings of 3 values. Fix case first, then spelling.",
      data=[blk(PAYER)],
      tasks=[dict(label='Rows that say exactly "HMO" (case-sensitive) =SUMPRODUCT(--EXACT({Payer:},"HMO"))', formula='=SUMPRODUCT(--EXACT({Payer:},"HMO"))',
                  fmt="int", ans=_hmo_exact),
             ('COUNTIF ignores case =COUNTIF({Payer:},"hmo")', '=COUNTIF({Payer:},"hmo")', "int"),
             ('Standard form =UPPER(SUBSTITUTE({Payer@4},".",""))', '=UPPER(SUBSTITUTE({Payer@4},".",""))', "gen"),
             ('Standard form =PROPER(SUBSTITUTE({Payer@8},"-"," "))', '=PROPER(SUBSTITUTE({Payer@8},"-"," "))', "gen")]),
    T("2.5.9", "Fixing Incorrect Dates", "Submission dates arrived as text (dd/mm/yyyy): they cannot be sorted or grouped by month. "
      "Rebuild them with DATE.", data=[blk(TD, fmts={"Submitted_text": "text"})],
      tasks=[("=DATE(RIGHT({Submitted_text@1},4),MID({Submitted_text@1},4,2),LEFT({Submitted_text@1},2))",
              "=DATE(RIGHT({Submitted_text@1},4),MID({Submitted_text@1},4,2),LEFT({Submitted_text@1},2))", "date"),
             ("Same for the last row", "=DATE(RIGHT({Submitted_text@12},4),MID({Submitted_text@12},4,2),LEFT({Submitted_text@12},2))", "date")]),
    T("2.5.10", "Day and Month Swapped", "A US-style import read 03/04/2025 (3 April) as 4 March. All ten check-ins are swapped. "
      "Swap day and month back.", data=[blk(SWAP, fmts={"CheckIn_imported": "date"})],
      tasks=[("Correct first date =DATE(YEAR({CheckIn_imported@1}),DAY({CheckIn_imported@1}),MONTH({CheckIn_imported@1}))",
              "=DATE(YEAR({CheckIn_imported@1}),DAY({CheckIn_imported@1}),MONTH({CheckIn_imported@1}))", "date"),
             ("Correct last date", "=DATE(YEAR({CheckIn_imported@10}),DAY({CheckIn_imported@10}),MONTH({CheckIn_imported@10}))", "date")]),
    T("2.5.11", "Handling Missing Values and Placeholders", "Riders' ratings: blank, 'N/A', '-' and 0 all appear. They mean different things. "
      "Count them before deciding.", data=[blk(MISS, fmts={"Rating": "gen"})],
      tasks=[("Blanks =COUNTBLANK({Rating:})", "=COUNTBLANK({Rating:})", "int"), ('"N/A" =COUNTIF({Rating:},"N/A")', '=COUNTIF({Rating:},"N/A")', "int"),
             ('"-" =COUNTIF({Rating:},"-")', '=COUNTIF({Rating:},"-")', "int"), ("Zeros =COUNTIF({Rating:},0)", "=COUNTIF({Rating:},0)", "int"),
             ("Real ratings 1-5 =COUNTIFS({Rating:},\">=1\",{Rating:},\"<=5\")", '=COUNTIFS({Rating:},">=1",{Rating:},"<=5")', "int")]),
    T("2.5.12", "Impossible Values and Keying Errors", "Flag values that cannot be true: an age of 230, a negative stay, a bill with two extra "
      "zeros.", data=[blk(IMP, hl=[(4, "Age"), (9, "LOS"), (12, "Bill")])],
      tasks=[('Ages over 120 =COUNTIF({Age:},">120")', '=COUNTIF({Age:},">120")', "int"), ('Negative stays =COUNTIF({LOS:},"<0")', '=COUNTIF({LOS:},"<0")', "int"),
             ('Flag row 12 =IF({Bill@12}>10*MEDIAN({Bill:}),"Check","OK")', '=IF({Bill@12}>10*MEDIAN({Bill:}),"Check","OK")', "gen")]),
    T("2.5.13", "Removing Blank Rows and Empty Columns", "Three spacer rows and an empty column split this list.", data=[blk(BLANKS)],
      steps=[("Select the block > F5 > Special > Blanks", "Every empty cell is selected (spacer rows and the Unused column)"),
             ("Click a spacer row number, Ctrl+click the other two > Home > Delete > Delete Sheet Rows", "12 listings, no gaps"),
             ("Right-click the Unused column header > Delete", "No empty column")],
      tasks=[("Empty rows =SUMPRODUCT(--({ListingID:}=\"\"))", '=SUMPRODUCT(--({ListingID:}=""))', "int")]),
    T("2.5.14", "Repeated Headers and Total Rows Inside the Data", "A paged export repeats the header on each page and adds a TOTAL row "
      "per page. Summing it double-counts.", data=[blk(PAGED, hl=[(i + 1, "TxnID") for i, v in enumerate(PAGED.TxnID) if v in ("TOTAL", "TxnID")])],
      tasks=[("Wrong total (includes TOTAL rows) =SUM({Amount:})", "=SUM({Amount:})", "naira"),
             ('Right total =SUMIFS({Amount:},{TxnID:},"<>TOTAL")', '=SUMIFS({Amount:},{TxnID:},"<>TOTAL")', "naira")],
      steps=[("Filter TxnID: untick TOTAL and TxnID > OK, then clear the filter", f"Only the 12 transactions remain: {ng(_true_total)}")]),
    T("2.5.15", "Using Text to Columns", "FullName is 'Surname, First name' and Office is 'Area - State'. Split them.", data=[blk(NAMES)],
      steps=[("Select {FullName:} > Data > Text to Columns > Delimited > Comma > Destination: an empty column > Finish", "Surname | First name (TRIM the leading space)"),
             ("Select {Office:} > Text to Columns > Delimited > Other: - ", "Area | State")],
      tasks=[('Surname =LEFT({FullName@1},FIND(",",{FullName@1})-1)', '=LEFT({FullName@1},FIND(",",{FullName@1})-1)', "gen"),
             ('State =TRIM(MID({Office@1},FIND("-",{Office@1})+1,50))', '=TRIM(MID({Office@1},FIND("-",{Office@1})+1,50))', "gen")]),
    T("2.5.16", "Mixed Units", "Harvest deliveries were typed in kilograms AND tonnes. Convert everything to kg before adding.",
      data=[blk(UNITS)],
      tasks=[('First row in kg =IF(RIGHT({Delivered@1},2)="kg",VALUE(LEFT({Delivered@1},LEN({Delivered@1})-3)),VALUE(LEFT({Delivered@1},LEN({Delivered@1})-2))*1000)',
              '=IF(RIGHT({Delivered@1},2)="kg",VALUE(LEFT({Delivered@1},LEN({Delivered@1})-3)),VALUE(LEFT({Delivered@1},LEN({Delivered@1})-2))*1000)', "int"),
             ("Second row (same formula, copied)",
              '=IF(RIGHT({Delivered@2},2)="kg",VALUE(LEFT({Delivered@2},LEN({Delivered@2})-3)),VALUE(LEFT({Delivered@2},LEN({Delivered@2})-2))*1000)', "int")]),
    T("2.5.17", "Protecting Values at Import: Leading Zeros, Long IDs and Encoding", "These phone and account numbers were stored as "
      "numbers, so the leading zeros vanished. Store them as TEXT.", data=[blk(ZEROS, fmts={"Phone_number": "gen", "AccountNo_number": "gen"})],
      tasks=[('Phone back to 11 digits =TEXT({Phone_number@1},"00000000000")', '=TEXT({Phone_number@1},"00000000000")', "gen"),
             ('Account back to 10 digits =TEXT({AccountNo_number@8},"0000000000")', '=TEXT({AccountNo_number@8},"0000000000")', "gen")],
      steps=[("Format a column as Text (Ctrl+1 > Text) BEFORE typing 08031234567", "The leading zero stays")]),
    T("2.5.18", "Codes That Do Not Match the Lookup Table", "Sales lines carry a StoreID; the store list is the lookup. 'ST5', 'ST4' and "
      "'ST03 ' (trailing space) do not match 'ST05', 'ST04', 'ST03'. Case does not matter: 'st02' matches.",
      data=[blk(CODES, caption="Sales lines"), blk(STORES, ["StoreID", "Store", "City"], caption="Store lookup")],
      tasks=[("Lines that match the lookup as typed =SUMPRODUCT(--(COUNTIF({2:StoreID:},{1:StoreID:})>0))",
              "=SUMPRODUCT(--(COUNTIF({2:StoreID:},{1:StoreID:})>0))", "int"),
             ('Fixed code for row 2 ="ST"&TEXT(MID(TRIM({1:StoreID@2}),3,5),"00")', '="ST"&TEXT(MID(TRIM({1:StoreID@2}),3,5),"00")', "gen"),
             ('Store for the fixed code =XLOOKUP("ST"&TEXT(MID(TRIM({1:StoreID@2}),3,5),"00"),{2:StoreID:},{2:Store:},"not found")',
              '=XLOOKUP("ST"&TEXT(MID(TRIM({1:StoreID@2}),3,5),"00"),{2:StoreID:},{2:Store:},"not found")', "gen")]),
    T("2.5.19", "Verifying a Clean Dataset", "After cleaning, prove it: row count, total, no blanks, no duplicate IDs.", data=[blk(CLEAN)],
      tasks=[("Rows =ROWS({OrderID:})", "=ROWS({OrderID:})", "int"), ("Total =SUM({Sales:})", "=SUM({Sales:})", "naira"),
             ("Blank cells =COUNTBLANK({OrderID}{1}:{Sales}{n})", "=COUNTBLANK({OrderID}{1}:{Sales}{n})", "int"),
             ("Duplicate IDs =ROWS({OrderID:})-ROWS(UNIQUE({OrderID:}))", "=ROWS({OrderID:})-ROWS(UNIQUE({OrderID:}))", "int")]),
])

# ---------------------------------------------------------------------------------------------- 2.6


def pq(code, title, note, df, name, steps, out, fm=None, rfm=None, hl=None):
    return T(code, title, note, data=[blk(df, table=name, fmts=fm or {}, hl=hl)],
             steps=[(f"Click in {name} > Data > From Table/Range", "The Power Query Editor opens")] + steps,
             result=grid(out), result_fmts=rfm or fmts_of(out))


_rm = STAFF.head(12)[["StaffID", "Name", "Dept", "Location", "MonthlySalary"]].copy()
_rm["Notes"] = ["", "check", "", "", "new", "", "", "", "", "", "", ""]
_rm["SyncCode"] = [f"X{7000 + i}" for i in range(12)]
_rm = pd.concat([_rm, pd.DataFrame([["TEST-1", "Test User", "IT", "Lagos", 0, "delete", "X0"], ["TEST-2", "Test User 2", "IT", "Lagos", 0, "delete", "X0"]],
                                   columns=_rm.columns)]).reset_index(drop=True)
_rm_out = _rm.iloc[:-2][["StaffID", "Name", "Dept", "Location", "MonthlySalary"]]
_hb = HOTEL.head(14)[["BookingID", "CheckIn", "RoomType", "Nights", "Revenue"]].astype(object)
_hb_blank = pd.concat([_hb.iloc[:5], pd.DataFrame([[None] * 5], columns=_hb.columns), _hb.iloc[5:9], pd.DataFrame([[None] * 5], columns=_hb.columns),
                       pd.DataFrame([[None] * 5], columns=_hb.columns), _hb.iloc[9:]]).reset_index(drop=True)
_md = pd.concat([MOMO.head(15), MOMO.iloc[[3, 8, 12]]])[["TxnID", "DateTime", "Agent", "Type", "Amount"]].reset_index(drop=True)
_fl = DELIV.head(25)[["DeliveryID", "Date", "Rider", "City", "Status"]]
_late = _fl[_fl.Status == "Late"]
_rep = TELCO.head(15)[["TicketID", "Channel", "Category", "Priority"]].copy()
_rep.loc[[1, 4, 6, 10, 13], "Channel"] = "WA"
_rep_out = _rep.replace({"Channel": {"WA": "WhatsApp"}})
_loc = GOV.head(10)[["AppID", "Office", "Type"]].copy()
_loc["Submitted"] = [d.strftime("%d/%m/%Y") for d in GOV.head(10).Submitted]
_loc["Fee"] = [f"{f:,}" for f in [12000, 8500, 150000, 5000, 12000, 25000, 8500, 150000, 5000, 25000]]
_loc_out = _loc.copy()
_loc_out["Submitted"] = list(GOV.head(10).Submitted)
_loc_out["Fee"] = [12000, 8500, 150000, 5000, 12000, 25000, 8500, 150000, 5000, 25000]
_sp = pd.DataFrame({"StoreID": STORES.StoreID, "Location": [f"{s}, {c}" for s, c in zip(STORES.Store, STORES.City)], "FloorSqm": STORES.FloorSqm})
_sp_out = pd.DataFrame({"StoreID": STORES.StoreID, "Location.1": STORES.Store, "Location.2": STORES.City, "FloorSqm": STORES.FloorSqm})
_mc = UNIV.head(12)[["MatricNo", "Name", "Dept"]].copy()
_mc.insert(1, "FirstName", [n.split()[0] for n in _mc.Name])
_mc.insert(2, "Surname", [n.split()[1] for n in _mc.Name])
_mc = _mc.drop(columns="Name")
_mc_out = pd.DataFrame({"MatricNo": _mc.MatricNo, "Full_Name": _mc.FirstName + " " + _mc.Surname, "Dept": _mc.Dept})
from w1 import MESSY  # noqa: E402  (same registration export as 1.3.5)

_tr_out = MESSY.assign(Name=MESSY.Name.str.split().str.join(" ").str.title(), State=MESSY.State.str.strip().str.title(),
                       Dept=MESSY.Dept.str.strip().str.title())
_ex = RETAIL.head(12)[["OrderID", "Store", "Sales"]].copy()
_city = {"Lagos": "LAG", "Ibadan": "IBD", "Abuja": "ABJ", "Port Harcourt": "PHC", "Enugu": "ENU", "Kano": "KAN"}
_ex["OrderCode"] = [f"{_city[c]}-2025-{1001 + i}" for i, c in enumerate(RETAIL.head(12).City)]
_ex = _ex[["OrderCode", "OrderID", "Store", "Sales"]]
_ex_out = _ex.assign(**{"Text Before Delimiter": _ex.OrderCode.str.split("-").str[0]})
_cd = UNIV.head(15)[["MatricNo", "Name", "Total"]]
_cd_out = _cd.assign(Result=["Distinction" if t >= 70 else "Pass" if t >= 50 else "Fail" for t in _cd.Total])
_cu = RETAIL.head(12)[["OrderID", "Product", "Qty", "UnitPrice", "Discount"]]
_cu_out = _cu.assign(Sales=(_cu.Qty * _cu.UnitPrice * (1 - _cu.Discount)).round(0).astype(int))
_ix = TELCO.head(12)[["TicketID", "Opened", "Category"]]
_ix_out = _ix.assign(Index=range(1, 13))
_gb = RETAIL.head(40)[["OrderID", "Store", "Category", "Qty", "Sales"]]
_gb_out = _gb.groupby("Category").agg(Total_Sales=("Sales", "sum"), Orders=("OrderID", "count")).reset_index()
_wide = RAIN.pivot(index="City", columns="Month", values="RainfallMm")[["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]].reset_index()
_unp = _wide.melt(id_vars="City", var_name="Month", value_name="RainfallMm")
_unp["_o"] = _unp.Month.map({m: i for i, m in enumerate(_wide.columns[1:])})
_unp = _unp.sort_values(["City", "_o"]).drop(columns="_o").reset_index(drop=True)
_fd = HOSP.head(15)[["Ward", "PatientID", "Diagnosis", "LOS"]].sort_values(["Ward", "PatientID"]).reset_index(drop=True)
_fd_in = _fd.copy().astype(object)
_fd_in.loc[_fd_in.Ward.duplicated(), "Ward"] = None
_tp = FARM.head(20)[["FarmID", "State", "Crop", "Hectares", "YieldTonnes"]]
_tp_out = _tp.sort_values("YieldTonnes", ascending=False).head(5)
_rn = POWER.head(10)[["MeterNo", "Disco", "Band", "kWh", "Bill"]]
_rn_in = _rn[["kWh", "Bill", "MeterNo", "Disco", "Band"]].rename(columns={"kWh": "kwh_used", "Bill": "amt_due", "MeterNo": "meter_no", "Disco": "disco", "Band": "tariff_band"})
from w1 import CONTACTS  # noqa: E402

_st_in = pd.DataFrame({"Customer": ["  adaeze OKAFOR", "BABATUNDE adeyemi ", " chinedu eze", "DAMILOLA  ogunleye", "emeka nwosu ", "FUNMILAYO bakare",
                                    " garba MUSA", "hauwa BELLO  "], "City": ["lagos", "IBADAN", "enugu ", "abeokuta", " onitsha", "LAGOS", "kano", "kaduna"]})
_st_out = pd.DataFrame({"Customer": [" ".join(x.split()).title() for x in _st_in.Customer], "City": [x.strip().title() for x in _st_in.City]})
_rf_out = pd.concat([_st_out, pd.DataFrame([["Ifeoma Obi", "Enugu"]], columns=["Customer", "City"])]).reset_index(drop=True)
m26 = M("2.6 PQ Transforms", "Module 2.6 Power Query Transformations", [
    pq("2.6.1", "Removing Rows and Columns", "The HR export has two system columns nobody needs and two test records at the bottom.", _rm, "tRemove",
       [("Select Notes and SyncCode (Ctrl+click) > right-click > Remove Columns", "5 columns left"),
        ("Home > Remove Rows > Remove Bottom Rows > 2", "The TEST rows are gone: 12 staff")], _rm_out),
    pq("2.6.2", "Removing Blank Rows", "Three blank rows came through from the booking system. They vanish in one click.", _hb_blank, "tBlank",
       [("Home > Remove Rows > Remove Blank Rows", "14 bookings left")], _hb),
    pq("2.6.3", "Removing Duplicate Records", "The agent's upload repeated three transactions. Select the key column, then Remove Duplicates.",
       _md, "tDupPQ", [("Select TxnID > Home > Remove Rows > Remove Duplicates", "15 unique transactions")], _md.drop_duplicates()),
    pq("2.6.4", "Filtering Rows", "Filter like in Excel, but the filter is a repeatable step. Keep only late deliveries.", _fl, "tFlt",
       [("Status drop-down > untick all > tick Late > OK", f"{len(_late)} rows")], _late),
    pq("2.6.5", "Replacing Values", "Agents typed WA for WhatsApp. Replace one spelling with another inside a column.", _rep, "tRep",
       [("Select Channel > Transform > Replace Values: WA > WhatsApp", "All five WA rows become WhatsApp")], _rep_out),
    pq("2.6.6", "Changing Data Types with Locale", "Submitted is UK-style text (dd/mm/yyyy) and Fee is text with commas. Convert both.",
       _loc, "tLoc", [("Submitted header icon > Using Locale > Date, English (United Kingdom)", f"{GOV.Submitted[0]:%Y-%m-%d} …"),
                      ("Fee icon > Whole Number", "12000, 8500 … (the commas are understood)")], _loc_out, fm={"Submitted": "text", "Fee": "text"},
       rfm={"Submitted": "date", "Fee": "naira"}),
    pq("2.6.7", "Splitting Columns by Delimiter", "Split 'Store, City' at the comma.", _sp, "tSplit",
       [("Select Location > Split Column > By Delimiter > Comma", "Location.1 and Location.2"),
        ("Select Location.2 > Format > Trim", "No leading space")], _sp_out),
    pq("2.6.8", "Merging Columns", "First name and surname are separate; the ID card needs one Full_Name.", _mc, "tMergeCol",
       [("Select FirstName then Ctrl+click Surname > Transform > Merge Columns > Separator: Space, name Full_Name", "Full names in one column")], _mc_out),
    pq("2.6.9", "Trimming and Cleaning Text", "The registration export from 1.3.5: Format > Trim, Format > Clean, then Capitalize Each Word.",
       MESSY, "tTrimPQ", [("Select Name, State and Dept > Transform > Format > Trim", "No outside spaces"),
                          ("Format > Capitalize Each Word", "Adaeze Okafor, Lagos, Computer Science …"),
                          ("Name still has double inner spaces: Replace Values '  ' with ' ' (twice)", "Single spaces")], _tr_out),
    pq("2.6.10", "Extracting Text from Columns", "OrderCode = city code - year - number. Take the text before the first dash.", _ex, "tExt",
       [("Select OrderCode > Add Column > Extract > Text Before Delimiter: -", "LAG, IBD, ABJ …")], _ex_out),
    pq("2.6.11", "Adding Conditional Columns", "IF rules without formulas: Distinction (70+), Pass (50+), else Fail.", _cd, "tCond",
       [("Add Column > Conditional Column: if Total >= 70 then Distinction, else if Total >= 50 then Pass, else Fail; name Result",
         "A Result column")], _cd_out),
    pq("2.6.12", "Adding Custom Columns", "Write a small M formula: [Qty] * [UnitPrice] * (1 - [Discount]).", _cu, "tCust",
       [("Add Column > Custom Column: name Sales, formula = [Qty] * [UnitPrice] * (1 - [Discount])",
         f"{ng(_cu_out.Sales.iloc[0])}, {ng(_cu_out.Sales.iloc[1])} …")], _cu_out, rfm={"UnitPrice": "naira", "Discount": "pct0", "Sales": "naira"}),
    pq("2.6.13", "Creating Index Columns", "A running number 1, 2, 3 … for each ticket.", _ix, "tIdx",
       [("Add Column > Index Column > From 1", "1 to 12")], _ix_out),
    pq("2.6.14", "Grouping Data with Group By", "40 raw orders in, one row per category out: data becomes information.", _gb, "tGrp",
       [("Transform > Group By > Advanced: by Category; Total_Sales = Sum of Sales; Orders = Count Rows", f"{len(_gb_out)} rows, one per category")],
       _gb_out, rfm={"Total_Sales": "naira"}),
    pq("2.6.15", "Pivoting and Unpivoting Columns", "Rainfall is wide (one column per month). Unpivot into tidy rows.", _wide, "tUnp",
       [("Select City > Transform > Unpivot Other Columns", f"City | Attribute | Value: {len(_unp)} rows"),
        ("Rename Attribute to Month, Value to RainfallMm", "Tidy rainfall table")], _unp),
    pq("2.6.16", "Handling Missing and Null Values", "The ward was typed only on the first row of each group (report style). Fill it down.",
       _fd_in, "tFill", [("Select Ward > Transform > Fill > Down", "Every patient has a ward")], _fd),
    pq("2.6.17", "Sorting and Filtering in Power Query", "Sort by yield, keep the top 5 farms.", _tp, "tSortPQ",
       [("YieldTonnes drop-down > Sort Descending", f"{_tp_out.FarmID.iloc[0]} first"), ("Home > Keep Rows > Keep Top Rows > 5", "5 farms")], _tp_out),
    pq("2.6.18", "Reordering and Renaming Columns", "The meter export has system names in a strange order. Drag headers to move them; "
       "double-click to rename.", _rn_in, "tRen",
       [("Drag meter_no, disco and tariff_band to the left", "ID columns first"),
        ("Double-click each header: MeterNo, Disco, Band, kWh, Bill", "Clear names")], _rn),
    pq("2.6.19", "Applied Steps and Transformation History", "Click any step to see the data at that point; steps can be renamed.", _st_in, "tSteps",
       [("Trim, Clean, then Capitalize Each Word on both columns; replace double spaces", "4 new steps"),
        ("Click the Source step", "The data as it was, untouched"),
        ("Right-click the last step > Rename: Proper case names", "A readable step name")], _st_out),
    pq("2.6.20", "Refreshing Queries After Source Changes", "New rows in the source flow through every step on Refresh.", _st_in, "tRefresh",
       [("Do the 2.6.19 steps on tRefresh > Close & Load", "A clean output table"),
        ("Type ' ifeoma OBI' and 'enugu ' under tRefresh > Data > Refresh All", "Ifeoma Obi | Enugu appears, already clean")], _rf_out),
])

# ---------------------------------------------------------------------------------------------- 2.7
_cost = pd.DataFrame({"Month": range(1, 13), "Manual_min": [20 * m for m in range(1, 13)], "PowerQuery_min": [45 + 1 * m for m in range(1, 13)]})
_even = int(_cost[_cost.Manual_min >= _cost.PowerQuery_min].Month.iloc[0])
m27 = M("2.7 Excel vs PQ", "Module 2.7 Excel Cleaning vs Power Query", [
    T("2.7.1", "Manual Cleaning in Excel: What It Is Good For", "Quick one-off fixes on a small sheet: formulas you can see. The registration "
      "export again:", data=[blk(MESSY)],
      tasks=[("=PROPER(TRIM({State@1}))", "=PROPER(TRIM({State@1}))", "gen"), ("=PROPER(TRIM({Dept@2}))", "=PROPER(TRIM({Dept@2}))", "gen")]),
    T("2.7.2", "Automated Cleaning in Power Query: Strengths", "Repeats every month, handles many files, no helper columns.",
      data=[blk(_st_in, table="tAuto")],
      steps=[("tAuto > From Table/Range > Format > Trim > Capitalize Each Word > Close & Load", "Clean names and cities, refreshable next month")]),
    T("2.7.3", "Reproducibility and the Cost of Manual Cleaning", f"Manual: 20 minutes every month. Power Query: 45 minutes to build, then "
      f"1 minute a month to refresh. Power Query is cheaper from month {_even}.", data=[blk(_cost)],
      chart=dict(type="line", cats="{Month:}", vals=["{Manual_min:}", "{PowerQuery_min:}"], names=["Manual (cumulative min)", "Power Query (cumulative min)"],
                 title="Total time spent cleaning")),
    T("2.7.4", "Auditability: Proving How a Number Was Produced", "Applied Steps and formulas show HOW; typed fixes leave no trace."),
    T("2.7.5", "Choosing the Right Tool for Each Task", "Rule of thumb: one-off and small → Excel formulas; repeats monthly → Power Query; "
      "many files → Power Query (From Folder); a quick check → Excel (COUNTIF, filters)."),
    T("2.7.6", "Practical Comparison Using the Same Dataset", "Clean the same column both ways and compare.", data=[blk(_st_in, table="tSame")],
      tasks=[("Excel way, first name: =PROPER(TRIM({Customer@1}))", "=PROPER(TRIM({Customer@1}))", "gen")],
      steps=[("PQ way: tSame > From Table/Range > Trim > Capitalize Each Word > Close & Load", "Adaeze Okafor …: same as Excel, except the inner double space Text.Trim keeps (see the interactive)")]),
])

MODULES = [m21, m22, m23, m24, m25, m26, m27]
