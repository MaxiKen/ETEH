"""Week 2 tutor practicals, part B: 2.8 the 61 functions (one realistic example each, different datasets)."""
from datetime import date as D

import pandas as pd

from pdata import (CAMP, DELIV, FARM, FUEL, GOV, HOSP, HOTEL, INV, LOANS, POWER, PRODUCTS, RAIN, RENT, RETAIL, STAFF, STORES, TELCO, UNIV,
                   blk)
from pkit import M, T


def fx(code, title, note, data, tasks, **kw):
    return T(code, title, note, data=data, tasks=tasks, **kw)


def ng(x):
    return f"₦{x:,.0f}"


_r30 = RETAIL.head(30)
_r40 = RETAIL.head(40)
_u25 = UNIV.head(25)
_tk = TELCO.head(20)
_ln = LOANS.head(30)
_rent = RENT.head(20)
_rent_ikj = _rent[_rent.Area == "Old GRA PH"]
_hot = HOTEL.head(30)
_kano = RAIN[RAIN.City == "Kano"]
_fuel = FUEL
_farm = FARM.head(20)
_dl = DELIV.head(20)
_inv = INV.copy()
_inv["Cartons_of_12"] = None
_st = STAFF.head(15)
TGT = pd.DataFrame({"Store": STORES.Store, "Zone": STORES.Zone,
                    "Sales": [int(RETAIL[RETAIL.Store == s].Sales.sum()) for s in STORES.Store],
                    "Target": [2400000, 4000000, 3000000, 1800000, 900000, 1300000, 2800000, 2000000]})
_flag = INV.copy()
_flag["ToReorder"] = [p if s < r else None for p, s, r in zip(INV.Product, INV.Stock, INV.ReorderLevel)]
_flag = _flag[["Product", "Stock", "ReorderLevel", "ToReorder"]]

A = M("2.8A Functions 1-30", "Module 2.8 Functions 1 to 30", [
    fx("2.8.1", "SUM", "=SUM(range) adds numbers. 20 electricity bills:", [blk(POWER, n=20)],
       [("Total billed =SUM({Bill:})", "=SUM({Bill:})", "naira"), ("Total kWh =SUM({kWh:})", "=SUM({kWh:})", "int")]),
    fx("2.8.2", "SUMIF", "=SUMIF(range, criteria, sum_range): add where ONE condition is true.",
       [blk(_r30, ["OrderID", "Store", "Category", "Qty", "Sales"])],
       [('Groceries sales =SUMIF({Category:},"Groceries",{Sales:})', '=SUMIF({Category:},"Groceries",{Sales:})', "naira"),
        ('Orders above ₦200,000, added =SUMIF({Sales:},">200000")', '=SUMIF({Sales:},">200000")', "naira")]),
    fx("2.8.3", "SUMIFS", "=SUMIFS(sum_range, range1, crit1, range2, crit2, …): add where ALL conditions are true.",
       [blk(_r40, ["OrderID", "Zone", "Category", "Payment", "Sales"])],
       [('South-West Electronics =SUMIFS({Sales:},{Zone:},"South-West",{Category:},"Electronics")',
         '=SUMIFS({Sales:},{Zone:},"South-West",{Category:},"Electronics")', "naira"),
        ('South-West Electronics paid by transfer', '=SUMIFS({Sales:},{Zone:},"South-West",{Category:},"Electronics",{Payment:},"Transfer")', "naira")]),
    fx("2.8.4", "AVERAGE", "=AVERAGE(range) is the mean.", [blk(_u25, ["MatricNo", "Name", "CA", "Exam", "Total"])],
       [("Average total =AVERAGE({Total:})", "=AVERAGE({Total:})", "dec1"), ("Average exam mark =AVERAGE({Exam:})", "=AVERAGE({Exam:})", "dec1")]),
    fx("2.8.5", "AVERAGEIFS", "=AVERAGEIFS(avg_range, range1, crit1, …): average where all conditions are true.",
       [blk(HOSP.head(40), ["PatientID", "Ward", "Payer", "Diagnosis", "LOS", "Bill"])],
       [('Average stay in Obeche =AVERAGEIFS({LOS:},{Ward:},"Obeche")', '=AVERAGEIFS({LOS:},{Ward:},"Obeche")', "dec1"),
        ('Average bill, Obeche + HMO =AVERAGEIFS({Bill:},{Ward:},"Obeche",{Payer:},"HMO")', '=AVERAGEIFS({Bill:},{Ward:},"Obeche",{Payer:},"HMO")', "naira")]),
    fx("2.8.6", "COUNT", "=COUNT counts NUMBERS only. Unresolved tickets have no hours.", [blk(_tk, ["TicketID", "Category", "Resolved", "HoursToResolve"])],
       [("Tickets with a resolution time =COUNT({HoursToResolve:})", "=COUNT({HoursToResolve:})", "int")]),
    fx("2.8.7", "COUNTA", "=COUNTA counts anything that is not empty (text too).", [blk(_tk, ["TicketID", "Channel", "Category", "CSAT"])],
       [("Tickets logged =COUNTA({TicketID:})", "=COUNTA({TicketID:})", "int"), ("Scores given =COUNTA({CSAT:})", "=COUNTA({CSAT:})", "int")]),
    fx("2.8.8", "COUNTBLANK", "=COUNTBLANK counts empty cells: here, customers who gave no score.", [blk(_tk, ["TicketID", "Priority", "Resolved", "CSAT"])],
       [("Missing scores =COUNTBLANK({CSAT:})", "=COUNTBLANK({CSAT:})", "int")]),
    fx("2.8.9", "COUNTIF", "=COUNTIF(range, criteria) counts where one condition is true.", [blk(_ln, ["LoanID", "Branch", "Sector", "LoanAmount", "Status"])],
       [('Defaulted loans =COUNTIF({Status:},"Default")', '=COUNTIF({Status:},"Default")', "int"),
        ('Loans above ₦5m =COUNTIF({LoanAmount:},">5000000")', '=COUNTIF({LoanAmount:},">5000000")', "int")]),
    fx("2.8.10", "COUNTIFS", "=COUNTIFS(range1, crit1, range2, crit2): count where all are true. Are online-agency (OTA) bookings cancelled more?",
       [blk(HOTEL, ["BookingID", "RoomType", "Channel", "Nights", "Status"])],
       [('OTA bookings =COUNTIF({Channel:},"OTA")', '=COUNTIF({Channel:},"OTA")', "int"),
        ('OTA bookings not stayed =COUNTIFS({Channel:},"OTA",{Status:},"<>Stayed")', '=COUNTIFS({Channel:},"OTA",{Status:},"<>Stayed")', "int")]),
    fx("2.8.11", "SUBTOTAL", "=SUBTOTAL(109, range) sums only VISIBLE rows (after a filter). 9 = include hidden rows, 109 = ignore them.",
       [blk(_rent, table="tSub")], [(f"=SUBTOTAL(109,tSub[AnnualRent]) ({ng(_rent.AnnualRent.sum())} before filtering)", "=SUBTOTAL(109,tSub[AnnualRent])", "naira")],
       steps=[("Filter Area to Old GRA PH", f"The SUBTOTAL answer becomes {ng(_rent_ikj.AnnualRent.sum())} ({len(_rent_ikj)} listings)")]),
    fx("2.8.12", "MEDIAN", "=MEDIAN is the middle value: a few expensive Lekki duplexes pull the AVERAGE up, not the median.",
       [blk(_rent, ["ListingID", "Area", "Type", "Bedrooms", "AnnualRent"])],
       [("=MEDIAN({AnnualRent:})", "=MEDIAN({AnnualRent:})", "naira"), ("Compare =AVERAGE({AnnualRent:})", "=AVERAGE({AnnualRent:})", "naira")]),
    fx("2.8.13", "MODE.SNGL", "=MODE.SNGL is the most frequent value: the typical length of stay.", [blk(_hot, ["BookingID", "RoomType", "Nights", "Guests"])],
       [("Most common nights =MODE.SNGL({Nights:})", "=MODE.SNGL({Nights:})", "int"), ("Most common party size =MODE.SNGL({Guests:})", "=MODE.SNGL({Guests:})", "int")]),
    fx("2.8.14", "MAX", "=MAX is the largest number. Kano's weather by month:", [blk(_kano)],
       [("Hottest month's max temperature =MAX({MaxTempC:})", "=MAX({MaxTempC:})", "dec1"), ("Wettest month (mm) =MAX({RainfallMm:})", "=MAX({RainfallMm:})", "int")]),
    fx("2.8.15", "MIN", "=MIN is the smallest number. Petrol price per litre by state:", [blk(_fuel)],
       [("Cheapest price =MIN({PricePerLitre:})", "=MIN({PricePerLitre:})", "naira")]),
    fx("2.8.16", "LARGE", "=LARGE(range, k) is the k-th largest: the podium of farm yields.", [blk(_farm, ["FarmID", "State", "Crop", "Hectares", "YieldTonnes"])],
       [("Best yield =LARGE({YieldTonnes:},1)", "=LARGE({YieldTonnes:},1)", "dec1"), ("2nd best =LARGE({YieldTonnes:},2)", "=LARGE({YieldTonnes:},2)", "dec1"),
        ("3rd best =LARGE({YieldTonnes:},3)", "=LARGE({YieldTonnes:},3)", "dec1")]),
    fx("2.8.17", "SMALL", "=SMALL(range, k) is the k-th smallest: the fastest deliveries.", [blk(_dl, ["DeliveryID", "Rider", "City", "Km", "ActualMins"])],
       [("Fastest =SMALL({ActualMins:},1)", "=SMALL({ActualMins:},1)", "int"), ("2nd fastest =SMALL({ActualMins:},2)", "=SMALL({ActualMins:},2)", "int")]),
    fx("2.8.18", "ROUND", "=ROUND(number, digits): normal rounding. Cost per lead for each campaign.", [blk(CAMP, ["Campaign", "Channel", "Spend", "Leads"])],
       [("Cost per lead, Radio =ROUND({Spend@1}/{Leads@1},0)", "=ROUND({Spend@1}/{Leads@1},0)", "naira"),
        ("To the nearest ₦100 =ROUND({Spend@1}/{Leads@1},-2)", "=ROUND({Spend@1}/{Leads@1},-2)", "naira")]),
    fx("2.8.19", "ROUNDUP", "=ROUNDUP always goes up: you cannot order part of a carton. Cartons hold 12 units.",
       [blk(_inv, ["Product", "Stock", "ReorderLevel", "Cartons_of_12"])],
       [(f"Cartons to cover {_inv.Product[5]}'s reorder level =ROUNDUP({{ReorderLevel@6}}/12,0)", "=ROUNDUP({ReorderLevel@6}/12,0)", "int"),
        (f"Same for {_inv.Product[6]}", "=ROUNDUP({ReorderLevel@7}/12,0)", "int")]),
    fx("2.8.20", "ROUNDDOWN", "=ROUNDDOWN always goes down: completed years of service on 30 June 2025.",
       [blk(_st, ["StaffID", "Name", "HireDate", "MonthlySalary"])],
       [("Years for the first person =ROUNDDOWN((DATE(2025,6,30)-{HireDate@1})/365.25,0)", "=ROUNDDOWN((DATE(2025,6,30)-{HireDate@1})/365.25,0)", "int"),
        ("Years for the second person", "=ROUNDDOWN((DATE(2025,6,30)-{HireDate@2})/365.25,0)", "int")]),
    fx("2.8.21", "ABS", "=ABS removes the minus sign: the SIZE of the gap to target, whether over or under.", [blk(TGT)],
       [(f"Gap, {TGT.Store[0]} =ABS({{Sales@1}}-{{Target@1}})", "=ABS({Sales@1}-{Target@1})", "naira"),
        (f"Gap, {TGT.Store[1]}", "=ABS({Sales@2}-{Target@2})", "naira")]),
    fx("2.8.22", "IF", "=IF(test, value_if_true, value_if_false). Pass mark is 50.", [blk(_u25, ["MatricNo", "Name", "Total"])],
       [('First student =IF({Total@1}>=50,"Pass","Fail")', '=IF({Total@1}>=50,"Pass","Fail")', "gen"),
        (f"{_u25.Name.iloc[_u25.Total.idxmin()]} (lowest total)", f'=IF({{Total@{_u25.Total.idxmin() + 1}}}>=50,"Pass","Fail")', "gen")]),
    fx("2.8.23", "IFS", "=IFS(test1, value1, test2, value2, …): several bands without nesting. TRUE at the end catches the rest.",
       [blk(_u25, ["MatricNo", "Name", "Total"])],
       [("Grade, first student", '=IFS({Total@1}>=70,"A",{Total@1}>=60,"B",{Total@1}>=50,"C",{Total@1}>=45,"D",TRUE,"F")', "gen"),
        ("Grade, second student", '=IFS({Total@2}>=70,"A",{Total@2}>=60,"B",{Total@2}>=50,"C",{Total@2}>=45,"D",TRUE,"F")', "gen")]),
    fx("2.8.24", "AND", "=AND(...) is TRUE only if every test is TRUE. Fast-track a loan if it is under ₦2m AND the rate is 21% or less.",
       [blk(_ln, ["LoanID", "Sector", "LoanAmount", "InterestRate", "Status"])],
       [("First loan =AND({LoanAmount@1}<2000000,{InterestRate@1}<=0.21)", "=AND({LoanAmount@1}<2000000,{InterestRate@1}<=0.21)", "gen"),
        ("Fifth loan", "=AND({LoanAmount@5}<2000000,{InterestRate@5}<=0.21)", "gen")]),
    fx("2.8.25", "OR", "=OR(...) is TRUE if any test is TRUE. Call the customer if the delivery was late OR rated 2 or less.",
       [blk(_dl, ["DeliveryID", "Rider", "Status", "Rating"])],
       [('First delivery =OR({Status@1}="Late",{Rating@1}<=2)', '=OR({Status@1}="Late",{Rating@1}<=2)', "gen"),
        ("Second delivery", '=OR({Status@2}="Late",{Rating@2}<=2)', "gen")]),
    fx("2.8.26", "NOT", "=NOT flips TRUE and FALSE: patients who were NOT readmitted.", [blk(HOSP.head(15), ["PatientID", "Ward", "Diagnosis", "Readmitted"])],
       [('First patient =NOT({Readmitted@1}="Yes")', '=NOT({Readmitted@1}="Yes")', "gen")]),
    fx("2.8.27", "IFERROR", "=IFERROR(formula, fallback). Billboards and TV have 0 clicks, so cost per click divides by zero.",
       [blk(CAMP, ["Campaign", "Channel", "Spend", "Clicks"])],
       [("Billboard: ={Spend@3}/{Clicks@3} gives #DIV/0!; safe: =IFERROR({Spend@3}/{Clicks@3},\"no clicks\")", '=IFERROR({Spend@3}/{Clicks@3},"no clicks")', "gen"),
        ("Instagram (works) =IFERROR({Spend@2}/{Clicks@2},\"no clicks\")", '=IFERROR({Spend@2}/{Clicks@2},"no clicks")', "naira2")]),
    fx("2.8.28", "TEXT", "=TEXT(value, format) turns a number or date into formatted text: handy for labels.",
       [blk(_hot, ["BookingID", "CheckIn", "RoomType", "Revenue"], 12)],
       [('Day of the week =TEXT({CheckIn@1},"dddd")', '=TEXT({CheckIn@1},"dddd")', "gen"),
        ('Label ="Revenue: "&TEXT({Revenue@1},"₦#,##0")', '="Revenue: "&TEXT({Revenue@1},"₦#,##0")', "gen")]),
    fx("2.8.29", "CONCAT", "=CONCAT joins text (& does the same). Build a display name and a work email.", [blk(_st, ["StaffID", "Name", "Dept", "Location"])],
       [('=CONCAT({Name@1}," (",{Dept@1},")")', '=CONCAT({Name@1}," (",{Dept@1},")")', "gen"),
        ('Email =LOWER(SUBSTITUTE({Name@1}," ","."))&"@eteh.ng"', '=LOWER(SUBSTITUTE({Name@1}," ","."))&"@eteh.ng"', "gen")]),
    fx("2.8.30", "TEXTJOIN", "=TEXTJOIN(delimiter, ignore_empty, range) joins a list with a separator, skipping blanks. One line for the "
       "purchasing manager:", [blk(_flag)],
       [('Products to reorder =TEXTJOIN(", ",TRUE,{ToReorder:})', '=TEXTJOIN(", ",TRUE,{ToReorder:})', "gen")]),
])

TX = pd.DataFrame([["LAG-2025-1001-E", "Ikeja, Lagos", "  adaeze  okafor ", "0803 555 1201", "Adaeze.Okafor@GMAIL.com", "1200"],
                   ["IBD-2025-1002-G", "Bodija, Ibadan", "BABATUNDE adeyemi", "0805 555 1202", "b.adeyemi@yahoo.com", "950"],
                   ["ABJ-2025-1003-H", "Wuse, Abuja", "chinedu EZE", "0806 555 1203", "CHINEDU.EZE@outlook.com", "0045"],
                   ["PHC-2025-1004-F", "Trans-Amadi, Port Harcourt", "hauwa  bello", "0811 555 1208", "hauwa.b@gmail.com", "15000"],
                   ["ENU-2025-1005-E", "Ogui, Enugu", "  IFEOMA obi", "0812 555 1209", "ifeoma_obi@eteh.ng", "3,200"],
                   ["KAN-2025-1006-G", "Sabon Gari, Kano", "garba musa ", "0810 555 1207", "garba.musa@yahoo.com", "780"],
                   ["LAG-2025-1007-F", "Lekki, Lagos", "Tunde\nOjo", "0813 555 1210", "tunde.ojo@gmail.com", "64000"],
                   ["ABJ-2025-1008-H", "Garki, Abuja", "kemi ADEOLA", "0814 555 1211", "kemi.adeola@eteh.ng", "2500"]],
                  columns=["OrderCode", "Location", "Contact", "Phone", "Email", "Amount_text"])


def tx(*cols):
    return [blk(TX, list(cols))]


_ord = RETAIL.head(15)[["OrderID", "OrderDate", "Store"]].copy()
_ord.insert(3, "ProductID", [PRODUCTS.ProductID[PRODUCTS.Product == p].iloc[0] for p in RETAIL.head(15).Product])
_ord["Qty"] = RETAIL.head(15).Qty
HOL = pd.DataFrame([["Good Friday", D(2025, 4, 18)], ["Easter Monday", D(2025, 4, 21)], ["Workers' Day", D(2025, 5, 1)],
                    ["Democracy Day", D(2025, 6, 12)]], columns=["Holiday", "Date"])
_gov = GOV[["AppID", "Type", "Submitted", "TargetDays", "Completed"]].iloc[10:25].reset_index(drop=True)
_k = next(i for i, r in _gov.iterrows() if any(r.Submitted <= h <= r.Completed for h in HOL.Date)) + 1
EXAM = pd.DataFrame([["CSC 201", 2025, 6, 9], ["ECO 203", 2025, 6, 10], ["LAW 211", 2025, 6, 12], ["ENG 205", 2025, 6, 16], ["MCB 207", 2025, 6, 18],
                     ["CVE 209", 2025, 6, 20], ["HIS 213", 2025, 6, 23], ["EEE 215", 2025, 6, 25]], columns=["Course", "Year", "Month", "Day"])
_ldef = LOANS[LOANS.Status == "Default"]
B = M("2.8B Functions 31-61", "Module 2.8 Functions 31 to 61", [
    fx("2.8.31", "LEFT", "=LEFT(text, n) takes n characters from the left. OrderCode = city-year-number-category.", tx("OrderCode", "Location"),
       [("City code =LEFT({OrderCode@1},3)", "=LEFT({OrderCode@1},3)", "gen")]),
    fx("2.8.32", "RIGHT", "=RIGHT(text, n) takes n characters from the right.", tx("OrderCode", "Phone"),
       [("Category letter =RIGHT({OrderCode@1},1)", "=RIGHT({OrderCode@1},1)", "gen"), ("Last 4 digits of the phone =RIGHT({Phone@1},4)", "=RIGHT({Phone@1},4)", "gen")]),
    fx("2.8.33", "MID", "=MID(text, start, n) takes characters from the middle.", tx("OrderCode"),
       [("Year =MID({OrderCode@1},5,4)", "=MID({OrderCode@1},5,4)", "gen"), ("Order number =MID({OrderCode@1},10,4)", "=MID({OrderCode@1},10,4)", "gen")]),
    fx("2.8.34", "LEN", "=LEN counts characters, spaces included. A Nigerian mobile number has 11 digits.", tx("Contact", "Phone"),
       [("=LEN({Phone@1})", "=LEN({Phone@1})", "int"), ('Digits only =LEN(SUBSTITUTE({Phone@1}," ",""))', '=LEN(SUBSTITUTE({Phone@1}," ",""))', "int"),
        ("=LEN({Contact@1}) (the spaces count)", "=LEN({Contact@1})", "int")]),
    fx("2.8.35", "FIND", "=FIND(find, text) gives the position; case-sensitive.", tx("Location", "Email"),
       [('Position of the comma =FIND(",",{Location@1})', '=FIND(",",{Location@1})', "int"),
        ('Area before the comma =LEFT({Location@1},FIND(",",{Location@1})-1)', '=LEFT({Location@1},FIND(",",{Location@1})-1)', "gen")]),
    fx("2.8.36", "SEARCH", "=SEARCH is like FIND but ignores case and allows wildcards.", tx("Location", "Email"),
       [('=SEARCH("lagos",{Location@1})', '=SEARCH("lagos",{Location@1})', "int"),
        ('Gmail user? =ISNUMBER(SEARCH("gmail",{Email@1}))', '=ISNUMBER(SEARCH("gmail",{Email@1}))', "gen")]),
    fx("2.8.37", "SUBSTITUTE", "=SUBSTITUTE(text, old, new) swaps every copy of some text.", tx("OrderCode", "Phone"),
       [('Phone without spaces =SUBSTITUTE({Phone@1}," ","")', '=SUBSTITUTE({Phone@1}," ","")', "gen"),
        ('Code with slashes =SUBSTITUTE({OrderCode@1},"-","/")', '=SUBSTITUTE({OrderCode@1},"-","/")', "gen")]),
    fx("2.8.38", "REPLACE", "=REPLACE(text, start, n, new) overwrites by position: mask a phone number before sharing a report.", tx("Phone"),
       [('=REPLACE({Phone@1},6,3,"***")', '=REPLACE({Phone@1},6,3,"***")', "gen")]),
    fx("2.8.39", "TRIM", "=TRIM removes outside spaces and doubled inside spaces.", tx("Contact"),
       [("=TRIM({Contact@1})", "=TRIM({Contact@1})", "gen"), ("=TRIM({Contact@4})", "=TRIM({Contact@4})", "gen")]),
    fx("2.8.40", "CLEAN", "=CLEAN removes non-printing characters such as line breaks (CHAR(10)). Row 7 has one.", tx("Contact"),
       [("=CLEAN({Contact@7})", "=CLEAN({Contact@7})", "gen"), ('Better: =TRIM(SUBSTITUTE({Contact@7},CHAR(10)," "))', '=TRIM(SUBSTITUTE({Contact@7},CHAR(10)," "))', "gen")]),
    fx("2.8.41", "PROPER", "=PROPER capitalises each word.", tx("Contact"),
       [("=PROPER(TRIM({Contact@1}))", "=PROPER(TRIM({Contact@1}))", "gen"), ("=PROPER(TRIM({Contact@3}))", "=PROPER(TRIM({Contact@3}))", "gen")]),
    fx("2.8.42", "UPPER", "=UPPER makes capitals.", tx("Location", "Contact"),
       [("=UPPER(TRIM({Contact@2}))", "=UPPER(TRIM({Contact@2}))", "gen")]),
    fx("2.8.43", "LOWER", "=LOWER makes small letters: emails should be stored in lower case.", tx("Email"),
       [("=LOWER({Email@1})", "=LOWER({Email@1})", "gen"), ("=LOWER({Email@3})", "=LOWER({Email@3})", "gen")]),
    fx("2.8.44", "VALUE", "=VALUE turns number-looking text into a number.", tx("OrderCode", "Amount_text"),
       [("=VALUE({Amount_text@1})", "=VALUE({Amount_text@1})", "int"), ("=VALUE({Amount_text@3})", "=VALUE({Amount_text@3})", "int"),
        ("With a comma =VALUE({Amount_text@5})", "=VALUE({Amount_text@5})", "int")]),
    fx("2.8.45", "TEXTBEFORE", "TEXTBEFORE is a Microsoft 365 function (not in Excel 2021). In Excel 2021 use LEFT + FIND for the same result.",
       tx("Email"), [('Username before @ (2021 way) =LEFT({Email@1},FIND("@",{Email@1})-1)', '=LEFT({Email@1},FIND("@",{Email@1})-1)', "gen")]),
    fx("2.8.46", "TEXTAFTER", "TEXTAFTER is a Microsoft 365 function (not in Excel 2021). In Excel 2021 use MID + FIND.", tx("Email"),
       [('Domain after @ (2021 way) =LOWER(MID({Email@1},FIND("@",{Email@1})+1,100))', '=LOWER(MID({Email@1},FIND("@",{Email@1})+1,100))', "gen")]),
    fx("2.8.47", "TODAY", "=TODAY() is today's date; it changes every day (and every recalculation).", None,
       [dict(label="=TODAY()", formula="=TODAY()", fmt="date", ans="today's date"),
        dict(label="Days to 31 Dec 2026: =DATE(2026,12,31)-TODAY()", formula="=DATE(2026,12,31)-TODAY()", fmt="int", ans="changes daily")]),
    fx("2.8.48", "NOW", "=NOW() is today's date AND the time.", None,
       [dict(label="=NOW()", formula="=NOW()", fmt="dt", ans="date and time now")]),
    fx("2.8.49", "DATE", "=DATE(year, month, day) builds a real date. The exam timetable stores the parts in separate columns.", [blk(EXAM)],
       [("First exam =DATE({Year@1},{Month@1},{Day@1})", "=DATE({Year@1},{Month@1},{Day@1})", "date"),
        ("Last day of June =DATE(2025,7,0)", "=DATE(2025,7,0)", "date")]),
    fx("2.8.50", "DATEDIF", "=DATEDIF(start, end, unit): \"y\" years, \"m\" months, \"d\" days. (Hidden: type it, no tooltip appears.) "
       "Service length on 30 June 2025:", [blk(_st, ["StaffID", "Name", "HireDate"])],
       [('Years =DATEDIF({HireDate@1},DATE(2025,6,30),"y")', '=DATEDIF({HireDate@1},DATE(2025,6,30),"y")', "int"),
        ('Months =DATEDIF({HireDate@1},DATE(2025,6,30),"m")', '=DATEDIF({HireDate@1},DATE(2025,6,30),"m")', "int")]),
    fx("2.8.51", "EOMONTH", "=EOMONTH(date, months) gives the last day of a month. Corporate invoices are due at the end of the next month.",
       [blk(RETAIL, ["OrderID", "OrderDate", "Store", "Sales"], 12)],
       [("End of the order month =EOMONTH({OrderDate@1},0)", "=EOMONTH({OrderDate@1},0)", "date"),
        ("Invoice due =EOMONTH({OrderDate@1},1)", "=EOMONTH({OrderDate@1},1)", "date")]),
    fx("2.8.52", "NETWORKDAYS", "=NETWORKDAYS(start, end, [holidays]) counts Monday-Friday days. Permit processing time in working days.",
       [blk(_gov, caption="Applications"), blk(HOL, caption="Public holidays 2025")],
       [(f"Application {_gov.AppID[_k - 1]} =NETWORKDAYS({{1:Submitted@{_k}}},{{1:Completed@{_k}}})", f"=NETWORKDAYS({{1:Submitted@{_k}}},{{1:Completed@{_k}}})", "int"),
        (f"With holidays =NETWORKDAYS({{1:Submitted@{_k}}},{{1:Completed@{_k}}},{{2:Date:}})", f"=NETWORKDAYS({{1:Submitted@{_k}}},{{1:Completed@{_k}}},{{2:Date:}})", "int")]),
    fx("2.8.53", "WORKDAY", "=WORKDAY(start, days, [holidays]) is the date after n working days: the promised completion date.",
       [blk(_gov, caption="Applications"), blk(HOL, caption="Public holidays 2025")],
       [(f"Due date, {_gov.AppID[_k - 1]} =WORKDAY({{1:Submitted@{_k}}},{{1:TargetDays@{_k}}},{{2:Date:}})", f"=WORKDAY({{1:Submitted@{_k}}},{{1:TargetDays@{_k}}},{{2:Date:}})", "date"),
        ("Without the holidays (one or two days earlier)", f"=WORKDAY({{1:Submitted@{_k}}},{{1:TargetDays@{_k}}})", "date")]),
    fx("2.8.54", "VLOOKUP", "=VLOOKUP(value, table, column_number, FALSE). FALSE = exact match. Looks to the RIGHT only. Order lines carry a "
       "ProductID; the price lives in the product list.", [blk(_ord, caption="Order lines"), blk(PRODUCTS, caption="Product list")],
       [("Price of the first line =VLOOKUP({1:ProductID@1},{2:ProductID}{2:1}:{2:UnitCost}{2:n},4,FALSE)",
         "=VLOOKUP({1:ProductID@1},{2:ProductID}{2:1}:{2:UnitCost}{2:n},4,FALSE)", "naira"),
        ("Product name =VLOOKUP({1:ProductID@1},{2:ProductID}{2:1}:{2:UnitCost}{2:n},2,FALSE)",
         "=VLOOKUP({1:ProductID@1},{2:ProductID}{2:1}:{2:UnitCost}{2:n},2,FALSE)", "gen")]),
    fx("2.8.55", "XLOOKUP", "=XLOOKUP(value, lookup_column, return_column, [if_not_found]): any direction, built-in 'not found'.",
       [blk(_st, ["StaffID", "Name", "Dept", "Grade", "MonthlySalary"])],
       [(f"Salary of {_st.StaffID.iloc[4]} =XLOOKUP(\"{_st.StaffID.iloc[4]}\",{{StaffID:}},{{MonthlySalary:}})",
         f'=XLOOKUP("{_st.StaffID.iloc[4]}",{{StaffID:}},{{MonthlySalary:}})', "naira"),
        (f"Who is {_st.Name.iloc[7]}? (looks LEFT for the ID)", f'=XLOOKUP("{_st.Name.iloc[7]}",{{Name:}},{{StaffID:}})', "gen"),
        ("Missing ID", '=XLOOKUP("EMP-999",{StaffID:},{Name:},"not found")', "gen")]),
    fx("2.8.56", "INDEX", "=INDEX(range, row, [column]) returns the value at a position.", [blk(CAMP)],
       [("3rd campaign =INDEX({Campaign:},3)", "=INDEX({Campaign:},3)", "gen"),
        ("Row 5, column 6 of the table =INDEX({Campaign}{1}:{Sales}{n},5,6)", "=INDEX({Campaign}{1}:{Sales}{n},5,6)", "int")]),
    fx("2.8.57", "MATCH", "=MATCH(value, range, 0) returns the POSITION. Always type the 0.", [blk(STORES)],
       [('Position of Garki =MATCH("Garki",{Store:},0)', '=MATCH("Garki",{Store:},0)', "int"),
        ('INDEX + MATCH: floor area of Ogui =INDEX({FloorSqm:},MATCH("Ogui",{Store:},0))', '=INDEX({FloorSqm:},MATCH("Ogui",{Store:},0))', "int")]),
    fx("2.8.58", "FILTER", "=FILTER(range, condition) returns matching rows and SPILLS down. Keep the cells below empty.",
       [blk(LOANS, ["LoanID", "Branch", "Sector", "LoanAmount", "Status"])],
       [dict(label='Defaulted loans =FILTER({LoanID:},{Status:}="Default")', formula='=FILTER({LoanID:},{Status:}="Default")', spill=True),
        dict(label='Ikeja loans above ₦5m =FILTER({LoanID:},({Branch:}="Ikeja")*({LoanAmount:}>5000000))',
             formula='=FILTER({LoanID:},({Branch:}="Ikeja")*({LoanAmount:}>5000000))', spill=True)]),
    fx("2.8.59", "UNIQUE", "=UNIQUE(range) lists each value once.", [blk(_r30, ["OrderID", "Store", "Category", "Payment"])],
       [dict(label="Payment methods =UNIQUE({Payment:})", formula="=UNIQUE({Payment:})", spill=True),
        ("How many stores sold =ROWS(UNIQUE({Store:}))", "=ROWS(UNIQUE({Store:}))", "int")]),
    fx("2.8.60", "SORT", "=SORT(range, [column], [order]); -1 = largest first.", [blk(_farm, ["FarmID", "Crop", "YieldTonnes"], 10)],
       [dict(label="Yields, largest first =SORT({YieldTonnes:},1,-1)", formula="=SORT({YieldTonnes:},1,-1)", fmt="dec1", spill=True),
        dict(label="Farm IDs Z to A =SORT({FarmID:},1,-1)", formula="=SORT({FarmID:},1,-1)", spill=True)]),
    fx("2.8.61", "SORTBY", "=SORTBY(range, by_range, order) sorts by another column you do not show: names ranked by salary.",
       [blk(_st, ["Name", "Dept", "MonthlySalary"], 10)],
       [dict(label="Names by salary =SORTBY({Name:},{MonthlySalary:},-1)", formula="=SORTBY({Name:},{MonthlySalary:},-1)", spill=True)]),
])

MODULES = [A, B]
