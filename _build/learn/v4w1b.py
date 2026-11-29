"""Edition 4 · Week 1 · Modules 1.5 - 1.6 (find your way round Excel; enter and format data).

Progression: still no formulas. Number answers are read from a cell (Name Box), from the status bar (taught in 1.5.13)
or counted after a tool has been used (Find, Go To Special, conditional formatting).
"""
from __future__ import annotations

import pandas as pd

import w1_data as W
from v4w1a import naira

ST_COLS = ["Store_ID", "Store_Name", "Zone", "Store_Manager", "Sales", "Profit", "Orders", "Target", "Margin", "Attainment"]


def col(c):
    return "ABCDEFGHIJ"[ST_COLS.index(c)]


def m15(m, k):
    st = W.table("tStores25")
    dirty = W.table("tDirtySales")

    m.sec("1.5.1", "What Microsoft Excel Is")
    m.say("Microsoft Excel is a spreadsheet program: a grid of boxes called cells, arranged in worksheets, saved in a file "
          "called a workbook. You use it to store, calculate, analyse and show data. Think of a market trader's notebook "
          "that adds itself up: change one sale and every total updates by itself.")
    m.grid(["Word", "Meaning", "In this workbook"],
           [["Workbook", "The Excel file", "ETEH_Week1_Section_Examples.xlsx"],
            ["Worksheet (sheet)", "One grid inside the file, opened by its tab at the bottom", "Data_Stores25, 1.5 Excel Interface"],
            ["Cell", "One box of the grid", "Cell B2 of Data_Stores25 holds 'Lagos - Ikeja'"]], spans=[3, 5, 4],
           label="Three words to learn first")
    m.grid(["Task", "Example in this bootcamp"],
           [["Store and clean data", "Tidy the SuperMart sales export into an Excel table"],
            ["Calculate", "Margin, target attainment, length of stay"],
            ["Summarise", "Sales by store with a PivotTable (Week 2)"],
            ["Visualise and share", "Charts and a one-page dashboard (Weeks 2-3)"]], spans=[4, 8],
           label="What analysts use Excel for")
    m.mc("What is a workbook?", ["One cell", "The Excel file", "A chart", "A row"], "B", "The workbook is the file itself.")
    m.mc("What is a cell?", ["One box of the grid", "A whole sheet", "A file", "A printer"], "A", "A cell is one box.")
    m.pick("Data_Stores25 is the name of a ...", ["Workbook", "Worksheet", "Cell"], "Worksheet",
           "It is one sheet (tab) inside the workbook.")
    m.short("What is the file name of this workbook? Type it exactly, with .xlsx.", k.b.filename,
            "It is shown in the title bar at the top of the Excel window.")

    m.sec("1.5.2", "Excel Editions: 2016, 2019, 2021 and Microsoft 365")
    m.say("Excel 2016, 2019, 2021 and 2024 are bought once and never get new features. Microsoft 365 is a subscription that "
          "keeps getting new features. Newer functions do not work in older editions, like an old phone that cannot run "
          "the newest apps.")
    m.grid(["Edition", "Licence", "Notable features"],
           [["Excel 2016", "One-off purchase", "Core functions, Power Query, PivotTables"],
            ["Excel 2019", "One-off purchase", "Adds a few newer functions"],
            ["Excel 2021", "One-off purchase", "Adds XLOOKUP and dynamic arrays"],
            ["Microsoft 365", "Subscription", "Everything above, plus the newest features"]], spans=[3, 3, 6])
    m.steps(["Click File (top left).", "Click Account.", "Read 'About Excel' / the product name: it tells you your edition."],
            label="Find out which edition you have")
    m.mc("Which edition keeps getting new features?", ["Excel 2016", "Excel 2019", "Excel 2021", "Microsoft 365"], "D",
         "Microsoft 365 is a subscription that is updated.")
    m.tf("A file that uses XLOOKUP works in Excel 2016.", False, "XLOOKUP needs Excel 2021 or Microsoft 365.")
    m.do([("Open File › Account and find your Excel edition.", "The product name, e.g. Microsoft 365 Apps for business.")])

    m.sec("1.5.3", "Excel Platforms: Web, Desktop and Mac")
    m.say("The same workbook opens on Windows, Mac and in a web browser, but not every feature exists everywhere. This "
          "bootcamp assumes Excel for Windows (desktop).")
    m.grid(["", "Windows desktop", "Mac desktop", "Excel for the web"],
           [["Cost", "Microsoft 365 or licence", "Microsoft 365 or licence", "Free with a Microsoft account"],
            ["Power Query", "Full", "Yes, fewer sources", "Limited"],
            ["Power Pivot / data model", "Yes", "No", "No"],
            ["Shortcut key", "Ctrl", "Cmd (mostly)", "Ctrl (browser may take some)"]], spans=[3, 3, 3, 3])
    plats = ["Windows desktop", "Mac desktop", "Excel for the web"]
    m.pick("Which platform does this bootcamp assume?", plats, "Windows desktop", "We use Excel for Windows.")
    m.pick("Which platform is free with a Microsoft account?", plats, "Excel for the web", "The web version is free.")
    m.pick("Which platform has the full Power Query?", plats, "Windows desktop", "Only Windows has it in full.")

    m.sec("1.5.4", "Excel File Formats: .xlsx, .xlsm, .xls, .xlsb and .csv")
    m.say("The file extension (the letters after the dot) decides what the file can hold. Use .xlsx by default; use .csv "
          "only to move raw data between systems.")
    m.grid(["Format", "What it holds", "Use it for"],
           [[".xlsx", "Normal workbook: sheets, formulas, charts; no macros", "Almost everything"],
            [".xlsm", "Workbook with macros", "Files that need macros"],
            [".xls", "Old 1997-2003 format: 65,536 rows × 256 columns", "Opening very old files only"],
            [".xlsb", "Binary workbook: smaller and faster", "Very large workbooks"],
            [".csv", "Plain text, one sheet, values only", "Exporting and importing raw data"]], spans=[2, 6, 4])
    m.warn("Saving as .csv keeps only the active sheet and throws away formulas and formatting. Keep an .xlsx copy.")
    fmts = [".xlsx", ".xlsm", ".xls", ".xlsb", ".csv"]
    m.pick("Which format should you use for almost everything?", fmts, ".xlsx", "It is the default.")
    m.pick("Which format is plain text with values only?", fmts, ".csv", "CSV = comma-separated values.")
    m.pick("Which format holds macros?", fmts, ".xlsm", "The m means macros.")
    m.tf("Saving as .csv keeps all your sheets and formulas.", False, "Only the active sheet's values are kept.")
    m.pick("What format is this workbook?", fmts, ".xlsx", "Look at the end of the file name in the title bar.")

    m.sec("1.5.5", "Creating, Opening and Saving Workbooks Safely")
    m.say("Save early, save often, and use clear file names. Most lost work comes from never saving or from overwriting "
          "the only copy.")
    m.grid(["Keys", "Action"], [["Ctrl+N", "New blank workbook"], ["Ctrl+O", "Open"], ["Ctrl+S", "Save"],
                                ["F12", "Save As (new name or format)"], ["Ctrl+W", "Close the workbook"]], spans=[3, 9])
    m.points(["Name files clearly: SuperMart_Sales_FY2025_v2.xlsx", "Keep the raw export untouched; work on a copy",
              "Downloaded files open in Protected View: click Enable Editing only if you trust the source"],
             label="Safe habits")
    m.steps(["Press F12 (Save As).", "Choose a folder you can find again (e.g. Documents › ETEH).",
             "Type the name ETEH_Week1_Practice_YourName.xlsx and click Save."], label="Save your own copy of this workbook")
    keys = ["Ctrl+N", "Ctrl+O", "Ctrl+S", "F12", "Ctrl+W"]
    m.pick("Which key saves the workbook?", keys, "Ctrl+S", "S for Save.")
    m.pick("Which key opens Save As?", keys, "F12", "F12 = Save As.")
    m.pick("Which key creates a new blank workbook?", keys, "Ctrl+N", "N for New.")
    m.mc("Which file name is clearest?", ["Book1.xlsx", "final final.xlsx", "SuperMart_Sales_FY2025_v2.xlsx", "aaa.xlsx"], "C",
         "It says what, which year and which version.")
    m.do([("Press F12 and save your own copy of this workbook as ETEH_Week1_Practice_YourName.xlsx.",
           "The title bar now shows your new file name.")])

    m.sec("1.5.6", "AutoSave, AutoRecover and Version History")
    m.say("Excel has three different safety nets. AutoRecover is not a replacement for saving.")
    m.grid(["Feature", "What it does", "Where / when"],
           [["AutoSave", "Saves every change automatically", "Files stored on OneDrive or SharePoint"],
            ["AutoRecover", "Keeps a recovery copy in case Excel crashes", "Every 10 minutes by default: File › Options › Save"],
            ["Version History", "Opens or restores an earlier version", "File › Info › Version History (OneDrive)"]],
           spans=[3, 5, 4])
    nets = ["AutoSave", "AutoRecover", "Version History"]
    m.pick("Excel crashed. Which feature may give you back your work?", nets, "AutoRecover", "It keeps a recovery copy.")
    m.pick("You want yesterday's version of a OneDrive file. Which feature?", nets, "Version History",
           "It restores earlier versions.")
    m.tf("AutoRecover means you never need to press Ctrl+S.", False, "Always save; AutoRecover is only a safety net.")

    m.sec("1.5.7", "Excel Window Anatomy")
    m.say("Learn the names of the parts of the window once: every later lesson uses them.")
    m.grid(["Part", "Where", "What it does"],
           [["Title bar", "Very top", "Shows the file name and AutoSave"], ["Ribbon", "Below the title bar",
                                                                           "Tabs, groups and commands"],
            ["Name Box", "Left, above the grid", "Shows the address of the active cell"],
            ["Formula Bar", "Right of the Name Box", "Shows what is really in the active cell"],
            ["Grid", "Middle", "Columns A, B, C… and rows 1, 2, 3…"], ["Sheet tabs", "Bottom left", "The worksheets"],
            ["Status bar", "Very bottom", "Mode, quick totals, views and zoom"]], spans=[3, 3, 6])
    parts = ["Title bar", "Ribbon", "Name Box", "Formula Bar", "Grid", "Sheet tabs", "Status bar"]
    m.pick("Which part shows the address of the active cell?", parts, "Name Box", "The Name Box, left of the Formula Bar.")
    m.pick("Which part shows the worksheets of the workbook?", parts, "Sheet tabs", "Tabs at the bottom.")
    m.pick("Which part is at the very bottom of the window?", parts, "Status bar", "The status bar is the bottom strip.")
    m.pick("Which part holds tabs such as Home, Insert and Data?", parts, "Ribbon", "The ribbon has the tabs.")

    m.sec("1.5.8", "The Ribbon: Tabs, Groups and Galleries")
    m.say("The ribbon is the command bar across the top. It is split into tabs; each tab holds groups of related commands; "
          "some commands open galleries of ready-made choices.")
    m.grid(["Ribbon part", "Example"],
           [["Tab", "Home: formatting · Insert: tables, charts · Formulas: functions · Data: import, sort, filter"],
            ["Group", "Font, Alignment, Number (on the Home tab)"], ["Gallery", "Cell Styles, Table Styles"],
            ["Dialog launcher", "The small arrow in a group's corner: opens all the options"],
            ["Contextual tab", "Appears only when needed, e.g. Table Design when you click in a table"]], spans=[3, 9])
    m.steps(["Click the Home tab.", "Find the Font group (bold B, italic I, font size).",
             "Find the small arrow at the bottom-right of the Font group: that is the dialog launcher.",
             "Press Ctrl+F1 to hide the ribbon; press it again to show it."], label="Explore the ribbon")
    m.pick("Which tab holds Sort and Filter?", ["Home", "Insert", "Formulas", "Data"], "Data", "Data: import, sort, filter.")
    m.pick("Which tab holds charts?", ["Home", "Insert", "Formulas", "Data"], "Insert", "Insert: tables and charts.")
    m.mc("A tab that appears only when needed (like Table Design) is called a ...",
         ["Gallery", "Contextual tab", "Group", "Status bar"], "B", "Contextual = depends on what you clicked.")
    m.short("Which group on the Home tab holds Bold and font size?", "Font", "Home › Font group.", alts=("Font group",))

    m.sec("1.5.9", "Quick Access Toolbar and KeyTips")
    m.say("The Quick Access Toolbar (QAT) is a small toolbar for your most-used commands. KeyTips are letters that appear "
          "on the ribbon when you press Alt, so you can run any command from the keyboard.")
    m.grid(["Keys (press one after another)", "Command"],
           [["Alt, H, O, I", "AutoFit column width"], ["Alt, W, F, F", "Freeze Panes"], ["Alt, A, S, S", "Sort dialog"]],
           spans=[5, 7])
    m.steps(["Click the small arrow at the end of the QAT.", "Tick a command (for example Open), or choose More Commands.",
             "Pick a command and click Add, then OK."], label="Add a command to the QAT")
    m.mc("What appears when you press Alt?", ["A chart", "KeyTips (letters on the ribbon)", "A new sheet", "Nothing"], "B",
         "Alt shows KeyTip letters.")
    m.short("Which keys (one after another) AutoFit a column width? Type them like the table, e.g. Alt, X, Y, Z.",
            "Alt, H, O, I", "From the KeyTips table.", alts=("Alt H O I", "Alt,H,O,I", "alt, h, o, i"))
    m.do([("Add Open (or Quick Print) to your Quick Access Toolbar.", "The new icon appears in the QAT."),
          ("Press Alt and look at the letters on the ribbon; press Esc to close them.", "Letters appear over every tab.")])

    m.sec("1.5.10", "Backstage View and Workbook Properties")
    m.say("Backstage view is the full-screen File menu where you manage the workbook as a file: Info, New, Open, Save As, "
          "Print, Share, Export and Options. Everything you do to the file (not to the cells) happens behind the File tab.")
    m.grid(["Page", "Use it to"],
           [["Info", "See properties, protect the workbook, open Version History"],
            ["Save As / Save a Copy", "Save under a new name, place or format (.xlsx, .csv, PDF)"],
            ["Print", "Preview and print (Ctrl+P)"], ["Options", "Change Excel settings: AutoRecover, default font, ribbon"]],
           spans=[3, 9])
    m.steps(["Click File.", "Click Info.", "Look on the right: Properties shows Title, Author, Created and Last Modified."],
            label="Read this workbook's properties")
    m.pick("Where do you change how often AutoRecover saves?", ["Info", "Save As", "Print", "Options"], "Options",
           "File › Options › Save.")
    m.short("Open File › Info. What is the Author shown in this workbook's properties?", "ETEH Ltd - Eaglet2EagleHub Limited",
            "File › Info › Properties › Author.", alts=("ETEH Ltd", "Eaglet2EagleHub Limited", "ETEH"))
    m.tf("Formatting a cell is done in Backstage view.", False, "Backstage is for the file, not the cells.")

    m.sec("1.5.11", "Name Box and Formula Bar")
    m.say("The Name Box (left, above the grid) shows the address of the active cell. Type an address there and press Enter "
          "to jump straight to it. The Formula Bar shows what is really inside the active cell: the typed value or the "
          "formula behind a result.")
    m.steps(["Click the sheet tab Data_Stores25.", "Click in the Name Box, type E5 and press Enter.",
             f"Excel jumps to cell E5. The Formula Bar shows {st.Sales[3]}: the sales of {st.Store_Name[3]}.",
             "Now type I5 in the Name Box and press Enter. The Formula Bar shows a formula (it starts with =). The cell "
             "shows the answer; the Formula Bar shows how it was worked out. Formulas are taught in Module 1.7."],
            label="Worked example: jump to a cell with the Name Box")
    m.grid(["You type in the Name Box", "Excel goes to", "What is there"],
           [["E5", "Column E, row 5", f"Sales of {st.Store_Name[3]}: {naira(st.Sales[3])}"],
            ["B5", "Column B, row 5", st.Store_Name[3]], ["A1", "The top-left cell", "The header Store_ID"]], spans=[4, 3, 5])
    m.key("The cell shows the answer; the Formula Bar shows what is really stored. Read it before you trust a result.")
    m.short("Use the Name Box: go to cell B8 of Data_Stores25. Which store name is there?", st.Store_Name[6],
            "Type B8 in the Name Box, press Enter, read the cell (row 8 = the 7th store).", data="tStores25")
    m.num("Go to cell E8 of Data_Stores25. What number is in it? Type it without ₦ or commas.", int(st.Sales[6]),
          "Name Box › E8 › Enter. The Formula Bar shows the number without formatting.", data="tStores25")
    m.short("Go to cell D2 of Data_Stores25. Who is the manager?", st.Store_Manager[0], "Name Box › D2 › Enter.",
            data="tStores25")
    m.pick("Click cell I2 of Data_Stores25. Does the Formula Bar show a typed number or a formula?",
           ["A typed number", "A formula"], "A formula", "Margin is worked out by a formula (it starts with =).",
           data="tStores25")

    m.sec("1.5.12", "Column Headers, Row Headers and the Active Cell")
    m.say("Columns are lettered (A, B, C…) and rows are numbered (1, 2, 3…). A cell's address is its column letter then its "
          "row number, like C4. The active cell has a bold border: whatever you type goes there.")
    m.grid(["Action", "How"],
           [["Select a whole column", "Click its letter (or Ctrl+Space)"], ["Select a whole row", "Click its number (or Shift+Space)"],
            ["Make a column wider", "Drag the right edge of its letter"], ["AutoFit the width", "Double-click that edge"]],
           spans=[5, 7])
    m.grid(["Address", "Column", "Row"], [["C4", "C", 4], ["E13", "E", 13], ["A1", "A", 1]], spans=[4, 4, 4],
           label="Reading an address: letter first, then number")
    m.mc("What is the address of the cell in column F, row 9?", ["9F", "F9", "F-9", "R9CF"], "B", "Column letter, then row number.")
    m.pick("In the address H12, which part is the column?", ["H", "12"], "H", "The letter is the column.")
    m.num("In the address H12, which row is it?", 12, "The number is the row.")
    m.short(f"On Data_Stores25, which column letter holds the Profit data?", col("Profit"),
            "Look at the letter above the Profit header.", data="tStores25")

    m.sec("1.5.13", "Status Bar and View Modes")
    m.say("The status bar at the bottom shows Excel's mode and quick statistics for whatever cells you select: Average, "
          "Count and Sum, with no formula needed. Right-click the status bar to add Minimum and Maximum. Quick statistics "
          "are a check, not a result: they disappear when you click elsewhere.")
    sales = st.Sales
    m.steps(["Click the sheet tab Data_Stores25.", f"Click cell {col('Sales')}2, then drag down to {col('Sales')}13 (the 12 "
             f"Sales values).", "Look at the status bar at the bottom right.",
             "Right-click the status bar and tick Minimum and Maximum."],
            label="Worked example: read the total sales of the 12 stores from the status bar")
    m.worked([("Sum of the 12 Sales cells", "(read from the status bar)", float(sales.sum()), "naira", "Total FY2025 sales"),
              ("Average", "(read from the status bar)", float(sales.mean()), "naira", "Average sales per store"),
              ("Count", "(read from the status bar)", 12, "int", "12 cells selected"),
              ("Maximum", "(read from the status bar)", float(sales.max()), "naira", "The biggest store")],
             label="What the status bar shows for E2:E13")
    m.grid(["View", "Use"], [["Normal", "Everyday working"], ["Page Layout", "See pages, headers and footers"],
                             ["Page Break Preview", "Drag the blue page breaks"], ["Zoom", "Slider, or Ctrl + mouse wheel"]],
           spans=[4, 8], label="View modes (bottom right of the status bar)")
    m.num(f"Same steps, Profit column: select {col('Profit')}2:{col('Profit')}13 on Data_Stores25. What Sum does the status "
          f"bar show?", int(st.Profit.sum()), "Select the 12 Profit cells and read Sum.", data="tStores25")
    m.num(f"Select {col('Orders')}2:{col('Orders')}13 (Orders). What Sum does the status bar show?", int(st.Orders.sum()),
          "Select the 12 Orders cells and read Sum.", data="tStores25")
    m.num(f"Keep the Orders cells selected. What Maximum does the status bar show?", int(st.Orders.max()),
          "Add Maximum (right-click the status bar) and read it.", data="tStores25")
    m.num(f"Select {col('Target')}2:{col('Target')}13 (Target). What Sum does the status bar show?", int(st.Target.sum()),
          "Select the 12 Target cells and read Sum.", data="tStores25")
    m.tf("Quick statistics stay on screen after you click another cell.", False, "They vanish: write a formula to keep a result.")

    m.sec("1.5.14", "The Grid: 1,048,576 Rows × 16,384 Columns")
    m.say("A worksheet has 1,048,576 rows and 16,384 columns (A to XFD): over 17 billion cells. That is far more than most "
          "datasets need, but very large files become slow.")
    m.grid(["Limit", "Value"], [["Rows per sheet", "1,048,576"], ["Columns per sheet", "16,384 (the last is XFD)"],
                                ["Characters in one cell", "32,767"], ["Old .xls format", "65,536 rows × 256 columns"]],
           spans=[5, 7])
    m.steps(["Click any cell of an empty area.", "Press Ctrl+Down Arrow on an empty column: you land on row 1,048,576.",
             "Press Ctrl+Right Arrow on an empty row: you land on column XFD.", "Press Ctrl+Home to go back to A1."],
            label="See the edges of the grid")
    m.num("How many rows does one worksheet have?", 1048576, "1,048,576 rows.")
    m.short("What is the letter of the last column?", "XFD", "The 16,384th column is XFD.")
    m.tf("The old .xls format has more rows than .xlsx.", False, ".xls has only 65,536 rows.")

    m.sec("1.5.15", "Navigating Efficiently")
    m.say("The mouse is slow on big data. A few shortcuts move you anywhere at once.")
    m.grid(["Keys", "Moves to / selects"],
           [["Ctrl+Arrow", "The edge of the current block of data"], ["Ctrl+Shift+Arrow", "Selects to the edge of the data"],
            ["Ctrl+Home / Ctrl+End", "Cell A1 / the last used cell"],
            ["Ctrl+Page Down / Page Up", "Next / previous worksheet"], ["F5 or Ctrl+G", "Go To a cell"],
            ["Ctrl+A", "Select the current block (press again: whole sheet)"]], spans=[4, 8])
    first_blank = int(dirty[dirty.isna().all(axis=1)].index[0])
    m.steps(["Click the sheet tab Data_DirtySales. Click A1.",
             f"Press Ctrl+Down Arrow. Excel stops at row {first_blank + 1}, not at the end: row {first_blank + 2} is a blank "
             f"row. Ctrl+Arrow stops at the first blank cell.",
             f"Press Ctrl+End. Excel jumps to the last used cell: I{len(dirty) + 1}.",
             "Press Ctrl+Home to go back to A1."], label="Worked example: blank rows stop Ctrl+Down early")
    m.warn("A blank inside a column makes Ctrl+Arrow stop early: one more reason to avoid gaps in data.")
    m.num("On Data_Stores25, click A1 and press Ctrl+Down Arrow. Which row number do you land on?", len(st) + 1,
          "There are no blanks, so you reach the last store (row 13).", data="tStores25")
    m.short("On Data_Stores25, press Ctrl+End. What is the address of the last used cell?", f"J{len(st) + 1}",
            "Ctrl+End goes to the last used row and column.", data="tStores25")
    blank2 = int(dirty[dirty.isna().all(axis=1)].index[1])
    m.num(f"On Data_DirtySales, click A{first_blank + 3} (just below the first blank row) and press Ctrl+Down Arrow. Which row "
          f"number do you land on?", blank2 + 1, "Excel stops just above the next blank row.", data="tDirtySales",
          hint="Type the address in the Name Box to jump there first.")
    m.pick("Which keys take you back to cell A1?", ["Ctrl+End", "Ctrl+Home", "Ctrl+A", "F5"], "Ctrl+Home", "Ctrl+Home = A1.")

    m.sec("1.5.16", "Worksheets, Sheet Tabs and Workbook Structure")
    m.say("A workbook is the Excel file; a worksheet is one grid inside it, opened by its sheet tab. Organise a workbook "
          "like a report: raw data on its own sheet, workings next, the summary last, with clear tab names.")
    m.grid(["Action", "How"],
           [["Insert a sheet", "Shift+F11 or the + button"], ["Rename", "Double-click the tab"],
            ["Move or copy", "Right-click › Move or Copy (tick Create a copy)"], ["Colour", "Right-click › Tab Color"],
            ["Hide / unhide", "Right-click › Hide / Unhide"]], spans=[4, 8])
    m.steps(["Right-click the tab Data_Stores25 › Move or Copy.", "Tick 'Create a copy' and choose (move to end). Click OK.",
             "Excel adds a tab called Data_Stores25 (2). Double-click it and rename it Practice_Stores.",
             "Right-click it › Tab Color › pick green. Use this copy for practice; the original stays untouched."],
            label="Worked example: make a safe practice copy of a data sheet")
    m.warn("Clicking several tabs groups them: anything you type then goes into every grouped sheet. Click one tab to ungroup.")
    m.num("Count the sheet tabs of this workbook before you add any. How many module sheets start with '1.'? (1.1 to 1.9)", 9,
          "Nine module sheets: 1.1 to 1.9.")
    m.pick("Which key inserts a new sheet?", ["Shift+F11", "F12", "Ctrl+S", "Ctrl+Home"], "Shift+F11", "Shift+F11 = new sheet.")
    m.do([("Same steps as the worked example: copy Data_Stores25 and rename the copy Practice_Stores.",
           "A green tab Practice_Stores with the 12 stores. You will use it in Module 1.6.")], data="tStores25")
    m.do([("Make a practice copy of Data_DirtySales (right-click › Move or Copy › Create a copy). Rename it Practice_Dirty.",
           "A new tab Practice_Dirty with the same 3,387 rows. You will use it in Modules 1.6 and 1.9.")], data="tDirtySales")

    m.sec("1.5.17", "Customising the Excel Interface")
    m.say("A few settings make Excel faster and safer. Most of them live in File › Options.")
    m.grid(["Setting", "Where"],
           [["Add your own tab or group", "Options › Customize Ribbon"], ["Add commands to the QAT", "Options › Quick Access Toolbar"],
            ["AutoRecover every 5 minutes", "Options › Save"], ["Show or hide gridlines", "View tab › Show group"],
            ["Dark or light theme", "File › Account › Office Theme"]], spans=[5, 7])
    m.pick("Where do you hide gridlines?", ["View tab › Show group", "Insert tab", "Data tab", "File › Print"],
           "View tab › Show group", "View › Show › Gridlines.")
    m.do([("File › Options › Save: set 'Save AutoRecover information every' to 5 minutes.", "The box shows 5."),
          ("View › Show: untick Gridlines, then tick it again.", "The grid lines disappear, then come back.")])


def m16(m, k):
    st = W.table("tStores25")
    dirty = W.table("tDirtySales")

    m.sec("1.6.1", "Entering Text, Numbers and Dates")
    m.say("Click a cell, type, then press Enter (moves down) or Tab (moves right). Excel decides the type from what you type "
          "and shows it by alignment: text sits on the left, numbers and dates on the right.")
    m.grid(["You type", "Excel stores", "Note"],
           [["Lagos - Ikeja", "Text", "Sits on the left"], ["474430", "Number", "Sits on the right; format it later"],
            ["2025-01-01", "Date", "Year-month-day (ISO) is never misread"],
            ["01/02/2025", "Date: 1 Feb or 2 Jan?", "Depends on the computer's region settings"],
            ["007", "Number 7", "Type '007 (apostrophe first) to keep the zeros"]], spans=[3, 4, 5])
    m.grid(["Keys", "Does"], [["Ctrl+;", "Enters today's date"], ["Alt+Enter", "Starts a new line in the same cell"],
                              ["Esc", "Cancels what you are typing"]], spans=[3, 9], label="Handy keys")
    blank = pd.DataFrame({"Item": ["Store name", "Sales", "Date opened", "Store code"],
                          "Type_Here": [None, None, None, None]})
    t = m.table(blank, "tEntry16", "Practice Entry Table (empty, for typing)",
                label="Practice table: type the values from the steps into the Type_Here column")
    m.steps([f"Click cell {t.cell(0, 'Type_Here')}, type Lagos - Ikeja and press Enter. It sits on the LEFT: text.",
             f"In {t.cell(1, 'Type_Here')} type 474430 and press Enter. It sits on the RIGHT: a number.",
             f"In {t.cell(2, 'Type_Here')} type 2025-01-01 and press Enter. It sits on the right: a date.",
             f"In {t.cell(3, 'Type_Here')} type 007 and press Enter. Excel shows 7. Type '007 instead: now it shows 007."],
            label="Worked example: watch where Excel puts each value")
    m.pick("You type Lagos - Ikeja in a cell. Where does it sit?", ["Left", "Right"], "Left", "Text sits on the left.")
    m.pick("You type 474430 in a cell. Where does it sit?", ["Left", "Right"], "Right", "Numbers sit on the right.")
    m.mc("How do you keep the zeros in a code like 007?", ["Type 007", "Type '007", "Type 7", "Type 0.07"], "B",
         "The apostrophe tells Excel to store it as text.")
    m.mc("Which date can never be misread?", ["01/02/2025", "2025-02-01", "1/2/25", "02-01"], "B",
         "Year-month-day is clear everywhere.")
    m.pick("Which key enters today's date?", ["Ctrl+;", "Alt+Enter", "Esc", "Tab"], "Ctrl+;", "Ctrl + semicolon.")

    m.sec("1.6.2", "The Six Excel Data Types")
    m.say("A data type is the kind of value a cell holds. Excel knows six: Number, Text, Date/Time, Logical (TRUE/FALSE), "
          "Error and Array. The type matters: Excel adds numbers but skips text, so a number stored as text drops out of a "
          "total. Like a bus head count where a child's ticket is written down as 'luggage'.")
    m.grid(["Type", "Example", "How to spot it"],
           [["Number", "474430, 0.2", "Sits on the right"], ["Text", "Lagos - Ikeja, '007", "Sits on the left"],
            ["Date/Time", "2025-01-01", "Sits on the right; it is a number underneath"], ["Logical", "TRUE, FALSE", "Centred"],
            ["Error", "#DIV/0!, #N/A", "Starts with #"], ["Array", "A list that spills from one formula", "Blue border (Week 2)"]],
           spans=[2, 5, 5])
    types = ["Number", "Text", "Date/Time", "Logical", "Error", "Array"]
    m.pick("What type is TRUE?", types, "Logical", "TRUE and FALSE are logical values.")
    m.pick("What type is #N/A?", types, "Error", "It starts with #.")
    m.pick("What type is 'Lagos - Ikeja'?", types, "Text", "Words are text.")
    dsales = dirty.Sales.dropna()
    n_text = int(sum(isinstance(v, str) for v in dsales))
    m.pick("On Data_DirtySales, some Sales cells look like ₦1,399,930 and sit on the LEFT. What type are they really?",
           types, "Text", "Left-aligned = text: they will drop out of a total.", data="tDirtySales")
    m.tf("A number stored as text is still added into totals.", False, "Text is skipped: the total comes out too small.")

    m.sec("1.6.3", "Editing, Replacing and Clearing Cell Contents")
    m.say("Typing over a cell replaces everything in it. To change only part of it, edit in place with F2. The Delete key "
          "removes the contents but keeps the formatting; Home › Clear lets you choose what to clear.")
    m.grid(["Action", "How"],
           [["Replace the whole cell", "Select it and type"], ["Edit part of a cell", "F2 (or double-click), edit, Enter"],
            ["Cancel an edit", "Esc"], ["Delete contents only", "Delete key (formats stay)"],
            ["Clear formats, contents or all", "Home › Editing › Clear"], ["Undo / redo", "Ctrl+Z / Ctrl+Y"]], spans=[4, 8])
    m.steps(["Go to the practice table tEntry16 (block 1.6.1).", "Click the cell with Lagos - Ikeja, press F2.",
             "Press Backspace five times to delete 'Ikeja', type Lekki, press Enter.",
             "Press Ctrl+Z: Lagos - Ikeja comes back."], label="Worked example: edit part of a cell")
    m.pick("Which key edits a cell in place?", ["F2", "F12", "Esc", "Delete"], "F2", "F2 = edit.")
    m.pick("Which keys undo?", ["Ctrl+Z", "Ctrl+Y", "Ctrl+S", "Ctrl+N"], "Ctrl+Z", "Ctrl+Z = undo.")
    m.tf("The Delete key also removes the cell's formatting.", False, "Delete removes contents; formats stay.")

    m.sec("1.6.4", "Inserting, Deleting, Hiding and Resizing Rows and Columns")
    m.say("Inserting and deleting shift the cells around them. Hiding keeps the data but takes it out of view.")
    m.grid(["Action", "How"],
           [["Insert", "Select row(s) or column(s), Ctrl+Plus"], ["Delete", "Select row(s) or column(s), Ctrl+Minus"],
            ["Hide", "Right-click the row number or column letter › Hide"],
            ["Unhide", "Select both sides, right-click › Unhide"], ["AutoFit width", "Double-click the right edge of the column letter"]],
           spans=[3, 9])
    m.steps(["On your Practice_Stores sheet (block 1.5.16), right-click the column letter D (Store_Manager) › Hide.",
             "Column D disappears: the letters jump from C to E.", "Select columns C and E, right-click › Unhide.",
             "Double-click the right edge of column B's letter: it fits the longest store name."],
            label="Worked example: hide and unhide a column")
    m.warn("Hidden rows are still included in totals and are easy to miss. Delete what you do not need; use filters "
           "(Module 1.8) to hide rows for a while.")
    m.mc("A column's letters jump from C to E. What does that tell you?", ["Column D is hidden", "Column D was deleted forever",
                                                                         "Excel is broken", "Nothing"], "A",
         "A missing letter means a hidden column.")
    m.pick("Which keys insert a row after you select one?", ["Ctrl+Plus", "Ctrl+Minus", "Ctrl+9", "Ctrl+0"], "Ctrl+Plus",
           "Ctrl+Plus inserts.")
    m.do([("On Practice_Stores, hide column D, then unhide it.", "Column D (Store_Manager) disappears, then comes back."),
          ("AutoFit column B by double-clicking the edge of its letter.", "Every store name fits in the column.")])

    m.sec("1.6.5", "Copy, Cut, Paste and Paste Special")
    m.say("Ctrl+C copies, Ctrl+X cuts (moves), Ctrl+V pastes everything. Paste Special (Ctrl+Alt+V) lets you choose what to "
          "paste: values only, formats only, or turn rows into columns (Transpose).")
    m.grid(["Paste Special option", "Use it to"],
           [["Values", "Paste the results only, without formulas"], ["Formats", "Copy the formatting only"],
            ["Transpose", "Turn rows into columns"], ["Divide", "Convert in bulk, e.g. divide by 1,000,000 for millions"]],
           spans=[4, 8])
    m.steps(["On Data_Stores25 select I2:I13 (Margin: formulas).", "Ctrl+C. Click an empty cell on your Practice_Stores "
             "sheet, e.g. L2.", "Ctrl+Alt+V › Values › OK.", "Click L2: the Formula Bar now shows a plain number, not a "
             "formula. Press Esc to clear the moving border."], label="Worked example: paste values only")
    opts = ["Values", "Formats", "Transpose", "Divide"]
    m.pick("You want the results without the formulas. Which option?", opts, "Values", "Values pastes results only.")
    m.pick("You want to turn a row of headers into a column. Which option?", opts, "Transpose", "Transpose swaps rows and columns.")
    m.pick("Which keys open Paste Special?", ["Ctrl+V", "Ctrl+Alt+V", "Ctrl+C", "Ctrl+X"], "Ctrl+Alt+V", "Ctrl+Alt+V.")
    m.do([("Copy the 12 store names (B2:B13 of Data_Stores25) and paste them with Transpose into row 20 of Practice_Stores.",
           "The 12 names now run across row 20.")], data="tStores25")

    m.sec("1.6.6", "AutoFill, Series and Custom Lists")
    m.say("AutoFill continues a pattern. Type the start, then drag the fill handle (the small square at the bottom-right "
          "corner of the selected cell) or double-click it.")
    m.grid(["Start with", "AutoFill gives"],
           [["Jan", "Feb, Mar, Apr…"], ["Q1", "Q2, Q3, Q4, Q1…"], ["ST01", "ST02, ST03… ST12"],
            ["2025-01-01", "2025-01-02, 2025-01-03…"], ["5, 10 (two cells)", "15, 20, 25…"]], spans=[4, 8])
    af = pd.DataFrame({"Month": ["Jan"] + [None] * 11, "Store_Code": ["ST01"] + [None] * 11,
                       "Step_5": [5, 10] + [None] * 10})
    t = m.table(af, "tFill16", "Practice AutoFill Table (fill the empty cells)",
                label="Practice table: AutoFill each column down to row 12 of the table")
    m.steps([f"Click {t.cell(0, 'Month')} (Jan). Point at the small square at its bottom-right corner: the pointer becomes a "
             f"thin black +.", f"Drag down to {t.cell(11, 'Month')}. Excel fills Feb, Mar … Dec.",
             f"Do the same with {t.cell(0, 'Store_Code')} (ST01): Excel fills ST02 … ST12.",
             f"For Step_5, select BOTH {t.cell(0, 'Step_5')} and {t.cell(1, 'Step_5')} (5 and 10) first, then drag: 15, 20, 25 …"],
            label="Worked example: fill months and codes")
    m.short(f"After filling tFill16, what is in the last Month cell ({t.cell(11, 'Month')})?", "Dec",
            "Jan … Dec: the 12th month.", data="tFill16", alts=("December",))
    m.short(f"What is in the last Store_Code cell ({t.cell(11, 'Store_Code')})?", "ST12", "ST01 … ST12.", data="tFill16")
    m.num(f"What is in the last Step_5 cell ({t.cell(11, 'Step_5')})?", 60, "5, 10, 15 … the 12th value is 60.",
          data="tFill16")
    m.mc("What do you drag to AutoFill?", ["The Name Box", "The fill handle (small square at the corner)", "The sheet tab",
                                           "The ribbon"], "B", "The fill handle.")

    m.sec("1.6.7", "Flash Fill (Ctrl+E)")
    m.say("Flash Fill copies a pattern from one example you type. Show Excel what you want once, press Ctrl+E, and it fills "
          "the rest of the column. Check several rows: Flash Fill guesses. Its results are typed values, not formulas.")
    ff = st[["Store_Name"]].copy()
    ff["City"] = [st.Store_Name[0].split(" - ")[0]] + [None] * 11
    t = m.table(ff, "tFlash16", "Practice Flash Fill Table (SuperMart store names)",
                label="Practice table: split the city out of each store name")
    m.steps([f"Look at {t.cell(0, 'City')}: we typed Lagos (the part before ' - ').",
             f"Click {t.cell(1, 'City')} (the empty cell below).", "Press Ctrl+E (or Data › Flash Fill).",
             "Excel fills Lagos, Ibadan, Port Harcourt, Benin City … Check a few rows."],
            label="Worked example: Flash Fill the city")
    m.short(f"After Flash Fill, what city is in the City cell for 'Port Harcourt - GRA'?", "Port Harcourt",
            "The part before ' - '.", data="tFlash16")
    m.short(f"What city is shown for 'Enugu - Independence Layout'?", "Enugu", "The part before ' - '.", data="tFlash16")
    m.tf("Flash Fill results update by themselves if the store name changes.", False, "They are typed values, not formulas.")
    m.pick("Which keys run Flash Fill?", ["Ctrl+E", "Ctrl+F", "Ctrl+H", "Ctrl+T"], "Ctrl+E", "E for … Flash Fill (Ctrl+E).")

    m.sec("1.6.8", "Formatting Cells with Ctrl+1")
    m.say("Formatting changes how a value LOOKS (font, borders, fill, number format, alignment) without changing the value "
          "stored. Ctrl+1 opens Format Cells, which has every option in one place.")
    m.grid(["Format Cells tab", "Controls"],
           [["Number", "How numbers, money, percentages and dates look"], ["Alignment", "Position, wrap text"],
            ["Font", "Typeface, size, bold, colour"], ["Border", "Lines around cells"], ["Fill", "Background colour"],
            ["Protection", "Locked and hidden cells"]], spans=[3, 9])
    m.warn("Formatting never changes the value: 0.127438 shown as 12.7% is still 0.127438 in calculations.")
    tabs = ["Number", "Alignment", "Font", "Border", "Fill", "Protection"]
    m.pick("Which Format Cells tab changes the background colour?", tabs, "Fill", "Fill = background.")
    m.pick("Which tab shows a number as a percentage?", tabs, "Number", "The Number tab.")
    m.pick("Which keys open Format Cells?", ["Ctrl+1", "Ctrl+F1", "Ctrl+E", "F2"], "Ctrl+1", "Ctrl+1.")
    m.tf("Formatting 0.2 as 20% changes the stored value to 20.", False, "The stored value stays 0.2.")

    m.sec("1.6.9", "Formatting Dates, Currency, Percentages and Decimals")
    m.say("The same stored number can look completely different. Choose the format that makes the meaning obvious.")
    raw = pd.DataFrame({"Store_Name": st.Store_Name[:4], "Sales": st.Sales[:4], "Margin": st.Margin[:4].round(4),
                        "Open_Date": pd.to_datetime(["2018-03-01", "2019-07-15", "2020-01-06", "2017-11-20"])})
    t = m.table(raw, "tFormat16", "Practice Formatting Table (four SuperMart stores)",
                fmts={"Sales": "gen", "Margin": "gen", "Open_Date": "gen"},
                label="Practice table: unformatted values (Sales, Margin and Open_Date show as plain numbers)")
    m.grid(["Stored value", "Format (Ctrl+1 › Number)", "Code", "Shows"],
           [["733215255", "Number, 1000 separator", "#,##0", "733,215,255"],
            ["733215255", "Currency, naira", "\"₦\"#,##0", "₦733,215,255"],
            ["0.127438", "Percentage, 1 decimal", "0.0%", "12.7%"],
            ["45658", "Date, ISO", "yyyy-mm-dd", "2025-01-01"]], spans=[3, 4, 2, 3], label="One value, many formats")
    m.steps([f"Select {t.cell(0, 'Sales')}:{t.cell(3, 'Sales')} (Sales). Ctrl+1 › Number › Number, tick 'Use 1000 Separator', "
             f"0 decimal places › OK. 146388345 now shows 146,388,345.",
             f"Select the Margin cells. Ctrl+1 › Percentage, 1 decimal place › OK. 0.2006 shows 20.1%.",
             f"Select the Open_Date cells. Ctrl+1 › Custom › type yyyy-mm-dd › OK. 43160 shows 2018-03-01."],
            label="Worked example: format the Sales column")
    m.warn("Enter rates as decimals (0.127). Typing 12.7 and then formatting as % gives 1270%.")
    m.pick(f"Format the Margin cell of Ibadan - Ring Road ({t.cell(2, 'Margin')}) as Percentage with 1 decimal. What does it show?",
           ["-12.5%", "-0.1%", "-1251%", "12.5%"], "-12.5%", f"Stored value {raw.Margin[2]} › -12.5%.", data="tFormat16")
    m.pick(f"Format {t.cell(1, 'Open_Date')} with the code yyyy-mm-dd. What does it show?",
           ["2019-07-15", "15/07/2019", "43661", "July 2019"], "2019-07-15", "ISO date format.", data="tFormat16")
    m.mc(f"Format {t.cell(3, 'Sales')} as Number with a 1000 separator and 0 decimals. What does it show?",
         [f"{raw.Sales[3]:,}", f"{raw.Sales[3]}", f"₦{raw.Sales[3] / 1e6:.1f}m", "#####"], "A",
         "Commas every three digits (widen the column if you see #####).", data="tFormat16")
    m.tf("If a cell shows #####, the number is wrong.", False, "The column is just too narrow: widen it.")

    m.sec("1.6.10", "Alignment, Wrap Text and the Merge-Cell Trap")
    m.say("Alignment positions text in the cell; Wrap Text puts long text on several lines. Merging cells looks neat but "
          "breaks sorting, filtering and copying. To centre a title over several columns, use Center Across Selection.")
    m.steps(["Select the title cells across the columns.", "Ctrl+1 › Alignment tab.",
             "Horizontal: Center Across Selection › OK. The title is centred, but no cells are merged."],
            label="The safe alternative to Merge")
    m.warn("Never merge cells inside a data table: you cannot sort or filter through merged cells (Tidy Law 11).")
    m.mc("What is the safe alternative to merging a title over columns?", ["Merge & Center", "Center Across Selection",
                                                                         "Delete the columns", "Wrap Text"], "B",
         "It looks the same and breaks nothing.")
    m.tf("Merged cells inside a data table are fine for sorting.", False, "Merged cells block sorting and filtering.")
    m.pick("Long header text should go onto two lines. Which tool?", ["Wrap Text", "Merge", "Indent"], "Wrap Text",
           "Wrap Text splits it onto lines.")

    m.sec("1.6.11", "Cell Styles, Themes and Conditional Formatting Basics")
    m.say("Cell Styles apply saved formatting in one click; Themes change fonts and colours for the whole workbook; "
          "conditional formatting changes a cell's look automatically from its value, like a traffic light: you see red "
          "and stop.")
    cf = st[["Store_Name", "Profit", "Margin"]].copy()
    t = m.table(cf, "tCondFmt16", "SuperMart Store Profit and Margin FY2025 (for conditional formatting)",
                fmts={"Profit": "naira", "Margin": "pct"}, label="Practice table: profit and margin of the 12 stores")
    m.steps([f"Select the Margin cells {t.cell(0, 'Margin')}:{t.cell(11, 'Margin')}.",
             "Home › Conditional Formatting › Highlight Cells Rules › Less Than.",
             "Type 0, choose Light Red Fill with Dark Red Text, OK.",
             f"{int((cf.Margin < 0).sum())} cells turn red: the loss-making stores."],
            label="Worked example: highlight the stores with a negative margin")
    m.num("Same steps on the Profit cells of tCondFmt16: highlight Profit Less Than 0. How many cells turn red?",
          int((cf.Profit < 0).sum()), "The same five loss-making stores.", data="tCondFmt16")
    m.num("Now on the Margin cells add a rule: Greater Than 0.25 with Green Fill. How many cells turn green?",
          int((cf.Margin > 0.25).sum()), "Margins above 25%.", data="tCondFmt16")
    m.mc("Conditional formatting is like ...", ["A traffic light", "A calculator", "A printer", "A file name"], "A",
         "It colours cells by their value.")

    m.sec("1.6.12", "Freeze Panes and Split")
    m.say("Freeze Panes keeps the header row (and first column) visible while you scroll. Split divides the window into "
          "parts that scroll separately.")
    m.grid(["Option (View › Freeze Panes)", "Keeps visible"],
           [["Freeze Top Row", "Row 1"], ["Freeze First Column", "Column A"],
            ["Freeze Panes", "Everything above and left of the active cell"], ["Split", "Four panes that scroll separately"]],
           spans=[5, 7])
    m.steps(["Go to your Practice_Dirty sheet (a copy of Data_DirtySales).", "Click cell B2.",
             "View › Freeze Panes › Freeze Panes (or Alt, W, F, F).",
             "Scroll down to row 500 and right: row 1 (headers) and column A (Row_ID) stay on screen.",
             "View › Freeze Panes › Unfreeze Panes to undo."], label="Worked example: freeze the header row and the first column")
    m.mc("To freeze row 1 AND column A together, which cell do you click first?", ["A1", "B2", "A2", "B1"], "B",
         "Everything above and left of B2 stays visible.")
    m.pick("You only want the header row to stay visible. Which option?", ["Freeze Top Row", "Freeze First Column", "Split"],
           "Freeze Top Row", "Row 1 only.")
    m.do([("On Practice_Dirty freeze the top row, scroll to row 2000 and back.", "The header row stays on screen.")],
         data="tDirtySales", hint="Use your copy (Practice_Dirty) made in block 1.5.16.")

    m.sec("1.6.13", "Printing and Page Setup")
    m.say("Set up the page before printing or saving as PDF, and always check Print Preview first.")
    m.grid(["Setting", "Use"],
           [["Orientation", "Landscape for wide tables"], ["Print Area", "Print only the selected cells"],
            ["Print Titles", "Repeat the header row on every page"], ["Scale to Fit", "Fit all columns on one page wide"],
            ["Header / Footer", "Page numbers, file name, date"]], spans=[4, 8])
    m.steps(["Go to Data_Stores25. Press Ctrl+P: the preview appears.", "Settings: Landscape Orientation.",
             "Settings: Fit All Columns on One Page.", "Page Setup › Sheet › Rows to repeat at top: $1:$1.",
             "Press Esc to close without printing."], label="Worked example: set up a long table for printing")
    m.pick("Which setting repeats the header row on every page?", ["Print Titles", "Print Area", "Orientation"], "Print Titles",
           "Print Titles › rows to repeat.")
    m.pick("A wide table should be printed in ...", ["Portrait", "Landscape"], "Landscape", "Landscape is wider.")
    m.pick("Which keys open Print Preview?", ["Ctrl+P", "Ctrl+1", "F12", "Ctrl+N"], "Ctrl+P", "Ctrl+P = print.")

    m.sec("1.6.14", "Find & Replace, Go To Special and Data Validation")
    m.say("Find & Replace (Ctrl+H) fixes many cells at once. Go To Special (F5 › Special) selects cells of one kind, such as "
          "blanks. Data Validation (Data › Data Validation) stops bad values from being typed in at all.")
    ik_all = dirty.Store_Name.dropna()
    n_upper = int((ik_all == "LAGOS - IKEJA").sum())
    n_any = int(ik_all.str.lower().eq("lagos - ikeja").sum())
    m.steps(["Go to your Practice_Dirty sheet (never fix the original data sheet).", "Press Ctrl+H. Find what: LAGOS - IKEJA. "
             "Replace with: Lagos - Ikeja.", "Click Options and tick Match case (so only the capital-letter version is found).",
             f"Click Find All first: Excel lists {n_upper} cells. Then click Replace All: '{n_upper} replacements'."],
            label="Worked example: fix the capital-letter store name with Find & Replace")
    m.warn("Replace All with an empty 'Find what' or a short word can change far more cells than you meant. Click Find All "
           "first to see the matches.")
    m.steps(["Select column A of Practice_Dirty.", "Press F5 › Special › Blanks › OK.",
             "Excel selects only the blank cells: these are the 15 empty rows."], label="Worked example: find blank cells with Go To Special")
    m.steps(["Select the Zone cells of a small list.", "Data › Data Validation › Allow: List.",
             "Source: North-Central,South-East,South-South,South-West › OK.",
             "Now the cells have a drop-down list; typing anything else gives an error."],
            label="Worked example: a drop-down list for Zone")
    n_lower = int((ik_all == "lagos - ikeja").sum())
    m.num("Same steps, lower-case version: on Practice_Dirty, Ctrl+H with Match case ticked, find lagos - ikeja. How many "
          "cells does Find All list?", n_lower, "Match case finds only the all-lower-case spelling.", data="tDirtySales",
          hint="Use your copy Practice_Dirty, not the original sheet.")
    m.num("Now UNtick Match case and Find All 'lagos - ikeja' again (before replacing anything). How many cells now?", n_any,
          "Without Match case every spelling of the name is found.", data="tDirtySales")
    m.do([("On Practice_Dirty select A2:A3388, press F5 › Special › Blanks › OK.",
           "Only the 15 empty cells are selected (one roughly every 212 rows). Press an arrow key to cancel the selection.")],
         data="tDirtySales")
    m.tf("Go To Special › Blanks selects every cell in the sheet.", False, "It selects only the empty cells in the selection.")
    m.pick("Which tool stops a wrong zone from being typed in the first place?", ["Find & Replace", "Go To Special",
                                                                                "Data Validation"], "Data Validation",
           "Validation prevents bad entries.")
