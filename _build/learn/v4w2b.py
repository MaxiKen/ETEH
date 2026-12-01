"""Edition 4 · Week 2 · Modules 2.3 - 2.4: connecting with Power Query; web and PDF sources.

Still no new worksheet functions: Power Query does the work; students check it with the Week 1 functions.
"""
from __future__ import annotations

import pandas as pd

from v4w2k import A, BUL, DR, MF, N, S25, ST, WEB, countif_eq, facts, practical


PATH23 = "C:\\ETEH\\ETEH_Bootcamp_Pack\\01_Section_Examples\\Week_2\\Module_2.3_Files\\"


# ====================================================================== 2.3
def m23(m, k):
    f = facts()
    on, hd = f["online"], f["online_headers"]

    # ------------------------------------------------------------------ 2.3.1
    m.sec("2.3.1", "Connecting to Excel Workbooks")
    m.say("When Power Query connects to a workbook it first reads a list of everything inside it: every sheet, table and named "
          "range. That list is the Source step. Picking one item adds a Navigation step that finds it by its name and kind, "
          "so the query still works if the sheets are moved around.")
    m.code(f'let\n    Source       = Excel.Workbook(File.Contents("{PATH23}SuperMart_Online_Export_RAW.xlsx"), null, true),\n'
           '    Transactions = Source{[Item = "Transactions", Kind = "Sheet"]}[Data],\n'
           '    Promoted     = Table.PromoteHeaders(Transactions, [PromoteAllScalars = true])\nin\n    Promoted',
           label="The M code behind the Navigator (Home › Advanced Editor shows it)")
    practical(m, "Connect to the online export and look at the Source step", [
        "Data › Get Data › From File › From Excel Workbook › Module_2.3_Files › SuperMart_Online_Export_RAW.xlsx › Import.",
        "Tick Sellers › Transform Data. Applied Steps: Source, Navigation, Promoted Headers, Changed Type.",
        "Click the Source step: a small table with one row per sheet and the columns Name, Data, Item, Kind, Hidden.",
        "Click the Navigation step: the Sellers sheet. Home › Close & Load To… › Only Create Connection (we use it in 2.3.4)."])
    m.worked([("Rows in the Source step table", "(Source step preview)", len(on), "int", "One per sheet"),
              ("Rows loaded from Sellers", "(status bar after Promoted Headers)", on["Sellers"][0], "int", "200 sellers")],
             label="Worked example: what the workbook connection shows")
    m.num("Same steps with the Products sheet: how many rows load?", on["Products"][0], "800 products.", data="f23_online")
    m.num("Same steps with the Customers sheet: how many columns does it have?", on["Customers"][1], "15 columns.",
          data="f23_online")
    m.short("What is the name of the FIRST column of the Products sheet?", hd["Products"][0], "product_id.", data="f23_online")
    m.pick("In the Source step, which column holds each sheet's contents?", ["Name", "Data", "Item", "Kind"], "Data",
           "Data holds the table; Navigation drills into it.")
    m.pick("For a worksheet, what does the Kind column say?", ["Sheet", "Table", "DefinedName", "Workbook"], "Sheet",
           "Kind = Sheet (an Excel table would say Table).")
    m.tf("The Navigation step finds the sheet by its name, so moving the sheet to another position does not break it.", True,
         "Source{[Item = \"Sellers\", Kind = \"Sheet\"]} looks it up by name.")

    # ------------------------------------------------------------------ 2.3.2
    m.sec("2.3.2", "Connecting to CSV Files")
    m.say("Csv.Document reads a text file with the options you give it: the delimiter, the number of columns, the encoding and "
          "how quotes are handled. QuoteStyle.Csv honours text qualifiers, so a comma inside quotes stays in its field.")
    m.code(f'let\n    Source   = Csv.Document(File.Contents("{PATH23}SuperMart_Sales_2025_DIRTY.csv"),\n'
           '                   [Delimiter = ",", Columns = 21, Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),\n'
           '    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true])\nin\n    Promoted',
           label="Connect to the dirty sales file")
    practical(m, "Connect to the CSV and read its M options", [
        "Data › From Text/CSV › Module_2.3_Files › SuperMart_Sales_2025_DIRTY.csv › Transform Data.",
        "Home › Advanced Editor: find Delimiter, Columns, Encoding and QuoteStyle in the Source line. Close it.",
        "Close & Load. The data matches tDirty25, so answer a business question from it: how many lines were shipped "
        "Same Day? (worked example)."])
    m.worked([("Encoding number for UTF-8", "(read the Source line)", 65001, "int", "Encoding = 65001"),
              ("Lines shipped Same Day", '=COUNTIF(tDirty25[Ship_Mode],"Same Day")', countif_eq(DR.Ship_Mode, "Same Day"), "int",
               "A first answer from the connected file")],
             label="Worked example: options, then a first answer")
    for mode in ["First Class", "Second Class", "Standard Class"]:
        m.num(f'Same steps: how many lines were shipped {mode}?', countif_eq(DR.Ship_Mode, mode),
              f'=COUNTIF(tDirty25[Ship_Mode],"{mode}").', formula=f'=COUNTIF(tDirty25[Ship_Mode],"{mode}")', data="tDirty25")
    m.num("Same steps on Segment: how many lines are Corporate?", countif_eq(DR.Segment, "Corporate"),
          '=COUNTIF(tDirty25[Segment],"Corporate").', formula='=COUNTIF(tDirty25[Segment],"Corporate")', data="tDirty25")
    m.pick("Which QuoteStyle keeps \"Round Wall Clock, Black\" in ONE field?", ["QuoteStyle.Csv", "QuoteStyle.None"], "QuoteStyle.Csv",
           "QuoteStyle.Csv respects the quotes.")
    m.pick("What Columns value does the M code give for this file?", ["14", "19", "21", "22"], "21", "21 columns.")
    m.tf("Changing Delimiter to \";\" in the Source line would read a semicolon file.", True, "The delimiter is just an option.")

    # ------------------------------------------------------------------ 2.3.3
    m.sec("2.3.3", "Connecting to Text Files")
    m.say("Text files use the same Csv.Document function with a different delimiter. A fixed-width file has no delimiter: "
          "Power Query splits it at character positions instead.")
    m.code(f'let\n    Source   = Csv.Document(File.Contents("{PATH23}Mercyland_Episodes_2023_Pipe_Delimited.txt"),\n'
           '                   [Delimiter = "|", Columns = 22, Encoding = 65001]),\n'
           '    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),\n'
           '    Typed    = Table.TransformColumnTypes(Promoted, {{"Admit_Date", type date}, {"Age", Int64.Type},\n'
           '                   {"Bill_Amount_NGN", type number}})\nin\n    Typed', label="Connect to the Mercyland pipe file")
    practical(m, "Connect, set three types, then answer from the data", [
        "Data › From Text/CSV › Module_2.3_Files › Mercyland_Episodes_2023_Pipe_Delimited.txt › Delimiter: --Custom-- | › "
        "Transform Data.",
        "Set Admit_Date to Date, Age to Whole Number and Bill_Amount_NGN to Decimal Number (click the type icon on each header).",
        "Close & Load. The 14 columns we need are on Data_Adm23 as tAdm23: work out the average stay (worked example)."])
    m.worked([("Average length of stay (days)", "=AVERAGE(tAdm23[LOS_Days])", float(A.LOS_Days.mean()), "dec2",
               "Only works once LOS_Days is a number"),
              ("Longest stay (days)", "=MAX(tAdm23[LOS_Days])", int(A.LOS_Days.max()), "int", "")],
             label="Worked example: answers that need the right types")
    m.num("Same steps: the average age of patients. Type =AVERAGE(tAdm23[Age]).", float(A.Age.mean()), "AVERAGE of Age.",
          fmt="dec2", formula="=AVERAGE(tAdm23[Age])", data="tAdm23")
    m.num("Same steps: the largest single bill. Type =MAX(tAdm23[Bill_Amount_NGN]).", float(A.Bill_Amount_NGN.max()),
          "MAX of Bill_Amount_NGN.", fmt="naira", formula="=MAX(tAdm23[Bill_Amount_NGN])", data="tAdm23")
    m.num("Same steps: the average bill.", float(A.Bill_Amount_NGN.mean()), "=AVERAGE(tAdm23[Bill_Amount_NGN]).", fmt="naira",
          formula="=AVERAGE(tAdm23[Bill_Amount_NGN])", data="tAdm23")
    m.num("How many admissions were readmitted within 30 days (Readmitted_30d = Yes)?", int((A.Readmitted_30d == "Yes").sum()),
          '=COUNTIF(tAdm23[Readmitted_30d],"Yes").', formula='=COUNTIF(tAdm23[Readmitted_30d],"Yes")', data="tAdm23")
    m.num("How many admissions were covered by Avon HMO? Use the HMO column.", int((A.HMO == "Avon HMO").sum()),
          '=COUNTIF(tAdm23[HMO],"Avon HMO").', formula='=COUNTIF(tAdm23[HMO],"Avon HMO")', data="tAdm23")
    m.pick("What Delimiter value goes in Csv.Document for this file?", ["Comma", "Semicolon", "Pipe", "Tab"], "Pipe",
           'The pipe: Delimiter="|".')
    m.tf("A fixed-width file is split by a delimiter character.", False, "Fixed width = split at character positions.")

    # ------------------------------------------------------------------ 2.3.4
    m.sec("2.3.4", "Importing Multiple Worksheets from One Workbook")
    m.say("Tick 'Select multiple items' in the Navigator to bring several sheets in at once: each becomes its own query. "
          "Related sheets share key columns (an ID that appears in both), which is how they will be joined in Week 3.")
    m.grid(["Sheet", "Rows", "Columns", "Key columns"],
           [["Transactions", on["Transactions"][0], on["Transactions"][1], "seller_id, product_id, customer_id, delivery_id"],
            ["Sellers", on["Sellers"][0], on["Sellers"][1], "seller_id"], ["Products", on["Products"][0], on["Products"][1],
                                                                            "product_id, seller_id"],
            ["Deliveries", on["Deliveries"][0], on["Deliveries"][1], "delivery_id, order_id, customer_id"],
            ["Customers", on["Customers"][0], on["Customers"][1], "customer_id"]], spans=[3, 2, 2, 5],
           label="SuperMart_Online_Export_RAW.xlsx: five related sheets")
    practical(m, "Bring three sheets in together", [
        "Data › Get Data › From File › From Excel Workbook › Module_2.3_Files › SuperMart_Online_Export_RAW.xlsx.",
        "In the Navigator tick 'Select multiple items', then tick Transactions, Sellers and Products › Transform Data.",
        "The Queries pane shows three queries. Select them › right-click › Move To Group › New Group › Online.",
        "Work out how many rows the three queries hold together (worked example: plain arithmetic)."])
    m.worked([("Rows in Transactions + Sellers + Products", f"={on['Transactions'][0]}+{on['Sellers'][0]}+{on['Products'][0]}",
               on["Transactions"][0] + on["Sellers"][0] + on["Products"][0], "int", "Three queries")],
             label="Worked example: what three ticks bring in")
    m.num("Same steps: rows in Deliveries + Customers together?", on["Deliveries"][0] + on["Customers"][0],
          f"{on['Deliveries'][0]:,} + {on['Customers'][0]:,}.", formula=f"={on['Deliveries'][0]}+{on['Customers'][0]}",
          data="f23_online")
    m.num("Same steps: COLUMNS in Transactions + Sellers + Products together?",
          on["Transactions"][1] + on["Sellers"][1] + on["Products"][1], "15 + 14 + 15.",
          formula=f"={on['Transactions'][1]}+{on['Sellers'][1]}+{on['Products'][1]}", data="f23_online")
    for s, a in [("Transactions to Deliveries", "delivery_id"), ("Products to Sellers", "seller_id"),
                 ("Transactions to Customers", "customer_id"), ("Transactions to Products", "product_id")]:
        m.pick(f"Which key column links {s}?", ["delivery_id", "seller_id", "customer_id", "product_id"], a, f"{a}.")
    m.tf("Each ticked sheet becomes its own query.", True, "One query per item.")

    # ------------------------------------------------------------------ 2.3.5
    m.sec("2.3.5", "Combining Files from a Folder")
    m.say("From Folder lists every file in a folder. Combine applies the steps built on ONE sample file to all of them and "
          "stacks the results into one table. A new month's file dropped into the folder is picked up at the next refresh.")
    t = m.table(MF, "tMonthFiles", "SuperMart Monthly Sales FY2025 (12 CSV files)", fmts={"Rows": "int", "Sales": N},
                label="tMonthFiles: the 12 files in Module_2.3_Files › SuperMart_Monthly_Sales_2025, with rows and sales in each")
    practical(m, "Combine the 12 monthly files into one table", [
        "Data › Get Data › From File › From Folder › Module_2.3_Files › SuperMart_Monthly_Sales_2025 › Open.",
        "Combine › Combine & Transform Data › pick the first file as the sample › OK.",
        "Keep the Source.Name column: it records which file each row came from. Close & Load.",
        "Check the combined table against tMonthFiles and against tSales25 (worked example)."])
    m.worked([("Rows in the 12 files", "=SUM(tMonthFiles[Rows])", int(MF.Rows.sum()), "int", "Rows expected after Combine"),
              ("Sales in the 12 files", "=SUM(tMonthFiles[Sales])", int(MF.Sales.sum()), N, ""),
              ("Difference from the clean FY2025 table", "=SUM(tMonthFiles[Sales])-SUM(tSales25[Sales])",
               int(MF.Sales.sum() - S25.Sales.sum()), N, "0: the folder holds the whole year")],
             label="Worked example: control totals for the combined table")
    m.num("Same steps on rows: =SUM(tMonthFiles[Rows])-COUNTA(tSales25[Row_ID]). What is the difference?",
          int(MF.Rows.sum()) - len(S25), "0 rows: nothing lost or doubled.", formula="=SUM(tMonthFiles[Rows])-COUNTA(tSales25[Row_ID])",
          data="tMonthFiles")
    m.num("Same steps with MAX: the most rows in any one month.", int(MF.Rows.max()), "=MAX(tMonthFiles[Rows]).",
          formula="=MAX(tMonthFiles[Rows])", data="tMonthFiles")
    m.num("Same steps with MIN: the lowest monthly sales.", int(MF.Sales.min()), "=MIN(tMonthFiles[Sales]).", fmt="naira",
          formula="=MIN(tMonthFiles[Sales])", data="tMonthFiles")
    m.num("Same steps with AVERAGE: average rows per file.", float(MF.Rows.mean()), "=AVERAGE(tMonthFiles[Rows]).", fmt="dec1",
          formula="=AVERAGE(tMonthFiles[Rows])", data="tMonthFiles")
    m.num('How many months have more than 400 rows? Type =COUNTIF(tMonthFiles[Rows],">400").', int((MF.Rows > 400).sum()),
          "COUNTIF with a > condition.", formula='=COUNTIF(tMonthFiles[Rows],">400")', data="tMonthFiles")
    m.pick("Which column added by Combine tells you the file each row came from?", ["Source.Name", "Index", "Row_ID", "File"],
           "Source.Name", "Source.Name.")
    m.tf("A 13th file saved into the folder is included at the next refresh.", True, "From Folder re-reads the folder.")
    m.mc("Combine builds its steps on…", ["Every file separately", "One sample file, then applies them to all files",
                                          "The largest file only", "A PivotTable"], "B", "The sample file's steps are reused.")

    # ------------------------------------------------------------------ 2.3.6
    path = PATH23 + "SuperMart_Sales_2025_DIRTY.csv"
    m.sec("2.3.6", "File Paths and Source Settings")
    m.say("A query stores the full path to its file. Move or rename the file and Refresh fails with DataSource.Error: Could not "
          "find file. Fix it once in Data Source Settings and every query that uses that file follows.")
    m.grid(["Part", "Text"], [["Drive", "C:\\"], ["Folders", "ETEH\\ETEH_Bootcamp_Pack\\01_Section_Examples\\Week_2\\Module_2.3_Files\\"],
                              ["File name", "SuperMart_Sales_2025_DIRTY.csv"], ["Whole path", path]], spans=[2, 10],
           label="A full path, piece by piece")
    practical(m, "Break a path on purpose, then fix it", [
        "In File Explorer rename Module_2.3_Files › SuperMart_Sales_2025_DIRTY.csv to SuperMart_Sales_2025_DIRTY_old.csv.",
        "Data › Refresh All: the query from 2.3.2 shows DataSource.Error: Could not find file.",
        "Data › Get Data › Data Source Settings › select the old path › Change Source… › Browse to the renamed file › OK › Close.",
        "Refresh All again: the query loads. Rename the file back afterwards and repeat the fix (or undo it)."])
    m.short("The file was moved and Refresh fails. The error starts with which word? (Type it with the full stop, e.g. Xxx.Error)",
            "DataSource.Error", "DataSource.Error: Could not find file.", alts=("datasource",))
    m.pick("Where do you change the path for every query that uses a file?", ["Data Source Settings", "Name Manager",
                                                                              "Conditional Formatting", "Page Setup"],
           "Data Source Settings", "Data › Get Data › Data Source Settings.")
    m.pick("In the whole path above, which part is the FILE NAME?", ["C:\\", "Module_2.3_Files", "SuperMart_Sales_2025_DIRTY.csv",
                                                                   "Week_2"], "SuperMart_Sales_2025_DIRTY.csv", "The last part.")
    m.tf("Keeping the pack in one fixed folder (for example C:\\ETEH) means the paths rarely change.", True, "Fewer broken paths.")
    m.yn("You emailed the workbook to a colleague. Will their Refresh find C:\\ETEH\\... on THEIR computer if they saved the files "
         "elsewhere?", "No", "They must point Data Source Settings at their own folder.")
    m.mc("Two queries use the same file. You fix its path in Data Source Settings. How many queries are fixed?",
         ["Only the first", "Both", "Neither", "Only after restarting Excel"], "B", "Every query using that source follows.")

    # ------------------------------------------------------------------ 2.3.7
    dec = int(MF.Rows.iloc[11])
    m.sec("2.3.7", "Refreshing Queries After Source Changes")
    m.say("Refresh All (Ctrl+Alt+F5) reruns every query and PivotTable in the workbook; Alt+F5 refreshes only the selected one. "
          "Query Properties can refresh when the file opens or every n minutes. Check the row count after every refresh.")
    practical(m, "Prove that the folder query picks up a new file", [
        "Copy SuperMart_Sales_2025_12.csv inside the monthly folder and name the copy SuperMart_Sales_2026_01.csv.",
        "Data › Refresh All. The combined query from 2.3.5 grows by the December row count.",
        "Delete the test file and Refresh All again: back to the original count.",
        "Write down the row count you expect BEFORE you refresh (worked example), then compare."])
    m.worked([("Rows expected with a copy of December added", "=SUM(tMonthFiles[Rows])+462", int(MF.Rows.sum()) + dec, "int",
               f"{int(MF.Rows.sum()):,} + {dec}")],
             label="Worked example: predict, refresh, compare")
    mar, sep = int(MF.Rows.iloc[2]), int(MF.Rows.iloc[8])
    m.num(f"Same steps with a copy of the March file ({mar} rows) added. How many rows should the query show?",
          int(MF.Rows.sum()) + mar, f"=SUM(tMonthFiles[Rows])+{mar}.", formula=f"=SUM(tMonthFiles[Rows])+{mar}", data="tMonthFiles")
    m.num(f"Same steps with a copy of September ({sep} rows) added.", int(MF.Rows.sum()) + sep, f"=SUM(tMonthFiles[Rows])+{sep}.",
          formula=f"=SUM(tMonthFiles[Rows])+{sep}", data="tMonthFiles")
    m.num("Same steps on Sales: total sales with a copy of December added (December sales = the last Sales value in tMonthFiles).",
          int(MF.Sales.sum() + MF.Sales.iloc[11]), f"=SUM(tMonthFiles[Sales])+{int(MF.Sales.iloc[11])}.", fmt="naira",
          formula=f"=SUM(tMonthFiles[Sales])+{int(MF.Sales.iloc[11])}", data="tMonthFiles")
    for s, a in [("Refresh every query and PivotTable", "Ctrl+Alt+F5"), ("Refresh only the selected query or pivot", "Alt+F5")]:
        m.pick(f"Which shortcut? {s}", ["Ctrl+Alt+F5", "Alt+F5", "Ctrl+S", "F9"], a, f"{a}.")
    m.pick("Where do you set 'Refresh data when opening the file'?", ["Query Properties", "Page Setup", "Name Manager",
                                                                      "Format Cells"], "Query Properties",
           "Queries & Connections › right-click › Properties.")
    m.tf("After a refresh you should check the row count again.", True, "Count after every refresh.")


# ====================================================================== 2.4
def m24(m, k):
    opened = pd.to_datetime(WEB.Opened, format="%d %b %Y")

    # ------------------------------------------------------------------ 2.4.1
    m.sec("2.4.1", "Beginner: Inspect the Store Directory Web Page")
    m.say("Data › From Web reads the tables inside a web page (online, or a saved .html file). Read the page in a browser "
          "first: which tables exist, what one row means, the units and the footnotes. Web tables arrive as TEXT, so numbers "
          "and dates need their types set.")
    m.tip("Analogy: read the menu before you order: what each dish is and its size.")
    t = m.table(WEB, "tWebStores", "SuperMart Stores Directory (web page, Table 1)",
                label="tWebStores: Table 1 of SuperMart_Stores_Directory.html exactly as From Web returns it (every value is text)")
    practical(m, "Read the page, import Table 1, and prove the values are text", [
        "Double-click Module_2.4_Files › SuperMart_Stores_Directory.html: it opens in your browser. Note the 2 tables and the "
        "footnote under Table 1.",
        "In Excel: Data › From Web › paste the file:/// path of the page (copy it from the browser's address bar) › OK.",
        "Navigator › Table 1 › Load. The result looks like tWebStores above.",
        "COUNT counts numbers only. On text columns it gives 0, which proves the types still need fixing (worked example)."])
    m.worked([("Stores in Table 1", "=COUNTA(tWebStores[Store])", len(WEB), "int", "12 stores"),
              ("Numbers in the Opened column", "=COUNT(tWebStores[Opened])", 0, "int", "0: '02 Mar 2015' is text, not a date")],
             label="Worked example: count, then test the type")
    m.num("Same steps on Manager: how many managers are listed? Type =COUNTA(tWebStores[Manager]).", len(WEB),
          "One per store.", formula="=COUNTA(tWebStores[Manager])", data="tWebStores")
    m.num("Same steps: how many numbers does COUNT find in the City column?", 0, "=COUNT(tWebStores[City]): text only.",
          formula="=COUNT(tWebStores[City])", data="tWebStores")
    m.num('How many stores are in the South-East zone? Type =COUNTIF(tWebStores[Zone],"South-East").',
          int((WEB.Zone == "South-East").sum()), "COUNTIF on Zone.", formula='=COUNTIF(tWebStores[Zone],"South-East")',
          data="tWebStores")
    m.num("After Change Type › Using Locale › Whole Number, English (United States) on the floor area, what is the TOTAL floor "
          "area of the 12 stores (sq m)?", int(ST.Floor_Area_sqm.sum()),
          "Check it against tStores: =SUM(tStores[Floor_Area_sqm]).", formula="=SUM(tStores[Floor_Area_sqm])", data="tWebStores")
    m.short("In Table 1, which city is store ST04 in?", WEB.City[3], "ST04 = Port Harcourt - GRA.", data="f24_html")
    m.num("How many tables does the web page hold?", 2, "Store directory and opening hours.", data="f24_html")
    m.pick("'02 Mar 2015' is text. Which locale turns it into a date correctly?", ["English (United Kingdom)", "English (United States)",
                                                                                  "French (France)", "Japanese"],
           "English (United Kingdom)", "Day, month name, year: UK style.")
    m.tf("A footnote on the web page can change what a column means.", True, "Read the page before importing.")

    # ------------------------------------------------------------------ 2.4.2
    m.sec("2.4.2", "Beginner: Import and Extract the PDF Bulletin")
    m.say("Get Data › From File › From PDF lists each table it detects (Table001 …) and each whole page (Page001 …). PDFs are "
          "made for printing, not for data, so after extracting a table compare a few numbers with the printed page.")
    tb = m.table(BUL, "tBulletin", "SuperMart Monthly Sales Bulletin 2025 (PDF, Table001)",
                 fmts={c: "dec1" for c in BUL.columns[1:]},
                 label="tBulletin: Table001 of SuperMart_Monthly_Sales_Bulletin_2025.pdf, ₦ millions, Total row removed")
    practical(m, "Extract the table and spot-check three cells", [
        "Data › Get Data › From File › From PDF › Module_2.4_Files › SuperMart_Monthly_Sales_Bulletin_2025.pdf.",
        "The Navigator lists Table001 and Page001. Click Page001: it is the whole page of text. Click Table001: the table.",
        "Tick Table001 › Transform Data › Home › Use First Row as Headers › filter out the Total row › Close & Load.",
        "Open the PDF and compare: Lagos - Ikeja, Dec = 19.3. Then total a month column (worked example)."])
    m.worked([("Lagos - Ikeja, December (₦m)", "(read Table001)", 19.3, "dec1", "Matches the printed page"),
              ("All stores, January (₦m)", "=SUM(tBulletin[Jan])", round(float(BUL.Jan.sum()), 1), "dec1", "A month column total")],
             label="Worked example: spot-check, then total")
    m.num("Same steps: total of all stores in February (₦m).", round(float(BUL.Feb.sum()), 1), "=SUM(tBulletin[Feb]).", fmt="dec1",
          formula="=SUM(tBulletin[Feb])", data="tBulletin")
    m.num("Same steps with MAX: the biggest store figure in December (₦m).", float(BUL.Dec.max()), "=MAX(tBulletin[Dec]).",
          fmt="dec1", formula="=MAX(tBulletin[Dec])", data="tBulletin")
    m.num("Same steps with AVERAGE: the average store FY_2025 figure (₦m).", float(BUL.FY_2025.mean()),
          "=AVERAGE(tBulletin[FY_2025]).", fmt="dec1", formula="=AVERAGE(tBulletin[FY_2025])", data="tBulletin")
    m.num("Spot-check: what does the bulletin show for Port Harcourt - GRA in October (₦m)?", float(BUL.Oct[3]),
          "Read the Oct column, Port Harcourt row.", fmt="dec1", data="tBulletin")
    m.num('How many stores had a December figure above ₦10m? Type =COUNTIF(tBulletin[Dec],">10").', int((BUL.Dec > 10).sum()),
          "COUNTIF with >.", formula='=COUNTIF(tBulletin[Dec],">10")', data="tBulletin")
    m.pick("Which Navigator item is the TABLE, not the whole page of text?", ["Table001", "Page001"], "Table001", "Table001.")
    m.tf("After extracting a PDF table you should compare a few numbers with the printed page.", True, "Spot-check.")

    # ------------------------------------------------------------------ 2.4.3
    m.sec("2.4.3", "Intermediate: Tidy and Normalise the Bulletin")
    m.say("The bulletin is a cross-tab: one column per month. Easy to read, hard to analyse. Unpivoting turns the month columns "
          "into two columns, Attribute (the old header) and Value, giving one row per original cell: Store | Month | Sales_m.")
    m.grid(["Stage", "Rows × columns"], [["As extracted, Total row removed", "12 × 14"], ["After removing FY_2025", "12 × 13"],
                                         ["After Unpivot Other Columns", "144 × 3"]], spans=[7, 5], label="Shape at each stage")
    practical(m, "Unpivot the bulletin", [
        "Open the bulletin query (Queries & Connections › double-click). Right-click FY_2025 › Remove.",
        "Click the Store header › Transform › Unpivot Columns ▾ › Unpivot Other Columns.",
        "Rename Attribute to Month and Value to Sales_m; set Sales_m to Decimal Number. Close & Load.",
        "Rows after unpivot = stores × month columns (worked example)."])
    m.worked([("Rows after Unpivot Other Columns", "=12*12", 144, "int", "12 stores × 12 months"),
              ("Columns after unpivot", "(Store, Month, Sales_m)", 3, "int", "")],
             label="Worked example: predict the shape")
    m.num("Same steps, but you forgot to remove FY_2025 first: how many rows would the unpivot give?", 12 * 13, "12 × 13 = 156: "
          "the FY total would be mixed in as a 13th 'month'.", formula="=12*13")
    m.num("Same steps for a bulletin with 14 stores and 12 months.", 14 * 12, "14 × 12 = 168.", formula="=14*12")
    m.num("Same steps for one quarter: 12 stores × 3 month columns.", 36, "12 × 3 = 36.", formula="=12*3")
    m.pick("Which command keeps working when next year's bulletin adds a new month column?", ["Unpivot Other Columns (on Store)",
                                                                                            "Unpivot Columns (on the months)"],
           "Unpivot Other Columns (on Store)", "It unpivots whatever is not Store.")
    m.pick("After unpivoting, what do you rename Attribute to?", ["Month", "Store", "Sales_m", "Total"], "Month", "Attribute holds the "
           "old headers: the months.")
    m.mc("Why unpivot the bulletin?", ["To make it shorter", "To get one row per store per month, which PivotTables and formulas "
         "can analyse", "To print it", "To remove errors"], "B", "Tidy data: one observation per row.")

    # ------------------------------------------------------------------ 2.4.4
    led = S25.groupby("Store_Name").Sales.sum().reindex(BUL.Store) / 1e6
    led_r = [round(float(v), 1) for v in led]
    rec = pd.DataFrame({"Store": BUL.Store, "PDF_FY_m": BUL.FY_2025, "Ledger_m": led_r})
    diffs = [round(float(a) - b, 1) + 0.0 for a, b in zip(BUL.FY_2025, led_r)]
    assert not any(diffs), diffs
    m.sec("2.4.4", "Intermediate: Reconcile the PDF to the Ledger")
    m.say("Reconciliation is checking that figures from one source agree with the system of record (here the ledger, tSales25) "
          "and explaining every difference. A PDF is a report, not a source of truth. Rounded report cells drift when you add "
          "them up, so take totals from the ledger, never from rounded cells.")
    tr = m.table(rec, "tRecon", "SuperMart FY2025: PDF bulletin vs ledger (₦ millions)", fmts={"PDF_FY_m": "dec1", "Ledger_m": "dec1"},
                 calc={"Diff": ("=ROUND([@PDF_FY_m]-[@Ledger_m],1)", "dec1", diffs)},
                 label="tRecon: each store's FY 2025 total in the PDF and in the ledger (Ledger_m = tSales25 Sales ÷ 1,000,000, "
                       "rounded to 0.1)")
    ik, bn = 0, 4
    rowi = tb.first_row + ik
    rowb = tb.first_row + bn
    j, d = tb.colletter("Jan"), tb.colletter("Dec")
    practical(m, "Reconcile store by store, then see the rounding drift", [
        "Read tRecon: the Diff column subtracts Ledger_m from PDF_FY_m for each store.",
        "Count the stores that differ with COUNTIF and \"<>0\" (not equal to zero).",
        f"Now add up the 12 printed monthly cells of Lagos - Ikeja in tBulletin (cells {j}{rowi}:{d}{rowi}) and compare with "
        "its printed FY figure (worked example).",
        "A gap of a few tenths is rounding, not an error: each printed cell was rounded to ₦0.1m."])
    m.worked([("Stores whose FY figure differs", '=COUNTIF(tRecon[Diff],"<>0")', 0, "int", "Every store agrees"),
              ("Lagos - Ikeja: 12 printed months added up", f"=SUM({j}{rowi}:{d}{rowi})",
               round(float(BUL.iloc[ik, 1:13].sum()), 1), "dec1", "Printed FY: 146.4")],
             label="Worked example: the reconciliation")
    m.num(f"Same steps for Benin City - Ring Road: add its 12 printed months (cells {j}{rowb}:{d}{rowb}).",
          round(float(BUL.iloc[bn, 1:13].sum()), 1), "61.9 against a printed FY of 62.1: rounding drift.", fmt="dec1",
          formula=f"=SUM({j}{rowb}:{d}{rowb})", data="tBulletin")
    m.num("Same steps on the ledger column: the total of tRecon[Ledger_m] (₦m).", round(sum(led_r), 1), "=SUM(tRecon[Ledger_m]).",
          fmt="dec1", formula="=SUM(tRecon[Ledger_m])", data="tRecon")
    m.num("The ledger total in naira (not rounded): =SUM(tSales25[Sales])/1000000. How many ₦ millions?",
          float(S25.Sales.sum() / 1e6), "The true total.", fmt="dec1", formula="=SUM(tSales25[Sales])/1000000", data="tSales25")
    m.num("What is Lagos - Ikeja's ledger total (₦m)? Read tRecon.", led_r[0], "146.4.", fmt="dec1", data="tRecon")
    m.mc("What is reconciliation?", ["Making a chart", "Checking that figures agree with the system of record and explaining "
         "every difference", "Deleting duplicates", "Saving as PDF"], "B", "Store by store against the ledger.")
    m.yn("The rounded monthly cells add up to slightly less than the ledger. Does that prove the PDF is wrong?", "No",
         "Adding rounded cells drifts.")
    m.tf("Totals should come from the ledger in naira, not from rounded report cells.", True, "Rounded cells drift.")
