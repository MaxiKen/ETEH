"""Edition 4 · Week 3 · more practice for every mini-section (Kit.extras hook).

Each mini-section gets one more PRACTICAL (numbered steps the tutor does live in DB Browser, Power Query, a PivotTable or a
chart), a worked row that checks the practical's answer with a live formula on the data sheets, and five more YOUR TURN
questions that repeat the same steps with one thing changed. Formulas used earlier in the week are skipped automatically.
"""
from __future__ import annotations

import pandas as pd

from v4w3k import TB, N
from v4xkit import XK

T = pd.Timestamp
CATS = ["Health", "Automotive", "Fashion", "Electronics", "Home", "Food", "Beauty"]
Z6 = ["South-West", "South-South", "North-Central", "South-East", "North-West", "North-East"]
TIERS = ["Silver", "Gold", "Bronze", "Platinum"]
PAYS = ["Paystack", "Flutterwave", "Bank Transfer", "Cash on Delivery", "USSD", "Card"]
COUR = ["Gokada", "FedEx Lagos", "Max.ng", "Peace Mass Transit", "UPS Abuja", "ABC Transport", "DHL Nigeria", "Red Star Express"]
YRS = [2025, 2024, 2023, 2022, 2021, 2020]
STATES = ["Lagos", "Abia", "Kaduna", "Osun", "Oyo", "Ekiti", "Rivers", "Edo"]
SUBS = ["Phones", "Laptops", "Furniture", "Appliances", "Spare Parts", "Women Clothing", "Men Clothing", "Skincare", "Supplements",
        "Medical Supplies", "Audio", "Accessories"]
BRANDS = ["Emzor", "HomeStyle", "AutoGuard", "Bosch", "Omron", "Oraimo", "Robb", "Medisure"]
STORES = ["Lagos - Ikeja", "Port Harcourt - GRA", "Lagos - Lekki", "Jos - Rayfield", "Benin City - Ring Road", "Uyo - Ewet",
          "Onitsha - Main Market", "Enugu - Independence Layout", "Abuja - Wuse", "Abuja - Garki", "Ibadan - Ring Road",
          "Owerri - New Owerri"]
Z4 = ["South-West", "South-South", "North-Central", "South-East"]
DCATS = ["Office Supplies", "Furniture", "Technology"]
DEPTS = ["Internal Medicine", "Obstetrics & Gynaecology", "Surgery", "Paediatrics", "Cardiology"]
HMOS = ["Avon HMO", "Clearline HMO", "Total Health Trust", "Hallmark HMO"]
WARDS = ["Iroko Ward", "Obeche Ward", "Baobab Ward", "Mahogany Ward"]
FACS = ["Social Sciences", "Science", "Engineering", "Arts & Education"]
CVD = ["Accounting", "Economics", "Computer Science", "Mass Communication", "Electrical Engineering", "Microbiology", "Biochemistry",
       "Mechanical Engineering", "Political Science", "Physics"]
MONTHS = [T(2025, mo, 1) for mo in range(1, 13)]
STATUS = ["Delivered", "Completed", "Cancelled", "Returned"]
NETF = (("order_status", "<>", "Cancelled"),)

FILL = {
    "tDash": [("Category", c) for c in DCATS] + [("Zone", z) for z in Z4] + [("Order_Date", ">=", T(2025, 7, 1)),
                                                                           ("Order_Date", "<", T(2025, 4, 1)), ("Profit", "<", 0),
                                                                           ("Order_Date", ">=", T(2025, 10, 1))],
    "tDashStores": [("Profit", ">", 5000000), ("Sales", ">", 60000000), ("Attainment", ">=", 0.95)],
    "tLines": [("order_year", "=", y) for y in (2025, 2024)] + [("customer_zone", z) for z in Z6[:3]] + [("category", "Electronics")],
    "tTransactions": [("order_status", "Delivered"), ("payment_method", "Card"), ("total_price", ">=", 100000)],
    "tCustomers": [("gender", "Female"), ("gender", "Male"), ("membership_tier", "Gold"), ("zone", "South-West")],
    "tSellers": [("rating", ">=", 4), ("rating", "<", 4), ("account_status", "Active")],
    "tDeliveries": [("delivery_status", "Delivered"), ("zone", "South-West"), ("delivery_status", "Pending")],
    "tProducts": [("average_rating", ">=", 4), ("stock_quantity", "<", 20)],
    "tAdm23": [("Gender", "Female"), ("Gender", "Male"), ("Readmitted_30d", "Yes"), ("Admission_Route", "Emergency")],
    "tCV": [("Gender", "Female"), ("Gender", "Male"), ("At_Risk", "Yes"), ("Level", "=", 400)],
    "tDimDate": [("Year", "=", y) for y in (2024, 2023, 2022, 2021)],
    "tMsDirty": [("Gender", "Female"), ("Gender", "Male")],
}
X = XK(TB, FILL)


def sql(q, db="SuperMart_Online.db"):
    return [f"Open {db} in DB Browser for SQLite (File › Open Database Read Only).",
            f"Execute SQL tab: type  {q}", "Press F5 (Run) and read the number in the result grid.",
            "Check it in Excel on the Data_ sheet with the formula in the worked example below."]


def pq(*s):
    return ["Data › Get Data › From File (or From ODBC) and pick the source › Transform Data."] + list(s) + \
           ["Close & Load, then check the number with the worked-example formula."]


def pv(rows, val, filt=None):
    s = ["Click inside the data-sheet table › Insert › PivotTable › New Worksheet (tick Add this data to the Data Model).",
         f"Drag {rows} to Rows and {val} to Values."]
    if filt:
        s.append(f"Drag {filt} to Filters (or add a slicer) and pick the item.")
    return s + ["Read the cell, then check it with the worked-example formula."]


def ch(kind, rows, val):
    return [f"Build the summary: a PivotTable with {rows} on Rows and {val} in Values.",
            f"Click inside it › PivotTable Analyze › PivotChart › {kind}.",
            "Title states the finding; hover over a bar or point to read its value.",
            "Check the value with the worked-example formula."]


def dash(card, slicer):
    return [f"On the dashboard sheet, click the {slicer} slicer button (or pick it in the selector).",
            f"Read the {card} card.", "Clear the slicer and check that every visual returns to All.",
            "Check the card with the worked-example formula."]


SPECS = {
    # ---------------------------------------------------------------- 3.1 databases
    "3.1.1": ("count customers by state", sql("SELECT COUNT(*) FROM customers WHERE state = 'Lagos' AND gender = 'Female';"),
              "tCustomers", "COUNTIFS", "state", STATES, "female customers in {v}", (("gender", "Female"),)),
    "3.1.2": ("rows in one table for one value", sql("SELECT COUNT(*) FROM products WHERE category = 'Health';"),
              "tProducts", "COUNTIFS", "category", CATS, "products in category {v} with average_rating of 4 or more",
              (("average_rating", ">=", 4),)),
    "3.1.3": ("one table, one subject", sql("SELECT COUNT(*) FROM sellers WHERE store_zone = 'South-West' AND account_status = 'Active';"),
              "tSellers", "COUNTIFS", "store_zone", Z6, "active sellers in {v}", (("account_status", "Active"),)),
    "3.1.4": ("records and fields", sql("SELECT COUNT(*) FROM deliveries WHERE courier_name = 'Gokada' AND delivery_status = 'Pending';"),
              "tDeliveries", "COUNTIFS", "courier_name", COUR, "pending deliveries carried by {v}", (("delivery_status", "Pending"),)),
    "3.1.5": ("a primary key appears once", sql("SELECT COUNT(*) FROM customers WHERE membership_tier = 'Gold' AND zone = 'South-West';"),
              "tCustomers", "COUNTIFS", "membership_tier", TIERS, "{v} customers in the North-Central zone", (("zone", "North-Central"),)),
    "3.1.6": ("follow a foreign key", sql("SELECT COUNT(*) FROM transactions WHERE payment_method = 'Card' AND payment_status = 'Paid';"),
              "tTransactions", "COUNTIFS", "payment_method", PAYS, "paid order lines with payment_method {v}", (("payment_status", "Paid"),)),
    "3.1.7": ("one-to-many in numbers", sql("SELECT COUNT(*) FROM v_order_lines WHERE category = 'Food' AND customer_zone = 'North-West';"),
              "tLines", "COUNTIFS", "category", CATS, "{v} order lines bought by North-West customers", (("customer_zone", "North-West"),)),
    "3.1.8": ("why relational: store once, use many times", sql("SELECT SUM(total_price) FROM v_order_lines WHERE membership_tier = 'Platinum';"),
              "tLines", "SUMIFS", "membership_tier", TIERS, "gross value bought by {v} customers in 2025", (("order_year", "=", 2025),),
              "total_price", N),
    "3.1.9": ("a lookup table in action", sql("SELECT COUNT(*) FROM nigeria_states WHERE zone = 'North-Central';"),
              "tCustomers", "COUNTIFS", "zone", Z6, "male customers in the {v} zone", (("gender", "Male"),)),
    "3.1.10": ("scale: the same question on more rows", sql("SELECT COUNT(*) FROM v_order_lines WHERE order_year = 2024 AND category = 'Home';"),
               "tLines", "COUNTIFS", "order_year", YRS, "Home order lines in {v}", (("category", "Home"),)),
    "3.1.11": ("read the table map", sql("SELECT COUNT(*) FROM products WHERE brand_name = 'Emzor';"),
               "tProducts", "COUNTIFS", "brand_name", BRANDS, "products of brand {v} with stock_quantity over 50", (("stock_quantity", ">", 50),)),
    # ---------------------------------------------------------------- 3.2 SQL
    "3.2.1": ("a first SELECT with a total", sql("SELECT SUM(quantity) FROM v_order_lines WHERE category = 'Fashion';"),
              "tLines", "SUMIFS", "category", CATS, "units of {v} sold, all statuses", (), "quantity"),
    "3.2.2": ("browse, then count", sql("SELECT COUNT(*) FROM deliveries WHERE state = 'Lagos';"),
              "tDeliveries", "COUNTIFS", "state", STATES[:6], "delivered shipments to {v}", (("delivery_status", "Delivered"),)),
    "3.2.3": ("SELECT columns FROM a table", sql("SELECT COUNT(product_id) FROM products WHERE subcategory = 'Phones';"),
              "tProducts", "COUNTIFS", "subcategory", SUBS, "products in subcategory {v}", ()),
    "3.2.4": ("WHERE with text", sql("SELECT COUNT(*) FROM transactions WHERE order_status = 'Returned' AND payment_method = 'Paystack';"),
              "tTransactions", "COUNTIFS", "payment_method", PAYS, "returned lines paid by {v}", (("order_status", "Returned"),)),
    "3.2.5": ("WHERE with numbers", sql("SELECT COUNT(*) FROM transactions WHERE total_price >= 500000;"),
              "tTransactions", "COUNTIFS", ("total_price", ">="), [500000, 1000000, 250000, 2000000, 100000, 750000],
              "lines with total_price of at least {v}", ()),
    "3.2.6": ("AND: both must be true", sql("SELECT COUNT(*) FROM v_order_lines WHERE category = 'Beauty' AND payment_method = 'USSD';"),
              "tLines", "COUNTIFS", "category", CATS, "{v} lines paid by USSD", (("payment_method", "USSD"),)),
    "3.2.7": ("OR: either may be true", sql("SELECT COUNT(*) FROM customers WHERE state = 'Lagos' OR state = 'Oyo';"),
              "tCustomers", "COUNTIFS", "state", STATES, "Platinum customers in {v}, one part of an OR list", (("membership_tier", "Platinum"),)),
    "3.2.8": ("NOT and <>", sql("SELECT COUNT(*) FROM transactions WHERE order_status <> 'Cancelled' AND payment_method = 'Card';"),
              "tTransactions", "COUNTIFS", "payment_method", PAYS, "lines paid by {v} that were not cancelled", NETF),
    "3.2.9": ("ORDER BY: the top of the list", sql("SELECT MAX(total_price) FROM v_order_lines WHERE category = 'Home';"),
              "tLines", "MAXIFS", "category", CATS, "the largest {v} line value, the first row after ORDER BY total_price DESC", (),
              "total_price", N),
    "3.2.10": ("LIMIT: the smallest first", sql("SELECT MIN(total_price) FROM v_order_lines WHERE category = 'Fashion';"),
               "tLines", "MINIFS", "category", CATS, "the smallest {v} line value, ORDER BY total_price LIMIT 1", (), "total_price", N),
    "3.2.11": ("GROUP BY: one row per group", sql("SELECT courier_name, COUNT(*) FROM v_order_lines GROUP BY courier_name;"),
               "tLines", "COUNTIFS", "courier_name", COUR, "the GROUP BY row for courier {v} in 2025", (("order_year", "=", 2025),)),
    "3.2.12": ("GROUP BY with SUM", sql("SELECT customer_zone, SUM(total_price) FROM v_order_lines GROUP BY customer_zone;"),
               "tLines", "SUMIFS", "customer_zone", Z6, "Fashion value for customer zone {v}", (("category", "Fashion"),), "total_price", N),
    "3.2.13": ("a two-table JOIN", sql("SELECT COUNT(*) FROM transactions t JOIN customers c ON t.customer_id = c.customer_id WHERE c.membership_tier = 'Gold';"),
               "tLines", "COUNTIFS", "membership_tier", TIERS, "joined lines for {v} customers paid by Bank Transfer",
               (("payment_method", "Bank Transfer"),)),
    "3.2.14": ("DISTINCT and a multi-line query", sql("SELECT AVG(total_price) FROM v_order_lines WHERE customer_zone = 'South-East';"),
               "tLines", "AVERAGEIFS", "customer_zone", Z6, "average line value for customer zone {v}, Delivered lines", (("order_status", "Delivered"),),
               "total_price", "dec2", 2),
    "3.2.15": ("the second database", sql("SELECT COUNT(*) FROM admissions WHERE department = 'Surgery' AND admit_date LIKE '2023%';",
                                           "Mercyland_Hospital.db"),
               "tAdm23", "COUNTIFS", "Department", DEPTS, "2023 admissions to {v} through Emergency", (("Admission_Route", "Emergency"),)),
    # ---------------------------------------------------------------- 3.3 ODBC
    "3.3.1": ("what arrives through the connection", pq("Navigator: tick customers.", "Filter zone to one zone.", "Read the row count in the status bar."),
              "tCustomers", "COUNTIFS", "zone", Z6, "customer rows that arrive for zone {v} with membership_tier Silver", (("membership_tier", "Silver"),)),
    "3.3.2": ("test the driver with a small query", pq("From ODBC › Advanced options: SELECT * FROM sellers WHERE account_status = 'Suspended';"),
              "tSellers", "COUNTIFS", "store_zone", Z6, "suspended sellers in {v}", (("account_status", "Suspended"),)),
    "3.3.3": ("import a filtered SQL statement", pq("Advanced options › SQL statement: SELECT * FROM v_order_lines WHERE courier_name = 'Max.ng';"),
              "tLines", "COUNTIFS", "courier_name", COUR, "rows that arrive for courier {v}, Delivered only", (("delivery_status", "Delivered"),)),
    "3.3.4": ("refresh with stored credentials", pq("Data Source Settings › Edit Permissions: Windows / Default.", "Refresh All and read the rows loaded."),
              "tDeliveries", "COUNTIFS", "zone", Z6, "deliveries to zone {v} after the refresh", ()),
    "3.3.5": ("push the work to the database", pq("SQL statement: SELECT category, SUM(total_price) FROM v_order_lines GROUP BY category;"),
              "tLines", "SUMIFS", "category", CATS, "the one returned row for {v}, gross value in 2024", (("order_year", "=", 2024),), "total_price", N),
    "3.3.6": ("refresh and compare", pq("Data › Refresh All (Ctrl+Alt+F5).", "Compare the new total with yesterday's."),
              "tTransactions", "SUMIFS", "payment_method", PAYS, "{v} value after refresh, Completed lines", (("order_status", "Completed"),),
              "total_price", N),
    "3.3.7": ("dates as text in SQL", pq("SQL: SELECT COUNT(*) FROM transactions WHERE order_date >= '2025-04-01';"),
              "tTransactions", "COUNTIFS", ("order_date", ">="), [T(2025, 4, 1), T(2025, 10, 1), T(2024, 1, 1), T(2023, 7, 1), T(2025, 12, 1), T(2022, 6, 1)],
              "lines on or after {v}", ()),
    "3.3.8": ("the CSV route", ["DB Browser › File › Export › Table as CSV › transactions.", "Excel: Data › From Text/CSV › Load.",
                                "Filter payment_status and read the count."],
              "tTransactions", "COUNTIFS", "payment_status", ["Paid", "Failed", "Refunded"] + [], "CSV rows with payment_status {v} paid by Paystack",
              (("payment_method", "Paystack"),)),
    "3.3.9": ("PivotTable on the imported table", pv("payment_method", "total_price (Sum)", "order_status"),
              "tTransactions", "SUMIFS", "payment_method", PAYS, "{v}, Sum of total_price with order_status Delivered",
              (("order_status", "Delivered"),), "total_price", N),
    # ---------------------------------------------------------------- 3.4 merge / append
    "3.4.1": ("merge adds columns: the courier per line", pq("Merge transactions with deliveries on delivery_id.", "Expand courier_name and filter one courier."),
              "tLines", "SUMIFS", "courier_name", COUR, "value shipped by {v}", (), "total_price", N),
    "3.4.2": ("inner join: count what is kept", pq("Merge transactions (top) with deliveries, Inner.", "Filter payment_method and read the rows."),
              "tTransactions", "COUNTIFS", "payment_method", PAYS, "{v} lines kept by the inner join", (("delivery_id", "<>", ""),)),
    "3.4.3": ("left outer: nothing lost", pq("Merge customers (top) with transactions, Left Outer.", "Filter the customer state."),
              "tLines", "COUNTIFS", "customer_zone", Z6, "order lines matched to {v} customers", (("order_status", "<>", "Returned"),)),
    "3.4.4": ("full outer: reconcile both sides", pq("Merge transactions with deliveries, Full Outer.", "Filter delivery_status."),
              "tLines", "COUNTIFS", "delivery_status", ["Delivered", "Pending"], "lines in both tables with delivery_status {v} in 2025",
              (("order_year", "=", 2025),)),
    "3.4.5": ("left anti: the exception list", pq("Merge transactions with deliveries, Left Anti.", "Group By payment_method."),
              "tTransactions", "COUNTIFS", "payment_method", PAYS, "{v} lines with no delivery", (("order_status", "Cancelled"),)),
    "3.4.6": ("aggregate after a merge", pq("Merge customers with transactions.", "Aggregate: Sum of total_price per customer state."),
              "tCustomers", "SUMIFS", "state", STATES, "total_spent by customers in {v}", (), "total_spent", N),
    "3.4.7": ("the Cartesian trap on another key", pq("Merge transactions with deliveries on customer_id (wrong key).", "Count the rows per customer."),
              "tDeliveries", "COUNTIFS", "customer_id", ["CUST00985", "CUST01067", "CUST00689", "CUST02297", "CUST01608", "CUST00001"],
              "deliveries of {v}, the multiplier the wrong key applies", ()),
    "3.4.8": ("append two months", pq("Append Queries: January + March files.", "Read the rows; filter Zone."),
              "tDash", "COUNTIFS", "Zone", Z4, "appended Jan-Mar rows for zone {v}", (("Order_Date", "<", T(2025, 4, 1)),)),
    "3.4.9": ("From Folder: one zone across the year", pq("From Folder › SuperMart_Monthly_Sales_2025 › Combine & Transform.", "Filter Zone."),
              "tDash", "SUMIFS", "Zone", Z4, "full-year Sales for zone {v} from the folder query, Technology only",
              (("Category", "Technology"),), "Sales", N),
    "3.4.10": ("clean keys, then count", pq("Format › Trim and Capitalize Each Word on Zone.", "Group By Zone: Count Rows."),
               "tDash", "COUNTIFS", "Zone", Z4, "cleaned rows for zone {v}, Furniture", (("Category", "Furniture"),)),
    # ---------------------------------------------------------------- 3.5 data model
    "3.5.1": ("a two-table PivotTable", pv("tProducts › category", "tTransactions › quantity (Sum)"),
              "tLines", "SUMIFS", "category", CATS, "{v}: Sum of quantity in 2023", (("order_year", "=", 2023),), "quantity"),
    "3.5.2": ("a many-to-one key", pv("tCustomers › membership_tier", "tTransactions › transaction_id (Count)"),
              "tLines", "COUNTIFS", "membership_tier", TIERS, "{v}: lines on the many side with payment_method Flutterwave",
              (("payment_method", "Flutterwave"),)),
    "3.5.3": ("sum a fact column", pv("tProducts › category", "tTransactions › commission_amount (Sum)"),
              "tLines", "SUMIFS", "category", CATS, "{v}: Sum of commission_amount", (), "commission_amount", "dec2", 2),
    "3.5.4": ("slice by a dimension", pv("tSellers › store_zone", "tSellers › seller_id (Count)"),
              "tSellers", "COUNTIFS", "store_zone", Z6, "sellers in {v} with rating of 4 or more", (("rating", ">=", 4),)),
    "3.5.5": ("days from the date table", pv("tDimDate › Quarter", "tDimDate › Date (Count)", "Year"),
              "tDimDate", "COUNTIFS", ["Quarter", "Year"], [(q, y) for y in (2025, 2024, 2023) for q in ("Q1", "Q2", "Q3", "Q4")],
              "days in quarter and year {v}", ()),
    "3.5.6": ("months in calendar order", pv("tDimDate › Month (sorted by Month_No)", "tDimDate › Date (Count)", "Year"),
              "tDimDate", "COUNTIFS", "Month", ["Jan", "Feb", "Mar", "Apr", "Jun", "Sep"], "days in {v} 2020", (("Year", "=", 2020),)),
    "3.5.7": ("a relationship instead of a lookup column", pv("tProducts › subcategory", "tTransactions › total_price (Sum)"),
              "tLines", "SUMIFS", "subcategory", SUBS, "{v}: gross value with no VLOOKUP column", (), "total_price", N),
    # ---------------------------------------------------------------- 3.6A
    "3.6.1": ("a model PivotTable with three tables", pv("tCustomers › zone and tProducts › category", "total_price (Sum)"),
              "tLines", "SUMIFS", "customer_zone", Z6, "Health value for zone {v}", (("category", "Health"),), "total_price", N),
    "3.6.2": ("check the tab works: a Diagram View count", pv("tSellers › account_status", "seller_id (Count)"),
              "tSellers", "COUNTIFS", "account_status", ["Active", "Suspended"], "{v} sellers in the North-West", (("store_zone", "North-West"),)),
    "3.6.3": ("load through Power Query, then pivot", pq("Close & Load To › Only Create Connection + Add to the Data Model.") ,
              "tDeliveries", "COUNTIFS", "courier_name", COUR, "deliveries by {v} to the South-South", (("zone", "South-South"),)),
    "3.6.4": ("one field on Rows, one value", pv("tProducts › category", "total_price (Sum)", "order_year"),
              "tLines", "SUMIFS", "category", CATS, "{v}: Sum of total_price in 2022", (("order_year", "=", 2022),), "total_price", N),
    "3.6.5": ("fields from two dimensions", pv("tCustomers › membership_tier", "total_price (Sum)", "tProducts › category = Electronics"),
              "tLines", "SUMIFS", "membership_tier", TIERS, "Electronics value for {v} customers", (("category", "Electronics"),), "total_price", N),
    "3.6.6": ("a custom column, summed", pq("Add Column › Custom Column: [quantity] * [unit_price].", "Group By category: Sum of line_value."),
              "tLines", "SUMIFS", "category", CATS, "{v}: Sum of line_value on Paystack lines", (("payment_method", "Paystack"),), "total_price", N),
    "3.6.7": ("the Net flag by payment method", pv("payment_method", "transaction_id (Count)", "sale_type = Not net"),
              "tLines", "COUNTIFS", "payment_method", PAYS, "Not net lines paid by {v} in 2025, the Returned part",
              (("order_status", "Returned"), ("order_year", "=", 2025))),
    "3.6.8": ("net sales by zone", pv("tCustomers › zone", "total_price (Sum)", "sale_type = Net (Delivered part)"),
              "tLines", "SUMIFS", "customer_zone", Z6, "Delivered value for zone {v}", (("order_status", "Delivered"),), "total_price", N),
    "3.6.9": ("Average by tier", pv("membership_tier", "total_price (Average)", "order_status = Completed"),
              "tLines", "AVERAGEIFS", "membership_tier", TIERS, "{v}: Average of total_price on Completed lines", (("order_status", "Completed"),),
              "total_price", "dec2", 2),
    "3.6.10": ("customers who bought, by tier", pv("tCustomers › membership_tier", "customer_id (Distinct Count)"),
               "tCustomers", "COUNTIFS", "membership_tier", TIERS, "{v} customers with at least one line", (("total_orders", ">", 0),)),
    "3.6.11": ("share of a zone in one category", pv("tCustomers › zone", "total_price (Sum, % of Grand Total)", "category = Home"),
               "tLines", "SUMIFS", "customer_zone", Z6, "Home value for zone {v}, the numerator of its share", (("category", "Home"),), "total_price", N),
    "3.6.12": ("the two totals behind a ratio", pv("payment_method", "total_price (Sum) and transaction_id (Count)", "order_status = Delivered"),
               "tTransactions", "COUNTIFS", "payment_method", PAYS, "Delivered lines paid by {v}, the divisor of its average", (("order_status", "Delivered"),)),
    "3.6.13": ("a size band by category", pq("Conditional Column size_band: total_price >= 200000 › Large.", "PivotTable: category on Rows, Large lines."),
               "tLines", "COUNTIFS", "category", CATS, "Large lines of {v}, total_price of 200,000 or more", (("total_price", ">=", 200000),)),
    "3.6.14": ("Group By courier", pq("Transform › Group By courier_name: Sum of total_price."),
               "tLines", "SUMIFS", "courier_name", COUR, "Group By row for {v} in 2025", (("order_year", "=", 2025),), "total_price", N),
    # ---------------------------------------------------------------- 3.6B
    "3.6.15": ("years on Rows for one category", pv("tDimDate › Year", "total_price (Sum)", "category = Fashion"),
               "tLines", "SUMIFS", "order_year", YRS, "Fashion value in {v}", (("category", "Fashion"),), "total_price", N),
    "3.6.16": ("year to date by month", pv("tDimDate › Month", "total_price (Sum, Running Total In Month)", "Year = 2025"),
               "tLines", "SUMIFS", ("order_date", "<"), [T(2025, 3, 1), T(2025, 5, 1), T(2025, 8, 1), T(2025, 11, 1), T(2025, 2, 1), T(2025, 12, 1)],
               "2025 gross value to date before {v}", (("order_year", "=", 2025),), "total_price", N),
    "3.6.17": ("lines per year for growth", pv("tDimDate › Year", "transaction_id (Count, % Difference From previous)"),
               "tLines", "COUNTIFS", "order_year", YRS, "all lines in {v}, one input of the growth", (("order_status", "<>", "Cancelled"),)),
    "3.6.18": ("zone shares by tier", pv("tCustomers › zone", "total_price (Sum, % of Column Total)", "membership_tier = Gold"),
               "tLines", "SUMIFS", "customer_zone", Z6, "Gold value for zone {v}", (("membership_tier", "Gold"),), "total_price", N),
    "3.6.19": ("rename and format: Lines by courier", pv("courier_name", "Count of transaction_id renamed Lines, #,##0"),
               "tLines", "COUNTIFS", "courier_name", COUR, "Lines for {v}, Completed", (("order_status", "Completed"),)),
    "3.6.20": ("retail KPIs per store", pv("Store_Name", "Sales (Sum)", "Category = Office Supplies"),
               "tDash", "SUMIFS", "Store_Name", STORES, "Office Supplies sales at {v}", (("Category", "Office Supplies"),), "Sales", N),
    "3.6.21": ("hospital KPIs per ward", pv("Ward", "Episode_ID (Count)", "Readmitted_30d = Yes"),
               "tAdm23", "COUNTIFS", "Ward", WARDS, "2023 readmissions from {v}", (("Readmitted_30d", "Yes"),)),
    "3.6.22": ("university KPIs per department", pv("Department", "Matric_No (Count)", "At_Risk = Yes"),
               "tCV", "COUNTIFS", "Department", CVD, "at-risk students in {v}", (("At_Risk", "Yes"),)),
    "3.6.23": ("check one cell against the source", pv("payment_method", "total_price (Sum)", "order_year = 2023"),
               "tLines", "SUMIFS", "payment_method", PAYS, "{v} value in 2023", (("order_year", "=", 2023),), "total_price", N),
    "3.6.24": ("the quick-reference table, one row each", pv("membership_tier", "total_price (Sum)", "sale_type = Net (Completed part)"),
               "tLines", "SUMIFS", "membership_tier", TIERS, "Completed value for {v}", (("order_status", "Completed"),), "total_price", N),
    # ---------------------------------------------------------------- 3.7 charts
    "3.7.1": ("an effective column chart by category", ch("Clustered Column", "Category", "Sales (Sum)"),
              "tDash", "SUMIFS", "Category", DCATS + [], "the {v} column, FY2025 sales in the South-West", (("Zone", "South-West"),), "Sales", N),
    "3.7.2": ("name the parts: one series per category", ch("Clustered Column", "Zone", "Profit (Sum)"),
              "tDash", "SUMIFS", "Zone", Z4, "the {v} point of the Profit series", (), "Profit", N),
    "3.7.3": ("resize the plot area: store values", ch("Clustered Bar", "Store_Name", "Quantity (Sum)"),
              "tDash", "SUMIFS", "Store_Name", STORES, "units at {v}", (), "Quantity"),
    "3.7.4": ("value axis from zero: lines per zone", ch("Clustered Column", "Zone", "Order_ID (Count)"),
              "tDash", "COUNTIFS", "Zone", Z4, "the {v} column, lines of Technology", (("Category", "Technology"),)),
    "3.7.5": ("gridlines: monthly units", ch("Line", "Order_Date (Months)", "Quantity (Sum)"),
              "tDash", "SUMIFS", ("Order_Date", "<"), [T(2025, mo, 1) for mo in (4, 7, 10, 3, 6, 9)], "units sold before {v}", (), "Quantity"),
    "3.7.6": ("legend or labels: profit by category", ch("Clustered Column", "Category", "Profit (Sum)"),
              "tDash", "SUMIFS", "Category", DCATS, "the {v} profit column", (), "Profit", N),
    "3.7.7": ("data labels: store sales", ch("Clustered Bar", "Store_Name", "Sales (Sum), data labels in ₦m"),
              "tDash", "SUMIFS", "Store_Name", STORES, "the label value for {v}, Furniture sales", (("Category", "Furniture"),), "Sales", N),
    "3.7.8": ("a title that states the finding: best store", ch("Clustered Bar", "Store_Name", "Profit (Sum)"),
              "tDash", "SUMIFS", "Store_Name", STORES, "the {v} profit bar", (), "Profit", N),
    "3.7.9": ("question first: hospital stays", ch("Clustered Column", "Department", "LOS_Days (Average)"),
              "tAdm23", "AVERAGEIFS", "Department", DEPTS, "average stay in {v}, Elective admissions", (("Admission_Route", "Elective"),),
              "LOS_Days", "dec2", 2),
    "3.7.10": ("a column chart of admissions", ch("Clustered Column", "Department", "Episode_ID (Count)"),
               "tAdm23", "COUNTIFS", "Department", DEPTS, "the {v} column, female patients", (("Gender", "Female"),)),
    "3.7.11": ("a bar chart of HMOs", ch("Clustered Bar, sorted", "HMO", "Bill_Amount_NGN (Sum)"),
               "tAdm23", "SUMIFS", "HMO", HMOS, "the {v} bar, total billing", (), "Bill_Amount_NGN", "dec2", 2),
    "3.7.12": ("a line of admissions by month", ch("Line", "Admit_Date (Months)", "Episode_ID (Count)"),
               "tAdm23", "COUNTIFS", ("Admit_Date", "<"), [T(2023, mo, 1) for mo in (3, 5, 7, 9, 11, 12)], "2023 admissions before {v}", ()),
    "3.7.13": ("a stacked area: categories by month", ch("Stacked Area", "Order_Date (Months)", "Sales (Sum), Category on Legend"),
               "tDash", "SUMIFS", "Category", DCATS, "the {v} layer in the first half of 2025", (("Order_Date", "<", T(2025, 7, 1)),), "Sales", N),
    "3.7.14": ("a pie of students by faculty", ch("Pie", "Faculty", "Matric_No (Count)"),
               "tCV", "COUNTIFS", "Faculty", FACS, "the {v} slice, female students", (("Gender", "Female"),)),
    "3.7.15": ("a doughnut of admission routes", ch("Doughnut", "Admission_Route", "Episode_ID (Count)"),
               "tAdm23", "COUNTIFS", "Admission_Route", ["Emergency", "Urgent", "Elective"], "the {v} segment, Surgery", (("Department", "Surgery"),)),
    "3.7.16": ("scatter inputs: high attenders", ch("Scatter", "Lecture_Attendance_Pct (X)", "Final_Score (Y)"),
               "tCV", "AVERAGEIFS", "Faculty", FACS, "average Final_Score of {v} students with attendance of 80% or more",
               (("Lecture_Attendance_Pct", ">=", 80),), "Final_Score", "dec2", 2),
    "3.7.17": ("combo inputs: profit per zone and category", ch("Combo", "Zone", "Sales (columns) and Profit (line, secondary)"),
               "tDash", "SUMIFS", "Zone", Z4, "Office Supplies profit for zone {v}", (("Category", "Office Supplies"),), "Profit", N),
    "3.7.18": ("a waterfall step per payment method", ["Build a table: start = gross value, one row per payment method, end = total.",
                                                       "Insert › Waterfall; right-click the last bar › Set as total.", "Read a step."],
               "tTransactions", "SUMIFS", "payment_method", PAYS, "the {v} step, Cancelled value", (("order_status", "Cancelled"),), "total_price", N),
    "3.7.19": ("a funnel per courier", ["Stages: shipped lines, then delivered lines, for one courier.", "Insert › Funnel.", "Read the stage."],
               "tLines", "COUNTIFS", "courier_name", COUR, "delivered stage for {v}", (("delivery_status", "Delivered"),)),
    "3.7.20": ("a treemap of brands", ["PivotTable: brand_name on Rows, product_id (Count).", "Copy the values › Insert › Treemap.", "Read a rectangle."],
               "tProducts", "COUNTIFS", "brand_name", BRANDS, "the {v} rectangle, products in stock over 20", (("stock_quantity", ">", 20),)),
    "3.7.21": ("histogram bins of student scores", ["Bins table: From / To columns, COUNTIFS per bin.", "Insert › Column; Gap Width 0.", "Read a bar."],
               "tCV", "COUNTIFS", ("Final_Score", ">="), [80, 70, 60, 50, 90, 40], "students scoring {v} or more", ()),
    "3.7.22": ("box plot inputs: the longest stay per department", ["Insert › Box and Whisker on LOS_Days by Department.",
                                                                     "Hover over the top whisker / outlier.", "Check with MAXIFS."],
               "tAdm23", "MAXIFS", "Department", DEPTS, "the longest 2023 stay in {v}", (), "LOS_Days"),
    "3.7.23": ("sparkline ends for another store", ["SUMIFS per store and month into a 12-column table.", "Insert › Sparklines › Line.",
                                                    "Read the first and last month."],
               "tDash", "SUMIFS", "Store_Name", STORES, "{v}, March 2025 sales", (("Order_Date", ">=", T(2025, 3, 1)), ("Order_Date", "<", T(2025, 4, 1))),
               "Sales", N),
    # ---------------------------------------------------------------- 3.8 dashboards
    "3.8.1": ("the net sales card by category", dash("Net sales", "Category"),
              "tDash", "SUMIFS", "Category", DCATS, "Net sales card with Category = {v}, North-Central", (("Zone", "North-Central"),), "Sales", N),
    "3.8.2": ("reconcile a card: profit by category", dash("Profit", "Category"),
              "tDash", "SUMIFS", "Category", DCATS, "Profit card with Category = {v}, South-South", (("Zone", "South-South"),), "Profit", N),
    "3.8.3": ("answer a manager's question: store lines", dash("Lines", "Store"),
              "tDash", "COUNTIFS", "Store_Name", STORES, "lines sold at {v}", ()),
    "3.8.4": ("top row of the grid: units", dash("Units", "Zone"),
              "tDash", "SUMIFS", "Zone", Z4, "Units card for {v}, Office Supplies", (("Category", "Office Supplies"),), "Quantity"),
    "3.8.5": ("colour by status: stores below target", dash("Attainment", "Zone"),
              "tDashStores", "COUNTIFS", "Zone", Z4, "stores at or above target in {v}", (("Attainment", ">=", 1),)),
    "3.8.6": ("large KPI value: target per zone", dash("Target", "Zone"),
              "tDashStores", "SUMIFS", "Zone", Z4, "the Target value shown large for {v}, stores below target", (("Attainment", "<", 1),), "Target", N),
    "3.8.7": ("a card with a comparison: store profit", dash("Profit", "Store"),
              "tDashStores", "SUMIFS", "Store_Name", STORES, "Profit card for {v}", (), "Profit", N),
    "3.8.8": ("the right visual: loss-making lines by store", dash("Loss lines", "Store"),
              "tDash", "COUNTIFS", "Store_Name", STORES, "loss-making lines at {v}", (("Profit", "<", 0),)),
    "3.8.9": ("a Category slicer", dash("Net sales", "Category"),
              "tDash", "SUMIFS", "Category", DCATS, "Net sales with the {v} button and Zone = South-East", (("Zone", "South-East"),), "Sales", N),
    "3.8.10": ("one slicer, many PivotTables: units", dash("Units", "Category"),
               "tDash", "SUMIFS", "Category", DCATS, "units shown on every connected visual for {v}", (), "Quantity"),
    "3.8.11": ("timeline by month", dash("Net sales", "timeline month"),
               "tDash", "SUMIFS", ("Order_Date", ">="), [T(2025, mo, 1) for mo in (12, 11, 10, 9, 8, 7)], "sales from {v} to year end",
               (), "Sales", N),
    "3.8.12": ("report filter versus slicer: one zone", pv("Category", "Sales (Sum)", "Zone (report filter)"),
               "tDash", "SUMIFS", "Zone", Z4, "Technology sales with the report filter on {v}", (("Category", "Technology"),), "Sales", N),
    "3.8.13": ("drill through: a store's lines", ["Double-click the store's value in the PivotTable.", "Read the rows on the new sheet.",
                                                  "Delete the drill-through sheet afterwards."],
               "tDash", "COUNTIFS", "Store_Name", STORES, "drill-through rows for {v}, Technology", (("Category", "Technology"),)),
    "3.8.14": ("assemble and check: store quantity", dash("Units", "Store"),
               "tDash", "SUMIFS", "Store_Name", STORES, "units card for {v}, Furniture", (("Category", "Furniture"),), "Quantity"),
    "3.8.15": ("print check: the profit shown per zone", dash("Profit", "Zone"),
               "tDash", "SUMIFS", "Zone", Z4, "printed Technology profit for {v}", (("Category", "Technology"),), "Profit", N),
    "3.8.16": ("status as text: count per zone", dash("Status", "Zone"),
               "tDashStores", "COUNTIFS", "Zone", Z4, "stores showing Below in {v}", (("Attainment", "<", 1),)),
    "3.8.17": ("QA: card equals source", dash("Net sales", "Zone"),
               "tDash", "SUMIFS", "Zone", Z4, "Furniture sales for {v}, the QA expected value", (("Category", "Furniture"),), "Sales", N),
    # ---------------------------------------------------------------- 3.9 blueprints
    "3.9.1": ("retail blueprint: zone profit cards", dash("Profit", "Zone"),
              "tDash", "SUMIFS", "Zone", Z4, "Furniture profit card for {v}", (("Category", "Furniture"),), "Profit", N),
    "3.9.2": ("university blueprint: level cards", dash("Students", "Level"),
              "tCV", "COUNTIFS", "Level", [100, 200, 300, 400], "students at level {v} in Science", (("Faculty", "Science"),)),
    "3.9.3": ("hospital blueprint: HMO cards", dash("Admissions", "HMO"),
              "tAdm23", "COUNTIFS", "HMO", HMOS, "2023 admissions under {v}, Paediatrics", (("Department", "Paediatrics"),)),
    # ---------------------------------------------------------------- 3.10 files
    "3.10.1": ("profile another column: Diagnosis_Group", pq("View › Column profile on Diagnosis_Group (entire data set)."),
               "tMsDirty", "COUNTIFS", "Diagnosis_Group", None, "raw rows with Diagnosis_Group {v}", ()),
    "3.10.2": ("staging check: blood groups", sql("SELECT COUNT(*) FROM stg_admissions_2023 WHERE Blood_Group = 'O+';", "your staging database"),
               "tMsDirty", "COUNTIFS", "Blood_Group", None, "staging rows with Blood_Group {v}", ()),
    "3.10.3": ("SQL check, then clean: HMO spellings", sql("SELECT HMO, COUNT(*) FROM stg_admissions_2023 GROUP BY HMO;", "your staging database"),
               "tMsDirty", "COUNTIFS", "HMO", None, "raw rows with HMO {v}", ()),
    "3.10.4": ("KPIs per ward on the cleaned table", pv("Ward", "Episode_ID (Count)", "Admission_Route = Urgent"),
               "tAdm23", "COUNTIFS", "Ward", WARDS, "2023 Urgent admissions to {v}", (("Admission_Route", "Urgent"),)),
    "3.10.5": ("reconcile billing per department", ["Source: SUM of the bill per department in the cleaned table.",
                                                     "SQL: SELECT department, SUM(bill_amount_ngn) ... GROUP BY department;",
                                                     "Dashboard: the bar per department. All three must agree."],
               "tAdm23", "SUMIFS", "Department", DEPTS, "2023 billing for {v}", (), "Bill_Amount_NGN", "dec2", 2),
}


def _make(tag, spec):
    title, steps, t, func, var, values, text, *rest = spec
    fixed = rest[0] if len(rest) > 0 else ()
    col = rest[1] if len(rest) > 1 else None
    fmt = rest[2] if len(rest) > 2 else "int"
    rnd = rest[3] if len(rest) > 3 else None

    def fn(m, k):
        vals = values
        if vals is None:
            vc = var if isinstance(var, str) else var[0]
            vals = [v for v in TB[t][vc].value_counts().index.tolist() if str(v).strip() and not set("*?(~") & set(str(v))][:12]
        X.drill(m, k, title, steps, t, func, var, vals, text, fixed=fixed, col=col, fmt=fmt, rnd=rnd)
    return fn


EXTRAS = {tag: _make(tag, s) for tag, s in SPECS.items()}
