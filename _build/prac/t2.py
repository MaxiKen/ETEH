"""Week 2 explanation text: CONCEPT (term + meaning), THE DATA (what the table is and why it is there) and the
CONCLUSION / IN PRACTICE line that links the result back to the concept. {aN} = calculated answer of task N."""

T21 = {
    "2.1.1": dict(
        concept=("External data", "data that lives outside the workbook you are working in: CSV exports, other "
                 "workbooks, databases, web pages, PDFs."),
        link="Copy-paste brings in a frozen snapshot. Data > Get Data brings in a CONNECTION that can be refreshed when "
             "the source changes, which is why Week 2 imports instead of pasting."),
    "2.1.2": dict(
        concept=("File format", "decides what a file can keep. .xlsx: formulas, formatting, many sheets. .csv: values "
                 "only, comma-separated. .txt: any delimiter. .json: nested web/API data. .pdf: a printed page."),
        link="The format tells you the work ahead: a CSV needs types set, a PDF needs its table extracted, an .xlsx "
             "may already be clean."),
    "2.1.3": dict(
        concept=("Importing from a workbook", "Get Data > From Workbook reads the sheets and tables of another Excel "
                 "file without opening it."),
        about="25 hotel bookings stored as the table tBookings. This workbook itself acts as the 'other' file.",
        link="The Navigator shows tBookings by name: import tables, not loose ranges, so the import knows exactly "
             "where the data starts and ends."),
    "2.1.4": dict(
        concept=("CSV (comma-separated values)", "a plain-text file: one record per line, commas between values, no "
                 "formatting or formulas."),
        about="The raw text lines of a SuperMart POS export (orders.csv): a header line and 15 order lines.",
        link="Excel turns 16 lines of text into a 15-row, 8-column table with a real date column. Every CSV import is "
             "this translation from text to typed columns."),
    "2.1.5": dict(
        concept=("TXT / delimited file", "text where values are separated by a chosen character: tab, pipe | or "
                 "semicolon."),
        about="The raw lines of the hospital's admissions.txt export, separated by pipes.",
        link="Telling Excel the delimiter is | splits each line into six columns. Choose the wrong delimiter and every "
             "line lands in one column."),
    "2.1.6": dict(
        concept=[("Delimiter", "the character that separates values (here a comma)."),
                 ("Text qualifier", "quotes around a value so a delimiter inside it is kept, e.g. \"12 Allen Avenue, "
                  "Ikeja\".")],
        about="The raw lines of customers.csv. Addresses contain commas and are wrapped in quotes.",
        link="Because of the quotes, each address stays in one cell and every row has 5 columns. Without the "
             "qualifier the addresses would split and the columns would shift."),
    "2.1.7": dict(
        concept=("Safe import", "using Get Data and setting column types yourself, so Excel does not 'helpfully' change "
                 "values (dropping leading zeros, flipping dd/mm dates)."),
        about="The raw lines of customers_bank.csv: phone numbers and account numbers with leading zeros, and dd/mm "
              "dates.",
        link="Double-clicking loses the 0 in 08031234567 and in account 0001234567. Importing with Text types keeps "
             "them. A damaged ID cannot be repaired later, so import safely first time."),
    "2.1.8": dict(
        concept=[("Locale", "regional rules for numbers and dates. Many European files use ; between values and a "
                  "comma as the decimal point."),
                 ("Encoding", "how characters are stored as bytes. UTF-8 keeps ₦; the wrong encoding shows â‚¦.")],
        about="The raw lines of eu_prices.csv: semicolon-separated, comma decimals, saved in UTF-8.",
        link="With the right locale 78000,5 becomes 78000.5; with the right encoding ₦ stays ₦. Wrong settings give "
             "wrong numbers that look plausible, the most dangerous kind of error."),
}

T22 = {
    "2.2.1": dict(
        concept=("Power Query", "Excel's tool (Data > Get & Transform) for importing and cleaning data. Every action is "
                 "recorded as a step that repeats on Refresh."),
        link="Clean a monthly report once; next month press Refresh and the same steps run on the new file."),
    "2.2.2": dict(
        concept=("Automation", "doing a repeated task once and letting the tool repeat it. Power Query automates "
                 "cleaning."),
        link="Trimming names, fixing types and removing blank rows by hand takes the same hour every month. In Power "
             "Query it takes one Refresh."),
    "2.2.3": dict(
        concept=("Power Query vs formulas", "formulas clean with helper columns that must be copied down each time; "
                 "Power Query cleans with recorded steps and no helper columns. Neither changes the source file."),
        link="Use formulas for a one-off fix you want to see cell by cell; use Power Query for anything you will "
             "repeat."),
    "2.2.4": dict(
        concept=("ETL", "Extract (Get Data), Transform (clean in the Editor), Load (Close & Load into Excel)."),
        link="Every Power Query topic this week sits in one of the three stages; ask 'am I extracting, transforming or "
             "loading?'"),
    "2.2.5": dict(
        concept=("Power Query Editor", "the window where the transform steps are built, opened with Data > From "
                 "Table/Range."),
        about="25 deliveries stored as the table tPQ, ready to load into the Editor.",
        link="The Editor shows the same 25 rows and 10 columns. Nothing you do there touches tPQ itself: the source "
             "stays safe."),
    "2.2.6": dict(
        concept=("Editor anatomy", "ribbon, Queries pane (left), formula bar, data preview (centre), Query Settings with "
                 "Applied Steps (right)."),
        link="The formula bar shows the M code each click writes; you never have to type it, but it shows what really "
             "happens."),
    "2.2.7": dict(
        concept=[("Query", "a named recipe that produces a table."),
                 ("Applied Steps", "the list of recorded actions in that recipe; each can be renamed, deleted or "
                  "reordered.")],
        link="Deleting the 'Removed Columns' step brings Rating back: mistakes are undone by deleting a step, not by "
             "starting again. Applied Steps are also the audit trail."),
    "2.2.8": dict(
        concept=("Column quality and profile", "Power Query's quick health check: % valid, error and empty per column, "
                 "plus value counts."),
        about="40 support tickets in tProfile. Unresolved tickets have no satisfaction (CSAT) score.",
        link="CSAT shows 20% empty before any formula is written. Profiling first tells you what needs cleaning."),
    "2.2.9": dict(
        concept=[("Duplicate", "copies a query with all its steps (independent)."),
                 ("Reference", "a new query that starts from another query's result (dependent).")],
        link="Clean once in a 'staging' query, then Reference it for several reports: fix the staging query and every "
             "report inherits the fix."),
    "2.2.10": dict(
        concept=("Load options", "Close & Load To chooses Table, PivotTable, Connection only, or the Data Model."),
        link="Load helper queries as Connection only: they feed other queries without cluttering the workbook with "
             "extra sheets."),
}

T23 = {
    "2.3.1": dict(
        concept=("Workbook connection", "Get Data > From Workbook links to a file's sheets and tables. Tables are the "
                 "better choice: clean headers and exact boundaries."),
        about="20 admissions stored as the table tPatients (this file acts as the source workbook).",
        link="Navigator shows tPatients with a table icon and loads exactly its 20 rows. A sheet import would also pick "
             "up titles, notes and blank rows."),
    "2.3.2": dict(
        concept=("CSV connection", "From Text/CSV reads the file, detects the delimiter and guesses each column's type."),
        about="The raw lines of momo_week.csv, one agent's mobile-money transactions for a week.",
        link="Applied Steps show Source, Promoted Headers, Changed Type: the import itself is recorded, so next week's "
             "file goes through the same steps."),
    "2.3.3": dict(
        concept=("Text-file connection", "the same From Text/CSV, with the delimiter chosen yourself when it is not a "
                 "comma."),
        about="The raw lines of abuja_weather.txt: 12 months of weather readings separated by tabs.",
        link="Choosing Tab gives 5 clean columns × 12 months. Always confirm the delimiter in the preview before "
             "loading."),
    "2.3.4": dict(
        concept=("Several tables from one workbook", "load each table as its own query, then Append to stack them."),
        about="Two tables of the same shape: January orders (tJanA) and February orders (tFebA).",
        link="19 + 9 = 28 rows in one query, ready to analyse as one period. Appending only works because both tables "
             "have the same columns."),
    "2.3.5": dict(
        concept=("Folder import", "From Folder combines every file with the same columns into one table, adding the "
                 "file name as a column."),
        about="Three small CSV files, one per mobile-money agent (Ojota, Yaba, Kubwa), each with 5 transactions.",
        link="Three files become 15 rows with a Source.Name column. Drop a fourth file into the folder, Refresh, and it "
             "is included: the monthly 'copy every file in' job disappears."),
    "2.3.6": dict(
        concept=("Data source settings", "where Power Query stores each file path; change it once and every query using "
                 "it follows."),
        link="When the shared drive moves, fix the path in Data Source Settings instead of rebuilding queries."),
    "2.3.7": dict(
        concept=("Refresh", "re-runs the query on the current source, so the output reflects any change."),
        about="12 petrol prices (state, month, price per litre) in the table tSrc.",
        link="Change a source price, Refresh, and the output shows the new price. Without Refresh, the output is a "
             "snapshot of the past."),
}

T24 = {
    "2.4.1": dict(
        concept=("Web import", "From Web reads the HTML tables on a web page into Excel (internet needed)."),
        link="A published list (e.g. Nigerian states) becomes an Excel table that can be refreshed when the page "
             "changes."),
    "2.4.2": dict(
        concept=("PDF import", "From PDF finds the tables inside a PDF and loads them as data."),
        about="A market price bulletin: 12 market-item rows with prices for January to April. You make the PDF from "
              "it, then read it back.",
        link="The Navigator finds Table001 on page 1. Numbers that were 'locked' in a PDF become usable data without "
             "retyping."),
    "2.4.3": dict(
        concept=("Unpivot", "turns wide data (one column per month) into long, tidy data (a Month column and a Price "
                 "column)."),
        about="The same bulletin as a table (tBul): 12 rows × 4 month columns, wide like most PDF tables.",
        link="12 wide rows become 48 tidy rows (12 × 4 months). Now one formula or PivotTable can average any month, "
             "market or item."),
    "2.4.4": dict(
        concept=("Reconciliation", "proving two records of the same activity agree: compare counts, then totals, then "
                 "find each difference."),
        about="Left: the bank statement extracted from a PDF (15 transactions). Right: the company ledger (14 "
              "transactions).",
        link="Statement {a0}, ledger {a1}: a ₦94,200 gap. The checks explain it: {a2} transaction (TX90035, ₦103,200) "
             "is missing from the ledger and TX90032 was keyed {a3} too high. ₦103,200 − ₦9,000 = ₦94,200, so the "
             "gap is fully explained."),
}

import w2a as A  # noqa: E402

_g = A._gb_out.set_index("Category")
T25 = {
    "2.5.1": dict(
        concept=("Dirty data", "data with problems that make results wrong or impossible: extra spaces, inconsistent "
                 "case, duplicates, numbers or dates stored as text, placeholders, abbreviations, impossible and missing "
                 "values."),
        about="Ten orders from a real-looking export. Every red cell has one problem; the class names each one.",
        link="COUNT finds only {a0} real numbers among 10 amounts, and SUM gives {a1} without any warning. Dirty data "
             "rarely shows an error; it just gives a wrong answer, which is why cleaning comes first."),
    "2.5.2": dict(
        concept=("Data quality problems 1-10", "the problems of MISSING, REPEATED and MESSY TEXT values."),
        about="A reference list: each problem, an example from the 2.5.1 export and the topic where it is fixed.",
        link="Use the list as a checklist on any new dataset: tick each problem as checked before analysing."),
    "2.5.3": dict(
        concept=("Data quality problems 11-20", "the problems of TYPES (text numbers, text dates), VALUES (impossible, "
                 "mixed units) and STRUCTURE (blank rows, repeated headers, merged cells)."),
        about="The second half of the reference list, with an example and the fixing topic for each.",
        link="Together the two lists cover the cleaning topics 2.5.4-2.5.19; every one maps to at least one problem."),
    "2.5.4": dict(
        concept=("Duplicate record", "the same real-world event entered more than once. It inflates counts and totals."),
        about="18 admissions typed by a ward clerk. Three were entered twice (red).",
        link="The first red ID appears {a0} times; {a2} rows are duplicates, and the bill total with them left in is "
             "{a1}. After Remove Duplicates the total falls to ₦4,055,000: almost ₦1 million of billing was never "
             "real."),
    "2.5.5": dict(
        concept=("Find and replace", "changes every copy of a wrong value at once (Ctrl+H), so a category is spelt one "
                 "way."),
        about="16 orders. Some tills typed 'Elec' instead of 'Electronics'.",
        link="{a0} rows say 'Elec', so Electronics sales look like only {a1}. After replacing, the SUMIF jumps up. "
             "The category was not under-selling; it was under-spelt."),
    "2.5.6": dict(
        concept=("Numbers stored as text", "values that look like numbers but are text (left-aligned, green triangle). "
                 "SUM ignores them silently."),
        about="12 loans. Four amounts arrived as text and every interest rate is text like '21%'.",
        link="SUM gives {a0}; the true total is {a3}. ₦12,220,000 was invisible to SUM. VALUE converts one cell "
             "({a1}) and even reads '27%' as {a2:dec2}."),
    "2.5.7": dict(
        concept=[("TRIM", "removes extra spaces (outside, and doubles inside)."),
                 ("CLEAN", "removes non-printing characters such as line breaks.")],
        about="12 customer names pasted from WhatsApp, with extra spaces and line breaks.",
        link="'{a0}' is {a2} characters after TRIM instead of {a1}. Invisible spaces make 'Adaeze Okafor' and "
             "'Adaeze  Okafor' two different customers in every lookup and count."),
    "2.5.8": dict(
        concept=("Standardising categories", "making every value of a category identical: same case, same spelling, "
                 "same punctuation."),
        about="15 patients whose Payer column has many spellings of 3 real values (HMO, NHIS, Out of Pocket).",
        link="Only {a1} rows say 'HMO' in any case, and only {a0} exactly. UPPER/PROPER with SUBSTITUTE turn the variants "
             "into '{a2}' and '{a3}'. Until then, a PivotTable would show one row per spelling."),
    "2.5.9": dict(
        concept=("Text dates", "dates stored as text (e.g. '04/02/2025'). They cannot be sorted, subtracted or grouped "
                 "by month."),
        about="12 permit applications whose submission dates arrived as dd/mm/yyyy text.",
        link="DATE(year, month, day) built from the pieces returns a real date (the serial {a0}). Formatted as a date it "
             "can now be sorted and grouped by month."),
    "2.5.10": dict(
        concept=("Day-month swap", "an import that reads dd/mm as mm/dd turns 3 April into 4 March. The value is a real "
                 "date, but the wrong one."),
        about="10 check-in dates imported US-style, so all ten have day and month swapped.",
        link="DATE(YEAR, DAY, MONTH) swaps them back (first date serial {a0}). This error raises no warning; you catch "
             "it only by checking dates you know, such as a check-in after check-out."),
    "2.5.11": dict(
        concept=("Missing values and placeholders", "blank, 'N/A', '-' and 0 look similar but mean different things: "
                 "unknown, not applicable, not recorded, or truly zero."),
        about="15 deliveries where the rider rating is sometimes blank, 'N/A', '-' or 0.",
        link="{a0} blanks, {a1} 'N/A', {a2} '-', {a3} zero and only {a4} real ratings. Decide what each means before "
             "averaging; treating them all as 0 would sink the riders' average."),
    "2.5.12": dict(
        concept=("Impossible values", "values that cannot be true (age 230, negative stay, a bill with extra zeros). "
                 "They come from keying errors."),
        about="15 patients with one impossible age, one negative stay and one bill far too large.",
        link="COUNTIF flags {a0} age over 120 and {a1} negative stay; the bill test says '{a2}'. Rules like these catch "
             "errors automatically instead of hoping someone notices."),
    "2.5.13": dict(
        concept=("Blank rows and empty columns", "gaps that make Excel think the data has ended, splitting tables, "
                 "sorts and filters."),
        about="15 rows of rental listings with 3 spacer rows and an empty 'Unused' column.",
        link="{a0} empty rows found; after deleting them and the empty column, 12 listings form one continuous block "
             "that Ctrl+T, sorting and PivotTables treat as one dataset."),
    "2.5.14": dict(
        concept=("Repeated headers and total rows", "a paged export repeats the header and adds a TOTAL per page. "
                 "Summing it counts every transaction twice."),
        about="17 rows from a paged mobile-money export: 12 transactions plus repeated headers and page TOTAL rows.",
        link="SUM gives {a0}; excluding TOTAL rows gives {a1}, exactly half. Remove report rows before analysing raw "
             "data."),
    "2.5.15": dict(
        concept=("Text to Columns", "splits one column into several at a delimiter (comma, dash), so each cell holds one "
                 "value."),
        about="10 staff with FullName as 'Surname, First name' and Office as 'Area - State'.",
        link="The first row splits into surname '{a0}' and state '{a1}'. Now staff can be sorted by surname and counted "
             "by state."),
    "2.5.16": dict(
        concept=("Mixed units", "the same measure recorded in different units (kg and tonnes). Adding them gives "
                 "nonsense."),
        about="12 harvest deliveries typed as text with units: some in kg, some in tonnes.",
        link="Converted to kg, the first row is {a0:dec0} kg and the second {a1:dec0} kg. Only after one unit can the "
             "column be summed."),
    "2.5.17": dict(
        concept=("Protecting IDs", "phone numbers, account numbers and long IDs are labels, not quantities: store them "
                 "as text so leading zeros and digits survive."),
        about="10 customers whose phones and account numbers were stored as numbers, so the leading zeros vanished.",
        link="TEXT rebuilds '{a0}' and '{a1}'. Better: set the column to Text before import or typing, so nothing is "
             "lost in the first place."),
    "2.5.18": dict(
        concept=("Unmatched codes", "a code in the data that does not exactly match the lookup list ('ST5' vs 'ST05', a "
                 "trailing space). The lookup returns #N/A or nothing."),
        about="Left: 12 sales lines with a StoreID. Right: the store lookup list (8 stores).",
        link="Only {a0} of 12 lines match as typed. Rebuilding the code gives '{a1}', which finds '{a2}'. Clean the "
             "codes before any lookup, or sales silently fall out of the store totals."),
    "2.5.19": dict(
        concept=("Verification", "proving the cleaned data is right: row count, total, no blanks, no duplicate IDs."),
        about="20 cleaned orders.",
        link="{a0} rows, total {a1}, {a2} blanks, {a3} duplicate IDs. Write these four checks down with the report so "
             "anyone can confirm the data was clean."),
}

T26 = {
    "2.6.1": dict(
        concept=("Remove rows and columns (Power Query)", "delete unwanted columns and rows as recorded steps that repeat "
                 "on every refresh."),
        about="14 rows from an HR export (tRemove): two system columns nobody needs and two TEST records at the bottom.",
        link="5 useful columns and 12 real staff remain, and next month's export is trimmed the same way automatically."),
    "2.6.2": dict(
        concept=("Remove Blank Rows", "one Power Query command that drops every completely empty row."),
        about="17 rows from a booking system (tBlank), 3 of them blank.",
        link="14 bookings remain. As a step, it also removes blank rows from every future refresh."),
    "2.6.3": dict(
        concept=("Remove Duplicates (Power Query)", "keeps the first row for each value of the selected key column."),
        about="18 agent transactions (tDupPQ); three were uploaded twice.",
        link="15 unique transactions remain. Choosing the KEY column (TxnID) matters: duplicates are judged on it."),
    "2.6.4": dict(
        concept=("Filter rows (Power Query)", "keeps only the rows you need, as a repeatable step."),
        about="25 deliveries (tFlt) with their status.",
        link="Only the 14 late deliveries remain, and the filter re-applies to next week's data on refresh."),
    "2.6.5": dict(
        concept=("Replace Values (Power Query)", "swaps one value for another inside a column."),
        about="15 support tickets (tRep) where agents typed 'WA' for WhatsApp.",
        link="All five 'WA' rows become 'WhatsApp', so channel counts are correct now and after every refresh."),
    "2.6.6": dict(
        concept=("Change type with locale", "converts text to dates or numbers using a country's rules (e.g. UK "
                 "dd/mm/yyyy)."),
        about="10 applications (tLoc) whose dates are UK-style text and whose fees are text with commas.",
        link="With the UK locale 04/02/2025 becomes 4 February (not 2 April), and fees become whole numbers that add up."),
    "2.6.7": dict(
        concept=("Split column by delimiter", "Power Query's Text to Columns, recorded as a step."),
        about="8 stores (tSplit) with Location as 'Store, City'.",
        link="Store and City land in two columns (trim removes the leading space), ready to filter by city."),
    "2.6.8": dict(
        concept=("Merge columns", "joins columns into one with a separator, e.g. FirstName + ' ' + Surname."),
        about="12 students (tMergeCol) with first name and surname in separate columns.",
        link="One Full_Name column for the ID cards, and the step repeats for new students."),
    "2.6.9": dict(
        concept=("Trim, Clean and Capitalize (Power Query)", "the Format menu fixes spaces, hidden characters and case "
                 "for many columns at once."),
        about="The registration export from 1.3.5 (tTrimPQ): stray spaces, odd capitals.",
        link="Names, states and departments come out consistent in a few clicks, with no helper columns."),
    "2.6.10": dict(
        concept=("Extract text", "takes part of a text value, e.g. the text before the first dash."),
        about="12 orders (tExt) whose OrderCode is 'city code-year-number'.",
        link="A new column holds LAG, IBD, ABJ…: the city hidden inside the code becomes a field you can group by."),
    "2.6.11": dict(
        concept=("Conditional column", "an IF rule built from menus: if Total ≥ 70 then Distinction, else if ≥ 50 Pass, "
                 "else Fail."),
        about="15 students (tCond) with their total score.",
        link="Each student gets a Result without writing a formula, and the rule is stored as a readable step."),
    "2.6.12": dict(
        concept=("Custom column", "a new column from a small M formula, e.g. [Qty] * [UnitPrice] * (1 - [Discount])."),
        about="12 orders (tCust) with quantity, price and discount but no Sales.",
        link="The Sales column appears (₦240,000 for the first order) and is recalculated on every refresh."),
    "2.6.13": dict(
        concept=("Index column", "a running number 1, 2, 3… that keeps the original order or gives each row an ID."),
        about="12 support tickets (tIdx).",
        link="Each ticket gets a position number, useful for restoring the order after sorting or for joining back "
             "later."),
    "2.6.14": dict(
        concept=("Group By", "Power Query's summary: one output row per group with totals or counts. It turns DATA into "
                 "INFORMATION."),
        about="40 raw orders (tGrp): store, category, quantity and sales. The finished result (under +) is the grouped "
              "summary.",
        link=(f"40 rows become {len(_g)}, one per category. Electronics: {_g.loc['Electronics', 'Orders']} orders worth "
              f"₦{_g.loc['Electronics', 'Total_Sales']:,}; Fashion: {_g.loc['Fashion', 'Orders']} orders, "
              f"₦{_g.loc['Fashion', 'Total_Sales']:,}. Nobody could see that by reading the 40 rows.")),
    "2.6.15": dict(
        concept=[("Unpivot", "wide → long: month columns become a Month column and a value column."),
                 ("Pivot", "long → wide: the reverse.")],
        about="Rainfall for 4 cities stored wide: one column per month (tUnp).",
        link="4 rows × 12 months become 48 tidy rows. Tidy rows work with filters, PivotTables and charts by month."),
    "2.6.16": dict(
        concept=("Fill Down", "copies a value into the empty cells below it, fixing 'report-style' data where a label is "
                 "typed only once per group."),
        about="15 patients (tFill) where the ward is typed only on the first patient of each ward.",
        link="Every patient gets a ward, so the list can be filtered or summarised by ward. Before, most rows had no "
             "ward at all."),
    "2.6.17": dict(
        concept=("Sort and keep top rows", "sort by a measure, then keep the first N rows: a repeatable 'top N'."),
        about="20 farms (tSortPQ) with state, crop, hectares and yield.",
        link="The 5 highest-yield farms remain, with F115 first, and the list stays correct after each refresh."),
    "2.6.18": dict(
        concept=("Reorder and rename columns", "put ID columns first and give columns clear names."),
        about="10 electricity meters (tRen) exported with system names (kwh_used, amt_due) in a confusing order.",
        link="MeterNo, Disco, Band, kWh, Bill: anyone can read the table, and every later formula uses clear names."),
    "2.6.19": dict(
        concept=("Applied Steps history", "each step can be clicked to see the data at that point, renamed or deleted."),
        about="8 customers (tSteps) with messy names and cities.",
        link="Clicking Source shows the untouched data; clicking the last step shows the clean result. The history is "
             "the audit trail of every change."),
    "2.6.20": dict(
        concept=("Refresh after source change", "new rows added to the source pass through every step on refresh."),
        about="8 customers (tRefresh), messy like 2.6.19.",
        link="Type ' ifeoma OBI' under the source, refresh, and 'Ifeoma Obi' appears already clean. That is the payoff "
             "of Power Query: clean once, refresh forever."),
}

T27 = {
    "2.7.1": dict(
        concept=("Manual cleaning (Excel formulas)", "quick, visible fixes with formulas such as PROPER(TRIM(...)) in "
                 "helper columns. Best for a one-off job on a small sheet."),
        about="The 12-row registration export from 1.3.5 (messy names, states and departments).",
        link="'{a0}' and '{a1}' appear instantly and you can see the formula that made them. But next month the "
             "helper columns must be rebuilt for the new file."),
    "2.7.2": dict(
        concept=("Automated cleaning (Power Query)", "the same fixes recorded as steps: they repeat on refresh, handle "
                 "many files and need no helper columns."),
        about="8 customers (tAuto) with messy names and cities.",
        link="The cleaned output refreshes next month with no extra work: the strength of automation."),
    "2.7.3": dict(
        concept=("Reproducibility", "getting the same result again, cheaply, every time the job repeats. Manual work "
                 "costs the same every month; automation costs more once, then little."),
        about="Cumulative minutes spent cleaning over 12 months: manual (20 minutes a month) vs Power Query (45 minutes "
              "to build, then 1 minute a month). The chart shows both lines.",
        link="The lines cross at month 3: from then on Power Query is cheaper, and after a year it has saved hours. "
             "Anything that repeats monthly is worth automating."),
    "2.7.4": dict(
        concept=("Auditability", "being able to show HOW a number was produced. Formulas and Applied Steps leave a "
                 "trail; typed fixes do not."),
        link="If an auditor asks why the total changed, Applied Steps answer in seconds. A value retyped by hand cannot "
             "be explained."),
    "2.7.5": dict(
        concept=("Choosing the tool", "one-off and small → Excel formulas; repeats monthly → Power Query; many files → "
                 "Power Query From Folder; a quick check → COUNTIF or a filter."),
        link="Ask two questions first: will this happen again, and how many files? The answers choose the tool."),
    "2.7.6": dict(
        concept=("Same job, two tools", "Excel formulas and Power Query reach the same clean result; they differ in "
                 "effort over time and in how the steps are stored."),
        about="8 customers (tSame) with messy names and cities, cleaned both ways.",
        link="Excel gives '{a0}' and Power Query gives the same. The result is identical, so choose by how often the "
             "job repeats."),
}

T28 = {
    "2.8.1": dict(
        concept=("SUM", "=SUM(range) adds all the numbers in a range."),
        about="20 household electricity bills with kWh used and amount billed.",
        link="The bills total {a0} for {a1} kWh: two lines that describe the whole month."),
    "2.8.2": dict(
        concept=("SUMIF", "=SUMIF(range, criteria, sum_range) adds only the rows where ONE condition is true."),
        about="30 SuperMart orders with store, category, quantity and sales.",
        link="Groceries brought {a0}; orders above ₦200,000 add up to {a1}. One function answers 'how much from this "
             "group?'"),
    "2.8.3": dict(
        concept=("SUMIFS", "=SUMIFS(sum_range, range1, crit1, range2, crit2, …) adds rows where ALL conditions are true."),
        about="40 orders with zone, category, payment method and sales.",
        link="South-West Electronics is {a0}; adding 'paid by transfer' narrows it to {a1}. Each extra condition "
             "slices the data finer."),
    "2.8.4": dict(
        concept=("AVERAGE", "=AVERAGE(range) is the mean: the total divided by the count of numbers."),
        about="25 students with CA, exam and total marks.",
        link="The average total is {a0:dec1} and the average exam mark {a1:dec1} (out of 70). Averages describe the "
             "typical student in one number."),
    "2.8.5": dict(
        concept=("AVERAGEIFS", "=AVERAGEIFS(avg_range, range1, crit1, …) averages only the rows that meet all "
                 "conditions."),
        about="40 admissions with ward, payer, diagnosis, length of stay and bill.",
        link="Obeche patients stay {a0:dec1} days on average; Obeche patients paid by HMO are billed {a1} on average. "
             "Group averages are how you compare like with like."),
    "2.8.6": dict(
        concept=("COUNT", "=COUNT(range) counts cells that hold NUMBERS; blanks and text are skipped."),
        about="20 help-desk tickets; unresolved tickets have no resolution hours.",
        link="{a0} of 20 tickets have a resolution time, so 2 are still open. COUNT tells you how many values a "
             "calculation like AVERAGE is really based on."),
    "2.8.7": dict(
        concept=("COUNTA", "=COUNTA(range) counts every non-empty cell, text included."),
        about="20 tickets with channel, category and satisfaction score (CSAT).",
        link="{a0} tickets logged, {a1} scores given. COUNTA on an ID column is the standard way to count records."),
    "2.8.8": dict(
        concept=("COUNTBLANK", "=COUNTBLANK(range) counts empty cells: how much is missing."),
        about="20 tickets; customers who gave no score have a blank CSAT.",
        link="{a0} scores are missing. Report the gap with any average so readers know it is based on 18, not 20."),
    "2.8.9": dict(
        concept=("COUNTIF", "=COUNTIF(range, criteria) counts the rows where one condition is true."),
        about="30 loans with branch, sector, amount and status.",
        link="{a0} loans are in default and {a1} are above ₦5m. Counting by condition is the first step of most "
             "questions."),
    "2.8.10": dict(
        concept=("COUNTIFS", "=COUNTIFS(range1, crit1, range2, crit2, …) counts rows where all conditions are true."),
        about="50 hotel bookings with room type, channel, nights and status.",
        link="{a0} bookings came through online agencies (OTA) and {a1} of them did not stay. Divide one by the other "
             "and repeat for each channel to answer 'are OTA bookings cancelled more?'"),
    "2.8.11": dict(
        concept=("SUBTOTAL", "=SUBTOTAL(109, range) sums only the visible rows after a filter; 9 would include hidden "
                 "rows."),
        about="20 rental listings stored as the table tSub.",
        link="Unfiltered it shows {a0}; filter to one area and it shows that area only. SUM would not change, which "
             "misleads anyone reading a filtered list."),
    "2.8.12": dict(
        concept=("MEDIAN", "=MEDIAN(range) is the middle value when sorted. A few extreme values do not move it."),
        about="20 rental listings, including a few very expensive Lekki duplexes.",
        link="The median rent is {a0}; the average is {a1}. The expensive duplexes pull the average up, so the median "
             "better describes a typical rent."),
    "2.8.13": dict(
        concept=("MODE.SNGL", "=MODE.SNGL(range) is the most frequent value."),
        about="30 hotel bookings with nights and number of guests.",
        link="The most common stay is {a0} nights and the most common party is {a1} guests: the 'typical booking' to "
             "plan rooms and packages around."),
    "2.8.14": dict(
        concept=("MAX", "=MAX(range) returns the largest number."),
        about="Kano's weather for 12 months: rainfall, maximum temperature, humidity.",
        link="The hottest month reaches {a0:dec1}°C and the wettest has {a1} mm. MAX finds the extreme you must plan "
             "for."),
    "2.8.15": dict(
        concept=("MIN", "=MIN(range) returns the smallest number."),
        about="30 petrol prices per litre (state × month).",
        link="The cheapest litre was ₦{a0}. Pair MIN with MAX to show the spread of prices."),
    "2.8.16": dict(
        concept=("LARGE", "=LARGE(range, k) returns the k-th largest value: a podium."),
        about="20 farms with crop, hectares and yield (tonnes).",
        link="The top three yields are {a0}, {a1} and {a2} tonnes. The first is three times the second, a farm worth "
             "checking (it reappears as an outlier in Week 4)."),
    "2.8.17": dict(
        concept=("SMALL", "=SMALL(range, k) returns the k-th smallest value."),
        about="20 deliveries with rider, city, distance and actual minutes.",
        link="The two fastest deliveries took {a0} and {a1} minutes: the benchmark for what is possible."),
    "2.8.18": dict(
        concept=("ROUND", "=ROUND(number, digits) rounds normally; negative digits round to tens, hundreds…"),
        about="8 campaigns with spend and leads.",
        link="Radio costs {a0} per lead, about {a1} to the nearest ₦100. Round for reporting, never before "
             "calculating."),
    "2.8.19": dict(
        concept=("ROUNDUP", "=ROUNDUP(number, digits) always rounds up. Use it when part of a unit is impossible to "
                 "order."),
        about="12 products with stock, reorder level and carton size (12 units).",
        link="Vegetable oil needs {a0:dec0} cartons and noodles {a1:dec0}. Rounding down would leave the shelf short."),
    "2.8.20": dict(
        concept=("ROUNDDOWN", "=ROUNDDOWN(number, digits) always rounds down: completed units only."),
        about="15 staff with hire dates; service is measured on 30 June 2025.",
        link="The first person has {a0:dec0} completed years, the second {a1:dec0}. A long-service award counts "
             "completed years, so normal rounding would be wrong."),
    "2.8.21": dict(
        concept=("ABS", "=ABS(number) removes the minus sign: the size of a difference whatever its direction."),
        about="8 stores with sales and target.",
        link="Ikeja missed or beat its target by {a0}, Lekki by {a1}. ABS shows how far off each store is; the sign "
             "says which way."),
    "2.8.22": dict(
        concept=("IF", "=IF(test, value_if_true, value_if_false) chooses between two results."),
        about="25 students with their total score. The pass mark is 50.",
        link="The first student gets '{a0}', the lowest scorer '{a1}'. IF turns a number into a decision."),
    "2.8.23": dict(
        concept=("IFS", "=IFS(test1, value1, test2, value2, …, TRUE, other) handles several bands without nested IFs."),
        about="25 students with their total score; grade bands A-F.",
        link="Both of the first two students get '{a0}' and '{a1}'. One readable formula replaces five nested IFs."),
    "2.8.24": dict(
        concept=("AND", "=AND(test1, test2, …) is TRUE only when every test is TRUE."),
        about="30 loans with amount and interest rate. Fast-track rule: under ₦2m AND rate 21% or less.",
        link="The first loan: {a0}; the fifth: {a1}. AND encodes a policy with several conditions exactly."),
    "2.8.25": dict(
        concept=("OR", "=OR(test1, test2, …) is TRUE when at least one test is TRUE."),
        about="20 deliveries with status and rating. Rule: call if late OR rated 2 or less.",
        link="First delivery: {a0}; second: {a1}. OR catches every customer with any reason to complain."),
    "2.8.26": dict(
        concept=("NOT", "=NOT(test) flips TRUE and FALSE."),
        about="15 patients with a readmission flag.",
        link="The first patient was not readmitted: {a0}. NOT is handy when the question is phrased the other way "
             "round."),
    "2.8.27": dict(
        concept=("IFERROR", "=IFERROR(formula, fallback) shows the fallback instead of an error."),
        about="8 campaigns. Billboard and TV have 0 clicks, so cost per click divides by zero.",
        link="The billboard shows '{a0}' instead of #DIV/0!, and Instagram still calculates ₦{a1:dec2} per click. Use "
             "IFERROR for expected errors only; hiding unexpected ones hides real problems."),
    "2.8.28": dict(
        concept=("TEXT", "=TEXT(value, format) turns a number or date into formatted text, for labels and sentences."),
        about="12 hotel bookings with check-in date and revenue.",
        link="The check-in falls on a {a0}, and the label reads '{a1}'. Use TEXT for display only: the result is text "
             "and cannot be summed."),
    "2.8.29": dict(
        concept=("CONCAT", "=CONCAT(text1, text2, …) joins pieces of text (& does the same)."),
        about="15 staff with name, department and location.",
        link="'{a0}' and '{a1}' are built from the columns, so 15 emails take one formula, not 15 typings."),
    "2.8.30": dict(
        concept=("TEXTJOIN", "=TEXTJOIN(delimiter, ignore_empty, range) joins a list with a separator, skipping blanks."),
        about="12 products; ToReorder holds the product name only when stock is below the reorder level.",
        link="One line for the purchasing manager: {a0}. The blanks were skipped automatically."),
    "2.8.31": dict(
        concept=("LEFT", "=LEFT(text, n) takes n characters from the start."),
        about="8 order codes built as city-year-number-category.",
        link="The city code is {a0}. A code that hides several facts can be opened up position by position."),
    "2.8.32": dict(
        concept=("RIGHT", "=RIGHT(text, n) takes n characters from the end."),
        about="8 order codes and phone numbers.",
        link="Category letter '{a0}' and phone ending {a1}: the end of a code is often its most specific part."),
    "2.8.33": dict(
        concept=("MID", "=MID(text, start, n) takes n characters from a given position."),
        about="8 order codes (city-year-number-category).",
        link="Year {a0} and order number {a1} come out of the middle of the code."),
    "2.8.34": dict(
        concept=("LEN", "=LEN(text) counts characters, spaces included."),
        about="8 contacts with names and phone numbers typed with spaces.",
        link="The phone shows {a0} characters but only {a1} digits once spaces go. LEN is a fast validity check: a "
             "Nigerian mobile must have 11 digits."),
    "2.8.35": dict(
        concept=("FIND", "=FIND(find_text, text) gives the position of some text (case-sensitive)."),
        about="8 store locations ('Area, City') and emails.",
        link="The comma is at position {a0}, so LEFT can take '{a1}'. FIND makes LEFT and MID work on values of any "
             "length."),
    "2.8.36": dict(
        concept=("SEARCH", "=SEARCH(find_text, text) is FIND that ignores case and allows wildcards."),
        about="8 store locations and emails.",
        link="'lagos' is found at position {a0} despite the capital L, and the Gmail check says {a1}. Use SEARCH when "
             "case does not matter."),
    "2.8.37": dict(
        concept=("SUBSTITUTE", "=SUBSTITUTE(text, old, new) replaces every copy of some text."),
        about="8 order codes and phone numbers with spaces.",
        link="'{a0}' and '{a1}': same data, standard form."),
    "2.8.38": dict(
        concept=("REPLACE", "=REPLACE(text, start, n, new) overwrites characters by position."),
        about="8 phone numbers to be shared in a report.",
        link="'{a0}': the number is masked before sharing, protecting the customer (see 4.13 on data ethics)."),
    "2.8.39": dict(
        concept=("TRIM", "=TRIM(text) removes outside spaces and doubled inside spaces."),
        about="8 contacts typed with stray spaces.",
        link="'{a0}' and '{a1}' now match the same names typed cleanly elsewhere."),
    "2.8.40": dict(
        concept=("CLEAN", "=CLEAN(text) removes non-printing characters such as line breaks."),
        about="8 contacts; row 7 has a line break inside the name.",
        link="CLEAN gives '{a0}' (the words join), so the better fix swaps the break for a space: '{a1}'."),
    "2.8.41": dict(
        concept=("PROPER", "=PROPER(text) capitalises the first letter of each word."),
        about="8 contacts typed in random case.",
        link="'{a0}', '{a1}': names look consistent in reports and letters."),
    "2.8.42": dict(
        concept=("UPPER", "=UPPER(text) turns all letters into capitals."),
        about="8 locations and contacts.",
        link="'{a0}': capitals suit codes and headings."),
    "2.8.43": dict(
        concept=("LOWER", "=LOWER(text) turns all letters into small letters."),
        about="8 emails typed with capitals.",
        link="'{a0}', '{a1}': emails are stored in lower case so the same address always matches."),
    "2.8.44": dict(
        concept=("VALUE", "=VALUE(text) turns number-looking text into a real number."),
        about="8 amounts stored as text, some with commas.",
        link="{a0:dec0}, {a1:dec0} and {a2:dec0} are now numbers that SUM can add."),
    "2.8.45": dict(
        concept=("TEXTBEFORE (Microsoft 365)", "returns the text before a delimiter. Not in Excel 2021, where LEFT + "
                 "FIND does the same."),
        about="8 email addresses.",
        link="The username is '{a0}'. Knowing the Excel 2021 way means the formula works on every learner's machine."),
    "2.8.46": dict(
        concept=("TEXTAFTER (Microsoft 365)", "returns the text after a delimiter. In Excel 2021 use MID + FIND."),
        about="8 email addresses.",
        link="The domain is '{a0}': count customers by email provider with COUNTIF on this column."),
    "2.8.47": dict(
        concept=("TODAY", "=TODAY() returns today's date and updates every day."),
        link="Use TODAY for 'days until' and 'age today' calculations; remember the file changes when opened tomorrow."),
    "2.8.48": dict(
        concept=("NOW", "=NOW() returns today's date and the current time."),
        link="Useful for a 'last refreshed' stamp; like TODAY it recalculates whenever the sheet does."),
    "2.8.49": dict(
        concept=("DATE", "=DATE(year, month, day) builds a real date from three numbers."),
        about="8 exams with year, month and day in separate columns.",
        link="The first exam becomes a real date (serial {a0}) that can be sorted and counted. DATE(2025,7,0) gives the "
             "last day of June ({a1}): day 0 means 'the day before the 1st'."),
    "2.8.50": dict(
        concept=("DATEDIF", "=DATEDIF(start, end, unit) gives the gap in whole years (\"y\"), months (\"m\") or days "
                 "(\"d\")."),
        about="15 staff with hire dates; measured on 30 June 2025.",
        link="The first person has {a0} years or {a1} months of service: the measure HR uses for leave and awards."),
    "2.8.51": dict(
        concept=("EOMONTH", "=EOMONTH(date, months) gives the last day of a month, months ahead or back."),
        about="12 orders with order dates. Corporate invoices are due at the end of the next month.",
        link="The order month ends on serial {a0} and the invoice is due on {a1}. EOMONTH handles 28-, 30- and 31-day "
             "months for you."),
    "2.8.52": dict(
        concept=("NETWORKDAYS", "=NETWORKDAYS(start, end, [holidays]) counts Monday-Friday days, minus holidays."),
        about="Left: 15 permit applications with submitted and completed dates. Right: 2025 public holidays.",
        link="APP-8114 took {a0} working days, or {a1} once the holiday is removed. Service targets are in working "
             "days, so counting calendar days would be unfair to the office."),
    "2.8.53": dict(
        concept=("WORKDAY", "=WORKDAY(start, days, [holidays]) gives the date n working days after a start."),
        about="The same applications and holiday list.",
        link="APP-8114's promised date is serial {a0}; ignoring holidays would promise {a1}, too early."),
    "2.8.54": dict(
        concept=("VLOOKUP", "=VLOOKUP(value, table, column_number, FALSE) finds a value in the first column of a table "
                 "and returns a column to its RIGHT. FALSE = exact match."),
        about="Left: 15 order lines with a ProductID. Right: the product list with names and prices.",
        link="The first line is a {a1} at ₦{a0:int}. The price lives in one place (the product list), so a price "
             "change updates every order line."),
    "2.8.55": dict(
        concept=("XLOOKUP", "=XLOOKUP(value, lookup_column, return_column, [if_not_found]) looks up in any direction and "
                 "has a built-in 'not found'."),
        about="15 staff with ID, name, department, grade and salary.",
        link="EMP-305 earns {a0}; Oluwaseun Yusuf is {a1} (XLOOKUP looked LEFT, which VLOOKUP cannot); a missing ID "
             "says '{a2}' instead of #N/A."),
    "2.8.56": dict(
        concept=("INDEX", "=INDEX(range, row, [column]) returns the value at a given position."),
        about="8 campaigns with spend, impressions, clicks, leads and sales.",
        link="The 3rd campaign is {a0}; row 5, column 6 holds {a1}. INDEX is the 'fetch' half of INDEX + MATCH."),
    "2.8.57": dict(
        concept=("MATCH", "=MATCH(value, range, 0) returns the POSITION of a value; 0 means exact match."),
        about="SuperMart's 8 stores with city, zone, opening year and floor area.",
        link="Garki is in position {a0}; INDEX + MATCH then fetches Ogui's floor area ({a1} m²). Together they do "
             "what XLOOKUP does, in older Excel too."),
    "2.8.58": dict(
        concept=("FILTER", "=FILTER(range, condition) returns every matching row and SPILLS them down."),
        about="40 loans with branch, sector, amount and status.",
        link="The defaulted loans spill as a live list; adding a second condition (Ikeja and above ₦5m) narrows it. If "
             "a status changes, the list updates by itself."),
    "2.8.59": dict(
        concept=("UNIQUE", "=UNIQUE(range) lists each different value once."),
        about="30 orders with store, category and payment method.",
        link="Four payment methods appear and {a1} stores sold. UNIQUE builds the row labels of a summary table "
             "automatically."),
    "2.8.60": dict(
        concept=("SORT", "=SORT(range, [column], [order]) returns a sorted copy; -1 = largest first."),
        about="10 farms with crop and yield.",
        link="The yields spill largest first and the farm IDs Z to A. The source stays in its original order."),
    "2.8.61": dict(
        concept=("SORTBY", "=SORTBY(range, by_range, order) sorts one column by another that you do not show."),
        about="10 staff with department and salary.",
        link="Names spill ranked by salary without displaying the salaries: useful for sharing a ranking without "
             "sharing pay."),
}

T29 = {
    "2.9.1": dict(
        concept=("M language", "the formula language behind Power Query. Every click writes a line of M."),
        link="You do not need to write M to use Power Query, but reading it shows exactly what a query does, which "
             "helps when a step behaves unexpectedly."),
    "2.9.2": dict(
        concept=("Case sensitivity", "M runs inside Power Query and is case-sensitive: Text.Upper works, text.upper is an "
                 "error, and 'Lagos' ≠ 'lagos'."),
        about="Three M expressions and what each returns.",
        link="Unlike Excel's COUNTIF, M treats 'Lagos' and 'lagos' as different values, so standardise case before "
             "grouping or merging in Power Query."),
    "2.9.3": dict(
        concept=("M syntax", "a query is let, then steps written name = expression separated by commas, then in and the "
                 "final step."),
        about="The skeleton of a query, line by line.",
        link="Every query in the Advanced Editor has this shape; recognising it makes any query readable."),
    "2.9.4": dict(
        concept=("M data types", "each column has a type: text, whole number (Int64.Type), decimal (number), date, "
                 "true/false (logical)."),
        link="A wrong type is the most common Power Query problem: a date left as text cannot be filtered by month."),
    "2.9.5": dict(
        concept=("Step chain", "each step in a let expression uses the result of the step before it."),
        about="Left: 15 admissions (tM). Right: the M code to paste into the Advanced Editor. It keeps stays longer than "
              "7 days.",
        link="The query returns the 2 stays over 7 days. Reading the code top to bottom is reading the cleaning recipe "
             "in order."),
    "2.9.6": dict(
        concept=("Formula bar (Power Query)", "shows and edits the M of the selected step."),
        link="Changing 7 to 5 in one step changes the result to 11 rows, without redoing any other step."),
    "2.9.7": dict(
        concept=("Advanced Editor", "shows the whole query as M; // starts a comment."),
        link="A comment like '// keep stays over a week' explains WHY a step exists to the next person."),
    "2.9.8": dict(
        concept=("M functions", "named Family.Action: Table.SelectRows, Text.Trim, List.Sum."),
        about="Three M expressions on the first five stays (7, 6, 6, 7, 7) and their results.",
        link="The family name tells you what the function works on (a table, a text, a list), so unknown functions "
             "can be guessed and searched."),
    "2.9.9": dict(
        concept=("Text, number and date functions in M", "the same ideas as Excel functions with different names."),
        about="Five M expressions, their results and the Excel function that does the same.",
        link="Text.Trim is TRIM, Text.Proper is PROPER: what you learnt in 2.8 carries straight over."),
    "2.9.10": dict(
        concept=("Table functions in M", "Table.* functions take a table and return a table (select rows, add a column, "
                 "group)."),
        about="Four Table.* expressions and what each does.",
        link="Most Applied Steps are Table.* functions: the ribbon is a friendly front end to these."),
    "2.9.11": dict(
        concept=("Custom column with if … then … else", "M's IF: if [LOS] > 7 then \"Long\" else \"Short\"."),
        about="Left: 15 admissions (tLOSm). Right: the custom column formula.",
        link="The new Stay column labels 2 stays Long and 13 Short, and the rule repeats on every refresh."),
}

T210 = {
    "2.10.1": dict(
        concept=("PivotTable", "a tool that turns a long raw table into a short summary by dragging fields, with no "
                 "formulas. It is the fastest way from DATA to INFORMATION."),
        about="Left: 80 raw orders (tSales). Right: the summary a PivotTable gives with Zone in Rows and Sales in Values. "
              "Topics 2.10.2-2.10.18 all use tSales.",
        link="80 rows become 5 lines. The SUMIF check ({a0} for South-West) proves the summary matches the raw data, "
             "and the grand total is {a1}. Nothing was lost; it was organised."),
    "2.10.2": dict(
        concept=("Why PivotTables matter", "the question can change by dragging a field, instead of rewriting formulas."),
        link="Sales by store, then by category, in seconds from the same 80 orders: analysts use PivotTables to explore "
             "before they decide what to report."),
    "2.10.3": dict(
        concept=("PivotTable data requirements", "a tidy source: one header row, no blank rows or columns, one value per "
                 "cell (the laws of 1.9)."),
        link="Because tSales is a tidy table, Excel selects it whole and new orders join on refresh."),
    "2.10.4": dict(
        concept=[("Filters", "a whole-report filter (e.g. Zone)."), ("Columns", "categories across the top."),
                 ("Rows", "categories down the side."), ("Values", "the numbers to summarise (e.g. Sum of Sales).")],
        link="Store in Rows, Category in Columns, Sales in Values = a store × category grid. Every PivotTable is these four "
             "areas."),
    "2.10.5": dict(
        concept=("Creating a PivotTable", "Insert > PivotTable > New Worksheet, then drag fields into the areas."),
        link="Two drags (Store to Rows, Sales to Values) give sales per store: the most common first PivotTable."),
    "2.10.6": dict(
        concept=("Data source", "a PivotTable can read a range, a table or the Data Model. Use a TABLE so new rows are "
                 "included on refresh."),
        link="The source shows 'tSales', not $A$1:$I$81. Ticking 'Add to Data Model' also unlocks Distinct Count "
             "(Week 3)."),
    "2.10.7": dict(
        concept=("Rows area", "lists each item down the side; a second field nests under the first."),
        link="Zone then Store gives zones with their stores indented: a hierarchy readers understand at a glance."),
    "2.10.8": dict(
        concept=("Columns area", "splits each row across the top by another field."),
        link="8 stores × 4 categories in one grid: comparisons in two directions at once."),
    "2.10.9": dict(
        concept=("Aggregation", "how Values are summarised: Sum, Count, Average, Max, Min (Value Field Settings)."),
        link="Average of Sales gives the average order value per store; Count gives the number of orders. Same field, "
             "different question."),
    "2.10.10": dict(
        concept=("Report filter", "the Filters area filters the whole PivotTable at once."),
        link="Choosing Electronics shows only Electronics sales per store: one report, many views."),
    "2.10.11": dict(
        concept=("Date grouping", "a PivotTable groups dates into months, quarters and years."),
        link="80 order dates become a few month rows: a trend appears without any date formulas."),
    "2.10.12": dict(
        concept=("Number and text grouping", "group numbers into bands (Qty 1-2, 3-4…) or chosen text items into a "
                 "group."),
        link="Grouping Ikeja and Lekki into one item gives a 'Lagos' total without changing the data."),
    "2.10.13": dict(
        concept=("Sum vs Count trap", "if a number column has a blank or text cell, the PivotTable uses COUNT instead of "
                 "SUM. Always read the Values label."),
        about="12 hotel bookings (tTrap). Revenue has two blanks and one 'n/a'.",
        link="The correct total is {a0}, but the PivotTable first shows 'Count of Revenue = 10'. A count presented as "
             "money is a serious reporting error; fix the label in Value Field Settings."),
    "2.10.14": dict(
        concept=("Show Values As", "shows each value as a % of the total, a difference from another item, a running "
                 "total and more."),
        link="Each store's share of total sales appears without a formula, which answers 'who matters most?' directly."),
    "2.10.15": dict(
        concept=("PivotTable number format", "set through Value Field Settings > Number Format so it survives refresh."),
        link="Formatting the cells directly is lost when the PivotTable refreshes; the field format stays."),
    "2.10.16": dict(
        concept=("Sort and Top N in a PivotTable", "sort by value; a Top 10 filter keeps the N biggest items."),
        link="Lekki, Bodija, Ogui come first, and Top 3 hides the rest: the shortlist management asked for."),
    "2.10.17": dict(
        concept=("Refresh", "a PivotTable does NOT update by itself when its data changes; Refresh (Alt+F5) recalculates "
                 "it."),
        about="10 petrol prices (tRef) to build a PivotTable from, then change.",
        link="After changing a price the PivotTable still shows the old average until you refresh. Always refresh "
             "before reporting."),
    "2.10.18": dict(
        concept=[("Slicer", "clickable filter buttons for a field."), ("Timeline", "a slider that filters dates.")],
        link="Clicking South-West shows its three stores and total; a Timeline isolates March. Slicers make a "
             "PivotTable usable by people who never touch the Field List."),
}

T211 = {
    "2.11.1": dict(
        concept=("PivotChart", "a chart drawn from a PivotTable; it changes when the PivotTable changes."),
        link="Filter or rearrange the PivotTable and the chart follows, so the picture always matches the numbers."),
    "2.11.2": dict(
        concept=("Why PivotCharts", "filter the chart with its field buttons instead of re-selecting data."),
        about="50 Atlantic Pearl bookings (tBookingsPC). Topics 2.11.4-2.11.10 use this table.",
        link="One click builds a column per room type; filtering by channel redraws it at once."),
    "2.11.3": dict(
        concept=("Normal chart vs PivotChart", "a normal chart points at fixed cells; a PivotChart follows its "
                 "PivotTable when you filter or refresh."),
        about="Revenue by room type typed from a PivotTable into fixed cells, with a normal chart drawn from them.",
        link="If a booking changes, this chart stays wrong until someone retypes the cells. A PivotChart would update on "
             "refresh."),
    "2.11.4": dict(
        concept=("Creating a PivotChart", "Insert > PivotChart builds the PivotTable and the chart together."),
        link="Channel on the axis and Revenue in values shows which channel earns most: a question answered as a "
             "picture."),
    "2.11.5": dict(
        concept=("PivotChart interface", "field buttons on the chart, the PivotChart Analyze tab and the Field List."),
        link="Hide the field buttons before sharing; keep them while exploring."),
    "2.11.6": dict(
        concept=("PivotChart fields", "Axis = PivotTable Rows; Legend = PivotTable Columns."),
        link="RoomType on the axis and Channel in the legend gives clustered columns: two dimensions in one chart."),
    "2.11.7": dict(
        concept=("Two-way sync", "filter the chart and the PivotTable follows, and vice versa."),
        link="Table and chart can never disagree, which removes a common reporting error."),
    "2.11.8": dict(
        concept=("Chart formatting", "a title that states the finding, data labels, and less clutter."),
        link="'Executive rooms earn the most' tells the reader the message; 'Sum of Revenue' makes them work it out."),
    "2.11.9": dict(
        concept=("Chart type", "bar for long labels, column for comparisons, pie only for parts of one whole."),
        link="The same numbers as a bar chart read more easily; as a pie they show each room type's share."),
    "2.11.10": dict(
        concept=("Sorting a PivotChart", "sort the PivotTable and the chart re-orders with it."),
        link="Largest first puts the most important bar where the eye starts."),
    "2.11.11": dict(
        concept=("PivotChart in practice", "the same few steps work on any dataset."),
        about="40 admissions (tWardPc) with ward, diagnosis, stay and bill.",
        link="Average stay by ward as a chart makes Mahogany's long stays obvious (the same finding as 1.1.5), now "
             "refreshable."),
}
