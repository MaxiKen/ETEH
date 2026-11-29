"""Edition 4 · Week 2 · Module 2.8A: the 61 analytical functions, 1-30 (SUM … TEXTJOIN).

One mini-section per function: definition, a practical, a worked example on tSales25 / tStores / tDirty25, then
"same steps" questions with one thing changed (another category, zone, store, column or k). New functions shown in a worked
row before use: AVERAGEIFS, SUBTOTAL, MEDIAN, MODE.SNGL, LARGE, SMALL, ROUND, ROUNDUP, ROUNDDOWN, ABS, AND, OR, NOT, IFERROR,
CONCAT, TEXTJOIN. IFS is shown as code with a live nested-IF equivalent (both work in Excel 2019).
"""
from __future__ import annotations

import math

import pandas as pd

from v4w2k import CATS, DR, S25, ST, ZONES, N, blank, is_num, practical, xl_count, xl_counta
from t2common import serial

S = S25
STC = dict(zip(ST.columns, "ABCDEFGHIJ"))


def q(m, text, value, fx, fmt="int", data="tSales25", why=None, tol=None):
    m.num(text, value, why or (fx + "."), fmt=fmt, formula=fx, data=data, tol=tol)


def rnd(x, n=0):
    """Excel ROUND (half away from zero)."""
    f = 10 ** n
    return math.floor(abs(x) * f + 0.5) / f * (1 if x >= 0 else -1)


def rup(x, n=0):
    f = 10 ** n
    return math.ceil(abs(x) * f - 1e-9) / f * (1 if x >= 0 else -1)


def rdown(x, n=0):
    f = 10 ** n
    return math.floor(abs(x) * f + 1e-9) / f * (1 if x >= 0 else -1)


def m28a(m, k):
    tot = int(S.Sales.sum())

    # ------------------------------------------------------------------ 2.8.1 SUM
    m.sec("2.8.1", "SUM")
    m.say("=SUM(number1, [number2], …) adds numbers, ranges or table columns. Text and blanks are ignored. Totals are the first "
          "check on any dataset.")
    practical(m, "Total a column, then prove nothing was skipped", [
        "Click an empty cell › type =SUM(tSales25[ › pick Sales from the list › ] › ) › Enter.",
        "Check SUM saw every value: COUNT (numbers) must equal COUNTA (filled cells).",
        "If COUNT is below COUNTA, some values are text and SUM skipped them (worked example)."])
    m.worked([("FY2025 sales (a plain range: Data_Sales25 column P)", f"=SUM(Data_Sales25!P2:P{len(S) + 1})", tot, N,
               "=SUM(tSales25[Sales]) gives the same"),
              ("Numbers summed", "=COUNT(tSales25[Sales])", len(S), "int", ""),
              ("Dirty file: text Discounts SUM skipped", "=COUNTA(tDirty25[Discount])-COUNT(tDirty25[Discount])", xl_counta(DR.Discount) - xl_count(DR.Discount),
               "int", "SUM gives a wrong total without warning")],
             label="Worked example: SUM, then check")
    m.warn("SUM skips numbers stored as text without warning. If COUNT is below COUNTA, some values are text.")
    q(m, "Same steps on tStores: total Sales_2025 of the 12 stores.", int(ST.Sales_2025.sum()), "=SUM(tStores[Sales_2025])", N, "tStores")
    q(m, "Same steps on tZoneCat: total Office Supplies sales.", int(S[S.Category == "Office Supplies"].Sales.sum()),
      "=SUM(tZoneCat[Office Supplies])", N, "tZoneCat")
    q(m, "Same steps with two ranges: Sales plus Profit in one SUM.", int(S.Sales.sum() + S.Profit.sum()),
      "=SUM(tSales25[Sales],tSales25[Profit])", N)
    q(m, "Same steps on the dirty file: =SUM(tDirty25[Quantity]).", int(sum(v for v in DR.Quantity if is_num(v))), "=SUM(tDirty25[Quantity])",
      data="tDirty25")
    q(m, "Same steps on the pivoted table from 2.6.15: total Technology sales in tZoneCat.", int(S[S.Category == "Technology"].Sales.sum()),
      "=SUM(tZoneCat[Technology])", N, "tZoneCat")
    m.tf("SUM adds numbers stored as text.", False, "It skips them.")

    # ------------------------------------------------------------------ 2.8.2 SUMIF
    m.sec("2.8.2", "SUMIF")
    m.say("=SUMIF(range, criteria, [sum_range]) adds the cells in sum_range whose matching cell in range meets ONE condition. "
          "Criteria with an operator go in quotes: \"<0\", \">=0.3\". Without sum_range, range itself is added.")
    practical(m, "Sales of one category", [
        "Type =SUMIF( › range: tSales25[Category] › criteria: \"Technology\" › sum_range: tSales25[Sales] › ) › Enter.",
        "Without a sum_range, SUMIF adds the range itself: =SUMIF(tSales25[Profit],\"<0\") is the total of all losses.",
        "Both are in the worked example."])
    m.worked([("Technology sales", '=SUMIF(tSales25[Category],"Technology",tSales25[Sales])', int(S[S.Category == "Technology"].Sales.sum()), N, ""),
              ("Total of all losses", '=SUMIF(tSales25[Profit],"<0")', int(S[S.Profit < 0].Profit.sum()), N, "No sum_range")],
             label="Worked example: SUMIF")
    for cat in ["Furniture", "Office Supplies"]:
        q(m, f"Same steps: {cat} sales.", int(S[S.Category == cat].Sales.sum()), f'=SUMIF(tSales25[Category],"{cat}",tSales25[Sales])', N)
    q(m, "Same steps on another column: Lagos - Lekki profit.", int(S[S.Store_Name == "Lagos - Lekki"].Profit.sum()),
      '=SUMIF(tSales25[Store_Name],"Lagos - Lekki",tSales25[Profit])', N)
    q(m, "Same steps without sum_range: the total of all positive profits.", int(S[S.Profit > 0].Profit.sum()), '=SUMIF(tSales25[Profit],">0")', N)
    q(m, "Same steps: quantity sold in the Corporate segment.", int(S[S.Segment == "Corporate"].Quantity.sum()),
      '=SUMIF(tSales25[Segment],"Corporate",tSales25[Quantity])')
    q(m, "Same steps: Sales on lines with Sales of ₦1,000,000 or more (no sum_range).", int(S[S.Sales >= 1e6].Sales.sum()),
      '=SUMIF(tSales25[Sales],">=1000000")', N)

    # ------------------------------------------------------------------ 2.8.3 SUMIFS
    def sifs(cat, zone, col="Sales"):
        return int(S[(S.Category == cat) & (S.Zone == zone)][col].sum())
    m.sec("2.8.3", "SUMIFS")
    m.say("=SUMIFS(sum_range, criteria_range1, criteria1, [criteria_range2, criteria2], …) adds the cells that meet EVERY condition. "
          "The sum range comes FIRST, unlike SUMIF. All ranges must be the same size: table columns guarantee it.")
    practical(m, "Technology in the South-West", [
        "Type =SUMIFS(tSales25[Sales], then the first pair: tSales25[Category],\"Technology\".",
        "Add the second pair: tSales25[Zone],\"South-West\" › ) › Enter.",
        "Each extra pair narrows the result (worked example)."])
    m.worked([("Technology in the South-West", '=SUMIFS(tSales25[Sales],tSales25[Category],"Technology",tSales25[Zone],"South-West")',
               sifs("Technology", "South-West"), N, ""),
              ("…and only the Consumer segment", '=SUMIFS(tSales25[Sales],tSales25[Category],"Technology",tSales25[Zone],"South-West",'
               'tSales25[Segment],"Consumer")', int(S[(S.Category == "Technology") & (S.Zone == "South-West") & (S.Segment == "Consumer")].Sales.sum()),
               N, "Three conditions")],
             label="Worked example: SUMIFS")
    for cat, z in [("Furniture", "South-East"), ("Office Supplies", "North-Central")]:
        q(m, f"Same steps: {cat} sales in the {z}.", sifs(cat, z), f'=SUMIFS(tSales25[Sales],tSales25[Category],"{cat}",tSales25[Zone],"{z}")', N)
    q(m, "Same steps on Profit: Technology profit in the South-South.", sifs("Technology", "South-South", "Profit"),
      '=SUMIFS(tSales25[Profit],tSales25[Category],"Technology",tSales25[Zone],"South-South")', N)
    q(m, "Same steps with a number condition: Furniture sales on lines with Discount above 0.", int(S[(S.Category == "Furniture") & (S.Discount > 0)].Sales.sum()),
      '=SUMIFS(tSales25[Sales],tSales25[Category],"Furniture",tSales25[Discount],">0")', N)
    q(m, "Same steps with dates: Sales ordered in December 2025.", int(S[S.Order_Date.dt.month == 12].Sales.sum()),
      '=SUMIFS(tSales25[Sales],tSales25[Order_Date],">="&DATE(2025,12,1),tSales25[Order_Date],"<="&DATE(2025,12,31))', N)
    m.pick("Which argument comes first in SUMIFS?", ["sum_range", "criteria_range1", "criteria1"], "sum_range", "Unlike SUMIF.")

    # ------------------------------------------------------------------ 2.8.4 AVERAGE
    m.sec("2.8.4", "AVERAGE")
    m.say("=AVERAGE(number1, …) returns the arithmetic mean: the sum divided by the count of numbers. It is the typical value only "
          "when the data has no extreme values.")
    practical(m, "Average sales line, two ways", [
        "=AVERAGE(tSales25[Sales]).",
        "By hand: =SUM(tSales25[Sales])/COUNT(tSales25[Sales]). Both agree (worked example).",
        "Format both cells as ₦ with no decimals."])
    m.worked([("Average line", "=AVERAGE(tSales25[Sales])", S.Sales.mean(), N, ""),
              ("Same, by hand", "=SUM(tSales25[Sales])/COUNT(tSales25[Sales])", S.Sales.mean(), N, "")],
             label="Worked example: AVERAGE")
    m.warn(f"A few huge lines pull the average up: the median line is only ₦{S.Sales.median():,.0f} (2.8.12).")
    q(m, "Same steps: average Profit per line.", S.Profit.mean(), "=AVERAGE(tSales25[Profit])", N, tol=1)
    q(m, "Same steps: average Quantity per line.", S.Quantity.mean(), "=AVERAGE(tSales25[Quantity])", "dec2")
    q(m, "Same steps: average Discount.", S.Discount.mean(), "=AVERAGE(tSales25[Discount])", "pct")
    q(m, "Same steps on tStores: the average FY2025 target.", ST.Target_2025.mean(), "=AVERAGE(tStores[Target_2025])", N, "tStores", tol=1)
    q(m, "Same steps on tStores: the average floor area.", ST.Floor_Area_sqm.mean(), "=AVERAGE(tStores[Floor_Area_sqm])", "dec1",
      "tStores")

    # ------------------------------------------------------------------ 2.8.5 AVERAGEIFS
    def aif(**kw):
        x = S
        for c, v in kw.items():
            x = x[x[c] == v]
        return x
    m.sec("2.8.5", "AVERAGEIFS")
    m.say("=AVERAGEIFS(average_range, criteria_range1, criteria1, …) averages the cells that meet every condition. It returns "
          "#DIV/0! when nothing matches, so check the count with COUNTIFS.")
    x = aif(Segment="Corporate", Store_ID="ST01")
    practical(m, "Average Corporate line at Lagos - Ikeja", [
        "Type =AVERAGEIFS(tSales25[Sales], tSales25[Segment],\"Corporate\", tSales25[Store_ID],\"ST01\").",
        "Check how many lines were averaged with COUNTIFS on the same pairs.",
        "Both in the worked example."])
    m.worked([("Average Corporate line at Ikeja", '=AVERAGEIFS(tSales25[Sales],tSales25[Segment],"Corporate",tSales25[Store_ID],"ST01")',
               x.Sales.mean(), N, ""),
              ("Lines averaged", '=COUNTIFS(tSales25[Segment],"Corporate",tSales25[Store_ID],"ST01")', len(x), "int", "")],
             label="Worked example: AVERAGEIFS")
    for seg, sid in [("Consumer", "ST01"), ("Home Office", "ST04")]:
        x = aif(Segment=seg, Store_ID=sid)
        q(m, f"Same steps: average {seg} line at {sid}.", x.Sales.mean(),
          f'=AVERAGEIFS(tSales25[Sales],tSales25[Segment],"{seg}",tSales25[Store_ID],"{sid}")', N, tol=1)
    x = aif(Category="Technology", Zone="South-East")
    q(m, "Same steps on Profit: average Technology profit per line in the South-East.", x.Profit.mean(),
      '=AVERAGEIFS(tSales25[Profit],tSales25[Category],"Technology",tSales25[Zone],"South-East")', N, tol=1)
    x = aif(Ship_Mode="Same Day")
    q(m, "Same steps with one condition: average Quantity on Same Day lines.", x.Quantity.mean(),
      '=AVERAGEIFS(tSales25[Quantity],tSales25[Ship_Mode],"Same Day")', "dec2")
    q(m, "Same steps with a number condition: average Sales on lines with Discount of 0.5 or more.", S[S.Discount >= 0.5].Sales.mean(),
      '=AVERAGEIFS(tSales25[Sales],tSales25[Discount],">=0.5")', N, tol=1)
    m.mc("AVERAGEIFS finds no matching rows. What does it return?", ["0", "#DIV/0!", "#N/A", "Blank"], "B", "Nothing to divide by.")

    # ------------------------------------------------------------------ 2.8.6 COUNT
    m.sec("2.8.6", "COUNT")
    m.say("=COUNT(value1, …) counts cells that contain NUMBERS (dates are numbers too). It checks that a numeric column really holds "
          "numbers: a column of numbers-as-text counts as 0.")
    practical(m, "Test the numeric columns", [
        "=COUNT(tSales25[Quantity]) on the clean table: every line.",
        "=COUNT(tDirty25[Sales]) on the dirty file: the text Sales are not counted.",
        "Compare each with the number of lines (worked example)."])
    m.worked([("Numeric Quantity cells, clean table", "=COUNT(tSales25[Quantity])", len(S), "int", ""),
              ("Numeric Sales cells, dirty file", "=COUNT(tDirty25[Sales])", xl_count(DR.Sales), "int", "Text Sales not counted")],
             label="Worked example: COUNT")
    q(m, "Same steps: numeric Row_ID cells in the dirty file.", xl_count(DR.Row_ID), "=COUNT(tDirty25[Row_ID])", data="tDirty25")
    q(m, "Same steps on dates: real dates in tDirty25[Ship_Date].", xl_count(DR.Ship_Date), "=COUNT(tDirty25[Ship_Date])", data="tDirty25")
    q(m, "Same steps on text: =COUNT(tSales25[Customer_Name]).", 0, "=COUNT(tSales25[Customer_Name])", why="Names are text: 0.")
    q(m, "Same steps on tStores: =COUNT(tStores[Opened]).", 12, "=COUNT(tStores[Opened])", data="tStores", why="Dates are numbers.")
    m.tf("COUNT counts dates.", True, "Dates are numbers.")

    # ------------------------------------------------------------------ 2.8.7 COUNTA
    m.sec("2.8.7", "COUNTA")
    m.say("=COUNTA(value1, …) counts cells that are NOT empty, whatever they contain. Use it to count records: rows with an ID, "
          "responses, entries. A formula that returns \"\" looks empty but COUNTA counts it.")
    practical(m, "Count records and distinct orders", [
        "=COUNTA(tSales25[Order_ID]): one per sales line.",
        "Distinct orders: Excel 365 has =COUNTA(UNIQUE(tSales25[Order_ID])). In Excel 2019 copy Order_ID to a new sheet › Data › "
        "Remove Duplicates and read the count.",
        "Worked example below."])
    m.worked([("Sales lines", "=COUNTA(tSales25[Order_ID])", len(S), "int", ""),
              ("Distinct orders (Excel 365)", "=COUNTA(UNIQUE(tSales25[Order_ID]))", S.Order_ID.nunique(), "int", "2019: Remove Duplicates")],
             label="Worked example: COUNTA")
    q(m, "Same steps: filled Customer_Name cells in the dirty file.", xl_counta(DR.Customer_Name), "=COUNTA(tDirty25[Customer_Name])",
      data="tDirty25")
    q(m, "Same steps: filled Note cells in tDeliv25.", xl_counta(__import__("v4w2k").DL.Note), "=COUNTA(tDeliv25[Note])", data="tDeliv25")
    q(m, "Same steps: filled Store_Manager cells in tStores.", 12, "=COUNTA(tStores[Store_Manager])", data="tStores")
    m.num("Same steps with Remove Duplicates: how many distinct products (Product_ID) were sold in FY2025?", int(S.Product_ID.nunique()),
          "Copy Product_ID › Remove Duplicates (365: =COUNTA(UNIQUE(tSales25[Product_ID]))).", data="tSales25")
    m.num("Same steps: how many distinct Sub_Category values?", int(S.Sub_Category.nunique()), "Remove Duplicates on a copy.", data="tSales25")

    # ------------------------------------------------------------------ 2.8.8 COUNTBLANK
    m.sec("2.8.8", "COUNTBLANK")
    m.say("=COUNTBLANK(range) counts empty cells, including cells with formulas that return \"\". It measures missing values "
          "before cleaning. Subtract the blank ROWS first, or you overstate the missing values.")
    practical(m, "Missing Discount values on real lines", [
        "=COUNTBLANK(tDirty25[Discount]) counts every empty Discount cell.",
        "The 15 blank spacer rows are empty in every column: subtract COUNTBLANK of a key column.",
        "Worked example below."])
    m.worked([("Empty Discount cells", "=COUNTBLANK(tDirty25[Discount])", sum(blank(v) for v in DR.Discount), "int", ""),
              ("Real lines missing Discount", "=COUNTBLANK(tDirty25[Discount])-COUNTBLANK(tDirty25[Row_ID])",
               sum(blank(v) for v in DR.Discount) - 15, "int", "")],
             label="Worked example: COUNTBLANK")
    for col in ["Sales", "Customer_ID"]:
        q(m, f"Same steps: real lines missing {col}.", sum(blank(v) for v in DR[col]) - 15,
          f"=COUNTBLANK(tDirty25[{col}])-COUNTBLANK(tDirty25[Row_ID])", data="tDirty25")
    q(m, "Same steps on tDeliv25: empty Note cells.", sum(blank(v) for v in __import__("v4w2k").DL.Note), "=COUNTBLANK(tDeliv25[Note])",
      data="tDeliv25")
    q(m, "Same steps on tAdm23: empty Discharge_Date cells.", int(__import__("v4w2k").A.Discharge_Date.isna().sum()),
      "=COUNTBLANK(tAdm23[Discharge_Date])", data="tAdm23")

    # ------------------------------------------------------------------ 2.8.9 COUNTIF
    m.sec("2.8.9", "COUNTIF")
    m.say("=COUNTIF(range, criteria) counts the cells in range that meet ONE condition. Text criteria are not case-sensitive, and "
          "wildcards work: \"*chair*\". Divide by ROWS to get a share.")
    nl = int((S.Profit < 0).sum())
    practical(m, "How many lines lose money, and what share is that?", [
        "=COUNTIF(tSales25[Profit],\"<0\").",
        "Share of lines: divide by ROWS(tSales25) and format as %.",
        "Wildcards: \"*chair*\" counts product names containing 'chair' (worked example)."])
    m.worked([("Loss-making lines", '=COUNTIF(tSales25[Profit],"<0")', nl, "int", ""),
              ("Share of lines", '=COUNTIF(tSales25[Profit],"<0")/ROWS(tSales25)', nl / len(S), "pct", ""),
              ("Product names containing 'chair'", '=COUNTIF(tSales25[Product_Name],"*chair*")',
               int(S.Product_Name.str.lower().str.contains("chair").sum()), "int", "Wildcard")],
             label="Worked example: COUNTIF")
    q(m, "Same steps: share of lines with a Discount above 0.", (S.Discount > 0).mean(), '=COUNTIF(tSales25[Discount],">0")/ROWS(tSales25)', "pct")
    q(m, "Same steps with a wildcard: product names containing 'phone'.", int(S.Product_Name.str.lower().str.contains("phone").sum()),
      '=COUNTIF(tSales25[Product_Name],"*phone*")')
    q(m, "Same steps: lines in the Home Office segment.", int((S.Segment == "Home Office").sum()), '=COUNTIF(tSales25[Segment],"Home Office")')
    q(m, "Same steps: share of lines shipped Same Day.", (S.Ship_Mode == "Same Day").mean(), '=COUNTIF(tSales25[Ship_Mode],"Same Day")/ROWS(tSales25)',
      "pct")
    q(m, "Same steps on tStores: stores with a target of ₦60,000,000 or more.", int((ST.Target_2025 >= 60e6).sum()),
      '=COUNTIF(tStores[Target_2025],">=60000000")', data="tStores")

    # ------------------------------------------------------------------ 2.8.10 COUNTIFS
    m.sec("2.8.10", "COUNTIFS")
    m.say("=COUNTIFS(criteria_range1, criteria1, [criteria_range2, criteria2], …) counts rows meeting EVERY condition (AND). For "
          "OR, add two COUNTIFS.")
    practical(m, "Loss-making Furniture lines at high discounts", [
        "=COUNTIFS(tSales25[Category],\"Furniture\",tSales25[Profit],\"<0\").",
        "Add a third pair: tSales25[Discount],\">=0.3\".",
        "OR: Furniture OR Technology losses = one COUNTIFS for each, added (worked example)."])
    def cfs(cat, extra=None):
        x = S[(S.Category == cat) & (S.Profit < 0)]
        return int(len(x if extra is None else x[extra(x)]))
    m.worked([("Loss-making Furniture lines", '=COUNTIFS(tSales25[Category],"Furniture",tSales25[Profit],"<0")', cfs("Furniture"), "int", ""),
              ("…at 30% discount or more", '=COUNTIFS(tSales25[Category],"Furniture",tSales25[Profit],"<0",tSales25[Discount],">=0.3")',
               cfs("Furniture", lambda x: x.Discount >= 0.3), "int", ""),
              ("Furniture OR Technology losses", '=COUNTIFS(tSales25[Category],"Furniture",tSales25[Profit],"<0")+COUNTIFS(tSales25[Category],'
               '"Technology",tSales25[Profit],"<0")', cfs("Furniture") + cfs("Technology"), "int", "OR = add")],
             label="Worked example: COUNTIFS")
    q(m, "Same steps: loss-making Technology lines at 30% discount or more.", cfs("Technology", lambda x: x.Discount >= 0.3),
      '=COUNTIFS(tSales25[Category],"Technology",tSales25[Profit],"<0",tSales25[Discount],">=0.3")')
    q(m, "Same steps: Corporate lines at Lagos - Ikeja.", int(((S.Segment == "Corporate") & (S.Store_Name == "Lagos - Ikeja")).sum()),
      '=COUNTIFS(tSales25[Segment],"Corporate",tSales25[Store_Name],"Lagos - Ikeja")')
    q(m, "Same steps: Office Supplies lines in the South-West with Quantity of 5 or more.",
      int(((S.Category == "Office Supplies") & (S.Zone == "South-West") & (S.Quantity >= 5)).sum()),
      '=COUNTIFS(tSales25[Category],"Office Supplies",tSales25[Zone],"South-West",tSales25[Quantity],">=5")')
    q(m, "Same steps with OR: lines shipped First Class OR Same Day.", int(S.Ship_Mode.isin(["First Class", "Same Day"]).sum()),
      '=COUNTIFS(tSales25[Ship_Mode],"First Class")+COUNTIFS(tSales25[Ship_Mode],"Same Day")')
    q(m, "Same steps with dates: lines ordered in the first quarter (January to March 2025).", int((S.Order_Date.dt.month <= 3).sum()),
      '=COUNTIFS(tSales25[Order_Date],">="&DATE(2025,1,1),tSales25[Order_Date],"<"&DATE(2025,4,1))')
    m.tf("COUNTIFS joins its conditions with OR.", False, "AND: every condition must hold.")

    # ------------------------------------------------------------------ 2.8.11 SUBTOTAL
    m.sec("2.8.11", "SUBTOTAL")
    m.say("=SUBTOTAL(function_num, ref1, …) aggregates only the VISIBLE rows when function_num is 101-111 (109 = SUM, 103 = COUNTA, "
          "101 = AVERAGE). Totals that follow a filter; the table Total Row uses it. SUM ignores the filter.")
    sw = int(S[S.Zone == "South-West"].Sales.sum())
    practical(m, "A total that follows the filter", [
        "Go to Data_Sales25. In an empty cell to the right type =SUBTOTAL(109,tSales25[Sales]) and, beside it, =SUM(tSales25[Sales]).",
        "Filter Zone = South-West. SUBTOTAL drops to the South-West total; SUM does not move.",
        "Clear the filter. SUMIF gives the same South-West figure without filtering (worked example)."])
    m.worked([("SUBTOTAL 109, no filter", "=SUBTOTAL(109,tSales25[Sales])", tot, N, "Whole year"),
              ("Same, filter Zone = South-West", "(read with the filter on)", sw, N, "Visible rows only"),
              ("The same figure without a filter", '=SUMIF(tSales25[Zone],"South-West",tSales25[Sales])', sw, N, "")],
             label="Worked example: SUBTOTAL follows the filter")
    for z in ["South-East"]:
        m.num(f"Same steps: filter Zone = {z}. What does SUBTOTAL(109,…) show?", int(S[S.Zone == z].Sales.sum()),
              f"The visible rows only; check with SUMIF on \"{z}\".", fmt="naira", formula=f'=SUMIF(tSales25[Zone],"{z}",tSales25[Sales])',
              data="tSales25")
    m.num("Same steps on Profit: filter Zone = North-Central. What does =SUBTOTAL(109,tSales25[Profit]) show?",
          int(S[S.Zone == "North-Central"].Profit.sum()), "Visible rows only.", fmt="naira",
          formula='=SUMIF(tSales25[Zone],"North-Central",tSales25[Profit])', data="tSales25")
    m.num("Same steps with 103 (COUNTA): filter Category = Technology. What does =SUBTOTAL(103,tSales25[Order_ID]) show?",
          int((S.Category == "Technology").sum()), "Visible lines.", formula='=COUNTIFS(tSales25[Category],"Technology")', data="tSales25")
    m.num("Same steps with 101 (AVERAGE): no filter. =SUBTOTAL(101,tSales25[Quantity]).", S.Quantity.mean(), "Same as AVERAGE.",
          fmt="dec2", formula="=SUBTOTAL(101,tSales25[Quantity])", data="tSales25")
    m.pick("Which function_num sums only visible rows?", ["109", "9", "101", "103"], "109", "101-111 ignore hidden rows.")
    m.tf("SUM follows a filter.", False, "SUM always adds every row.")

    # ------------------------------------------------------------------ 2.8.12 MEDIAN
    m.sec("2.8.12", "MEDIAN")
    m.say("=MEDIAN(number1, …) returns the MIDDLE value when the numbers are sorted. It is the typical value when a few extremes "
          "distort the average. A median far below the average means a few very large values: report both.")
    practical(m, "Median against average", [
        "=MEDIAN(tSales25[Sales]) and =AVERAGE(tSales25[Sales]) side by side.",
        "The median is a quarter of the average: a few huge lines drag the average up.",
        "Worked example below."])
    m.worked([("Middle line", "=MEDIAN(tSales25[Sales])", S.Sales.median(), N, ""),
              ("Average line minus the middle line", "=AVERAGE(tSales25[Sales])-MEDIAN(tSales25[Sales])", S.Sales.mean() - S.Sales.median(), N,
               "Skewed")],
             label="Worked example: MEDIAN")
    q(m, "Same steps: median Profit per line.", S.Profit.median(), "=MEDIAN(tSales25[Profit])", N, tol=1)
    q(m, "Same steps: median Quantity.", S.Quantity.median(), "=MEDIAN(tSales25[Quantity])", "dec1")
    q(m, "Same steps on tStores: the median target.", ST.Target_2025.median(), "=MEDIAN(tStores[Target_2025])", N, "tStores", tol=1)
    q(m, "Same steps on tAdm23: the median bill.", __import__("v4w2k").A.Bill_Amount_NGN.median(), "=MEDIAN(tAdm23[Bill_Amount_NGN])", N,
      "tAdm23", tol=1)
    m.mc("The median is far below the average. What does that tell you?", ["The data is wrong", "A few very large values pull the average up",
                                                                           "Most values are large", "Nothing"], "B", "Skewed data.")

    # ------------------------------------------------------------------ 2.8.13 MODE.SNGL
    vc = S.Quantity.value_counts()
    m.sec("2.8.13", "MODE.SNGL")
    m.say("=MODE.SNGL(number1, …) returns the MOST FREQUENT value (MODE.MULT returns all ties). It works on numbers only and returns "
          "#N/A when no value repeats.")
    practical(m, "The most common quantity", [
        "=MODE.SNGL(tSales25[Quantity]).",
        "Check: COUNTIF that value, then COUNTIF the runner-up.",
        "Worked example below."])
    m.worked([("Most common quantity", "=MODE.SNGL(tSales25[Quantity])", int(vc.index[0]), "int", ""),
              ("Lines with that quantity", f"=COUNTIF(tSales25[Quantity],{int(vc.index[0])})", int(vc.iloc[0]), "int", "")],
             label="Worked example: MODE.SNGL")
    q(m, "Same steps: lines with the runner-up quantity 3.", int(vc[3]), "=COUNTIF(tSales25[Quantity],3)")
    dm = S.Discount.mode()[0]
    q(m, "Same steps on Discount: the most common discount.", float(dm), "=MODE.SNGL(tSales25[Discount])", "pct0")
    q(m, "Same steps on tAdm23: the most common LOS_Days.", int(__import__("v4w2k").A.LOS_Days.mode()[0]), "=MODE.SNGL(tAdm23[LOS_Days])",
      data="tAdm23")
    q(m, "Same steps on tAdm23: the most common Age.", int(__import__("v4w2k").A.Age.mode()[0]), "=MODE.SNGL(tAdm23[Age])", data="tAdm23")
    m.tf("MODE.SNGL works on text such as Category.", False, "Numbers only.")

    # ------------------------------------------------------------------ 2.8.14 MAX
    top = S.loc[S.Sales.idxmax()]
    m.sec("2.8.14", "MAX")
    m.say("=MAX(number1, …) returns the largest number: the largest sale, the latest date, the highest score. Check the maximum is "
          "genuine: keying errors show up here first.")
    practical(m, "Largest sale and latest date", [
        "=MAX(tSales25[Sales]); then filter Sales to that value to see what it was.",
        f"It is a {top.Product_Name} at {top.Store_Name}: genuine.",
        "=MAX(tSales25[Order_Date]) formatted as a date gives the latest order (worked example)."])
    m.worked([("Largest line", "=MAX(tSales25[Sales])", int(S.Sales.max()), N, top.Product_Name[:30]),
              ("Latest order date", "=MAX(tSales25[Order_Date])", serial(S.Order_Date.max()), "date", "")],
             label="Worked example: MAX")
    q(m, "Same steps: the largest single profit.", int(S.Profit.max()), "=MAX(tSales25[Profit])", N)
    q(m, "Same steps: the largest quantity on one line.", int(S.Quantity.max()), "=MAX(tSales25[Quantity])")
    q(m, "Same steps: the latest ship date.", serial(S.Ship_Date.max()), "=MAX(tSales25[Ship_Date])", "date")
    q(m, "Same steps on tStores: the most recent store opening.", serial(ST.Opened.max()), "=MAX(tStores[Opened])", "date", "tStores")
    q(m, "Same steps on tDeliv25: the largest Cost_NGN. Why is it so big?", int(max(v for v in __import__("v4w2k").DL.Cost_NGN if is_num(v))), "=MAX(tDeliv25[Cost_NGN])",
      N, "tDeliv25", why="A TOTAL row (2.5.14): clean the data before trusting MAX.")

    # ------------------------------------------------------------------ 2.8.15 MIN
    low = S.loc[S.Profit.idxmin()]
    m.sec("2.8.15", "MIN")
    m.say("=MIN(number1, …) returns the smallest number: the worst loss, the earliest date.")
    practical(m, "Worst loss and first order", [
        "=MIN(tSales25[Profit]): the worst single loss.",
        f"Filter Profit to it: a {low.Product_Name[:40]} at {low.Store_Name}, sold at {low.Discount:.0%} discount.",
        "=MIN(tSales25[Order_Date]) gives the first order (worked example)."])
    m.worked([("Worst single loss", "=MIN(tSales25[Profit])", int(S.Profit.min()), N, ""),
              ("First order date", "=MIN(tSales25[Order_Date])", serial(S.Order_Date.min()), "date", "")],
             label="Worked example: MIN")
    q(m, "Same steps: the smallest sale.", int(S.Sales.min()), "=MIN(tSales25[Sales])", N)
    q(m, "Same steps: the first ship date.", serial(S.Ship_Date.min()), "=MIN(tSales25[Ship_Date])", "date")
    q(m, "Same steps on tStores: the oldest store opening.", serial(ST.Opened.min()), "=MIN(tStores[Opened])", "date", "tStores")
    q(m, "Same steps on tStores: the smallest floor area.", int(ST.Floor_Area_sqm.min()), "=MIN(tStores[Floor_Area_sqm])", data="tStores")
    q(m, "Same steps on tAdm23: the youngest patient's age.", int(__import__("v4w2k").A.Age.min()), "=MIN(tAdm23[Age])", data="tAdm23")

    # ------------------------------------------------------------------ 2.8.16 LARGE
    ls = S.Sales.sort_values(ascending=False).tolist()
    m.sec("2.8.16", "LARGE")
    m.say("=LARGE(array, k) returns the k-th largest value: top-N lists. Put k (1, 2, 3) in cells and refer to them, so the list "
          "extends by filling down.")
    practical(m, "A top-3 sales list", [
        "Type 1, 2, 3 in three cells going down (say K2:K4).",
        "Beside 1: =LARGE(tSales25[Sales],K2) › fill down.",
        "LARGE(…,1) equals MAX (worked example)."])
    m.worked([(f"Rank {i}", f"=LARGE(tSales25[Sales],{i})", int(ls[i - 1]), N, "") for i in (1, 2, 3)], label="Worked example: LARGE")
    for i in (4, 5, 10):
        q(m, f"Same steps: the rank {i} sale.", int(ls[i - 1]), f"=LARGE(tSales25[Sales],{i})", N)
    pr = S.Profit.sort_values(ascending=False).tolist()
    q(m, "Same steps on Profit: the 2nd largest profit.", int(pr[1]), "=LARGE(tSales25[Profit],2)", N)
    q(m, "Same steps on tStores: the 3rd largest target.", int(ST.Target_2025.sort_values(ascending=False).iloc[2]), "=LARGE(tStores[Target_2025],3)",
      N, "tStores")

    # ------------------------------------------------------------------ 2.8.17 SMALL
    sp = S.Profit.sort_values().tolist()
    m.sec("2.8.17", "SMALL")
    m.say("=SMALL(array, k) returns the k-th smallest value: bottom-N lists, worst losses, fastest times. Blanks and text are ignored; "
          "zeros are not.")
    practical(m, "The three worst losses", [
        "Use the same 1, 2, 3 cells as for LARGE.",
        "=SMALL(tSales25[Profit],K2) › fill down.",
        "SMALL(…,1) equals MIN (worked example)."])
    m.worked([(f"Rank {i}", f"=SMALL(tSales25[Profit],{i})", int(sp[i - 1]), N, "") for i in (1, 2, 3)], label="Worked example: SMALL")
    for i in (4, 5):
        q(m, f"Same steps: the rank {i} worst loss.", int(sp[i - 1]), f"=SMALL(tSales25[Profit],{i})", N)
    ss = S.Sales.sort_values().tolist()
    q(m, "Same steps on Sales: the 2nd smallest sale.", int(ss[1]), "=SMALL(tSales25[Sales],2)", N)
    q(m, "Same steps on tStores: the 2nd smallest floor area.", int(ST.Floor_Area_sqm.sort_values().iloc[1]), "=SMALL(tStores[Floor_Area_sqm],2)",
      data="tStores")
    q(m, "Same steps on tStores: the smallest Sales_2025.", int(ST.Sales_2025.min()), "=SMALL(tStores[Sales_2025],1)", N, "tStores")

    # ------------------------------------------------------------------ 2.8.18 ROUND
    av = S.Sales.mean()
    m.sec("2.8.18", "ROUND")
    m.say("=ROUND(number, num_digits) rounds to num_digits decimal places; a NEGATIVE num_digits rounds to tens, hundreds, thousands. "
          "It changes the value itself; format buttons only change what you see.")
    practical(m, "Round the average sale", [
        "=AVERAGE(tSales25[Sales]) shows decimals.",
        "=ROUND(AVERAGE(tSales25[Sales]),0): whole naira. =ROUND(…,-3): nearest ₦1,000.",
        "Worked example below."])
    m.worked([("Unrounded", "=AVERAGE(tSales25[Sales])", av, "dec2", ""),
              ("Whole naira", "=ROUND(AVERAGE(tSales25[Sales]),0)", rnd(av), N, ""),
              ("Nearest ₦1,000", "=ROUND(AVERAGE(tSales25[Sales]),-3)", rnd(av, -3), N, "")],
             label="Worked example: ROUND")
    ap = S.Profit.mean()
    q(m, "Same steps: average Profit rounded to whole naira.", rnd(ap), "=ROUND(AVERAGE(tSales25[Profit]),0)", N)
    q(m, "Same steps: average Profit rounded to the nearest ₦100.", rnd(ap, -2), "=ROUND(AVERAGE(tSales25[Profit]),-2)", N)
    q(m, "Same steps: average Quantity rounded to 1 decimal place.", rnd(S.Quantity.mean(), 1), "=ROUND(AVERAGE(tSales25[Quantity]),1)", "dec1")
    q(m, "Same steps: total Sales rounded to the nearest million.", rnd(tot, -6), "=ROUND(SUM(tSales25[Sales]),-6)", N)
    m.tf("Formatting a cell to 0 decimals changes the value used in calculations.", False, "Only ROUND changes the value.")

    # ------------------------------------------------------------------ 2.8.19 ROUNDUP
    tu = int(S[S.Category == "Technology"].Quantity.sum())
    m.sec("2.8.19", "ROUNDUP")
    m.say("=ROUNDUP(number, num_digits) rounds AWAY from zero. Use it for anything you cannot have part of: cartons, buses, staff.")
    practical(m, "Cartons of 12 for the Technology units", [
        "=SUMIFS(tSales25[Quantity],tSales25[Category],\"Technology\") gives the units.",
        "Divide by 12: 196.92 cartons. You cannot ship 0.92 of a carton.",
        "=ROUNDUP(units/12,0) (worked example)."])
    m.worked([("Technology units", '=SUMIFS(tSales25[Quantity],tSales25[Category],"Technology")', tu, "int", ""),
              ("Cartons of 12", '=ROUNDUP(SUMIFS(tSales25[Quantity],tSales25[Category],"Technology")/12,0)', rup(tu / 12), "int", "")],
             label="Worked example: ROUNDUP")
    for cat, size in [("Furniture", 8), ("Office Supplies", 24)]:
        u = int(S[S.Category == cat].Quantity.sum())
        q(m, f"Same steps: cartons of {size} for the {cat} units.", rup(u / size),
          f'=ROUNDUP(SUMIFS(tSales25[Quantity],tSales25[Category],"{cat}")/{size},0)')
    q(m, "Same steps: buses of 18 seats for 250 staff.", rup(250 / 18), "=ROUNDUP(250/18,0)", data=None)
    q(m, "Same steps: average Sales rounded UP to the next ₦1,000.", rup(av, -3), "=ROUNDUP(AVERAGE(tSales25[Sales]),-3)", N)

    # ------------------------------------------------------------------ 2.8.20 ROUNDDOWN
    mg = S.Profit.sum() / S.Sales.sum()
    m.sec("2.8.20", "ROUNDDOWN")
    m.say("=ROUNDDOWN(number, num_digits) rounds TOWARDS zero. Use it for cautious figures that must never be overstated.")
    practical(m, "A cautious margin", [
        "Margin = SUM(Profit) / SUM(Sales).",
        "=ROUNDDOWN(margin,3) keeps 3 decimals and never rounds up.",
        "Worked example below."])
    m.worked([("Exact margin", "=SUM(tSales25[Profit])/SUM(tSales25[Sales])", mg, "dec2", f"{mg:.5f}"),
              ("Never rounds up", "=ROUNDDOWN(SUM(tSales25[Profit])/SUM(tSales25[Sales]),3)", rdown(mg, 3), "dec2", ""),
              ("Whole units only", "=ROUNDDOWN(19.99,0)", 19, "int", "")],
             label="Worked example: ROUNDDOWN")
    tm = S[S.Category == "Technology"]
    q(m, "Same steps: Technology margin rounded DOWN to 3 decimals.", rdown(tm.Profit.sum() / tm.Sales.sum(), 3),
      '=ROUNDDOWN(SUMIF(tSales25[Category],"Technology",tSales25[Profit])/SUMIF(tSales25[Category],"Technology",tSales25[Sales]),3)', "dec2",
      tol=0.0005)
    q(m, "Same steps: full cartons of 12 from 2,363 units (ROUNDDOWN).", rdown(2363 / 12), "=ROUNDDOWN(2363/12,0)", data=None)
    q(m, "Same steps: average Sales rounded DOWN to the ₦1,000 below.", rdown(av, -3), "=ROUNDDOWN(AVERAGE(tSales25[Sales]),-3)", N)
    q(m, "ROUNDDOWN on a negative: =ROUNDDOWN(-7.8,0).", -7, "=ROUNDDOWN(-7.8,0)", data=None, why="Towards zero: −7.")

    # ------------------------------------------------------------------ 2.8.21 ABS
    m.sec("2.8.21", "ABS")
    m.say("=ABS(number) returns the number without its sign: the SIZE of a difference, whatever its direction. Keep the sign for "
          "direction: over or under target matters.")
    practical(m, "Size of the worst loss, and of a target gap", [
        "=ABS(MIN(tSales25[Profit])): the worst loss as a positive amount.",
        "Ikeja's gap to target: Sales_2025 − Target_2025 (Data_Stores row 2). ABS gives its size.",
        "Worked example below."])
    gap = int(ST.Sales_2025[2] - ST.Target_2025[2])
    m.worked([("Worst loss as a positive amount", "=ABS(MIN(tSales25[Profit]))", abs(int(S.Profit.min())), N, ""),
              ("Ibadan: sales minus target", f"=Data_Stores!{STC['Sales_2025']}4-Data_Stores!{STC['Target_2025']}4", gap, N, "Under target"),
              ("Size of the gap", f"=ABS(Data_Stores!{STC['Sales_2025']}4-Data_Stores!{STC['Target_2025']}4)", abs(gap), N, "")],
             label="Worked example: ABS")
    for r in [8, 13, 3]:
        g_ = int(ST.Sales_2025[r - 2] - ST.Target_2025[r - 2])
        q(m, f"Same steps: size of the gap for {ST.Store_Name[r - 2]} (Data_Stores row {r}).", abs(g_),
          f"=ABS(Data_Stores!{STC['Sales_2025']}{r}-Data_Stores!{STC['Target_2025']}{r})", N, "tStores")
    q(m, "Same steps: the 2nd worst loss as a positive amount.", abs(int(sp[1])), "=ABS(SMALL(tSales25[Profit],2))", N)

    # ------------------------------------------------------------------ 2.8.22 IF
    tgt = int(ST.Target_2025.sum())
    m.sec("2.8.22", "IF")
    m.say("=IF(logical_test, value_if_true, [value_if_false]) returns one value if a test is TRUE and another if FALSE. Text "
          "results need quotes; numbers and cell references do not.")
    practical(m, "Did the chain meet its target?", [
        "Actual =SUM(tSales25[Sales]); target =SUM(tStores[Target_2025]).",
        "=IF(actual>=target,\"Met\",\"Missed\").",
        f"Per store: =IF(Data_Stores!{STC['Sales_2025']}2>=Data_Stores!{STC['Target_2025']}2,\"Met\",\"Missed\") (worked example)."])
    m.worked([("Chain verdict", '=IF(SUM(tSales25[Sales])>=SUM(tStores[Target_2025]),"Met","Missed")', "Met" if tot >= tgt else "Missed", "gen",
               f"₦{tot:,} vs ₦{tgt:,}"),
              ("Ikeja verdict", f'=IF(Data_Stores!{STC["Sales_2025"]}2>=Data_Stores!{STC["Target_2025"]}2,"Met","Missed")',
               "Met" if ST.Sales_2025[0] >= ST.Target_2025[0] else "Missed", "gen", "")],
             label="Worked example: IF")
    for r in [4, 6, 11, 12]:
        i = r - 2
        m.pick(f"Same steps for {ST.Store_Name[i]} (Data_Stores row {r}): Met or Missed?", ["Met", "Missed"],
               "Met" if ST.Sales_2025[i] >= ST.Target_2025[i] else "Missed", f"₦{ST.Sales_2025[i]:,} vs ₦{ST.Target_2025[i]:,}.", data="tStores")
    q(m, "Same steps with a number result: a ₦500,000 bonus if Ikeja met its target, else 0.",
      500000 if ST.Sales_2025[0] >= ST.Target_2025[0] else 0,
      f"=IF(Data_Stores!{STC['Sales_2025']}2>=Data_Stores!{STC['Target_2025']}2,500000,0)", N, "tStores")
    m.tf("In IF, the text \"Met\" needs quotes.", True, "Text results need quotes.")

    # ------------------------------------------------------------------ 2.8.23 IFS
    def bandm(x):
        return "Strong" if x >= 0.15 else ("Healthy" if x >= 0.08 else "Weak")
    zm = S.groupby("Zone").apply(lambda x: x.Profit.sum() / x.Sales.sum())
    m.sec("2.8.23", "IFS")
    m.say("=IFS(test1, value1, [test2, value2], …) returns the value for the FIRST TRUE test: several bands without nested IFs. "
          "Test the highest band first and end with TRUE as the catch-all, or no match gives #N/A. IFS works in Excel 2019; the "
          "same bands can be written as nested IFs, which work in every version.")
    m.code('=IFS(B2>=0.15, "Strong", B2>=0.08, "Healthy", TRUE, "Weak")\n'
           '=IF(B2>=0.15, "Strong", IF(B2>=0.08, "Healthy", "Weak"))          // the same, as nested IFs',
           "Margin bands: IFS and its nested-IF twin")
    practical(m, "Band the chain margin", [
        "In a cell (say B2) type the chain margin: =SUM(tSales25[Profit])/SUM(tSales25[Sales]).",
        "Beside it type the IFS (or the nested IF) from the code box, pointing at B2.",
        "First TRUE test wins: 12.7% fails ≥15%, passes ≥8% → Healthy (worked example)."])
    m.worked([("Chain margin", "=SUM(tSales25[Profit])/SUM(tSales25[Sales])", mg, "pct", ""),
              ("Band (nested IF, live)", '=IF(SUM(tSales25[Profit])/SUM(tSales25[Sales])>=0.15,"Strong",IF(SUM(tSales25[Profit])/SUM(tSales25[Sales])>=0.08,'
               '"Healthy","Weak"))', bandm(mg), "gen", "IFS gives the same")],
             label="Worked example: margin bands")
    for z in ["South-West", "North-Central", "South-East"]:
        m.pick(f"Same steps for the {z} zone (margin {zm[z]:.1%}): which band?", ["Strong", "Healthy", "Weak"], bandm(zm[z]),
               f"{zm[z]:.1%}.", data="tSales25")
    q(m, "Same steps: the South-South margin to band (Profit ÷ Sales for the zone).", zm["South-South"],
      '=SUMIF(tSales25[Zone],"South-South",tSales25[Profit])/SUMIF(tSales25[Zone],"South-South",tSales25[Sales])', "pct")
    m.mc("An IFS has no TRUE catch-all and no test matches. Result?", ["0", "Blank", "#N/A", "FALSE"], "C", "End with TRUE.")

    # ------------------------------------------------------------------ 2.8.24 AND
    def att(i):
        return ST.Sales_2025[i] / ST.Target_2025[i]
    smg = S.groupby("Store_ID").apply(lambda x: x.Profit.sum() / x.Sales.sum())
    m.sec("2.8.24", "AND")
    m.say("=AND(logical1, [logical2], …) returns TRUE only if EVERY test is TRUE. Inside IF: =IF(AND(…),\"Bonus\",\"\"). AND alone "
          "only returns TRUE or FALSE.")
    practical(m, "Bonus test for Ikeja: target met AND margin above 10%", [
        f"Test 1: Data_Stores!{STC['Sales_2025']}2>=Data_Stores!{STC['Target_2025']}2.",
        "Test 2: Ikeja's margin = SUMIF Profit ÷ SUMIF Sales for ST01, > 0.1.",
        "=AND(test1,test2) (worked example)."])
    t1 = f"Data_Stores!{STC['Sales_2025']}2>=Data_Stores!{STC['Target_2025']}2"
    t2 = 'SUMIF(tSales25[Store_ID],"ST01",tSales25[Profit])/SUMIF(tSales25[Store_ID],"ST01",tSales25[Sales])>0.1'
    m.worked([("Ikeja margin", '=SUMIF(tSales25[Store_ID],"ST01",tSales25[Profit])/SUMIF(tSales25[Store_ID],"ST01",tSales25[Sales])', smg["ST01"], "pct", ""),
              ("Both met?", f"=AND({t1},{t2})", "TRUE" if att(0) >= 1 and smg["ST01"] > 0.1 else "FALSE", "gen", "")],
             label="Worked example: AND")
    for i in [1, 4, 8]:
        sid = ST.Store_ID[i]
        res = att(i) >= 1 and smg[sid] > 0.1
        m.pick(f"Same steps for {ST.Store_Name[i]} ({sid}, Data_Stores row {i + 2}): target met AND margin above 10%?", ["TRUE", "FALSE"],
               "TRUE" if res else "FALSE", f"Attainment {att(i):.1%}, margin {smg[sid]:.1%}.", data="tStores")
    m.num("How many of the 12 stores met their target? Add a Met column with IF to tStores, then count it.",
          int((ST.Sales_2025 >= ST.Target_2025).sum()), "Compare each row.", data="tStores")
    m.tf("AND returns TRUE if any one test is TRUE.", False, "All must be TRUE.")

    # ------------------------------------------------------------------ 2.8.25 OR
    m.sec("2.8.25", "OR")
    m.say("=OR(logical1, [logical2], …) returns TRUE if AT LEAST ONE test is TRUE: any one condition is enough.")
    practical(m, "Review test for Owerri: attainment below 85% OR margin below 5%", [
        f"Test 1: Data_Stores!{STC['Sales_2025']}13/Data_Stores!{STC['Target_2025']}13<0.85.",
        "Test 2: Owerri's margin (ST12) < 0.05.",
        "=OR(test1,test2) (worked example)."])
    o1 = f"Data_Stores!{STC['Sales_2025']}13/Data_Stores!{STC['Target_2025']}13<0.85"
    o2 = 'SUMIF(tSales25[Store_ID],"ST12",tSales25[Profit])/SUMIF(tSales25[Store_ID],"ST12",tSales25[Sales])<0.05'
    m.worked([("Owerri attainment", f"=Data_Stores!{STC['Sales_2025']}13/Data_Stores!{STC['Target_2025']}13", att(11), "pct", ""),
              ("Review the store?", f"=OR({o1},{o2})", "TRUE" if att(11) < 0.85 or smg["ST12"] < 0.05 else "FALSE", "gen",
               f"margin {smg['ST12']:.1%}")],
             label="Worked example: OR")
    for i in [2, 6, 10]:
        sid = ST.Store_ID[i]
        res = att(i) < 0.85 or smg[sid] < 0.05
        m.pick(f"Same steps for {ST.Store_Name[i]} ({sid}, row {i + 2}): review?", ["TRUE", "FALSE"], "TRUE" if res else "FALSE",
               f"Attainment {att(i):.1%}, margin {smg[sid]:.1%}.", data="tStores")
    q(m, f"Same steps: attainment of {ST.Store_Name[6]} (row 8).", att(6), f"=Data_Stores!{STC['Sales_2025']}8/Data_Stores!{STC['Target_2025']}8",
      "pct", "tStores")
    m.tf("OR returns TRUE when at least one test is TRUE.", True, "Any one is enough.")

    # ------------------------------------------------------------------ 2.8.26 NOT
    m.sec("2.8.26", "NOT")
    m.say("=NOT(logical) reverses TRUE and FALSE. Use it for tests that read more naturally the other way round.")
    practical(m, "Are there any losses?", [
        "'No losses' is the test COUNTIF(tSales25[Profit],\"<0\")=0: FALSE (620 losses).",
        "=NOT(…) turns it round: TRUE, losses exist.",
        "Worked example below."])
    m.worked([("'No losses'", '=COUNTIF(tSales25[Profit],"<0")=0', "FALSE", "gen", ""),
              ("Losses exist", '=NOT(COUNTIF(tSales25[Profit],"<0")=0)', "TRUE", "gen", "")],
             label="Worked example: NOT")
    for txt, fx, res in [("any Same Day lines exist", '=NOT(COUNTIF(tSales25[Ship_Mode],"Same Day")=0)', True),
                         ("any lines with Quantity above 20 exist", '=NOT(COUNTIF(tSales25[Quantity],">20")=0)', bool((S.Quantity > 20).any())),
                         ("any store is in the North-West zone", '=NOT(COUNTIF(tStores[Zone],"North-West")=0)', False)]:
        m.pick(f"Same steps: test whether {txt}. What does {fx} return?", ["TRUE", "FALSE"], "TRUE" if res else "FALSE",
               "NOT reverses the '=0' test.", data="tSales25" if "tSales" in fx else "tStores")
    m.pick(f"What does =NOT(Data_Stores!{STC['Sales_2025']}2>=Data_Stores!{STC['Target_2025']}2) return for Ikeja?", ["TRUE", "FALSE"],
           "FALSE" if ST.Sales_2025[0] >= ST.Target_2025[0] else "TRUE", "Ikeja met its target, so NOT gives FALSE.", data="tStores")

    # ------------------------------------------------------------------ 2.8.27 IFERROR
    m.sec("2.8.27", "IFERROR")
    m.say("=IFERROR(value, value_if_error) returns value_if_error if value is any error; otherwise value. It replaces an EXPECTED "
          "error with a message, but hides every error, including typing mistakes.")
    practical(m, "Margin of a store that does not exist", [
        "Margin for ST13: SUMIFS Profit ÷ SUMIFS Sales gives 0 ÷ 0 = #DIV/0!.",
        "Wrap it: =IFERROR(…,\"No sales\").",
        "For a real store IFERROR passes the number through (worked example)."])
    fx13 = '=IFERROR(SUMIFS(tSales25[Profit],tSales25[Store_ID],"ST13")/SUMIFS(tSales25[Sales],tSales25[Store_ID],"ST13"),"No sales")'
    m.worked([("ST13 margin, wrapped", fx13, "No sales", "gen", "Would be #DIV/0!"),
              ("ST01 margin, wrapped", '=IFERROR(SUMIFS(tSales25[Profit],tSales25[Store_ID],"ST01")/SUMIFS(tSales25[Sales],tSales25[Store_ID],"ST01"),'
               '"No sales")', smg["ST01"], "pct", "Number passes through")],
             label="Worked example: IFERROR")
    for sid in ["ST05", "ST09"]:
        q(m, f"Same steps for {sid}: the wrapped margin.", smg[sid],
          f'=IFERROR(SUMIFS(tSales25[Profit],tSales25[Store_ID],"{sid}")/SUMIFS(tSales25[Sales],tSales25[Store_ID],"{sid}"),"No sales")', "pct")
    m.short("Same steps for ST5 (the orphan code from 2.5.18): what does the wrapped margin show?", "No sales", "No lines: 0 ÷ 0.")
    q(m, "Same steps: average Sales of the North-West zone, wrapped with IFERROR(…,0).", 0,
      '=IFERROR(AVERAGEIFS(tSales25[Sales],tSales25[Zone],"North-West"),0)', why="No such zone: the error becomes 0.")
    m.tf("IFERROR hides only #DIV/0! errors.", False, "It hides every error.")

    # ------------------------------------------------------------------ 2.8.28 TEXT
    m.sec("2.8.28", "TEXT")
    m.say("=TEXT(value, format_text) turns a number or date into TEXT with a number format, for numbers inside sentences and labels. "
          "The result is text: it cannot be summed, so keep the number in its own cell.")
    practical(m, "A live headline", [
        "=TEXT(SUM(tSales25[Sales]),\"#,##0\") gives 733,215,255 as text.",
        "Join it into a sentence with &: =\"FY2025 sales: N\"&TEXT(…,\"#,##0\").",
        "Dates: =TEXT(DATE(2025,12,31),\"dd mmm yyyy\") (worked example)."])
    m.worked([("Headline", '="FY2025 sales: N"&TEXT(SUM(tSales25[Sales]),"#,##0")', f"FY2025 sales: N{tot:,}", "gen", "Updates live"),
              ("Date as text", '=TEXT(DATE(2025,12,31),"dd mmm yyyy")', "31 Dec 2025", "gen", "")],
             label="Worked example: TEXT")
    m.short('Same steps: what does =TEXT(DATE(2025,6,1),"dd mmm yyyy") return?', "01 Jun 2025", "dd = two-digit day.")
    m.short('Same steps with another format: what does =TEXT(DATE(2025,6,1),"mmmm") return?', "June", "mmmm = full month name.")
    m.short(f'Same steps: what does ="Profit: N"&TEXT(SUM(tSales25[Profit]),"#,##0") return?', f"Profit: N{int(S.Profit.sum()):,}",
            "Live headline.", data="tSales25")
    m.short('What does =TEXT(0.1274,"0.0%") return?', "12.7%", "Percent with one decimal.")
    m.tf("The result of TEXT can be added with SUM.", False, "It is text.")

    # ------------------------------------------------------------------ 2.8.29 CONCAT
    m.sec("2.8.29", "CONCAT")
    m.say("=CONCAT(text1, [text2], …) joins text items; the & operator does the same. It has no separator argument: use TEXTJOIN "
          "for lists.")
    practical(m, "A store label", [
        "On Data_Stores: =CONCAT(B2,\" (\",A2,\")\") gives 'Lagos - Ikeja (ST01)'.",
        "The same with &: =B2&\" (\"&A2&\")\".",
        "Worked example below."])
    m.worked([("Store label", '=CONCAT(Data_Stores!B2," (",Data_Stores!A2,")")', f"{ST.Store_Name[0]} ({ST.Store_ID[0]})", "gen", ""),
              ("Manager and store", '=CONCAT(Data_Stores!H2," runs ",Data_Stores!B2)', f"{ST.Store_Manager[0]} runs {ST.Store_Name[0]}", "gen", "")],
             label="Worked example: CONCAT")
    for r in [5, 10]:
        i = r - 2
        m.short(f'Same steps on row {r}: what does =CONCAT(Data_Stores!B{r}," (",Data_Stores!A{r},")") return?',
                f"{ST.Store_Name[i]} ({ST.Store_ID[i]})", "Name (ID).", data="tStores")
    m.short('Same steps: what does =CONCAT(Data_Stores!C7,", ",Data_Stores!D7) return?', f"{ST.City[5]}, {ST.State[5]}", "City, State.",
            data="tStores")
    m.short('Same steps: what does =CONCAT(Data_Stores!H13," runs ",Data_Stores!B13) return?', f"{ST.Store_Manager[11]} runs {ST.Store_Name[11]}",
            "Manager runs store.", data="tStores")

    # ------------------------------------------------------------------ 2.8.30 TEXTJOIN
    se = ", ".join(ST[ST.Zone == "South-East"].Store_Name)
    m.sec("2.8.30", "TEXTJOIN")
    m.say("=TEXTJOIN(delimiter, ignore_empty, text1, …) joins text with a separator, optionally skipping blanks: a list in one cell. "
          "In Excel 365 it is often combined with FILTER; in Excel 2019 point it at the range directly.")
    practical(m, "List the South-East stores in one cell", [
        "On Data_Stores the South-East stores are rows 11 to 13 (sort by Zone first if needed).",
        "=TEXTJOIN(\", \",TRUE,Data_Stores!B11:B13).",
        "Excel 365 version that picks the rows itself: =TEXTJOIN(\", \",TRUE,FILTER(tStores[Store_Name],tStores[Zone]=\"South-East\")) (shown, not live)."])
    m.worked([("South-East stores", '=TEXTJOIN(", ",TRUE,Data_Stores!B11:B13)', se, "gen", ""),
              ("The same in Excel 365", '=TEXTJOIN(", ",TRUE,FILTER(tStores[Store_Name],tStores[Zone]="South-East"))', se, "gen", "")],
             label="Worked example: TEXTJOIN")
    m.short("Same steps: =TEXTJOIN(\", \",TRUE,Data_Stores!B2:B4). What does it return (the South-West stores)?",
            ", ".join(ST.Store_Name[0:3]), "Rows 2-4.", data="tStores")
    m.short("Same steps with another separator: =TEXTJOIN(\" / \",TRUE,Data_Stores!A8:A10).", " / ".join(ST.Store_ID[6:9]),
            "The North-Central IDs.", data="tStores")
    m.short("Same steps on cities: =TEXTJOIN(\", \",TRUE,Data_Stores!C5:C7).", ", ".join(ST.City[3:6]), "South-South cities.", data="tStores")
    m.pick("Which argument tells TEXTJOIN to skip blank cells?", ["ignore_empty = TRUE", "delimiter", "text1"], "ignore_empty = TRUE",
           "The second argument.")
