"""Edition 4 · Week 1 · extra practice for Modules 1.5 - 1.9.

1.5 - 1.6  still NO formulas: Name Box, status bar, Find All, sort and count by eye.
1.7        Excel tables with structured references (tSales[Sales]); sort, filter, Remove Duplicates.
1.8        formulas and the seven functions taught in 1.8 (SUM, AVERAGE, COUNT, COUNTA, MAX, MIN, COUNTIF) on plain ranges
           and other-sheet references (Data_Sales, Data_Students, rStores18).
1.9        the tidy laws checked with counts on tDirtySales.
Every student formula repeats the practical directly above it with one thing changed.
"""
from __future__ import annotations

import pandas as pd

import w1_data as W
from v4w1a import naira, nm, pc
from v4w1x_a import STAT, practical as _practical

SA = W.table("tSales")
SU = W.table("tStudents")
ST = W.table("tStores25")
DI = W.table("tDirtySales")
NS, NU, ND = len(SA) + 1, len(SU) + 1, len(DI) + 1          # last Excel row of each data sheet
SC = dict(zip(SA.columns, "ABCDEFGHIJK"))                    # Data_Sales columns
UC = dict(zip(SU.columns, "ABCDEFGHIJ"))                     # Data_Students columns
DC = dict(zip(DI.columns, "ABCDEFGHI"))                      # Data_DirtySales columns
TC = dict(zip(ST.columns, "ABCDEFGHIJ"))                     # Data_Stores25 columns


def sr(col):
    return f"Data_Sales!{SC[col]}2:{SC[col]}{NS}"


def ur(col):
    return f"Data_Students!{UC[col]}2:{UC[col]}{NU}"


def practical(m, title, steps, formulas=True):
    if formulas:
        m.steps(steps, label="PRACTICAL  ·  " + title + "  (do it together in Excel)")
    else:
        _practical(m, title, steps)


def nnum(s):
    return int(sum(isinstance(v, (int, float)) and not pd.isna(v) for v in s))


def nfill(s):
    return int(s.notna().sum())


# ====================================================================== 1.5 (no formulas)
def x151(m, k):
    practical(m, "Excel as a grid of cells: read values by address", [
        "Every cell has an address: column letter + row number. E5 = column E, row 5.",
        "Go to sheet Data_Stores25. Click the Name Box (left of the Formula Bar), type E5 and press Enter.",
        f"The Formula Bar shows {ST.Sales[3]}: the Sales of {ST.Store_Name[3]} (row 5 = the 4th store)."], formulas=False)
    m.worked([("Data_Stores25!E5", "(Name Box: E5, Enter)", ST.Sales[3], "naira", ST.Store_Name[3])],
             label="Worked example: jump to a cell and read it")
    for cell, i, col, fmt in [("F5", 3, "Profit", "naira"), ("G9", 7, "Orders", "int"), ("H2", 0, "Target", "naira"),
                              ("E13", 11, "Sales", "naira")]:
        m.num(f"Same steps: on Data_Stores25 jump to {cell}. What number is in it?", ST[col][i], f"{cell} = {col} of "
              f"{ST.Store_Name[i]}.", fmt=fmt, data="tStores25")
    m.short("On Data_Stores25, what text is in cell B8?", ST.Store_Name[6], "Column B = Store_Name, row 8 = the 7th store.",
            data="tStores25")
    m.mc("What is Excel mainly used for?", ["Organising and calculating data in rows and columns", "Editing photos",
                                            "Sending email", "Browsing the web"], "A", "A spreadsheet.")


def x152(m, k):
    for s, a in [("XLOOKUP and dynamic arrays (FILTER, UNIQUE)", "Excel 2021 / Microsoft 365"),
                 ("Power Query (Get & Transform) built in", "Excel 2016 and later"),
                 ("Monthly new features through a subscription", "Microsoft 365"),
                 ("A one-time purchase that never gets new functions", "Excel 2019")]:
        m.pick(f"Which edition? {s}", ["Excel 2016 and later", "Excel 2019", "Excel 2021 / Microsoft 365", "Microsoft 365"], a, f"{a}.")
    m.tf("All the files in this bootcamp open in Excel 2021 without repair messages.", True,
         "They use only features Excel 2021 understands.")
    m.mc("Where do you see your Excel version?", ["File › Account › About Excel", "Home › Styles", "Data › Sort", "View › Zoom"], "A",
         "File › Account.")


def x153(m, k):
    for s, a in [("Works in a browser with no install", "Excel for the web"), ("Has the full Power Query editor and all add-ins", "Desktop (Windows)"),
                 ("Uses Cmd instead of Ctrl for most shortcuts", "Mac"), ("Free with a Microsoft account, fewer features", "Excel for the web")]:
        m.pick(f"Which platform? {s}", ["Excel for the web", "Desktop (Windows)", "Mac"], a, f"{a}.")
    m.tf("The bootcamp's step-by-step instructions are written for Excel desktop on Windows.", True, "Mac users swap Ctrl for Cmd.")


def x154(m, k):
    for s, a in [("A normal workbook with no macros", ".xlsx"), ("A workbook with VBA macros", ".xlsm"),
                 ("Plain text, one sheet, no formatting or formulas kept", ".csv"), ("Very old format, 65,536 rows max", ".xls"),
                 ("Binary format, smaller and faster for huge files", ".xlsb"), ("The raw SuperMart export you receive by email", ".csv")]:
        m.pick(f"Which file format? {s}", [".xlsx", ".xlsm", ".xls", ".xlsb", ".csv"], a, f"{a}.")
    m.tf("Saving a workbook as .csv keeps all its sheets.", False, "CSV keeps only the active sheet, as plain text.")
    m.mc("You received data as .csv and added formulas and formatting. How should you save your work?",
         ["Save as .csv again", "File › Save As › Excel Workbook (.xlsx)", "Print it", "Close without saving"], "B",
         "CSV would throw away formulas and formatting.")


def x155(m, k):
    m.do([("File › Save As › Browse. Choose a folder you can find again (e.g. Documents › ETEH Bootcamp).", "The Save As box"),
          ("Name the file ETEH_Week1_YourName and keep the type Excel Workbook (*.xlsx).", "No spaces needed; the name says what and who"),
          ("Press Ctrl+S after every few steps from now on.", "The title bar shows the name")])
    for s, a in [("Ctrl+S", "Save"), ("F12", "Save As"), ("Ctrl+N", "New workbook"), ("Ctrl+O", "Open"), ("Ctrl+W", "Close the workbook")]:
        m.pick(f"What does {s} do?", ["Save", "Save As", "New workbook", "Open", "Close the workbook"], a, f"{s} = {a}.")
    m.tf("Saving a working copy under a new name protects the original raw data.", True, "Never overwrite the raw file.")


def x156(m, k):
    for s, a in [("Saves every few seconds to OneDrive or SharePoint", "AutoSave"),
                 ("Recovers an unsaved file after Excel crashes", "AutoRecover"),
                 ("Opens yesterday's copy of a OneDrive file", "Version History")]:
        m.pick(f"Which feature? {s}", ["AutoSave", "AutoRecover", "Version History"], a, f"{a}.")
    m.mc("Where do you open an older version of a OneDrive workbook?", ["File › Info › Version History", "Home › Format",
                                                                        "Data › Refresh All", "Review › Protect"], "A",
         "File › Info › Version History.")
    m.tf("AutoSave works on a file saved only on your computer's C: drive.", False, "AutoSave needs OneDrive or SharePoint.")


def x157(m, k):
    for s, a in [("Shows the address of the active cell", "Name Box"), ("Shows what is really in the active cell", "Formula Bar"),
                 ("Tabs such as Home, Insert, Data", "Ribbon"), ("Sum, Average and Count of selected cells", "Status bar"),
                 ("Data_Stores25, Data_Sales ...", "Sheet tabs")]:
        m.pick(f"Which part of the Excel window? {s}", ["Name Box", "Formula Bar", "Ribbon", "Status bar", "Sheet tabs"], a, f"{a}.")


def x158(m, k):
    for s, a in [("Sort & Filter", "Data"), ("Freeze Panes", "View"), ("Conditional Formatting", "Home"), ("PivotTable", "Insert"),
                 ("Remove Duplicates", "Data"), ("Page Orientation", "Page Layout"), ("Insert Function (fx)", "Formulas"),
                 ("Spelling", "Review")]:
        m.pick(f"Which ribbon tab holds {s}?", ["Home", "Insert", "Page Layout", "Formulas", "Data", "Review", "View"], a, f"{a} tab.")


def x159(m, k):
    m.do([("Press and release Alt: letters appear on the tabs (KeyTips).", "H for Home, N for Insert, A for Data ..."),
          ("Press A (Data), then S, then S? Read the letters on screen to reach Sort.", "Each press shows the next letters"),
          ("Right-click Sort › Add to Quick Access Toolbar.", "A Sort button appears at the very top")])
    for s, a in [("Alt, H", "Home tab"), ("Alt, A", "Data tab"), ("Alt, N", "Insert tab"), ("Alt, W", "View tab")]:
        m.pick(f"Which tab opens with {s}?", ["Home tab", "Data tab", "Insert tab", "View tab"], a, f"{a}.")


def x1510(m, k):
    for s, a in [("Add the author name to a workbook", "File › Info › Properties"), ("See recent files", "File › Open"),
                 ("Change Excel options", "File › Options"), ("Print preview", "File › Print")]:
        m.pick(f"Where in Backstage view? {s}", ["File › Info › Properties", "File › Open", "File › Options", "File › Print"], a, f"{a}.")
    m.short("Open File › Info on THIS workbook. Who is shown as the Author? (Type it exactly.)", "ETEH Ltd - Eaglet2EagleHub Limited",
            "File › Info › Related People › Author.", alts=("ETEH Ltd",))


def x1511(m, k):
    practical(m, "the Name Box jumps; the Formula Bar shows what is really there", [
        f"Go to Data_Sales. Type H2 in the Name Box and press Enter: the Formula Bar shows {SA.Sales[0]} (the first sales line).",
        f"Type D2: the Formula Bar shows the customer, {SA.Customer_Name[0]}.",
        f"Type A{NS}: the last Row_ID ({SA.Row_ID.iloc[-1]}). The Name Box can jump anywhere instantly."], formulas=False)
    m.worked([("Data_Sales!H2", "(Name Box: H2)", SA.Sales[0], "naira", "First sales line"),
              (f"Data_Sales!A{NS}", f"(Name Box: A{NS})", SA.Row_ID.iloc[-1], "int", "Last Row_ID")],
             label="Worked example: Name Box jumps on Data_Sales")
    for r, col, fmt in [(100, "Sales", "naira"), (500, "Quantity", "int"), (2500, "Profit", "naira"), (NS, "Sales", "naira")]:
        m.num(f"Same steps: jump to Data_Sales!{SC[col]}{r}. What number is there?", SA[col].iloc[r - 2], f"{col} on row {r}.",
              fmt=fmt, data="tSales")
    m.short(f"Jump to Data_Sales!E{NS // 2}. Which store is it?", SA.Store_Name.iloc[NS // 2 - 2], "Column E = Store_Name.",
            data="tSales")
    m.short("Jump to Data_Students!B2. Which faculty is the first student in?", SU.Faculty[0], "Column B = Faculty.", data="tStudents")


def x1512(m, k):
    for col, ans in [("Sales", "H"), ("Profit", "K"), ("Store_Name", "E"), ("Discount", "J")]:
        m.short(f"On Data_Sales, which column letter holds {col}? (Look at the header row.)", ans, f"{col} is column {ans}.", data="tSales")
    for col in ("Final_Score", "At_Risk"):
        m.short(f"On Data_Students, which column letter holds {col}?", UC[col], f"Column {UC[col]}.", data="tStudents")
    m.mc("How do you select the whole of column H at once?", ["Click the letter H in the column header", "Double-click H2",
                                                              "Press F4", "Type H in a cell"], "A", "Click the header letter.")


def x1513(m, k):
    practical(m, "status bar statistics on a big dataset", [
        f"Go to Data_Students. Type {ur('Final_Score').split('!')[1]} in the Name Box and press Enter (all {len(SU):,} final scores).",
        f"Read the status bar: Average {SU.Final_Score.mean():.2f}, Count {len(SU):,}, Sum {SU.Final_Score.sum():,}.",
        "Right-click the status bar and tick Minimum and Maximum if they are not shown."], formulas=False)
    m.worked([("Average final score", "(status bar Average)", SU.Final_Score.mean(), "dec2", ""),
              ("Students counted", "(status bar Count)", len(SU), "int", "")], label=f"Worked example: Data_Students {ur('Final_Score')}")
    for col, stat, fmt in [("Final_Score", "Maximum", "int"), ("Final_Score", "Minimum", "int"),
                           ("Study_Hours_Wk", "Average", "dec1"), ("Lecture_Attendance_Pct", "Average", "dec1"),
                           ("Study_Hours_Wk", "Maximum", "int")]:
        rng = ur(col).split("!")[1]
        m.num(f"Same steps: on Data_Students select {rng} ({col}) with the Name Box. What {stat} does the status bar show?",
              STAT[stat](SU[col]), f"{stat} of {col}.", fmt=fmt, data="tStudents")
    rng = sr("Sales").split("!")[1]
    m.num(f"On Data_Sales select {rng} (Sales). What Sum does the status bar show?", SA.Sales.sum(), "All sales 2022-2025.",
          data="tSales")


def x1514(m, k):
    first_blank = int(DI.index[DI.isna().all(axis=1)][0]) + 2
    practical(m, "Ctrl+Arrow finds the edge of the data", [
        "Ctrl+Down Arrow jumps to the last filled cell before a gap. On tidy data that is the last row.",
        f"Go to Data_Sales, click A1, press Ctrl+Down Arrow: you land on row {NS}, so there are {NS - 1:,} records.",
        f"Go to Data_DirtySales, click A1, press Ctrl+Down Arrow: you stop at row {first_blank - 1}, because row {first_blank} is "
        "blank. That is why blank rows are a tidy-data problem (Module 1.9)."], formulas=False)
    m.worked([("Last row of Data_Sales", "(A1, Ctrl+Down)", NS, "int", f"{NS - 1:,} records + header"),
              ("Stop row on Data_DirtySales", "(A1, Ctrl+Down)", first_blank - 1, "int", "A blank row breaks the jump")],
             label="Worked example: find the last row")
    m.num("Same steps on Data_Students: click A1 and press Ctrl+Down Arrow. Which row number do you land on?", NU,
          "The last student.", data="tStudents")
    m.num("Same steps on Data_Stores25: which row number?", 13, "12 stores + header.", data="tStores25")
    m.num("On Data_Students, press Ctrl+Right Arrow from A1. The column you land on is the 10th. How many columns (variables) "
          "does the dataset have?", 10, "A to J = 10 columns.", data="tStudents")
    m.mc("What is the last column of a worksheet?", ["XFD", "ZZZ", "IV", "AAA"], "A", "16,384 columns end at XFD.")


def x1515(m, k):
    for s, a in [("Back to A1", "Ctrl+Home"), ("To the last used cell", "Ctrl+End"), ("Down one screen", "Page Down"),
                 ("Next sheet", "Ctrl+Page Down"), ("Select to the end of the data downwards", "Ctrl+Shift+Down Arrow")]:
        m.pick(f"Which shortcut? {s}", ["Ctrl+Home", "Ctrl+End", "Page Down", "Ctrl+Page Down", "Ctrl+Shift+Down Arrow"], a, f"{a}.")
    for sh, cell in [("Data_Sales", f"K{NS}"), ("Data_Students", f"J{NU}"), ("Data_Stores25", "J13")]:
        m.short(f"On {sh}, press Ctrl+End. Which cell address does the Name Box show?", cell, "The bottom-right used cell.",
                data={"Data_Sales": "tSales", "Data_Students": "tStudents", "Data_Stores25": "tStores25"}[sh])


def x1516(m, k):
    n = len(k.b.sheets) if hasattr(k.b, "sheets") else None
    m.num("Count the sheet tabs at the bottom of THIS workbook (scroll the tabs if needed). How many are there?",
          15, "Start_Here + 9 module sheets + 4 Data_ sheets + Solutions = 15.")
    m.short("What is the name of the LAST sheet tab?", "Solutions", "Answers live only on the Solutions sheet.")
    m.short("Which sheet holds the Kingsway student list? Type the sheet name.", "Data_Students", "Data_ sheets hold raw data.")
    for s, a in [("Rename a sheet", "Double-click its tab"), ("Add a sheet", "Shift+F11 or the + button"),
                 ("Move to the next sheet", "Ctrl+Page Down"), ("Copy a sheet", "Ctrl+drag its tab")]:
        m.pick(f"How do you {s.lower()}?", ["Double-click its tab", "Shift+F11 or the + button", "Ctrl+Page Down", "Ctrl+drag its tab"],
               a, f"{a}.")


def x1517(m, k):
    for s, a in [("Make the ribbon show only tab names", "Ctrl+F1"), ("Zoom in", "Ctrl + mouse wheel"),
                 ("Hide gridlines", "View › Gridlines"), ("Add your own tab", "File › Options › Customize Ribbon")]:
        m.pick(f"How? {s}", ["Ctrl+F1", "Ctrl + mouse wheel", "View › Gridlines", "File › Options › Customize Ribbon"], a, f"{a}.")
    m.tf("Hiding gridlines changes the data.", False, "It only changes the view.")


# ====================================================================== 1.6 (no formulas)
def x161(m, k):
    for s, a in [("Typed 2025-03-18", "Date (right-aligned)"), ("Typed Lagos - Ikeja", "Text (left-aligned)"),
                 ("Typed 146388345", "Number (right-aligned)"), ("Typed 08031234567 (a phone number)", "Number: the leading 0 is lost"),
                 ("Typed '08031234567 (with an apostrophe first)", "Text (left-aligned)")]:
        m.pick(f"How does Excel store it? {s}", ["Date (right-aligned)", "Text (left-aligned)", "Number (right-aligned)",
                                                 "Number: the leading 0 is lost"], a, f"{a}.")
    m.mc("Which date format is safest to type in any country?", ["yyyy-mm-dd (2025-03-18)", "dd/mm/yy", "mm/dd/yy", "18th March"], "A",
         "ISO dates are never misread.")


def x162(m, k):
    i = int(DI.index[DI.Sales.map(type) == str][0])
    j = int(DI.index[DI.Sales.map(type) == int][0])
    practical(m, "spot text that looks like a number", [
        f"Go to Data_DirtySales and jump to G{j + 2}: {DI.Sales[j]} sits on the RIGHT of the cell: a real number.",
        f"Jump to G{i + 2}: '{DI.Sales[i]}' sits on the LEFT: it is text. Excel cannot add it up.",
        "Select both cells (Ctrl+click) and look at the status bar: Count = 2 but Sum counts only the real number."], formulas=False)
    m.worked([(f"Data_DirtySales!G{j + 2}", "(click it)", DI.Sales[j], "naira", "Number: right-aligned"),
              (f"Data_DirtySales!G{i + 2}", "(click it)", DI.Sales[i], "text", "Text: left-aligned")],
             label="Worked example: number or text?")
    texts = DI.index[DI.Sales.map(type) == str][1:4]
    for t in texts:
        m.pick(f"Same steps: is Data_DirtySales!G{int(t) + 2} a number or text?", ["Number", "Text"], "Text",
               f"'{DI.Sales[t]}' has a ₦ sign and commas typed in.", data="tDirtySales")
    m.pick(f"Is Data_DirtySales!G{j + 3} a number or text?", ["Number", "Text"], "Number" if isinstance(DI.Sales[j + 1], int) else "Text",
           "Check the alignment.", data="tDirtySales")
    m.pick("Which data type is TRUE?", ["Number", "Text", "Date", "Logical (Boolean)", "Error", "Blank"], "Logical (Boolean)", "TRUE/FALSE.")
    m.pick("Which data type is #DIV/0!?", ["Number", "Text", "Date", "Logical (Boolean)", "Error", "Blank"], "Error", "An error value.")


def x163(m, k):
    for s, a in [("Edit inside a cell", "F2"), ("Cancel what you are typing", "Esc"), ("Clear the contents only", "Delete"),
                 ("Clear contents AND formats", "Home › Clear › Clear All"), ("Undo", "Ctrl+Z")]:
        m.pick(f"Which key or command? {s}", ["F2", "Esc", "Delete", "Home › Clear › Clear All", "Ctrl+Z"], a, f"{a}.")


def x164(m, k):
    for s, a in [("Insert a row above the active cell", "Ctrl+Shift+= (or right-click › Insert)"),
                 ("Delete the selected rows", "Ctrl+- (minus)"), ("Hide a column", "Ctrl+0 or right-click › Hide"),
                 ("Fit a column to its contents", "Double-click the right edge of the column header")]:
        m.pick(f"How? {s}", ["Ctrl+Shift+= (or right-click › Insert)", "Ctrl+- (minus)", "Ctrl+0 or right-click › Hide",
                             "Double-click the right edge of the column header"], a, f"{a}.")
    m.tf("Hidden rows are deleted from the data.", False, "They are only hidden; unhide to see them again.")


def x165(m, k):
    for s, a in [("Paste only the numbers, not the formulas", "Values"), ("Paste only the colours and number formats", "Formats"),
                 ("Turn a column into a row", "Transpose"), ("Paste the column widths", "Column widths")]:
        m.pick(f"Which Paste Special option? {s}", ["Values", "Formats", "Transpose", "Column widths"], a, f"{a}.")
    m.short("What shortcut opens the Paste Special box? (Type it like Ctrl+Alt+V.)", "Ctrl+Alt+V", "Ctrl+Alt+V.")


def x166(m, k):
    practical(m, "predict what AutoFill will write", [
        "Type Mon in a cell and drag the fill handle 9 cells down: Mon, Tue, ... the 10th cell shows Wed.",
        "Type 1 and 3 in two cells, select both, drag down: Excel continues the step of 2 (5, 7, 9 ...).",
        "Type Jan and drag 13 cells: after Dec it starts again at Jan."], formulas=False)
    for q, a, why in [("Type 5 and 10 in two cells, select both, drag down. What is the 6th number?", 30, "Step of 5: 5, 10, 15, 20, 25, 30."),
                      ("Type 100 and 90, select both, drag down. What is the 5th number?", 60, "Step of −10."),
                      ("Type 2 and 4, select both, drag down. What is the 10th number?", 20, "Step of 2.")]:
        m.num(q, a, why)
    for q, a in [("Type Jan and drag down 13 cells. What does the 14th cell show?", "Feb"),
                 ("Type Q1 and drag down 4 cells. What does the 5th cell show?", "Q1"),
                 ("Type Monday and drag down 6 cells. What does the 7th cell show?", "Sunday")]:
        m.short(q, a, "AutoFill repeats the list.")


def x167(m, k):
    names = ST.Store_Name.tolist()
    practical(m, "Flash Fill: show one example, Excel does the rest", [
        "Next to a column of store names type the city of the first one (Lagos) and press Enter.",
        "Start typing the second (Lagos) and press Ctrl+E: Excel fills every row by copying your pattern.",
        "Check a few results: Flash Fill guesses, so look for mistakes."], formulas=False)
    for nme in (names[3], names[6], names[9], names[11]):
        m.short(f"If Flash Fill copies 'the city before ' - '', what does it give for '{nme}'?", nme.split(" - ")[0], "The part before ' - '.")
    m.short("And 'the area after ' - '' for 'Abuja - Garki'?", "Garki", "The part after ' - '.")


def x168(m, k):
    for q, opts, a in [("0.125 formatted as Percentage with 1 decimal shows ...", ["12.5%", "0.1%", "125%", "1.25%"], "A"),
                       ("1234567 with the format #,##0 shows ...", ["1,234,567", "1234567.00", "1.23E+06", "₦1,234,567"], "A"),
                       ("0.2 formatted as Percentage with 0 decimals shows ...", ["20%", "0%", "2%", "0.2%"], "A"),
                       ("1234.5 with the format 0.00 shows ...", ["1234.50", "1,234", "1234.5%", "1,234.50"], "A"),
                       ("Formatting changes what is stored in the cell.", ["False: only how it looks", "True"], "A")]:
        m.mc(q, opts, a, "Ctrl+1 changes the look, not the value.")


def x169(m, k):
    practical(m, "same value, different formats", [
        f"Data_Stores25!E2 holds {ST.Sales[0]}. Press Ctrl+1 › Number › Currency (₦) to show {naira(ST.Sales[0])}.",
        f"Data_Stores25!J2 holds {ST.Attainment[0]:.6f}... Formatted as % with 1 decimal it shows {pc(ST.Attainment[0])}.",
        "The Formula Bar still shows the full value: formatting only changes the look."], formulas=False)
    for i in (1, 5, 8):
        m.num(f"Click Data_Stores25!J{i + 2} (Attainment, formatted as %). What percentage does it show? (Type it, e.g. 103.1%.)",
              ST.Attainment[i], "Read the cell.", fmt="pct", data="tStores25")
    m.mc("Which format suits 2025-03-18?", ["Date (yyyy-mm-dd)", "Currency", "Percentage", "Text"], "A", "Dates as ISO dates.")


def x1610(m, k):
    m.tf("Merged cells break sorting and filtering.", True, "Use Center Across Selection instead.")
    m.mc("What should you use instead of Merge & Center for a title?",
         ["Ctrl+1 › Alignment › Center Across Selection", "Merge & Center anyway", "Delete the title", "Wrap Text"], "A", "No merge needed.")
    m.mc("Wrap Text does what?", ["Shows long text on several lines inside one cell", "Deletes text", "Merges cells", "Hides text"],
         "A", "Wrap Text keeps it in one cell.")


def x1611(m, k):
    practical(m, "conditional formatting shows the problem at a glance", [
        "On Data_Stores25 select F2:F13 (Profit). Home › Conditional Formatting › Highlight Cells Rules › Less Than › 0 › OK.",
        f"Five cells turn red: the {int((ST.Profit < 0).sum())} loss-making stores.",
        "Remove it afterwards: Home › Conditional Formatting › Clear Rules › Clear Rules from Selected Cells."], formulas=False)
    for col, rule, val, n in [("J", "Less Than", "0.9 (90%)", int((ST.Attainment < 0.9).sum())),
                              ("J", "Greater Than", "1 (100%)", int((ST.Attainment > 1).sum())),
                              ("I", "Greater Than", "0.15 (15%)", int((ST.Margin > 0.15).sum())),
                              ("G", "Greater Than", "150", int((ST.Orders > 150).sum()))]:
        m.num(f"Same steps on Data_Stores25 {col}2:{col}13: {rule} {val}. How many cells are highlighted?", n,
              "Count the coloured cells.", data="tStores25")


def x1612(m, k):
    m.do([("On Data_Sales click cell A2, then View › Freeze Panes › Freeze Panes.", "Row 1 stays on screen"),
          (f"Press Ctrl+Down Arrow to go to row {NS}.", "The header row is still visible at the top"),
          ("View › Freeze Panes › Unfreeze Panes.", "Back to normal")], data="tSales")
    m.mc("To keep row 1 AND column A visible, click which cell before Freeze Panes?", ["B2", "A1", "A2", "B1"], "A",
         "Excel freezes everything above and left of the active cell.")


def x1613(m, k):
    for s, a in [("Print every page with the header row", "Page Layout › Print Titles › Rows to repeat at top"),
                 ("Fit all columns on one page width", "File › Print › Fit All Columns on One Page"),
                 ("Turn the page sideways", "Page Layout › Orientation › Landscape"), ("See where pages break", "View › Page Break Preview")]:
        m.pick(f"How? {s}", ["Page Layout › Print Titles › Rows to repeat at top", "File › Print › Fit All Columns on One Page",
                             "Page Layout › Orientation › Landscape", "View › Page Break Preview"], a, f"{a}.")


def x1614(m, k):
    v = DI.Store_Name.dropna()
    practical(m, "Find All counts exact spellings", [
        "On Data_DirtySales press Ctrl+F › Options. Tick Match case and Match entire cell contents.",
        f"Find what: Lagos - Lekki › Find All. The box lists {int((v == 'Lagos - Lekki').sum())} cells.",
        "Untick Match case and Find All again: the count grows, because lower-case and capital spellings are found too."], formulas=False)
    m.worked([("'Lagos - Lekki' (Match case)", "(Ctrl+F › Find All)", int((v == "Lagos - Lekki").sum()), "int", "Proper spelling only"),
              ("'lagos - lekki' (no Match case)", "(Ctrl+F › Find All)", int((v.str.lower() == "lagos - lekki").sum()), "int",
               "All spellings")], label="Worked example: Find All with and without Match case")
    for nme in ("Jos - Rayfield", "Uyo - Ewet", "Abuja - Garki"):
        m.num(f"Same steps: Find All '{nme}' WITH Match case and Match entire cell contents. How many cells?",
              int((v == nme).sum()), "Proper spelling only.", data="tDirtySales")
        m.num(f"Now untick Match case: how many cells for '{nme}'?", int((v.str.lower() == nme.lower()).sum()), "All spellings.",
              data="tDirtySales")


# ====================================================================== 1.8 (formulas)
def x181(m, k):
    t = m.tables["rStores18"]
    b = ST
    c = t.cell
    practical(m, "a cell formula: how far is each store from its target?", [
        "QUESTION: by how much did each store miss or beat its target? Gap = Sales − Target.",
        f"For Lagos - Ikeja (row {t.first_row}) click an empty cell and type ={c(0, 'Sales')}-{c(0, 'Target')}, then Enter.",
        f"Result {naira(b.Sales[0] - b.Target[0])}: positive, so Ikeja beat its target. A negative result = below target."])
    m.worked([("Gap to target, Lagos - Ikeja", f"={c(0, 'Sales')}-{c(0, 'Target')}", b.Sales[0] - b.Target[0], "naira", "Above target")],
             label="Worked example: Sales minus Target with cell references")
    for i in (2, 6, 8, 11):
        f = f"={c(i, 'Sales')}-{c(i, 'Target')}"
        m.num(f"Same steps for {b.Store_Name[i]}: type {f}; a negative answer means below target.", b.Sales[i] - b.Target[i],
              "Sales minus Target.", formula=f, data="rStores18")
    f = f"={c(3, 'Sales')}-{c(3, 'Profit')}"
    m.num(f"Cost of {b.Store_Name[3]} = Sales − Profit: type {f}.", b.Sales[3] - b.Profit[3], "Sales minus profit.", formula=f,
          data="rStores18")


def x182(m, k):
    practical(m, "SUM gets information out of a big dataset", [
        f"QUESTION: how much did SuperMart sell in four years (2022-2025)? The data is {len(SA):,} lines on Data_Sales.",
        "Click an empty cell here. Type =SUM( then click the Data_Sales tab, click H2, press Ctrl+Shift+Down Arrow, type ) and Enter.",
        f"Excel writes =SUM({sr('Sales')}) and shows {naira(SA.Sales.sum())}: {len(SA):,} raw lines turned into one answer.",
        "Click the result: the Formula Bar shows the formula, so anyone can check how the number was made."])
    m.worked([("All sales 2022-2025", f"=SUM({sr('Sales')})", SA.Sales.sum(), "naira", f"{len(SA):,} lines added")],
             label="Worked example: SUM on another sheet")
    for col, fmt, txt in [("Profit", "naira", "total profit"), ("Quantity", "int", "total items sold")]:
        f = f"=SUM({sr(col)})"
        m.num(f"Same steps: {txt}. Type {f}.", SA[col].sum(), f"SUM of column {SC[col]}.", fmt=fmt, formula=f, data="tSales")
    f = f"=SUM({ur('Study_Hours_Wk')})"
    m.num(f"Same steps on the students: total weekly study hours of all students. Type {f}.", SU.Study_Hours_Wk.sum(),
          "SUM of column G.", formula=f, data="tStudents")
    m.mc("SUM(H2:H9995) means ...", ["add every cell from H2 down to H9995", "add H2 and H9995 only", "count the cells", "the biggest value"],
         "A", "The colon means 'to'.")


def x183(m, k):
    t = m.tables["rStores18"]
    practical(m, "combine functions in one formula: profit per order", [
        "A function inside a formula: profit per order = total profit ÷ total orders.",
        f"Type =SUM({t.rng('Profit')})/SUM({t.rng('Orders')}) and press Enter.",
        f"Result {naira(ST.Profit.sum() / ST.Orders.sum())}: what the chain keeps, on average, from each customer order."])
    m.worked([("Profit per order", f"=SUM({t.rng('Profit')})/SUM({t.rng('Orders')})", ST.Profit.sum() / ST.Orders.sum(), "naira", "")],
             label="Worked example: SUM ÷ SUM")
    f = f"=SUM({t.rng('Sales')})/SUM({t.rng('Target')})"
    m.num(f"Same steps: chain attainment (total sales ÷ total target). Type {f}.", ST.Sales.sum() / ST.Target.sum(),
          "SUM(Sales) ÷ SUM(Target).", fmt="pct", formula=f, data="rStores18")
    for a_, b_, txt in [("Sales", "Quantity", "average sales per item sold"), ("Profit", "Quantity", "average profit per item sold")]:
        f = f"=SUM({sr(a_)})/SUM({sr(b_)})"
        m.num(f"On Data_Sales: {txt}. Type {f}.", SA[a_].sum() / SA[b_].sum(), f"{a_} ÷ items.", formula=f, data="tSales")


def x184(m, k):
    for q, opts, a in [("You type SUM(E16:E27) without =. What does the cell show?", ["The text SUM(E16:E27)", "The total", "#NAME?", "0"], "A"),
                       ("Which is a correctly written formula?", ["=E16-F16", "E16-F16=", "(E16-F16)", "E16 minus F16"], "A"),
                       ("A formula's result appears in the cell; where do you see the formula itself?", ["The Formula Bar", "The status bar",
                                                                                                          "The Name Box", "The sheet tab"], "A"),
                       ("Which part of =SUM(E16:E27) is the argument?", ["E16:E27", "SUM", "=", "The brackets"], "A")]:
        m.mc(q, opts, a, "See the formula structure above.")


def x185(m, k):
    practical(m, "BODMAS with real numbers", [
        "Excel works out Brackets, then powers (^), then × and ÷, then + and −.",
        "Average of two store sales: =(E16+E17)/2 adds first because of the brackets. Without them, =E16+E17/2 halves only E17."])
    t = m.tables["rStores18"]
    c = t.cell
    m.worked([("Average of the two Lagos stores (right)", f"=({c(0, 'Sales')}+{c(1, 'Sales')})/2", (ST.Sales[0] + ST.Sales[1]) / 2, "naira", ""),
              ("Without brackets (wrong)", f"={c(0, 'Sales')}+{c(1, 'Sales')}/2", ST.Sales[0] + ST.Sales[1] / 2, "naira", "Divides only Lekki")],
             label="Worked example: brackets change the answer")
    for f, v in [("=(20+10)*3", 90), ("=20+10*3", 50), ("=50-10*2", 30), ("=(100-20)/4", 20), ("=2^3*5", 40), ("=(6+4)^2", 100)]:
        m.num(f"Type {f}. What does Excel show?", v, "Brackets, powers, × ÷, then + −.", formula=f)
    f = f"=({c(4, 'Sales')}+{c(5, 'Sales')})/2"
    m.num(f"Average sales of {ST.Store_Name[4]} and {ST.Store_Name[5]}: type {f}.", (ST.Sales[4] + ST.Sales[5]) / 2, "Brackets first.",
          formula=f, data="rStores18")


def x186(m, k):
    practical(m, "point at a cell on another sheet", [
        "A reference to another sheet is SheetName!Cell. Type = then click the Data_Stores25 tab, click E5, press Enter.",
        f"Excel writes =Data_Stores25!E5 and shows {naira(ST.Sales[3])} ({ST.Store_Name[3]})."])
    m.worked([("Sales of the 4th store", "=Data_Stores25!E5", ST.Sales[3], "naira", ST.Store_Name[3])],
             label="Worked example: an other-sheet reference")
    for ref, i, col, fmt in [("Data_Stores25!F9", 7, "Profit", "naira"), ("Data_Stores25!G4", 2, "Orders", "int")]:
        m.num(f"Same steps: type ={ref}.", ST[col][i], f"{col} of {ST.Store_Name[i]}.", fmt=fmt, formula=f"={ref}", data="tStores25")
    m.num("Type =Data_Sales!H2.", SA.Sales[0], "First sales line.", formula="=Data_Sales!H2", data="tSales")
    m.num("Type =Data_Stores25!E2-Data_Stores25!H2 (Sales − Target of Lagos - Ikeja, from the data sheet).", ST.Sales[0] - ST.Target[0],
          "Two other-sheet references.", formula="=Data_Stores25!E2-Data_Stores25!H2", data="tStores25")
    m.pick("Which is an absolute reference?", ["$E$16", "E16", "E$16", "$E16"], "$E$16", "Both column and row locked.")


def x187(m, k):
    t = m.tables["rStores18"]
    c = t.cell
    tot = t.rng("Sales", absolute=True)
    practical(m, "share of total: lock the total with $", [
        f"Share of Lagos - Ikeja in chain sales = its sales ÷ total sales. Type ={c(0, 'Sales')}/SUM({tot}).",
        "The $ signs keep the total range fixed when you copy the formula down to the other stores.",
        f"Format as %: {pc(ST.Sales[0] / ST.Sales.sum())}."])
    m.worked([(f"Share of {ST.Store_Name[i]}", f"={c(i, 'Sales')}/SUM({tot})", ST.Sales[i] / ST.Sales.sum(), "pct",
               "Copied down: the store moves, the total stays") for i in range(3)], label="Worked example: shares with a locked total")
    for i in (5, 7, 10):
        f = f"={c(i, 'Sales')}/SUM({tot})"
        m.num(f"Same steps: share of {ST.Store_Name[i]}. Type {f}.", ST.Sales[i] / ST.Sales.sum(), "Its sales ÷ locked total.",
              fmt="pct", formula=f, data="rStores18")
    ptot = t.rng("Profit", absolute=True)
    f = f"={c(0, 'Profit')}/SUM({ptot})"
    m.num(f"Same idea on Profit: Lagos - Ikeja's share of chain profit. Type {f}.", ST.Profit[0] / ST.Profit.sum(), "Profit ÷ total profit.",
          fmt="pct", formula=f, data="rStores18")
    m.mc(f"You copy ={c(0, 'Sales')}/SUM({t.rng('Sales')}) (no $) down one row. What goes wrong?",
         ["The total range moves down one row too, so it misses a store", "Nothing", "It shows #NAME?", "It becomes text"], "A",
         "Relative references move when copied.")


def x188(m, k):
    t = m.tables["rStores18"]
    c = t.cell
    practical(m, "four measures for any store", [
        f"Margin = Profit ÷ Sales: ={c(2, 'Profit')}/{c(2, 'Sales')}.  Attainment = Sales ÷ Target: ={c(2, 'Sales')}/{c(2, 'Target')}.",
        f"Average order value = Sales ÷ Orders: ={c(2, 'Sales')}/{c(2, 'Orders')}.  Cost = Sales − Profit.",
        f"Shown here for {ST.Store_Name[2]}; the student questions use other stores."])
    i = 2
    m.worked([("Margin", f"={c(i, 'Profit')}/{c(i, 'Sales')}", ST.Profit[i] / ST.Sales[i], "pct", ""),
              ("Attainment", f"={c(i, 'Sales')}/{c(i, 'Target')}", ST.Sales[i] / ST.Target[i], "pct", ""),
              ("Average order value", f"={c(i, 'Sales')}/{c(i, 'Orders')}", ST.Sales[i] / ST.Orders[i], "naira", "")],
             label=f"Worked example: {ST.Store_Name[i]}")
    for j, (a, b, fmt, nm_) in zip((6, 9, 11, 1), [("Profit", "Sales", "pct", "margin"), ("Sales", "Target", "pct", "attainment"),
                                                   ("Sales", "Orders", "naira", "average order value"), ("Profit", "Orders", "naira", "profit per order")]):
        f = f"={c(j, a)}/{c(j, b)}"
        m.num(f"Same steps: {nm_} of {ST.Store_Name[j]}. Type {f}.", ST[a][j] / ST[b][j], f"{a} ÷ {b}.", fmt=fmt, formula=f,
              data="rStores18")


def x189(m, k):
    practical(m, "MAX, MIN and AVERAGE on the student list", [
        f"Highest score: =MAX({ur('Final_Score')}). Lowest: =MIN(...). Average: =AVERAGE(...).",
        "Same pattern on any column: change only the column letter."])
    m.worked([("Highest final score", f"=MAX({ur('Final_Score')})", SU.Final_Score.max(), "int", ""),
              ("Lowest final score", f"=MIN({ur('Final_Score')})", SU.Final_Score.min(), "int", ""),
              ("Average attendance %", f"=AVERAGE({ur('Lecture_Attendance_Pct')})", SU.Lecture_Attendance_Pct.mean(), "dec1", "")],
             label="Worked example: three functions, one dataset")
    for fn, col, fmt in [("MAX", "Study_Hours_Wk", "int"), ("MIN", "Lecture_Attendance_Pct", "int"), ("MAX", "Lecture_Attendance_Pct", "int")]:
        f = f"={fn}({ur(col)})"
        m.num(f"Same steps: type {f}.", STAT[{"MAX": "Maximum", "MIN": "Minimum", "AVERAGE": "Average"}[fn]](SU[col]), f"{fn} of {col}.",
              fmt=fmt, formula=f, data="tStudents")
    for fn, col in [("MAX", "Sales"), ("MIN", "Profit"), ("AVERAGE", "Discount")]:
        f = f"={fn}({sr(col)})"
        v = {"MAX": SA[col].max(), "MIN": SA[col].min(), "AVERAGE": SA[col].mean()}[fn]
        m.num(f"On Data_Sales: type {f}.", v, f"{fn} of {col}.", fmt="pct" if col == "Discount" else "naira", formula=f, data="tSales")


def x1810(m, k):
    practical(m, "COUNTIF: how many rows meet a condition?", [
        "Formulas › Insert Function (fx) › COUNTIF. Range = the column to look in; Criteria = what to count.",
        f'How many sales lines were Furniture? Range {sr("Category")}, Criteria "Furniture" › OK.',
        f'Excel writes =COUNTIF({sr("Category")},"Furniture") and shows {int((SA.Category == "Furniture").sum()):,}.'])
    m.worked([("Furniture lines", f'=COUNTIF({sr("Category")},"Furniture")', int((SA.Category == "Furniture").sum()), "int", ""),
              ("Lines with a loss", f'=COUNTIF({sr("Profit")},"<0")', int((SA.Profit < 0).sum()), "int", "Criteria can compare")],
             label="Worked example: COUNTIF on Data_Sales")
    for col, crit, mask, tbl, rng in [
            ("Category", '"Technology"', SA.Category == "Technology", "tSales", sr("Category")),
            ("Store_Name", '"Lagos - Ikeja"', SA.Store_Name == "Lagos - Ikeja", "tSales", sr("Store_Name")),
            ("Discount", '">0.3"', SA.Discount > 0.3, "tSales", sr("Discount")),
            ("Grade", '"A"', SU.Grade == "A", "tStudents", ur("Grade")),
            ("Gender", '"Male"', SU.Gender == "Male", "tStudents", ur("Gender")),
            ("Faculty", '"Engineering"', SU.Faculty == "Engineering", "tStudents", ur("Faculty"))]:
        f = f"=COUNTIF({rng},{crit})"
        m.num(f"Same steps: count {col} = {crit.strip(chr(34))}. Type {f}.", int(mask.sum()), f"COUNTIF on {col}.", formula=f, data=tbl)


def x1811(m, k):
    q = SA.Quantity
    practical(m, "AutoSum's six functions on one column", [
        f"Select an empty cell. Home › AutoSum arrow ▾ › Sum, Average, Count Numbers, Max, Min. Point each at {sr('Quantity')}.",
        "COUNTA (not on the AutoSum list) counts filled cells of any kind, text too."])
    m.worked([("Average items per line", f"=AVERAGE({sr('Quantity')})", q.mean(), "dec2", ""),
              ("Lines with a number", f"=COUNT({sr('Quantity')})", len(q), "int", ""), ("Most items on a line", f"=MAX({sr('Quantity')})", q.max(), "int", "")],
             label="Worked example: Data_Sales Quantity (column I)")
    for fn, col, fmt, v in [("COUNTA", "Customer_Name", "int", nfill(SA.Customer_Name)), ("COUNT", "Profit", "int", len(SA)),
                            ("MIN", "Quantity", "int", q.min()), ("AVERAGE", "Sales", "naira", SA.Sales.mean()),
                            ("COUNTA", "Faculty", "int", len(SU))]:
        rng = ur(col) if col == "Faculty" else sr(col)
        f = f"={fn}({rng})"
        m.num(f"Same steps: type {f}.", v, f"{fn} of {col}.", fmt=fmt, formula=f, data="tStudents" if col == "Faculty" else "tSales",
              tol=1 if fmt == "naira" else None)
    m.mc("COUNT versus COUNTA on a column of names:", ["COUNT gives 0, COUNTA gives the number of names", "Both give the same",
                                                       "COUNT gives the number of names", "Both give 0"], "A", "COUNT counts numbers only.")


def x1812(m, k):
    errs = ["#DIV/0!", "#NAME?", "#VALUE!", "#REF!"]
    for f, a in [("=E16/0", "A"), ("=SUMM(E16:E27)", "B"), ('=E16+"Lagos"', "C"), ("a formula pointing at a deleted column", "D")]:
        m.mc(f"Which error do you get from {f}?", errs, a, f"{errs['ABCD'.index(a)]}.")
    m.tf("A cell full of #### usually means the column is too narrow for the number.", True, "Widen the column.")
    m.mc("How do you fix ####?", ["Widen the column", "Delete the formula", "Press F4", "Type the number again"], "A", "It is only too narrow.")


def x1813(m, k):
    t = m.tables["rStores18"]
    c = t.cell
    practical(m, "write once, copy down 12 rows", [
        f"In the first empty column next to the store range in block 1.8.1, row {t.first_row}, type ={c(0, 'Sales')}-{c(0, 'Profit')} (cost of the first store).",
        f"Double-click the fill handle (small square, bottom-right of the cell): Excel copies it down to row {t.last_row}.",
        f"Click the copy on row {t.first_row + 4}: it says ={c(4, 'Sales')}-{c(4, 'Profit')}. Relative references moved down."])
    for i in (4, 9):
        f = f"={c(i, 'Sales')}-{c(i, 'Profit')}"
        m.num(f"After copying, what is the cost on row {t.first_row + i} ({ST.Store_Name[i]})? Type {f} to check.", ST.Sales[i] - ST.Profit[i],
              "Sales − Profit.", formula=f, data="rStores18")
    sc, pc_ = t.colletter("Sales"), t.colletter("Profit")
    m.mc(f"The formula ={sc}{t.first_row}-{pc_}{t.first_row} is copied down 3 rows. What does the copy say?",
         [f"={sc}{t.first_row + 3}-{pc_}{t.first_row + 3}", f"={sc}{t.first_row}-{pc_}{t.first_row}",
          f"={sc}{t.first_row + 3}-{pc_}{t.first_row}", "It shows #REF!"], "A", "Both references move down 3 rows.")
    m.tf("Double-clicking the fill handle copies a formula down as far as the data next to it goes.", True, "Fast filling.")


def x1814(m, k):
    practical(m, "the same rate pattern on the sales data", [
        "Rate = COUNTIF(condition) ÷ COUNTA(all rows).",
        f'Share of sales lines that are Technology: =COUNTIF({sr("Category")},"Technology")/COUNTA({sr("Row_ID")}).'])
    v = (SA.Category == "Technology").mean()
    m.worked([("Technology share of lines", f'=COUNTIF({sr("Category")},"Technology")/COUNTA({sr("Row_ID")})', v, "pct", "")],
             label="Worked example: a share of rows")
    for col, val, tbl, rng, idr, s in [("Category", "Office Supplies", "tSales", sr("Category"), sr("Row_ID"), SA.Category),
                                       ("Store_Name", "Abuja - Wuse", "tSales", sr("Store_Name"), sr("Row_ID"), SA.Store_Name),
                                       ("Grade", "A", "tStudents", ur("Grade"), ur("Matric_No"), SU.Grade),
                                       ("Faculty", "Science", "tStudents", ur("Faculty"), ur("Matric_No"), SU.Faculty)]:
        f = f'=COUNTIF({rng},"{val}")/COUNTA({idr})'
        m.num(f"Same steps: share of rows where {col} = {val}. Type {f}.", (s == val).mean(), "COUNTIF ÷ COUNTA.", fmt="pct", formula=f,
              data=tbl)


# ====================================================================== 1.7 (structured references)
def x171(m, k):
    for s, a in [("tSales", "One product line on an order"), ("tStudents", "One student"), ("tStores25", "One store"),
                 ("tDirtySales", "One raw export line")]:
        m.pick(f"In {s}, one row is ...", ["One product line on an order", "One student", "One store", "One raw export line"], a, f"{a}.")
    m.num("How many records does tSales have? (Data_Sales: last row minus the header row.)", len(SA), f"{NS} − 1.", data="tSales")
    m.num("How many records does tStudents have?", len(SU), f"{NU} − 1.", data="tStudents")


def x172(m, k):
    m.num("How many variables (columns) does tSales have?", len(SA.columns), "A to K.", data="tSales")
    m.num("How many variables does tDirtySales have?", len(DI.columns), "A to I.", data="tDirtySales")
    for s, a in [("Matric_No", "Identifier"), ("Final_Score", "Measure"), ("Faculty", "Category"), ("Order_Date", "Date")]:
        m.pick(f"What kind of variable is {s}?", ["Identifier", "Measure", "Category", "Date"], a, f"{a}.")


def x173(m, k):
    for s, a in [("Grows automatically when you add a row", "Excel table"), ("Uses addresses like E2:E13", "Normal range"),
                 ("Has filter buttons and banded rows built in", "Excel table"), ("Formulas say tStores25[Sales]", "Excel table")]:
        m.pick(f"Normal range or Excel table? {s}", ["Normal range", "Excel table"], a, f"{a}.")


def x174(m, k):
    m.do([("Select the store data in block 1.7.3, copy it (Ctrl+C), and on a new sheet use Paste Special › Values "
           "(Ctrl+Alt+V, V). Click any cell in it.", "A plain copy of the data; one cell inside it is selected"),
          ("Press Ctrl+T, tick 'My table has headers', OK.", "Banded rows and filter buttons appear"),
          ("Table Design › Table Name: type tMyStores and press Enter.", "The table now has a name")])
    m.mc("What must be true before Ctrl+T?", ["One header row and no blank rows or columns", "The data is sorted", "All cells are bold",
                                              "The sheet is protected"], "A", "Tidy data first.")
    m.short("What is the shortcut to turn a range into a table? (Type it like Ctrl+T.)", "Ctrl+T", "Or Ctrl+L.", alts=("Ctrl+L",))


def x175(m, k):
    for s, a in [("Change the colour style", "Table Design › Table Styles"), ("Turn banded rows off", "Table Design › Banded Rows"),
                 ("Show the filter buttons again", "Data › Filter (or Ctrl+Shift+L)"), ("Turn the table back into a range", "Table Design › Convert to Range")]:
        m.pick(f"How? {s}", ["Table Design › Table Styles", "Table Design › Banded Rows", "Data › Filter (or Ctrl+Shift+L)",
                             "Table Design › Convert to Range"], a, f"{a}.")


def x176(m, k):
    practical(m, "structured references on the big tables", [
        f"Total sales 2022-2025 by name: =SUM(tSales[Sales]) gives {naira(SA.Sales.sum())}, and the formula says which column it adds.",
        'COUNTIF by name: =COUNTIF(tSales[Category],"Furniture").',
        "Type =SUM(tSa, press Tab to accept tSales, type [ and pick Sales from the list, close with ] and )."])
    m.worked([("All sales 2022-2025", "=SUM(tSales[Sales])", SA.Sales.sum(), "naira", ""),
              ("Average discount", "=AVERAGE(tSales[Discount])", SA.Discount.mean(), "pct", "AVERAGE: the mean of the column"),
              ("Furniture lines", '=COUNTIF(tSales[Category],"Furniture")', int((SA.Category == "Furniture").sum()), "int", "")],
             label="Worked example: column names instead of addresses")
    for f, v, fmt, tbl in [("=SUM(tSales[Profit])", SA.Profit.sum(), "naira", "tSales"), ("=AVERAGE(tSales[Discount])", SA.Discount.mean(), "pct", "tSales"),
                           ('=COUNTIF(tSales[Store_Name],"Lagos - Lekki")', int((SA.Store_Name == "Lagos - Lekki").sum()), "int", "tSales"),
                           ('=COUNTIF(tStudents[Grade],"F")', int((SU.Grade == "F").sum()), "int", "tStudents"),
                           ("=MAX(tStudents[Study_Hours_Wk])", SU.Study_Hours_Wk.max(), "int", "tStudents"),
                           ('=COUNTIF(tStores25[Profit],"<0")', int((ST.Profit < 0).sum()), "int", "tStores25")]:
        m.num(f"Same steps: type {f}.", v, "Structured reference.", fmt=fmt, formula=f, data=tbl)


def x177(m, k):
    top = SU.sort_values("Final_Score", ascending=False).iloc[0]
    practical(m, "sort a big table and read the top row", [
        "On Data_Students click the Final_Score filter arrow › Sort Largest to Smallest.",
        f"Row 2 now holds the best student: {top.Matric_No} with {top.Final_Score}.",
        "Undo (Ctrl+Z) or sort Matric_No A to Z... careful: the original order is lost unless you have an ID column to sort back by."], formulas=False)
    srt = SA.sort_values("Sales", ascending=False).reset_index(drop=True)
    m.short("Sort tSales by Sales, Largest to Smallest. Which Customer_Name is on the top row?", srt.Customer_Name[0], "Biggest sale.",
            data="tSales")
    m.num("What is that biggest sale?", srt.Sales[0], "Row 2 after sorting.", data="tSales")
    srt2 = SA.sort_values("Profit").reset_index(drop=True)
    m.num("Sort tSales by Profit, Smallest to Largest. What is the biggest loss (top row)?", srt2.Profit[0], "Most negative profit.",
          data="tSales")
    m.short("Which store made that loss?", srt2.Store_Name[0], "Read across the top row.", data="tSales")
    m.tf("Sorting one column on its own (outside a table) can mix up the rows.", True, "Always sort the whole table.")


def x178(m, k):
    practical(m, "filter, then read the status bar", [
        "On Data_Sales click the Category filter arrow › untick (Select All) › tick Furniture › OK.",
        f"Select the visible Sales cells: the status bar Count shows {int((SA.Category == 'Furniture').sum()):,} and Sum shows "
        f"{naira(SA[SA.Category == 'Furniture'].Sales.sum())}. Filtered-out rows are ignored.",
        "Clear the filter: Data › Clear."], formulas=False)
    for cat in ("Technology", "Office Supplies"):
        m.num(f"Same steps: filter Category = {cat}. What Sum of Sales does the status bar show?", SA[SA.Category == cat].Sales.sum(),
              "Visible rows only.", data="tSales")
    for st_ in ("Lagos - Ikeja", "Owerri - New Owerri"):
        m.num(f"Filter Store_Name = {st_}. What Count does the status bar show for the Sales cells?", int((SA.Store_Name == st_).sum()),
              "Lines for that store.", data="tSales")
    m.num("Filter tStudents: At_Risk = Yes. How many students (status bar Count on Matric_No)?", int((SU.At_Risk == "Yes").sum()),
          "At-risk students.", data="tStudents")


def x179(m, k):
    practical(m, "Remove Duplicates on a COPY of the raw export", [
        "Right-click the Data_DirtySales tab › Move or Copy › tick Create a copy › OK. Work on the copy, never the original.",
        "Click inside the table › Data › Remove Duplicates › keep all columns ticked › OK.",
        f"Excel reports {int(DI.duplicated().sum())} duplicate values removed; {len(DI) - int(DI.duplicated().sum()):,} unique values remain "
        f"(14 of the removed rows were repeated blank rows; one blank row is still there to delete)."], formulas=False)
    m.num("How many rows does Remove Duplicates remove from the copy of tDirtySales (all columns ticked)?", int(DI.duplicated().sum()),
          "Excel's message box.", data="tDirtySales")
    m.num("How many rows remain?", len(DI) - int(DI.duplicated().sum()), "3,387 − 74.", data="tDirtySales")
    m.tf("Remove Duplicates keeps the first copy of each repeated row.", True, "It deletes the later repeats.")


def x1710(m, k):
    t = m.tables.get("tCalc17")
    if t is None:
        return
    practical(m, "a calculated column fills itself", [
        "Click the first empty column right of tCalc17, type the header Margin, press Enter.",
        f"In the first row type = then click the Profit cell, type /, click the Sales cell: Excel writes =[@Profit]/[@Sales].",
        "Press Enter: the whole column fills at once. Add a row under the table and it fills too."])
    m.worked([("Margin of the first store", f"={t.cell(0, 'Profit')}/{t.cell(0, 'Sales')}", ST.Profit[0] / ST.Sales[0], "pct", "")],
             label="Worked example: the first row of the calculated column")
    for i in (3, 7, 10):
        f = f"={t.cell(i, 'Profit')}/{t.cell(i, 'Sales')}"
        m.num(f"Same steps: margin on row {i + 1} of tCalc17 ({ST.Store_Name[i]}). Type {f} to check it.", ST.Profit[i] / ST.Sales[i],
              "Profit ÷ Sales.", fmt="pct", formula=f, data="tCalc17")


def x1711(m, k):
    practical(m, "the Total Row", [
        "Click inside tStores25 (Data_Stores25) › Table Design › tick Total Row.",
        "In the Total Row under Sales choose Sum; under Margin choose Average; under Orders choose Max.",
        "The Total Row uses SUBTOTAL, so it changes when you filter. Untick Total Row when done."], formulas=False)
    for col, fn, v, fmt in [("Sales", "Sum", ST.Sales.sum(), "naira"), ("Orders", "Max", ST.Orders.max(), "int"),
                            ("Profit", "Sum", ST.Profit.sum(), "naira")]:
        m.num(f"Same steps: Total Row › {col} › {fn}. What does it show?", v, f"{fn} of {col}.", fmt=fmt, data="tStores25")
    sw = ST[ST.Zone == "South-South"]
    m.num("Now filter Zone = South-South. What does the Sales Total Row (Sum) show?", sw.Sales.sum(), "Only visible rows.", data="tStores25")


def x1712(m, k):
    for s, a in [("Formulas grow with new rows", "Table"), ("Easy-to-read formulas (tSales[Sales])", "Table"),
                 ("Needs manual range updates when rows are added", "Range"), ("Built-in Total Row and filters", "Table")]:
        m.pick(f"Table or plain range? {s}", ["Table", "Range"], a, f"{a}.")


# ====================================================================== 1.9 (tidy laws on tDirtySales)
def x191(m, k):
    practical(m, "measure how untidy the export is", [
        "Count the rows with COUNTA on an ID column, then compare with other columns: gaps mean problems.",
        f"=COUNTA(tDirtySales[Order_ID]) gives {nfill(DI.Order_ID):,}: {len(DI) - nfill(DI.Order_ID)} rows have no Order_ID (blank rows)."])
    m.worked([("Rows with an Order_ID", "=COUNTA(tDirtySales[Order_ID])", nfill(DI.Order_ID), "int", f"{len(DI):,} rows in the table")],
             label="Worked example: COUNTA on the raw export")
    for col in ("Store_Name", "Category", "Profit"):
        f = f"=COUNTA(tDirtySales[{col}])"
        m.num(f"Same steps: type {f}.", nfill(DI[col]), "Filled cells.", formula=f, data="tDirtySales")


def x192(m, k):
    d = int(DI.dropna(how="all").duplicated().sum())
    m.num("Law 1 (one record per row) is broken by repeated rows. How many non-blank duplicate rows does tDirtySales have? "
          "(Remove Duplicates removed 74, of which 14 were blank repeats.)", d, "74 − 14.", data="tDirtySales")
    m.tf("A row repeated twice makes the sales total too big.", True, "It is counted twice.")


def x193(m, k):
    for s, a in [("A column 'Lagos - Ikeja' holding a store AND a city", "Split it: City and Area"),
                 ("Columns Jan, Feb, Mar ... holding sales", "Unpivot: one Month column + one Sales column"),
                 ("A column 'Sales/Profit' with '27816/4520'", "Split it into Sales and Profit")]:
        m.pick(f"How do you fix it? {s}", ["Split it: City and Area", "Unpivot: one Month column + one Sales column",
                                           "Split it into Sales and Profit"], a, f"{a}.")


def x194(m, k):
    ns, nn = nfill(DI.Sales), nnum(DI.Sales)
    practical(m, "COUNTA − COUNT finds text in a number column", [
        f"=COUNTA(tDirtySales[Sales]) counts every filled cell: {ns:,}.",
        f"=COUNT(tDirtySales[Sales]) counts real numbers only: {nn:,}.",
        f"The gap ({ns - nn}) are values like '₦1,399,930' typed as text: not atomic numbers, so Excel cannot add them."])
    m.worked([("Filled Sales cells", "=COUNTA(tDirtySales[Sales])", ns, "int", ""), ("Real numbers", "=COUNT(tDirtySales[Sales])", nn, "int", ""),
              ("Text 'numbers'", "=COUNTA(tDirtySales[Sales])-COUNT(tDirtySales[Sales])", ns - nn, "int", "To clean in Week 2")],
             label="Worked example: text hiding in a number column")
    for col in ("Discount", "Profit"):
        f = f"=COUNTA(tDirtySales[{col}])-COUNT(tDirtySales[{col}])"
        v = nfill(DI[col]) - (nnum(DI[col]) if col != "Order_Date" else 0)
        if col == "Order_Date":
            import re
            v = nfill(DI[col]) - int(sum(isinstance(x, str) and bool(re.fullmatch(r"\d{4}-\d\d-\d\d", x)) for x in DI[col]))
        m.num(f"Same steps on {col}: type {f}.", v, "Filled − numeric = text values.", formula=f, data="tDirtySales")


def x195(m, k):
    m.mc("A sheet has a title in row 1, a blank row 2, and headers in row 3. Which law is broken?",
         ["Law 4: one header row at the top", "Law 6: ISO dates", "Law 9: vocabulary", "None"], "A", "Headers must be in row 1.")
    m.mc("Two header rows ('2025' above 'Sales', 'Profit') should become ...", ["One row: Sales_2025, Profit_2025", "Merged cells",
                                                                                 "Three header rows", "A chart"], "A", "One header row.")


def x196(m, k):
    blank = int(DI.isna().all(axis=1).sum())
    first = int(DI.index[DI.isna().all(axis=1)][0]) + 2
    m.num("How many completely blank rows are in tDirtySales? (COUNTA of Order_ID tells you how many are NOT blank: 3,387 minus that.)",
          blank, f"{len(DI)} − {nfill(DI.Order_ID)}.", data="tDirtySales")
    m.num("On Data_DirtySales, click A1 and press Ctrl+Down Arrow. On which row do you stop?", first - 1, "Just before the first blank row.",
          data="tDirtySales")


def x197(m, k):
    import re
    iso = int(sum(isinstance(x, str) and bool(re.fullmatch(r"\d{4}-\d\d-\d\d", x)) for x in DI.Order_Date))
    practical(m, "COUNT finds the real dates", [
        "Real dates are numbers inside Excel, so COUNT counts them; dates typed as text are skipped.",
        f"=COUNT(tDirtySales[Order_Date]) gives {iso:,}; =COUNTA(...) gives {nfill(DI.Order_Date):,}.",
        f"The {nfill(DI.Order_Date) - iso} text dates (like 18/03/2025 or Mar 18 2025) break Law 6."])
    m.worked([("Real dates", "=COUNT(tDirtySales[Order_Date])", iso, "int", ""),
              ("Text dates", "=COUNTA(tDirtySales[Order_Date])-COUNT(tDirtySales[Order_Date])", nfill(DI.Order_Date) - iso, "int", "")],
             label="Worked example: real dates versus text dates")
    m.num("Same idea: what share of filled dates are real dates? Type =COUNT(tDirtySales[Order_Date])/COUNTA(tDirtySales[Order_Date]).",
          iso / nfill(DI.Order_Date), "Real ÷ filled.", fmt="pct", formula="=COUNT(tDirtySales[Order_Date])/COUNTA(tDirtySales[Order_Date])",
          data="tDirtySales")


def x198(m, k):
    m.mc("A patient's weight was not measured. What should the cell hold?", ["Nothing (blank)", "0", "N/A typed as text", "-1"], "A",
         "Blank = unknown; 0 would pull the average down.")
    m.mc("A store sold nothing on a holiday. What should Sales hold?", ["0", "Blank", "None", "Holiday"], "A", "A real zero is a value.")


def x199(m, k):
    m.tf("Formulas and charts belong on report sheets, not inside the raw data sheet.", True, "Law 8.")
    m.short("In this workbook, which sheets hold raw data? Type the prefix they share.", "Data_", "Data_Stores25, Data_Sales ...",
            alts=("Data",))


def x1910(m, k):
    v = DI.Store_Name.dropna()
    practical(m, "COUNTIF ignores capitals: use it to size a vocabulary problem", [
        f'=COUNTIF(tDirtySales[Store_Name],"Lagos - Ikeja") gives {int((v.str.lower() == "lagos - ikeja").sum())}: COUNTIF is NOT case-sensitive, '
        "so it counts Lagos - Ikeja, lagos - ikeja and LAGOS - IKEJA together.",
        f"Find All with Match case (block 1.6.14) gave only {int((v == 'Lagos - Ikeja').sum())} proper spellings. The difference = rows to fix."])
    m.worked([("All spellings of Lagos - Ikeja", '=COUNTIF(tDirtySales[Store_Name],"Lagos - Ikeja")', int((v.str.lower() == "lagos - ikeja").sum()),
               "int", "Case ignored")], label="Worked example: COUNTIF across spellings")
    for nme in ("Abuja - Wuse", "Port Harcourt - GRA", "Owerri - New Owerri"):
        f = f'=COUNTIF(tDirtySales[Store_Name],"{nme}")'
        m.num(f"Same steps: type {f}.", int((v.str.lower() == nme.lower()).sum()), "All spellings.", formula=f, data="tDirtySales")


def x1911(m, k):
    m.mc("Attainment typed as 1.03 versus =[@Sales]/[@Target]: which follows Law 10?", ["The formula", "The typed number", "Both", "Neither"],
         "A", "Store the calculation so it updates.")
    m.tf("A typed result goes out of date when the data changes.", True, "Formulas recalculate.")


def x1912(m, k):
    m.mc("Where do you document what each column means?", ["A data dictionary (one row per column)", "In merged title cells",
                                                           "In cell comments only", "Nowhere"], "A", "Law 12.")
    m.tf("Center Across Selection gives the look of a merge without merging.", True, "Law 11.")


EXTRAS = {f"1.5.{i}": f for i, f in enumerate([x151, x152, x153, x154, x155, x156, x157, x158, x159, x1510, x1511, x1512, x1513,
                                                x1514, x1515, x1516, x1517], 1)}
EXTRAS.update({f"1.6.{i}": f for i, f in enumerate([x161, x162, x163, x164, x165, x166, x167, x168, x169, x1610, x1611, x1612,
                                                     x1613, x1614], 1)})
EXTRAS.update({f"1.8.{i}": f for i, f in enumerate([x181, x182, x183, x184, x185, x186, x187, x188, x189, x1810, x1811, x1812,
                                                     x1813, x1814], 1)})
EXTRAS.update({f"1.7.{i}": f for i, f in enumerate([x171, x172, x173, x174, x175, x176, x177, x178, x179, x1710, x1711, x1712], 1)})
EXTRAS.update({f"1.9.{i}": f for i, f in enumerate([x191, x192, x193, x194, x195, x196, x197, x198, x199, x1910, x1911, x1912], 1)})
