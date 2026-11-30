"""Week 3 explanation text: CONCEPT (term + meaning), THE DATA (what the table is and why it is there) and the
CONCLUSION / IN PRACTICE line that links the result back to the concept. {aN} = calculated answer of task N."""

T31 = {
    "3.1.1": dict(
        concept=("Database", "an organised store of data kept in several LINKED tables, built to answer questions "
                 "about them reliably."),
        about="Two of the four tables in SuperMart's online shop database: customers (12 rows) and orders (30 rows). "
              "They are linked by customer_id.",
        link="Each order carries only a customer_id; the customer's name and city live once in customers. The link "
             "between the tables is what makes it a database rather than two lists."),
    "3.1.2": dict(
        concept=[("Table", "holds one kind of thing (customers)."), ("Row / record", "one item (one customer)."),
                 ("Field / column", "one fact about every item (city).")],
        about="The customers table: one row per customer, five fields.",
        link="{a0} records × {a1} fields. The same vocabulary as Week 1's datasets, now used for database tables."),
    "3.1.3": dict(
        concept=("Primary key", "a field whose value is unique and never blank, so it identifies exactly one row."),
        about="The customers table again.",
        link="customer_id unique? {a0}. city unique? {a1}: several customers share a city. Only a unique field can be "
             "a key, otherwise a lookup could return the wrong customer."),
    "3.1.4": dict(
        concept=("Foreign key", "a field in one table that points to the primary key of another (orders.customer_id → "
                 "customers.customer_id). Every value must exist on the other side."),
        about="Left: 30 orders with their customer_id. Right: the 12 customers.",
        link="The first order's customer exists ({a0}); {a1} orders point to a missing customer; {a2} customers have "
             "not ordered yet. A broken foreign key would mean sales with no known customer."),
    "3.1.5": dict(
        concept=[("Flat file", "one big table where details are copied onto every row."),
                 ("Relational design", "each fact stored once in its own table and linked by keys.")],
        about="The 30 orders as a flat file: the customer's name, city and segment copied onto every order.",
        link="'Chinedu Etim' is typed {a0} times and the file holds {a1} customer cells. Every copy is a chance for a "
             "typo and a place that must be updated if he moves."),
    "3.1.6": dict(
        concept=("Why relational", "change once, correct everywhere: each fact has one home."),
        link="If Chinedu Etim moves city, edit ONE customers row; every order shows the new city through the link. In "
             "the flat file you would edit 10 rows and probably miss one."),
    "3.1.7": dict(
        concept=("Growth", "flat files grow wide and repetitive; related tables stay small because details are not "
                 "repeated."),
        about="Customer cells needed at 30 orders and at 60,000 orders, flat vs relational.",
        link="At 60,000 orders the relational design saves {a0} cells. The bigger the data, the bigger the saving and "
             "the fewer the inconsistencies."),
    "3.1.8": dict(
        concept=[("Fact table", "records events with numbers (orders: qty, sales)."),
                 ("Lookup / dimension tables", "describe the things in the events (customers, products, stores).")],
        about="The four shop tables: rows, key and which table each links to.",
        link="orders sits in the middle and links out to the three lookups. Every analysis starts from the fact table "
             "and pulls descriptions from the lookups."),
    "3.1.9": dict(
        concept=("Database data types", "SQLite uses TEXT, INTEGER and REAL. Dates are usually TEXT in yyyy-mm-dd form."),
        about="Five fields from the shop database with their type and an example.",
        link="Because dates are stored as ISO text, they sort correctly; this is the same rule as 1.9.7."),
    "3.1.10": dict(
        concept=("View", "a saved query that behaves like a table but stores no data of its own."),
        about="The SQL of a view that lists orders from Lagos customers.",
        link="Running it returns 17 orders. Save it as a view and anyone can use 'Lagos orders' without knowing the "
             "join behind it."),
    "3.1.11": dict(
        concept=[("Recording design (OLTP)", "many small tables built for typing data in quickly and safely."),
                 ("Star schema", "one fact table surrounded by dimension tables, built for analysis.")],
        about="A side-by-side comparison of the two designs.",
        link="Systems record in OLTP form; analysts reshape into a star for PivotTables and dashboards (Week 3's Data "
             "Model)."),
}

T32 = {
    "3.2.1": dict(
        concept=("SQL", "Structured Query Language: asks a database a question. SELECT which columns, FROM which table, "
                 "WHERE which rows."),
        link="'Show Lagos orders over ₦200,000' becomes one sentence of SQL that any database understands."),
    "3.2.2": dict(
        concept=[("SQLite", "a complete database stored in one file."),
                 ("DB Browser for SQLite", "the free point-and-click tool used in this course.")],
        about="The setup script that creates shop.db: four tables and their rows.",
        link="After running it, shop.db holds customers (12), products (12), stores (8) and orders (30): the database "
             "every SQL topic uses."),
    "3.2.3": dict(
        concept=("Query tools", "DB Browser (point and click), the sqlite3 command line, or Excel through ODBC."),
        link="All three send the same SQL to the same file; choose by convenience."),
    "3.2.4": dict(
        concept=("Database structure", "the list of tables, their columns and data types."),
        link="Checking the structure first tells you the exact column names to type in a query."),
    "3.2.5": dict(
        concept=("Browse before you query", "look at the actual rows to see what the values look like."),
        link="Seeing that order_date is '2025-01-02' text tells you how to write a date filter."),
    "3.2.6": dict(
        concept=("SELECT … FROM", "picks columns from a table."),
        about="A two-line query.",
        link="It returns all 30 orders but only the chosen columns: you decide what comes back."),
    "3.2.7": dict(
        concept=("WHERE", "keeps only the rows that pass a test. Text goes in 'single quotes'."),
        about="A query with a WHERE condition.",
        link="Only 2 rows pass. WHERE is SQL's filter, like the filter button in Excel."),
    "3.2.8": dict(
        concept=("AND, OR, NOT", "combine conditions: both true, either true, or the opposite."),
        about="A query combining conditions.",
        link="12 rows meet the combined test. Brackets around OR conditions avoid surprises, as in Excel's BODMAS."),
    "3.2.9": dict(
        concept=("ORDER BY", "sorts the result: ASC smallest first, DESC largest first."),
        about="A query sorted by sales, largest first.",
        link="The biggest order (₦1,404,000) is on top: sorting is how you find the extremes."),
    "3.2.10": dict(
        concept=("LIMIT", "keeps the first n rows; with ORDER BY it gives a top-N list."),
        about="A top-5 query.",
        link="5 rows: the five largest orders. ORDER BY + LIMIT is SQL's LARGE."),
    "3.2.11": dict(
        concept=("GROUP BY", "one result row per group, with SUM, COUNT or AVG: SQL's summary (DATA → INFORMATION)."),
        about="Left: the GROUP BY query. Right: the same 30 orders in Excel, to check one group.",
        link="SQL returns one row per store. The Excel twin gives ST01 = {a0} from {a1} orders, the same as the query: "
             "GROUP BY is SUMIF for every group at once."),
    "3.2.12": dict(
        concept=("JOIN … ON", "matches rows of two tables on a key, so one result shows columns from both."),
        about="A query joining orders to customers on customer_id.",
        link="Each order now shows the customer's name and city: the foreign key from 3.1.4 at work."),
    "3.2.13": dict(
        concept=("DISTINCT", "keeps one copy of each different row."),
        about="A query listing the customers who have ordered.",
        link="9 customers have ordered (C005, C008, C012 never did): DISTINCT turns 30 order rows into a customer list."),
    "3.2.14": dict(
        concept=("Clause order", "SELECT, FROM, JOIN, WHERE, GROUP BY, ORDER BY, LIMIT: always in this order, one per "
                 "line."),
        about="A six-line query that joins, groups, sorts and limits.",
        link="It returns sales by customer city with Lagos first. Writing one clause per line makes long queries easy "
             "to read and fix."),
    "3.2.15": dict(
        concept=("SQL then Excel", "let SQL do the heavy filtering and grouping, then finish the analysis and charts in "
                 "Excel."),
        about="The result of a store-total query pasted into Excel (8 stores).",
        link="The top store has {a0} of all sales. SQL got the numbers out; Excel turns them into a share and a chart."),
}

T33 = {
    "3.3.1": dict(
        concept=("ODBC", "Open Database Connectivity: a standard 'plug' that lets Excel talk to any database."),
        link="With ODBC, Excel can refresh straight from the database instead of importing exported files."),
    "3.3.2": dict(
        concept=("ODBC driver", "the piece of software for one database type; 64-bit Excel needs the 64-bit driver."),
        link="Seeing 'SQLite3 ODBC Driver' in the list confirms the plug is installed before you try to connect."),
    "3.3.3": dict(
        concept=("DSN (data source name)", "a saved connection (driver + file or server) that Excel can reuse."),
        link="Create the 'shop' DSN once; every workbook can then connect with From ODBC > shop."),
    "3.3.4": dict(
        concept=("Credentials", "user names and passwords for server databases. They are stored by Excel's Data Source "
                 "Settings, never in the SQL or the workbook."),
        link="A password typed into a query travels with every copy of the file; one in Data Source Settings stays on "
             "your machine."),
    "3.3.5": dict(
        concept=("Whole table vs SQL", "import everything, or send SQL so only what you need comes back."),
        about="A query that returns store totals instead of all orders.",
        link="8 rows instead of 30. On a database with millions of rows, sending SQL is the difference between seconds "
             "and a frozen laptop."),
    "3.3.6": dict(
        concept=("Refreshing a database query", "Refresh All re-runs the query and pulls in new rows."),
        about="An INSERT statement that adds one order to the database.",
        link="After the INSERT and a refresh, Excel shows SM-1031 with no re-import: the report follows the database."),
    "3.3.7": dict(
        concept=("ODBC troubleshooting", "most errors are a missing or wrong-bit driver, a wrong file path, or a locked "
                 "file."),
        about="Three common messages, their usual cause and the fix.",
        link="Read the message, match it to the table, apply the fix: no guesswork."),
    "3.3.8": dict(
        concept=("CSV export route", "no driver? Export the table to CSV and import it with From Text/CSV."),
        link="It works anywhere, but it is a snapshot: re-export to update, unlike an ODBC connection."),
    "3.3.9": dict(
        concept=("Imported data is Excel data", "once loaded, a database table is a normal Excel table for formulas and "
                 "PivotTables."),
        about="The 30 orders loaded from the database as the table tOrdersOdbc.",
        link="ST01 sold {a0}, customer C001 placed {a1} orders and {a2} orders were returned. Everything from Weeks 1-2 "
             "applies to database data."),
}

T34 = {
    "3.4.1": dict(
        concept=[("Merge", "adds COLUMNS from another table by matching a key (like a lookup)."),
                 ("Append", "adds ROWS by stacking tables with the same columns.")],
        about="A side-by-side comparison of the two operations.",
        link="Ask: do I need more facts about each row (merge) or more rows of the same facts (append)?"),
    "3.4.2": dict(
        concept=("Inner join", "keeps only the rows that match on BOTH sides."),
        about="Left: 12 orders. Right: 12 customers. Two orders point to customers that do not exist (C099, C077).",
        link="The result has 10 rows: the two orders with unknown customers vanish silently. Inner joins can hide "
             "sales, so always compare row counts before and after."),
    "3.4.3": dict(
        concept=("Left outer join", "keeps ALL rows of the first table and fills blanks where there is no match."),
        about="The same orders and customers.",
        link="All 12 orders stay; the two without a customer show blanks. No sale is lost, and the blanks show what to "
             "fix."),
    "3.4.4": dict(
        concept=("Full outer join", "keeps everything from both sides, matched where possible."),
        about="The same orders and customers.",
        link="16 rows: matched orders, orders with no customer and customers with no order. Useful for a complete "
             "reconciliation."),
    "3.4.5": dict(
        concept=("Left anti join", "keeps only the rows of the first table that have NO match: the problem rows."),
        about="The same orders and customers.",
        link="Exactly 2 rows (C099 and C077): a ready-made list of orders to investigate."),
    "3.4.6": dict(
        concept=[("Expand", "one row per match after a merge (customers × their orders)."),
                 ("Aggregate", "one number per row of the first table (e.g. each customer's total sales).")],
        about="Left: 12 customers. Right: all 30 orders.",
        link="Aggregating gives 12 rows, one per customer, with C005 null because they never ordered: a customer "
             "summary straight from the merge."),
    "3.4.7": dict(
        concept=("Cartesian product trap", "if the lookup key is NOT unique, a merge multiplies rows and inflates "
                 "totals."),
        about="Left: 10 orders. Right: a customer list where C002 appears twice (an old record never deleted).",
        link="The true total is {a0}, but C002 appears {a1} times, so its order is duplicated by the merge and sales "
             "look bigger. Check the key is unique (3.1.3) before every merge."),
    "3.4.8": dict(
        concept=("Append two tables", "stacks tables with the same columns into one longer table."),
        about="January and February order extracts, 8 rows each, same columns.",
        link="16 rows, January first: two months analysed as one period."),
    "3.4.9": dict(
        concept=("Append three or more", "Append > Three or more tables, or From Folder for many files."),
        about="Three monthly extracts (Jan, Feb, Mar), 8 orders each.",
        link="24 rows totalling ₦4,311,350: a quarter built from three months in one step."),
    "3.4.10": dict(
        concept=("Clean keys before merging", "Power Query matches keys exactly: ' c003' ≠ 'C003'. Trim and uppercase "
                 "both sides first."),
        about="Left: 8 orders with messy customer_id keys. Right: the 12 customers.",
        link="Only {a0} of 8 keys are already clean, so only 4 orders find a name. After cleaning ('{a1}'), all 8 "
             "match."),
}

T35 = {
    "3.5.1": dict(
        concept=("Excel Data Model", "a small database inside the workbook: several tables linked by relationships, "
                 "used by PivotTables."),
        about="Left: the fact table of 30 orders (fSales). Right: the store dimension (dStore).",
        link="Both tables go into the model. A PivotTable can then show sales by zone without copying the zone into "
             "every order."),
    "3.5.2": dict(
        concept=[("Relationship", "a link between a key in one table and the same key in another."),
                 ("Cardinality", "one-to-many: one store (unique in dStore) has many sales (in fSales).")],
        about="Left: 30 sales with store_id. Right: 8 stores.",
        link="store_id is unique on the 'one' side ({a0}) and ST01 has {a1} rows on the 'many' side. The relationship "
             "runs from the unique side to the repeating side."),
    "3.5.3": dict(
        concept=("Fact table", "events with numbers, one row per event; long and thin, mostly keys and numbers."),
        about="30 orders: keys (store, product) and numbers (qty, sales).",
        link="Totals come from the fact table: {a0} sales and {a1} units. Descriptions come from the dimensions."),
    "3.5.4": dict(
        concept=("Dimension table", "descriptions of things (store name, zone, product category); short and wide, used "
                 "to slice the facts."),
        about="Two dimensions: 8 stores and 12 products.",
        link="Every column here can become a PivotTable row or slicer: zone, city, category. The facts provide the "
             "numbers; the dimensions provide the questions."),
    "3.5.5": dict(
        concept=("Date table", "one row per day with no gaps, plus Year and Month columns, so time can be sliced "
                 "reliably."),
        about="A start date and a number of days, used to build the date list with SEQUENCE.",
        link="SEQUENCE spills one row per day from the start; the first month is {a1}. A complete calendar means months "
             "with no sales still appear (as zero) instead of disappearing."),
    "3.5.6": dict(
        concept=("Model housekeeping", "hide key columns from users; sort Month by month number."),
        link="Users see Jan, Feb, Mar in order and no confusing ID fields: the model is easier to use."),
    "3.5.7": dict(
        concept=("Relationships vs VLOOKUP", "VLOOKUP copies a value into every fact row; a relationship stores it once "
                 "per dimension row."),
        about="Left: 30 sales. Right: 8 stores with their zone.",
        link="VLOOKUP gives row 1 '{a0}' but adds {a1} extra cells; the relationship keeps 8. On 100,000 rows the "
             "difference is file size and speed."),
}

T36 = {
    "3.6.1": dict(
        concept=("Power Pivot", "the window for managing the Data Model: tables, relationships and the date table."),
        link="PivotTables use the model; Power Pivot is where you look after it."),
    "3.6.2": dict(
        concept=("Add-in", "an optional part of Excel switched on once (File > Options > Add-ins)."),
        link="Once ticked, the Power Pivot tab stays on the ribbon."),
    "3.6.3": dict(
        concept=("Adding a table to the model", "Power Pivot > Add to Data Model loads a table into the model."),
        about="tSalesDM: 144 orders over two half-years (Jan-Jun 2024 and Jan-Jun 2025). All 3.6 topics use it.",
        link="144 rows load into Power Pivot. A two-year table lets later topics compare years."),
    "3.6.4": dict(
        concept=("PivotTable from the Data Model", "Insert > PivotTable > From Data Model uses the model instead of one "
                 "range."),
        link="Sales per store for both years appear from the model: the same skills as 2.10 on a bigger source."),
    "3.6.5": dict(
        concept=("Fields from related tables", "with a relationship, Rows can come from a dimension and Values from the "
                 "fact."),
        about="Left: 30 sales with store_id. Right: 8 stores with zone.",
        link="Zone (from the stores) in Rows and sales (from the orders) in Values give sales per zone, with no VLOOKUP "
             "column anywhere."),
    "3.6.6": dict(
        concept=("Custom column (helper)", "adds a calculated column in Power Query, e.g. Year = Date.Year([date])."),
        link="Row 1 is {a0}; a Year column lets the PivotTable split 2024 from 2025."),
    "3.6.7": dict(
        concept=("Flag column", "a conditional column that labels rows, e.g. 'Net' or 'Not net' for returned orders."),
        link="Order SM-0113 is '{a0}'. 12 orders are returned, and the flag lets every report exclude them in one "
             "click."),
    "3.6.8": dict(
        concept=("Net sales", "sales after removing returned orders."),
        link="Net sales are {a0}. Reporting gross sales would overstate revenue by the value of the returns."),
    "3.6.9": dict(
        concept=("Summarise Values By", "the same field can be shown as Sum, Count and Average side by side."),
        link="Each store gets total sales, number of orders and average order value: three KPIs from one field."),
    "3.6.10": dict(
        concept=("Distinct count", "counts each different value once (needs the Data Model)."),
        link="{a0} different customers placed {a1} orders. Count answers 'how many orders?'; Distinct Count answers "
             "'how many customers?'"),
    "3.6.11": dict(
        concept=("% of Grand Total", "shows each item as a share of the total."),
        link="South-West holds over half of 2025 sales: the share view shows dependence on one zone at a glance."),
    "3.6.12": dict(
        concept=("Ratios beside a PivotTable", "use normal formulas next to the PivotTable result for KPIs it does not "
                 "give."),
        about="The 2025 PivotTable result by store: sales and orders.",
        link="Bodija's average order is {a0} and Garki holds {a1} of sales. Simple formulas finish what the PivotTable "
             "started."),
    "3.6.13": dict(
        concept=("Bands", "turn a number into a category (Small, Medium, Large) with a conditional column."),
        link="Row 1 is '{a0}'; across all orders: 43 Small, 52 Medium, 49 Large. Bands make a long list of amounts "
             "easy to compare."),
    "3.6.14": dict(
        concept=("Group By (Power Query)", "summarises before loading: one row per group."),
        link="144 orders become 8 rows, one per store: the model loads information instead of raw rows when that is "
             "all a report needs."),
    "3.6.15": dict(
        concept=("Year × month layout", "Year in Columns and Month in Rows (sorted from the date table) compares the "
                 "same month across years."),
        link="January 2024 vs January 2025 sit side by side: ₦2,841,875 vs ₦4,354,400. The layout answers 'are we "
             "doing better than last year?'"),
    "3.6.16": dict(
        concept=("Year to date (YTD)", "a running total from the start of the year; in a PivotTable, Show Values As > "
                 "Running Total In."),
        about="The 3.6.15 PivotTable result: monthly sales, 2024 and 2025.",
        link="YTD 2025 reaches {a0} by February and {a1} by June. YTD shows progress towards an annual target month "
             "by month."),
    "3.6.17": dict(
        concept=("Growth on last year", "% Difference From the previous year: (this year − last year) ÷ last year."),
        about="The same monthly sales, 2024 and 2025.",
        link="January grew {a0} and the half-year grew {a1}. Growth is how a manager reads 'better or worse than last "
             "year?'"),
    "3.6.18": dict(
        concept=("% of Column Total", "each item's share inside its own column (here each zone's share within each "
                 "year)."),
        about="Sales by zone for 2024 and 2025.",
        link="North-Central's share rose from {a1} to {a0}. Share can rise or fall even when sales grow, so it tells a "
             "different story from growth."),
    "3.6.19": dict(
        concept=("Value field name and format", "a clear custom name and a number format set in Value Field Settings."),
        link="'Sales (₦)' with ₦ formatting survives refresh and needs no explanation in a report."),
    "3.6.20": dict(
        concept=("Retail KPIs", "sales, orders, average order value (AOV) and return rate."),
        link="{a0} from {a1} orders, AOV {a2}, return rate {a3}. Four numbers summarise 144 rows for a manager."),
    "3.6.21": dict(
        concept=("Hospital KPIs", "ALOS = bed-days ÷ discharges; readmission rate = readmitted ÷ discharges."),
        about="40 Mercyland discharges with ward, diagnosis, stay and readmission flag.",
        link="ALOS {a0:dec1} days and readmission {a1}. Same calculations as Week 1, now as KPIs for a dashboard."),
    "3.6.22": dict(
        concept=("University KPIs", "pass rate (score ≥ 50) and average score."),
        about="30 Kingsway students with faculty, level, total and grade.",
        link="Pass rate {a0}, average {a1:dec1}. A dashboard would show these per faculty to compare departments."),
    "3.6.23": dict(
        concept=("Checking a PivotTable", "tie the Grand Total back to the source with SUM before reporting."),
        link="The source totals {a0}, the stale PivotTable is {a1} short because it was not refreshed after 3 orders "
             "were added. Refresh, re-check, then report."),
    "3.6.24": dict(
        concept=("Quick reference", "where each PivotTable and Power Query feature lives."),
        about="Five common needs and the menu path for each.",
        link="Keep it beside you while building; after a few uses the paths become habit."),
}

T37 = {
    "3.7.1": dict(
        concept=("Effective chart", "one message, the right chart type, a title that states the finding and nothing "
                 "that distracts."),
        about="SuperMart sales by zone, Jan-Jun 2025: a 5-line summary of the 80 orders. Topics 3.7.2-3.7.15 reuse "
              "summaries like this one.",
        link="The title 'South-West sells the most' tells the reader what to see before they look. A chart without a "
             "message is decoration."),
    "3.7.2": dict(
        concept=("Chart anatomy", "chart area, plot area, axes, gridlines, legend, data labels and title."),
        about="The same zone summary and chart.",
        link="Format > Current Selection lists every part by name, so you can select exactly the part you want to "
             "change."),
    "3.7.3": dict(
        concept=[("Chart area", "the whole box, including title and legend."),
                 ("Plot area", "the inner box where the bars are drawn.")],
        about="The same zone summary and chart.",
        link="Resize the plot area to give long labels room without shrinking the whole chart."),
    "3.7.4": dict(
        concept=[("Category axis", "the labels (zones)."), ("Value axis", "the numbers; for columns and bars it must "
                  "start at 0.")],
        about="The same zone summary and chart.",
        link="A value axis that starts above 0 makes small differences look huge. Starting at 0 keeps the comparison "
             "honest."),
    "3.7.5": dict(
        concept=("Gridlines and tick marks", "reading aids. Keep them light, or delete them when data labels show the "
                 "numbers."),
        about="The same zone summary and chart.",
        link="Fewer lines, clearer message: remove anything that does not help the reader."),
    "3.7.6": dict(
        concept=("Legend", "the key that names each series. Needed only with two or more series."),
        about="Monthly sales for 2024 and 2025 (two series), so the legend is needed.",
        link="With two years the legend tells the colours apart; with one series it would only repeat the title, so "
             "delete it there."),
    "3.7.7": dict(
        concept=[("Data labels", "the number printed on each bar."),
                 ("Data table", "a grid of values under the chart (rarely needed).")],
        about="The same zone summary and chart.",
        link="Labels let the reader quote exact figures without a table beside the chart."),
    "3.7.8": dict(
        concept=[("Title", "the finding."), ("Subtitle", "what and when."),
                 ("Annotation", "a label on the one point that matters.")],
        about="Monthly sales, Jan-Jun 2025.",
        link="Labelling only January (₦4,354,400) points the eye at the message instead of at six equal labels."),
    "3.7.9": dict(
        concept=("Choosing a chart", "pick the chart from the question: compare, trend, share, relationship, "
                 "distribution."),
        about="Six questions and the chart that answers each.",
        link="Start from the question, not from the chart gallery; the rest of 3.7 follows this table."),
    "3.7.10": dict(
        concept=("Column chart", "vertical bars to compare a few items."),
        about="Sales by zone (5 items).",
        link="Five columns make South-West's lead obvious: the default chart for comparing categories."),
    "3.7.11": dict(
        concept=("Bar chart", "horizontal bars; best for long labels or many items, sorted largest at the top."),
        about="Sales by product (12 products with long names).",
        link="Sorted bars put the leaders (laptop and Android phone) at the top where reading starts."),
    "3.7.12": dict(
        concept=("Line chart", "shows change over time; the slope is the message."),
        about="Monthly sales, Jan-Jun 2025.",
        link="The dip in March stands out at once; a table of six numbers would hide it."),
    "3.7.13": dict(
        concept=("Area chart", "a filled line chart that emphasises volume over time."),
        about="Monthly sales, Jan-Jun 2025.",
        link="Use it when the size of the total matters more than exact month-to-month changes."),
    "3.7.14": dict(
        concept=("Pie chart", "parts of ONE whole; five slices or fewer."),
        about="Sales by zone (5 zones).",
        link="South-West is {a0} of sales, more than all other zones together: exactly the kind of message a pie "
             "shows well."),
    "3.7.15": dict(
        concept=("Doughnut chart", "a pie with a hole, where the total can sit in the middle."),
        about="Sales by zone.",
        link="The centre label shows the total ({a0}), so the reader gets the whole and the parts in one picture."),
    "3.7.16": dict(
        concept=("Scatter chart", "two numbers per item, one on each axis, to see whether one rises with the other."),
        about="Eight marketing campaigns: spend and sales.",
        link="The points rise together and CORREL gives r = {a0:dec2}: campaigns that spend more tend to sell more. "
             "Correlation is not proof of cause (Week 4)."),
    "3.7.17": dict(
        concept=("Combo chart with secondary axis", "two series with different scales: columns on the left axis, a line "
                 "on the right."),
        about="Monthly sales (₦) and gross margin (%).",
        link="Sales in naira and margin in % cannot share one axis; the secondary axis lets both be read correctly."),
    "3.7.18": dict(
        concept=("Waterfall chart", "shows how a starting value moves to an end value through ups and downs."),
        about="Jan-Jun 2025 revenue, then each cost, down to profit.",
        link="The bars walk from revenue to a profit of {a0}, showing which cost takes the biggest bite."),
    "3.7.19": dict(
        concept=("Funnel chart", "stages that get smaller, e.g. visitors → product views → cart → checkout → paid."),
        about="SuperMart Online visitors at each stage, March 2025.",
        link="Only {a0} of visitors pay, and {a1} of carts become payments. The funnel shows where people drop out."),
    "3.7.20": dict(
        concept=("Treemap chart", "nested rectangles sized by value: items inside groups."),
        about="Sales for 8 stores grouped by zone.",
        link="South-West is the biggest block; each store's box shows its weight inside its zone."),
    "3.7.21": dict(
        concept=("Histogram", "shows how values are spread: a count of values in each bin."),
        about="Total marks of 50 students.",
        link="{a0} students scored 51-60, the tallest bar (Excel bins include their right edge). The histogram shows the shape of results, which an average "
             "alone cannot."),
    "3.7.22": dict(
        concept=("Box and whisker chart", "median, quartiles and outliers in one picture."),
        about="Length of stay for 60 patients.",
        link="Median {a0:dec0} days, middle half between {a1:dec0} and {a2:dec0} days, and dots for the few very long "
             "stays. The chart shows typical AND unusual at once."),
    "3.7.23": dict(
        concept=("Sparklines", "tiny charts inside single cells, one per row."),
        about="Monthly sales for 8 stores, January to June, with an empty Trend column for the sparklines.",
        link="One glance down the Trend column shows that only 2 of 8 stores ended June higher than January: a "
             "pattern the 48 numbers hide."),
}

T38 = {
    "3.8.1": dict(
        concept=("Dashboard", "one screen that answers a few key questions at a glance and lets the user filter."),
        link="If a manager needs more than a minute to find the answer, it is a report, not a dashboard."),
    "3.8.2": dict(
        concept=("Design principles", "most important top-left, few colours, the same scale for things compared, no "
                 "3-D."),
        about="Three do's and don'ts.",
        link="Each rule removes something that slows the reader down."),
    "3.8.3": dict(
        concept=("Planning", "write down the audience, their questions and the decisions they make before building."),
        about="Three audiences with their question and decision.",
        link="Every chart on the dashboard must answer one of these questions; anything else is cut."),
    "3.8.4": dict(
        concept=("Grid layout", "KPI cards on top, charts in the middle, detail at the bottom, aligned to a cell grid."),
        link="Holding Alt snaps charts to cells, so everything lines up and stays aligned when columns change."),
    "3.8.5": dict(
        concept=("Colour system", "grey for context, one brand colour for the data, red/green only for bad/good."),
        about="Four uses of colour with their hex codes.",
        link="When red always means 'below target', readers learn the code once and read every chart faster."),
    "3.8.6": dict(
        concept=("Typography hierarchy", "title 18, KPI number 24 bold, labels 10 grey; at most 2 fonts."),
        link="Size tells the reader what to read first: the big number, then its label."),
    "3.8.7": dict(
        concept=("KPI card", "a big number + a label + a comparison (vs target or last period)."),
        about="Monthly sales, orders and target, Jan-Jun 2025.",
        link="The card reads '{a2}', {a1} against target. Number, label and comparison: the reader knows the value "
             "and whether it is good."),
    "3.8.8": dict(
        concept=("Chart per KPI", "trend → line; against target → columns with a target line; share → doughnut."),
        about="The same monthly sales and target.",
        link="The chart shows which months missed target. Matching the chart to the KPI's question makes the answer "
             "visible."),
    "3.8.9": dict(
        concept=("Slicer", "clickable filter buttons for a table or PivotTable."),
        about="24 orders (tSlice) with zone, store, category and sales. 3.8.10 and 3.8.13 use it too.",
        link="One click shows only North-West's order. Slicers make filtering obvious to people who never use filter "
             "menus."),
    "3.8.10": dict(
        concept=("Report Connections", "lets one slicer drive several PivotTables."),
        link="After connecting, one click filters both PivotTables, so the dashboard always shows one consistent view."),
    "3.8.11": dict(
        concept=("Timeline", "a date slider for PivotTables."),
        about="30 orders (tTime) with order dates.",
        link="Clicking FEB shows February only (₦2,288,250 from 9 orders): time filtering without date formulas."),
    "3.8.12": dict(
        concept=("Report filter vs slicer", "the same filtering; slicers are visible and clickable, report filters are "
                 "compact."),
        about="A two-column comparison.",
        link="Use slicers on dashboards for users; report filters in working PivotTables for analysts."),
    "3.8.13": dict(
        concept=("Drill-down", "double-click a PivotTable number to see the rows behind it."),
        link="Double-clicking South-West opens its 10 orders (₦3,522,000): every summary number can be traced back to "
             "data."),
    "3.8.14": dict(
        concept=("Assembling the dashboard", "a dedicated sheet with cards, charts and slicers; gridlines and headings "
                 "hidden."),
        link="Cut-and-pasted PivotCharts keep working on the new sheet, so the dashboard stays live."),
    "3.8.15": dict(
        concept=("Print and PDF", "set the print area and fit to one page before exporting."),
        link="A one-page PDF is what most managers will actually open on their phone."),
    "3.8.16": dict(
        concept=("Accessibility", "alt text on charts, enough contrast, never colour alone."),
        link="Alt text lets a screen reader say 'South-West highest'; Check Accessibility lists what else to fix."),
    "3.8.17": dict(
        concept=("QA checklist", "before sending: totals tie to the source, every slicer works, refresh changes nothing "
                 "unexpected."),
        about="The monthly sales behind the dashboard.",
        link="Sales card ties to the source: {a0}. One failed check means the dashboard is not ready to send."),
}

T39 = {
    "3.9.1": dict(
        concept=("Retail dashboard blueprint", "cards: Sales, Orders, AOV, Return rate; charts: monthly line, zone bar; "
                 "slicers: Zone, Category."),
        about="The layout plan: what goes in each row, left and right.",
        link="Every element answers a retail manager's question from 3.8.3; nothing is there for decoration."),
    "3.9.2": dict(
        concept=("University dashboard blueprint", "cards: Students, Pass rate, Average score, At risk; charts: pass "
                 "rate by faculty, score histogram."),
        about="The layout plan by row.",
        link="The 'At risk' card turns the dashboard into an action list for advisers."),
    "3.9.3": dict(
        concept=("Hospital dashboard blueprint", "cards: Admissions, ALOS, Occupancy, Readmission; charts: admissions "
                 "trend, ALOS by ward."),
        about="The layout plan by row.",
        link="ALOS by ward is the chart that shows Mahogany's long stays (1.1.5) every month."),
}

T310 = {
    "3.10.1": dict(
        concept=("Profiling", "counting rows, duplicates, blanks and spellings before loading data anywhere."),
        about="An 18-row visits extract from Mercyland's system (4 real wards).",
        link="{a0} rows, {a1} duplicate visits, {a2} missing discharge, {a3} ward spellings for 4 wards. Profiling "
             "tells you the extract needs cleaning before any KPI is trusted."),
    "3.10.2": dict(
        concept=("CSV into a database", "save the extract as CSV and import it as a table."),
        link="Table visits with 18 rows: the same data, now queryable with SQL."),
    "3.10.3": dict(
        concept=("Check with SQL, fix with Power Query", "SQL finds the problems quickly; Power Query fixes them "
                 "repeatably."),
        about="Three SQL check queries.",
        link="SQL confirms 2 duplicates, 1 missing discharge and 6 ward spellings; Power Query leaves 15 clean visits."),
    "3.10.4": dict(
        concept=("Hospital KPIs on clean data", "ALOS and readmission rate, then ALOS by ward in a PivotTable."),
        about="The 15 clean visits (tVisits) with ward, days and readmission flag.",
        link="ALOS {a0:dec2} days, readmission {a1}. By ward, Mahogany stays longest: the same message as Week 1, now "
             "from a governed pipeline."),
    "3.10.5": dict(
        concept=("Reconciliation", "the dashboard card must equal the source after the documented removals."),
        about="Source rows, duplicates removed, rows with no discharge, and the dashboard card value.",
        link="18 − 2 − 1 = {a0}, and the card matches: {a1}. A number that reconciles can be defended in any "
             "meeting."),
}
