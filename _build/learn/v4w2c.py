"""Edition 4 · Week 2 · Module 2.5: Data Cleaning with Excel.

Every cleaning function is shown on a real cell of tDirty25 / tDeliv25 in a worked example; students repeat it on another
cell (same steps, one thing changed). Functions introduced here, in this order: COUNTBLANK, ISNUMBER, ISTEXT, SUBSTITUTE,
VALUE, LEN, TRIM, CLEAN, CHAR, PROPER, UPPER, LOWER, VLOOKUP (mapping table), LEFT, MID, RIGHT, DATE, DATEVALUE, YEAR,
MONTH, DAY, IF, SUMIF, ROWS, TEXT. XLOOKUP / UNIQUE are live (Excel 2021).
"""
from __future__ import annotations

import re

import pandas as pd

from v4w2k import (DL, DR, N, S25, ST, blank, countif_eq, countif_wild, facts, is_num, practical, xl_count, xl_counta)
from t2common import serial

DC = dict(zip(DR.columns, "ABCDEFGHIJKLMNOPQRSTU"))
LC = dict(zip(DL.columns, "ABCDEFGHI"))


def d(col, row):
    """Address on Data_Dirty25 (row = Excel row number)."""
    return f"Data_Dirty25!{DC[col]}{row}"


def dv(col, row):
    return DR[col][row - 2]


def l(col, row):
    return f"Data_Deliv25!{LC[col]}{row}"


def lv(col, row):
    return DL[col][row - 2]


def trim(s):
    return re.sub(" +", " ", s.strip(" "))


def clean(s):
    return "".join(ch for ch in s if ord(ch) >= 32)


def proper(s):
    out, prev = [], False
    for ch in s.lower():
        out.append(ch.upper() if ch.isalpha() and not prev else ch)
        prev = ch.isalpha()
    return "".join(out)


def money(s):
    return int(s.replace("₦", "").replace(",", ""))


CATMAP = pd.DataFrame({"Variant": ["Furniture", "FURNITURE", "furniture", "Furnitre", "Office Supplies", "Office Supply",
                                   "Office-Supplies", "office supplies", "Technology", "Technolgy", "Tech", "technology"],
                       "Standard": ["Furniture"] * 4 + ["Office Supplies"] * 4 + ["Technology"] * 4})


def m25(m, k):
    nd = len(DR)

    # ------------------------------------------------------------------ 2.5.1
    m.sec("2.5.1", "Understanding Dirty Data")
    m.say("Dirty data is any value you cannot trust for the job: repeated records, numbers stored as text, one category spelt "
          "several ways, missing or impossible values. Cleaning is not making the sheet look nice: it is making every value "
          "clear, correctly typed and consistent, so totals and counts come out true.")
    m.tip("Analogy: rice with small stones. Fine in the bag, but cook it without picking and someone bites a stone.")
    m.grid(["Problem found", "Example", "Count"], [["Repeated records", "Row_ID 7026 twice", 60], ["Sales stored as text", "₦239,240", 234],
                                                   ["Order_Date stored as text", "14/05/2025", 335],
                                                   ["Category spellings for 3 categories", "Furnitre, Tech", 12], ["Missing Quantity", "(blank)", 31]],
           spans=[5, 4, 3], label="Measured in SuperMart_Sales_2025_DIRTY.csv = tDirty25 (3,387 lines)")
    practical(m, "Prove a record is repeated", [
        "Go to Data_Dirty25. Click any cell of the Row_ID column › Data › Filter › Row_ID ▾ › search 7026 › OK.",
        "Two rows appear with the same Row_ID and identical values: the till exported this line twice.",
        "Clear the filter. COUNTIF counts how many times a value appears: Row_ID should appear once (worked example)."])
    m.worked([("How many times Row_ID 7026 appears", "=COUNTIF(tDirty25[Row_ID],7026)", int((DR.Row_ID == 7026).sum()), "int",
               "2 = repeated"),
              ("How many times Row_ID 6683 appears", "=COUNTIF(tDirty25[Row_ID],6683)", int((DR.Row_ID == 6683).sum()), "int",
               "1 = fine")],
             label="Worked example: count before you fix")
    m.warn("Count each problem BEFORE fixing anything. The count is your proof that the cleaning worked.")
    for rid in [9465, 8773, 7379]:
        m.num(f"Same steps: how many times does Row_ID {rid} appear?", int((DR.Row_ID == rid).sum()),
              f"=COUNTIF(tDirty25[Row_ID],{rid}).", formula=f"=COUNTIF(tDirty25[Row_ID],{rid})", data="tDirty25")
    m.mc("What is dirty data?", ["Data with a coloured background", "Any value you cannot trust for the job", "Data on an old computer",
                                  "Data in a CSV"], "B", "Untrustworthy values: repeats, wrong types, spellings, missing, impossible.")
    m.tf("Cleaning means making the sheet look nice.", False, "It means making every value clear, typed and consistent.")
    m.yn("Should you count each problem before you fix it?", "Yes", "The before/after counts prove the fix.")

    # ------------------------------------------------------------------ 2.5.2
    m.sec("2.5.2", "The 20 Common Data Quality Problems (1 to 10)")
    m.say("Use a checklist, not guesswork. Run one detection formula per problem over the whole column and write the count "
          "down. Problems 1 to 5 change the number of rows, so fix them first; then the text problems.")
    m.grid(["#", "Problem", "Example in our files", "Topic"],
           [[1, "Duplicate records", "Row_ID 7026 appears twice", "2.5.4"], [2, "Missing values", "Quantity left blank", "2.5.11"],
            [3, "Placeholder values", "Customer_Name = 'N/A'", "2.5.11"], [4, "Blank rows and empty columns", "15 spacer rows; empty Column1",
                                                                        "2.5.13"],
            [5, "Repeated headers and total rows", "TOTAL rows in tDeliv25", "2.5.14"], [6, "Extra spaces", "' South-West'", "2.5.7"],
            [7, "Inconsistent case", "'LAGOS - IKEJA'", "2.5.8"], [8, "Inconsistent spellings", "'Furnitre', 'Tech'", "2.5.8"],
            [9, "Hidden characters", "CHAR(160) or a line feed in names", "2.5.7"], [10, "Garbled characters", "'â‚¦' instead of ₦",
                                                                                     "2.5.17"]], spans=[1, 4, 5, 2])
    practical(m, "Detect three of the ten with COUNTBLANK and COUNTIF", [
        "COUNTBLANK(range) counts the empty cells in a range: use it for problems 2 and 4.",
        "COUNTIF with the * wildcard finds hidden spaces: \" *\" means 'starts with a space', \"* \" means 'ends with a space'.",
        "COUNTIF with a word finds placeholders such as N/A. Type the three formulas (worked example)."])
    m.worked([("Empty Quantity cells (problem 2, plus blank rows)", "=COUNTBLANK(tDirty25[Quantity])", nd - xl_count(DR.Quantity),
               "int", "46 = 31 real lines + 15 blank rows"),
              ("Zone cells that START with a space (problem 6)", '=COUNTIF(tDirty25[Zone]," *")', countif_wild(DR.Zone, " *"), "int", ""),
              ("Customer_Name = N/A (problem 3)", '=COUNTIF(tDirty25[Customer_Name],"N/A")', countif_eq(DR.Customer_Name, "N/A"), "int",
               "A blank in disguise")],
             label="Worked example: one detection formula per problem")
    m.num('Same steps: Zone cells that END with a space. Type =COUNTIF(tDirty25[Zone],"* ").', countif_wild(DR.Zone, "* "),
          "Trailing spaces.", formula='=COUNTIF(tDirty25[Zone],"* ")', data="tDirty25")
    m.num("Same steps with COUNTBLANK: how many empty cells in Customer_Name?", sum(blank(v) for v in DR.Customer_Name),
          "=COUNTBLANK(tDirty25[Customer_Name]): only the blank rows.", formula="=COUNTBLANK(tDirty25[Customer_Name])", data="tDirty25")
    m.num("Same steps with COUNTBLANK on the empty column Column1.", nd, "=COUNTBLANK(tDirty25[Column1]): every cell is empty.",
          formula="=COUNTBLANK(tDirty25[Column1])", data="tDirty25")
    m.num('Same steps: Store_Name cells that start with a space. Type =COUNTIF(tDirty25[Store_Name]," *").',
          countif_wild(DR.Store_Name, " *"), "None: Store_Name has case problems, not spaces.",
          formula='=COUNTIF(tDirty25[Store_Name]," *")', data="tDirty25")
    for s, a in [("Customer_Name = 'N/A'", "Placeholder values"), ("'LAGOS - IKEJA' beside 'Lagos - Ikeja'", "Inconsistent case"),
                 ("'Furnitre' and 'Tech'", "Inconsistent spellings"), ("A line feed hidden inside a name", "Hidden characters")]:
        m.pick(f"Which problem? {s}", ["Placeholder values", "Inconsistent case", "Inconsistent spellings", "Hidden characters"], a, f"{a}.")
    m.tf("Problems that change the number of rows (duplicates, blank rows, totals) should be fixed first.", True, "Rows first, then text.")

    # ------------------------------------------------------------------ 2.5.3
    m.sec("2.5.3", "The 20 Common Data Quality Problems (11 to 20)")
    m.say("Problems 11 to 20 are wrong types, wrong values and wrong structure. These are the ones that make totals wrong "
          "WITHOUT any error message, so you must go looking for them.")
    m.grid(["#", "Problem", "Example in our files", "Topic"],
           [[11, "Numbers stored as text", "₦239,240 typed with ₦ and commas", "2.5.6"], [12, "Percentages stored as text", "'20%'", "2.5.6"],
            [13, "Dates stored as text", "14/05/2025, 04-May-2025, 2025.06.10", "2.5.9"], [14, "Day and month swapped", "01/05/2025",
                                                                                          "2.5.10"],
            [15, "Leading zeros lost, long IDs as E+", "08129876543 → 8129876543", "2.5.17"],
            [16, "Impossible values", "Negative Quantity", "2.5.12"], [17, "Keying errors and outliers", "Sales typed 100× too large",
                                                                       "2.5.12"],
            [18, "Mixed units", "'28500 g' beside '261.0 kg'", "2.5.16"], [19, "Combined values in one column", "'Abuja, FCT'", "2.5.15"],
            [20, "Codes not in the lookup table", "Store_ID 'ST5' and 'ST13'", "2.5.18"]], spans=[1, 4, 5, 2])
    practical(m, "Detect three of the ten with Week 1 functions", [
        "Numbers stored as text: filled cells minus number cells = text cells (COUNTA − COUNT).",
        "Impossible values: COUNTIF with \"<0\" counts negative quantities.",
        "Keying errors: MAX shows the largest value; compare it with what a normal sale looks like (worked example)."])
    m.worked([("Negative quantities (problem 16)", '=COUNTIF(tDirty25[Quantity],"<0")', int(sum(is_num(v) and v < 0 for v in DR.Quantity)),
               "int", "A sale cannot be negative"),
              ("Largest Sales value (problem 17)", "=MAX(tDirty25[Sales])", int(max(v for v in DR.Sales if is_num(v))), N,
               "₦109m on one line: 100 times its receipt")],
             label="Worked example: types and values")
    m.num("Same steps on Ship_Date (problem 13): how many Ship_Date cells are text? Type "
          "=COUNTA(tDirty25[Ship_Date])-COUNT(tDirty25[Ship_Date]).", xl_counta(DR.Ship_Date) - xl_count(DR.Ship_Date),
          "0: every Ship_Date arrived as a real date (only Order_Date has text dates).",
          formula="=COUNTA(tDirty25[Ship_Date])-COUNT(tDirty25[Ship_Date])", data="tDirty25")
    m.num('Same steps: Sales values above ₦20,000,000. Type =COUNTIF(tDirty25[Sales],">20000000").',
          int(sum(is_num(v) and v > 20e6 for v in DR.Sales)), "The suspicious keying errors.",
          formula='=COUNTIF(tDirty25[Sales],">20000000")', data="tDirty25")
    m.num("Same steps with MIN: the smallest Quantity in the file.", int(min(v for v in DR.Quantity if is_num(v))),
          "=MIN(tDirty25[Quantity]): negative, so impossible.", formula="=MIN(tDirty25[Quantity])", data="tDirty25")
    m.num('Problem 20: how many deliveries use the code ST13 (which does not exist)? Type =COUNTIF(tDeliv25[Store_ID],"ST13").',
          countif_eq(DL.Store_ID, "ST13"), "One delivery.", formula='=COUNTIF(tDeliv25[Store_ID],"ST13")', data="tDeliv25")
    for s, a in [("'28500 g' beside '261.0 kg'", "Mixed units"), ("'Abuja, FCT' in one cell", "Combined values"),
                 ("Store_ID 'ST5'", "Codes not in the lookup table"), ("Sales typed 100 times too large", "Keying errors")]:
        m.pick(f"Which problem? {s}", ["Mixed units", "Combined values", "Codes not in the lookup table", "Keying errors"], a, f"{a}.")
    m.tf("Numbers stored as text make SUM give a wrong total without any error message.", True, "SUM silently skips text.")

    # ------------------------------------------------------------------ 2.5.4
    m.sec("2.5.4", "Removing Duplicates")
    m.say("A duplicate is a record that appears more than once. Data › Remove Duplicates deletes every repeat of the columns "
          "you tick, keeping the first. Keep every column ticked so only exact copies go. Remove Duplicates cannot be audited, "
          "so copy the sheet first.")
    practical(m, "Remove the duplicate lines (on a copy)", [
        "Right-click the Data_Dirty25 tab › Move or Copy › tick Create a copy › OK. Work on the copy.",
        "On the copy: Home › Find & Select › Go To Special › Blanks is for 2.5.13; for now click in the table › Data › "
        "Remove Duplicates › keep every column ticked › OK.",
        "Read Excel's message: '74 duplicate values found and removed; 3,313 unique values remain'. 74 = 60 repeated lines + "
        "14 extra blank rows (they count as copies of the first blank row).",
        "Check: COUNTIF on a repeated Row_ID now gives 1."])
    m.worked([("Lines removed (Excel's message)", "(read the message)", 74, "int", "60 repeated + 14 blank"),
              ("Repeated lines only", "=74-14", 60, "int", "The real duplicates"),
              ("Unique lines left (blank rows excluded)", "=3387-74-1", 3312, "int", "One blank row is still there")],
             label="Worked example: read the result")
    m.warn("Run Remove Duplicates AFTER deleting blank rows, or Excel reports 74 removed: the extra blank rows count as copies.")
    m.num("tDeliv25 has 41 rows. Its two pasted header rows are exact copies of each other; the three TOTAL rows have different "
          "costs. How many rows would Remove Duplicates (all columns ticked) leave?", 40,
          "41 − 1 = 40: only the second header row is an exact copy.", formula="=41-1", data="tDeliv25")
    m.num("If 60 repeated lines each carry an average of ₦219,700 in Sales, how much do the copies add to total sales?",
          60 * 219700, "=60*219700 ≈ ₦13.2m counted twice.", fmt="naira", formula="=60*219700")
    m.pick("Before Remove Duplicates, what should you do?", ["Copy the sheet", "Sort by colour", "Delete the header", "Freeze panes"],
           "Copy the sheet", "It cannot be audited or undone after saving.")
    m.mc("You untick every column except Customer_Name. What happens?", ["Only exact copies go", "Every customer keeps only ONE line, "
         "losing real sales", "Nothing", "Excel refuses"], "B", "Duplicates are judged on the ticked columns only.")
    m.tf("Remove Duplicates keeps the first copy of each record.", True, "It keeps the first, deletes later repeats.")

    # ------------------------------------------------------------------ 2.5.5
    tech_part = countif_wild(DR.Category, "*tech*")
    m.sec("2.5.5", "Finding and Replacing Values")
    m.say("Find & Replace (Ctrl+H) changes every match at once. By default it matches PART of a cell, which can damage good "
          "values: replacing 'Tech' with 'Technology' would turn 'Technology' into 'Technologynology'. Tick 'Match entire cell "
          "contents' and select the column first.")
    m.grid(["Setting", "Cells changed", "Result"], [["Default (part of cell)", tech_part, "'Technology' becomes 'Technologynology'"],
                                                   ["Match entire cell contents", countif_eq(DR.Category, "Tech"), "Only the 'Tech' cells fixed"]],
           spans=[4, 3, 5], label="Replace 'Tech' with 'Technology' in Category")
    practical(m, "Count first, then replace safely", [
        "COUNTIF with the exact word counts whole cells. COUNTIF with *word* counts every cell that CONTAINS the word: that "
        "is what a default Replace All would touch.",
        "On your copy sheet select the Category column › Ctrl+H › Find: Tech › Replace with: Technology.",
        "Options » › tick Match entire cell contents › Replace All. Excel reports 8 replacements: the same as the exact count."])
    m.worked([("Cells that are exactly 'Tech'", '=COUNTIF(tDirty25[Category],"Tech")', countif_eq(DR.Category, "Tech"), "int",
               "Match entire cell contents"),
              ("Cells that CONTAIN 'tech'", '=COUNTIF(tDirty25[Category],"*tech*")', tech_part, "int", "What a default replace touches")],
             label="Worked example: exact vs partial match")
    m.num('Same steps: cells that CONTAIN "furn". Type =COUNTIF(tDirty25[Category],"*furn*").', countif_wild(DR.Category, "*furn*"),
          "Every Furniture spelling (COUNTIF ignores case).", formula='=COUNTIF(tDirty25[Category],"*furn*")', data="tDirty25")
    m.num('Same steps: cells that are exactly "Furniture". Type =COUNTIF(tDirty25[Category],"Furniture"). COUNTIF ignores case, '
          'so FURNITURE and furniture are counted too.', countif_eq(DR.Category, "Furniture"), "Case-insensitive exact match.",
          formula='=COUNTIF(tDirty25[Category],"Furniture")', data="tDirty25")
    m.num('Same steps: cells that CONTAIN "office".', countif_wild(DR.Category, "*office*"), '=COUNTIF(tDirty25[Category],"*office*").',
          formula='=COUNTIF(tDirty25[Category],"*office*")', data="tDirty25")
    m.pick("Which shortcut opens Find & Replace on the Replace tab?", ["Ctrl+H", "Ctrl+F", "Ctrl+R", "Ctrl+G"], "Ctrl+H", "Ctrl+H.")
    m.pick("Which option stops 'Tech' matching inside 'Technology'?", ["Match entire cell contents", "Match case", "Within: Workbook",
                                                                      "Search: By Columns"], "Match entire cell contents", "Whole cells only.")
    m.yn("With ONE cell selected, does Replace All work on the whole sheet?", "Yes", "Select the column first.")
    m.tf("COUNTIF is case-sensitive: it counts 'FURNITURE' and 'Furniture' separately.", False, "COUNTIF ignores case.")

    # ------------------------------------------------------------------ 2.5.6
    m.sec("2.5.6", "Fixing Numbers Stored as Text")
    m.say("A number typed with ₦ or commas arrives as TEXT: it sits left-aligned and SUM ignores it. SUBSTITUTE(text, old, new) "
          "replaces characters; VALUE(text) turns number-text into a real number. ISNUMBER(cell) and ISTEXT(cell) tell you "
          "which you have (TRUE or FALSE).")
    r1, r2 = 23, 27
    s1 = dv("Sales", r1)
    practical(m, f"Convert {s1} (cell {d('Sales', r1)}) into a number", [
        f"Go to Data_Dirty25 and click R{r1}: it shows {s1}, left-aligned. =ISTEXT({d('Sales', r1)}) gives TRUE.",
        f"Remove the ₦: =SUBSTITUTE({d('Sales', r1)},\"₦\",\"\") gives {s1[1:]}.",
        "Remove the commas too by wrapping a second SUBSTITUTE around the first, then VALUE turns the text into a number.",
        f"Percentages: {d('Discount', r2)} holds the text {dv('Discount', r2)}. Remove the % and divide by 100 (worked example)."])
    m.worked([("Is the Sales cell text?", f"=ISTEXT({d('Sales', r1)})", "TRUE", "gen", "So SUM skips it"),
              ("Is the Sales cell a number?", f"=ISNUMBER({d('Sales', r1)})", "FALSE", "gen", "ISNUMBER is the opposite test"),
              ("Sales as a real number", f'=VALUE(SUBSTITUTE(SUBSTITUTE({d("Sales", r1)},"₦",""),",",""))', money(s1), N,
               "Strip ₦ and commas, then convert"),
              ("Discount '20%' as a number", f'=VALUE(SUBSTITUTE({d("Discount", r2)},"%",""))/100', 0.2, "pct0", "0.2 = 20%")],
             label="Worked example: SUBSTITUTE + VALUE")
    for r in [24, 55, 58]:
        m.num(f"Same steps on {d('Sales', r)} ({dv('Sales', r)}): convert it to a number.", money(dv("Sales", r)),
              f"=VALUE(SUBSTITUTE(SUBSTITUTE({d('Sales', r)},\"₦\",\"\"),\",\",\"\")).",
              fmt="naira", formula=f'=VALUE(SUBSTITUTE(SUBSTITUTE({d("Sales", r)},"₦",""),",",""))', data="tDirty25")
    for r in [351, 374]:
        m.num(f"Same steps on the Discount text in {d('Discount', r)} ({dv('Discount', r)}): convert it to a decimal.",
              int(dv("Discount", r)[:-1]) / 100, f'=VALUE(SUBSTITUTE({d("Discount", r)},"%",""))/100.', fmt="pct0",
              formula=f'=VALUE(SUBSTITUTE({d("Discount", r)},"%",""))/100', data="tDirty25")
    m.pick(f"Same steps with ISNUMBER: what does =ISNUMBER({d('Sales', 2)}) return?", ["TRUE", "FALSE"],
           "TRUE" if is_num(dv("Sales", 2)) else "FALSE", f"{d('Sales', 2)} holds {dv('Sales', 2)}, a real number.", data="tDirty25")
    m.tf("After converting, paste the new column back as Values before deleting the original.", True,
         "Otherwise the formulas break when the source column goes.")
    m.mc("A text number sits on which side of its cell by default?", ["Left", "Right", "Centre", "Top"], "A",
         "Text aligns left; numbers align right.")

    # ------------------------------------------------------------------ 2.5.7
    m.sec("2.5.7", "Cleaning Text with TRIM and CLEAN")
    m.say("TRIM removes spaces at the start and end and reduces runs of inner spaces to one. CLEAN removes non-printing "
          "characters (codes 0 to 31) such as the line feed CHAR(10). CLEAN does NOT remove CHAR(160), the non-breaking space "
          "from web pages: SUBSTITUTE it with a normal space first, then TRIM. LEN(text) counts characters, so you can SEE "
          "what was removed.")
    rz, rg = 47, 31
    zv, gv = dv("Zone", rz), dv("Customer_Name", rg)
    practical(m, "Find the invisible characters, then remove them", [
        f"Click {d('Zone', rz)}: it looks like South-West, but =LEN({d('Zone', rz)}) gives {len(zv)}, not 10. There is a space.",
        f"=TRIM({d('Zone', rz)}) returns South-West; LEN of the result is 10.",
        f"Click {d('Customer_Name', rg)}: a name with a non-breaking space between the parts and a line feed at the end "
        f"(LEN {len(gv)}).",
        "Fix all three hidden characters at once: SUBSTITUTE CHAR(160) with \" \", then CLEAN, then TRIM (worked example)."])
    m.worked([("Characters in the raw Zone cell", f"=LEN({d('Zone', rz)})", len(zv), "int", "One extra space"),
              ("Zone after TRIM", f"=TRIM({d('Zone', rz)})", trim(zv), "gen", "South-West"),
              ("Characters after full clean", f'=LEN(TRIM(CLEAN(SUBSTITUTE({d("Customer_Name", rg)},CHAR(160)," "))))',
               len(trim(clean(gv.replace(chr(160), " ")))), "int", trim(clean(gv.replace(chr(160), " "))))],
             label="Worked example: LEN shows what TRIM and CLEAN removed")
    m.warn("CLEAN does not remove CHAR(160). Substitute it with a normal space first, then TRIM.")
    for r in [27, 33, 35]:
        m.num(f"Same steps: =LEN(TRIM({d('Zone', r)})). How many characters remain?", len(trim(dv("Zone", r))),
              f"TRIM gives {trim(dv('Zone', r))}.", formula=f"=LEN(TRIM({d('Zone', r)}))", data="tDirty25")
    m.num(f"Same steps: the raw length of {d('Zone', 33)}. Type =LEN({d('Zone', 33)}).", len(dv("Zone", 33)),
          f"'{dv('Zone', 33)}' includes trailing spaces.", formula=f"=LEN({d('Zone', 33)})", data="tDirty25")
    for r in [45, 111]:
        g = dv("Customer_Name", r)
        m.short(f"Same steps on {d('Customer_Name', r)}: type =TRIM(CLEAN(SUBSTITUTE({d('Customer_Name', r)},CHAR(160),\" \"))). "
                "What name does it return?", trim(clean(g.replace(chr(160), " "))), "Every hidden character removed.", data="tDirty25")
    m.pick("Which function removes a line feed CHAR(10)?", ["TRIM", "CLEAN", "PROPER", "VALUE"], "CLEAN", "CLEAN removes codes 0-31.")
    m.tf("TRIM removes the non-breaking space CHAR(160).", False, "Substitute it first.")

    # ------------------------------------------------------------------ 2.5.8
    m.sec("2.5.8", "Standardising Categorical Values")
    m.say("One category spelt several ways splits every count and total (a PivotTable would show 12 categories instead of 3). "
          "PROPER, UPPER and LOWER fix CASE only. Spelling needs a mapping table: one row per variant with its standard "
          "value, looked up with VLOOKUP(value, table, column number, FALSE).")
    m.grid(["Variants (count)", "Standard"],
           [[f"Office Supply ({countif_eq(DR.Category, 'Office Supply')}), Office-Supplies ({countif_eq(DR.Category, 'Office-Supplies')})",
             "Office Supplies"], ["FURNITURE, furniture, Furnitre", "Furniture"], ["Technolgy, Tech, technology", "Technology"]],
           spans=[8, 4], label="Category: 12 spellings for 3 categories")
    tc = m.table(CATMAP, "tCatMap", "SuperMart Category Mapping Table", label="tCatMap: every spelling and its standard value")
    rs, rc = 5, 118
    practical(m, "Fix case with PROPER, then spelling with a mapping table", [
        f"{d('Store_Name', rs)} holds {dv('Store_Name', rs)}. =PROPER({d('Store_Name', rs)}) gives {proper(dv('Store_Name', rs))}.",
        "PROPER cannot fix a misspelling. For Category, look the spelling up in tCatMap: "
        "VLOOKUP(value, tCatMap, 2, FALSE) finds the value in the first column and returns column 2 (Standard). FALSE = exact match.",
        f"Wrap the value in TRIM so hidden spaces do not stop the match: =VLOOKUP(TRIM({d('Category', rc)}),tCatMap,2,FALSE).",
        "XLOOKUP does the same lookup by column name: =XLOOKUP(TRIM(cell),tCatMap[Variant],tCatMap[Standard]) (live in the worked example)."])
    m.worked([("Store name in proper case", f"=PROPER({d('Store_Name', rs)})", proper(dv("Store_Name", rs)), "gen", "Case fixed"),
              ("Store name in capitals", f"=UPPER({d('Store_Name', 180)})", dv("Store_Name", 180).upper(), "gen", "UPPER"),
              ("Category in small letters", f"=LOWER({d('Category', 77)})", dv("Category", 77).lower(), "gen", "LOWER"),
              ("Category via the mapping table", f"=VLOOKUP(TRIM({d('Category', rc)}),tCatMap,2,FALSE)", "Furniture", "gen",
               f"'{dv('Category', rc)}' → Furniture"),
              ("The same lookup with XLOOKUP", f"=XLOOKUP(TRIM({d('Category', rc)}),tCatMap[Variant],tCatMap[Standard])",
               "Furniture", "gen", "")],
             label="Worked example: PROPER for case, a mapping table for spelling")
    m.warn("PROPER('port harcourt - gra') gives 'Port Harcourt - Gra', not GRA. Check proper-cased names against the master list.")
    m.short(f"Same steps with PROPER on {d('Store_Name', 116)} ({dv('Store_Name', 116)}). What does it return?",
            proper(dv("Store_Name", 116)), "Note 'Gra': PROPER is not always right.", data="tDirty25")
    m.short(f"Same steps with UPPER on {d('Store_Name', 134)}. What does =UPPER({d('Store_Name', 134)}) return?",
            dv("Store_Name", 134).upper(), "UPPER capitalises every letter.", data="tDirty25")
    m.short(f"Same steps with LOWER on {d('Category', 23)}. What does =LOWER({d('Category', 23)}) return?",
            dv("Category", 23).lower(), "LOWER makes every letter small.", data="tDirty25")
    for r in [84, 151, 122]:
        std = dict(zip(CATMAP.Variant.str.lower(), CATMAP.Standard))[dv("Category", r).strip().lower()]
        m.short(f"Same steps with the mapping table on {d('Category', r)} ({dv('Category', r)}): what does "
                f"=VLOOKUP(TRIM({d('Category', r)}),tCatMap,2,FALSE) return?", std, f"{dv('Category', r)} → {std}.", data="tCatMap")
    m.mc("Why use a mapping table instead of many Find & Replace runs?", ["It is prettier", "One table lists every variant once, "
         "can be checked and reused next month", "It is faster to type", "Excel requires it"], "B", "Reusable and auditable.")

    # ------------------------------------------------------------------ 2.5.9
    m.sec("2.5.9", "Fixing Incorrect Dates")
    m.say("A date stored as text cannot be sorted, filtered by month or subtracted. 335 Order_Date values are text in three "
          "patterns. LEFT(text, n), MID(text, start, n) and RIGHT(text, n) cut pieces out of text; DATE(year, month, day) "
          "builds a real date from the pieces, which works on every PC. DATEVALUE(text) reads a date written in a format "
          "your PC understands.")
    pats = [("dd/mm/yyyy", r"\d\d/\d\d/\d{4}$", 24), ("dd-Mon-yyyy", r"\d\d-[A-Za-z]{3}-\d{4}$", 63), ("yyyy.mm.dd", r"\d{4}\.\d\d\.\d\d$", 72)]
    m.grid(["Pattern (count)", "Example", "Fix"],
           [[f"{p} ({sum(isinstance(v, str) and bool(re.match(rx, v)) for v in DR.Order_Date)})", dv("Order_Date", r),
             f(r)] for (p, rx, r), f in zip(pats, [lambda r: "=DATE(RIGHT(C,4),MID(C,4,2),LEFT(C,2))", lambda r: "=DATEVALUE(C)",
                                                   lambda r: '=DATEVALUE(SUBSTITUTE(C,".","-"))'])], spans=[3, 3, 6],
           label="335 Order_Date values are text, in three patterns (C = the cell)")
    a1, a2, a3 = 24, 63, 72

    def ts(text, kind):
        if kind == 0:
            return pd.Timestamp(int(text[6:]), int(text[3:5]), int(text[:2]))
        if kind == 1:
            return pd.Timestamp(pd.to_datetime(text, format="%d-%b-%Y"))
        return pd.Timestamp(text.replace(".", "-"))
    practical(m, "Repair one date of each pattern", [
        f"{d('Order_Date', a1)} holds the text {dv('Order_Date', a1)}. RIGHT(…,4) = year, MID(…,4,2) = month, LEFT(…,2) = day.",
        "=DATE(RIGHT(C24,4),MID(C24,4,2),LEFT(C24,2)) builds the date. Format the result as dd-mmm-yyyy to read it.",
        f"{d('Order_Date', a2)} = {dv('Order_Date', a2)}: DATEVALUE reads it. {d('Order_Date', a3)} = {dv('Order_Date', a3)}: "
        "change the dots to dashes with SUBSTITUTE, then DATEVALUE.",
        "Check any result with ISNUMBER: a real date is a number (worked example)."])
    m.worked([("dd/mm/yyyy text → date", f"=DATE(RIGHT({d('Order_Date', a1)},4),MID({d('Order_Date', a1)},4,2),LEFT({d('Order_Date', a1)},2))",
               serial(ts(dv("Order_Date", a1), 0)), "date", dv("Order_Date", a1)),
              ("dd-Mon-yyyy text → date", f"=DATEVALUE({d('Order_Date', a2)})", serial(ts(dv("Order_Date", a2), 1)), "date",
               dv("Order_Date", a2)),
              ("yyyy.mm.dd text → date", f'=DATEVALUE(SUBSTITUTE({d("Order_Date", a3)},".","-"))', serial(ts(dv("Order_Date", a3), 2)),
               "date", dv("Order_Date", a3))],
             label="Worked example: one formula per pattern")
    m.warn("DATEVALUE reads dd/mm/yyyy using your PC's regional settings: on a US-set PC 03/04/2025 becomes 4 March. "
           "DATE with LEFT/MID/RIGHT is safe everywhere.")
    for r in [26, 78]:
        t = ts(dv("Order_Date", r), 0)
        m.num(f"Same steps (pattern 1) on {d('Order_Date', r)} ({dv('Order_Date', r)}). Type the DATE formula; the answer cell shows "
              "a date.", serial(t), f"{t:%d %b %Y}.", fmt="date",
              formula=f"=DATE(RIGHT({d('Order_Date', r)},4),MID({d('Order_Date', r)},4,2),LEFT({d('Order_Date', r)},2))", data="tDirty25")
    m.num(f"Same steps (pattern 2) on {d('Order_Date', 110)} ({dv('Order_Date', 110)}).", serial(ts(dv("Order_Date", 110), 1)),
          "=DATEVALUE(cell).", fmt="date", formula=f"=DATEVALUE({d('Order_Date', 110)})", data="tDirty25")
    m.num(f"Same steps (pattern 3) on {d('Order_Date', 79)} ({dv('Order_Date', 79)}).", serial(ts(dv("Order_Date", 79), 2)),
          "Dots to dashes, then DATEVALUE.", fmt="date", formula=f'=DATEVALUE(SUBSTITUTE({d("Order_Date", 79)},".","-"))', data="tDirty25")
    m.short(f"Same steps with MID only: what does =MID({d('Order_Date', 113)},4,2) return?", dv("Order_Date", 113)[3:5],
            "Characters 4 and 5: the month.", data="tDirty25")
    m.pick(f"What does =ISNUMBER({d('Order_Date', 24)}) return BEFORE the fix?", ["TRUE", "FALSE"], "FALSE", "It is text.", data="tDirty25")
    m.tf("A date stored as text can be sorted by month.", False, "Only real dates (numbers) sort by date.")

    # ------------------------------------------------------------------ 2.5.10
    m.sec("2.5.10", "Day and Month Swapped")
    m.say("Kano Tech Distributors writes dates month-first (US order). Excel on Nigerian settings reads day-first: dates with a "
          "'month' above 12 stay TEXT, and the others become the WRONG date with no warning. YEAR, MONTH and DAY pull the "
          "parts out of a real date, so a wrong date can be rebuilt with day and month swapped.")
    kano = [i + 2 for i, s in enumerate(DL.Supplier) if s == "Kano Tech Distributors"]
    txt = [r for r in kano if isinstance(lv("Delivery_Date", r), str)]
    wrong = [r for r in kano if not isinstance(lv("Delivery_Date", r), str)]
    m.grid(["In the file", "Excel reads it as", "Real date"], [["01/17/2025", "Text: there is no month 17", "17 Jan 2025"],
                                                              ["01/05/2025", "1 May 2025 (wrong)", "5 Jan 2025"],
                                                              ["Rows affected", f"{len(txt)} text + {len(wrong)} wrong", f"all {len(kano)}"]],
           spans=[4, 4, 4], label="Kano Tech Distributors dates in tDeliv25")
    t1, w1 = txt[0], wrong[0]

    def mfirst(s):
        return pd.Timestamp(int(s[6:]), int(s[:2]), int(s[3:5]))

    def swap(t):
        return pd.Timestamp(t.year, t.day, t.month)
    practical(m, "Repair both kinds of Kano date", [
        f"Go to Data_Deliv25. {l('Delivery_Date', t1)} holds the TEXT {lv('Delivery_Date', t1)} (month 01, day 17).",
        f"Month-first text: =DATE(RIGHT(B{t1},4),LEFT(B{t1},2),MID(B{t1},4,2)): year, then month from the LEFT, then day.",
        f"{l('Delivery_Date', w1)} shows {lv('Delivery_Date', w1):%d %b %Y}: wrong. The file said 01/05/2025 = 5 January.",
        f"Swap it back: =DATE(YEAR(B{w1}),DAY(B{w1}),MONTH(B{w1})) (the day becomes the month). Worked example below."])
    m.worked([("Month-first text → date", f"=DATE(RIGHT({l('Delivery_Date', t1)},4),LEFT({l('Delivery_Date', t1)},2),MID({l('Delivery_Date', t1)},4,2))",
               serial(mfirst(lv("Delivery_Date", t1))), "date", lv("Delivery_Date", t1)),
              ("Wrong date swapped back", f"=DATE(YEAR({l('Delivery_Date', w1)}),DAY({l('Delivery_Date', w1)}),MONTH({l('Delivery_Date', w1)}))",
               serial(swap(lv("Delivery_Date", w1))), "date", "5 Jan 2025")],
             label="Worked example: fix by source")
    m.warn("Fix by SOURCE, not cell by cell: once one date from a supplier is impossible day-first, treat every date from that "
           "supplier as month-first.")
    for r in txt[1:3]:
        m.num(f"Same steps on the text date in {l('Delivery_Date', r)} ({lv('Delivery_Date', r)}).", serial(mfirst(lv("Delivery_Date", r))),
              "DATE(RIGHT,LEFT,MID).", fmt="date",
              formula=f"=DATE(RIGHT({l('Delivery_Date', r)},4),LEFT({l('Delivery_Date', r)},2),MID({l('Delivery_Date', r)},4,2))", data="tDeliv25")
    for r in wrong[1:3]:
        m.num(f"Same steps on the wrong date in {l('Delivery_Date', r)} (shows {lv('Delivery_Date', r):%d %b %Y}).",
              serial(swap(lv("Delivery_Date", r))), "DATE(YEAR, DAY, MONTH).", fmt="date",
              formula=f"=DATE(YEAR({l('Delivery_Date', r)}),DAY({l('Delivery_Date', r)}),MONTH({l('Delivery_Date', r)}))", data="tDeliv25")
    m.num(f"What does =MONTH({l('Delivery_Date', w1)}) return for the wrong date?", lv("Delivery_Date", w1).month,
          "Excel thinks it is May.", formula=f"=MONTH({l('Delivery_Date', w1)})", data="tDeliv25")
    m.num("How many Kano Tech deliveries are there? Type =COUNTIF(tDeliv25[Supplier],\"Kano Tech Distributors\").", len(kano),
          "Every one needs checking.", formula='=COUNTIF(tDeliv25[Supplier],"Kano Tech Distributors")', data="tDeliv25")
    m.tf("Excel warns you when it reads a month-first date the wrong way round.", False, "No warning at all.")

    # ------------------------------------------------------------------ 2.5.11
    qblank = sum(blank(v) for v in DR.Quantity) - 15
    m.sec("2.5.11", "Handling Missing Values and Placeholders")
    m.say("A blank is not zero, and 'N/A', '-' or 999 typed into a cell is a blank in disguise. Decide for each column whether "
          "to recover, flag or exclude, and write the decision down. IF(test, value if true, value if false) makes a flag "
          "column: =IF(cell=\"\",\"Missing\",\"\").")
    m.grid(["Problem", "Count", "Decision"], [["Quantity blank (real lines)", qblank, "Flag; ask the store (do not type 0)"],
                                              ["Customer_Name = 'N/A'", countif_eq(DR.Customer_Name, "N/A"), "Set to blank; report to IT"],
                                              ["Other placeholders: -, TBD, NULL, 999", 0, "Search for each with COUNTIF"]],
           spans=[5, 2, 5], label="Decisions for the dirty sales file")
    rq = 31
    practical(m, "Flag a missing quantity and see why 0 is wrong", [
        f"{d('Quantity', rq)} is empty. =IF({d('Quantity', rq)}=\"\",\"Missing\",\"\") shows Missing.",
        "AVERAGE ignores empty cells, so the average quantity is still right.",
        "If someone typed 0 into the 31 blanks, the average would fall: total ÷ more cells (worked example)."])
    tot_q = sum(v for v in DR.Quantity if is_num(v))
    n_q = xl_count(DR.Quantity)
    m.worked([("Flag for the empty quantity", f'=IF({d("Quantity", rq)}="","Missing","")', "Missing", "gen", ""),
              ("Average quantity (blanks ignored)", "=AVERAGE(tDirty25[Quantity])", tot_q / n_q, "dec2", ""),
              ("Average if the 31 blanks were typed as 0", f"=SUM(tDirty25[Quantity])/(COUNT(tDirty25[Quantity])+{qblank})",
               tot_q / (n_q + qblank), "dec2", "Wrong: lower")],
             label="Worked example: flag, and never type 0")
    m.warn("Typing 0 into a blank quantity changes averages and makes Sales ÷ Quantity a #DIV/0! error.")
    m.short(f"Same steps: what does =IF({d('Quantity', 86)}=\"\",\"Missing\",\"\") show?",
            "Missing" if blank(dv("Quantity", 86)) else "", "The cell is empty.", data="tDirty25")
    m.short(f"Same steps on a filled cell: what does =IF({d('Quantity', 2)}=\"\",\"Missing\",\"OK\") show?",
            "OK", f"{d('Quantity', 2)} holds {dv('Quantity', 2)}.", data="tDirty25")
    m.num('Same steps with COUNTIF: placeholder "-" in Customer_Name. Type =COUNTIF(tDirty25[Customer_Name],"-").',
          countif_eq(DR.Customer_Name, "-"), "None found: record that you checked.", formula='=COUNTIF(tDirty25[Customer_Name],"-")',
          data="tDirty25")
    m.num("Same steps: the average Discount, ignoring blanks and text. Type =AVERAGE(tDirty25[Discount]).",
          sum(v for v in DR.Discount if is_num(v)) / xl_count(DR.Discount), "AVERAGE skips blanks and text.", fmt="pct",
          formula="=AVERAGE(tDirty25[Discount])", data="tDirty25")
    m.tf("A blank Quantity should be typed as 0 so the column is complete.", False, "Unknown stays blank, never 0.")
    m.mc("'N/A' in Customer_Name is…", ["A real customer", "A blank in disguise (a placeholder)", "An error value", "A number"], "B",
         "Placeholders mean 'unknown'.")
    m.yn("Should every decision about missing values be written down?", "Yes", "So the next analyst does the same.")

    # ------------------------------------------------------------------ 2.5.12
    m.sec("2.5.12", "Impossible Values and Keying Errors")
    m.say("An impossible value breaks a business rule: a negative quantity on a sale, a ship date before the order date. A "
          "keying error is a value typed wrongly, such as extra zeros. Write each rule as a check, count the rows that break "
          "it, and correct them from the receipt: never by guessing. A comparison like =D59<C59 gives TRUE or FALSE.")
    rb = 59
    practical(m, "Test the rules", [
        "Rule 1, quantity above 0: COUNTIF with \"<0\" (you used it in 2.5.3).",
        f"Rule 2, shipped on or after ordered: in row {rb}, =Data_Dirty25!D{rb}<Data_Dirty25!C{rb} gives TRUE: shipped "
        "BEFORE it was ordered.",
        "Rule 3, normal Sales range: Data › Sort Largest to Smallest on Sales and compare the top values with the receipts "
        "(worked example)."])
    m.worked([(f"Row {rb}: ship date before order date?", f"={d('Ship_Date', rb)}<{d('Order_Date', rb)}", "TRUE", "gen",
               f"{dv('Ship_Date', rb):%d %b} < {dv('Order_Date', rb):%d %b}"),
              ("Lines with Sales above ₦30m", '=COUNTIF(tDirty25[Sales],">30000000")', int(sum(is_num(v) and v > 30e6 for v in DR.Sales)),
               "int", "100× keying errors to check")],
             label="Worked example: rules as checks")
    for r in [561, 580, 2]:
        res = dv("Ship_Date", r) < dv("Order_Date", r)
        m.pick(f"Same steps for row {r}: what does ={d('Ship_Date', r)}<{d('Order_Date', r)} return?", ["TRUE", "FALSE"],
               "TRUE" if res else "FALSE", "TRUE = impossible." if res else "FALSE = fine.", data="tDirty25")
    m.num('Same steps: lines with Sales above ₦10,000,000. Type =COUNTIF(tDirty25[Sales],">10000000").',
          int(sum(is_num(v) and v > 10e6 for v in DR.Sales)), "Check each against its receipt.",
          formula='=COUNTIF(tDirty25[Sales],">10000000")', data="tDirty25")
    m.num("The largest Sales value is 100 times its receipt. What should the receipt show? Type =MAX(tDirty25[Sales])/100.",
          int(max(v for v in DR.Sales if is_num(v))) / 100, "₦1,089,750.", fmt="naira", formula="=MAX(tDirty25[Sales])/100",
          data="tDirty25")
    m.mc("A negative quantity might be…", ["Always an error to delete", "A return: confirm before changing it", "A date",
                                            "A duplicate"], "B", "Confirm with the store first.")
    m.tf("Rows that break a rule should be flagged in a Check column, not deleted.", True, "Flag, then correct from the source.")

    # ------------------------------------------------------------------ 2.5.13
    m.sec("2.5.13", "Removing Blank Rows and Empty Columns")
    m.say("Blank rows break a table into pieces: sorting, filtering and Ctrl+A stop at the first gap. Detect them on a KEY "
          "column that is never blank in a real row (Order_ID), select them with Go To Special › Blanks and delete the whole "
          "rows. An empty column (Column1) is deleted too.")
    practical(m, "Delete the 15 blank rows on your copy sheet", [
        "Count first: COUNTBLANK on Order_ID (worked example).",
        "Select the Order_ID column of the copy › Home › Find & Select › Go To Special › Blanks › OK: 15 cells are selected.",
        "Home › Delete › Delete Sheet Rows. Then right-click the Column1 header › Delete.",
        "Check: the table is now one continuous block of 3,372 lines."])
    m.worked([("Blank Order_ID cells = blank rows", "=COUNTBLANK(tDirty25[Order_ID])", 15, "int", "Delete these rows"),
              ("Filled cells in Column1", "=COUNTA(tDirty25[Column1])", 0, "int", "Empty: delete the column"),
              ("Lines after deleting", "=3387-COUNTBLANK(tDirty25[Order_ID])", 3372, "int", "")],
             label="Worked example: detect, then delete")
    m.warn("Use a key column. Go To Special › Blanks on the whole sheet would also catch real rows that have one empty cell.")
    m.num("Same steps on Ship_Date: =COUNTBLANK(tDirty25[Ship_Date]). Compare it with 15.", sum(blank(v) for v in DR.Ship_Date),
          "Only the blank rows. Quantity would give 46 (15 + 31 real lines), so never use Quantity as the key.",
          formula="=COUNTBLANK(tDirty25[Ship_Date])", data="tDirty25")
    m.num("Same steps: filled cells in Store_Location. Type =COUNTA(tDirty25[Store_Location]).", xl_counta(DR.Store_Location),
          "Every real line.", formula="=COUNTA(tDirty25[Store_Location])", data="tDirty25")
    m.num("Same steps: blank cells in Row_ID.", sum(blank(v) for v in DR.Row_ID), "=COUNTBLANK(tDirty25[Row_ID]).",
          formula="=COUNTBLANK(tDirty25[Row_ID])", data="tDirty25")
    m.pick("Which dialog selects every empty cell in a selection?", ["Go To Special › Blanks", "Find & Replace", "Sort", "Name Manager"],
           "Go To Special › Blanks", "Home › Find & Select › Go To Special.")
    m.pick("After selecting the blank cells, which command removes the whole rows?", ["Delete Sheet Rows", "Clear Contents",
                                                                                     "Delete Cells › Shift left", "Hide"],
           "Delete Sheet Rows", "Delete › Delete Sheet Rows.")
    m.tf("Ctrl+A stops at the first blank row.", True, "That is why blank rows must go.")

    # ------------------------------------------------------------------ 2.5.14
    real = [i for i, v in enumerate(DL.Delivery_No) if str(v).startswith("DL-")]
    cost_all = int(sum(v for v in DL.Cost_NGN if is_num(v)))
    cost_real = int(sum(DL.Cost_NGN[i] for i in real))
    cost_tot = int(sum(DL.Cost_NGN[i] for i, v in enumerate(DL.Delivery_No) if v == "TOTAL"))
    m.sec("2.5.14", "Repeated Headers and Total Rows Inside the Data")
    m.say("When several exports are pasted into one sheet, each brings its own header row, and reports often end with a TOTAL "
          "row. Neither is a record. A TOTAL row doubles every sum. ROWS(table) counts the rows of a table; SUMIF(range, "
          "criteria, sum range) adds only the rows that meet a condition.")
    practical(m, "Find and remove the extra headers and TOTAL rows in tDeliv25", [
        "Go to Data_Deliv25. Three monthly exports were pasted together: 2 extra header rows and 3 TOTAL rows sit among the "
        "real deliveries.",
        "Count them with COUNTIF, and add up only the real deliveries with SUMIF and \"DL-*\" (worked example).",
        "On a copy: filter Delivery_No to show only Delivery_No and TOTAL › select the visible rows › Delete Row › clear "
        "the filter."])
    m.worked([("Rows received", "=ROWS(tDeliv25)", len(DL), "int", ""),
              ("Repeated header rows", '=COUNTIF(tDeliv25[Delivery_No],"Delivery_No")', countif_eq(DL.Delivery_No, "Delivery_No"),
               "int", ""),
              ("Cost of real deliveries only", '=SUMIF(tDeliv25[Delivery_No],"DL-*",tDeliv25[Cost_NGN])', cost_real, N, "")],
             label="Worked example: count, then add up only real rows")
    m.num('Same steps: how many TOTAL rows? Type =COUNTIF(tDeliv25[Delivery_No],"TOTAL").', countif_eq(DL.Delivery_No, "TOTAL"),
          "One per month.", formula='=COUNTIF(tDeliv25[Delivery_No],"TOTAL")', data="tDeliv25")
    m.num('Same steps with SUMIF: the cost on the TOTAL rows. Type =SUMIF(tDeliv25[Delivery_No],"TOTAL",tDeliv25[Cost_NGN]).',
          cost_tot, "Equal to the real cost: they would double it.", fmt="naira",
          formula='=SUMIF(tDeliv25[Delivery_No],"TOTAL",tDeliv25[Cost_NGN])', data="tDeliv25")
    m.num("Cost as received (everything added): =SUM(tDeliv25[Cost_NGN]).", cost_all, "Twice the real cost.", fmt="naira",
          formula="=SUM(tDeliv25[Cost_NGN])", data="tDeliv25")
    m.num('How many real deliveries? Type =COUNTIF(tDeliv25[Delivery_No],"DL-*").', len(real), "36.",
          formula='=COUNTIF(tDeliv25[Delivery_No],"DL-*")', data="tDeliv25")
    m.num("Same steps with ROWS on the clean sales table: =ROWS(tSales25).", len(S25), "3,312 rows.", formula="=ROWS(tSales25)",
          data="tSales25")
    m.tf("Header rows pasted inside the data turn number and date columns into text.", True, "Remove them first.")

    # ------------------------------------------------------------------ 2.5.15
    m.sec("2.5.15", "Using Text to Columns")
    m.say("Text to Columns (Data tab) splits one column into several at a delimiter or at fixed widths. Product_ID holds three "
          "codes in one (TEC-AC-10003614): split it at '-' so a manager can filter by category code. LEFT, MID and RIGHT do "
          "the same split with formulas.")
    m.grid(["Product_ID", "Cat_Code", "Sub_Code", "Item_No"], [[p, p[:3], p[4:6], p[7:]] for p in DR.Product_ID[:3]],
           spans=[4, 2, 2, 4], label="Product_ID split at '-'")
    rp = 2
    practical(m, "Split Product_ID two ways", [
        "On your copy sheet insert 3 empty columns to the right of Product_ID (Text to Columns overwrites cells without asking).",
        "Select Product_ID › Data › Text to Columns › Delimited › Next › Other: - › Next › set the third column to Text › Finish.",
        f"With formulas on {d('Product_ID', rp)}: LEFT(…,3) = category code, MID(…,5,2) = sub code, RIGHT(…,8) = item number.",
        "Formulas update if the source changes; Text to Columns is a one-off (worked example)."])
    p0 = dv("Product_ID", rp)
    m.worked([("Category code", f"=LEFT({d('Product_ID', rp)},3)", p0[:3], "gen", p0),
              ("Sub code", f"=MID({d('Product_ID', rp)},5,2)", p0[4:6], "gen", ""),
              ("Item number", f"=RIGHT({d('Product_ID', rp)},8)", p0[7:], "gen", "Kept as text")],
             label="Worked example: LEFT, MID, RIGHT")
    m.warn("Text to Columns overwrites the cells to the right without asking. Make room first.")
    for r, fn, a in [(5, "LEFT", 3), (8, "MID", (5, 2)), (10, "RIGHT", 8)]:
        p = dv("Product_ID", r)
        call = f"{fn}({d('Product_ID', r)},{a[0]},{a[1]})" if fn == "MID" else f"{fn}({d('Product_ID', r)},{a})"
        ans = p[:3] if fn == "LEFT" else (p[4:6] if fn == "MID" else p[7:])
        m.short(f"Same steps on {d('Product_ID', r)} ({p}): what does ={call} return?", ans, f"From {p}.", data="tDirty25")
    m.short(f"Store_Location holds 'City, State'. Text to Columns at the comma: what goes in the first column for "
            f"{d('Store_Location', 2)} ({dv('Store_Location', 2)})?", dv("Store_Location", 2).split(",")[0],
            "The part before the comma.", data="tDirty25")
    m.pick("Which Text to Columns option splits at a character such as - or a comma?", ["Delimited", "Fixed width"], "Delimited",
           "Delimited.")
    m.tf("Text to Columns updates automatically when the source column changes.", False, "It is a one-off; formulas update.")

    # ------------------------------------------------------------------ 2.5.16
    m.sec("2.5.16", "Mixed Units")
    m.say("Mixed units means one column holds measurements in different units, typed with the unit inside the cell. Weight says "
          "'261.0 kg' for three suppliers and '28500 g' for Kano Tech. As text in two units it cannot be added. Split the "
          "number from the unit, then convert grams to kilograms with IF.")
    w_kg = []
    for v in DL.Weight:
        if isinstance(v, str) and v.endswith(" kg"):
            w_kg.append(float(v[:-3]))
        elif isinstance(v, str) and v.endswith(" g"):
            w_kg.append(float(v[:-2]) / 1000)
    m.grid(["Weight as received", "Number", "Unit", "Weight_kg"], [["261.0 kg", 261, "kg", 261.0], ["28500 g", 28500, "g", 28.5],
                                                                   [f"All {len(w_kg)} deliveries", "", "", round(sum(w_kg), 1)]],
           spans=[4, 2, 2, 4], label="Weight in tDeliv25 converted to kilograms")
    rk, rgm = 2, 3

    def kg_fx(c):
        return f'=IF(RIGHT({c},2)="kg",VALUE(LEFT({c},LEN({c})-3)),VALUE(LEFT({c},LEN({c})-2))/1000)'

    def kg(v):
        return float(v[:-3]) if v.endswith(" kg") else float(v[:-2]) / 1000
    practical(m, "Convert every weight to kilograms", [
        "RIGHT(cell,2) = \"kg\" tells you the unit. LEFT(cell, LEN(cell)−3) keeps the number before ' kg'; for ' g' cut 2.",
        "VALUE turns the number text into a number; divide grams by 1000.",
        f"Put it together in one IF formula and try it on {l('Weight', rk)} and {l('Weight', rgm)} (worked example).",
        "With Text to Columns instead: split Weight at the Space, then =IF([@Unit]=\"g\",[@Number]/1000,[@Number])."])
    m.worked([(f"{lv('Weight', rk)} in kg", kg_fx(l("Weight", rk)), kg(lv("Weight", rk)), "dec1", "Already kg"),
              (f"{lv('Weight', rgm)} in kg", kg_fx(l("Weight", rgm)), kg(lv("Weight", rgm)), "dec1", "Grams ÷ 1000")],
             label="Worked example: one formula for both units")
    m.warn("Never add numbers in different units: 28,500 g counted as 28,500 kg is a lorry load, not a box of laptops.")
    for r in [8, 4, 11, 16]:
        m.num(f"Same steps on {l('Weight', r)} ({lv('Weight', r)}): weight in kg?", kg(lv("Weight", r)), "kg stays; g ÷ 1000.",
              fmt="dec1", formula=kg_fx(l("Weight", r)), data="tDeliv25")
    m.num("How many weights are in grams? Type =COUNTIF(tDeliv25[Weight],\"* g\").", countif_wild(DL.Weight, "* g"),
          "The Kano deliveries.", formula='=COUNTIF(tDeliv25[Weight],"* g")', data="tDeliv25")
    m.tf("Mixed units can be added once they are converted to one unit.", True, "Convert first.")

    # ------------------------------------------------------------------ 2.5.17
    m.sec("2.5.17", "Protecting Values at Import: Leading Zeros, Long IDs and Encoding")
    m.say("Excel guesses each column's type when it opens a file. A phone number loses its leading 0, an ID of 12 or more "
          "digits shows in scientific notation, and a UTF-8 file read with the wrong encoding garbles ₦. Fix these AT IMPORT. "
          "For numbers already damaged, TEXT(number, \"00000000000\") pads a phone number back to 11 digits, as text.")
    m.grid(["In the file", "Excel shows", "Fix"], [["08129876543", "8129876543", "Type Text, or =TEXT(x,\"00000000000\")"],
                                                   ["202501034544228", "2.02501E+14", "Type Text"],
                                                   ["Includes ₦5,000", "Includes â‚¦5,000", "File Origin: 65001 Unicode (UTF-8)"]],
           spans=[4, 3, 5], label="SuperMart_Deliveries_2025_DIRTY.csv")
    rp = 2
    practical(m, "Re-import the deliveries safely, and repair a damaged phone", [
        "Data › From Text/CSV › Module_2.5_Files › SuperMart_Deliveries_2025_DIRTY.csv › File Origin: 65001: Unicode (UTF-8).",
        "Transform Data › select Supplier_Phone and Waybill_No › Data Type: Text › Replace current › Close & Load.",
        f"On Data_Deliv25 (the careless import) {l('Supplier_Phone', rp)} shows {lv('Supplier_Phone', rp)}: =LEN gives 10.",
        "=TEXT(cell,\"00000000000\") puts the zero back (worked example)."])
    m.worked([("Digits left in the damaged phone", f"=LEN({l('Supplier_Phone', rp)})", len(str(lv("Supplier_Phone", rp))), "int",
               "Nigerian mobiles have 11"),
              ("Phone repaired as text", f'=TEXT({l("Supplier_Phone", rp)},"00000000000")', f"{lv('Supplier_Phone', rp):011d}", "gen", "")],
             label="Worked example: TEXT pads the zero back")
    m.warn("Excel keeps only 15 significant digits. A 16-digit number saved as a number loses its last digit for good.")
    for r in [3, 7]:
        m.short(f"Same steps on {l('Supplier_Phone', r)}: what does =TEXT({l('Supplier_Phone', r)},\"00000000000\") return?",
                f"{lv('Supplier_Phone', r):011d}", "11 digits with the leading 0.", data="tDeliv25")
    m.num(f"How many digits does the waybill number in {l('Waybill_No', 2)} have? Type =LEN({l('Waybill_No', 2)}).",
          len(str(lv("Waybill_No", 2))), "15: on the limit. One more digit would be lost.", formula=f"=LEN({l('Waybill_No', 2)})",
          data="tDeliv25")
    m.pick("Which File Origin keeps 'Includes ₦5,000' readable?", ["65001: Unicode (UTF-8)", "1252: Western European (Windows)"],
           "65001: Unicode (UTF-8)", "The file is UTF-8.")
    m.pick("At import, which type protects phone numbers and long IDs?", ["Text", "Whole Number", "Decimal Number", "Currency"],
           "Text", "Text keeps every digit and the leading 0.")

    # ------------------------------------------------------------------ 2.5.18
    m.sec("2.5.18", "Codes That Do Not Match the Lookup Table")
    m.say("An orphan code is a key (store, product or customer ID) with no matching row in its lookup table: lookups return #N/A "
          "and PivotTables show it as a separate item. Count every code against the master list before you look anything up: "
          "COUNTIF(master list, code) gives 0 when the code is not there.")
    practical(m, "Check the delivery Store_IDs against tStores", [
        f"{l('Store_ID', 2)} holds {lv('Store_ID', 2)}. =COUNTIF(tStores[Store_ID],{l('Store_ID', 2)}) gives 0: not in the list.",
        "The delivery note says ST05: a zero is missing. Correct it from the source document.",
        "Do NOT delete orphan rows: the cost is real. Correct the code, or list it for the owner."])
    m.worked([(f"Is {lv('Store_ID', 2)} in tStores?", f"=COUNTIF(tStores[Store_ID],{l('Store_ID', 2)})", 0, "int", "0 = orphan"),
              (f"Is {lv('Store_ID', 3)} in tStores?", f"=COUNTIF(tStores[Store_ID],{l('Store_ID', 3)})", 1, "int", "1 = found")],
             label="Worked example: COUNTIF against the master list")
    st13 = [i + 2 for i, v in enumerate(DL.Store_ID) if v == "ST13"][0]
    for r in [st13, 5, 13]:
        v = lv("Store_ID", r)
        m.num(f"Same steps on {l('Store_ID', r)} ({v}): =COUNTIF(tStores[Store_ID],{l('Store_ID', r)}).", int(v in set(ST.Store_ID)),
              "0 = orphan, 1 = found.", formula=f"=COUNTIF(tStores[Store_ID],{l('Store_ID', r)})", data="tDeliv25")
    m.num('How many deliveries carry the orphan code ST5? Type =COUNTIF(tDeliv25[Store_ID],"ST5").', countif_eq(DL.Store_ID, "ST5"),
          "One.", formula='=COUNTIF(tDeliv25[Store_ID],"ST5")', data="tDeliv25")
    m.mc("What should you do with an orphan row?", ["Delete it", "Correct the code from the source, or list it for the owner",
                                                     "Type any store", "Hide it"], "B", "The cost is real.")
    m.tf("A lookup on an orphan code returns #N/A.", True, "No match in the table.")

    # ------------------------------------------------------------------ 2.5.19
    m.sec("2.5.19", "Verifying a Clean Dataset")
    m.say("Control totals are agreed figures from the source system (row count, totals) that a cleaned dataset must match. "
          "Cleaning is finished only when EVERY control total matches. tSales25 is the cleaned table; the POS control totals "
          "are below.")
    m.grid(["Check", "POS control", "Clean data"], [["Rows", "3,312", "3,312"], ["Total Sales", "₦733,215,255", "₦733,215,255"],
                                                    ["Total Profit", "₦93,439,242", "₦93,439,242"],
                                                    ["Total Quantity", f"{int(S25.Quantity.sum()):,}", f"{int(S25.Quantity.sum()):,}"],
                                                    ["Distinct orders", f"{S25.Order_ID.nunique():,}", f"{S25.Order_ID.nunique():,}"]],
           spans=[4, 4, 4], label="POS control totals vs the cleaned table tSales25")
    practical(m, "Prove the clean table matches the POS", [
        "Each control total is one formula on tSales25. Type them beside the POS figures and subtract: every difference must be 0.",
        "Distinct orders: =COUNTA(UNIQUE(tSales25[Order_ID])). UNIQUE lists each Order_ID once and COUNTA counts the list. "
        "No-formula check: copy Order_ID to a new sheet › Data › Remove Duplicates › read the count.",
        "Sales difference from the POS figure (worked example)."])
    m.worked([("Total Sales minus the POS control", "=SUM(tSales25[Sales])-733215255", int(S25.Sales.sum()) - 733215255, N, "0 = match"),
              ("Distinct orders", "=COUNTA(UNIQUE(tSales25[Order_ID]))", int(S25.Order_ID.nunique()), "int",
               "UNIQUE lists, COUNTA counts")],
             label="Worked example: control totals")
    m.warn("Some Sales values were keyed 100 times too large. Totals will not match until they are corrected from the receipts.")
    m.num("Same steps: total Profit minus the POS control 93,439,242.", int(S25.Profit.sum()) - 93439242,
          "=SUM(tSales25[Profit])-93439242.", fmt="naira", formula="=SUM(tSales25[Profit])-93439242", data="tSales25")
    m.num("Same steps: the total Quantity of tSales25.", int(S25.Quantity.sum()), "=SUM(tSales25[Quantity]).",
          formula="=SUM(tSales25[Quantity])", data="tSales25")
    m.num("Same steps: rows minus the POS control 3,312. Type =ROWS(tSales25)-3312.", len(S25) - 3312, "0.",
          formula="=ROWS(tSales25)-3312", data="tSales25")
    m.num("Distinct orders in tSales25 (Remove Duplicates on a copy of Order_ID, or the POS figure).", int(S25.Order_ID.nunique()),
          "1,687 orders.", data="tSales25")
    m.tf("Cleaning is finished when the sheet looks tidy.", False, "When every control total matches.")
    m.mc("What is a control total?", ["A chart", "An agreed figure from the source that the clean data must match", "A cell style",
                                      "A PivotTable"], "B", "Row counts and totals from the source system.")
