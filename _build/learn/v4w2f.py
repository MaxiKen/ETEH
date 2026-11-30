"""Edition 4 · Week 2 · Module 2.8B: the 61 analytical functions, 31-61 (LEFT … SORTBY).

Each function: definition, practical, worked example on a real cell (Data_Sales25, Data_Dirty25, Data_Adm23, Data_Stores),
then "same steps" questions on other cells. XLOOKUP, FILTER, UNIQUE, SORT and SORTBY are live (Excel 2021), each beside the
classic method; TEXTBEFORE / TEXTAFTER (Microsoft 365 / 2024 only) are typed results beside a live LEFT/MID + FIND version.
New live functions shown in a worked row before use: SEARCH, REPLACE, TODAY, NOW, DATEDIF, EOMONTH, NETWORKDAYS, WORKDAY,
INDEX, MATCH.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from v4w2k import A, DR, S25, ST, N, practical
from t2common import serial

S = S25
SC = dict(zip(S.columns, "ABCDEFGHIJKLMNOPQRS"))
DC = dict(zip(DR.columns, "ABCDEFGHIJKLMNOPQRSTU"))
AC = dict(zip(A.columns, "ABCDEFGHIJKLMN"))
STC = dict(zip(ST.columns, "ABCDEFGHIJ"))


def s(col, r):
    return f"Data_Sales25!{SC[col]}{r}"


def sv(col, r):
    return S[col].iloc[r - 2]


def d(col, r):
    return f"Data_Dirty25!{DC[col]}{r}"


def dv(col, r):
    return DR[col][r - 2]


def a(col, r):
    return f"Data_Adm23!{AC[col]}{r}"


def av(col, r):
    return A[col].iloc[r - 2]


def st(col, r):
    return f"Data_Stores!{STC[col]}{r}"


def stv(col, r):
    return ST[col].iloc[r - 2]


def nwd(d1, d2):
    return int(np.busday_count(pd.Timestamp(d1).date(), (pd.Timestamp(d2) + pd.Timedelta(days=1)).date()))


def eom(t, k):
    return (pd.Timestamp(t) + pd.offsets.MonthEnd(0) + pd.offsets.MonthEnd(k)) if k else pd.Timestamp(t) + pd.offsets.MonthEnd(0)


def short(m, q, ans, why, data=None):
    m.short(q, ans, why, data=data)


def m28b(m, k):
    # ------------------------------------------------------------------ 2.8.31 LEFT
    m.sec("2.8.31", "LEFT")
    m.say("=LEFT(text, [num_chars]) returns the first num_chars characters: codes at the start of an ID. The result is TEXT, even "
          "when it looks like a number.")
    practical(m, "Category code from Product_ID", [
        f"Data_Sales25 column {SC['Product_ID']} holds Product_ID, e.g. {sv('Product_ID', 2)}.",
        f"=LEFT({s('Product_ID', 2)},3) returns the first 3 characters.",
        f"On Order_ID ({sv('Order_ID', 2)}) LEFT(…,2) gives the prefix SM (worked example)."])
    m.worked([("Category code", f"=LEFT({s('Product_ID', 2)},3)", sv("Product_ID", 2)[:3], "gen", sv("Product_ID", 2)),
              ("Order prefix", f"=LEFT({s('Order_ID', 2)},2)", sv("Order_ID", 2)[:2], "gen", sv("Order_ID", 2))],
             label="Worked example: LEFT")
    for r in [4, 7]:
        short(m, f"Same steps: =LEFT({s('Product_ID', r)},3) on {sv('Product_ID', r)}.", sv("Product_ID", r)[:3], "First 3.", "tSales25")
    short(m, f"Same steps with 6 characters: =LEFT({s('Product_ID', 9)},6).", sv("Product_ID", 9)[:6], "First 6.", "tSales25")
    short(m, f"Same steps on a store name: =LEFT({st('Store_Name', 5)},13).", stv("Store_Name", 5)[:13], "First 13.", "tStores")
    m.tf("=LEFT(\"2025-01\",4) returns the number 2025.", False, "It returns the text '2025'.")

    # ------------------------------------------------------------------ 2.8.32 RIGHT
    m.sec("2.8.32", "RIGHT")
    m.say("=RIGHT(text, [num_chars]) returns the last num_chars characters: numbers at the end of an ID. Wrap it in VALUE to get a "
          "real number.")
    o = sv("Order_ID", 2)
    practical(m, "The order number at the end of Order_ID", [
        f"{s('Order_ID', 2)} = {o}. =RIGHT(…,6) returns '{o[-6:]}' as text.",
        "=VALUE(RIGHT(…,6)) turns it into a number you can sort numerically.",
        "Worked example below."])
    m.worked([("Order number (text)", f"=RIGHT({s('Order_ID', 2)},6)", o[-6:], "gen", ""),
              ("Order number (number)", f"=VALUE(RIGHT({s('Order_ID', 2)},6))", int(o[-6:]), "gen", "")],
             label="Worked example: RIGHT")
    for r in [3, 5]:
        m.num(f"Same steps: =VALUE(RIGHT({s('Order_ID', r)},6)).", int(sv("Order_ID", r)[-6:]), "Last 6 as a number.",
              formula=f"=VALUE(RIGHT({s('Order_ID', r)},6))", data="tSales25")
    short(m, f"Same steps on Product_ID: =RIGHT({s('Product_ID', 6)},8).", sv("Product_ID", 6)[-8:], "Item number.", "tSales25")
    short(m, f"Same steps on Episode_ID: =RIGHT({a('Episode_ID', 2)},5).", av("Episode_ID", 2)[-5:], "Last 5.", "tAdm23")

    # ------------------------------------------------------------------ 2.8.33 MID
    m.sec("2.8.33", "MID")
    m.say("=MID(text, start_num, num_chars) returns num_chars characters starting at position start_num. Count positions from 1: in "
          "SM-2025-…, S is 1, M is 2, the dash is 3, so the year starts at 4.")
    practical(m, "The year inside Order_ID, the sub-code inside Product_ID", [
        f"=MID({s('Order_ID', 2)},4,4) returns the year.",
        f"=MID({s('Product_ID', 2)},5,2) returns the sub-category code.",
        "Worked example below."])
    m.worked([("Year inside Order_ID", f"=MID({s('Order_ID', 2)},4,4)", o[3:7], "gen", o),
              ("Sub-category code", f"=MID({s('Product_ID', 2)},5,2)", sv("Product_ID", 2)[4:6], "gen", sv("Product_ID", 2))],
             label="Worked example: MID")
    for r in [11, 12]:
        short(m, f"Same steps: =MID({s('Product_ID', r)},5,2) on {sv('Product_ID', r)}.", sv("Product_ID", r)[4:6], "Sub-code.", "tSales25")
    short(m, f"Same steps on Episode_ID: =MID({a('Episode_ID', 3)},4,4).", av("Episode_ID", 3)[3:7], "The year.", "tAdm23")
    short(m, f"Same steps on Customer_ID: =MID({s('Customer_ID', 2)},5,4).", sv("Customer_ID", 2)[4:8], "The customer number.", "tSales25")

    # ------------------------------------------------------------------ 2.8.34 LEN
    m.sec("2.8.34", "LEN")
    m.say("=LEN(text) returns the number of characters, spaces included. It detects extra spaces and wrong-length codes.")
    practical(m, "Normal and abnormal lengths", [
        f"=LEN({s('Product_ID', 2)}): every Product_ID has 15 characters.",
        f"=LEN({d('Zone', 2)}) on the dirty Zone ' North-Central': one more than the clean 13.",
        "Worked example below."])
    m.worked([("Normal Product_ID", f"=LEN({s('Product_ID', 2)})", 15, "int", ""),
              ("Dirty Zone with a leading space", f"=LEN({d('Zone', 2)})", len(dv("Zone", 2)), "int", repr(dv("Zone", 2)))],
             label="Worked example: LEN")
    m.num(f"Same steps: =LEN({s('Order_ID', 2)}).", len(o), "Order_IDs have 14 characters.", formula=f"=LEN({s('Order_ID', 2)})",
          data="tSales25")
    m.num(f"Same steps: =LEN({st('Store_Name', 11)}).", len(stv("Store_Name", 11)), stv("Store_Name", 11) + ".",
          formula=f"=LEN({st('Store_Name', 11)})", data="tStores")
    m.num(f"Same steps on a dirty Zone: =LEN({d('Zone', 35)}).", len(dv("Zone", 35)), repr(dv("Zone", 35)) + ": trailing spaces.",
          formula=f"=LEN({d('Zone', 35)})", data="tDirty25")
    m.num(f"Same steps: =LEN({a('Episode_ID', 2)}).", len(av("Episode_ID", 2)), "13 characters.", formula=f"=LEN({a('Episode_ID', 2)})",
          data="tAdm23")

    # ------------------------------------------------------------------ 2.8.35 FIND
    p = "FUR-FU-10003878"
    m.sec("2.8.35", "FIND")
    m.say("=FIND(find_text, within_text, [start_num]) returns the POSITION of find_text. It is case-sensitive and allows no "
          "wildcards. Use it to locate a delimiter so LEFT, MID or RIGHT can cut at it. Not found gives #VALUE!.")
    practical(m, "First and second dash", [
        f"=FIND(\"-\",\"{p}\") gives 4.",
        "Start the second search one after the first: =FIND(\"-\",text,FIND(\"-\",text)+1) gives 7.",
        "Case matters: FIND(\"chair\",\"Task Swivel Chair\") is #VALUE! (worked example)."])
    m.worked([("First dash", f'=FIND("-","{p}")', 4, "int", ""),
              ("Second dash", f'=FIND("-","{p}",FIND("-","{p}")+1)', 7, "int", ""),
              ("Space in a store name", f'=FIND(" ",{st("Store_Name", 2)})', stv("Store_Name", 2).index(" ") + 1, "int", stv("Store_Name", 2))],
             label="Worked example: FIND")
    for r in [5, 7]:
        m.num(f"Same steps: =FIND(\" \",{st('Store_Name', r)}) on {stv('Store_Name', r)}.", stv("Store_Name", r).index(" ") + 1, "Position.",
              formula=f'=FIND(" ",{st("Store_Name", r)})', data="tStores")
    m.num(f"Same steps: the dash in {stv('Store_Name', 11)}. =FIND(\"-\",{st('Store_Name', 11)}).", stv("Store_Name", 11).index("-") + 1,
          "Position of '-'.", formula=f'=FIND("-",{st("Store_Name", 11)})', data="tStores")
    m.num(f"Same steps: the second dash in {sv('Order_ID', 2)}.", 8, "=FIND(\"-\",cell,FIND(\"-\",cell)+1).",
          formula=f'=FIND("-",{s("Order_ID", 2)},FIND("-",{s("Order_ID", 2)})+1)', data="tSales25")
    m.mc("What does FIND return when the text is not there?", ["#VALUE!", "0", "#N/A", "FALSE"], "A", "An error.")

    # ------------------------------------------------------------------ 2.8.36 SEARCH
    pn = "Office Star - Contemporary Task Swivel Chair"
    chair_any = int(S.Product_Name.str.lower().str.contains("chair").sum())
    chair_lc = int(S.Product_Name.str.contains("chair").sum())
    m.sec("2.8.36", "SEARCH")
    m.say("=SEARCH(find_text, within_text, [start_num]) is FIND WITHOUT case-sensitivity, and it allows wildcards. Use it for "
          "keyword searches in names and descriptions.")
    practical(m, "Find 'chair' whatever its case", [
        f"=SEARCH(\"chair\",\"{pn}\") gives the position of 'Chair'.",
        "FIND would give #VALUE! because of the capital C.",
        "Counting lines that mention chair: COUNTIF with \"*chair*\" (not case-sensitive) (worked example)."])
    m.worked([("Position of 'chair'", f'=SEARCH("chair","{pn}")', pn.lower().index("chair") + 1, "int", ""),
              ("Lines mentioning chair, any case", '=COUNTIF(tSales25[Product_Name],"*chair*")', chair_any, "int",
               f"FIND-style, lower-case only: {chair_lc}")],
             label="Worked example: SEARCH")
    for txt, kw in [("Global Deluxe Stacking Chair, Gray", "stacking"), ("Hon Pagoda Stacking Chairs", "PAGODA")]:
        m.num(f"Same steps: =SEARCH(\"{kw}\",\"{txt}\").", txt.lower().index(kw.lower()) + 1, "Position, any case.",
              formula=f'=SEARCH("{kw}","{txt}")')
    m.num(f"Same steps on a cell: =SEARCH(\"-\",{st('Store_Name', 3)}).", stv("Store_Name", 3).index("-") + 1, "Position.",
          formula=f'=SEARCH("-",{st("Store_Name", 3)})', data="tStores")
    m.num("Same steps with COUNTIF: lines mentioning 'binder'.", int(S.Product_Name.str.lower().str.contains("binder").sum()),
          '=COUNTIF(tSales25[Product_Name],"*binder*").', formula='=COUNTIF(tSales25[Product_Name],"*binder*")', data="tSales25")
    m.pick("Which is case-sensitive?", ["FIND", "SEARCH"], "FIND", "SEARCH ignores case.")

    # ------------------------------------------------------------------ 2.8.37 SUBSTITUTE
    m.sec("2.8.37", "SUBSTITUTE")
    m.say("=SUBSTITUTE(text, old_text, new_text, [instance_num]) replaces text by MATCHING it: removing ₦ and commas, swapping "
          "CHAR(160) for a space. The optional instance_num replaces only that occurrence.")
    practical(m, "Strip ₦, swap a dash", [
        "=SUBSTITUTE(\"₦239,240\",\"₦\",\"\") removes the symbol.",
        f"=SUBSTITUTE({s('Order_ID', 2)},\"-\",\"/\") swaps every dash; with instance 2 only the second.",
        "Worked example below."])
    m.worked([("Symbol removed", '=SUBSTITUTE("₦239,240","₦","")', "239,240", "gen", ""),
              ("Every dash swapped", f'=SUBSTITUTE({s("Order_ID", 2)},"-","/")', o.replace("-", "/"), "gen", ""),
              ("Only the 2nd dash", f'=SUBSTITUTE({s("Order_ID", 2)},"-","/",2)', o[:7] + "/" + o[8:], "gen", "")],
             label="Worked example: SUBSTITUTE")
    short(m, f"Same steps: =SUBSTITUTE({s('Product_ID', 3)},\"-\",\"\").", sv("Product_ID", 3).replace("-", ""), "Dashes removed.", "tSales25")
    short(m, f"Same steps with instance 1: =SUBSTITUTE({s('Product_ID', 3)},\"-\",\" \",1).", sv("Product_ID", 3).replace("-", " ", 1),
          "Only the first dash.", "tSales25")
    short(m, f"Same steps: =SUBSTITUTE({st('Store_Name', 2)},\" - \",\", \").", stv("Store_Name", 2).replace(" - ", ", "), "Swap.", "tStores")
    m.num(f"Same steps then VALUE: =VALUE(SUBSTITUTE({s('Order_ID', 2)},\"SM-2025-\",\"\")).", int(o[8:]), "Number left.",
          formula=f'=VALUE(SUBSTITUTE({s("Order_ID", 2)},"SM-2025-",""))', data="tSales25")

    # ------------------------------------------------------------------ 2.8.38 REPLACE
    m.sec("2.8.38", "REPLACE")
    m.say("=REPLACE(old_text, start_num, num_chars, new_text) replaces characters by POSITION: masking part of a phone number, "
          "swapping a year. REPLACE works by position; SUBSTITUTE by matching text.")
    practical(m, "Mask a phone, swap a year", [
        "=REPLACE(\"07083197857\",5,4,\"****\") hides characters 5-8.",
        f"=REPLACE({s('Order_ID', 2)},4,4,\"2026\") swaps the year.",
        "Worked example below."])
    m.worked([("Masked phone", '=REPLACE("07083197857",5,4,"****")', "0708****857", "gen", ""),
              ("Year swapped", f'=REPLACE({s("Order_ID", 2)},4,4,"2026")', o[:3] + "2026" + o[7:], "gen", "")],
             label="Worked example: REPLACE")
    short(m, 'Same steps: =REPLACE("08129876543",5,4,"****").', "0812****543", "Characters 5-8 hidden.")
    short(m, f"Same steps: =REPLACE({s('Order_ID', 3)},4,4,\"2024\").", sv("Order_ID", 3)[:3] + "2024" + sv("Order_ID", 3)[7:], "Year swapped.",
          "tSales25")
    short(m, f"Same steps: =REPLACE({s('Product_ID', 2)},1,3,\"XXX\").", "XXX" + sv("Product_ID", 2)[3:], "First 3 replaced.", "tSales25")
    m.pick("Which function replaces by position?", ["REPLACE", "SUBSTITUTE"], "REPLACE", "SUBSTITUTE matches text.")

    # ------------------------------------------------------------------ 2.8.39 TRIM
    m.sec("2.8.39", "TRIM")
    m.say("=TRIM(text) removes leading and trailing spaces and reduces inner runs of spaces to one: the first fix for any imported "
          "text. It does not remove CHAR(160): substitute it first.")
    practical(m, "Trim, and see the difference with LEN", [
        "=TRIM(\"  South-West \") returns South-West.",
        "Inner runs: =TRIM(\"Lagos   -   Ikeja\") returns 'Lagos - Ikeja'.",
        "LEN before minus LEN after = spaces removed (worked example)."])
    m.worked([("Spaces removed", '=TRIM("  South-West ")', "South-West", "gen", ""),
              ("Characters removed from the dirty Zone", f"=LEN({d('Zone', 33)})-LEN(TRIM({d('Zone', 33)}))",
               len(dv("Zone", 33)) - len(dv("Zone", 33).strip()), "int", repr(dv("Zone", 33)))],
             label="Worked example: TRIM")
    for r in [27, 50]:
        m.num(f"Same steps: characters removed from {d('Zone', r)}.", len(dv("Zone", r)) - len(dv("Zone", r).strip()), "LEN − LEN(TRIM).",
              formula=f"=LEN({d('Zone', r)})-LEN(TRIM({d('Zone', r)}))", data="tDirty25")
    m.num('Same steps on typed text: =LEN(TRIM("Lagos   -   Ikeja")).', 13, "'Lagos - Ikeja'.", formula='=LEN(TRIM("Lagos   -   Ikeja"))')
    m.tf("After TRIM, a name that had CHAR(160) between its words is clean.", False, "TRIM leaves CHAR(160): substitute it first.")

    # ------------------------------------------------------------------ 2.8.40 CLEAN
    m.sec("2.8.40", "CLEAN")
    m.say("=CLEAN(text) removes non-printing characters with codes 0-31, such as the line feed CHAR(10): text from systems and web "
          "pages.")
    lf = [i + 2 for i, v in enumerate(DR.Customer_Name) if isinstance(v, str) and "\n" in v]
    practical(m, "Remove a line feed", [
        f"{d('Customer_Name', lf[0])} ends with a line feed: LEN counts it.",
        "LEN(CLEAN(cell)) is one less.",
        "Worked example below."])
    m.worked([("Characters with the line feed", f"=LEN({d('Customer_Name', lf[0])})", len(dv("Customer_Name", lf[0])), "int", ""),
              ("After CLEAN", f"=LEN(CLEAN({d('Customer_Name', lf[0])}))", len(dv("Customer_Name", lf[0]).replace("\n", "")), "int", "")],
             label="Worked example: CLEAN")
    for r in lf[1:4]:
        m.num(f"Same steps: =LEN(CLEAN({d('Customer_Name', r)})).", len(dv("Customer_Name", r).replace("\n", "")), "Line feed removed.",
              formula=f"=LEN(CLEAN({d('Customer_Name', r)}))", data="tDirty25")
    m.num("Same steps on typed text: =LEN(CLEAN(\"Ada\"&CHAR(10))).", 3, "The line feed goes.", formula='=LEN(CLEAN("Ada"&CHAR(10)))')

    # ------------------------------------------------------------------ 2.8.41 PROPER
    m.sec("2.8.41", "PROPER")
    m.say("=PROPER(text) capitalises the first letter of each word and lower-cases the rest. It gets acronyms wrong: 'PORT HARCOURT "
          "- GRA' becomes 'Port Harcourt - Gra'. Check the result against the store list.")
    practical(m, "Fix names typed in any case", [
        "=PROPER(\"lagos - ikeja\") returns Lagos - Ikeja.",
        "=PROPER(\"ADA OKAFOR\") returns Ada Okafor.",
        "Worked example below."])
    m.worked([("Fixed case", '=PROPER("lagos - ikeja")', "Lagos - Ikeja", "gen", ""),
              ("A shouted name", '=PROPER("ADA OKAFOR")', "Ada Okafor", "gen", "")],
             label="Worked example: PROPER")
    short(m, 'Same steps: =PROPER("onitsha - main market").', "Onitsha - Main Market", "Each word capitalised.")
    short(m, 'Same steps: =PROPER("PORT HARCOURT - GRA").', "Port Harcourt - Gra", "GRA spoiled: check against the list.")
    short(m, 'Same steps: =PROPER("mrs. ngozi o. eze").', "Mrs. Ngozi O. Eze", "Letters after a dot or space are capitalised.")

    # ------------------------------------------------------------------ 2.8.42 UPPER
    m.sec("2.8.42", "UPPER")
    m.say("=UPPER(text) converts text to capitals: codes, and comparing text whatever its case. Case fixes cannot fix spelling: "
          "Furnitre and Technolgy need a mapping table.")
    practical(m, "Capitals for codes and comparisons", [
        "=UPPER(TRIM(\"office supplies \")) returns OFFICE SUPPLIES.",
        "=UPPER(\"st05\") returns ST05.",
        "Worked example below."])
    m.worked([("Case and spaces", '=UPPER(TRIM("office supplies "))', "OFFICE SUPPLIES", "gen", ""),
              ("Store code", '=UPPER("st05")', "ST05", "gen", "")],
             label="Worked example: UPPER")
    short(m, 'Same steps: =UPPER(TRIM(" furniture")).', "FURNITURE", "Trim then capitals.")
    short(m, f"Same steps on a cell: =UPPER({st('City', 4)}).", stv("City", 4).upper(), "Capitals.", "tStores")
    m.yn('Does =UPPER("Furnitre")=UPPER("Furniture") return TRUE?', "No", "Spelling still differs.")

    # ------------------------------------------------------------------ 2.8.43 LOWER
    m.sec("2.8.43", "LOWER")
    m.say("=LOWER(text) converts text to lower case: emails, usernames, case-free keys.")
    practical(m, "A login ID from a name", [
        f"Manager in {st('Store_Manager', 2)}: {stv('Store_Manager', 2)}.",
        f"=LOWER(SUBSTITUTE({st('Store_Manager', 2)},\" \",\".\")) gives folake.adeyemi.",
        "Worked example below."])
    m.worked([("Login ID", f'=LOWER(SUBSTITUTE({st("Store_Manager", 2)}," ","."))', stv("Store_Manager", 2).replace(" ", ".").lower(), "gen", ""),
              ("Case-free comparison", '=LOWER("LAGOS - IKEJA")=LOWER("lagos - ikeja")', "TRUE", "gen", "")],
             label="Worked example: LOWER")
    for r in [5, 9]:
        short(m, f"Same steps: login ID for {st('Store_Manager', r)} ({stv('Store_Manager', r)}).",
              stv("Store_Manager", r).replace(" ", ".").lower(), "=LOWER(SUBSTITUTE(cell,\" \",\".\")).", "tStores")
    short(m, f"Same steps with an email: =LOWER(SUBSTITUTE({st('Store_Manager', 13)},\" \",\".\"))&\"@supermart.ng\".",
          stv("Store_Manager", 13).replace(" ", ".").lower() + "@supermart.ng", "Joined with &.", "tStores")

    # ------------------------------------------------------------------ 2.8.44 VALUE
    m.sec("2.8.44", "VALUE")
    m.say("=VALUE(text) converts text that looks like a number, date or time into a number: the last step of fixing numbers stored "
          "as text.")
    practical(m, "Convert text Sales", [
        "=VALUE(SUBSTITUTE(SUBSTITUTE(\"₦239,240\",\"₦\",\"\"),\",\",\"\")) returns 239240, a real number.",
        "VALUE also reads number text such as \"0.25\".",
        "Worked example below."])
    m.worked([("A real number", '=VALUE(SUBSTITUTE(SUBSTITUTE("₦239,240","₦",""),",",""))', 239240, N, ""),
              ("Number text", '=VALUE("0.25")', 0.25, "dec2", "")],
             label="Worked example: VALUE")
    m.num('Same steps: =VALUE(SUBSTITUTE(SUBSTITUTE("₦1,399,930","₦",""),",","")).', 1399930, "A real number.", fmt="naira",
          formula='=VALUE(SUBSTITUTE(SUBSTITUTE("₦1,399,930","₦",""),",",""))')
    m.num('Same steps: =VALUE("142000000")/1000000.', 142, "Number text, then arithmetic.", formula='=VALUE("142000000")/1000000')
    m.num(f"Same steps on an ID: =VALUE(MID({s('Order_ID', 4)},4,4)).", int(sv("Order_ID", 4)[3:7]), "The year as a number.",
          formula=f"=VALUE(MID({s('Order_ID', 4)},4,4))", data="tSales25")

    # ------------------------------------------------------------------ 2.8.45 TEXTBEFORE
    m.sec("2.8.45", "TEXTBEFORE")
    m.say("=TEXTBEFORE(text, delimiter, [instance_num], …) returns the text BEFORE a delimiter. It exists only in Microsoft 365 / Excel 2024, not in Excel 2021. "
          "In Excel 2021 use LEFT with FIND: =LEFT(text, FIND(delimiter, text)-1).")
    practical(m, "City before the comma, two ways", [
        "Microsoft 365: =TEXTBEFORE(\"Ikeja, Lagos\",\", \") returns Ikeja.",
        "Excel 2021: =LEFT(\"Ikeja, Lagos\",FIND(\",\",\"Ikeja, Lagos\")-1).",
        "Worked example below: the Microsoft 365 row is typed; the Excel 2021 row is live."])
    m.worked([("City (Microsoft 365)", '=TEXTBEFORE("Ikeja, Lagos",", ")', "Ikeja", "gen", "Typed result"),
              ("City (Excel 2021)", '=LEFT("Ikeja, Lagos",FIND(",","Ikeja, Lagos")-1)', "Ikeja", "gen", "Live"),
              ("Category code (Excel 2021)", f'=LEFT({s("Product_ID", 2)},FIND("-",{s("Product_ID", 2)})-1)', sv("Product_ID", 2)[:3], "gen", "")],
             label="Worked example: text before a delimiter")
    for r in [3, 6]:
        sn = stv("Store_Name", r)
        short(m, f"Same steps: the part of {st('Store_Name', r)} ({sn}) before ' - '.", sn.split(" - ")[0],
              "=LEFT(cell,FIND(\" - \",cell)-1) or TEXTBEFORE(cell,\" - \").", "tStores")
    short(m, f"Same steps: the part of {s('Order_ID', 5)} before the first dash.", "SM", "LEFT/FIND.", "tSales25")

    # ------------------------------------------------------------------ 2.8.46 TEXTAFTER
    m.sec("2.8.46", "TEXTAFTER")
    m.say("=TEXTAFTER(text, delimiter, [instance_num], …) returns the text AFTER a delimiter; instance -1 means the last one. It exists "
          "only in Microsoft 365 / Excel 2024. In Excel 2021 use MID with FIND: =MID(text, FIND(delimiter, text)+LEN(delimiter), 100).")
    practical(m, "State after the comma, two ways", [
        "Microsoft 365: =TEXTAFTER(\"Uyo, Akwa Ibom\",\", \") returns Akwa Ibom.",
        "Excel 2021: =MID(\"Uyo, Akwa Ibom\",FIND(\", \",\"Uyo, Akwa Ibom\")+2,100).",
        "Worked example below."])
    m.worked([("State (Microsoft 365)", '=TEXTAFTER("Uyo, Akwa Ibom",", ")', "Akwa Ibom", "gen", "Typed"),
              ("State (Excel 2021)", '=MID("Uyo, Akwa Ibom",FIND(", ","Uyo, Akwa Ibom")+2,100)', "Akwa Ibom", "gen", "Live"),
              ("Branch after ' - ' (Excel 2021)", f'=MID({st("Store_Name", 2)},FIND(" - ",{st("Store_Name", 2)})+3,100)',
               stv("Store_Name", 2).split(" - ")[1], "gen", "")],
             label="Worked example: text after a delimiter")
    for r in [7, 12]:
        sn = stv("Store_Name", r)
        short(m, f"Same steps: the part of {st('Store_Name', r)} ({sn}) after ' - '.", sn.split(" - ")[1], "MID/FIND or TEXTAFTER.", "tStores")
    short(m, f"Same steps: the surname of {st('Store_Manager', 6)} ({stv('Store_Manager', 6)}).", stv("Store_Manager", 6).split(" ")[-1],
          "Text after the space.", "tStores")

    # ------------------------------------------------------------------ 2.8.47 TODAY
    m.sec("2.8.47", "TODAY")
    m.say("=TODAY() returns the current date and recalculates whenever the workbook does: ages, days since, days until. Results "
          "change every day: type the date (Ctrl+;) when the value must stay fixed.")
    practical(m, "Days since the financial year ended", [
        "=TODAY() shows today's date.",
        "=TODAY()-DATE(2025,12,31) formatted as a number: days since FY end. It grows by 1 every day.",
        "For a fixed date, use DATE (worked example)."])
    m.worked([("Today", "(type =TODAY())", "(changes daily)", "gen", "Format as a date"),
              ("Days from FY end to 31 Mar 2026", "=DATE(2026,3,31)-DATE(2025,12,31)", 90, "int", "Fixed dates: no drift")],
             label="Worked example: TODAY and fixed dates")
    m.num("Same steps with fixed dates: days from 1 Jan 2025 to 31 Dec 2025.", 364, "=DATE(2025,12,31)-DATE(2025,1,1).",
          formula="=DATE(2025,12,31)-DATE(2025,1,1)")
    m.num("Same steps: days from the last 2025 order to 31 Dec 2025.", (pd.Timestamp(2025, 12, 31) - S.Order_Date.max()).days,
          "=DATE(2025,12,31)-MAX(tSales25[Order_Date]).", formula="=DATE(2025,12,31)-MAX(tSales25[Order_Date])", data="tSales25")
    m.pick("Which shortcut types today's date as a fixed value?", ["Ctrl+;", "Ctrl+Shift+;", "Ctrl+D", "F9"], "Ctrl+;", "Ctrl+; = date.")
    m.tf("A TODAY formula gives the same result tomorrow.", False, "It recalculates.")

    # ------------------------------------------------------------------ 2.8.48 NOW
    m.sec("2.8.48", "NOW")
    m.say("=NOW() returns the current date AND time: time stamps on dashboards. NOW()-TODAY() is the time only, as a fraction of a "
          "day (0.5 = midday).")
    practical(m, "A refresh time stamp", [
        "=\"Last refreshed: \"&TEXT(NOW(),\"dd-mmm-yyyy hh:mm\").",
        "Press F9: the time updates.",
        "Times are fractions of a day: 6 hours = 6/24 = 0.25 (worked example)."])
    m.worked([("Time stamp", '(type ="Last refreshed: "&TEXT(NOW(),"dd-mmm-yyyy hh:mm"))', "(changes)", "gen", ""),
              ("6 hours as a fraction of a day", "=6/24", 0.25, "dec2", "")],
             label="Worked example: NOW and time fractions")
    m.num("Same steps: 18 hours as a fraction of a day.", 0.75, "=18/24.", fmt="dec2", formula="=18/24")
    m.num("Same steps: 0.6 of a day in hours.", 14.4, "=0.6*24.", fmt="dec1", formula="=0.6*24")
    m.pick("Which key recalculates a NOW formula?", ["F9", "F2", "F4", "F11"], "F9", "F9 = calculate.")

    # ------------------------------------------------------------------ 2.8.49 DATE
    m.sec("2.8.49", "DATE")
    m.say("=DATE(year, month, day) builds a date from three numbers. Out-of-range months and days ROLL OVER: month 13 is January of "
          "the next year. It repairs text dates safely whatever the PC's settings (2.5.9).")
    practical(m, "Build and roll over", [
        "=DATE(2025,5,14) = 14 May 2025.",
        "=DATE(2025,13,1) = 1 Jan 2026 (month 13 rolls over).",
        "=DATE(2025,3,0) = the day before 1 March: 28 Feb 2025 (worked example)."])
    m.worked([("Month 13 rolls over", "=DATE(2025,13,1)", serial(pd.Timestamp(2026, 1, 1)), "date", ""),
              ("Day 0 = last day of the previous month", "=DATE(2025,3,0)", serial(pd.Timestamp(2025, 2, 28)), "date", "")],
             label="Worked example: DATE")
    m.num("Same steps: =DATE(2025,14,1).", serial(pd.Timestamp(2026, 2, 1)), "Month 14 = Feb 2026.", fmt="date", formula="=DATE(2025,14,1)")
    m.num("Same steps: =DATE(2025,5,0).", serial(pd.Timestamp(2025, 4, 30)), "Last day of April.", fmt="date", formula="=DATE(2025,5,0)")
    m.num("Same steps: =DATE(2025,12,32).", serial(pd.Timestamp(2026, 1, 1)), "Day 32 rolls into January.", fmt="date",
          formula="=DATE(2025,12,32)")
    m.num(f"Same steps from parts of a real date: =DATE(YEAR({s('Order_Date', 2)}),MONTH({s('Order_Date', 2)})+1,1).",
          serial(pd.Timestamp(2025, 2, 1)), "First of the next month.", fmt="date",
          formula=f"=DATE(YEAR({s('Order_Date', 2)}),MONTH({s('Order_Date', 2)})+1,1)", data="tSales25")

    # ------------------------------------------------------------------ 2.8.50 DATEDIF
    m.sec("2.8.50", "DATEDIF")
    m.say("=DATEDIF(start_date, end_date, unit) returns the gap in \"d\" days, \"m\" whole months or \"y\" whole years: ages, tenure, "
          "length of stay. It does not appear in autocomplete: type it in full. A start after the end gives #NUM!.")
    los = lambda r: (av("Discharge_Date", r) - av("Admit_Date", r)).days  # noqa: E731
    practical(m, "Length of stay for one admission", [
        f"Data_Adm23 row 2: {av('Episode_ID', 2)}, admitted {av('Admit_Date', 2):%d %b}, discharged {av('Discharge_Date', 2):%d %b}.",
        f"=DATEDIF({a('Admit_Date', 2)},{a('Discharge_Date', 2)},\"d\").",
        "Store tenure in whole years: DATEDIF(Opened, DATE(2025,12,31), \"y\") (worked example)."])
    def years(t0, t1):
        return t1.year - t0.year - ((t1.month, t1.day) < (t0.month, t0.day))
    fy = pd.Timestamp(2025, 12, 31)
    m.worked([("Length of stay", f'=DATEDIF({a("Admit_Date", 2)},{a("Discharge_Date", 2)},"d")', los(2), "int", av("Episode_ID", 2)),
              ("Ikeja's age at FY end, whole years", f'=DATEDIF({st("Opened", 2)},DATE(2025,12,31),"y")', years(stv("Opened", 2), fy), "int", "")],
             label="Worked example: DATEDIF")
    for r in [3, 5]:
        m.num(f"Same steps: length of stay on Data_Adm23 row {r}.", los(r), "DATEDIF \"d\" (equals LOS_Days).",
              formula=f'=DATEDIF({a("Admit_Date", r)},{a("Discharge_Date", r)},"d")', data="tAdm23")
    m.num(f"Same steps: {stv('Store_Name', 13)}'s age at FY end in whole years.", years(stv("Opened", 13), fy), "DATEDIF \"y\".",
          formula=f'=DATEDIF({st("Opened", 13)},DATE(2025,12,31),"y")', data="tStores")
    t0 = stv("Opened", 6)
    mm = (fy.year - t0.year) * 12 + fy.month - t0.month - (fy.day < t0.day)
    m.num(f"Same steps in whole months: {stv('Store_Name', 6)} at FY end.", mm, "DATEDIF \"m\".",
          formula=f'=DATEDIF({st("Opened", 6)},DATE(2025,12,31),"m")', data="tStores")

    # ------------------------------------------------------------------ 2.8.51 EOMONTH
    m.sec("2.8.51", "EOMONTH")
    m.say("=EOMONTH(start_date, months) returns the LAST day of the month, months before or after start_date: month-end billing and "
          "reporting dates. EOMONTH(date,-1)+1 is the first of the month.")
    ad = av("Admit_Date", 2)
    practical(m, "Month-end for a bill", [
        f"Admission on {ad:%d %b %Y} ({a('Admit_Date', 2)}).",
        "=EOMONTH(cell,0): end of this month. 1: end of next month. EOMONTH(cell,-1)+1: first of this month.",
        "Format the results as dates (worked example)."])
    m.worked([("End of this month", f"=EOMONTH({a('Admit_Date', 2)},0)", serial(eom(ad, 0)), "date", ""),
              ("End of next month", f"=EOMONTH({a('Admit_Date', 2)},1)", serial(eom(ad, 1)), "date", ""),
              ("First of this month", f"=EOMONTH({a('Admit_Date', 2)},-1)+1", serial(eom(ad, -1) + pd.Timedelta(days=1)), "date", "")],
             label="Worked example: EOMONTH")
    t = S.Order_Date.max()
    m.num("Same steps: end of the month of the last 2025 order.", serial(eom(t, 0)), "=EOMONTH(MAX(tSales25[Order_Date]),0).", fmt="date",
          formula="=EOMONTH(MAX(tSales25[Order_Date]),0)", data="tSales25")
    m.num("Same steps: =EOMONTH(DATE(2025,1,15),1) (February 2025).", serial(pd.Timestamp(2025, 2, 28)), "Not a leap year.", fmt="date",
          formula="=EOMONTH(DATE(2025,1,15),1)")
    m.num("Same steps: =EOMONTH(DATE(2024,1,15),1) (February 2024).", serial(pd.Timestamp(2024, 2, 29)), "Leap year.", fmt="date",
          formula="=EOMONTH(DATE(2024,1,15),1)")
    m.num("Same steps: first day of the month of DATE(2025,8,19).", serial(pd.Timestamp(2025, 8, 1)), "=EOMONTH(DATE(2025,8,19),-1)+1.",
          fmt="date", formula="=EOMONTH(DATE(2025,8,19),-1)+1")

    # ------------------------------------------------------------------ 2.8.52 NETWORKDAYS
    m.sec("2.8.52", "NETWORKDAYS")
    m.say("=NETWORKDAYS(start_date, end_date, [holidays]) counts weekdays from start to end, BOTH INCLUDED, minus holidays: "
          "working-day service levels. An order shipped the same weekday gives 1, not 0.")
    practical(m, "Working days from order to ship", [
        "=NETWORKDAYS(DATE(2025,1,1),DATE(2025,1,6)): Wed to Mon = 4 weekdays.",
        "With 1 Jan as a holiday: add DATE(2025,1,1) as the third argument → 3.",
        f"On a real line: =NETWORKDAYS({s('Order_Date', 2)},{s('Ship_Date', 2)}) (worked example)."])
    m.worked([("Wed 1 Jan to Mon 6 Jan 2025", "=NETWORKDAYS(DATE(2025,1,1),DATE(2025,1,6))", 4, "int", ""),
              ("Same, 1 Jan a holiday", "=NETWORKDAYS(DATE(2025,1,1),DATE(2025,1,6),DATE(2025,1,1))", 3, "int", ""),
              ("Line on row 2", f"=NETWORKDAYS({s('Order_Date', 2)},{s('Ship_Date', 2)})", nwd(sv("Order_Date", 2), sv("Ship_Date", 2)), "int", "")],
             label="Worked example: NETWORKDAYS")
    for r in [3, 4, 10]:
        m.num(f"Same steps: working days order to ship on Data_Sales25 row {r}.", nwd(sv("Order_Date", r), sv("Ship_Date", r)),
              "Both ends count.", formula=f"=NETWORKDAYS({s('Order_Date', r)},{s('Ship_Date', r)})", data="tSales25")
    m.num("Same steps: weekdays in December 2025.", nwd(pd.Timestamp(2025, 12, 1), pd.Timestamp(2025, 12, 31)),
          "=NETWORKDAYS(DATE(2025,12,1),DATE(2025,12,31)).", formula="=NETWORKDAYS(DATE(2025,12,1),DATE(2025,12,31))")
    m.num("Same steps, with Christmas Day (25 Dec) as a holiday.", nwd(pd.Timestamp(2025, 12, 1), pd.Timestamp(2025, 12, 31)) - 1,
          "Third argument: the holiday date.", formula="=NETWORKDAYS(DATE(2025,12,1),DATE(2025,12,31),DATE(2025,12,25))")

    # ------------------------------------------------------------------ 2.8.53 WORKDAY
    def wd(t0, n):
        return pd.Timestamp(np.busday_offset(pd.Timestamp(t0).date(), n, roll="backward"))
    m.sec("2.8.53", "WORKDAY")
    m.say("=WORKDAY(start_date, days, [holidays]) returns the date a number of WORKING days later: due dates that skip weekends. "
          "List public holidays in a table and pass it as the third argument.")
    practical(m, "A follow-up call 7 working days after discharge", [
        "=WORKDAY(DATE(2023,1,18),7): Wednesday 18 Jan + 7 working days = Friday 27 Jan.",
        "From a Saturday: =WORKDAY(DATE(2023,1,21),7) = Tuesday 31 Jan.",
        f"On a real discharge: =WORKDAY({a('Discharge_Date', 2)},7) (worked example)."])
    m.worked([("From Wed 18 Jan 2023", "=WORKDAY(DATE(2023,1,18),7)", serial(wd(pd.Timestamp(2023, 1, 18), 7)), "date", "Fri 27 Jan"),
              ("From Sat 21 Jan 2023", "=WORKDAY(DATE(2023,1,21),7)", serial(wd(pd.Timestamp(2023, 1, 21), 7)), "date", "Tue 31 Jan"),
              ("Row 2 discharge + 7", f"=WORKDAY({a('Discharge_Date', 2)},7)", serial(wd(av("Discharge_Date", 2), 7)), "date", "")],
             label="Worked example: WORKDAY")
    assert wd(pd.Timestamp(2023, 1, 18), 7) == pd.Timestamp(2023, 1, 27) and wd(pd.Timestamp(2023, 1, 21), 7) == pd.Timestamp(2023, 1, 31)
    for r in [3, 6]:
        m.num(f"Same steps: follow-up date 7 working days after the discharge on Data_Adm23 row {r}.", serial(wd(av("Discharge_Date", r), 7)),
              "WORKDAY skips weekends.", fmt="date", formula=f"=WORKDAY({a('Discharge_Date', r)},7)", data="tAdm23")
    m.num("Same steps: 10 working days after Monday 1 Dec 2025.", serial(wd(pd.Timestamp(2025, 12, 1), 10)), "=WORKDAY(DATE(2025,12,1),10).",
          fmt="date", formula="=WORKDAY(DATE(2025,12,1),10)")
    m.num("Same steps: 5 working days after Friday 19 Dec 2025.", serial(wd(pd.Timestamp(2025, 12, 19), 5)), "=WORKDAY(DATE(2025,12,19),5).",
          fmt="date", formula="=WORKDAY(DATE(2025,12,19),5)")

    # ------------------------------------------------------------------ 2.8.54 VLOOKUP
    m.sec("2.8.54", "VLOOKUP")
    m.say("=VLOOKUP(lookup_value, table_array, col_index_num, [range_lookup]) finds a value in the FIRST column and returns the "
          "value from column col_index_num. Always use FALSE (exact match): omitting it means approximate match, which returns "
          "wrong answers on unsorted data.")
    practical(m, "Manager of a store", [
        "tStores columns: 1 Store_ID, 2 Store_Name, 3 City, 4 State, 5 Zone, 6 Opened, 7 Floor_Area_sqm, 8 Store_Manager, 9 Target_2025, 10 Sales_2025.",
        "=VLOOKUP(\"ST09\",tStores,8,FALSE) returns the manager.",
        "\"ST13\" gives #N/A: no such store (worked example)."])
    m.worked([("Manager of ST09", '=VLOOKUP("ST09",tStores,8,FALSE)', ST.set_index("Store_ID").Store_Manager["ST09"], "gen", ""),
              ("Target of ST09", '=VLOOKUP("ST09",tStores,9,FALSE)', int(ST.set_index("Store_ID").Target_2025["ST09"]), N, "Column 9")],
             label="Worked example: VLOOKUP")
    sti = ST.set_index("Store_ID")
    short(m, 'Same steps: =VLOOKUP("ST02",tStores,8,FALSE).', sti.Store_Manager["ST02"], "Manager of ST02.", "tStores")
    short(m, 'Same steps with column 3: =VLOOKUP("ST11",tStores,3,FALSE).', sti.City["ST11"], "City.", "tStores")
    m.num('Same steps with column 10: =VLOOKUP("ST04",tStores,10,FALSE).', int(sti.Sales_2025["ST04"]), "Sales_2025.", fmt="naira",
          formula='=VLOOKUP("ST04",tStores,10,FALSE)', data="tStores")
    m.num("Same steps on a cell: the target of the store in Data_Sales25 row 2 (Store_ID in column I).", int(sti.Target_2025[sv("Store_ID", 2)]),
          f"=VLOOKUP({s('Store_ID', 2)},tStores,9,FALSE).", fmt="naira", formula=f"=VLOOKUP({s('Store_ID', 2)},tStores,9,FALSE)", data="tSales25")
    m.mc('What does =VLOOKUP("ST13",tStores,8,FALSE) return?', ["0", "Blank", "#N/A", "#REF!"], "C", "Not found.")

    # ------------------------------------------------------------------ 2.8.55 XLOOKUP
    att = sti.Sales_2025 / sti.Target_2025
    m.sec("2.8.55", "XLOOKUP")
    m.say("=XLOOKUP(lookup_value, lookup_array, return_array, [if_not_found], …) finds a value and returns the matching item: any "
          "direction, built-in 'not found'. It is in Excel 2021 and Microsoft 365. Older versions use INDEX-MATCH (2.8.56-57) or "
          "VLOOKUP with IFERROR.")
    practical(m, "Target of ST09, two ways", [
        "Excel 2021: =XLOOKUP(\"ST09\",tStores[Store_ID],tStores[Target_2025],\"not found\").",
        "Classic method, any version: =IFERROR(VLOOKUP(\"ST09\",tStores,9,FALSE),\"not found\").",
        "Worked example below: both rows are live."])
    m.worked([("Target", '=XLOOKUP("ST09",tStores[Store_ID],tStores[Target_2025],"not found")', int(sti.Target_2025["ST09"]), N, "Live"),
              ("Target (classic method)", '=IFERROR(VLOOKUP("ST09",tStores,9,FALSE),"not found")', int(sti.Target_2025["ST09"]), N, "Live"),
              ("ST13 (classic method)", '=IFERROR(VLOOKUP("ST13",tStores,9,FALSE),"not found")', "not found", "gen", "")],
             label="Worked example: XLOOKUP and its VLOOKUP twin")
    for sid in ["ST02", "ST12"]:
        m.num(f"Same steps: attainment of {sid} (Sales_2025 ÷ Target_2025, both looked up).", float(att[sid]),
              "VLOOKUP col 10 ÷ VLOOKUP col 9 (or XLOOKUP).", fmt="pct",
              formula=f'=VLOOKUP("{sid}",tStores,10,FALSE)/VLOOKUP("{sid}",tStores,9,FALSE)', data="tStores")
    short(m, 'Same steps: =IFERROR(VLOOKUP("ST20",tStores,8,FALSE),"not found").', "not found", "No ST20.", "tStores")
    m.pick("Which version of Excel has XLOOKUP?", ["Excel 2021 and Microsoft 365", "Excel 2019", "Excel 2016", "All versions"], "Excel 2021 and Microsoft 365",
           "Excel 2019 and older use INDEX-MATCH or VLOOKUP.")

    # ------------------------------------------------------------------ 2.8.56 INDEX
    m.sec("2.8.56", "INDEX")
    m.say("=INDEX(array, row_num, [column_num]) returns the value at a POSITION. Paired with MATCH it makes a flexible lookup that "
          "works in every Excel version.")
    practical(m, "The 9th city", [
        "=INDEX(tStores[City],9) returns the 9th city.",
        "=INDEX(tStores,9,8): row 9, column 8 of the whole table = the 9th manager.",
        "Worked example below."])
    m.worked([("9th city", "=INDEX(tStores[City],9)", ST.City[8], "gen", ""),
              ("Row 9, column 8", "=INDEX(tStores,9,8)", ST.Store_Manager[8], "gen", "")],
             label="Worked example: INDEX")
    short(m, "Same steps: =INDEX(tStores[Store_Name],4).", ST.Store_Name[3], "4th store.", "tStores")
    short(m, "Same steps: =INDEX(tStores,12,5).", ST.Zone[11], "Row 12, column 5 (Zone).", "tStores")
    m.num("Same steps: =INDEX(tStores[Target_2025],1).", int(ST.Target_2025[0]), "1st target.", fmt="naira",
          formula="=INDEX(tStores[Target_2025],1)", data="tStores")
    m.num("Same steps on tSales25: =INDEX(tSales25[Sales],100).", int(S.Sales.iloc[99]), "100th line.", fmt="naira",
          formula="=INDEX(tSales25[Sales],100)", data="tSales25")

    # ------------------------------------------------------------------ 2.8.57 MATCH
    m.sec("2.8.57", "MATCH")
    m.say("=MATCH(lookup_value, lookup_array, [match_type]) returns the POSITION of a value; 0 = exact. Always type the 0: the default "
          "1 assumes sorted data. INDEX(return column, MATCH(value, lookup column, 0)) is the classic lookup.")
    practical(m, "Where is ST09, and what is its city?", [
        "=MATCH(\"ST09\",tStores[Store_ID],0) gives 9.",
        "=INDEX(tStores[City],MATCH(\"ST09\",tStores[Store_ID],0)) gives its city.",
        "INDEX-MATCH can look LEFT, which VLOOKUP cannot (worked example)."])
    m.worked([("Position of ST09", '=MATCH("ST09",tStores[Store_ID],0)', 9, "int", ""),
              ("City of ST09 (INDEX-MATCH)", '=INDEX(tStores[City],MATCH("ST09",tStores[Store_ID],0))', ST.City[8], "gen", ""),
              ("Store_ID of the manager Nkechi Eze (looks left)", '=INDEX(tStores[Store_ID],MATCH("Nkechi Eze",tStores[Store_Manager],0))',
               sti.index[list(ST.Store_Manager).index("Nkechi Eze")], "gen", "")],
             label="Worked example: MATCH and INDEX-MATCH")
    m.num('Same steps: =MATCH("ST06",tStores[Store_ID],0).', 6, "Position.", formula='=MATCH("ST06",tStores[Store_ID],0)', data="tStores")
    short(m, 'Same steps: the manager of ST11 with INDEX-MATCH.', sti.Store_Manager["ST11"], "INDEX(Store_Manager, MATCH(…)).", "tStores")
    short(m, 'Same steps looking left: the Store_ID of Ladi Danjuma.', ST.Store_ID[list(ST.Store_Manager).index("Ladi Danjuma")],
          "INDEX(Store_ID, MATCH(name, Store_Manager, 0)).", "tStores")
    m.num("Same steps: position of the largest Sales_2025 in tStores. =MATCH(MAX(tStores[Sales_2025]),tStores[Sales_2025],0).",
          int(ST.Sales_2025.values.argmax()) + 1, "Ikeja.", formula="=MATCH(MAX(tStores[Sales_2025]),tStores[Sales_2025],0)", data="tStores")

    # ------------------------------------------------------------------ 2.8.58 FILTER
    ss = ST[ST.Zone == "South-South"]
    m.sec("2.8.58", "FILTER")
    m.say("=FILTER(array, include, [if_empty]) returns the rows where include is TRUE, SPILLING the result: live extracts (Excel 2021 "
          "and 365). Leave room below: anything blocking the spill gives #SPILL!. Without a formula, use Data › Filter or Advanced "
          "Filter; check any extract with COUNTIF / SUMIF.")
    practical(m, "The South-South stores", [
        "Excel 2021: =FILTER(tStores[Store_Name],tStores[Zone]=\"South-South\") spills 3 names.",
        "Classic method, any version: on Data_Stores filter Zone = South-South (or Data › Advanced › Copy to another location).",
        "Check the extract with COUNTIF and SUMIF (worked example)."])
    m.worked([("South-South stores", '=TEXTJOIN(", ",TRUE,FILTER(tStores[Store_Name],tStores[Zone]="South-South"))',
               ", ".join(ss.Store_Name), "gen", "Live"),
              ("How many rows the extract has", '=COUNTIF(tStores[Zone],"South-South")', len(ss), "int", "Live"),
              ("Their total sales", '=SUMIF(tStores[Zone],"South-South",tStores[Sales_2025])', int(ss.Sales_2025.sum()), N, "Live")],
             label="Worked example: FILTER, checked with COUNTIF and SUMIF")
    nc = ST[ST.Zone == "North-Central"]
    m.num("Same steps: North-Central stores' total sales.", int(nc.Sales_2025.sum()), '=SUMIF(tStores[Zone],"North-Central",tStores[Sales_2025]).',
          fmt="naira", formula='=SUMIF(tStores[Zone],"North-Central",tStores[Sales_2025])', data="tStores")
    m.num("Same steps: stores with a target above ₦60m (rows in the extract).", int((ST.Target_2025 > 60e6).sum()),
          '=COUNTIF(tStores[Target_2025],">60000000").', formula='=COUNTIF(tStores[Target_2025],">60000000")', data="tStores")
    short(m, "Same steps: filter Zone = South-East on Data_Stores. Which store comes first?", ST[ST.Zone == "South-East"].Store_Name.iloc[0],
          "The first visible row.", "tStores")
    m.mc("What error does FILTER give when its spill range is blocked?", ["#N/A", "#SPILL!", "#REF!", "#VALUE!"], "B", "Clear the cells.")

    # ------------------------------------------------------------------ 2.8.59 UNIQUE
    cnt = S.Customer_ID.value_counts()
    m.sec("2.8.59", "UNIQUE")
    m.say("=UNIQUE(array, [by_col], [exactly_once]) returns the distinct values (Excel 2021 and 365): lists and distinct counts. "
          "Without a formula: copy the column › Data › Remove Duplicates, or use a PivotTable (2.10).")
    practical(m, "Distinct customers", [
        "Excel 2021: =ROWS(UNIQUE(tSales25[Customer_ID])).",
        "Classic method, any version: copy Customer_ID to a new sheet › Data › Remove Duplicates › read the message.",
        "Customers seen exactly once: UNIQUE(…,,TRUE). COUNTIF on one ID shows how many lines it has (worked example)."])
    m.worked([("Distinct customers", "=ROWS(UNIQUE(tSales25[Customer_ID]))", int(S.Customer_ID.nunique()), "int", "Live"),
              ("Customers seen exactly once", "=ROWS(UNIQUE(tSales25[Customer_ID],,TRUE))", int((cnt == 1).sum()), "int", "Live"),
              ("Lines of one regular customer (classic method)", '=COUNTIF(tSales25[Customer_ID],"' + cnt.index[2] + '")', int(cnt.iloc[2]), "int",
               "Live")],
             label="Worked example: UNIQUE, checked with COUNTIF")
    m.num("Same steps: distinct Store_Name values in tSales25.", int(S.Store_Name.nunique()), "12.", data="tSales25")
    m.num("Same steps: distinct Ship_Mode values.", int(S.Ship_Mode.nunique()), "ROWS(UNIQUE(…)) or Remove Duplicates.", data="tSales25")
    m.num("Same steps: distinct Department values in tAdm23.", int(A.Department.nunique()), "ROWS(UNIQUE(…)) or Remove Duplicates.", data="tAdm23")
    m.num(f"Same steps with COUNTIF: lines of customer {cnt.index[1]}.", int(cnt.iloc[1]), "COUNTIF.",
          formula=f'=COUNTIF(tSales25[Customer_ID],"{cnt.index[1]}")', data="tSales25")

    # ------------------------------------------------------------------ 2.8.60 SORT
    srt = ST.sort_values("Sales_2025", ascending=False).reset_index(drop=True)
    m.sec("2.8.60", "SORT")
    m.say("=SORT(array, [sort_index], [sort_order], [by_col]) returns the array sorted; -1 = descending: live rankings (Excel 2021 "
          "and 365). The classic way is LARGE + INDEX-MATCH: the k-th largest value, then the name in its row.")
    practical(m, "Rank stores by Sales_2025", [
        "Excel 2021: =SORT(tStores[[Store_Name]:[Sales_2025]],9,-1).",
        "Classic method, any version: type 1, 2, 3 in K2:K4. Value: =LARGE(tStores[Sales_2025],K2). Name: =INDEX(tStores[Store_Name],MATCH(LARGE(…),tStores[Sales_2025],0)).",
        "Worked example below."])
    m.worked([("Rank 1 name", "=INDEX(SORT(tStores[[Store_Name]:[Sales_2025]],9,-1),1,1)", srt.Store_Name[0], "gen", "Live"),
              ("Rank 1 name (classic method)", "=INDEX(tStores[Store_Name],MATCH(LARGE(tStores[Sales_2025],1),tStores[Sales_2025],0))",
               srt.Store_Name[0], "gen", "Live"),
              ("Rank 2 name (classic method)", "=INDEX(tStores[Store_Name],MATCH(LARGE(tStores[Sales_2025],2),tStores[Sales_2025],0))",
               srt.Store_Name[1], "gen", "")],
             label="Worked example: ranking")
    for kk in [3, 12]:
        short(m, f"Same steps: the rank {kk} store by Sales_2025.", srt.Store_Name[kk - 1], "INDEX-MATCH-LARGE (or SORT).", "tStores")
    m.num("Same steps on the value: rank 2 Sales_2025.", int(srt.Sales_2025[1]), "=LARGE(tStores[Sales_2025],2).", fmt="naira",
          formula="=LARGE(tStores[Sales_2025],2)", data="tStores")
    short(m, "Same steps by Target_2025: the store with the 2nd largest target.", ST.sort_values("Target_2025", ascending=False).Store_Name.iloc[1],
          "INDEX(Store_Name, MATCH(LARGE(Target_2025,2), Target_2025, 0)).", "tStores")

    # ------------------------------------------------------------------ 2.8.61 SORTBY
    ab = ST.assign(Att=ST.Sales_2025 / ST.Target_2025).sort_values("Att", ascending=False).reset_index(drop=True)
    m.sec("2.8.61", "SORTBY")
    m.say("=SORTBY(array, by_array1, [sort_order1], …) sorts an array by OTHER arrays or calculations: rank by a measure you do not "
          "display (Excel 2021 and 365). The classic way: add a helper column with the measure, then sort or use LARGE + INDEX-MATCH.")
    practical(m, "Rank stores by attainment", [
        "Excel 2021: =SORTBY(tStores[Store_Name],tStores[Sales_2025]/tStores[Target_2025],-1).",
        "Classic method, any version: add a column Attainment to tStores: =[@Sales_2025]/[@Target_2025]; then Sort Largest to Smallest.",
        "Ranked by attainment, Ikeja (largest sales) is not first (worked example)."])
    m.worked([("1st by attainment", "=INDEX(SORTBY(tStores[Store_Name],tStores[Sales_2025]/tStores[Target_2025],-1),1)",
               ab.Store_Name[0], "gen", f"{ab.Att[0]:.1%}"),
              ("Attainment of Lagos - Lekki (classic method)", f"={st('Sales_2025', 3)}/{st('Target_2025', 3)}", float(ab.Att[0]), "pct", "Helper column")],
             label="Worked example: SORTBY and a helper column")
    short(m, "Same steps: 2nd by attainment.", ab.Store_Name[1], f"{ab.Att[1]:.1%}.", "tStores")
    short(m, "Same steps: last by attainment.", ab.Store_Name[11], f"{ab.Att[11]:.1%}.", "tStores")
    m.num(f"Same steps: attainment of {stv('Store_Name', 10)} (row 10).", stv("Sales_2025", 10) / stv("Target_2025", 10), "Sales ÷ Target.",
          fmt="pct", formula=f"={st('Sales_2025', 10)}/{st('Target_2025', 10)}", data="tStores")
    m.num("How many stores reached 100% attainment or more?", int((ab.Att >= 1).sum()), "Count the helper column ≥ 1.", data="tStores")
