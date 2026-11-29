"""Edition 4 · Week 2 · Module 2.9: the M language.

Students build the queries in the Power Query Editor on Mercyland_Episodes_2023_DIRTY.csv and Kingsway_Student_Results.csv
(Module_2.9_Files) and type the results they see; wherever Excel has a twin function the worked example shows it live on
tSales25 / tStores, and the questions repeat it with one thing changed.
"""
from __future__ import annotations

import pandas as pd

from v4w2k import S25, ST, N, practical
from t2common import M_KINGSWAY, M_MERCYLAND, M_STORE_MONTH, serial
from w2_fx import CV, CVF, LC, LQ

S = S25
SC = dict(zip(S.columns, "ABCDEFGHIJKLMNOPQRS"))


def s(col, r):
    return f"Data_Sales25!{SC[col]}{r}"


def sv(col, r):
    return S[col].iloc[r - 2]


def m29(m, k):
    raw = len(LC)

    # ------------------------------------------------------------------ 2.9.1
    m.sec("2.9.1", "What Is the M Language?")
    m.say("M (the Power Query Formula Language) is the functional language in which EVERY Power Query step is written. Each click in "
          "the editor writes one line of M. You can read it, change it, or type steps yourself.")
    m.grid(["Applied step", "The M behind it"], [["Source", "Csv.Document(File.Contents(…))"], ["Promoted Headers", "Table.PromoteHeaders(Source, …)"],
                                                 ["Proper Names", "Table.TransformColumns(…, {{\"Patient_Name\", Text.Proper}})"],
                                                 ["Result", f"'{LQ['name_example']}' → '{LQ['name_example'].title()}'"]],
           spans=[4, 8], label="A first query on Mercyland_Episodes_2023_DIRTY.csv")
    practical(m, "See the M of your clicks", [
        "Data › From Text/CSV › Module_2.9_Files › Mercyland_Episodes_2023_DIRTY.csv › Transform Data.",
        "View › tick Formula Bar. Click the Source step, then Promoted Headers: the formula bar shows the M of each.",
        "Select Patient_Name › Transform › Format › Capitalize Each Word. A new step appears: its M uses Text.Proper.",
        "Excel's twin of Text.Proper is PROPER (worked example)."])
    m.code('= Table.TransformColumns(#"Promoted Headers", {{"Patient_Name", Text.Proper, type text}})', "The M written by Capitalize Each Word")
    m.worked([("Rows in the raw Mercyland file", "(status bar, profiling on entire data set)", raw, "int", ""),
              ("Excel twin of Text.Proper", f'=PROPER("{LQ["name_example"]}")', LQ["name_example"].title(), "gen", "")],
             label="Worked example: M and its Excel twin")
    m.short('Same steps: what does =PROPER("chuKwuemEKa f. odili") return (the Excel twin of Text.Proper)?', "Chukwuemeka F. Odili",
            "Each word capitalised.")
    m.short('Same steps with another twin: Text.Upper("ward b") behaves like =UPPER("ward b"). What does it return?', "WARD B", "Capitals.")
    m.pick("Which M function turns the first row into column headers?", ["Table.PromoteHeaders", "Table.FirstN", "Table.Transpose",
                                                                        "Table.RenameColumns"], "Table.PromoteHeaders", "Use First Row as Headers.")
    m.num("How many columns does the raw Mercyland file have? Read the status bar.", LC.shape[1], f"{LC.shape[1]} columns.")
    m.tf("Every click in the Power Query Editor writes a line of M.", True, "Each Applied Step is M.")

    # ------------------------------------------------------------------ 2.9.2
    m.sec("2.9.2", "Where M Runs and Why It Is Case-Sensitive")
    m.say("M runs inside Power Query in Excel, Power BI and Dataflows. Unlike Excel formulas it is CASE-SENSITIVE: names, functions and "
          "text comparisons must match exactly. \"obeche ward\" = \"Obeche Ward\" is false in M; lower-case both sides with "
          "Text.Lower before comparing.")
    m.grid(["Test", "Result"], [["Ward spellings in the raw file", LQ["ward_raw_n"]], ["Rows exactly \"Obeche Ward\" (after duplicates removed)", f"{LQ['ruby_raw']:,}"],
                                ["Obeche Ward rows after the ward mapping", f"{LQ['ruby_map']:,}"], ["text.proper instead of Text.Proper", "Error: name not recognised"]],
           spans=[8, 4], label=f"After removing duplicates ({LQ['dedup']:,} rows)")
    practical(m, "Case in Excel versus case in M", [
        "In Excel type =\"obeche ward\"=\"Obeche Ward\": TRUE (Excel ignores case).",
        "In Power Query add a custom column: \"obeche ward\" = \"Obeche Ward\" → FALSE for every row.",
        "Edit a step in the formula bar: change Text.Proper to text.proper › Enter: Expression.Error.",
        "Count the Obeche spellings in Excel with COUNTIF, which ignores case (worked example on typed text)."])
    m.code('= Table.SelectRows(Dedup, each Text.Lower(Text.Trim([Ward])) = "obeche ward")      // case-free comparison', "Compare after Text.Lower")
    m.worked([("Excel comparison (ignores case)", '="obeche ward"="Obeche Ward"', "TRUE", "gen", "M would say false"),
              ("Excel comparison after LOWER (like Text.Lower)", '=LOWER("OBECHE WARD")=LOWER("Obeche Ward")', "TRUE", "gen", "")],
             label="Worked example: case")
    m.pick('In M, what does "obeche ward" = "Obeche Ward" return?', ["true", "false"], "false", "M compares case-sensitively.")
    m.pick('In M, what does Text.Lower("OBECHE WARD") = Text.Lower("Obeche Ward") return?', ["true", "false"], "true", "Both lower-cased.")
    m.num("In Power Query (duplicates removed), filter Ward to exactly 'Obeche Ward' before the mapping. How many rows?", LQ["ruby_raw"],
          "Only the exact spelling.")
    m.num("After the ward mapping, how many Obeche Ward rows? How many did the mapping rescue?", LQ["ruby_map"] - LQ["ruby_raw"],
          f"{LQ['ruby_map']:,} − {LQ['ruby_raw']:,}.", formula=f"={LQ['ruby_map']}-{LQ['ruby_raw']}")
    m.mc("You type text.proper in a step. What happens?", ["It works", "Expression.Error: the name is not recognised", "Excel fixes it",
                                                           "The column becomes lower case"], "B", "Function names are case-sensitive.")

    # ------------------------------------------------------------------ 2.9.3
    b = CVF["bands"]
    m.sec("2.9.3", "Introduction to M Syntax")
    m.say("A query is let, a list of NAMED STEPS separated by commas, then in and the step to return. if needs both then and else, all "
          "lower case. each is shorthand for a function of the current row.")
    m.code('Band = Table.AddColumn(Typed, "Attendance_Band2", each\n'
           '    if [Lecture_Attendance_Pct] >= 90 then "90%+"\n'
           '    else if [Lecture_Attendance_Pct] >= 75 then "75-89%" else "Below 75%", type text)', "Kingsway: attendance band as a custom column")
    practical(m, "Write an if … then … else column", [
        "Data › From Text/CSV › Module_2.9_Files › Kingsway_Student_Results.csv › Transform Data.",
        "Add Column › Custom Column › name Attendance_Band2 › paste the formula after 'each' from the code box.",
        "Group By Attendance_Band2 › Count Rows to see the band sizes.",
        "The Excel twin of the rule is a nested IF (worked example)."])
    m.worked([("Students in band 90%+", "(Group By › Count Rows)", b["90%+"], "int", ""),
              ("Excel twin for a score of 82", '=IF(82>=90,"90%+",IF(82>=75,"75-89%","Below 75%"))', "75-89%", "gen", "")],
             label="Worked example: the band rule")
    m.num("Same steps: how many students are in the 75-89% band?", b["75-89%"], "Group By result.")
    m.num("Same steps: how many students are Below 75%?", b["Below 75%"], "Group By result.")
    m.short('Same steps with the Excel twin for 74: =IF(74>=90,"90%+",IF(74>=75,"75-89%","Below 75%")).', "Below 75%", "74 < 75.")
    m.short('Same steps for 90: =IF(90>=90,"90%+",IF(90>=75,"75-89%","Below 75%")).', "90%+", "≥ 90.")
    m.pick("Which keyword ends the list of steps and names the step to return?", ["in", "let", "each", "then"], "in", "let … in.")
    m.tf("In M, if … then without else is allowed.", False, "else is required.")

    # ------------------------------------------------------------------ 2.9.4
    nulld = LQ["exceptions"]["No discharge date"]
    m.sec("2.9.4", "M Data Types")
    m.say("A type tells M what kind of value a column holds: type text, type number, Int64.Type, type date, type logical, Currency.Type. "
          "null means NO value: null is not 0 and not \"\"; null + 1 is null. List.Sum skips nulls for totals.")
    m.grid(["Column", "M type", "Result"], [["Bill_Amount_NGN", "type number, locale en-US", f"values like '{LQ['bill_example']}' parsed"],
                                            ["Admit_Date", "type date", "All valid"], ["Discharge_Date", "type date", f"{nulld} null"],
                                            ["Age", "Int64.Type", "All whole numbers"]], spans=[4, 4, 4], label="Types on the dirty Mercyland file")
    practical(m, "Type the Mercyland columns", [
        "Click the ABC icon on Bill_Amount_NGN › Using Locale… › Decimal Number › English (United States): '754,146.44' parses.",
        "Admit_Date and Discharge_Date › Date. Age › Whole Number.",
        f"Filter Discharge_Date = null: {nulld} rows. null is not a date, not 0.",
        "Excel's SUM skips empty cells the way List.Sum skips null (worked example)."])
    m.code('= Table.TransformColumnTypes(AdmType, {{"Bill_Amount_NGN", type number}}, "en-US")', "Type with a locale")
    m.worked([("Null discharge dates", "(filter: null)", nulld, "int", ""),
              ("Excel twin: a number from '754,146.44'", '=VALUE(SUBSTITUTE("754,146.44",",",""))', 754146.44, "dec2", "type number, en-US")],
             label="Worked example: types and null")
    m.num('Same steps with the twin: =VALUE(SUBSTITUTE("2,507,101.35",",","")).', 2507101.35, "Commas removed, then a number.", fmt="dec2",
          formula='=VALUE(SUBSTITUTE("2,507,101.35",",",""))')
    m.pick("In M, what is null + 1?", ["null", "1", "0", "Error"], "null", "null propagates.")
    m.pick("Which M type is a whole number?", ["Int64.Type", "type number", "type text", "type logical"], "Int64.Type", "Whole Number.")
    m.pick("Which M type holds true / false?", ["type logical", "type text", "Int64.Type", "type date"], "type logical", "Logical.")
    m.tf("List.Sum({1, null, 2}) returns 3.", True, "List.Sum skips null.")

    # ------------------------------------------------------------------ 2.9.5
    m.sec("2.9.5", "let Expressions and the Step Chain")
    m.say("Each step names the step BEFORE it. That chain is what Applied Steps shows. Break a link and every later step fails. The value "
          "after in is what loads. Names with spaces need #\"…\", e.g. #\"Removed Columns\".")
    m.grid(["Step", "Uses", "Rows after"], [["Promoted", "Source", f"{raw:,}"], ["Dedup", "Promoted", f"{LQ['dedup']:,}"],
                                            ["Clean (exceptions removed)", "Exception", f"{LQ['clean']:,}"], ["Names, if Dedup is deleted", "Dedup (gone)", "Error"]],
           spans=[5, 4, 3], label="The Mercyland cleaning query")
    practical(m, "Follow the chain", [
        "Paste the full Mercyland query (2.9.7) into a blank query. Click each step and read the status-bar row count.",
        "Delete the Dedup step: Names shows Expression.Error, because it refers to Dedup.",
        "Undo (or re-paste). Rows removed by each step are subtractions (worked example)."])
    m.worked([("Duplicates removed by Dedup", f"={raw}-{LQ['dedup']}", raw - LQ["dedup"], "int", "Promoted − Dedup"),
              ("Exception rows removed", f"={LQ['dedup']}-{LQ['clean']}", LQ["dedup"] - LQ["clean"], "int", "")],
             label="Worked example: rows along the chain")
    m.num("Same steps: total rows removed from Promoted to Clean.", raw - LQ["clean"], f"={raw}-{LQ['clean']}.", formula=f"={raw}-{LQ['clean']}")
    m.num("Same steps: the share of raw rows that survive to Clean.", LQ["clean"] / raw, f"={LQ['clean']}/{raw}.", fmt="pct",
          formula=f"={LQ['clean']}/{raw}")
    m.short('How do you refer to a step called Removed Columns in M? Type it exactly.', '#"Removed Columns"', "Spaces need #\"…\".")
    m.pick("Which step's value is loaded to Excel?", ["The step after in", "The first step", "The longest step", "Source"], "The step after in",
           "in names the result.")
    m.tf("Deleting a step that later steps refer to breaks those steps.", True, "The chain is broken.")

    # ------------------------------------------------------------------ 2.9.6
    m.sec("2.9.6", "The Power Query Formula Bar")
    m.say("Select a step to see its M in the formula bar (View › Formula Bar). Edit it there to change the step. The fx button inserts a "
          "new step that refers to the previous one.")
    practical(m, "Edit a step in the formula bar", [
        "Select the Dedup step: the bar shows = Table.Distinct(Promoted).",
        "Change it to = Table.Distinct(Promoted, {\"Patient_Name\", \"Admit_Date\"}) › Enter: duplicates are now judged on two columns.",
        "Change it back. Click fx: a new step = Dedup appears; type = Table.RowCount(Dedup) to see the count as a single value.",
        "Delete the test step."])
    m.code('= Table.Distinct(Promoted)\n= Table.RowCount(Dedup)                 // a step can return a single number', "Two formula-bar steps")
    m.worked([("Table.RowCount(Dedup)", "(formula bar)", LQ["dedup"], "int", "Excel twin: ROWS(table)"),
              ("Excel twin on tSales25", "=ROWS(tSales25)*1", len(S), "int", "")],
             label="Worked example: a count in M and in Excel")
    m.num("Same steps in Excel: =ROWS(tStores).", 12, "Table.RowCount twin.", formula="=ROWS(tStores)", data="tStores")
    m.num("Same steps in Excel: =ROWS(tAdm23).", 12626, "Table.RowCount twin.", formula="=ROWS(tAdm23)", data="tAdm23")
    m.pick("Where do you switch the formula bar on?", ["View › Formula Bar", "Home › Formula Bar", "File › Options", "Transform › Formula"],
           "View › Formula Bar", "View tab.")
    m.pick("What does the fx button do?", ["Inserts a new step that refers to the previous one", "Deletes a step", "Opens Excel", "Refreshes"],
           "Inserts a new step that refers to the previous one", "Write your own step.")

    # ------------------------------------------------------------------ 2.9.7
    m.sec("2.9.7", "The Advanced Editor")
    m.say("Home › Advanced Editor shows the WHOLE query as one script. Copy it to share or document a query; paste one in to reuse it. "
          "Comments start with //. A syntax error is reported with its line.")
    practical(m, "Paste in the complete Mercyland cleaning query", [
        "Data › Get Data › From Other Sources › Blank Query › Home › Advanced Editor.",
        "Delete what is there, paste the script below, and change the path in Source to your own Module_2.9_Files folder › Done.",
        "Display Options › tick line numbers. Count the steps; read the final row count."])
    m.code(M_MERCYLAND, "The Mercyland cleaning query (Module_2.9_Files)")
    m.worked([("Steps in the script", "(count the lines before in)", 12, "int", ""),
              ("Clean rows", "(status bar)", LQ["clean"], "int", "")],
             label="Worked example: what the script produces")
    ex = LQ["exceptions"]
    for kk in ["Negative bill", "Discharge before admission", "Impossible age"]:
        m.num(f"After pasting: filter the Exception column (step Exception) to '{kk}'. How many rows?", ex[kk], "Read the row count.")
    m.num("Total exception rows (all four kinds).", sum(ex.values()), "Add the four counts.", formula="=" + "+".join(str(v) for v in ex.values()))
    m.pick("How do you start a comment in M?", ["//", "#", "--", "'"], "//", "// to end of line.")

    # ------------------------------------------------------------------ 2.9.8
    m.sec("2.9.8", "Basic M Functions")
    m.say("M functions are grouped by FAMILY; the prefix says what they work on: Text., Number., Date., List., Table.. M counts text "
          "positions from 0: Text.Middle(\"SM-2025-107503\", 3, 4) returns \"2025\" (Excel's MID starts at 1).")
    m.grid(["Family", "Example", "Result", "Excel twin"], [["Text.", "Text.BeforeDelimiter(\"Benin City, Edo\", \",\")", "Benin City", "LEFT + FIND"],
                                                          ["Number.", "Number.Round(0.12749, 3)", "0.127", "ROUND"],
                                                          ["Date.", "Date.EndOfMonth(#date(2024, 2, 10))", "29-Feb-2024", "EOMONTH(…,0)"],
                                                          ["List.", "List.Contains({\"m\", \"male\"}, \"male\")", "true", "COUNTIF(…)>0"],
                                                          ["Table.", "Table.RowCount(Dedup)", f"{LQ['dedup']:,}", "ROWS"]],
           spans=[2, 5, 2, 3], label="One example from each family")
    practical(m, "Try M functions in a blank query", [
        "Blank Query › in the formula bar type = Text.Middle(\"SM-2025-107503\", 3, 4) › Enter: 2025.",
        "Try = Number.Round(0.12749, 3) and = Date.EndOfMonth(#date(2024, 2, 10)).",
        "Check each in Excel with its twin (worked example)."])
    m.worked([("MID twin of Text.Middle(…, 3, 4)", '=MID("SM-2025-107503",4,4)', "2025", "gen", "Excel starts at 1"),
              ("ROUND twin of Number.Round", "=ROUND(0.12749,3)", 0.127, "dec2", ""),
              ("EOMONTH twin of Date.EndOfMonth", "=EOMONTH(DATE(2024,2,10),0)", serial(pd.Timestamp(2024, 2, 29)), "date", "")],
             label="Worked example: M functions and Excel twins")
    m.short(f"Same steps: Text.Middle(\"{sv('Product_ID', 2)}\", 4, 2) in M. Which Excel MID gives the same, and what is the result?",
            sv("Product_ID", 2)[4:6], "=MID(text,5,2): one more than M's start.")
    m.num("Same steps: Number.Round(733.215255, 1). Check with =ROUND(733.215255,1).", 733.2, "ROUND twin.", fmt="dec1",
          formula="=ROUND(733.215255,1)")
    m.num("Same steps: Date.EndOfMonth(#date(2025, 2, 10)). Check with EOMONTH.", serial(pd.Timestamp(2025, 2, 28)), "=EOMONTH(DATE(2025,2,10),0).",
          fmt="date", formula="=EOMONTH(DATE(2025,2,10),0)")
    m.short('Same steps: Text.BeforeDelimiter("Port Harcourt, Rivers", ","). What does it return?', "Port Harcourt", "Text before the comma.")
    m.pick('What does List.Contains({"m", "male"}, "Male") return? (Careful: case.)', ["true", "false"], "false", "M is case-sensitive.")

    # ------------------------------------------------------------------ 2.9.9
    g, at = LQ["gender"], LQ["atype"]
    m.sec("2.9.9", "Text, Number and Date Functions in M")
    m.say("Most cleaning is Text functions applied with Table.TransformColumns: one function per column, run on every value (_).")
    m.code('Gender  = Table.TransformColumns(WardMap, {{"Gender", each if List.Contains({"m", "male"}, Text.Lower(_)) then "Male" else "Female", type text}}),\n'
           'AdmType = Table.TransformColumns(Gender, {{"Admission_Route", each\n'
           '              let t = Text.Lower(Text.Trim(_)) in if Text.StartsWith(t, "emerg") then "Emergency" else Text.Proper(t), type text}}),\n'
           'LOS     = Table.AddColumn(Dates, "LOS_Days", each Duration.Days([Discharge_Date] - [Admit_Date]), Int64.Type)',
           "Three cleaning steps from the Mercyland query")
    raw_g = LC.Gender.value_counts().to_dict()
    practical(m, "Standardise Gender and Admission_Route", [
        f"Gender arrives in {LQ['gender_raw_n']} spellings: " + ", ".join(f"{k2} ({v})" for k2, v in raw_g.items()) + ".",
        "The Gender step lower-cases each value and tests it against the list {\"m\", \"male\"}.",
        "Check: after the step only Male and Female remain. The Excel twin of the rule is IF + OR + LOWER (worked example)."])
    m.worked([("Male after the step", "(Group By › Count Rows)", g["Male"], "int", ""),
              ("Excel twin for the value 'M'", '=IF(OR(LOWER("M")="m",LOWER("M")="male"),"Male","Female")', "Male", "gen", "")],
             label="Worked example: one rule, every value")
    m.num("Same steps: Female after the step.", g["Female"], "Group By result.")
    m.num("Same steps on Admission_Route: Emergency after the step.", at["Emergency"], "EMERG and Emergency merged.")
    m.num("Same steps: Urgent after the step.", at["Urgent"], "urgent and Urgent merged.")
    m.short('Same steps with the twin for "female": =IF(OR(LOWER("female")="m",LOWER("female")="male"),"Male","Female").', "Female", "Not in the list.")
    m.num("LOS_Days twin: days from 1 Jan 2023 to 12 Jan 2023. Type =DATE(2023,1,12)-DATE(2023,1,1).", 11, "Duration.Days twin.",
          formula="=DATE(2023,1,12)-DATE(2023,1,1)")

    # ------------------------------------------------------------------ 2.9.10
    S2 = S.assign(Month=S.Order_Date.dt.strftime("%Y-%m"))
    gm = S2.groupby(["Store_Name", "Month"])[["Sales", "Profit"]].sum()
    ik = gm.loc["Lagos - Ikeja"].Sales
    m.sec("2.9.10", "Table Functions in M")
    m.say("Table functions work on WHOLE tables: select rows, group, join, unpivot. Most applied steps are Table functions.")
    m.grid(["M function", "Menu equivalent"], [["Table.SelectRows(t, each [Profit] < 0)", "Filter rows"],
                                               ["Table.Group(t, {\"Store_Name\", \"Month\"}, {{\"Sales\", each List.Sum([Sales]), type number}})", "Group By"],
                                               ["Table.NestedJoin(a, \"Store_ID\", b, \"Store_ID\", \"Stores\", JoinKind.LeftOuter)", "Merge Queries"],
                                               ["Table.UnpivotOtherColumns(t, {\"Store\"}, \"Month\", \"Sales_m\")", "Unpivot"]],
           spans=[9, 3], label="Table functions and their menu buttons")
    m.code(M_STORE_MONTH, "FY2025 sales grouped by store and month (reference your cleaned query)")
    practical(m, "Group by store and month", [
        "Right-click your cleaned SuperMart query › Reference. Home › Advanced Editor › paste the script; Source = your query name.",
        f"Result: {len(gm)} rows (12 stores × 12 months).",
        "Check one cell in Excel with SUMIFS on store and a date range (worked example)."])
    m.worked([("Rows after Table.Group", "=12*12", len(gm), "int", ""),
              ("Lagos - Ikeja, December 2025", '=SUMIFS(tSales25[Sales],tSales25[Store_Name],"Lagos - Ikeja",tSales25[Order_Date],">="&DATE(2025,12,1),'
               'tSales25[Order_Date],"<="&DATE(2025,12,31))', int(ik["2025-12"]), N, "Ikeja's best month")],
             label="Worked example: one group checked with SUMIFS")
    for st_, mo, col in [("Lagos - Ikeja", 6, "Sales"), ("Abuja - Garki", 2, "Profit"), ("Uyo - Ewet", 11, "Sales")]:
        end = (pd.Timestamp(2025, mo, 1) + pd.offsets.MonthEnd(0)).day
        m.num(f"Same steps: {st_}, {pd.Timestamp(2025, mo, 1):%B} 2025 {col}.", int(gm.loc[(st_, f"2025-{mo:02d}"), col]), "SUMIFS on store and dates.",
              fmt="naira", formula=f'=SUMIFS(tSales25[{col}],tSales25[Store_Name],"{st_}",tSales25[Order_Date],">="&DATE(2025,{mo},1),'
                                   f'tSales25[Order_Date],"<="&DATE(2025,{mo},{end}))', data="tSales25")
    m.pick("Which Table function is the Merge Queries button?", ["Table.NestedJoin", "Table.Group", "Table.SelectRows", "Table.Distinct"],
           "Table.NestedJoin", "Join two tables.")
    m.pick("Which Table function is the Filter button?", ["Table.SelectRows", "Table.Group", "Table.Sort", "Table.AddColumn"],
           "Table.SelectRows", "Select the rows that pass.")

    # ------------------------------------------------------------------ 2.9.11
    mentor = CVF["mentor"]
    m.sec("2.9.11", "Practical M Examples Across the Three Datasets")
    m.say("The same pattern on three datasets: source, clean, add logic, return ONE tidy table.")
    m.grid(["Dataset", "Rule in M", "Result"], [["Mercyland", "Remove duplicates and exception rows", f"{raw:,} → {LQ['clean']:,} rows"],
                                                ["Kingsway", "Final_Score < 60 and Lecture_Attendance_Pct < 75", f"{mentor} students need a mentor"],
                                                ["SuperMart", "Group by store and month", f"{len(gm)} rows"]], spans=[3, 6, 3],
           label="One query per dataset")
    m.code(M_KINGSWAY, "Kingsway: band and mentor flag (Module_2.9_Files)")
    practical(m, "Flag students who need a mentor", [
        "Blank Query › Advanced Editor › paste the Kingsway script › fix the path › Done.",
        "Filter Needs_Mentor = TRUE: the status bar gives the count.",
        "The Excel twin of the rule for one student is AND (worked example)."])
    m.worked([("Students needing a mentor", "(filter Needs_Mentor = TRUE)", mentor, "int", ""),
              ("Excel twin: score 55, attendance 70", "=AND(55<60,70<75)", "TRUE", "gen", "")],
             label="Worked example: the mentor rule")
    m.num("Same steps: students with Final_Score below 60 (one condition only).", int((CV.Final_Score < 60).sum()), "Filter Final_Score < 60.")
    m.num("Same steps: students with attendance below 75% (one condition only).", int((CV.Lecture_Attendance_Pct < 75).sum()), "Filter < 75.")
    m.pick("Same steps with the twin: =AND(58<60,80<75).", ["TRUE", "FALSE"], "FALSE", "Attendance is fine.")
    m.num("Mercyland: rows with no discharge date (an exception).", ex["No discharge date"], "Filter Exception.")
    m.open("In two sentences, explain why the same source → clean → logic → one table pattern helps a team.",
           "Every query reads the same way, so anyone can audit or extend it; and each refresh repeats exactly the same steps.")
