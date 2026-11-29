"""Edition 4 · Week 2 · Modules 2.6 (Cleaning and Transforming in Power Query) and 2.7 (Excel vs Power Query Cleaning).

Students do every transform in the Power Query Editor on SuperMart_Sales_2025_DIRTY.csv (Module_2.6_Files) and check the
result in the workbook with an Excel formula on tDirty25 / tSales25. New functions, each first shown in a worked row:
COLUMNS, COUNTIFS, SUMIFS, FIND, ROW, MAXIFS, MINIFS. The M code of every step is shown with m.code.
"""
from __future__ import annotations

import re

import pandas as pd

from v4w2k import (CATS, DR, S25, ST, ZONES, N, blank, countif_eq, countif_wild, facts, is_num, practical, xl_count, xl_counta)
from t2common import M_DIRTY, serial

SC = dict(zip(S25.columns, "ABCDEFGHIJKLMNOPQRS"))
DC = dict(zip(DR.columns, "ABCDEFGHIJKLMNOPQRSTU"))
STC = dict(zip(ST.columns, "ABCDEFGHIJ"))


def s(col, row):
    return f"Data_Sales25!{SC[col]}{row}"


def sv(col, row):
    return S25[col].iloc[row - 2]


def d(col, row):
    return f"Data_Dirty25!{DC[col]}{row}"


def dv(col, row):
    return DR[col][row - 2]


def band(x):
    return "None" if x == 0 else ("1-20%" if x <= 0.2 else "Above 20%")


def m26(m, k):
    S = S25
    assert list(S.sort_values(["Order_Date", "Row_ID"]).Row_ID) == list(S.Row_ID), "tSales25 must be in date order"
    # ------------------------------------------------------------------ 2.6.1
    m.sec("2.6.1", "Removing Rows and Columns")
    m.say("Remove what you do not need EARLY: every later step then runs on less data. Home › Remove Columns drops the selected "
          "columns; Choose Columns / Remove Other Columns keeps only the ones you pick; Home › Remove Rows removes top, bottom, "
          "alternate or error rows. COLUMNS(table) counts the columns of a table, as ROWS counts its rows.")
    practical(m, "Remove the empty Column1", [
        "Data › From Text/CSV › Module_2.6_Files › SuperMart_Sales_2025_DIRTY.csv › Transform Data. After each step below, "
        "check the result in this workbook: tDirty25 is the same file as Excel opens it, tSales25 is what the query must produce.",
        "In the Power Query Editor click the Column1 header (it is empty: the profile shows 100% empty).",
        "Home › Remove Columns. A step 'Removed Columns' appears in Applied Steps; the status bar says 20 COLUMNS.",
        "Check in Excel: the raw table has one column more than the result (worked example)."])
    m.code('    #"Removed Columns" = Table.RemoveColumns(#"Promoted Headers", {"Column1"})', "The step Power Query writes")
    m.worked([("Columns in the raw file", "=COLUMNS(tDirty25)", DR.shape[1], "int", "Including the empty Column1"),
              ("Columns after removing Column1", "=COLUMNS(tDirty25)-1", DR.shape[1] - 1, "int", "")],
             label="Worked example: COLUMNS before and after")
    m.warn("Prefer Remove Other Columns: new columns added to the source later are then ignored instead of loaded.")
    m.num("Same steps: how many columns does the clean table tSales25 have?", S.shape[1], "=COLUMNS(tSales25).",
          formula="=COLUMNS(tSales25)", data="tSales25")
    m.num("Same steps: how many columns does tAdm23 have?", 14, "=COLUMNS(tAdm23).", formula="=COLUMNS(tAdm23)", data="tAdm23")
    m.num("Same steps: how many columns does tStores have?", ST.shape[1], "=COLUMNS(tStores).", formula="=COLUMNS(tStores)",
          data="tStores")
    m.num("You keep only Order_ID, Order_Date, Store_Name, Sales and Profit with Choose Columns. How many columns are removed "
          "from the 20?", 15, "20 − 5.", formula="=20-5")
    m.pick("Which command keeps only the selected columns?", ["Remove Other Columns", "Remove Columns", "Remove Rows", "Keep Errors"],
           "Remove Other Columns", "Home › Remove Columns ▾ › Remove Other Columns.")
    m.pick("Which command removes the first 3 rows of a report export?", ["Remove Rows › Remove Top Rows", "Remove Columns",
                                                                         "Keep Rows › Keep Top Rows", "Reverse Rows"],
           "Remove Rows › Remove Top Rows", "Remove Top Rows: 3.")
    m.tf("Removing columns early makes every later step faster.", True, "Less data for every step.")

    # ------------------------------------------------------------------ 2.6.2
    nb = len(DR) - 15
    m.sec("2.6.2", "Removing Blank Rows")
    m.say("Home › Remove Rows › Remove Blank Rows deletes rows where EVERY value is empty or null. Rows with only some empty cells "
          "stay (they are real records with missing values).")
    m.grid(["Stage", "Rows"], [["After Promoted Headers", f"{len(DR):,}"], ["After Remove Blank Rows", f"{nb:,}"], ["Rows removed", 15]],
           spans=[8, 4], label="SuperMart_Sales_2025_DIRTY.csv")
    practical(m, "Remove the 15 blank rows", [
        "Home › Remove Rows › Remove Blank Rows.",
        "The status bar row count falls from 3,387 to 3,372 (turn on Column profiling based on entire data set to see all rows).",
        "Check in Excel: rows minus the rows whose Order_ID is empty (worked example)."])
    m.code('    #"Removed Blank Rows" = Table.SelectRows(#"Removed Columns",\n'
           '        each not List.IsEmpty(List.RemoveMatchingItems(Record.FieldValues(_), {"", null})))', "The step Excel writes")
    m.worked([("Rows left after Remove Blank Rows", "=ROWS(tDirty25)-COUNTBLANK(tDirty25[Order_ID])", nb, "int", "3,387 − 15")],
             label="Worked example: check the row count")
    m.num("Same steps with another key column: =ROWS(tDirty25)-COUNTBLANK(tDirty25[Store_ID]).", len(DR) - sum(blank(v) for v in DR.Store_ID),
          "Same answer: Store_ID is never empty on a real line.", formula="=ROWS(tDirty25)-COUNTBLANK(tDirty25[Store_ID])",
          data="tDirty25")
    m.num("Why not Quantity? Type =ROWS(tDirty25)-COUNTBLANK(tDirty25[Quantity]).", len(DR) - sum(blank(v) for v in DR.Quantity),
          "31 fewer: real lines with a missing quantity would be lost. Remove Blank Rows only drops FULLY empty rows.",
          formula="=ROWS(tDirty25)-COUNTBLANK(tDirty25[Quantity])", data="tDirty25")
    m.num("Same steps on tAdm23: rows minus empty Episode_ID cells.", 12626, "=ROWS(tAdm23)-COUNTBLANK(tAdm23[Episode_ID]): no blanks.",
          formula="=ROWS(tAdm23)-COUNTBLANK(tAdm23[Episode_ID])", data="tAdm23")
    m.yn("A row has a blank Quantity but every other cell filled. Does Remove Blank Rows delete it?", "No",
         "Only rows where every value is empty.")
    m.tf("Remove Blank Rows is found under Home › Remove Rows.", True, "Remove Rows ▾ › Remove Blank Rows.")

    # ------------------------------------------------------------------ 2.6.3
    orders = S.Order_ID.nunique()
    m.sec("2.6.3", "Removing Duplicate Records")
    m.say("Home › Remove Rows › Remove Duplicates keeps the first row for each combination of the SELECTED columns: the columns "
          "you select are the key. Select ALL columns (Ctrl+A in the preview) to remove exact copies only. Unlike Excel, Power "
          "Query treats 'abc' and 'ABC' as different.")
    m.grid(["Key selected", "Rows left", "Correct?"], [["All columns (exact copies)", f"{len(S):,}", "Yes: matches the POS control"],
                                                      ["Order_ID only", f"{orders:,}", f"No: {len(S) - orders:,} real lines lost"]],
           spans=[5, 3, 4], label="3,372 rows after removing blanks: which key?")
    practical(m, "Remove exact copies", [
        "Click any cell of the preview › Ctrl+A selects every column.",
        "Home › Remove Rows › Remove Duplicates. Status bar: 3,312 ROWS.",
        "Check against the clean table: =ROWS(tSales25) (worked example). One order has several lines, so Order_ID is NOT a key."])
    m.code('    #"Removed Duplicates" = Table.Distinct(#"Removed Blank Rows")            // all columns = exact copies\n'
           '    // WRONG key:  Table.Distinct(#"Removed Blank Rows", {"Order_ID"})  keeps one line per order', "Right and wrong key")
    m.worked([("Rows after Remove Duplicates (all columns)", "(status bar)", len(S), "int", "3,312 ROWS"),
              ("Does the clean table match the POS control of 3,312?", "=ROWS(tSales25)=3312", "TRUE", "gen", ""),
              ("Rows if the key were Order_ID only (Excel 365)", "=ROWS(UNIQUE(tSales25[Order_ID]))", orders, "int",
               "2019: Remove Duplicates on a copy of Order_ID")],
             label="Worked example: the key decides the result")
    m.num("With Order_ID as the key, how many real lines would be lost? Subtract the two worked results.", len(S) - orders,
          "3,312 − 1,687.", formula=f"=3312-{orders}")
    m.num("Same steps with Customer_ID as the key (copy Customer_ID to a new sheet › Data › Remove Duplicates): how many rows remain?",
          int(S.Customer_ID.nunique()), "One row per customer: the right key for a customer list.", data="tSales25")
    m.num("Same steps with Store_ID as the key: how many rows remain?", int(S.Store_ID.nunique()), "One per store.", data="tSales25")
    m.yn("Does Power Query treat 'Lagos - Ikeja' and 'LAGOS - IKEJA' as duplicates?", "No", "Power Query compares case-sensitively.")
    m.mc("What decides which rows count as duplicates?", ["The first column", "The columns you select (the key)", "The row colour",
                                                           "The sort order"], "B", "The selected columns are the key.")

    # ------------------------------------------------------------------ 2.6.4
    loss = S[S.Profit < 0]
    m.sec("2.6.4", "Filtering Rows")
    m.say("Filtering in Power Query REMOVES the rows from the result; it does not just hide them. Use Number / Text / Date "
          "Filters for rules: ticking values in the list hard-codes them. In Excel, COUNTIFS(range1, criteria1, range2, "
          "criteria2, …) counts rows that meet ALL conditions; SUMIFS(sum range, range1, criteria1, …) adds them.")
    practical(m, "Keep only the loss-making lines", [
        "Click the Profit filter arrow › Number Filters › Less Than… › 0 › OK.",
        "Status bar: 620 ROWS. The step is Table.SelectRows(…, each [Profit] < 0).",
        "Check in Excel with COUNTIFS and SUMIFS on tSales25 (worked example)."])
    m.code('    Losses = Table.SelectRows(#"Removed Duplicates", each [Profit] < 0)', "The filter step")
    m.worked([("Loss-making lines", '=COUNTIFS(tSales25[Profit],"<0")', len(loss), "int", ""),
              ("Sales on those lines", '=SUMIFS(tSales25[Sales],tSales25[Profit],"<0")', int(loss.Sales.sum()), N, ""),
              ("Loss-making Technology lines (two conditions)", '=COUNTIFS(tSales25[Profit],"<0",tSales25[Category],"Technology")',
               int((loss.Category == "Technology").sum()), "int", "")],
             label="Worked example: COUNTIFS and SUMIFS check the filter")
    m.warn("Filtering by ticking values from the list hard-codes those values. Use Number or Text Filters for rules.")
    m.num("Same steps with SUMIFS: the total loss (Profit) on the loss-making lines.", int(loss.Profit.sum()),
          '=SUMIFS(tSales25[Profit],tSales25[Profit],"<0").', fmt="naira", formula='=SUMIFS(tSales25[Profit],tSales25[Profit],"<0")',
          data="tSales25")
    for cat in ["Furniture", "Office Supplies"]:
        m.num(f"Same steps: loss-making {cat} lines.", int((loss.Category == cat).sum()),
              f'=COUNTIFS(tSales25[Profit],"<0",tSales25[Category],"{cat}").',
              formula=f'=COUNTIFS(tSales25[Profit],"<0",tSales25[Category],"{cat}")', data="tSales25")
    m.num('Filter Discount greater than or equal to 0.5 instead: how many lines? Type =COUNTIFS(tSales25[Discount],">=0.5").',
          int((S.Discount >= 0.5).sum()), "Number Filters › Greater Than Or Equal To.", formula='=COUNTIFS(tSales25[Discount],">=0.5")',
          data="tSales25")
    m.num("Filter Zone = South-East AND Profit < 0: how many lines?", int(((S.Zone == "South-East") & (S.Profit < 0)).sum()),
          '=COUNTIFS(tSales25[Zone],"South-East",tSales25[Profit],"<0").',
          formula='=COUNTIFS(tSales25[Zone],"South-East",tSales25[Profit],"<0")', data="tSales25")
    m.num("Sales of Lagos - Ikeja lines with Discount 0. Use SUMIFS with two conditions.",
          int(S[(S.Store_Name == "Lagos - Ikeja") & (S.Discount == 0)].Sales.sum()),
          '=SUMIFS(tSales25[Sales],tSales25[Store_Name],"Lagos - Ikeja",tSales25[Discount],0).', fmt="naira",
          formula='=SUMIFS(tSales25[Sales],tSales25[Store_Name],"Lagos - Ikeja",tSales25[Discount],0)', data="tSales25")
    m.tf("A filter in Power Query only hides rows, like an Excel filter.", False, "It removes them from the result.")

    # ------------------------------------------------------------------ 2.6.5
    cc = {k2: v for k2, v in __import__("w2_fx").DF["cat_counts"].items() if k2}
    m.sec("2.6.5", "Replacing Values")
    m.say("Transform › Replace Values swaps one value for another in the selected columns. It is CASE-SENSITIVE: FURNITURE and "
          "furniture need separate steps. Advanced options › Match entire cell contents stops partial matches. For many variants "
          "a mapping table (2.5.8) is better. Replacing with null empties the cell.")
    m.grid(["Column", "Find", "Replace with", "Cells"], [["Category", "Furnitre", "Furniture", cc["Furnitre"]],
                                                         ["Category", "FURNITURE", "Furniture", cc["FURNITURE"]],
                                                         ["Customer_Name", "N/A", "null", countif_eq(DR.Customer_Name, "N/A")]],
           spans=[3, 3, 3, 3], label="Replacements in the dirty sales file")
    practical(m, "Replace a misspelling and a placeholder", [
        "Select Category › Transform › Replace Values › Value To Find: Furnitre › Replace With: Furniture › Advanced: tick Match "
        "entire cell contents › OK.",
        "Before replacing, see how many cells will change: Category ▾ shows each spelling; View › Column distribution shows counts.",
        "Select Customer_Name › Replace Values › Find: N/A › Replace With: null.",
        "Check in Excel: COUNTIF counts the N/A cells; after the step there are none (worked example)."])
    m.code('    Furnitre = Table.ReplaceValue(Losses, "Furnitre", "Furniture", Replacer.ReplaceValue, {"Category"}),\n'
           '    NA       = Table.ReplaceValue(Furnitre, "N/A", null, Replacer.ReplaceValue, {"Customer_Name"})', "Two replace steps")
    m.worked([("What COUNTIF says for FURNITURE", '=COUNTIF(tDirty25[Category],"FURNITURE")', countif_eq(DR.Category, "FURNITURE"),
               "int", f"COUNTIF ignores case; Power Query changes only the {cc['FURNITURE']} in capitals"),
              ("N/A placeholders to replace with null", '=COUNTIF(tDirty25[Customer_Name],"N/A")', countif_eq(DR.Customer_Name, "N/A"),
               "int", "")],
             label="Worked example: count what the step will change")
    for v in ["furniture", "Tech", "office supplies"]:
        m.num(f"Power Query replaces case-sensitively. How many cells does a Replace Values step for '{v}' (exact case) change? "
              "Read it from the column distribution.", cc[v], "COUNTIF cannot tell case apart; Power Query can.", data="tDirty25")
    m.num("COUNTIF ignores case. What does =COUNTIF(tDirty25[Category],\"technology\") return?", countif_eq(DR.Category, "technology"),
          "Technology + technology: case-insensitive.", formula='=COUNTIF(tDirty25[Category],"technology")', data="tDirty25")
    m.num("How many Replace Values steps would you need to fix every wrong Category spelling one by one?", 9,
          "Nine non-standard spellings (2.5.8): that is why a mapping table is better.")
    m.tf("Replace Values in Power Query treats FURNITURE and furniture as the same.", False, "It is case-sensitive.")
    m.pick("What value makes a cell empty in Power Query?", ["null", "0", "\"\"", "N/A"], "null", "null = no value.")

    # ------------------------------------------------------------------ 2.6.6
    sl = [(i + 2, v) for i, v in enumerate(DR.Order_Date) if isinstance(v, str) and re.match(r"\d\d/\d\d/\d{4}$", v)]
    err = [(r, v) for r, v in sl if int(v[:2]) > 12]
    wrong = [(r, v) for r, v in sl if int(v[:2]) <= 12 and v[:2] != v[3:5]]
    m.sec("2.6.6", "Changing Data Types with Locale")
    m.say("Change Type › Using Locale converts text to a type using another region's rules: dates in dd/mm/yyyy order, or numbers "
          "with a comma as the decimal mark. The same text 03/04/2025 is 3 April in Nigeria and the UK, and 4 March in the USA. "
          "Tell Power Query which.")
    m.grid(["Locale used", "Errors", "Silently wrong", "Correct"], [["English (United States)", len(err), len(wrong), len(sl) - len(err) - len(wrong)],
                                                                   ["English (United Kingdom)", 0, 0, len(sl)]],
           spans=[5, 2, 3, 2], label=f"{len(sl)} Order_Date values written dd/mm/yyyy")
    practical(m, "Type the dates with the right locale", [
        "Right-click Order_Date › Change Type › Using Locale… › Data Type: Date › Locale: English (United Kingdom) › OK.",
        "Column quality must show 0% Error. With English (United States), 14/05/2025 is an Error (no month 14).",
        "Worse: 05/03/2025 is read as 3 May: no error, just a wrong date.",
        "Read each date the UK way with DATE + LEFT/MID/RIGHT (2.5.9); work out the US reading by swapping (worked example)."])
    m.code('    Typed = Table.TransformColumnTypes(NA, {{"Order_Date", type date}}, "en-GB")', "Change Type › Using Locale")
    r1, v1 = wrong[0]
    m.worked([(f"UK reading of {v1} ({d('Order_Date', r1)})", f"=DATE(RIGHT({d('Order_Date', r1)},4),MID({d('Order_Date', r1)},4,2),LEFT({d('Order_Date', r1)},2))",
               serial(pd.Timestamp(int(v1[6:]), int(v1[3:5]), int(v1[:2]))), "date", "Correct"),
              ("US reading of the same text", f"=DATE(RIGHT({d('Order_Date', r1)},4),LEFT({d('Order_Date', r1)},2),MID({d('Order_Date', r1)},4,2))",
               serial(pd.Timestamp(int(v1[6:]), int(v1[:2]), int(v1[3:5]))), "date", "Silently wrong")],
             label="Worked example: same text, two locales")
    m.warn(f"The {len(wrong)} silently wrong dates raise no error. Only the right locale prevents them.")
    for r, v in wrong[1:3]:
        m.num(f"Same steps: the wrong US-style reading of {v} in {d('Order_Date', r)}.", serial(pd.Timestamp(int(v[6:]), int(v[:2]), int(v[3:5]))),
              "Month and day swapped.", fmt="date",
              formula=f"=DATE(RIGHT({d('Order_Date', r)},4),LEFT({d('Order_Date', r)},2),MID({d('Order_Date', r)},4,2))", data="tDirty25")
    for r, v in err[:2]:
        m.pick(f"With English (United States), what happens to {v} ({d('Order_Date', r)})?", ["Error", "Wrong date", "Correct date"],
               "Error", f"There is no month {v[:2]}.", data="tDirty25")
    m.pick(f"With English (United States), what happens to {wrong[3][1]}?", ["Error", "Wrong date", "Correct date"], "Wrong date",
           "Day and month are swapped silently.")
    m.pick("Which locale reads 01/05/2025 as 1 May 2025?", ["English (United Kingdom)", "English (United States)"],
           "English (United Kingdom)", "Day first.")
    m.tf("European numbers like 142 000 000,00 also need Change Type › Using Locale.", True, "Comma as decimal mark (2.1).")

    # ------------------------------------------------------------------ 2.6.7
    m.sec("2.6.7", "Splitting Columns by Delimiter")
    m.say("Transform › Split Column › By Delimiter splits text at a character: at each occurrence, or only the left-most or "
          "right-most. Store_Location holds 'City, State'. In Excel, FIND(text to find, within text) gives the POSITION of a "
          "character, so LEFT(cell, FIND(\",\",cell)-1) is everything before the comma.")
    rl = 2
    loc = dv("Store_Location", rl)
    practical(m, "Split Store_Location into City and State", [
        "Select Store_Location › Transform › Split Column › By Delimiter › Custom: , and a space › Left-most delimiter › OK.",
        "Rename the new columns City and State (double-click the headers).",
        f"Check in Excel on {d('Store_Location', rl)} ({loc}): FIND gives the comma position; LEFT takes the city; "
        "MID from two after the comma takes the state (worked example)."])
    m.code('    Split = Table.SplitColumn(Typed, "Store_Location", Splitter.SplitTextByEachDelimiter({", "}, QuoteStyle.Csv, false),\n'
           '                              {"City", "State"})', "The split step")
    pos = loc.index(",") + 1
    m.worked([("Position of the comma", f'=FIND(",",{d("Store_Location", rl)})', pos, "int", loc),
              ("City", f'=LEFT({d("Store_Location", rl)},FIND(",",{d("Store_Location", rl)})-1)', loc[:pos - 1], "gen", ""),
              ("State", f'=MID({d("Store_Location", rl)},FIND(",",{d("Store_Location", rl)})+2,50)', loc[pos + 1:], "gen", "")],
             label="Worked example: FIND, then LEFT and MID")
    m.warn("Split at each occurrence fixes the number of output columns. A value with an extra comma later spills into a column "
           "that never loads.")
    seen = {loc}
    rows = []
    for i, v in enumerate(DR.Store_Location):
        if isinstance(v, str) and v not in seen:
            seen.add(v)
            rows.append(i + 2)
        if len(rows) == 3:
            break
    for r in rows[:2]:
        v = dv("Store_Location", r)
        m.short(f"Same steps on {d('Store_Location', r)} ({v}): what does the City formula return?", v[:v.index(",")],
                "Everything before the comma.", data="tDirty25")
    v = dv("Store_Location", rows[2])
    m.short(f"Same steps on {d('Store_Location', rows[2])} ({v}): what does the State formula return?", v[v.index(",") + 2:],
            "Everything after ', '.", data="tDirty25")
    m.num(f"What does =FIND(\",\",{d('Store_Location', rows[2])}) return?", v.index(",") + 1, "The position of the comma.",
          formula=f'=FIND(",",{d("Store_Location", rows[2])})', data="tDirty25")
    m.pick("Which split option keeps 'Port Harcourt, Rivers' in two columns even if a value has a second comma?",
           ["Left-most delimiter", "Each occurrence of the delimiter"], "Left-most delimiter", "Splits once only.")

    # ------------------------------------------------------------------ 2.6.8
    m.sec("2.6.8", "Merging Columns")
    m.say("Transform › Merge Columns joins several text columns with a separator into one and REPLACES the originals; Add Column "
          "› Merge Columns keeps them. In Excel the & operator joins text: =A2&\" · \"&B2.")
    practical(m, "Build a Store_Label", [
        "Select Store_ID, then Ctrl+click Store_Name (the order you click is the order they join).",
        "Add Column › Merge Columns › Separator: Custom › ' · ' › New column name: Store_Label › OK.",
        "Check in Excel on Data_Stores with & (worked example)."])
    m.code('    Label = Table.AddColumn(Split, "Store_Label", each Text.Combine({[Store_ID], [Store_Name]}, " · "), type text)',
           "Add Column › Merge Columns")
    m.worked([("Label for the store on row 6", f'=Data_Stores!A6&" · "&Data_Stores!B6', f"{ST.Store_ID[4]} · {ST.Store_Name[4]}", "gen", ""),
              ("City and state merged", f'=Data_Stores!C2&", "&Data_Stores!D2', f"{ST.City[0]}, {ST.State[0]}", "gen", "Rebuilds Store_Location")],
             label="Worked example: & joins text")
    for r in [2, 13]:
        m.short(f"Same steps: what does =Data_Stores!A{r}&\" · \"&Data_Stores!B{r} return?", f"{ST.Store_ID[r - 2]} · {ST.Store_Name[r - 2]}",
                "ID · name.", data="tStores")
    m.short(f"Same steps: what does =Data_Stores!C9&\", \"&Data_Stores!D9 return?", f"{ST.City[7]}, {ST.State[7]}", "City, state.",
            data="tStores")
    m.short("What does =Data_Stores!A3&\"-\"&Data_Stores!E3 return?", f"{ST.Store_ID[1]}-{ST.Zone[1]}", "ID-zone.", data="tStores")
    m.pick("Which Merge Columns keeps the original columns?", ["Add Column › Merge Columns", "Transform › Merge Columns"],
           "Add Column › Merge Columns", "Transform replaces; Add Column keeps.")
    m.tf("Numbers must be text before Merge Columns can join them.", True, "Change the type to Text first.")

    # ------------------------------------------------------------------ 2.6.9
    m.sec("2.6.9", "Trimming and Cleaning Text")
    m.say("Transform › Format › Trim and Clean do what TRIM and CLEAN do in Excel, as recorded steps. One difference: Text.Trim "
          "removes leading and trailing spaces only; inner double spaces stay. Replace CHAR(160) with Text.Replace(_, \"#(00A0)\", "
          "\" \") first.")
    practical(m, "Trim the zones and clean the names", [
        "Select Zone › Transform › Format › Trim. The Value distribution falls from 12 distinct zones to 4.",
        "Select Customer_Name › Transform › Replace Values › Advanced › Replace using special characters › Non-breaking space › "
        "replace with a space; then Format › Clean and Format › Trim.",
        "Check in Excel: COUNTIF with *zone* counts every spelling of a zone, with or without spaces (worked example)."])
    m.code('    Trimmed = Table.TransformColumns(Label, {{"Zone", Text.Trim, type text},\n'
           '        {"Customer_Name", each Text.Trim(Text.Clean(Text.Replace(_, "#(00A0)", " "))), type text}})', "Trim and Clean as steps")
    sw = countif_wild(DR.Zone, "*South-West*")
    m.worked([("Every South-West cell, with or without spaces", '=COUNTIF(tDirty25[Zone],"*South-West*")', sw, "int",
               "What Trim turns into one value"),
              ("South-West cells already clean", '=COUNTIF(tDirty25[Zone],"South-West")', countif_eq(DR.Zone, "South-West"), "int", ""),
              ("South-West cells Trim will fix", '=COUNTIF(tDirty25[Zone],"*South-West*")-COUNTIF(tDirty25[Zone],"South-West")',
               sw - countif_eq(DR.Zone, "South-West"), "int", "")],
             label="Worked example: how many cells Trim fixes")
    for z in ["South-South", "North-Central", "South-East"]:
        m.num(f"Same steps: {z} cells Trim will fix.", countif_wild(DR.Zone, f"*{z}*") - countif_eq(DR.Zone, z),
              f'=COUNTIF(tDirty25[Zone],"*{z}*")-COUNTIF(tDirty25[Zone],"{z}").',
              formula=f'=COUNTIF(tDirty25[Zone],"*{z}*")-COUNTIF(tDirty25[Zone],"{z}")', data="tDirty25")
    m.num("Distinct Zone values after Trim (read the Value distribution).", 4, "12 become 4.")
    m.tf("Text.Trim removes double spaces in the middle of a name, like Excel's TRIM.", False, "Leading and trailing only.")
    m.pick("Which Power Query command removes line feeds?", ["Format › Clean", "Format › Trim", "Format › Capitalize Each Word",
                                                            "Format › Add Prefix"], "Format › Clean", "Clean removes non-printing characters.")

    # ------------------------------------------------------------------ 2.6.10
    m.sec("2.6.10", "Extracting Text from Columns")
    m.say("Add Column › Extract takes part of the text: First Characters, Last Characters, a Range, or Text Before / After a "
          "Delimiter. It keeps the original column. Product_ID FUR-FU-10001940 starts with the category code.")
    m.grid(["M formula", "Menu option", "Excel equivalent"], [["Text.Start([Product_ID], 3)", "First Characters: 3", "LEFT(cell,3)"],
                                                             ["Text.End([Product_ID], 8)", "Last Characters: 8", "RIGHT(cell,8)"],
                                                             ["Text.Middle([Product_ID], 4, 2)", "Range: start 4, 2 characters", "MID(cell,5,2)"]],
           spans=[5, 4, 3], label="Extract on Product_ID (Power Query counts from 0; Excel from 1)")
    practical(m, "Extract the category code", [
        "Select Product_ID › Add Column › Extract › First Characters › 3 › rename the column Cat_Code.",
        "Every Technology line should start TEC. Check in Excel with a wildcard COUNTIF: \"TEC-*\" means 'starts with TEC-'.",
        "Compare with the Category count (worked example)."])
    m.code('    CatCode = Table.AddColumn(Trimmed, "Cat_Code", each Text.Start([Product_ID], 3), type text)', "Add Column › Extract")
    m.worked([("Lines whose Product_ID starts TEC-", '=COUNTIF(tSales25[Product_ID],"TEC-*")', countif_wild(S.Product_ID, "TEC-*"), "int", ""),
              ("Technology lines", '=COUNTIF(tSales25[Category],"Technology")', countif_eq(S.Category, "Technology"), "int", "Must agree")],
             label="Worked example: the code agrees with the category")
    for code_, cat in [("FUR", "Furniture"), ("OFF", "Office Supplies")]:
        m.num(f"Same steps: lines whose Product_ID starts {code_}-.", countif_wild(S.Product_ID, f"{code_}-*"),
              f'=COUNTIF(tSales25[Product_ID],"{code_}-*"). Equal to the {cat} count.',
              formula=f'=COUNTIF(tSales25[Product_ID],"{code_}-*")', data="tSales25")
    m.num("Lines with sub-code CH, i.e. chairs: Product_ID matching \"*-CH-*\".", countif_wild(S.Product_ID, "*-CH-*"),
          '=COUNTIF(tSales25[Product_ID],"*-CH-*").', formula='=COUNTIF(tSales25[Product_ID],"*-CH-*")', data="tSales25")
    m.short(f"Same steps with Last Characters 8 on {s('Product_ID', 3)} ({sv('Product_ID', 3)}): what is extracted?", sv("Product_ID", 3)[-8:],
            "=RIGHT(cell,8).", data="tSales25")
    m.short(f"Text.Middle([Product_ID], 4, 2) on {sv('Product_ID', 4)}: what is extracted?", sv("Product_ID", 4)[4:6],
            "Power Query counts from 0: start 4 = the 5th character.", data="tSales25")
    m.tf("Add Column › Extract keeps the original column.", True, "Transform › Extract would replace it.")

    # ------------------------------------------------------------------ 2.6.11
    S2 = S.assign(Band=S.Discount.apply(band))
    g = S2.groupby("Band")
    m.sec("2.6.11", "Adding Conditional Columns")
    m.say("Add Column › Conditional Column builds an if-then-else rule from a dialog: no formula typing. Rules are tested top to "
          "bottom and the first match wins, so put the narrowest rule first.")
    practical(m, "Add a discount band", [
        "Add Column › Conditional Column › New column name: Disc_Band.",
        "If Discount equals 0 › Output None. Add Clause: Else If Discount is less than or equal to 0.2 › 1-20%. Else › Above 20%.",
        "Check each band in Excel with COUNTIFS / SUMIFS on the same rules (worked example)."])
    m.code('    Band = Table.AddColumn(CatCode, "Disc_Band", each if [Discount] = 0 then "None"\n'
           '                       else if [Discount] <= 0.2 then "1-20%" else "Above 20%", type text)', "Conditional Column")
    m.worked([("Lines in band None", "=COUNTIFS(tSales25[Discount],0)", int(g.size()["None"]), "int", ""),
              ("Lines in band 1-20%", '=COUNTIFS(tSales25[Discount],">0",tSales25[Discount],"<=0.2")', int(g.size()["1-20%"]), "int",
               "Two conditions on one column"),
              ("Profit in band None", "=SUMIFS(tSales25[Profit],tSales25[Discount],0)", int(g.Profit.sum()["None"]), N, "")],
             label="Worked example: one formula per band")
    m.warn("If the 0.2 rule came first, discount 0 would also be ≤ 0.2 and land in 1-20%. Narrowest rule first.")
    m.num("Same steps: lines in band Above 20%.", int(g.size()["Above 20%"]), '=COUNTIFS(tSales25[Discount],">0.2").',
          formula='=COUNTIFS(tSales25[Discount],">0.2")', data="tSales25")
    m.num("Same steps: Profit in band Above 20%.", int(g.Profit.sum()["Above 20%"]), '=SUMIFS(tSales25[Profit],tSales25[Discount],">0.2").',
          fmt="naira", formula='=SUMIFS(tSales25[Profit],tSales25[Discount],">0.2")', data="tSales25")
    m.num("Same steps: Sales in band 1-20%.", int(g.Sales.sum()["1-20%"]),
          '=SUMIFS(tSales25[Sales],tSales25[Discount],">0",tSales25[Discount],"<=0.2").', fmt="naira",
          formula='=SUMIFS(tSales25[Sales],tSales25[Discount],">0",tSales25[Discount],"<=0.2")', data="tSales25")
    m.num("Same steps: Profit in band 1-20%.", int(g.Profit.sum()["1-20%"]),
          '=SUMIFS(tSales25[Profit],tSales25[Discount],">0",tSales25[Discount],"<=0.2").', fmt="naira",
          formula='=SUMIFS(tSales25[Profit],tSales25[Discount],">0",tSales25[Discount],"<=0.2")', data="tSales25")
    m.pick("Which band loses money overall?", ["None", "1-20%", "Above 20%"], "Above 20%", "Its total profit is negative.")
    m.tf("In a Conditional Column, every rule is tested and the last match wins.", False, "The first match wins.")

    # ------------------------------------------------------------------ 2.6.12
    m.sec("2.6.12", "Adding Custom Columns")
    m.say("Add Column › Custom Column takes an M formula that runs once per row. Column names go in square brackets: "
          "[Profit] / [Sales]. M is case-sensitive: [profit] fails if the column is Profit. Set the new column's type afterwards.")
    practical(m, "Add Margin = Profit ÷ Sales", [
        "Add Column › Custom Column › New column name: Margin › formula: [Profit] / [Sales] › OK.",
        "Right-click Margin › Change Type › Percentage.",
        f"Check one row in Excel: on Data_Sales25 row 2, Profit is {SC['Profit']}2 and Sales is {SC['Sales']}2 (worked example)."])
    m.code('    Margin = Table.AddColumn(Band, "Margin", each [Profit] / [Sales], Percentage.Type),\n'
           '    Year   = Table.AddColumn(Margin, "Year", each Date.Year([Order_Date]), Int64.Type),\n'
           '    Flag   = Table.AddColumn(Year, "Qty_Flag", each if [Quantity] = null then "Missing" else "OK", type text)',
           "Three custom columns")
    m.worked([("Margin on row 2", f"={s('Profit', 2)}/{s('Sales', 2)}", sv("Profit", 2) / sv("Sales", 2), "pct", "[Profit] / [Sales]"),
              ("Year of the order on row 2", f"=YEAR({s('Order_Date', 2)})", sv("Order_Date", 2).year, "gen", "Date.Year([Order_Date])")],
             label="Worked example: the custom column for one row")
    for r in [3, 4, 50]:
        m.num(f"Same steps: Margin on Data_Sales25 row {r}.", sv("Profit", r) / sv("Sales", r), f"={s('Profit', r)}/{s('Sales', r)}.",
              fmt="pct", formula=f"={s('Profit', r)}/{s('Sales', r)}", data="tSales25")
    m.num(f"Same steps with another formula: Sales ÷ Quantity (unit price) on row 2.", sv("Sales", 2) / sv("Quantity", 2),
          "[Sales] / [Quantity].", fmt="naira", formula=f"={s('Sales', 2)}/{s('Quantity', 2)}", data="tSales25", tol=1)
    m.short("Write the custom column formula for Profit per item: [Profit] divided by [Quantity]. Which column goes second?",
            "Quantity", "[Profit] / [Quantity].", alts=("[Quantity]",))
    m.tf("In a custom column [profit] works even if the column is called Profit.", False, "M is case-sensitive.")

    # ------------------------------------------------------------------ 2.6.13
    m.sec("2.6.13", "Creating Index Columns")
    m.say("Add Column › Index Column numbers the rows 0, 1, 2… or 1, 2, 3… in their CURRENT order: sort first. Use it to keep the "
          "original order before merges, or to number rows within groups. In Excel, ROW(cell) gives a cell's row number.")
    practical(m, "Number the lines in date order", [
        "Sort Order_Date ascending (then Row_ID). Add Column › Index Column › From 1 › rename it Line_No.",
        "tSales25 is already in this order and starts on row 2 of Data_Sales25, so Line_No = sheet row − 1.",
        "Check with ROW (worked example)."])
    m.code('    Sorted = Table.Sort(Flag, {{"Order_Date", Order.Ascending}, {"Row_ID", Order.Ascending}}),\n'
           '    Index  = Table.AddIndexColumn(Sorted, "Line_No", 1, 1, Int64.Type)', "Sort, then Index Column From 1")
    m.worked([("Line_No of the line on sheet row 2", "=ROW(Data_Sales25!A2)-1", 1, "int", f"Row_ID {sv('Row_ID', 2)}"),
              ("Line_No of the last line", f"=ROW(Data_Sales25!A{len(S) + 1})-1", len(S), "int", f"Row_ID {sv('Row_ID', len(S) + 1)}")],
             label="Worked example: ROW gives the index")
    for r in [101, 1001]:
        m.num(f"Same steps: Line_No of the line on sheet row {r}.", r - 1, f"=ROW(Data_Sales25!A{r})-1.",
              formula=f"=ROW(Data_Sales25!A{r})-1", data="tSales25")
    m.num("An Index Column From 0 instead: what number does the first row get?", 0, "From 0 starts at 0.")
    m.num(f"With an Index From 0, what number does the line on sheet row 101 get?", 99, "=ROW(Data_Sales25!A101)-2.",
          formula="=ROW(Data_Sales25!A101)-2", data="tSales25")
    m.tf("The index follows the current sort order.", True, "Sort first.")

    # ------------------------------------------------------------------ 2.6.14
    zg = S.groupby("Zone")[["Sales", "Profit"]].sum()
    m.sec("2.6.14", "Grouping Data with Group By")
    m.say("Group By collapses rows that share the same values in the chosen columns into one row each, with aggregations (sum, "
          "count, average, max) for the other columns. It REPLACES the detail rows, so do it in a Reference query.")
    m.grid(["Zone", "Sales", "Profit", "Margin"], [[z, f"₦{zg.Sales[z] / 1e6:,.1f}m", f"₦{zg.Profit[z] / 1e6:,.1f}m",
                                                     f"{zg.Profit[z] / zg.Sales[z]:.1%}"] for z in ZONES[:1]],
           spans=[3, 3, 3, 3], label="Group By Zone: the first result row")
    practical(m, "Group the sales by zone", [
        "Right-click the query in the Queries pane › Reference (a new query that starts from the cleaned one).",
        "Home › Group By › Advanced › Group by: Zone › New column Sales = Sum of Sales › Add aggregation: Profit = Sum of Profit.",
        "Add Column › Custom Column › Margin = [Profit] / [Sales].",
        "Check each group in Excel with SUMIF (worked example)."])
    m.code('    Grouped = Table.Group(Source, {"Zone"}, {{"Sales", each List.Sum([Sales]), type number},\n'
           '                                            {"Profit", each List.Sum([Profit]), type number}})', "Group By, as M")
    m.worked([("South-West Sales", '=SUMIF(tSales25[Zone],"South-West",tSales25[Sales])', int(zg.Sales["South-West"]), N, ""),
              ("South-West Margin", '=SUMIF(tSales25[Zone],"South-West",tSales25[Profit])/SUMIF(tSales25[Zone],"South-West",tSales25[Sales])',
               zg.Profit["South-West"] / zg.Sales["South-West"], "pct", "")],
             label="Worked example: one group checked with SUMIF")
    for z in ["South-South", "North-Central"]:
        m.num(f"Same steps: {z} Sales.", int(zg.Sales[z]), f'=SUMIF(tSales25[Zone],"{z}",tSales25[Sales]).', fmt="naira",
              formula=f'=SUMIF(tSales25[Zone],"{z}",tSales25[Sales])', data="tSales25")
    m.num("Same steps: South-East Profit.", int(zg.Profit["South-East"]), '=SUMIF(tSales25[Zone],"South-East",tSales25[Profit]).',
          fmt="naira", formula='=SUMIF(tSales25[Zone],"South-East",tSales25[Profit])', data="tSales25")
    m.num("Same steps: North-Central Margin.", zg.Profit["North-Central"] / zg.Sales["North-Central"], "Profit ÷ Sales for the zone.",
          fmt="pct", formula='=SUMIF(tSales25[Zone],"North-Central",tSales25[Profit])/SUMIF(tSales25[Zone],"North-Central",tSales25[Sales])',
          data="tSales25")
    m.num("Group By Zone with the Count Rows operation: how many lines in the South-West group?", int((S.Zone == "South-West").sum()),
          '=COUNTIF(tSales25[Zone],"South-West").', formula='=COUNTIF(tSales25[Zone],"South-West")', data="tSales25")
    m.num("How many rows does Group By Zone return?", 4, "One per zone.")
    m.tf("Group By keeps the detail rows beside the totals.", False, "It replaces them: use a Reference query.")

    # ------------------------------------------------------------------ 2.6.15
    zc = S.pivot_table(index="Zone", columns="Category", values="Sales", aggfunc="sum").reindex(ZONES)
    zc_df = zc.reset_index()[["Zone"] + CATS]
    zc_df = zc_df.astype({c: "int64" for c in CATS})
    m.sec("2.6.15", "Pivoting and Unpivoting Columns")
    m.say("Pivot turns the VALUES of one column into column headers (long → wide). Unpivot does the reverse: headers back into "
          "rows (wide → long). Analysis wants the long form; reports want the wide form.")
    t = m.table(zc_df, "tZoneCat", "SuperMart Sales by Zone and Category FY2025 (pivoted)", fmts={c: N for c in CATS},
                label="tZoneCat: Category pivoted, values = Sum of Sales")
    practical(m, "Pivot Category, then unpivot it back", [
        "In a Reference query select Category › Transform › Pivot Column › Values Column: Sales › Advanced: Sum › OK.",
        "Remove the other columns first (keep Zone, Category, Sales) or the pivot keeps one row per line.",
        "Unpivot: select Zone › Transform › Unpivot Other Columns: 4 zones × 3 categories = 12 rows.",
        "Check one cell of tZoneCat with SUMIFS on two conditions (worked example)."])
    m.code('    Pivoted   = Table.Pivot(Kept, List.Distinct(Kept[Category]), "Category", "Sales", List.Sum),\n'
           '    Unpivoted = Table.UnpivotOtherColumns(Pivoted, {"Zone"}, "Category", "Sales")', "Pivot and unpivot")
    m.worked([("South-West Technology", '=SUMIFS(tSales25[Sales],tSales25[Zone],"South-West",tSales25[Category],"Technology")',
               int(zc.loc["South-West", "Technology"]), N, "Equals the tZoneCat cell"),
              ("Grand total of tZoneCat", "=SUM(tZoneCat[Furniture],tZoneCat[Office Supplies],tZoneCat[Technology])",
               int(zc.values.sum()), N, "Equals total sales")],
             label="Worked example: SUMIFS checks a pivoted cell")
    for z, c in [("South-South", "Furniture"), ("South-East", "Office Supplies"), ("North-Central", "Technology")]:
        m.num(f"Same steps: {z} {c} sales.", int(zc.loc[z, c]),
              f'=SUMIFS(tSales25[Sales],tSales25[Zone],"{z}",tSales25[Category],"{c}").', fmt="naira",
              formula=f'=SUMIFS(tSales25[Sales],tSales25[Zone],"{z}",tSales25[Category],"{c}")', data="tSales25")
    m.num("Same steps on the pivoted table: total Furniture sales. Type =SUM(tZoneCat[Furniture]).", int(zc.Furniture.sum()),
          "Column total.", fmt="naira", formula="=SUM(tZoneCat[Furniture])", data="tZoneCat")
    m.num("How many rows does Unpivot Other Columns (keeping Zone) return?", 12, "4 zones × 3 categories.", formula="=4*3")
    m.pick("Month columns Jan…Dec must become rows for analysis. Which command?", ["Unpivot Columns", "Pivot Column", "Transpose",
                                                                                  "Group By"], "Unpivot Columns", "Wide → long.")

    # ------------------------------------------------------------------ 2.6.16
    qb = __import__("w2_fx").DF["qty_blank"]
    m.sec("2.6.16", "Handling Missing and Null Values")
    m.say("null is Power Query's empty value: NO value at all, different from zero or empty text. Decide what a null means before "
          "replacing it. Tools: Replace Values › null for blanks; Fill Down for report-style gaps; Keep Errors / Remove Errors to "
          "inspect problems.")
    m.grid(["Option", "Effect", "Verdict"], [["Replace null with 0", "Sales ÷ 0 gives infinity; averages fall", "Wrong"],
                                             ["Leave null and flag", "Unit_Price null; row flagged", "Right"],
                                             ["Remove the rows", "Their sales vanish from totals", "Wrong"]],
           spans=[4, 5, 3], label=f"{qb} empty Quantity values; Unit_Price = [Sales] / [Quantity]")
    practical(m, "Flag the missing quantities", [
        "Add Column › Conditional Column › Qty_Flag: if Quantity equals null then Missing else OK.",
        "Filter Qty_Flag = Missing: 31 rows. Their Sales are real; keep them.",
        "Check in Excel: empty Quantity cells on real lines, and the Sales those lines carry (worked example)."])
    m.code('    QtyFlag = Table.AddColumn(Prev, "Qty_Flag", each if [Quantity] = null then "Missing" else "OK", type text)',
           "Flag, do not replace")
    qsales = sum(v for q, v, o in zip(DR.Quantity, DR.Sales, DR.Order_ID) if blank(q) and not blank(o) and is_num(v))
    m.worked([("Null quantities on real lines", "=COUNTBLANK(tDirty25[Quantity])-COUNTBLANK(tDirty25[Order_ID])", qb, "int", ""),
              ("Sales (number cells) on those lines", '=SUMIFS(tDirty25[Sales],tDirty25[Quantity],"",tDirty25[Order_ID],"<>")',
               int(qsales), N, "Lost if the rows were removed")],
             label="Worked example: what a null carries")
    m.num("Same steps on Discount: empty Discount cells on real lines.", sum(blank(v) for v in DR.Discount) - 15,
          "=COUNTBLANK(tDirty25[Discount])-COUNTBLANK(tDirty25[Order_ID]).",
          formula="=COUNTBLANK(tDirty25[Discount])-COUNTBLANK(tDirty25[Order_ID])", data="tDirty25")
    m.num('Same steps with COUNTIFS: real lines with an empty Quantity. Type =COUNTIFS(tDirty25[Quantity],"",tDirty25[Order_ID],"<>").',
          qb, "Empty Quantity, filled Order_ID.", formula='=COUNTIFS(tDirty25[Quantity],"",tDirty25[Order_ID],"<>")', data="tDirty25")
    m.pick("Which Power Query command fills a report's empty cells with the value above?", ["Fill Down", "Replace Values", "Keep Errors",
                                                                                           "Remove Blank Rows"], "Fill Down", "Transform › Fill › Down.")
    m.mc("A null Quantity should be…", ["Replaced with 0", "Left null and flagged", "Deleted with its row", "Replaced with 1"], "B",
         "Unknown stays unknown.")
    m.tf("null and 0 mean the same thing in Power Query.", False, "null = no value.")

    # ------------------------------------------------------------------ 2.6.17
    c88 = S[S.Customer_ID == "SMC-0388"]
    m.sec("2.6.17", "Sorting and Filtering in Power Query")
    m.say("Sort decides which row comes first; Remove Duplicates then keeps that FIRST row. Sort newest first, then remove "
          "duplicates on Customer_ID, and each customer keeps their latest order. Add Table.Buffer after the sort so the order is "
          "kept. In Excel, MAXIFS(max range, criteria range, criteria) and MINIFS give the largest / smallest value that meets a "
          "condition.")
    practical(m, "One row per customer, showing the latest order", [
        "Sort Order_Date descending. Select Customer_ID › Remove Rows › Remove Duplicates: 693 rows.",
        "Find SMC-0388 (Zuwaira Salami, 20 lines in 2025): the row kept shows her latest order.",
        "Check in Excel with MAXIFS; MINIFS gives the row an oldest-first sort would keep (worked example)."])
    m.code('    Newest = Table.Buffer(Table.Sort(Prev, {{"Order_Date", Order.Descending}})),\n'
           '    Latest = Table.Distinct(Newest, {"Customer_ID"})', "Sort, buffer, then remove duplicates")
    m.worked([("SMC-0388 latest order", '=MAXIFS(tSales25[Order_Date],tSales25[Customer_ID],"SMC-0388")', serial(c88.Order_Date.max()),
               "date", "Kept when sorted newest first"),
              ("SMC-0388 first order", '=MINIFS(tSales25[Order_Date],tSales25[Customer_ID],"SMC-0388")', serial(c88.Order_Date.min()),
               "date", "Kept when sorted oldest first")],
             label="Worked example: MAXIFS and MINIFS")
    for cid in ["SMC-0001", "SMC-0294"]:
        c = S[S.Customer_ID == cid]
        m.num(f"Same steps: latest 2025 order date of {cid}.", serial(c.Order_Date.max()), "MAXIFS.", fmt="date",
              formula=f'=MAXIFS(tSales25[Order_Date],tSales25[Customer_ID],"{cid}")', data="tSales25")
    c = S[S.Customer_ID == "SMC-0233"]
    m.num("Same steps with MINIFS: first 2025 order date of SMC-0233.", serial(c.Order_Date.min()), "MINIFS.", fmt="date",
          formula='=MINIFS(tSales25[Order_Date],tSales25[Customer_ID],"SMC-0233")', data="tSales25")
    m.num("Same steps on another column: SMC-0388's largest single sale.", int(c88.Sales.max()),
          '=MAXIFS(tSales25[Sales],tSales25[Customer_ID],"SMC-0388").', fmt="naira",
          formula='=MAXIFS(tSales25[Sales],tSales25[Customer_ID],"SMC-0388")', data="tSales25")
    m.num("How many lines does SMC-0388 have in 2025?", len(c88), '=COUNTIF(tSales25[Customer_ID],"SMC-0388").',
          formula='=COUNTIF(tSales25[Customer_ID],"SMC-0388")', data="tSales25")
    m.tf("Filtering before sorting means less data to sort.", True, "Filter first.")

    # ------------------------------------------------------------------ 2.6.18
    hdr = facts()["online_headers"]["Transactions"]
    m.sec("2.6.18", "Reordering and Renaming Columns")
    m.say("Drag headers to reorder; double-click a header to rename. Clear names make every later step readable. Later steps refer "
          "to columns BY NAME, so rename early, before steps that use the column.")
    m.grid(["Raw name", "Renamed", "Why"], [["transaction_id", "Transaction_ID", "Consistent style"],
                                            ["customer_id", "Customer_ID", "Matches the Customers sheet"],
                                            ["total_price", "Total_Price_NGN", "Shows the currency"]],
           spans=[4, 4, 4], label="Transactions sheet of SuperMart_Online_Export_RAW.xlsx")
    practical(m, "Rename the online Transactions columns", [
        "Data › Get Data › From File › From Workbook › SuperMart_Online_Export_RAW.xlsx (Module_2.3_Files) › Transactions › Transform Data.",
        "Double-click transaction_id › Transaction_ID. Do the same for customer_id and total_price (Total_Price_NGN).",
        "Drag order_date next to order_id: a Reordered Columns step appears.",
        f"The sheet has {len(hdr)} columns, all lower_case (worked example)."])
    m.code('    Renamed = Table.RenameColumns(Source, {{"transaction_id", "Transaction_ID"}, {"customer_id", "Customer_ID"},\n'
           '                                          {"total_price", "Total_Price_NGN"}})', "Rename Columns")
    m.worked([("Columns on the Transactions sheet", "(status bar)", len(hdr), "int", ", ".join(hdr[:4]) + " …")],
             label="Worked example: what you are renaming")
    for raw, new in [("order_id", "Order_ID"), ("unit_price", "Unit_Price_NGN"), ("payment_method", "Payment_Method")]:
        m.short(f"Same style: rename {raw}. What is the new name? (Capitalise each word; add _NGN to money columns.)", new,
                f"{raw} → {new}.")
    m.pick("Where should Rename steps go?", ["Early, before steps that use the column", "At the very end", "Anywhere", "In Excel"],
           "Early, before steps that use the column", "Later steps refer to the name.")
    m.tf("Renaming a column after a step that uses it can break that step.", True, "Steps refer to column names.")

    # ------------------------------------------------------------------ 2.6.19
    m.sec("2.6.19", "Applied Steps and Transformation History")
    m.say("Each step can be renamed, moved, deleted or edited with its gear icon. Rename steps so the list reads like a report. "
          "Delete Until End removes the step and every later one. Right-click › Properties adds a description.")
    m.grid(["Default name", "Renamed to"], [["Removed Blank Rows", "Removed 15 spacer rows"], ["Removed Duplicates", "Removed 60 duplicate lines"],
                                            ["Replaced Value", "Fixed Furnitre spelling"], ["Changed Type1", "Typed dates as UK (dd/mm)"]],
           spans=[6, 6], label="Before handing the query over")
    practical(m, "Make the steps read like a report", [
        "Right-click Removed Blank Rows › Rename › Removed 15 spacer rows. Rename the others as in the table.",
        "Right-click a step › Properties › Description: why the step exists (hover to read it later).",
        "Click any earlier step to see the data AT that step: the preview time-travels.",
        "The finished query is below: Home › Advanced Editor shows the same text."])
    m.code(M_DIRTY, "The finished cleaning query (Advanced Editor; change the path in Source to your own folder)")
    m.worked([("Rows the query removes", "=ROWS(tDirty25)-ROWS(tSales25)", len(DR) - len(S), "int", "15 blank + 60 duplicate")],
             label="Worked example: the numbers your step names should quote")
    m.num("Same steps: how many duplicate lines does the step remove? Type =ROWS(tDirty25)-ROWS(tSales25)-15.", len(DR) - len(S) - 15,
          "75 − 15 blank rows.", formula="=ROWS(tDirty25)-ROWS(tSales25)-15", data="tDirty25")
    m.pick("Which action removes a step and every step after it?", ["Delete Until End", "Delete", "Move Up", "Rename"],
           "Delete Until End", "Right-click › Delete Until End.")
    m.pick("Where do you add a note explaining why a step exists?", ["Right-click › Properties", "Rename", "Advanced Editor only",
                                                                     "The formula bar"], "Right-click › Properties", "Description box.")
    m.yn("Can you click an earlier step to see the data as it was at that point?", "Yes", "Selecting a step previews that stage.")
    m.tf("Renaming a step changes what it does.", False, "Only its label.")

    # ------------------------------------------------------------------ 2.6.20
    m.sec("2.6.20", "Refreshing Queries After Source Changes")
    m.say("Refresh reruns every step on the new source. Most changes are absorbed; renamed columns and moved files are not. After "
          "every refresh, re-check the control totals: a query can run without errors and still be wrong.")
    m.grid(["Source change", "Effect", "Prevention"], [["New rows or a new month file", "Rows increase; works", "Check the counts"],
                                                       ["Column renamed", "Steps fail: column not found", "Agree fixed names"],
                                                       ["File moved", "Source step fails", "Change Source to the new path"],
                                                       ["New column added", "Ignored if you used Remove Other Columns", "Choose columns to keep"]],
           spans=[4, 4, 4], label="What happens at refresh")
    practical(m, "Break it on purpose, then fix it", [
        "Copy the CSV, open the copy in Notepad, rename the header Zone to Region, save. Point the query at the copy › Refresh.",
        "Error: Expression.Error: The column 'Zone' of the table wasn't found. Fix: rename it back, or edit the step.",
        "Move the file to another folder › Refresh › the Source step fails › Data Source Settings › Change Source.",
        "After a successful refresh, check the control totals (worked example)."])
    m.worked([("Rows: clean table minus the POS control", "=COUNTA(tSales25[Row_ID])-3312", 0, "int", "0 = match"),
              ("Sales: clean table minus the POS control", "=SUM(tSales25[Sales])-733215255", int(S.Sales.sum()) - 733215255, N, "0 = match")],
             label="Worked example: control totals after refresh")
    m.num("Same steps with a second source: store sales in tStores minus the line sales. Type =SUM(tStores[Sales_2025])-SUM(tSales25[Sales]).",
          int(ST.Sales_2025.sum() - S.Sales.sum()), "0: the store ledger agrees with the lines.", fmt="naira",
          formula="=SUM(tStores[Sales_2025])-SUM(tSales25[Sales])", data="tStores")
    m.num("Same steps: Quantity minus the POS control 12,476.", int(S.Quantity.sum()) - 12476, "0 = match.",
          formula="=SUM(tSales25[Quantity])-12476", data="tSales25")
    for sc, a in [("A new month's file is added to the folder", "Works"), ("The supplier renames the Zone column", "Fails"),
                  ("The file is moved to another drive", "Fails")]:
        m.pick(f"At refresh: {sc}.", ["Works", "Fails"], a, f"{a}.")
    m.tf("A refresh with no error message is always correct.", False, "Check the control totals.")


def m27(m, k):
    S = S25
    dsum = int(sum(v for v in DR.Sales if is_num(v)))

    # ------------------------------------------------------------------ 2.7.1
    m.sec("2.7.1", "Manual Cleaning in Excel: What It Is Good For")
    m.say("Manual cleaning is fine for one-off, small, VISIBLE fixes, where building a query would take longer than the job "
          "itself. Ask: will this job come back?")
    m.grid(["Request", "Repeats?", "Tool"], [["Tidy 40 names for a one-off letter", "No", "Excel"], ["Fix one typo in a finished report", "No", "Excel"],
                                             ["Clean the monthly POS export", "Every month", "Power Query"],
                                             ["Combine 12 monthly files", "Every year", "Power Query"]], spans=[6, 3, 3],
           label="Four requests in one week")
    practical(m, "A one-off fix by hand", [
        "Go to Data_Stores. Suppose one store manager's name is misspelt in a printed list: click the cell and retype it. Done.",
        "That is the right tool for a one-off. Now measure a job that is NOT one-off: the raw sales file has 234 text Sales values "
        "every month.",
        "Count the hand fixes it would need each month (worked example)."])
    m.worked([("Text Sales values to retype each month", "(your 2.1.4 answer)",
               xl_counta(DR.Sales) - xl_count(DR.Sales), "int", "Far too many to fix by hand"),
              ("Hand fixes in a year at that rate", "=(COUNTA(tDirty25[Sales])-COUNT(tDirty25[Sales]))*12",
               (xl_counta(DR.Sales) - xl_count(DR.Sales)) * 12, "int", "")],
             label="Worked example: one-off or not?")
    m.num("Same steps on Order_Date: text dates to fix in a year (12 monthly files at the same rate).",
          (xl_counta(DR.Order_Date) - xl_count(DR.Order_Date)) * 12, "=(COUNTA(…)-COUNT(…))*12.",
          formula="=(COUNTA(tDirty25[Order_Date])-COUNT(tDirty25[Order_Date]))*12", data="tDirty25")
    for s_, a in [("Tidy 40 names once for a letter", "Excel"), ("Fix one typo in a finished report", "Excel"),
                  ("Clean the monthly POS export", "Power Query"), ("Combine 12 monthly files", "Power Query"),
                  ("Change the colour of a heading", "Excel")]:
        m.pick(f"Excel or Power Query? {s_}", ["Excel", "Power Query"], a, f"{a}.")
    m.tf("Manual cleaning is always wrong.", False, "It suits one-off, small, visible fixes.")

    # ------------------------------------------------------------------ 2.7.2
    m.sec("2.7.2", "Automated Cleaning in Power Query: Strengths")
    m.say("Power Query gives the same steps, every time, by anyone: one answer instead of several. Strengths: repeatable and "
          "consistent, every step visible, handles more rows than a sheet, and the source is never changed.")
    m.grid(["Who cleaned it", "Rows left", "Effect on Sales"], [["Analyst A (forgot duplicates)", "3,372", "₦13.2m too high"],
                                                                ["Analyst B (forgot text Sales)", "3,312", "₦56.7m missing"],
                                                                ["Analyst C (did everything)", "3,312", "Correct"],
                                                                ["Power Query (every refresh)", "3,312", "Correct"]],
           spans=[5, 3, 4], label="Three analysts clean the dirty file by hand")
    practical(m, "See what one forgotten step costs", [
        "A careless analyst just types =SUM(tDirty25[Sales]): text values are skipped, duplicates and ×100 errors are counted.",
        "Compare it with the clean total (worked example).",
        "Every analyst who forgets a different step gets a different wrong number."])
    m.worked([("Careless SUM of the raw Sales column", "=SUM(tDirty25[Sales])", dsum, N, "Skips text; counts copies"),
              ("Error against the clean total", "=SUM(tDirty25[Sales])-SUM(tSales25[Sales])", dsum - int(S.Sales.sum()), N, "")],
             label="Worked example: the careless total")
    dprof = int(sum(v for v in DR.Profit if is_num(v)))
    dq = int(sum(v for v in DR.Quantity if is_num(v)))
    m.num("Same steps on Profit: careless raw Profit minus the clean Profit.", dprof - int(S.Profit.sum()),
          "=SUM(tDirty25[Profit])-SUM(tSales25[Profit]): the duplicates.", fmt="naira",
          formula="=SUM(tDirty25[Profit])-SUM(tSales25[Profit])", data="tDirty25")
    m.num("Same steps on Quantity: careless raw Quantity minus the clean Quantity.", dq - int(S.Quantity.sum()),
          "=SUM(tDirty25[Quantity])-SUM(tSales25[Quantity]).", formula="=SUM(tDirty25[Quantity])-SUM(tSales25[Quantity])", data="tDirty25")
    m.num("Same steps on lines: careless COUNTA of Row_ID minus the clean row count.", xl_counta(DR.Row_ID) - len(S),
          "=COUNTA(tDirty25[Row_ID])-ROWS(tSales25): 60 duplicate lines.", formula="=COUNTA(tDirty25[Row_ID])-ROWS(tSales25)", data="tDirty25")
    m.mc("Which is NOT a strength of Power Query?", ["Repeatable", "Every step visible", "Writes the management summary for you",
                                                     "Source never changed"], "C", "Judgement stays human.")
    m.tf("Power Query changes the source CSV when it cleans it.", False, "The source is never changed.")

    # ------------------------------------------------------------------ 2.7.3
    m.sec("2.7.3", "Reproducibility and the Cost of Manual Cleaning")
    m.say("A result is REPRODUCIBLE when someone else, following the same recorded steps on the same data, gets the same answer. "
          "Manual work costs the same every month; a query costs more once, then almost nothing.")
    m.grid(["Approach", "First month", "Whole year"], [["Manual cleaning, 2 hours a month", "2 hours", "24 hours"],
                                                       ["Power Query, 3 hours to build + 5 min a month", "3 hours", "About 4 hours"]],
           spans=[6, 3, 3], label="Example figures: replace them with your own")
    practical(m, "Work out the break-even month", [
        "Manual: 2 hours × 12 months. Power Query: 3 hours once + 5 minutes (5/60 hour) × 12.",
        "Hours saved = manual − Power Query. Type each as a formula with brackets (worked example).",
        "The query pays for itself in the month its total drops below the manual total: month 2."])
    m.worked([("Manual: hours per year", "=2*12", 24, "dec1", ""),
              ("Power Query: hours in year 1", "=3+5/60*12", 3 + 5 / 60 * 12, "dec1", ""),
              ("Hours saved in year 1", "=2*12-(3+5/60*12)", 24 - (3 + 1), "dec1", "")],
             label="Worked example: the cost over a year")
    for man, build, ref in [(3, 4, 10), (1.5, 2, 5), (4, 6, 15)]:
        m.num(f"Same steps: manual {man} hours a month; the query takes {build} hours to build and {ref} minutes a month. Hours saved "
              "in year 1?", man * 12 - (build + ref / 60 * 12), f"={man}*12-({build}+{ref}/60*12).", fmt="dec1",
              formula=f"={man}*12-({build}+{ref}/60*12)", tol=0.06)
    m.tf("Every manual repeat is another chance to make a different mistake.", True, "Cost is not only time.")
    m.mc("Reproducible means…", ["Anyone following the same steps on the same data gets the same answer", "The file can be printed",
                                 "The file is backed up", "The sheet has no formulas"], "A", "Same steps, same answer.")

    # ------------------------------------------------------------------ 2.7.4
    m.sec("2.7.4", "Auditability: Proving How a Number Was Produced")
    m.say("Auditability is the ability to show where a figure came from and every change made on the way. An auditor asks why "
          "reported 2025 sales are lower than the raw export suggests: the query answers from its Source step and named steps.")
    m.grid(["Question", "Manual answer", "Power Query answer"], [["Where did the data come from?", "'An export'", "Source step shows the file"],
                                                                 ["Why fewer rows?", "'I removed some'", "60 duplicates, 15 blank rows"],
                                                                 ["What was the effect?", "Unknown", "Duplicates added ₦13.2m"]],
           spans=[4, 4, 4], label="Audit questions")
    practical(m, "Answer the auditor with numbers", [
        "Rows removed: raw rows − clean rows. Split it into blank rows and duplicates.",
        "Value removed: the Sales the duplicate copies carried (₦13,182,172, from 2.5.4).",
        "Put each answer in a cell with a formula the auditor can click (worked example)."])
    m.worked([("Rows removed in total", "=ROWS(tDirty25)-ROWS(tSales25)", len(DR) - len(S), "int", ""),
              ("Of which blank rows", "=COUNTBLANK(tDirty25[Order_ID])", 15, "int", "The rest are duplicates")],
             label="Worked example: an audit trail in cells")
    m.num("Same steps: rows removed as duplicates. Type =ROWS(tDirty25)-ROWS(tSales25)-COUNTBLANK(tDirty25[Row_ID]).", 60,
          "75 − 15.", formula="=ROWS(tDirty25)-ROWS(tSales25)-COUNTBLANK(tDirty25[Row_ID])", data="tDirty25")
    m.num("The duplicates added ₦13,182,172 to Sales. As a share of the clean total? Type =13182172/SUM(tSales25[Sales]).",
          13182172 / S.Sales.sum(), "About 1.8%.", fmt="pct", formula="=13182172/SUM(tSales25[Sales])", data="tSales25")
    m.pick("Where in Power Query do you see which file a query reads?", ["The Source step", "The last step", "The status bar",
                                                                        "The Home tab"], "The Source step", "Source shows the file path.")
    m.tf("Named Applied Steps act as an audit trail.", True, "Each change is listed.")

    # ------------------------------------------------------------------ 2.7.5
    m.sec("2.7.5", "Choosing the Right Tool for Each Task")
    m.say("Ask two questions: will it repeat, and is it data PREPARATION or PRESENTATION? Repeating preparation → Power Query; "
          "judgement and presentation → Excel.")
    m.grid(["Task", "Tool", "Reason"], [["Clean 3,312 POS lines", "Power Query", "Monthly and large"],
                                        ["Combine the 12 monthly files", "Power Query", "Repeats every month"],
                                        ["Write the 3-line summary", "Excel (typed)", "Needs human judgement"],
                                        ["Format the final table", "Excel", "Presentation only"]], spans=[5, 3, 4],
           label="A monthly management pack")
    practical(m, "Sort a real to-do list", [
        "For each task ask: does it repeat? Is it preparation or presentation?",
        "Repeat + preparation → Power Query. One-off or presentation → Excel.",
        "Try it on the tasks below."])
    m.worked([("Monthly files to combine in a year", "=12", 12, "int", "Repeats: Power Query")], label="Worked example: repeat count")
    for s_, a in [("Remove duplicates from the weekly HMO claims file", "Power Query"), ("Bold the headings of the board table", "Excel"),
                  ("Write the comment on why Q3 fell", "Excel"), ("Trim and type the Mercyland export every month", "Power Query"),
                  ("Unpivot the monthly bulletin every month", "Power Query"), ("Fix one wrong figure in last year's archived report", "Excel")]:
        m.pick(f"Excel or Power Query? {s_}", ["Excel", "Power Query"], a, f"{a}.")

    # ------------------------------------------------------------------ 2.7.6
    m.sec("2.7.6", "Practical Comparison Using the Same Dataset")
    m.say("The dirty sales file cleaned twice: once by hand in Excel (2.5), once in Power Query (2.6). Count the actions. Both "
          "routes must end at the same control totals.")
    m.grid(["Task", "Excel actions", "Power Query steps"], [["Blank rows, duplicates", 2, 2], ["Text Sales, text dates", 7, 3],
                                                           ["Categories, split, trim", 6, 4], ["Next month's file", "Repeat all 15", "Refresh: 0"]],
           spans=[6, 3, 3], label="Actions needed")
    practical(m, "Total the work for a year", [
        "Excel: 15 actions every month. Power Query: 9 steps once, then Refresh.",
        "Actions in a year = monthly actions × 12 for Excel; steps once for Power Query (worked example).",
        "Whichever route: check rows, Sales and Profit against the POS control totals."])
    m.worked([("Excel actions in a year", "=(2+7+6)*12", 180, "int", ""),
              ("Power Query steps in a year", "=2+3+4", 9, "int", "Built once")],
             label="Worked example: actions over a year")
    m.num("Same steps for a weekly file (52 weeks): Excel actions in a year.", 15 * 52, "=(2+7+6)*52.", formula="=(2+7+6)*52")
    m.num("Same steps: how many more actions does Excel need than Power Query in a year (monthly file)?", 180 - 9, "=(2+7+6)*12-(2+3+4).",
          formula="=(2+7+6)*12-(2+3+4)")
    m.num("Control check for both routes: distinct Store_ID values in tSales25 (Excel 365: =COUNTA(UNIQUE(tSales25[Store_ID]))).", 12,
          "12 stores in both routes.", data="tSales25")
    m.tf("The Excel route and the Power Query route must end at the same control totals.", True, "Check them whichever tool you use.")
    m.open("In two sentences, tell your manager which route you will use for the monthly POS file and why.",
           "Power Query: the file repeats monthly, the steps replay identically on Refresh, and every step is visible for the auditor.")
