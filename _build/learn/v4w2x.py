"""Edition 4 · Week 2 · more practice for every mini-section (Kit.extras hook).

Each mini-section gets one more PRACTICAL (numbered steps the tutor does live in Excel, Power Query, a PivotTable or a
PivotChart), two worked rows that check the practical's answer with live formulas on the Data_ sheets, and five or more
YOUR TURN questions that repeat the same steps with one thing changed.

Progression is respected: a block only uses functions already taught at that point of Week 2 (Week 1: SUM, AVERAGE, COUNT,
COUNTA, MAX, MIN, COUNTIF; SUMIF from 2.5.14; COUNTIFS / SUMIFS from 2.6.4; MAXIFS / MINIFS from 2.6.17; AVERAGEIFS from
2.8.5; each 2.8 function from its own block). Formulas used anywhere else in the week are skipped automatically.
"""
from __future__ import annotations

import math
import re
from decimal import ROUND_HALF_UP, Decimal

import pandas as pd

from v4w2k import A, DL, DR, S25, SM, ST, N, xl_count, xl_counta, blank, is_num
from v4xkit import XK

T = pd.Timestamp
TB = {"tStores": ST, "tSales25": S25, "tDirty25": DR, "tDeliv25": DL, "tAdm23": A, "tSM": SM}
STORES = list(ST.Store_Name)
SIDS = list(ST.Store_ID)
Z4 = ["South-West", "South-South", "North-Central", "South-East"]
CATS = ["Furniture", "Office Supplies", "Technology"]
SUBS = ["Binders", "Paper", "Furnishings", "Phones", "Storage", "Art", "Accessories", "Chairs", "Appliances", "Labels", "Tables",
        "Bookcases", "Envelopes", "Fasteners", "Supplies", "Machines", "Copiers"]
SEGS = ["Consumer", "Corporate", "Home Office"]
MODES = ["Standard Class", "Second Class", "First Class", "Same Day"]
DEPTS = ["Internal Medicine", "Obstetrics & Gynaecology", "Surgery", "Paediatrics", "Cardiology"]
HMOS = ["Avon HMO", "Clearline HMO", "Total Health Trust", "Hallmark HMO"]
WARDS = ["Iroko Ward", "Obeche Ward", "Baobab Ward", "Mahogany Ward"]
ROUTES = ["Emergency", "Urgent", "Elective"]
CONS = list(A.Consultant_Name.value_counts().index)
CITIES = list(SM.City.value_counts().index)
STATES = list(SM.State.value_counts().index)
YRS = [2025, 2024, 2023, 2022]
M25 = [T(2025, mo, 1) for mo in (4, 7, 10, 2, 6, 9, 11, 3, 5, 8, 12)]
M23 = [T(2023, mo, 1) for mo in (4, 7, 10, 2, 6, 9, 11, 3, 5, 8, 12)]
YSTART = [T(y, 1, 1) for y in (2023, 2024, 2025)] + [T(y, 7, 1) for y in (2022, 2023, 2024, 2025)]
NAMES25 = list(S25.Customer_Name.value_counts().index[:14])
NAMESM = list(SM.Customer_Name.value_counts().index[:14])
CUST25 = list(S25.Customer_ID.value_counts().index[:14])
ORD25 = list(S25.Order_ID.value_counts().index[:14])

FILL = {
    "tSales25": [("Category", c) for c in CATS] + [("Zone", z) for z in Z4] + [("Segment", "Consumer")],
    "tSM": [("Year", "=", y) for y in YRS] + [("Category", c) for c in CATS] + [("Zone", z) for z in Z4],
    "tAdm23": [("Gender", "Female"), ("Gender", "Male"), ("Readmitted_30d", "Yes")] + [("Admission_Route", r) for r in ROUTES],
    "tDirty25": [("Category", c) for c in CATS],
}
X = XK(TB, FILL)
W2N = 8        # candidates per drill: 2 worked rows + up to 6 questions


# ---------------------------------------------------------------- practical steps by kind of block
def imp(src, *s):
    return [f"Open {src} the way the slide shows (Data › Get Data › From File, or File › Open).", *s,
            "Load it to a table, then check the number with the worked-example formula on the matching Data_ sheet."]


def pq(*s):
    return ["Data › Get Data › From File › pick the source › Transform Data (the Power Query Editor opens)."] + list(s) + \
           ["Close & Load, then check the number with the worked-example formula."]


def cl(*s):
    return ["Go to the Data_ sheet named in the worked example and click inside the table."] + list(s) + \
           ["Type the worked-example formula in an empty cell beside the table to check the count."]


def fn(func, what):
    return ["Click an empty cell beside the data.", f"Type ={func}( and follow the tooltip: {what}.",
            "Press Enter and read the result; click the cell to see the formula in the Formula Bar.",
            "For each YOUR TURN question change only the value shown in the question."]


def pv(rows, val, filt=None, src="tSM"):
    s = [f"Click inside {src} › Insert › PivotTable › New Worksheet › OK.", f"Drag {rows} to Rows and {val} to Values."]
    if filt:
        s.append(f"Drag {filt} to Filters (or Insert › Slicer) and pick the item.")
    return s + ["Read the cell, then check it with the worked-example formula."]


def pc(kind, rows, val, filt=None):
    s = [f"Build the PivotTable: {rows} on Rows (or Axis), {val} in Values.",
         f"PivotTable Analyze › PivotChart › {kind} › OK."]
    if filt:
        s.append(f"Use the field button / slicer {filt} on the chart.")
    return s + ["Hover over the bar or point to read its value; check it with the worked-example formula."]


# ---------------------------------------------------------------- generic drill specs
# tag: (title, steps, table, func, var, values, text, fixed, col, fmt)
SPECS = {
    # 2.1 external formats: Week 1 COUNTIF only
    "2.1.1": ("count lines exported by one store", imp("SuperMart_Sales_2025_DIRTY.csv", "Filter Store_Name to one store; read the count."),
              "tSales25", "COUNTIF", "Store_Name", STORES, "clean FY2025 lines for store {v}"),
    "2.1.2": ("one consultant's rows in the pipe file", imp("Mercyland_Episodes_2023_Pipe_Delimited.txt", "Delimiter: Other › |.",
                                                           "Filter Consultant_Name; read the count."),
              "tAdm23", "COUNTIF", "Consultant_Name", CONS, "2023 admissions under {v}"),
    "2.1.3": ("rows per city in the workbook export", imp("SuperMart_Stores_Sales_2022_2025.csv", "Filter City; read the count."),
              "tSM", "COUNTIF", "City", CITIES, "2022-2025 lines from city {v}"),
    "2.1.4": ("the city, state field of a raw CSV", imp("SuperMart_Sales_2025_DIRTY.csv", "Store_Location holds 'City, State' inside quotes "
                                                       "(a text qualifier).", "Filter one location; read the count."),
              "tDirty25", "COUNTIF", "Store_Location", None, "raw rows whose Store_Location reads {v}"),
    "2.1.5": ("stays of exactly n days in the TXT file", imp("Mercyland_Episodes_2023_Pipe_Delimited.txt", "Filter LOS_Days to one number."),
              "tAdm23", "COUNTIF", "LOS_Days", [3, 1, 2, 4, 5, 6, 7, 8, 10, 14], "admissions that stayed exactly {v} days"),
    "2.1.6": ("one field between the delimiters", imp("SuperMart_Sales_2025_DIRTY.csv", "Data preview: Sub_Category is the field after Category.",
                                                      "Filter Sub_Category; read the count."),
              "tSales25", "COUNTIF", "Sub_Category", SUBS, "FY2025 lines in Sub_Category {v}"),
    "2.1.7": ("numbers stay numbers after a safe import", imp("SuperMart_Sales_2025_DIRTY.csv", "Check the Quantity column is right-aligned (numbers)."),
              "tSales25", "COUNTIF", "Quantity", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "lines with Quantity {v}"),
    "2.1.8": ("decimals read with the right locale", imp("SuperMart_Store_Targets_EU_Semicolon.csv", "File Origin / Locale: pick the one that "
                                                         "reads 0,2 as 0.2.", "Filter Discount on the clean table."),
              "tSales25", "COUNTIF", "Discount", [0.2, 0, 0.1, 0.15, 0.3, 0.32, 0.4, 0.45, 0.5, 0.6, 0.7, 0.8], "lines with Discount {v}"),
    # 2.2 Power Query intro
    "2.2.1": ("rows for one customer", pq("Filter Customer_Name to one customer."),
              "tSales25", "COUNTIF", "Customer_Name", NAMES25, "FY2025 lines bought by {v}"),
    "2.2.2": ("a repeatable big-order count", pq("Number Filters › Greater Than Or Equal To on Sales."),
              "tSales25", "COUNTIF", ("Sales", ">="), [100000, 50000, 200000, 300000, 500000, 1000000, 25000, 750000],
              "lines with Sales of at least {v}"),
    "2.2.3": ("cells versus the editor: one raw customer", pq("Filter Customer_ID; the editor keeps the step for next month."),
              "tDirty25", "COUNTIF", "Customer_ID", None, "raw rows with Customer_ID {v}"),
    "2.2.4": ("Extract, then count by state", pq("Extract: the 2022-2025 CSV.", "Transform: filter State.", "Load: read the rows."),
              "tSM", "COUNTIF", "State", STATES, "2022-2025 lines from {v} state"),
    "2.2.5": ("rows per Store_ID in the editor", pq("Filter Store_ID to one store; the status bar shows the row count."),
              "tSales25", "COUNTIF", "Store_ID", SIDS, "FY2025 lines of Store_ID {v}"),
    "2.2.6": ("read the preview: patients by age", pq("Number Filters › Greater Than Or Equal To on Age."),
              "tAdm23", "COUNTIF", ("Age", ">="), [60, 70, 80, 18, 40, 50, 65, 30], "2023 admissions aged {v} or more"),
    "2.2.7": ("a filter step in Applied Steps: loss lines", pq("Number Filters › Less Than on Profit; the step appears in Applied Steps."),
              "tSales25", "COUNTIF", ("Profit", "<"), [0, -10000, -50000, -100000, -200000, -500000, -5000, -20000],
              "lines with Profit below {v}"),
    "2.2.8": ("profile a raw column", pq("View › Column profile on Store_ID (Column profiling based on entire data set)."),
              "tDirty25", "COUNTIF", "Store_ID", None, "raw rows with Store_ID {v}"),
    "2.2.9": ("a reference query per sub-category", pq("Right-click the query › Reference; filter Sub_Category in the new query."),
              "tSM", "COUNTIF", "Sub_Category", SUBS, "2022-2025 lines in {v}"),
    "2.2.10": ("load and count one store", pq("Close & Load To › Table; filter Store_Name in the loaded table."),
               "tSM", "COUNTIF", "Store_Name", STORES, "2022-2025 lines of {v}"),
    # 2.3 connect & combine (AVERAGE from 2.3.3)
    "2.3.1": ("connect to a workbook: stores above a target", pq("From Workbook › tStores.", "Number Filters on Target_2025."),
              "tStores", "COUNTIF", ("Target_2025", ">="), [60000000, 40000000, 50000000, 90000000, 140000000, 55000000, 38000000, 45000000, 62000000, 70000000],
              "stores with a Target_2025 of at least {v}"),
    "2.3.2": ("connect to a CSV: one customer's history", pq("From Text/CSV › SuperMart_Stores_Sales_2022_2025.csv.", "Filter Customer_Name."),
              "tSM", "COUNTIF", "Customer_Name", NAMESM, "2022-2025 lines bought by {v}"),
    "2.3.3": ("connect to a text file: big bills", pq("From Text/CSV › the pipe file › Delimiter |.", "Number Filters on Bill_Amount_NGN."),
              "tAdm23", "COUNTIF", ("Bill_Amount_NGN", ">="), [1000000, 500000, 2000000, 3000000, 250000, 1500000, 4000000],
              "2023 bills of at least {v}"),
    "2.3.4": ("several sheets, one quantity", pq("From Workbook › tick several sheets › Append.", "Filter Quantity."),
              "tSM", "COUNTIF", "Quantity", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "2022-2025 lines with Quantity {v}"),
    "2.3.5": ("folder of months: one customer", pq("From Folder › SuperMart_Monthly_Sales_2025 › Combine & Transform.", "Filter Customer_ID."),
              "tSales25", "COUNTIF", "Customer_ID", CUST25, "FY2025 lines for Customer_ID {v}"),
    "2.3.6": ("change the source, same filter", pq("Data Source Settings › Change Source to the 2022-2025 CSV.", "Number Filters on Sales."),
              "tSM", "COUNTIF", ("Sales", ">="), [100000, 50000, 200000, 500000, 1000000, 25000, 300000], "2022-2025 lines with Sales of at least {v}"),
    "2.3.7": ("refresh, then recount the losses", pq("Data › Refresh All after the source changes.", "Number Filters › Less Than on Profit."),
              "tSM", "COUNTIF", ("Profit", "<"), [0, -10000, -50000, -100000, -200000, -5000, -20000], "2022-2025 lines with Profit below {v}"),
    # 2.4 web and PDF
    "2.4.1": ("the store directory: floor area", pq("From Web › the directory file › Table 0.", "Number Filters on Floor_Area_sqm."),
              "tStores", "COUNTIF", ("Floor_Area_sqm", ">="), [1500, 2000, 1200, 1800, 2200, 1100, 1650], "stores with at least {v} m² of floor"),
    "2.4.2": ("the bulletin's discount bands", pq("From PDF › the bulletin › Table001.", "Check one band against the ledger."),
              "tSM", "COUNTIF", "Discount", [0.2, 0, 0.1, 0.15, 0.3, 0.32, 0.4, 0.45, 0.5, 0.6, 0.7, 0.8], "2022-2025 lines with Discount {v}"),
    "2.4.3": ("tidy the bulletin: small lines", pq("Unpivot the month columns; filter the value."),
              "tSales25", "COUNTIF", ("Sales", "<"), [1000, 5000, 10000, 2000, 500, 20000, 3000], "FY2025 lines with Sales below {v}"),
    "2.4.4": ("reconcile lines per store", pq("Group By Store_ID: Count Rows; compare with the bulletin."),
              "tSM", "COUNTIF", "Store_ID", SIDS, "2022-2025 lines of Store_ID {v}"),
    # 2.5 Excel cleaning
    "2.5.1": ("spot repeated products in the raw export", cl("Sort by Product_ID; the same ID on many lines is normal, an identical "
                                                             "whole row is not."),
              "tDirty25", "COUNTIF", "Product_ID", None, "raw rows with Product_ID {v}"),
    "2.5.2": ("problems 1-10: the Sub_Category spellings", cl("Filter Sub_Category: each odd spelling is one problem to fix."),
              "tDirty25", "COUNTIF", "Sub_Category", None, "raw rows whose Sub_Category reads {v}"),
    "2.5.3": ("problems 11-20: product names", cl("Filter Product_Name and look for the same product typed twice."),
              "tDirty25", "COUNTIF", "Product_Name", None, "raw rows whose Product_Name reads {v}"),
    "2.5.4": ("find repeated orders", cl("Sort by Order_ID; repeated IDs sit next to each other."),
              "tDirty25", "COUNTIF", "Order_ID", None, "raw rows with Order_ID {v} (more than its clean count = a duplicate)"),
    "2.5.5": ("Find & Replace one store spelling", cl("Ctrl+H: Find what = the odd spelling, Replace with = the clean one."),
              "tDirty25", "COUNTIF", "Store_Name", None, "raw rows whose Store_Name reads {v}"),
    "2.5.6": ("orders per customer before and after cleaning", cl("Filter Customer_ID; compare with the clean table."),
              "tSales25", "COUNTIF", "Order_ID", ORD25, "clean lines in order {v}"),
    "2.5.7": ("TRIM first, then count names", cl("Filter Customer_Name: names with extra spaces show as separate items."),
              "tDirty25", "COUNTIF", "Customer_Name", None, "raw rows whose Customer_Name reads exactly {v}"),
    "2.5.8": ("standardise store codes in the deliveries file", cl("Filter Store_ID on Data_Deliv25: ST5 and ST05 are the same store."),
              "tDeliv25", "COUNTIF", "Store_ID", None, "delivery rows whose Store_ID reads {v}"),
    "2.5.9": ("real dates: lines from a month on", cl("Check Order_Date is right-aligned (a real date).", "Date Filters › After or Equal To."),
              "tSales25", "COUNTIF", ("Order_Date", ">="), M25, "FY2025 lines ordered on or after {v}"),
    "2.5.10": ("swapped dates fixed: shipped before a date", cl("Date Filters › Before on Ship_Date."),
               "tSales25", "COUNTIF", ("Ship_Date", "<"), M25, "FY2025 lines shipped before {v}"),
    "2.5.11": ("discharges counted only when the date exists", cl("Filter Discharge_Date: blanks are missing values."),
               "tAdm23", "COUNTIF", ("Discharge_Date", ">="), M23, "2023 admissions discharged on or after {v}"),
    "2.5.12": ("impossible or extreme stays", cl("Sort LOS_Days largest to smallest; check the top values."),
               "tAdm23", "COUNTIF", ("LOS_Days", ">"), [14, 21, 30, 45, 7, 10, 28], "2023 stays longer than {v} days"),
    "2.5.13": ("no blank rows: lines from a date on", cl("Ctrl+End jumps to the last used cell: no gaps."),
               "tSM", "COUNTIF", ("Order_Date", ">="), YSTART, "2022-2025 lines ordered on or after {v}"),
    "2.5.14": ("totals without the repeated header rows", cl("Filter out the rows that repeat the header text.", "SUMIF per store."),
               "tSales25", "SUMIF", "Store_Name", STORES, "FY2025 Sales of {v}", (), "Sales", N),
    "2.5.15": ("split, then total by sub-category", cl("Data › Text to Columns on the combined column.", "SUMIF on Quantity."),
               "tSales25", "SUMIF", "Sub_Category", SUBS, "FY2025 units in {v}", (), "Quantity"),
    "2.5.16": ("one unit for every quantity", cl("Convert every quantity to units; then SUMIF by city."),
               "tSM", "SUMIF", "City", CITIES, "2022-2025 units sold in {v}", (), "Quantity"),
    "2.5.17": ("IDs kept as text: stay days per consultant", cl("Keep Episode_ID as Text at import; SUMIF on LOS_Days."),
               "tAdm23", "SUMIF", "Consultant_Name", CONS, "2023 bed-days under {v}", (), "LOS_Days"),
    "2.5.18": ("codes that match the lookup: profit per Store_ID", cl("Every Store_ID now matches tStores; SUMIF on Profit."),
               "tSM", "SUMIF", "Store_ID", SIDS, "2022-2025 profit of Store_ID {v}", (), "Profit", N),
    "2.5.19": ("verify: sales per sub-category", cl("Compare SUMIF totals with the source system."),
               "tSM", "SUMIF", "Sub_Category", SUBS, "2022-2025 sales of {v}", (), "Sales", N),
    # 2.6 Power Query transforms (COUNTIFS / SUMIFS from 2.6.4, MAXIFS / MINIFS from 2.6.17)
    "2.6.1": ("remove columns, keep a customer's sales", pq("Choose Columns: keep Customer_Name and Sales.", "Group By Customer_Name: Sum."),
              "tSales25", "SUMIF", "Customer_Name", NAMES25, "FY2025 Sales bought by {v}", (), "Sales", N),
    "2.6.2": ("remove blank rows, total a state", pq("Home › Remove Rows › Remove Blank Rows.", "Group By State: Sum of Sales."),
              "tSM", "SUMIF", "State", STATES, "2022-2025 Sales from {v} state", (), "Sales", N),
    "2.6.3": ("remove duplicates, count an order's lines", pq("Remove Duplicates on Row_ID, then filter Order_ID."),
              "tSM", "COUNTIF", "Order_ID", list(SM.Order_ID.value_counts().index[:14]), "2022-2025 lines in order {v}"),
    "2.6.4": ("filter two columns at once", pq("Filter Store_Name and Category together."),
              "tSales25", "COUNTIFS", "Store_Name", STORES, "Technology lines at {v}", (("Category", "Technology"),)),
    "2.6.5": ("replace values, then count a sub-category per zone", pq("Replace Values on Zone (trim the spellings).", "Filter Sub_Category."),
              "tSales25", "COUNTIFS", "Sub_Category", SUBS, "South-West lines in {v}", (("Zone", "South-West"),)),
    "2.6.6": ("types set with locale: a year's sales by zone", pq("Change Type › Using Locale on Order_Date.", "Filter Year and Zone."),
              "tSM", "SUMIFS", "Year", YRS, "South-South Sales in {v}", (("Zone", "South-South"),), "Sales", N),
    "2.6.7": ("split City from the location, count Consumer lines", pq("Split Column › By Delimiter on Store_Location."),
              "tSM", "COUNTIFS", "City", CITIES, "Consumer lines in {v}", (("Segment", "Consumer"),)),
    "2.6.8": ("merge columns, count First Class lines", pq("Merge Columns Store_ID and Ship_Mode with ' | '."),
              "tSales25", "COUNTIFS", "Store_ID", SIDS, "First Class lines of {v}", (("Ship_Mode", "First Class"),)),
    "2.6.9": ("trim and clean names: female patients per consultant", pq("Format › Trim and Clean on Consultant_Name."),
              "tAdm23", "COUNTIFS", "Consultant_Name", CONS, "female patients admitted under {v}", (("Gender", "Female"),)),
    "2.6.10": ("extract, then total Corporate units", pq("Extract › Text Before Delimiter on Product_Name."),
               "tSales25", "SUMIFS", "Sub_Category", SUBS, "Corporate units in {v}", (("Segment", "Corporate"),), "Quantity"),
    "2.6.11": ("a conditional column: big Furniture lines", pq("Add Column › Conditional Column: Sales >= threshold › Big."),
               "tSales25", "COUNTIFS", ("Sales", ">="), [100000, 200000, 50000, 500000, 300000, 25000, 1000000],
               "Furniture lines with Sales of at least {v}", (("Category", "Furniture"),)),
    "2.6.12": ("a custom column: Office Supplies profit per store", pq("Add Column › Custom Column; Group By Store_Name: Sum of Profit."),
               "tSales25", "SUMIFS", "Store_Name", STORES, "Office Supplies profit at {v}", (("Category", "Office Supplies"),), "Profit", N),
    "2.6.13": ("an index column, then count emergencies", pq("Add Column › Index Column › From 1.", "Filter Department and Admission_Route."),
               "tAdm23", "COUNTIFS", "Department", DEPTS, "Emergency admissions to {v}", (("Admission_Route", "Emergency"),)),
    "2.6.14": ("Group By store for one year", pq("Filter Year = 2024.", "Group By Store_Name: Sum of Sales."),
               "tSM", "SUMIFS", "Store_Name", STORES, "2024 Sales of {v}", (("Year", "=", 2024),), "Sales", N),
    "2.6.15": ("pivot a column: sub-category by year", pq("Select Year › Transform › Pivot Column (Values: Sales, Sum)."),
               "tSM", "SUMIFS", "Sub_Category", SUBS, "2025 Sales of {v}", (("Year", "=", 2025),), "Sales", N),
    "2.6.16": ("nulls handled: readmissions per HMO", pq("Replace null in HMO with 'Self-pay' (none left here).", "Filter Readmitted_30d."),
               "tAdm23", "COUNTIFS", "HMO", HMOS, "readmissions within 30 days under {v}", (("Readmitted_30d", "Yes"),)),
    "2.6.17": ("sort descending: the biggest line per store", pq("Sort Sales descending; the first row of each store is its largest line."),
               "tSales25", "MAXIFS", "Store_Name", STORES, "the largest FY2025 line at {v}", (), "Sales", N),
    "2.6.18": ("rename and reorder: the worst line per store", pq("Rename Profit to Line_Profit; sort ascending."),
               "tSales25", "MINIFS", "Store_Name", STORES, "the lowest FY2025 profit line at {v}", (), "Profit", N),
    "2.6.19": ("read Applied Steps: elective bills per ward", pq("Click each Applied Step to see the data at that point.", "Filter Ward."),
               "tAdm23", "SUMIFS", "Ward", WARDS, "Elective billing in {v}", (("Admission_Route", "Elective"),), "Bill_Amount_NGN", "dec2"),
    "2.6.20": ("refresh: one year's lines per store", pq("Data › Refresh All; the loaded table updates."),
               "tSM", "COUNTIFS", "Store_Name", STORES, "2025 lines of {v}", (("Year", "=", 2025),)),
    # 2.7 manual versus automated
    "2.7.1": ("the manual way: count a clean pair by hand-filtering", cl("Filter Zone, then Category (two filters)."),
              "tDirty25", "COUNTIFS", "Store_Name", STORES, "raw Furniture rows at {v}", (("Category", "Furniture"),)),
    "2.7.2": ("the Power Query way: sales per segment", pq("Group By Segment: Sum of Sales (one step, refreshable)."),
              "tSales25", "SUMIFS", "Segment", SEGS, "South-East Sales from {v} customers", (("Zone", "South-East"),), "Sales", N),
    "2.7.3": ("reproduce a number: a sub-category in 2022", pq("Re-run the saved query; compare with last month's number."),
              "tSM", "COUNTIFS", "Sub_Category", SUBS, "2022 lines in {v}", (("Year", "=", 2022),)),
    "2.7.4": ("audit trail: profit per store in 2023", pq("Applied Steps prove each number: Filter Year › Group By Store_ID."),
              "tSM", "SUMIFS", "Store_ID", SIDS, "2023 profit of {v}", (("Year", "=", 2023),), "Profit", N),
    "2.7.5": ("pick the tool: the longest stay per consultant", cl("A one-off question: MAXIFS in a cell is quicker than a query."),
              "tAdm23", "MAXIFS", "Consultant_Name", CONS, "the longest 2023 stay under {v}", (), "LOS_Days"),
    "2.7.6": ("same dataset, two tools: Home Office lines", pq("Do it once with filters and once with Group By; both must agree."),
              "tSales25", "COUNTIFS", "Store_Name", STORES, "Home Office lines at {v}", (("Segment", "Home Office"),)),
    # 2.8 function blocks with a generic drill (aggregations)
    "2.8.2": ("SUMIF on another table", fn("SUMIF", "range, criteria, sum_range"),
              "tSM", "SUMIF", "Sub_Category", SUBS, "2022-2025 profit of {v}", (), "Profit", N),
    "2.8.3": ("SUMIFS with a year and a category", fn("SUMIFS", "sum_range, criteria_range1, criteria1, criteria_range2, criteria2"),
              "tSM", "SUMIFS", "Year", YRS, "Technology profit in {v}", (("Category", "Technology"),), "Profit", N),
    "2.8.5": ("AVERAGEIFS per store for one year", fn("AVERAGEIFS", "average_range, criteria_range1, criteria1, ..."),
              "tSM", "AVERAGEIFS", "Store_Name", STORES, "the average 2024 line value at {v}", (("Year", "=", 2024),), "Sales", "dec2"),
    "2.8.9": ("COUNTIF with a number criterion", fn("COUNTIF", "range, criteria"),
              "tAdm23", "COUNTIF", "Age", [30, 25, 40, 35, 45, 50, 60, 28], "2023 patients aged exactly {v}"),
    "2.8.10": ("COUNTIFS with two text criteria", fn("COUNTIFS", "criteria_range1, criteria1, criteria_range2, criteria2"),
               "tAdm23", "COUNTIFS", "Ward", WARDS, "Urgent admissions to {v}", (("Admission_Route", "Urgent"),)),
    "2.8.24": ("AND logic: both conditions must hold", fn("COUNTIFS", "every pair must be true (the AND logic)"),
               "tSales25", "COUNTIFS", "Ship_Mode", MODES, "Corporate lines shipped {v}", (("Segment", "Corporate"),)),
    "2.8.26": ("NOT: everything except one item", fn("COUNTIF", 'the criterion "<>item" means NOT equal to'),
               "tSM", "COUNTIF", ("Store_Name", "<>"), STORES, "2022-2025 lines NOT from {v}"),
    "2.8.36": ("SEARCH-style matching: product names containing a word", fn("COUNTIF", 'the criterion "*word*" finds the word anywhere, '
                                                                          "ignoring case, like SEARCH"),
               "tSM", "COUNTIF", "Product_Name", ["*Xerox*", "*Avery*", "*Chair*", "*Binder*", "*USB*", "*Logitech*", "*Wireless*",
                                                  "*Desk*", "*Recycled*", "*Pencil*"], "2022-2025 lines whose Product_Name contains {v}"),
    "2.8.40": ("CLEAN first: exact raw category spellings", fn("COUNTIFS", "two exact text criteria"),
               "tDirty25", "COUNTIFS", "Store_Name", STORES, "raw Technology rows at {v}", (("Category", "Technology"),)),
    "2.8.58": ("FILTER's question as numbers: how many and how much", fn("SUMIFS", "the same conditions FILTER would use"),
               "tSales25", "SUMIFS", "Store_Name", STORES, "FY2025 Corporate Sales at {v} in tSales25", (("Segment", "Corporate"),), "Sales", N),
    # 2.9 M
    "2.9.1": ("an M step you can read: Urgent per consultant", pq("View › Advanced Editor: the Table.SelectRows step is the filter."),
              "tAdm23", "COUNTIFS", "Consultant_Name", CONS, "Urgent admissions under {v}", (("Admission_Route", "Urgent"),)),
    "2.9.2": ("case matters in M: one state's Furniture lines", pq('Filter State: M compares "Lagos" and "lagos" as different.'),
              "tSM", "COUNTIFS", "State", STATES, "Furniture lines from {v}", (("Category", "Furniture"),)),
    "2.9.3": ("read the syntax: units per sub-category in 2024", pq("Formula bar: = Table.SelectRows(#\"Changed Type\", each [Year] = 2024)."),
              "tSM", "SUMIFS", "Sub_Category", SUBS, "2024 units of {v}", (("Year", "=", 2024),), "Quantity"),
    "2.9.4": ("number types: the average age per department", pq("Set Age to Whole Number (Int64.Type) before averaging."),
              "tAdm23", "AVERAGEIFS", "Department", DEPTS, "the average age of male patients in {v}", (("Gender", "Male"),), "Age", "dec2"),
    "2.9.5": ("a let step chain: ship mode in the South-East", pq("Each let line is one step; the last line after in is the result."),
              "tSales25", "SUMIFS", "Ship_Mode", MODES, "South-East Sales shipped {v}", (("Zone", "South-East"),), "Sales", N),
    "2.9.6": ("edit a step in the formula bar: readmissions per ward", pq("Change the filter value in the formula bar and press Enter."),
              "tAdm23", "COUNTIFS", "Ward", WARDS, "readmissions from {v}", (("Readmitted_30d", "Yes"),)),
    "2.9.7": ("the Advanced Editor: a store's average 2025 line", pq("Advanced Editor: add a step that averages Sales."),
              "tSM", "AVERAGEIFS", "Store_Name", STORES, "the average 2025 line value at {v}", (("Year", "=", 2025),), "Sales", "dec2"),
    "2.9.8": ("List.Max in M, MAXIFS in Excel", pq("= List.Max(#\"Filtered Rows\"[Profit])."),
              "tSM", "MAXIFS", "Sub_Category", SUBS, "the most profitable 2022-2025 line in {v}", (), "Profit", N),
    "2.9.9": ("Date.Month in M: Technology lines from a month on", pq("Add Column › Date › Month; filter."),
              "tSales25", "COUNTIFS", ("Order_Date", ">="), M25, "Technology lines ordered on or after {v}", (("Category", "Technology"),)),
    "2.9.10": ("Table.Group in M: Corporate profit per city", pq("Group By City: the M is Table.Group(...)."),
               "tSM", "SUMIFS", "City", CITIES, "Corporate profit in {v}", (("Segment", "Corporate"),), "Profit", N),
    "2.9.11": ("M across datasets: Emergency bills per HMO", pq("Reuse the same M on the Mercyland file."),
               "tAdm23", "AVERAGEIFS", "HMO", HMOS, "the average Emergency bill under {v}", (("Admission_Route", "Emergency"),),
               "Bill_Amount_NGN", "dec2"),
    # 2.10 PivotTables
    "2.10.1": ("a first PivotTable: zone by year", pv("Zone", "Sales (Sum)", "Year"),
               "tSM", "SUMIFS", "Zone", Z4, "2022 Sales of {v}", (("Year", "=", 2022),), "Sales", N),
    "2.10.2": ("why pivots matter: Technology lines per store", pv("Store_Name", "Order_ID (Count)", "Category"),
               "tSM", "COUNTIFS", "Store_Name", STORES, "2022-2025 Technology lines at {v}", (("Category", "Technology"),)),
    "2.10.3": ("tidy data in, units out", pv("Store_Name", "Quantity (Sum)", "Year"),
               "tSM", "SUMIFS", "Store_Name", STORES, "2022 units at {v}", (("Year", "=", 2022),), "Quantity"),
    "2.10.4": ("the four areas: segment by zone", pv("Segment (Rows), Zone (Columns)", "Sales (Sum)"),
               "tSM", "SUMIFS", "Segment", SEGS, "North-Central Sales from {v}", (("Zone", "North-Central"),), "Sales", N),
    "2.10.5": ("create a PivotTable on admissions", pv("Ward", "Episode_ID (Count)", "Department", "tAdm23"),
               "tAdm23", "COUNTIFS", "Ward", WARDS, "Surgery admissions to {v}", (("Department", "Surgery"),)),
    "2.10.6": ("table as the source: profit per sub-category", pv("Sub_Category", "Profit (Sum)", "Year"),
               "tSM", "SUMIFS", "Sub_Category", SUBS, "2025 profit of {v}", (("Year", "=", 2025),), "Profit", N),
    "2.10.7": ("Rows area: sub-categories in one zone", pv("Sub_Category", "Sales (Sum)", "Zone"),
               "tSM", "SUMIFS", "Sub_Category", SUBS, "South-South Sales of {v}", (("Zone", "South-South"),), "Sales", N),
    "2.10.8": ("Columns area: years for one ship mode", pv("Ship_Mode (Rows), Year (Columns)", "Sales (Sum)"),
               "tSM", "SUMIFS", "Year", YRS, "Same Day Sales in {v}", (("Ship_Mode", "Same Day"),), "Sales", N),
    "2.10.9": ("Values: average discount per sub-category", pv("Sub_Category", "Discount (Average)"),
               "tSM", "AVERAGEIFS", "Sub_Category", SUBS, "the average discount in {v}, Consumer lines", (("Segment", "Consumer"),),
               "Discount", "dec2"),
    "2.10.10": ("report filter: one HMO's consultants", pv("Consultant_Name", "Episode_ID (Count)", "HMO", "tAdm23"),
                "tAdm23", "COUNTIFS", "Consultant_Name", CONS, "Avon HMO admissions under {v}", (("HMO", "Avon HMO"),)),
    "2.10.11": ("group dates: 2024 sales to date", pv("Order_Date (grouped by Months)", "Sales (Sum, Running Total In Order_Date)", "Year"),
                "tSM", "SUMIFS", ("Order_Date", "<"), [T(2024, mo, 1) for mo in (4, 7, 10, 3, 6, 9, 12)], "2024 Sales ordered before {v}",
                (("Year", "=", 2024),), "Sales", N),
    "2.10.12": ("group numbers: big lines in 2025", pv("Sales (grouped by 100,000)", "Order_ID (Count)", "Year"),
                "tSM", "COUNTIFS", ("Sales", ">="), [100000, 200000, 500000, 50000, 1000000, 300000, 25000], "2025 lines of at least {v}",
                (("Year", "=", 2025),)),
    "2.10.13": ("Count, not Sum: lines per store in 2023", pv("Store_Name", "Order_ID (Count, not Sum)", "Year"),
                "tSM", "COUNTIFS", "Store_Name", STORES, "2023 lines of {v}", (("Year", "=", 2023),)),
    "2.10.14": ("Show Values As: a state's 2025 share", pv("State", "Sales (Sum, % of Grand Total)", "Year"),
                "tSM", "SUMIFS", "State", STATES, "2025 Sales from {v}, the numerator of its share", (("Year", "=", 2025),), "Sales", N),
    "2.10.15": ("number format ₦: Furniture profit per store", pv("Store_Name", "Profit (Sum) › Number Format ₦#,##0", "Category"),
                "tSM", "SUMIFS", "Store_Name", STORES, "Furniture profit at {v}", (("Category", "Furniture"),), "Profit", N),
    "2.10.16": ("sort largest first: each store's biggest 2024 line", pv("Store_Name", "Sales (Max), sorted Z to A", "Year"),
                "tSM", "MAXIFS", "Store_Name", STORES, "the largest 2024 line at {v}", (("Year", "=", 2024),), "Sales", N),
    "2.10.17": ("refresh after new rows: North-Central sub-categories", pv("Sub_Category", "Order_ID (Count)", "Zone"),
                "tSM", "COUNTIFS", "Sub_Category", SUBS, "North-Central lines in {v}", (("Zone", "North-Central"),)),
    "2.10.18": ("a Segment slicer", pv("Store_Name", "Sales (Sum)", "Segment (slicer)"),
                "tSM", "SUMIFS", "Store_Name", STORES, "2022-2025 Corporate Sales at {v}", (("Segment", "Corporate"),), "Sales", N),
    # 2.11 PivotCharts
    "2.11.1": ("a PivotChart of years for one category", pc("Clustered Column", "Year", "Sales (Sum)", "Category"),
               "tSM", "SUMIFS", "Year", YRS, "the {v} column, Technology Sales", (("Category", "Technology"),), "Sales", N),
    "2.11.2": ("why chart it: zone profit in 2024", pc("Clustered Bar", "Zone", "Profit (Sum)", "Year"),
               "tSM", "SUMIFS", "Zone", Z4, "the {v} bar, 2024 profit", (("Year", "=", 2024),), "Profit", N),
    "2.11.3": ("normal chart or PivotChart: HMOs in Cardiology", pc("Clustered Column", "HMO", "Episode_ID (Count)", "Department"),
               "tAdm23", "COUNTIFS", "HMO", HMOS, "the {v} column, Cardiology admissions", (("Department", "Cardiology"),)),
    "2.11.4": ("create a PivotChart: Furniture units by year", pc("Line", "Year", "Quantity (Sum)", "Category"),
               "tSM", "SUMIFS", "Year", YRS, "the {v} point, Furniture units", (("Category", "Furniture"),), "Quantity"),
    "2.11.5": ("read the interface: female stays per ward", pc("Clustered Column", "Ward", "LOS_Days (Average)", "Gender"),
               "tAdm23", "AVERAGEIFS", "Ward", WARDS, "the {v} column, average stay of female patients", (("Gender", "Female"),),
               "LOS_Days", "dec2"),
    "2.11.6": ("fields drive the chart: Office Supplies by city", pc("Clustered Bar", "City", "Sales (Sum)", "Category"),
               "tSM", "SUMIFS", "City", CITIES, "the {v} bar, Office Supplies Sales", (("Category", "Office Supplies"),), "Sales", N),
    "2.11.7": ("sync both ways: routes for one HMO", pc("Clustered Column", "Admission_Route", "Episode_ID (Count)", "HMO"),
               "tAdm23", "COUNTIFS", "Admission_Route", ROUTES, "the {v} column, Clearline HMO", (("HMO", "Clearline HMO"),)),
    "2.11.8": ("format the chart: South-West profit by sub-category", pc("Clustered Bar", "Sub_Category", "Profit (Sum)", "Zone"),
               "tSM", "SUMIFS", "Sub_Category", SUBS, "the {v} bar, South-West profit", (("Zone", "South-West"),), "Profit", N),
    "2.11.9": ("change the chart type: segments in 2022", pc("Pie (Change Chart Type)", "Segment", "Sales (Sum)", "Year"),
               "tSM", "SUMIFS", "Segment", SEGS, "the {v} slice, 2022 Sales", (("Year", "=", 2022),), "Sales", N),
    "2.11.10": ("filter and sort the chart: each store's worst 2025 line", pc("Clustered Bar, sorted", "Store_Name", "Profit (Min)", "Year"),
                "tSM", "MINIFS", "Store_Name", STORES, "the {v} bar, lowest 2025 line profit", (("Year", "=", 2025),), "Profit", N),
    "2.11.11": ("three datasets: readmission bills per department", pc("Clustered Column", "Department", "Bill_Amount_NGN (Average)",
                                                                      "Readmitted_30d"),
                "tAdm23", "AVERAGEIFS", "Department", DEPTS, "the {v} column, average bill of readmitted patients",
                (("Readmitted_30d", "Yes"),), "Bill_Amount_NGN", "dec2"),
}


def _auto(t, col):
    vc = TB[t][col].dropna().astype(str)
    seen, out = set(), []
    raw = TB[t][col]
    vc = raw[raw.map(lambda x: isinstance(x, str))]
    for v in vc.value_counts().index:
        if (not v or v != v.strip() or set("*?~<>=") & set(v) or v.lower() in seen or re.fullmatch(r"[\d\s,.%₦+-]+", v)
                or re.match(r"\d{4}-\d{2}|\d{1,2}/\d{1,2}/", v)):
            continue
        seen.add(v.lower())
        out.append(v)
    return out[:14]


def _make(tag, spec):
    title, steps, t, func, var, values, text, *rest = spec
    fixed = rest[0] if len(rest) > 0 else ()
    col = rest[1] if len(rest) > 1 else None
    fmt = rest[2] if len(rest) > 2 else "int"

    def f(m, k):
        vals = values if values is not None else _auto(t, var)
        X.drill(m, k, title, steps, t, func, var, vals, text, fixed=fixed, col=col, fmt=fmt, n=W2N, nw=2)
    return f


EXTRAS = {tag: _make(tag, s) for tag, s in SPECS.items()}


# ---------------------------------------------------------------- 2.8: one function each, items built from the data
def hu(x, nd=0):
    """Excel ROUND (half away from zero)."""
    q = Decimal(1).scaleb(-nd)
    return float(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def rup(x, nd=0):
    f = 10 ** nd
    v = round(x * f, 9)
    return (math.ceil(v) if v >= 0 else math.floor(v)) / f


def rdn(x, nd=0):
    f = 10 ** nd
    return math.trunc(round(x * f, 9)) / f


def num(x):
    x = float(x)
    return int(x) if x.is_integer() else x


STI = ST.set_index("Store_ID")
COLS = [("tSM", "Sales", N), ("tSM", "Profit", N), ("tSM", "Quantity", "int"), ("tAdm23", "LOS_Days", "int"), ("tAdm23", "Age", "int"),
        ("tAdm23", "Bill_Amount_NGN", "dec2"), ("tStores", "Target_2025", N), ("tStores", "Sales_2025", N),
        ("tStores", "Floor_Area_sqm", "int"), ("tSales25", "Quantity", "int"), ("tSales25", "Profit", N), ("tSales25", "Sales", N),
        ("tSM", "Discount", "dec2"), ("tSales25", "Discount", "dec2")]


def colstat(func, op, fmt_override=None, cols=COLS):
    out = []
    for t, c, f_ in cols:
        v = op(TB[t][c])
        out.append((f"the {func} of {c} in {t}", f"={func}({t}[{c}])", num(v), fmt_override or ("dec2" if not float(v).is_integer() else f_)))
    return out


def mode_xl(s):
    vc = s.value_counts()
    top = vc[vc == vc.max()].index
    for v in s:
        if v in top:
            return v


def vl(sid, n):
    return f'VLOOKUP("{sid}",tStores,{n},FALSE)'


def dr_ref(col, i):
    letters = "ABCDEFGHIJKLMNOPQRSTU"
    return f"Data_Dirty25!{letters[list(DR.columns).index(col)]}{i + 2}"


def month_items(t, datecol, year, func="COUNTIFS", col=None, fmt="int", eom=False, label="lines"):
    out = []
    df = TB[t]
    for mo in (3, 6, 9, 12, 1, 4, 7, 10, 2, 5, 8, 11):
        a = T(year, mo, 1)
        b = a + pd.offsets.MonthEnd(0)
        mk = (df[datecol] >= a) & (df[datecol] <= b)
        hi = f'"<="&EOMONTH(DATE({year},{mo},1),0)' if eom else f'"<"&DATE({year + (mo == 12)},{mo % 12 + 1},1)'
        crit = f'{t}[{datecol}],">="&DATE({year},{mo},1),{t}[{datecol}],{hi}'
        if func == "COUNTIFS":
            out.append((f"{label} in {a:%B %Y}", f"=COUNTIFS({crit})", int(mk.sum()), "int"))
        else:
            out.append((f"{col} in {a:%B %Y}", f"=SUMIFS({t}[{col}],{crit})", num(df.loc[mk, col].sum()), fmt))
    return out


def stores_items(fmt, f_text, f_fx, f_val):
    return [(f_text(sid), f_fx(sid), f_val(sid), fmt) for sid in SIDS[4:] + SIDS[:4]]


def i28():
    S = SM
    sm_sub = lambda sub, c: S.loc[S.Sub_Category == sub, c]  # noqa: E731
    att = STI.Sales_2025 / STI.Target_2025
    words = lambda x: x.count(" ")  # noqa: E731
    numc = lambda s: [float(v) for v in s if is_num(v)]  # noqa: E731
    sp_rows = [(c, i) for c in ("Zone", "Customer_Name", "Store_Name", "Segment", "Sub_Category") for i, v in enumerate(DR[c])
               if isinstance(v, str) and v != v.strip()][:40]
    txt_num = [(c, i) for c in ("Sales", "Profit") for i, v in enumerate(DR[c]) if isinstance(v, str) and re.fullmatch(r"₦?-?[\d,]+", v)]
    lower_rows = [i for i, v in enumerate(DR.Category) if isinstance(v, str) and v.strip() == v and v != v.title()
                  and v.lower() in ("office supplies", "furniture", "technology")][:8]
    txt_sales = [i for i, v in enumerate(DR.Sales) if isinstance(v, str) and v.startswith("₦")][:8]
    sp_zone = [i for i, v in enumerate(DR.Zone) if isinstance(v, str) and v != v.strip()][:8]
    eoy = T(2025, 12, 31)
    I = {
        "2.8.1": ("SUM a whole column", fn("SUM", "number1 = one table column (text cells are skipped)"), colstat("SUM", lambda s: s.sum()) +
                  [(f"the SUM of the raw {t[1:]} column {c} (only the real numbers add up)", f"=SUM({t}[{c}])", num(sum(numc(TB[t][c]))), N)
                   for t, c in [("tDirty25", "Sales"), ("tDirty25", "Profit"), ("tDeliv25", "Cost_NGN")]] +
                  [("the SUM of the raw tDirty25 Quantity column", "=SUM(tDirty25[Quantity])", num(sum(numc(DR.Quantity))), "int"),
                   ("total 2025 sales minus total 2025 targets of all stores", "=SUM(tStores[Sales_2025])-SUM(tStores[Target_2025])",
                    int(ST.Sales_2025.sum() - ST.Target_2025.sum()), N),
                   ("total FY2025 cost (Sales minus Profit, summed)", "=SUM(tSales25[Sales])-SUM(tSales25[Profit])",
                    int(S25.Sales.sum() - S25.Profit.sum()), N),
                   ("total 2022-2025 cost (Sales minus Profit, summed)", "=SUM(tSM[Sales])-SUM(tSM[Profit])", int(SM.Sales.sum() - SM.Profit.sum()), N)]),
        "2.8.4": ("AVERAGE a whole column", fn("AVERAGE", "number1 = one table column (text cells are skipped)"),
                  colstat("AVERAGE", lambda s: s.mean(), "dec2") +
                  [(f"the AVERAGE of the raw {t[1:]} column {c} (text is skipped)", f"=AVERAGE({t}[{c}])",
                    num(sum(numc(TB[t][c])) / len(numc(TB[t][c]))), "dec2")
                   for t, c in [("tDirty25", "Sales"), ("tDirty25", "Profit"), ("tDeliv25", "Cost_NGN"), ("tDirty25", "Quantity")]]),
        "2.8.6": ("COUNT: numbers only, on the raw export", fn("COUNT", "value1 = a raw column; text such as '₦1,200' is NOT counted"),
                  [(f"how many {c} cells of tDirty25 hold real numbers or dates", f"=COUNT(tDirty25[{c}])", xl_count(DR[c]), "int")
                   for c in ["Sales", "Quantity", "Profit", "Discount", "Order_Date", "Ship_Date", "Row_ID"]] +
                  [(f"how many {c} cells of tDeliv25 hold numbers or dates", f"=COUNT(tDeliv25[{c}])", xl_count(DL[c]), "int")
                   for c in ["Cost_NGN", "Weight", "Delivery_Date", "Supplier_Phone", "Waybill_No", "Delivery_No"]] +
                  [(f"how many {c} cells of {t} hold numbers or dates", f"=COUNT({t}[{c}])", xl_count(TB[t][c]), "int")
                   for t, c in [("tAdm23", "Discharge_Date"), ("tSM", "Ship_Date"), ("tStores", "Opened")]]),
        "2.8.7": ("COUNTA: every non-empty cell", fn("COUNTA", "value1 = a raw column; text, numbers and dates all count"),
                  [(f"the non-empty {c} cells of tDirty25", f"=COUNTA(tDirty25[{c}])", xl_counta(DR[c]), "int")
                   for c in ["Customer_Name", "Sales", "Ship_Date", "Store_Name", "Segment", "Profit", "Quantity", "Ship_Mode"]] +
                  [(f"the non-empty {c} cells of tDeliv25", f"=COUNTA(tDeliv25[{c}])", xl_counta(DL[c]), "int")
                   for c in ["Note", "Supplier_Phone", "Waybill_No"]]),
        "2.8.8": ("COUNTBLANK: the gaps in a raw column", fn("COUNTBLANK", "range = a raw column"),
                  [(f"the empty {c} cells of tDirty25", f"=COUNTBLANK(tDirty25[{c}])", int(sum(blank(v) for v in DR[c])), "int")
                   for c in ["Customer_Name", "Sales", "Ship_Date", "Store_Name", "Segment", "Profit", "Quantity", "Order_Date", "Discount"]] +
                  [(f"the empty {c} cells of tDeliv25", f"=COUNTBLANK(tDeliv25[{c}])", int(sum(blank(v) for v in DL[c])), "int")
                   for c in ["Note", "Supplier_Phone", "Weight"]]),
        "2.8.11": ("SUBTOTAL with different function numbers", fn("SUBTOTAL", "function_num (9 Sum, 1 Average, 4 Max, 5 Min, 2 Count, "
                                                                 "3 CountA; 10x ignores hidden rows), ref"),
                   [("SUBTOTAL 9 of tSM Quantity", "=SUBTOTAL(9,tSM[Quantity])", int(SM.Quantity.sum()), "int"),
                    ("SUBTOTAL 1 of tSales25 Profit", "=SUBTOTAL(1,tSales25[Profit])", num(S25.Profit.mean()), "dec2"),
                    ("SUBTOTAL 4 of tAdm23 Bill_Amount_NGN", "=SUBTOTAL(4,tAdm23[Bill_Amount_NGN])", num(A.Bill_Amount_NGN.max()), "dec2"),
                    ("SUBTOTAL 5 of tSales25 Sales", "=SUBTOTAL(5,tSales25[Sales])", int(S25.Sales.min()), N),
                    ("SUBTOTAL 2 of tAdm23 Age", "=SUBTOTAL(2,tAdm23[Age])", len(A), "int"),
                    ("SUBTOTAL 3 of tDeliv25 Supplier", "=SUBTOTAL(3,tDeliv25[Supplier])", xl_counta(DL.Supplier), "int"),
                    ("SUBTOTAL 109 of tSM Profit", "=SUBTOTAL(109,tSM[Profit])", int(SM.Profit.sum()), N),
                    ("SUBTOTAL 104 of tSM Sales", "=SUBTOTAL(104,tSM[Sales])", int(SM.Sales.max()), N),
                    ("SUBTOTAL 101 of tAdm23 LOS_Days", "=SUBTOTAL(101,tAdm23[LOS_Days])", num(A.LOS_Days.mean()), "dec2")]),
        "2.8.12": ("MEDIAN: the middle value", fn("MEDIAN", "number1 = one column"), colstat("MEDIAN", lambda s: s.median())),
        "2.8.13": ("MODE.SNGL: the most common value", fn("MODE.SNGL", "number1 = one column (ties: the first one in the column)"),
                   colstat("MODE.SNGL", mode_xl, cols=[c for c in COLS if TB[c[0]][c[1]].value_counts().max() > 1])),
        "2.8.14": ("MAX of a column", fn("MAX", "number1 = one column"), colstat("MAX", lambda s: s.max())),
        "2.8.15": ("MIN of a column", fn("MIN", "number1 = one column"), colstat("MIN", lambda s: s.min())),
        "2.8.16": ("LARGE: the k-th biggest", fn("LARGE", "array, k (k = 1 is the biggest)"),
                   [(f"the {k}{'nd' if k == 2 else 'rd' if k == 3 else 'th'} largest line in tSM", f"=LARGE(tSM[Sales],{k})",
                     int(SM.Sales.nlargest(k).iloc[-1]), N) for k in range(2, 7)] +
                   [(f"the {k}{'nd' if k == 2 else 'rd' if k == 3 else 'th'} largest 2023 bill", f"=LARGE(tAdm23[Bill_Amount_NGN],{k})",
                     num(A.Bill_Amount_NGN.nlargest(k).iloc[-1]), "dec2") for k in range(2, 5)]),
        "2.8.17": ("SMALL: the k-th smallest", fn("SMALL", "array, k (k = 1 is the smallest)"),
                   [(f"the {k}{'nd' if k == 2 else 'rd' if k == 3 else 'th'} lowest profit line in tSM", f"=SMALL(tSM[Profit],{k})",
                     int(SM.Profit.nsmallest(k).iloc[-1]), N) for k in range(2, 7)] +
                   [(f"the {k}{'nd' if k == 2 else 'rd' if k == 3 else 'th'} smallest store target", f"=SMALL(tStores[Target_2025],{k})",
                     int(ST.Target_2025.nsmallest(k).iloc[-1]), N) for k in range(2, 5)]),
        "2.8.18": ("ROUND an average to the nearest thousand", fn("ROUND", "number, num_digits (-3 = nearest thousand)"),
                   [(f"the average 2022-2025 line value at {sid}, rounded to the nearest ₦1,000",
                     f'=ROUND(AVERAGEIFS(tSM[Sales],tSM[Store_ID],"{sid}"),-3)', num(hu(SM.Sales[SM.Store_ID == sid].mean() / 1000) * 1000), N)
                    for sid in SIDS]),
        "2.8.19": ("ROUNDUP a stay to whole days", fn("ROUNDUP", "number, num_digits (0 = up to a whole number)"),
                   [(f"the average 2023 stay under {c}, rounded up to whole days",
                     f'=ROUNDUP(AVERAGEIFS(tAdm23[LOS_Days],tAdm23[Consultant_Name],"{c}"),0)',
                     num(rup(A.LOS_Days[A.Consultant_Name == c].mean())), "int") for c in CONS[:10]]),
        "2.8.20": ("ROUNDDOWN profit to the hundred", fn("ROUNDDOWN", "number, num_digits (-2 = down to a hundred, towards zero)"),
                   [(f"the average 2022-2025 profit per line in {sub}, rounded down to the hundred",
                     f'=ROUNDDOWN(AVERAGEIFS(tSM[Profit],tSM[Sub_Category],"{sub}"),-2)',
                     num(rdn(sm_sub(sub, "Profit").mean() / 100) * 100), N) for sub in SUBS]),
        "2.8.21": ("ABS: the size of a loss", fn("ABS", "number (drops the minus sign)"),
                   [(f"the size of the total 2022-2025 loss on loss-making {sub} lines",
                     f'=ABS(SUMIFS(tSM[Profit],tSM[Sub_Category],"{sub}",tSM[Profit],"<0"))',
                     num(abs(S.Profit[(S.Sub_Category == sub) & (S.Profit < 0)].sum())), N)
                    for sub in SUBS if (S.Profit[(S.Sub_Category == sub) & (S.Profit < 0)]).any()]),
        "2.8.22": ("IF: how far above target (0 if below)", fn("IF", "logical_test, value_if_true, value_if_false"),
                   stores_items(N, lambda sid: f"how far {sid} beat its 2025 target (0 if it missed)",
                                lambda sid: f"=IF({vl(sid, 10)}>={vl(sid, 9)},{vl(sid, 10)}-{vl(sid, 9)},0)",
                                lambda sid: int(max(STI.Sales_2025[sid] - STI.Target_2025[sid], 0)))),
        "2.8.23": ("nested IF in place of IFS: an attainment band", fn("IF", "IF inside IF: 3 = 110% or more, 2 = 100-110%, 1 = below 100%"),
                   stores_items("int", lambda sid: f"the attainment band of {sid} (3, 2 or 1)",
                                lambda sid: f"=IF({vl(sid, 10)}/{vl(sid, 9)}>=1.1,3,IF({vl(sid, 10)}/{vl(sid, 9)}>=1,2,1))",
                                lambda sid: 3 if att[sid] >= 1.1 else 2 if att[sid] >= 1 else 1)),
        "2.8.25": ("OR logic: one store or another", fn("COUNTIF", "COUNTIF(...)+COUNTIF(...) counts rows that match either item"),
                   [(f"2022-2025 lines from {a} OR {b}", f'=COUNTIF(tSM[Store_Name],"{a}")+COUNTIF(tSM[Store_Name],"{b}")',
                     int(SM.Store_Name.isin([a, b]).sum()), "int") for a, b in list(zip(STORES[::2], STORES[1::2])) +
                    list(zip(STORES[1::2], STORES[2::2]))]),
        "2.8.27": ("IFERROR: 0 instead of #N/A", fn("IFERROR", "value, value_if_error"),
                   [(f"the 2025 sales of {sid} (0 when the store does not exist)", f"=IFERROR({vl(sid, 10)},0)",
                     int(STI.Sales_2025[sid]) if sid in STI.index else 0, N) for sid in ["ST03", "ST15", "ST06", "ST10", "ST14", "ST11", "ST20", "ST08"]]),
        "2.8.28": ("TEXT: month and day names from a date", fn("TEXT", 'value, format_text ("mmmm" = month name, "dddd" = day name)'),
                   [(f"the day name of {d:%d %B %Y}", f'=TEXT(DATE({d.year},{d.month},{d.day}),"dddd")', d.strftime("%A"), "text")
                    for d in [T(2025, 1, 1), T(2025, 6, 12), T(2025, 10, 1), T(2025, 12, 25), T(2025, 3, 15), T(2024, 2, 29)]] +
                   [(f"the month name of month {mo}", f'=TEXT(DATE(2025,{mo},1),"mmmm")', T(2025, mo, 1).strftime("%B"), "text")
                    for mo in (3, 8, 11)]),
        "2.8.29": ("CONCAT: city and state in one cell", fn("CONCAT", 'text1, ", ", text2'),
                   stores_items("text", lambda sid: f"city and state of {sid} joined with a comma and a space",
                                lambda sid: f'=CONCAT({vl(sid, 3)},", ",{vl(sid, 4)})',
                                lambda sid: f"{STI.City[sid]}, {STI.State[sid]}")),
        "2.8.30": ("TEXTJOIN: store and manager with a separator", fn("TEXTJOIN", 'delimiter " | ", TRUE (skip blanks), text1, text2'),
                   stores_items("text", lambda sid: f"store name and manager of {sid} joined with ' | '",
                                lambda sid: f'=TEXTJOIN(" | ",TRUE,{vl(sid, 2)},{vl(sid, 8)})',
                                lambda sid: f"{STI.Store_Name[sid]} | {STI.Store_Manager[sid]}")),
        "2.8.31": ("LEFT: the city part of a store name", fn("LEFT", "text, num_chars"),
                   stores_items("text", lambda sid: f"the first {STI.Store_Name[sid].index(' - ')} characters of the store name of {sid}",
                                lambda sid: f"=LEFT({vl(sid, 2)},{STI.Store_Name[sid].index(' - ')})",
                                lambda sid: STI.Store_Name[sid].split(" - ")[0])),
        "2.8.32": ("RIGHT: the area part of a store name", fn("RIGHT", "text, num_chars"),
                   stores_items("text", lambda sid: f"the last {len(STI.Store_Name[sid].split(' - ')[1])} characters of the store name of {sid}",
                                lambda sid: f"=RIGHT({vl(sid, 2)},{len(STI.Store_Name[sid].split(' - ')[1])})",
                                lambda sid: STI.Store_Name[sid].split(" - ")[1])),
        "2.8.33": ("MID: the manager's first name", fn("MID", "text, start_num 1, num_chars = length of the first name"),
                   stores_items("text", lambda sid: f"{STI.Store_Manager[sid].index(' ')} characters of the manager name of {sid} from position 1",
                                lambda sid: f"=MID({vl(sid, 8)},1,{STI.Store_Manager[sid].index(' ')})",
                                lambda sid: STI.Store_Manager[sid].split(" ")[0])),
        "2.8.34": ("LEN of each store name", fn("LEN", "text"),
                   stores_items("int", lambda sid: f"the length of the store name of {sid}", lambda sid: f"=LEN({vl(sid, 2)})",
                                lambda sid: len(STI.Store_Name[sid]))),
        "2.8.35": ("FIND the separator", fn("FIND", 'find_text " - ", within_text'),
                   stores_items("int", lambda sid: f"the position of ' - ' in the store name of {sid}",
                                lambda sid: f'=FIND(" - ",{vl(sid, 2)})', lambda sid: STI.Store_Name[sid].index(" - ") + 1)),
        "2.8.37": ("SUBSTITUTE to count the spaces", fn("SUBSTITUTE", 'LEN(text) - LEN(SUBSTITUTE(text," ","")) = the number of spaces'),
                   stores_items("int", lambda sid: f"the number of spaces in the store name of {sid}",
                                lambda sid: f'=LEN({vl(sid, 2)})-LEN(SUBSTITUTE({vl(sid, 2)}," ",""))',
                                lambda sid: words(STI.Store_Name[sid]))),
        "2.8.38": ("REPLACE the prefix of a code", fn("REPLACE", 'old_text, start_num 1, num_chars 2, new_text "STORE-"'),
                   stores_items("text", lambda sid: f"{sid} with its first 2 characters replaced by STORE-",
                                lambda sid: f'=REPLACE("{sid}",1,2,"STORE-")', lambda sid: "STORE-" + sid[2:])),
        "2.8.39": ("TRIM the spaced zones", fn("TRIM", "text; then LEN to prove the spaces are gone"),
                   [(f"the length of the raw {c} in {dr_ref(c, i)} after TRIM ('{DR[c][i]}')", f"=LEN(TRIM({dr_ref(c, i)}))",
                     len(" ".join(DR[c][i].split())), "int") for c, i in sp_rows]),
        "2.8.41": ("PROPER on badly-cased categories", fn("PROPER", "text"),
                   [(f"PROPER of the raw Category in {dr_ref('Category', i)} ('{DR.Category[i]}')", f"=PROPER({dr_ref('Category', i)})",
                     DR.Category[i].title(), "text") for i in lower_rows]),
        "2.8.42": ("UPPER for city codes", fn("UPPER", "text"),
                   stores_items("text", lambda sid: f"the city of {sid} in capitals", lambda sid: f"=UPPER({vl(sid, 3)})",
                                lambda sid: STI.City[sid].upper())),
        "2.8.43": ("LOWER for e-mail style names", fn("LOWER", "text"),
                   stores_items("text", lambda sid: f"the manager of {sid} in small letters", lambda sid: f"=LOWER({vl(sid, 8)})",
                                lambda sid: STI.Store_Manager[sid].lower())),
        "2.8.44": ("VALUE after removing ₦ and commas", fn("VALUE", 'SUBSTITUTE the ₦ and the commas away, then VALUE'),
                   [(f"the number inside the raw {c} text in {dr_ref(c, i)} ('{DR[c][i]}')",
                     f'=VALUE(SUBSTITUTE(SUBSTITUTE({dr_ref(c, i)},"₦",""),",",""))',
                     int(DR[c][i].replace("₦", "").replace(",", "")), N) for c, i in txt_num[:14]]),
        "2.8.45": ("TEXTBEFORE in Excel 2021: LEFT + FIND", fn("LEFT", 'LEFT(text, FIND(" - ",text)-1) = the text before " - "'),
                   stores_items("text", lambda sid: f"the text before ' - ' in the store name of {sid}",
                                lambda sid: f'=LEFT({vl(sid, 2)},FIND(" - ",{vl(sid, 2)})-1)', lambda sid: STI.Store_Name[sid].split(" - ")[0])),
        "2.8.46": ("TEXTAFTER in Excel 2021: MID + FIND", fn("MID", 'MID(text, FIND(" - ",text)+3, LEN(text)) = the text after " - "'),
                   stores_items("text", lambda sid: f"the text after ' - ' in the store name of {sid}",
                                lambda sid: f'=MID({vl(sid, 2)},FIND(" - ",{vl(sid, 2)})+3,LEN({vl(sid, 2)}))',
                                lambda sid: STI.Store_Name[sid].split(" - ")[1])),
        "2.8.47": ("date arithmetic with a fixed 'today'", fn("DATE", "DATE(2025,12,31) - opening date = days open (TODAY() works the same way)"),
                   stores_items("int", lambda sid: f"days {sid} had been open on 31 Dec 2025",
                                lambda sid: f"=DATE(2025,12,31)-{vl(sid, 6)}", lambda sid: int((eoy - STI.Opened[sid]).days))),
        "2.8.48": ("years open at a fixed date", fn("YEAR", "YEAR(fixed date) - YEAR(opening date) (NOW() works the same way)"),
                   stores_items("int", lambda sid: f"calendar years between the opening of {sid} and 2025",
                                lambda sid: f"=YEAR(DATE(2025,12,31))-YEAR({vl(sid, 6)})", lambda sid: 2025 - STI.Opened[sid].year)),
        "2.8.49": ("DATE in a criterion: lines per month", fn("COUNTIFS", 'DATE(year,month,1) builds each month edge: ">="&DATE(...)'),
                   month_items("tSM", "Order_Date", 2024, label="2024 lines")),
        "2.8.50": ("DATEDIF's idea with YEAR and MONTH: months between two dates", fn("YEAR", "(YEAR(end)-YEAR(start))*12 + MONTH(end) - MONTH(start)"),
                   stores_items("int", lambda sid: f"whole calendar months from the opening of {sid} to December 2025",
                                lambda sid: f"=(2025-YEAR({vl(sid, 6)}))*12+12-MONTH({vl(sid, 6)})",
                                lambda sid: (2025 - STI.Opened[sid].year) * 12 + 12 - STI.Opened[sid].month)),
        "2.8.51": ("EOMONTH as the month's last day", fn("EOMONTH", 'start_date, 0 = last day of that month: "<="&EOMONTH(...)'),
                   month_items("tSales25", "Order_Date", 2025, eom=True, label="FY2025 lines")),
        "2.8.52": ("a month's working total with EOMONTH", fn("SUMIFS", "the month runs from DATE(y,m,1) to EOMONTH(DATE(y,m,1),0)"),
                   month_items("tSales25", "Order_Date", 2025, "SUMIFS", "Sales", N, eom=True)),
        "2.8.53": ("admissions per month in 2023", fn("COUNTIFS", "two date edges on Admit_Date"),
                   month_items("tAdm23", "Admit_Date", 2023, eom=True, label="2023 admissions")),
        "2.8.54": ("VLOOKUP the floor area", fn("VLOOKUP", "lookup_value, tStores, 7 (Floor_Area_sqm), FALSE"),
                   stores_items("int", lambda sid: f"the floor area of {sid}", lambda sid: f"={vl(sid, 7)}",
                                lambda sid: int(STI.Floor_Area_sqm[sid]))),
        "2.8.55": ("the gap to target with two lookups", fn("VLOOKUP", "two lookups: Sales_2025 (10) minus Target_2025 (9)"),
                   stores_items(N, lambda sid: f"2025 sales minus target for {sid}", lambda sid: f"={vl(sid, 10)}-{vl(sid, 9)}",
                                lambda sid: int(STI.Sales_2025[sid] - STI.Target_2025[sid]))),
        "2.8.56": ("INDEX by position", fn("INDEX", "array = one column, row_num"),
                   [(f"the floor area of store number {n}", f"=INDEX(tStores[Floor_Area_sqm],{n})", int(ST.Floor_Area_sqm.iloc[n - 1]), "int")
                    for n in (2, 5, 8, 11, 3, 6, 9, 12)]),
        "2.8.57": ("MATCH a store's position", fn("MATCH", "lookup_value, lookup_array, 0 (exact)"),
                   [(f"the position of {s} in tStores[Store_Name]", f'=MATCH("{s}",tStores[Store_Name],0)', STORES.index(s) + 1, "int")
                    for s in STORES[6:] + STORES[:6]]),
        "2.8.59": ("UNIQUE's idea with MATCH: the first row of each store", fn("MATCH", "the first row where each item appears"),
                   [(f"the first row of tSM that belongs to {s}", f'=MATCH("{s}",tSM[Store_Name],0)', int(list(SM.Store_Name).index(s)) + 1,
                     "int") for s in STORES]),
        "2.8.60": ("SORT's idea with LARGE: the value at each rank", fn("LARGE", "array = tStores[Sales_2025], k = the rank"),
                   [(f"the store sales ranked {k}", f"=LARGE(tStores[Sales_2025],{k})", int(ST.Sales_2025.nlargest(k).iloc[-1]), N)
                    for k in range(1, 13)]),
        "2.8.61": ("SORTBY's idea with INDEX-MATCH: the store at each rank", fn("INDEX", "INDEX(names, MATCH(LARGE(sales,k), sales, 0))"),
                   [(f"the store ranked {k} by 2025 sales",
                     f"=INDEX(tStores[Store_Name],MATCH(LARGE(tStores[Sales_2025],{k}),tStores[Sales_2025],0))",
                     ST.sort_values("Sales_2025", ascending=False).Store_Name.iloc[k - 1], "text") for k in range(1, 13)]),
    }
    return I


def _rows(tag, title, steps, items):
    def f(m, k):
        X.rows(m, k, title, steps, items, nw=2)
    return f


for _tag, (_title, _steps, _items) in i28().items():
    EXTRAS[_tag] = _rows(_tag, _title, _steps, _items)
