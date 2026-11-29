"""Edition 4 · Week 2 · Modules 2.1 - 2.2: external files and the Power Query basics.

No new worksheet functions: students import files, read what Excel / Power Query shows, and check it with the Week 1
functions (SUM, AVERAGE, COUNT, COUNTA, MAX, MIN, COUNTIF) on the Data_ tables.
"""
from __future__ import annotations

import pandas as pd

from v4w2k import (A, DR, FILES, N, S25, ST, countif_eq, countif_wild, facts, naira, practical, xl_count, xl_counta)


# ====================================================================== 2.1
def m21(m, k):
    f = facts()
    on = f["online"]

    # ------------------------------------------------------------------ 2.1.1
    m.sec("2.1.1", "What Is External Data?")
    m.say("External data is any data stored OUTSIDE the workbook you are working in: a CSV export from the tills, a text file "
          "from the hospital system, a web page, a PDF report or another workbook. You bring it in by importing or "
          "connecting to it. Most of the data an analyst uses is produced by other systems, so the first job is to bring it "
          "in without damaging it.")
    m.tip("Analogy: foodstuff from the market comes from outside your kitchen, so you check and wash it before you cook.")
    t = m.table(FILES, "tFiles", "ETEH Week 2 Practice Files (catalogue)", fmts={"Rows": "int"},
                label="tFiles: the ten Week 2 practice files (the files themselves sit in the Module_2.x_Files folders)")
    practical(m, "See where external data lives", [
        "In File Explorer open the folder that holds this workbook: ETEH_Bootcamp_Pack › 01_Section_Examples › Week_2.",
        "Open Module_2.1_Files. View › Details, and tick View › File name extensions so you can see .csv, .txt, .json, .xlsx.",
        "Every file here is EXTERNAL: it is not inside this workbook. tFiles (above) lists all ten practice files of the week.",
        "Back in Excel, click any cell of tFiles. Table Design › Table Name shows tFiles. Now answer three questions about it "
        "with Week 1 functions (worked example below)."])
    m.worked([("How many practice files are listed?", "=COUNTA(tFiles[File])", len(FILES), "int", "One row per file or folder"),
              ("Data rows in all ten files together", "=SUM(tFiles[Rows])", int(FILES.Rows.sum()), "int",
               "The work waiting to be imported"),
              ("Rows in the biggest file", "=MAX(tFiles[Rows])", int(FILES.Rows.max()), "int",
               FILES.File[FILES.Rows.idxmax()])],
             label="Worked example: describe the external files with Week 1 functions")
    m.key("External data lives outside the workbook. Bring it in with Get Data, and check it before you use it.")
    m.num("Same steps, with MIN: type =MIN(tFiles[Rows]). How many rows does the smallest file hold?", int(FILES.Rows.min()),
          f"MIN of the Rows column: {FILES.File[FILES.Rows.idxmin()]}.", formula="=MIN(tFiles[Rows])", data="tFiles")
    m.num('Same steps, with COUNTIF: how many files have the Encoding "n/a"? Type =COUNTIF(tFiles[Encoding],"n/a").',
          countif_eq(FILES.Encoding, "n/a"), "The workbook and the PDF are not plain text, so encoding does not apply.",
          formula='=COUNTIF(tFiles[Encoding],"n/a")', data="tFiles")
    m.num("Same steps, with AVERAGE: what is the average number of rows per file? (Round to a whole number in your head.)",
          float(FILES.Rows.mean()), "=AVERAGE(tFiles[Rows]). Any answer within 1 is accepted.", fmt="dec1",
          formula="=AVERAGE(tFiles[Rows])", data="tFiles", tol=1)
    m.mc("What is external data?", ["Data typed straight into this workbook", "Data stored outside the workbook that you import or "
                                     "connect to", "Only data from the internet", "A chart pasted from PowerPoint"], "B",
         "External = it lives outside the workbook (files, databases, web pages, services).")
    for s, a in [("A CSV file exported from the SuperMart tills", "Yes"), ("A web page listing the store addresses", "Yes"),
                 ("A total you typed into cell B5 of this sheet", "No"), ("A PDF sales bulletin from head office", "Yes")]:
        m.yn(f"Is this external data? {s}", a, "External data comes from outside the workbook." if a == "Yes"
             else "It was typed inside this workbook, so it is not external.")
    m.tf("The analyst's first job with external data is to bring it in without damaging it.", True,
         "Import carefully, then check it (row count, control total).")

    # ------------------------------------------------------------------ 2.1.2
    m.sec("2.1.2", "Common Data File Formats")
    m.say("A file format is the agreed way data is laid out inside a file. The extension at the end of the name tells you the "
          "format (.xlsx, .csv, .txt, .json, .html, .pdf). The format decides what survives the trip: a CSV keeps only the "
          "values; a workbook keeps types, formulas and several sheets.")
    m.grid(["Format", "What it holds", "Our example (in a Module_2.x_Files folder)"],
           [[".xlsx / .xls", "Sheets, tables, data types, formulas", "SuperMart_Online_Export_RAW.xlsx (5 sheets)"],
            [".csv", "Plain text: one record per line, commas between fields", "SuperMart_Sales_2025_DIRTY.csv"],
            [".txt", "Plain text with another delimiter, e.g. | or Tab", "Mercyland_Episodes_2023_Pipe_Delimited.txt"],
            [".json", "Nested name : value records from web services (APIs)", "SuperMart_Online_Sellers.json"],
            [".html", "A web page; tables sit inside <table> tags", "SuperMart_Stores_Directory.html"],
            [".pdf", "A printed layout; tables must be extracted", "SuperMart_Monthly_Sales_Bulletin_2025.pdf"]],
           spans=[2, 5, 5], label="The formats you will meet this week")
    practical(m, "Look inside a JSON file before importing it", [
        "In Module_2.1_Files right-click SuperMart_Online_Sellers.json › Open with › Notepad.",
        f"The text starts with {{ \"source\": … and holds a list called sellers: [ {{ … }}, {{ … }} ]. Each {{ … }} is one "
        f"seller with name : value pairs, for example \"seller_id\": \"{f['json_first']['seller_id']}\".",
        "Close Notepad without saving. Now count the CSV and text files in tFiles with COUNTIF and the * wildcard "
        "(* means 'any characters'), worked example below."])
    m.worked([("Files whose Format starts with CSV", '=COUNTIF(tFiles[Format],"CSV*")', countif_wild(FILES.Format, "CSV*"), "int",
               "Comma and semicolon CSVs"),
              ("Files whose Format starts with TXT", '=COUNTIF(tFiles[Format],"TXT*")', countif_wild(FILES.Format, "TXT*"), "int",
               "The pipe-delimited Mercyland file"),
              ("First seller in the JSON file", "(read in Notepad)", f["json_first"]["store_name"], "gen", "store_name of record 1")],
             label="Worked example: count formats in tFiles")
    m.warn("A CSV has no data types. Excel guesses them when it opens the file, and that guess is where most import errors start.")
    m.num('Same steps: how many files in tFiles are PDFs? Type =COUNTIF(tFiles[Format],"PDF*").', countif_wild(FILES.Format, "PDF*"),
          "One PDF: the monthly sales bulletin.", formula='=COUNTIF(tFiles[Format],"PDF*")', data="tFiles")
    m.num('Same steps: how many files have an Encoding that starts with UTF-8? Use "UTF-8*".', countif_wild(FILES.Encoding, "UTF-8*"),
          "UTF-8, UTF-8 with BOM and UTF-8 (no BOM) all match UTF-8*.", formula='=COUNTIF(tFiles[Encoding],"UTF-8*")', data="tFiles")
    m.short("Open SuperMart_Online_Sellers.json in Notepad. What is the owner_name of the first seller?",
            f["json_first"]["owner_name"], "Read the first { … } record.", data="f21_json")
    m.num("How many sellers does the JSON file hold? (Read the Rows column of tFiles.)", f["json_n"],
          "200 seller records.", data="tFiles")
    exts = [".xlsx", ".csv", ".txt", ".json", ".html", ".pdf"]
    for s, a in [("Keeps several sheets, formulas and data types", ".xlsx"), ("Plain text, values separated by commas", ".csv"),
                 ("Nested name : value records from a web service", ".json"), ("A printed report; the table must be extracted", ".pdf"),
                 ("A web page with tables inside <table> tags", ".html"), ("Plain text separated by the | character", ".txt")]:
        m.pick(f"Which format? {s}", exts, a, f"{a}.")
    m.tf("Saving your cleaned work as .csv keeps your formulas and formatting.", False, "CSV keeps values only. Save work as .xlsx.")

    # ------------------------------------------------------------------ 2.1.3
    m.sec("2.1.3", "Importing from .xlsx and .xls Workbooks")
    m.say("To use data from another workbook, import it through Get Data instead of copying and pasting. Excel records where "
          "the data came from, so next month you click Refresh instead of copying again. The Navigator window lists every "
          "sheet and table in the file; you tick the ones you need.")
    practical(m, "Import the Transactions sheet of the online export", [
        "Data › Get Data › From File › From Excel Workbook.",
        "Go to Module_2.1_Files › SuperMart_Online_Export_RAW.xlsx › Import. The Navigator opens.",
        "Click Transactions once (do not tick it yet): the preview on the right shows its first rows and its columns.",
        "Tick Transactions › Load. Excel adds a new sheet with a table called Transactions.",
        "Data › Queries & Connections: the pane shows 'Transactions' with the number of rows loaded. Count the columns of "
        "the table along the header row."])
    m.worked([("Rows loaded from Transactions", "(Queries & Connections pane)", on["Transactions"][0], "int", "11,000 rows loaded"),
              ("Columns in Transactions", "(count the header row)", on["Transactions"][1], "int", "transaction_id … order_date")],
             label="Worked example: what the import tells you")
    m.warn("Prefer named tables to whole sheets: a table has fixed edges; a sheet may also hold notes and totals.")
    for sh in ["Customers", "Products", "Deliveries", "Sellers"]:
        m.num(f"Same steps with the {sh} sheet: tick {sh} › Load. How many rows does Queries & Connections show?", on[sh][0],
              f"{sh}: {on[sh][0]:,} rows.", data="f21_online")
    m.num("How many columns does the Deliveries sheet have?", on["Deliveries"][1], f"{on['Deliveries'][1]} columns.", data="f21_online")
    m.pick("Which sheet of SuperMart_Online_Export_RAW.xlsx has the MOST rows?", list(on), max(on, key=lambda s: on[s][0]),
           "Transactions: 11,000 rows.", data="f21_online")
    m.num("How many sheets does the Navigator list for SuperMart_Online_Export_RAW.xlsx?", len(on), "Five sheets.", data="f21_online")
    m.mc("Why import with Get Data instead of copy and paste?", ["It is the only way to open xlsx files", "Excel remembers the source, "
         "so Refresh brings next month's data in", "It makes the file smaller", "It formats the data"], "B",
         "The connection is recorded and can be refreshed.")
    m.pick("In the Navigator, which button opens the Power Query Editor so you can clean before loading?",
           ["Load", "Transform Data", "Cancel", "Refresh"], "Transform Data", "Transform Data opens the editor.")

    # ------------------------------------------------------------------ 2.1.4
    m.sec("2.1.4", "Importing from CSV Files")
    m.say("A CSV (comma-separated values) file is plain text: each line is one record and commas separate the fields. Import it "
          "with Data › From Text/CSV, not a double-click. The import window lets you check the encoding (File Origin), the "
          "delimiter and the data types BEFORE anything reaches the sheet.")
    n_txt = xl_counta(DR.Sales) - xl_count(DR.Sales)
    practical(m, "Import the raw FY2025 sales export", [
        "Data › From Text/CSV › Module_2.1_Files › SuperMart_Sales_2025_DIRTY.csv › Import.",
        "File Origin: 65001: Unicode (UTF-8), so the ₦ sign displays correctly.",
        "Delimiter: Comma. Data Type Detection: Based on first 200 rows. Click Load.",
        "Queries & Connections shows 3,387 rows loaded. The same file is already loaded for you as tDirty25 on sheet "
        "Data_Dirty25, so we check it there with COUNTA (filled cells) and COUNT (cells holding numbers)."])
    m.worked([("Rows loaded (header excluded)", "(Queries & Connections pane)", len(DR), "int", "Every line of the file"),
              ("Lines that have an Order_ID", "=COUNTA(tDirty25[Order_ID])", xl_counta(DR.Order_ID), "int",
               "15 lines are completely blank"),
              ("Sales cells Excel read as numbers", "=COUNT(tDirty25[Sales])", xl_count(DR.Sales), "int",
               f"The other {n_txt} were typed like '₦239,240' and stayed text")],
             label="Worked example: check the import with COUNTA and COUNT")
    m.warn("Never save over the original CSV after opening it in Excel: leading zeros and date text are changed for good.")
    m.num("Same steps: how many Profit cells are numbers? Type =COUNT(tDirty25[Profit]).", xl_count(DR.Profit),
          "Every non-blank line has a numeric Profit.", formula="=COUNT(tDirty25[Profit])", data="tDirty25")
    m.num("Same steps: how many Quantity cells are numbers? Type =COUNT(tDirty25[Quantity]).", xl_count(DR.Quantity),
          f"{len(DR) - xl_count(DR.Quantity)} Quantity cells are empty.", formula="=COUNT(tDirty25[Quantity])", data="tDirty25")
    m.num("Same steps: how many Discount cells are numbers? (Values like 20% typed as text are not counted.)",
          xl_count(DR.Discount), "=COUNT(tDirty25[Discount]).", formula="=COUNT(tDirty25[Discount])", data="tDirty25")
    m.num("How many Sales cells stayed TEXT? Type =COUNTA(tDirty25[Sales])-COUNT(tDirty25[Sales]).", n_txt,
          "Filled cells minus number cells = text cells.", formula="=COUNTA(tDirty25[Sales])-COUNT(tDirty25[Sales])",
          data="tDirty25")
    m.pick("Which File Origin keeps the ₦ sign readable in this file?", ["65001: Unicode (UTF-8)", "1252: Western European (Windows)",
                                                                       "437: OEM United States", "Mac"], "65001: Unicode (UTF-8)",
           "The file is saved as UTF-8.")
    m.yn("Is double-clicking a CSV the safest way to open it for analysis?", "No",
         "Use Data › From Text/CSV so you control delimiter, encoding and types.")
    m.tf("A CSV file can hold three sheets.", False, "A CSV is one plain-text table.")

    # ------------------------------------------------------------------ 2.1.5
    m.sec("2.1.5", "Importing from TXT Files")
    m.say("A .txt file is read the same way as a CSV, but its separator is often a different character: a pipe |, a Tab or a "
          "semicolon. In the import window choose Delimiter › --Custom-- and type the character.")
    m.code("\n".join(["|".join(f["pipe_header"][:8]) + "|…", "|".join(f["pipe_line1"].split("|")[:8]) + "|…"]),
           label="First lines of Mercyland_Episodes_2023_Pipe_Delimited.txt (first 8 of 22 fields)")
    practical(m, "Import the Mercyland pipe-delimited admissions file", [
        "Data › From Text/CSV › Module_2.1_Files › Mercyland_Episodes_2023_Pipe_Delimited.txt › Import.",
        "Delimiter › --Custom-- › type | (Shift + the key above Enter).",
        "Check the preview: 22 columns, one admission per row. Load.",
        "Fourteen of the 22 columns are already loaded for you as tAdm23 on sheet Data_Adm23. Answer first questions from it."])
    m.worked([("Admissions imported", "=COUNTA(tAdm23[Episode_ID])", len(A), "int", "Matches the 12,626 records in the file"),
              ("Emergency admissions", '=COUNTIF(tAdm23[Admission_Route],"Emergency")', int((A.Admission_Route == "Emergency").sum()),
               "int", "A first question answered from the file"),
              ("Total billed in 2023", "=SUM(tAdm23[Bill_Amount_NGN])", float(A.Bill_Amount_NGN.sum()), N, "Bills are numbers, so SUM works")],
             label="Worked example: first answers from the imported file")
    m.warn("Fixed-width text has no delimiter at all (columns sit at fixed positions): choose Fixed Width instead.")
    for route in ["Elective", "Urgent"]:
        m.num(f'Same steps: how many {route} admissions? Type =COUNTIF(tAdm23[Admission_Route],"{route}").',
              int((A.Admission_Route == route).sum()), f"COUNTIF on Admission_Route = {route}.",
              formula=f'=COUNTIF(tAdm23[Admission_Route],"{route}")', data="tAdm23")
    m.num("Same steps on another column: how many admissions were in Cardiology (column Department)?",
          int((A.Department == "Cardiology").sum()), '=COUNTIF(tAdm23[Department],"Cardiology").',
          formula='=COUNTIF(tAdm23[Department],"Cardiology")', data="tAdm23")
    m.num("Same steps with SUM: how many hospital days in total (column LOS_Days)?", int(A.LOS_Days.sum()),
          "=SUM(tAdm23[LOS_Days]).", formula="=SUM(tAdm23[LOS_Days])", data="tAdm23")
    m.num("How many columns does the preview show for the pipe file?", len(f["pipe_header"]), "22 fields per line.", data="f21_pipe")
    m.short("Open the pipe file in Notepad. What is the Episode_ID of the first admission?", f["pipe_line1"].split("|")[0],
            "The first field of line 2.", data="f21_pipe")
    m.pick("Which delimiter separates the fields in the Mercyland file?", ["Comma", "Semicolon", "Pipe", "Tab"], "Pipe", "The | character.",
           data="f21_pipe")

    # ------------------------------------------------------------------ 2.1.6
    line = ('6683,SM-2025-107503,2025-01-01,2025-01-06,Standard Class,SMC-0294,Chijioke Obasi,Consumer,ST06,Uyo - Ewet,Uyo,'
            'Akwa Ibom,South-South,FUR-FU-10003878,Furniture,Furnishings,"Linden 10"" Round Wall Clock, Black",48896,4,0.2,8557')
    m.sec("2.1.6", "Understanding Delimiters and Text Qualifiers")
    m.say("A delimiter is the character that separates fields in a text file. A text qualifier (usually the double quote) wraps "
          "a field that itself contains the delimiter, so a comma inside a product name is not read as a new column. Inside a "
          "quoted field, two double quotes \"\" stand for one quote character.")
    m.code(line, label="A real line from SuperMart_Sales_2025_01.csv (Row_ID 6683)")
    m.grid(["In the file", "Read by Excel as"], [['"Linden 10"" Round Wall Clock, Black"', 'Linden 10" Round Wall Clock, Black'],
                                                 ["Comma inside the quotes", "Part of the text, not a new column"],
                                                 ['Two double quotes ""', "One quote character inside the text"]], spans=[6, 6])
    practical(m, "Count fields the way Excel does", [
        "Count the commas in the line above: there are " + str(line.count(",")) + ". If every comma split a field, the line would "
        "have " + str(line.count(",") + 1) + " fields.",
        "One comma sits INSIDE the quotes, so it does not count: " + str(line.count(",")) + " − 1 = " + str(line.count(",") - 1)
        + " real delimiters, so " + str(line.count(",")) + " fields: the same 21 columns as the file header.",
        "Fields = delimiters + 1. Type the arithmetic as a formula to check it (worked example)."])
    m.worked([("Fields if every comma split", f"={line.count(',')}+1", line.count(",") + 1, "int", "Wrong: one too many"),
              ("Real fields (qualifier respected)", f"={line.count(',')}-1+1", line.count(","), "int", "21 columns, as in the header")],
             label="Worked example: delimiters + 1 = fields")
    m.num("Same steps on the pipe file: its header line has 21 | characters. How many fields does each line have?",
          len(f["pipe_header"]), "21 + 1 = 22.", data="f21_pipe")
    m.num("Same steps on the European targets file: each line has 8 semicolons. How many fields?", len(f["eu_header"]),
          "8 + 1 = 9 fields.", formula="=8+1", data="f21_eu")
    m.num("A line has 5 commas and ONE quoted field that contains 2 commas. How many fields does Excel read?", 4,
          "5 − 2 = 3 real delimiters, + 1 = 4 fields.", formula="=5-2+1")
    for fname, a in [("SuperMart_Store_Targets_EU_Semicolon.csv", "Semicolon"), ("SuperMart_Sales_2025_DIRTY.csv", "Comma"),
                     ("Mercyland_Episodes_2023_Pipe_Delimited.txt", "Pipe")]:
        m.pick(f"Open {fname} in Notepad. Which delimiter does it use?", ["Comma", "Semicolon", "Pipe", "Tab"], a, f"{a}.")
    m.mc('Why is "Abuja, FCT" written inside double quotes in a CSV?', ["To make it bold", "So the comma inside is not read as a "
         "delimiter", "To mark it as a number", "It is a mistake"], "B", "The quote is the text qualifier.")
    m.mc("Inside a quoted field, how is ONE double-quote character written?", ["\\\"", "Two double quotes together", "'", "#"], "B",
         'Two quotes "" mean one quote character.')
    m.pick("Which delimiter do you usually get when you copy a table from a web page?", ["Comma", "Semicolon", "Pipe", "Tab"], "Tab",
           "Copied web tables are Tab-separated.")

    # ------------------------------------------------------------------ 2.1.7
    m.sec("2.1.7", "Importing Data into Excel Safely")
    m.say("A safe import changes nothing in the source, keeps every record and gives each column the right type. Keep the raw "
          "file read-only, import with Get Data, set ID and phone columns to Text yourself, and then compare the row count "
          "and a control total with the source.")
    m.tip("Analogy: at a warehouse you count the cartons against the waybill before you sign.")
    m.grid(["Value in the file", "After a careless double-click open", "Why"],
           [["07053939110 (phone)", "7053939110", "Leading zero dropped: read as a number"],
            ["1234567890123456789 (19-digit ID)", "1.23457E+18", "Excel keeps only 15 digits of a number"],
            ["04/05/2025", "5 April or 4 May", "Read with your PC's date order"],
            ["0012 (code)", "12", "Leading zeros dropped"]], spans=[4, 4, 4], label="What goes wrong without a safe import")
    practical(m, "The safe-import checklist on the admissions file", [
        "Right-click Mercyland_Episodes_2023_Pipe_Delimited.txt › Properties › tick Read-only. The raw file can no longer be "
        "overwritten.",
        "Import it with Data › From Text/CSV (as in 2.1.5) and click Transform Data, not Load.",
        "Click the Episode_ID header › Data Type › Text (an ID is a label, not a number). Close & Load.",
        "Row check: the file has 12,626 records. Control total check: add up a number column and write the total down so "
        "next month's import can be compared (worked example)."])
    m.worked([("Row check: records loaded minus records in the file", "=COUNTA(tAdm23[Episode_ID])-12626",
               len(A) - 12626, "int", "0 = nothing lost"),
              ("Control total: patients' ages added up", "=SUM(tAdm23[Age])", int(A.Age.sum()), "int",
               "Write it down; compare after every import")],
             label="Worked example: row check and control total")
    m.num("Same steps on the clean sales table: rows loaded minus the 3,312 lines in the source. Type "
          "=COUNTA(tSales25[Order_ID])-3312.", len(S25) - 3312, "0: every line arrived.",
          formula="=COUNTA(tSales25[Order_ID])-3312", data="tSales25")
    m.num("Same steps: the control total of tSales25 = the sum of its Sales column.", int(S25.Sales.sum()), "=SUM(tSales25[Sales]).",
          fmt="naira", formula="=SUM(tSales25[Sales])", data="tSales25")
    m.num("Same steps: the control total of the store targets in tStores (column Target_2025).", int(ST.Target_2025.sum()),
          "=SUM(tStores[Target_2025]).", fmt="naira", formula="=SUM(tStores[Target_2025])", data="tStores")
    m.pick("What data type should a phone-number column get when you import it?", ["Whole Number", "Decimal Number", "Text", "Date"],
           "Text", "Phone numbers are labels: keep the leading 0.")
    m.mc("07053939110 was opened carelessly and became 7053939110. How many digits are left?", ["9", "10", "11", "12"], "B",
         "The leading 0 was dropped: 10 digits remain.")
    m.tf("Excel can store a 19-digit account number as a number without losing digits.", False,
         "Numbers keep only 15 significant digits. Import long IDs as Text.")
    m.yn("You compared the row count and a control total with the source. Is that part of a safe import?", "Yes",
         "Always count and total after loading.")

    # ------------------------------------------------------------------ 2.1.8
    eu = f["eu_rows"]
    m.sec("2.1.8", "Locale and Encoding Traps (UTF-8, Windows-1252)")
    m.say("Locale is the set of regional rules for numbers and dates: the decimal mark, the thousands separator and the "
          "day/month order. Encoding is the code table that turns the bytes in a file into characters. The same text means "
          "different things under different rules, so tell Excel the file's locale and encoding.")
    m.code("\n".join([";".join(f["eu_header"])] + [";".join(r) for r in eu[:3]]),
           label="SuperMart_Store_Targets_EU_Semicolon.csv as it looks in Notepad (Windows-1252, European format)")
    m.grid(["In the file", "Wrong reading", "Right reading"],
           [["2400,0", "24000 or text", "2,400.0 sq m (comma = decimal mark)"],
            ["142 000 000,00", "Text", "₦142,000,000.00 (space = thousands)"],
            ["₦ saved as UTF-8, opened as 1252", "â‚¦", "₦"]], spans=[4, 3, 5])
    practical(m, "Import the European targets file with the right encoding and locale", [
        "Data › From Text/CSV › Module_2.1_Files › SuperMart_Store_Targets_EU_Semicolon.csv.",
        "File Origin: 1252: Western European (Windows). Delimiter: Semicolon. Click Transform Data.",
        "Right-click Annual_Target_2025 › Change Type › Using Locale… › Data Type: Decimal Number, Locale: French (France) › OK. "
        "Do the same for Floor_Area_sqm.",
        "Close & Load. The targets are now real numbers: compare them with tStores[Target_2025]."])
    m.worked([("Lagos - Ikeja target after the locale fix", "(read row ST01 of the loaded query)", 142000000, N, "From 142 000 000,00"),
              ("Biggest target in tStores (to compare)", "=MAX(tStores[Target_2025])", int(ST.Target_2025.max()), N,
               "Same value: the reading is right")],
             label="Worked example: check the converted value")
    m.num("Same steps: after the locale fix, what is store ST04's Annual_Target_2025?", int(ST.Target_2025[3]),
          "97 000 000,00 → 97,000,000.", fmt="naira", data="f21_eu")
    m.num("Same steps on Floor_Area_sqm: what is ST02's floor area after the fix?", float(eu[1][6].replace(",", ".")),
          "1850,0 → 1,850.0 sq m.", fmt="dec1", data="f21_eu")
    m.num("Same steps with MIN: the smallest target in tStores (to compare with the file).", int(ST.Target_2025.min()),
          "=MIN(tStores[Target_2025]).", fmt="naira", formula="=MIN(tStores[Target_2025])", data="tStores")
    m.mc("After importing, the file shows â‚¦ where it should show ₦. What went wrong?", ["The numbers are too big",
         "The file was read with the wrong encoding", "The delimiter is wrong", "Nothing"], "B",
         "A UTF-8 file read as Windows-1252 shows â‚¦. Pick the right File Origin.")
    m.mc("In the European file the floor area is 2400,0. What does it mean?", ["24,000", "2,400.0", "240", "Text that cannot be used"],
         "B", "The comma is the decimal mark in French locale.")
    m.pick("Which Power Query command reads numbers written with a comma as the decimal mark?",
           ["Change Type › Using Locale", "Replace Values", "Split Column", "Remove Duplicates"], "Change Type › Using Locale",
           "Using Locale applies the file's regional rules.")
    m.tf("Locale controls the decimal mark, the thousands separator and the day/month order.", True, "Those are regional rules.")


# ====================================================================== 2.2
def m22(m, k):
    gap = len(DR) - len(S25)

    # ------------------------------------------------------------------ 2.2.1
    m.sec("2.2.1", "What Is Power Query?")
    m.say("Power Query (Data › Get & Transform Data) is Excel's data-preparation engine. It connects to a source, records every "
          "cleaning action as a step, and replays all the steps when you click Refresh. The source file is never changed; the "
          "cleaned result is loaded wherever you choose.")
    m.tip("Analogy: a recipe card. Write the method once; next time just follow the card with fresh ingredients.")
    practical(m, "Find Power Query in Excel", [
        "Click the Data tab. On the left, the Get & Transform Data group holds Get Data, From Text/CSV, From Web and "
        "From Table/Range: these are all Power Query.",
        "Data › Queries & Connections opens a pane on the right that lists every query in the workbook.",
        "Compare the two sales sheets of this workbook: Data_Dirty25 is what arrives; Data_Sales25 is what Power Query "
        "should produce. Measure both (worked example)."])
    m.worked([("Lines in the clean table tSales25", "=COUNTA(tSales25[Row_ID])", len(S25), "int", "After cleaning"),
              ("Lines with a Row_ID in the raw tDirty25", "=COUNTA(tDirty25[Row_ID])", xl_counta(DR.Row_ID), "int",
               "Before cleaning (blank lines not counted)")],
             label="Worked example: the job Power Query must do")
    m.num("Same steps on the Profit column: what is the total profit of the clean table?", int(S25.Profit.sum()),
          "=SUM(tSales25[Profit]).", fmt="naira", formula="=SUM(tSales25[Profit])", data="tSales25")
    m.num("How many raw lines does cleaning remove? Type =COUNTA(tDirty25[Row_ID])-COUNTA(tSales25[Row_ID]).",
          xl_counta(DR.Row_ID) - len(S25), "The duplicate lines removed by cleaning.",
          formula="=COUNTA(tDirty25[Row_ID])-COUNTA(tSales25[Row_ID])", data="tDirty25")
    m.mc("What is Power Query?", ["A chart type", "Excel's tool for importing, cleaning and shaping data with repeatable steps",
                                   "A macro language", "A kind of PivotTable"], "B", "It records each step so it can be replayed.")
    m.yn("Does Power Query change the original source file?", "No", "It reads the source; the file stays as it was.")
    m.pick("Which Data-tab group holds the Power Query commands?", ["Get & Transform Data", "Sort & Filter", "Data Tools", "Forecast"],
           "Get & Transform Data", "Get & Transform Data is Power Query.")
    m.tf("When the source changes, Refresh replays all the recorded steps on the new data.", True, "That is the main reason to use it.")

    # ------------------------------------------------------------------ 2.2.2
    m.sec("2.2.2", "Why Use Power Query: The Case for Automation")
    m.say("Cleaning by hand is fine once. When the same file arrives every month, every manual step must be repeated, and every "
          "repeat is a chance to make a mistake. Power Query does the steps once, records them and replays them in seconds.")
    m.grid(["Every month, by hand", "Every month, with Power Query"],
           [["Delete 15 blank rows and 60 duplicate lines", "Refresh"], ["Re-type 234 text Sales values as numbers", "Refresh"],
            ["Fix 335 dates typed in other formats", "Refresh"], ["About 3 hours, different each time", "Seconds, identical each time"]],
           spans=[6, 6], label="The raw sales export, month after month")
    practical(m, "Work out the time automation saves (plain arithmetic in a cell)", [
        "Cleaning by hand takes 3 hours a month. With Power Query, Refresh takes 5 minutes.",
        "Hours saved per month = 3 − 5/60 (minutes ÷ 60 = hours). Excel works division first (BODMAS, Week 1).",
        "Hours saved per year = that × 12 months. Type it as one formula with brackets (worked example)."])
    m.worked([("Hours saved per year", "=(3-5/60)*12", (3 - 5 / 60) * 12, "dec1", "35 hours: almost a working week"),
              ("Text Discount values to fix each month", "=COUNTA(tDirty25[Discount])-COUNT(tDirty25[Discount])",
               xl_counta(DR.Discount) - xl_count(DR.Discount), "int", "Values like '20%' stored as text")],
             label="Worked example: the cost of doing it by hand")
    m.num("Same steps: hand cleaning takes 2 hours a month, Refresh takes 2 minutes. Hours saved per year?", (2 - 2 / 60) * 12,
          "=(2-2/60)*12.", fmt="dec1", formula="=(2-2/60)*12", tol=0.06)
    m.num("Same steps for a weekly file: 1.5 hours by hand, 3 minutes with Refresh, 52 weeks. Hours saved per year?",
          (1.5 - 3 / 60) * 52, "=(1.5-3/60)*52.", fmt="dec1", formula="=(1.5-3/60)*52", tol=0.06)
    m.num("Same steps on another column: how many Order_Date cells arrived as text, not real dates?",
          xl_counta(DR.Order_Date) - xl_count(DR.Order_Date), "=COUNTA(tDirty25[Order_Date])-COUNT(tDirty25[Order_Date]).",
          formula="=COUNTA(tDirty25[Order_Date])-COUNT(tDirty25[Order_Date])", data="tDirty25")
    m.mc("When is Power Query clearly worth it?", ["A one-off list of 10 names", "A file that arrives every month and needs the same "
         "cleaning", "Typing a heading", "Changing a font"], "B", "Repeated work is where automation pays.")
    m.tf("Every repeat of a manual cleaning job is a new chance to make a mistake.", True, "That is the case for automation.")
    m.yn("Next month's file arrives in the same folder with the same layout. Must you rebuild your Power Query steps?", "No",
         "Click Refresh.")

    # ------------------------------------------------------------------ 2.2.3
    m.sec("2.2.3", "Power Query vs Traditional Excel Cleaning")
    m.say("Traditional cleaning changes the cells themselves (Find & Replace, formulas, deleting rows). Power Query leaves the "
          "source alone, records each change as a named step and can be refreshed. Use cells for quick one-off fixes; use "
          "Power Query for anything you will do again or must be able to prove.")
    m.grid(["", "Cleaning in the cells", "Power Query"],
           [["The source", "Changed (overwritten)", "Never changed"], ["The steps", "Not recorded", "Listed in Applied Steps"],
            ["Next month", "Do it all again", "Refresh"], ["Row limit", "1,048,576 per sheet", "No limit before loading"],
            ["Best for", "Quick one-off fixes", "Repeated, auditable work"]], spans=[3, 4, 5])
    practical(m, "One fix, two ways", [
        "IN THE CELLS: on a copy of Data_Dirty25, Home › Find & Select › Replace: find 'Office Supply' › replace with "
        "'Office Supplies' › Replace All. Excel says how many it replaced; the old values are gone.",
        "IN POWER QUERY: click tDirty25 › Data › From Table/Range › right-click Category › Replace Values: the same fix "
        "appears as a step called Replaced Value. Delete the step and the original values come back.",
        "Count the cells the fix touches with COUNTIF (worked example). Close the editor without loading."])
    m.worked([("Cells that say exactly 'Office Supply'", '=COUNTIF(tDirty25[Category],"Office Supply")',
               countif_eq(DR.Category, "Office Supply"), "int", "Both methods change these cells")],
             label="Worked example: how many cells the fix touches")
    for bad in ["Office-Supplies", "Technolgy", "Furnitre"]:
        m.num(f'Same steps: how many Category cells say exactly "{bad}"?', countif_eq(DR.Category, bad),
              f'=COUNTIF(tDirty25[Category],"{bad}").', formula=f'=COUNTIF(tDirty25[Category],"{bad}")', data="tDirty25")
    for s, a in [("Fix a typo in one heading of a one-off list", "Cells"), ("Clean the same export every month", "Power Query"),
                 ("You must show the auditor every step", "Power Query"), ("The source file must not be changed", "Power Query")]:
        m.pick(f"Cells or Power Query? {s}", ["Cells", "Power Query"], a, f"{a}.")
    m.tf("Find & Replace in the cells is recorded as a step you can undo next month.", False, "Only Power Query records steps.")

    # ------------------------------------------------------------------ 2.2.4
    m.sec("2.2.4", "The ETL Cycle in Power Query")
    m.say("Every query follows the same cycle. EXTRACT: connect to the source and read it. TRANSFORM: clean and reshape it in "
          "recorded steps. LOAD: send the result to a table, a PivotTable or the Data Model. Refresh runs the whole cycle again.")
    m.grid(["Step in the dirty-file query", "Stage"],
           [["Source = Csv.Document(File.Contents(…))", "Extract"], ["Removed Duplicates", "Transform"],
            ["Changed Type with Locale", "Transform"], ["Close & Load To… › Table", "Load"]], spans=[8, 4],
           label="ETL in one query")
    practical(m, "Watch E, T and L happen", [
        "Data › From Text/CSV › Module_2.2_Files › SuperMart_Sales_2025_DIRTY.csv › Transform Data. That was E: Extract.",
        "Right-click the Column1 header › Remove. Home › Remove Rows › Remove Duplicates. Those are T: Transform steps.",
        "Home › Close & Load. That is L: Load. A new sheet holds the result; Queries & Connections shows the row count.",
        "Read the row count (worked example): duplicate lines are gone."])
    m.worked([("Rows after Remove Duplicates (blank lines count once)", "(Queries & Connections pane)",
               facts()["dirty_after_dedup"] + 1, "int", "3,312 real lines + 1 blank line kept once")],
             label="Worked example: the Load result")
    for s, a in [("Navigator › tick the Transactions sheet", "Extract"), ("Promoted Headers (first row becomes column names)", "Transform"),
                 ("Close & Load To… › PivotTable Report", "Load"), ("Replace 'Office Supply' with 'Office Supplies'", "Transform"),
                 ("Data › From Text/CSV › pick the file", "Extract"), ("Only Create Connection", "Load"),
                 ("Split Store_Location by comma", "Transform")]:
        m.pick(f"Extract, Transform or Load? {s}", ["Extract", "Transform", "Load"], a, f"{a}.")
    m.mc("What does ETL stand for?", ["Enter, Type, Leave", "Extract, Transform, Load", "Excel, Table, List", "Edit, Test, Link"], "B",
         "Get it, clean it, put it where it is needed.")

    # ------------------------------------------------------------------ 2.2.5
    m.sec("2.2.5", "Opening the Power Query Editor")
    m.say("Open the editor from Get Data (a new source, then Transform Data), from Data › From Table/Range (a table already in "
          "this workbook), or from Queries & Connections (double-click a query). The editor opens in its own window.")
    practical(m, "Open the editor on a table in this workbook", [
        "Go to sheet Data_Stores and click any cell of tStores.",
        "Data › From Table/Range. The Power Query Editor opens with a query called tStores.",
        "Read the status bar at the bottom left of the editor: it shows the number of COLUMNS and ROWS.",
        "Home › Close & Load To… › Only Create Connection › OK (no second copy of the table)."])
    m.worked([("Columns shown for tStores", "(editor status bar)", ST.shape[1], "int", "10 COLUMNS"),
              ("Rows shown for tStores", "(editor status bar)", len(ST), "int", "12 ROWS")],
             label="Worked example: what the status bar shows")
    m.num("Same steps on tSales25 (sheet Data_Sales25): how many COLUMNS does the status bar show?", S25.shape[1],
          "19 columns.", data="tSales25")
    m.num("Same steps on tSales25: how many ROWS?", len(S25), "3,312 rows.", data="tSales25")
    m.num("Same steps on tAdm23 (sheet Data_Adm23): how many COLUMNS?", A.shape[1], "14 columns.", data="tAdm23")
    m.pick("Which command opens the editor on a table already in this workbook?", ["From Table/Range", "From Web", "From Folder",
                                                                                   "Refresh All"], "From Table/Range", "From Table/Range.")
    m.tf("If the data is a plain range, From Table/Range turns it into an Excel table first.", True, "It asks to create a table.")
    m.mc("In Queries & Connections, how do you reopen a query in the editor?", ["Double-click the query", "Press F9",
                                                                               "Delete it", "Ctrl+P"], "A", "Double-click (or right-click › Edit).")

    # ------------------------------------------------------------------ 2.2.6
    m.sec("2.2.6", "Power Query Editor Interface Anatomy")
    m.say("The editor has six parts: the ribbon (Home, Transform, Add Column, View), the Queries pane on the left, the formula "
          "bar above the data, the data preview in the middle, Query Settings with Applied Steps on the right, and the status "
          "bar at the bottom.")
    m.grid(["Part", "Where", "What it does"],
           [["Ribbon", "Top", "Commands: Home, Transform, Add Column, View"], ["Queries pane", "Left", "Every query in the workbook"],
            ["Formula bar", "Above the data", "The M code of the selected step"], ["Data preview", "Middle", "The data at the selected step"],
            ["Query Settings", "Right", "Name of the query and its Applied Steps"], ["Status bar", "Bottom", "Column and row counts"]],
           spans=[3, 3, 6])
    practical(m, "Find the six parts", [
        "Open the tStores query again (Queries & Connections › double-click tStores).",
        "Point to each part in turn: ribbon, Queries pane, formula bar, data preview, Query Settings, status bar.",
        "If the formula bar is hidden: View › tick Formula Bar. If Query Settings is hidden: View › Query Settings.",
        "Click the column-type icon at the left of a header (ABC, 123, a calendar): it shows the column's data type."])
    for s, a in [("Lists Applied Steps", "Query Settings"), ("Shows the M code of the selected step", "Formula bar"),
                 ("Lists every query in the workbook", "Queries pane"), ("Shows the number of columns and rows", "Status bar"),
                 ("Holds Home, Transform, Add Column and View", "Ribbon"), ("Shows the data at the selected step", "Data preview")]:
        m.pick(f"Which part of the editor? {s}", ["Ribbon", "Queries pane", "Formula bar", "Data preview", "Query Settings",
                                                   "Status bar"], a, f"{a}.")
    m.pick("Which icon at the left of a header means the column is text?", ["ABC", "123", "1.2", "A calendar"], "ABC", "ABC = text.")
    m.pick("The formula bar is missing in the editor. Which ribbon tab turns it back on?", ["Home", "Transform", "Add Column", "View"],
           "View", "View › Formula Bar.")

    # ------------------------------------------------------------------ 2.2.7
    m.sec("2.2.7", "Queries, Applied Steps and Query Settings")
    m.say("Each action you take becomes one Applied Step. Click a step to see the data as it was at that point; the gear icon "
          "opens its settings; the X deletes it. Steps run from top to bottom on every refresh, so deleting a step in the "
          "middle can break the steps below it.")
    practical(m, "Read and change Applied Steps", [
        "Data › From Text/CSV › Module_2.2_Files › SuperMart_Sales_2025_DIRTY.csv › Transform Data.",
        "Applied Steps shows three steps: Source, Promoted Headers, Changed Type.",
        "Click Source: the first row holds the column names. Click Promoted Headers: they have become headers.",
        "Right-click the query in the Queries pane › Rename › qSales_Raw. Leave the editor open for 2.2.8."])
    m.worked([("Steps after importing the CSV", "(count Applied Steps)", 3, "int", "Source, Promoted Headers, Changed Type"),
              ("Rows shown at the last step", "(status bar)", len(DR), "int", "Every line of the file")],
             label="Worked example: what Applied Steps shows")
    m.short("What is the name of the step that turns the first row into column names?", "Promoted Headers",
            "Promoted Headers.", alts=("promoted header",))
    m.short("Which step guesses the data type of every column?", "Changed Type", "Changed Type.")
    m.pick("Which icon next to a step opens its settings?", ["The gear", "The X", "The ABC icon", "The funnel"], "The gear",
           "The gear opens the step's dialog.")
    m.tf("Steps run from top to bottom on every refresh.", True, "In order.")
    m.yn("Can deleting a step in the middle of the list break the steps below it?", "Yes",
         "Later steps may refer to a column the deleted step created.")
    m.mc("You click the Source step. What does the preview show?", ["The final result", "The data as it was at that step",
                                                                     "An error", "The M code only"], "B", "Each step is a snapshot.")

    # ------------------------------------------------------------------ 2.2.8
    qb = len(DR) - xl_count(DR.Quantity)
    m.sec("2.2.8", "Data Preview, Column Quality, Distribution and Profile")
    m.say("Three View options profile the data. Column quality shows % Valid, Error and Empty for each column. Column "
          "distribution shows how many distinct and unique values it has. Column profile shows full statistics for the "
          "selected column. By default they look at the first 1,000 rows only: click the status bar and choose 'Column "
          "profiling based on entire data set'.")
    practical(m, "Profile the raw sales export", [
        "In qSales_Raw: View › tick Column quality, Column distribution and Column profile.",
        "Click 'Column profiling based on top 1000 rows' in the status bar › choose entire data set.",
        "Click the Quantity header and read Empty in Column statistics.",
        "Check it in the workbook: rows in the file minus the cells COUNT finds = the empty ones (worked example)."])
    m.worked([("Empty Quantity cells (whole file)", "=3387-COUNT(tDirty25[Quantity])", qb, "int", "15 blank lines + 31 real lines"),
              ("Distinct Zone values", "(Column distribution)", 12, "int", "Spaces make 12 'zones' out of 4")],
             label="Worked example: read the profile, then check it")
    m.num("Same steps on Discount: how many Discount cells are NOT numbers? Type =3387-COUNT(tDirty25[Discount]).",
          len(DR) - xl_count(DR.Discount), "Empty cells plus values typed as text.", formula="=3387-COUNT(tDirty25[Discount])",
          data="tDirty25")
    m.num("Same steps on Profit: =3387-COUNT(tDirty25[Profit]).", len(DR) - xl_count(DR.Profit), "Only the 15 blank lines.",
          formula="=3387-COUNT(tDirty25[Profit])", data="tDirty25")
    m.num('How many Zone cells say exactly " South-West" with a space in front? Type =COUNTIF(tDirty25[Zone]," South-West").',
          countif_eq(DR.Zone, " South-West"), "One of the 12 distinct values.", formula='=COUNTIF(tDirty25[Zone]," South-West")',
          data="tDirty25")
    for s, a in [("% Valid, Error and Empty for each column", "Column quality"), ("Distinct and unique counts", "Column distribution"),
                 ("Min, max, average and value counts of one column", "Column profile")]:
        m.pick(f"Which View option shows: {s}?", ["Column quality", "Column distribution", "Column profile"], a, f"{a}.")
    m.num("By default, how many rows does column profiling look at?", 1000, "The first 1,000 rows.")
    m.tf("To profile all 3,387 rows you must switch to 'entire data set'.", True, "Click the status bar.")

    # ------------------------------------------------------------------ 2.2.9
    m.sec("2.2.9", "Managing Queries: Groups, Duplicate, Reference")
    m.say("Duplicate copies every step into a new, independent query. Reference starts a new query from another query's RESULT, "
          "so a fix in the first query flows into every query that references it. Groups are folders in the Queries pane.")
    m.grid(["", "Duplicate", "Reference"], [["Starts from", "A copy of all the steps", "The other query's result"],
                                            ["A fix in the original", "Does NOT flow in", "Flows in"],
                                            ["Use for", "A one-off variation", "Several outputs from one clean query"]], spans=[3, 4, 5])
    practical(m, "Build a staging chain", [
        "Right-click qSales_Raw › Reference. Rename the new query qSales_Clean. Its only step: Source = qSales_Raw.",
        "Right-click qSales_Clean › Reference › rename qZoneSummary.",
        "Select all three queries › right-click › Move To Group › New Group › SuperMart.",
        "Right-click qSales_Raw › untick Enable load: it feeds the others but loads nothing (a staging query)."])
    for s, a in [("Three summaries must all pick up any fix made to the cleaning query", "Reference"),
                 ("A one-off copy that must NOT change when the original changes", "Duplicate"),
                 ("Monthly and yearly summaries built from qSales_Clean", "Reference"),
                 ("Try a risky change on a copy, leaving the original untouched", "Duplicate")]:
        m.pick(f"Duplicate or Reference? {s}", ["Duplicate", "Reference"], a, f"{a}.")
    m.short("After the practical, how many queries are in the SuperMart group? Type a number.", "3", "qSales_Raw, qSales_Clean, "
            "qZoneSummary.", alts=("three",))
    m.tf("A query with Enable load unticked can still feed other queries.", True, "That is a staging query.")
    m.mc("What is a group in the Queries pane?", ["A folder for queries", "A PivotTable", "A chart", "A cell style"], "A",
         "Groups keep queries tidy.")

    # ------------------------------------------------------------------ 2.2.10
    m.sec("2.2.10", "Loading Data into Excel and the Data Model")
    m.say("Home › Close & Load To… offers four choices: Table, PivotTable Report, PivotChart and Only Create Connection, plus a "
          "tick box 'Add this data to the Data Model'. One worksheet holds at most 1,048,576 rows; the Data Model has no such "
          "limit and lets PivotTables count distinct values.")
    m.grid(["Load To…", "What you get"], [["Table", "The rows on a sheet, as an Excel table"],
                                         ["PivotTable Report", "A PivotTable fed by the query, no rows on a sheet"],
                                         ["PivotChart", "A PivotChart (and its PivotTable)"],
                                         ["Only Create Connection", "The query is saved; nothing is loaded"],
                                         ["+ Add to the Data Model", "Rows stored in the model: more than 1,048,576 allowed"]],
           spans=[4, 8])
    practical(m, "Load the same query two ways", [
        "Data › Queries & Connections › right-click qSales_Clean › Load To… › Table › New worksheet › OK.",
        "Right-click qZoneSummary › Load To… › PivotTable Report › tick 'Add this data to the Data Model' › OK.",
        "Read Queries & Connections: each query shows its row count or 'Connection only'.",
        "The most rows any one sheet can hold is 1,048,576 (worked example): far more than our files need."])
    m.worked([("Rows one worksheet can hold", "=2^20", 2 ** 20, "int", "1,048,576"),
              ("Share of a sheet tSM would fill", "=COUNTA(tSM[Row_ID])/2^20", len(D_SM()) / 2 ** 20, "pct2", "Under 1%")],
             label="Worked example: the sheet limit")
    m.num("Same steps: what share of one sheet would tAdm23 fill? Type =COUNTA(tAdm23[Episode_ID])/2^20.", len(A) / 2 ** 20,
          "About 1.2%.", fmt="pct2", formula="=COUNTA(tAdm23[Episode_ID])/2^20", data="tAdm23", tol=0.0006)
    for s, a in [("Save the query but put no rows on any sheet", "Only Create Connection"),
                 ("Summarise the query straight into a PivotTable", "PivotTable Report"),
                 ("See the cleaned rows on a new sheet", "Table"), ("A chart that stays linked to a pivot of the query", "PivotChart")]:
        m.pick(f"Which Load To option? {s}", ["Table", "PivotTable Report", "PivotChart", "Only Create Connection"], a, f"{a}.")
    m.yn("Your file has 3 million rows. Can a worksheet hold them?", "No", "Load them to the Data Model instead.")
    m.tf("The Data Model lets a PivotTable count distinct values.", True, "Distinct Count needs the Data Model.")


def D_SM():
    from v4w2k import SM
    return SM
