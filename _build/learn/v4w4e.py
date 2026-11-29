"""Edition 4 · Week 4 · Modules 4.11 (AI co-pilots), 4.12 (verifying AI output), 4.13 (ethics, PII, PHI) and 4.14 (benchmarks).

The AI modules are practical: every AI claim, formula or query is tested on the bootcamp data with a live formula, then the
learners repeat the test with one thing changed. Ethics is practised with small-count checks, banding and fairness gaps.
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd

import w4_m11_14 as F14
from v4w4k import C23, CV, D25, H, LOS, MON, N, O, S, ST, ZONES, run, slide

SAL = "tSalary[Annual_Salary_NGN]"
LEVELS = ["Junior", "Mid", "Senior", "Executive"]
DEPTS = ["Internal Medicine", "Obstetrics & Gynaecology", "Surgery", "Paediatrics", "Cardiology"]


def avg(df, **kw):
    sub = df
    for c, v in kw.items():
        sub = sub[sub[c] == v]
    return float(sub.Annual_Salary_NGN.mean())


def hx(n):
    """Last column letter of a data table with n columns."""
    return "ABCDEFGHIJKLMNOP"[n - 1]


# ======================================================================================================== 4.11
def m411(m, k):
    slide(m, "4.11.1")
    it = [(f"how many {g.lower()} {lv} respondents tSalary holds", f'=COUNTIFS(tSalary[Gender],"{g}",tSalary[Seniority],"{lv}")',
           int(((S.Gender == g) & (S.Seniority == lv)).sum()), "int") for g in ("Female", "Male") for lv in LEVELS]
    it += [("how many respondents gave their gender as Other", '=COUNTIF(tSalary[Gender],"Other")', int((S.Gender == "Other").sum()), "int"),
           ("how many respondents hold a PhD", '=COUNTIF(tSalary[Education_Level],"PhD")', int((S.Education_Level == "PhD").sum()), "int")]
    run(m, "Find the facts an AI cannot know", [
        "An AI co-pilot has never seen tSalary. It can write a formula; only Excel can give the answer.",
        "Ask the data, not the AI: =COUNTIFS(tSalary[Gender],\"Female\",tSalary[Seniority],\"Senior\").",
        "Use the AI for the formula wording, then run it here and read the answer from the cell.",
        "If an AI states a number about your data without seeing it, treat it as a guess."], it)
    m.yn("Can an AI assistant tell you SuperMart's 2025 revenue without seeing your data?", "No",
         "It has never seen the data: any number it gives is invented.")
    m.mc("A good use of an AI co-pilot is ...", ["drafting a formula you then test", "summarising patient records",
                                                  "telling you last month's sales", "approving a report"], "A",
         "You stay responsible for testing the output.")

    slide(m, "4.11.2")
    fams = list(S.Job_Family.value_counts().index[:11])
    it = [(f"the average salary in {f}", f'=AVERAGEIFS({SAL},tSalary[Job_Family],"{f}")', avg(S, Job_Family=f), N) for f in fams]
    run(m, "Turn a structured prompt into a tested formula", [
        "Prompt: Role (Excel analyst) · Context (table tSalary, columns Job_Family and Annual_Salary_NGN) · Task (average salary "
        "for one job family) · Format (one formula, structured references) · Limits (Excel 2019, no new functions).",
        "The AI returns =AVERAGEIFS(tSalary[Annual_Salary_NGN],tSalary[Job_Family],\"Software Engineering\").",
        "Paste it into a cell and check it against a filter on Data_Salary (the status bar shows the average).",
        "Change one word in the prompt (the job family) and test again."], it)
    m.pick("Which prompt part tells the AI which columns exist?", ["Role", "Context", "Format"], "Context",
           "Context = the table and column names.")

    slide(m, "4.11.3")
    tabs = [("tSalary", S), ("tStudents", CV), ("tMonthly", MON), ("tStoreBench", ST), ("tOrders", O), ("tLOS", LOS),
            ("tCensus23", C23), ("tHotel", H), ("tDash25", D25)]
    it = [(f"how many columns the schema of {t} lists", f"=COLUMNS({t})", df.shape[1], "int") for t, df in tabs]
    it += [("how many cells of tHotel you would NOT paste (rows × columns)", "=ROWS(tHotel)*COLUMNS(tHotel)", H.shape[0] * H.shape[1], "int"),
           ("how many cells of tLOS you would NOT paste", "=ROWS(tLOS)*COLUMNS(tLOS)", LOS.shape[0] * LOS.shape[1], "int")]
    m.code("transactions(order_id, order_date, customer_id, product_id, seller_id, quantity, total_price, order_status, ...)\n"
           "customers(customer_id, zone, state, city, signup_date, ...)   -- names and types only, no rows\n"
           "Rule: net revenue = Delivered + Completed orders.", "A schema prompt (Week 3 database)")
    run(m, "Write a schema prompt without any data rows", [
        "A schema prompt lists table names, column names and types, keys and business rules: no rows, no names, no amounts.",
        "Count what you list: =COLUMNS(tSalary) columns. Count what you keep back: rows × columns cells.",
        "Copy the header row (row 1 of the Data_ sheet) into the prompt, never the data below it.",
        "Add the rules the AI cannot guess (for example: net revenue = Delivered + Completed)."], it)
    m.tf("A schema prompt should include the first 100 rows so the AI understands the data.", False,
         "Names and types only; rows can contain personal data.")

    slide(m, "4.11.4")
    AV = 'AVERAGEIFS(' + SAL + ',tSalary[Gender],"{g}",tSalary[Seniority],"{s}")'
    it = [("the correct AI formula: female Senior average salary", "=" + AV.format(g="Female", s="Senior"), avg(S, Gender="Female", Seniority="Senior"), N),
          ("the flawed AI formula, which drops Seniority (female average, all levels)",
           f'=AVERAGEIFS({SAL},tSalary[Gender],"Female")', avg(S, Gender="Female"), N)]
    it += [(f"the {g.lower()} {lv} average salary", "=" + AV.format(g=g, s=lv), avg(S, Gender=g, Seniority=lv), N)
           for g, lv in (("Female", "Mid"), ("Male", "Senior"), ("Female", "Executive"), ("Male", "Junior"), ("Male", "Mid"),
                         ("Female", "Junior"), ("Male", "Executive"))]
    it += [("how far the flawed formula is from the correct female Senior answer",
            f'=AVERAGEIFS({SAL},tSalary[Gender],"Female")-' + AV.format(g="Female", s="Senior"),
            avg(S, Gender="Female") - avg(S, Gender="Female", Seniority="Senior"), N)]
    run(m, "Test an AI-written formula against a known answer", [
        "Ask the AI for 'the average salary of female Senior respondents'. It may return two different formulas.",
        "Run both. Then get the known answer another way: filter Data_Salary on Gender and Seniority and read the status bar.",
        "The formula that matches the filter is correct; the other one silently drops a condition.",
        "Repeat for another group before trusting the formula pattern."], it)
    m.mc("An AI formula runs without an error. This means ...", ["it might still be wrong", "it is correct",
                                                                 "the AI checked it", "the data is clean"], "A",
         "Test it on data where you know the answer.")

    slide(m, "4.11.5")
    air, okr = F14.AIR, F14.OKR
    zs6 = list(okr.index)
    df = pd.DataFrame({"Zone": zs6, "AI_Revenue": [float(air[z]) for z in zs6], "Correct_Revenue": [float(okr[z]) for z in zs6]})
    m.code(F14.AI_SQL, "The AI's query (it also joins deliveries on customer_id)")
    m.table(df, "tAIZone", "Zone revenue from the AI's query and from the corrected query (pasted results)",
            fmts={"AI_Revenue": N, "Correct_Revenue": N},
            calc={"Ratio": ("=[@AI_Revenue]/[@Correct_Revenue]", "dec2", list(df.AI_Revenue / df.Correct_Revenue))},
            label="tAIZone: the two queries' outputs, pasted as values from DB Browser")
    ctrl = float(O.total_price.sum())
    it = [("the control total: all SuperMart Online orders", "=SUM(tOrders[total_price])", ctrl, N),
          ("the AI query's total ÷ the control total, 2 decimals", "=ROUND(SUM(tAIZone[AI_Revenue])/SUM(tOrders[total_price]),2)",
           round(float(air.sum()) / ctrl, 2), "dec2"),
          ("the AI query's total", "=SUM(tAIZone[AI_Revenue])", float(air.sum()), N),
          ("the corrected query's total minus the control total", "=SUM(tAIZone[Correct_Revenue])-SUM(tOrders[total_price])",
           float(okr.sum()) - ctrl, N),
          ("how many zones the AI overstates by more than 5%", '=COUNTIF(tAIZone[Ratio],">1.05")', int((df.AI_Revenue / df.Correct_Revenue > 1.05).sum()), "int"),
          ("rows the AI's join produced ÷ rows in tOrders, 2 decimals", f"=ROUND({F14.AIROWS}/ROWS(tOrders),2)",
           round(F14.AIROWS / len(O), 2), "dec2")]
    it += [(f"the AI's ratio for the {z} zone (2 decimals)", f'=ROUND(INDEX(tAIZone[Ratio],MATCH("{z}",tAIZone[Zone],0)),2)',
            round(float(air[z] / okr[z]), 2), "dec2") for z in zs6[:4]]
    run(m, "Catch a wrong join with a control total", [
        "The AI's SQL runs without error, but joins deliveries on customer_id, so each order repeats once per delivery of that customer.",
        "Control total: the sum of every order, =SUM(tOrders[total_price]) (tOrders is the transactions table).",
        "Compare: the AI's total ÷ the control total should be 1.00. Here it is about 5: fail.",
        "The corrected query (no deliveries join) adds back to the control total exactly."], it)
    m.yn("The AI's zone revenues add up to 5 times the control total. Does the query pass?", "No", "A correct breakdown adds back to the total.")

    slide(m, "4.11.6")
    SB = ST.set_index("Store_Name")
    col = {"Sales_2025": "sales", "Floor_Area_sqm": "floor area", "Annual_Target_2025": "target"}
    it = [("step 1 of the explained formula: the lowest 2025 sales", "=MIN(tStoreBench[Sales_2025])", float(SB.Sales_2025.min()), N),
          ("step 2: its row position", "=MATCH(MIN(tStoreBench[Sales_2025]),tStoreBench[Sales_2025],0)",
           int(np.argmin(ST.Sales_2025.values)) + 1, "int"),
          ("step 3: the store's name", "=INDEX(tStoreBench[Store_Name],MATCH(MIN(tStoreBench[Sales_2025]),tStoreBench[Sales_2025],0))",
           SB.Sales_2025.idxmin(), "text"),
          ("the row position of the highest 2025 sales", "=MATCH(MAX(tStoreBench[Sales_2025]),tStoreBench[Sales_2025],0)",
           int(np.argmax(ST.Sales_2025.values)) + 1, "int"),
          ("the store with the largest floor area", "=INDEX(tStoreBench[Store_Name],MATCH(MAX(tStoreBench[Floor_Area_sqm]),tStoreBench[Floor_Area_sqm],0))",
           SB.Floor_Area_sqm.idxmax(), "text"),
          ("the store with the smallest floor area", "=INDEX(tStoreBench[Store_Name],MATCH(MIN(tStoreBench[Floor_Area_sqm]),tStoreBench[Floor_Area_sqm],0))",
           SB.Floor_Area_sqm.idxmin(), "text"),
          ("the row position of the smallest target", "=MATCH(MIN(tStoreBench[Annual_Target_2025]),tStoreBench[Annual_Target_2025],0)",
           int(np.argmin(ST.Annual_Target_2025.values)) + 1, "int"),
          ("the store with the largest target", "=INDEX(tStoreBench[Store_Name],MATCH(MAX(tStoreBench[Annual_Target_2025]),tStoreBench[Annual_Target_2025],0))",
           SB.Annual_Target_2025.idxmax(), "text"),
          ("the zone of the store with the lowest 2025 sales", "=INDEX(tStoreBench[Zone],MATCH(MIN(tStoreBench[Sales_2025]),tStoreBench[Sales_2025],0))",
           SB.Zone[SB.Sales_2025.idxmin()], "text"),
          ("the floor area of the store with the highest 2025 sales",
           "=INDEX(tStoreBench[Floor_Area_sqm],MATCH(MAX(tStoreBench[Sales_2025]),tStoreBench[Sales_2025],0))",
           int(SB.Floor_Area_sqm[SB.Sales_2025.idxmax()]), "int")]
    run(m, "Check an AI explanation part by part", [
        "Ask the AI to explain =INDEX(Store,MATCH(MIN(Sales),Sales,0)) step by step.",
        "Do not just read the explanation: type each inner part in its own cell and check it does what the AI says.",
        "Step 1 MIN, step 2 MATCH (the row), step 3 INDEX (the name). Formulas › Evaluate Formula shows the same steps.",
        "Swap MIN for MAX or the column for another one and predict the result before you press Enter."], it)
    m.tf("If an AI explains a formula confidently, you can skip testing it.", False, "Test each part on the data.")

    slide(m, "4.11.7")
    SP = "tStoreBench[Sales_2025]"
    TG = "tStoreBench[Annual_Target_2025]"
    sb = ST
    it = [("the draft's '7 of 12 stores missed target', checked", f"=SUMPRODUCT(--({SP}<{TG}))", int((sb.Sales_2025 < sb.Annual_Target_2025).sum()), "int"),
          ("the draft's 'sales were ₦733.2m', checked (₦m, 1 decimal)", f"=ROUND(SUM({SP})/1000000,1)", round(float(sb.Sales_2025.sum()) / 1e6, 1), "dec2"),
          ("the number of stores at or above target", f"=SUMPRODUCT(--({SP}>={TG}))", int((sb.Sales_2025 >= sb.Annual_Target_2025).sum()), "int"),
          ("the chain attainment (all sales ÷ all targets)", f"=SUM({SP})/SUM({TG})", float(sb.Sales_2025.sum() / sb.Annual_Target_2025.sum()), "pct"),
          ("the total target of the 12 stores", f"=SUM({TG})", float(sb.Annual_Target_2025.sum()), N),
          ("the combined shortfall of the stores below target", f"=SUMPRODUCT(({SP}<{TG})*({SP}-{TG}))",
           float(((sb.Sales_2025 - sb.Annual_Target_2025) * (sb.Sales_2025 < sb.Annual_Target_2025)).sum()), N)]
    it += [(f"the {z} sales in tStoreBench (a draft sentence quotes it)", f'=SUMIFS({SP},tStoreBench[Zone],"{z}")',
            float(sb[sb.Zone == z].Sales_2025.sum()), N) for z in ZONES]
    run(m, "Check every number in an AI-drafted summary", [
        "Give the AI aggregated results only (the 12 store totals), never the raw lines.",
        "Underline every number in its draft. Recompute each from tStoreBench.",
        "Count stores below target without a helper column: =SUMPRODUCT(--(Sales<Target)).",
        "A sentence whose number does not match is rewritten or deleted."], it)
    m.open("An AI draft says: 'Owerri - New Owerri is the weakest store at 81% of target and the chain reached 98% of its target.' "
           "Check both numbers and write the corrected sentence.",
           "Owerri - New Owerri is weakest at 81% (correct). Chain attainment is SUM(Sales) ÷ SUM(Target), about 98%: correct; keep "
           "the sentence only after both checks pass.")

    slide(m, "4.11.8")
    rt = ["Emergency", "Urgent", "Elective"]
    combos = [(d, r) for d in DEPTS for r in rt]
    it = [(f"the {r} admissions to {d} (one cell of an aggregate table)",
           f'=COUNTIFS(tLOS[Department],"{d}",tLOS[Admission_Route],"{r}")', int(((LOS.Department == d) & (LOS.Admission_Route == r)).sum()),
           "int") for d, r in combos[:12]]
    run(m, "Prepare a safe aggregate instead of patient rows", [
        "Never paste Patient_No, names, phone numbers or row-level health data into an unapproved AI tool.",
        "Build an aggregate first: one COUNTIFS per department and route. No row identifies a person.",
        "Check every cell is at least 5 before sharing (small counts can identify people).",
        "Paste the aggregate or just the schema, and only into a tool your organisation has approved."], it, n=9)
    m.pick("Customer emails and phone numbers may be pasted into a public AI tool ...", ["Never", "If approved", "Always"], "Never",
           "Direct identifiers stay inside the organisation.")

    slide(m, "4.11.9")
    HD = {"tSalary": ("Salary", S), "tHotel": ("Hotel", H), "tLOS": ("LOS", LOS), "tOrders": ("Orders", O), "tStudents": ("Students", CV)}
    checks = [("tSalary", "Salary"), ("tSalary", "Annual_Salary_NGN"), ("tSalary", "Experience"), ("tSalary", "Years_of_Experience"),
              ("tHotel", "Lead_Time"), ("tHotel", "Days_Ahead"), ("tHotel", "Cancelled"), ("tLOS", "Readmitted"),
              ("tLOS", "LOS_Days"), ("tOrders", "revenue"), ("tStudents", "Attendance")]
    it = []
    for t, c in checks:
        sh, df = HD[t]
        it.append((f"whether a column called {c} exists in {t} (1 = yes, 0 = invented)",
                   f'=COUNTIF(Data_{sh}!A1:{hx(df.shape[1])}1,"{c}")', int(c in df.columns), "int"))
    run(m, "Catch invented column names before they break a formula", [
        "AI models invent plausible column names (tSalary[Salary]) and functions (SUMIFSX).",
        "Check a name against the real header row: =COUNTIF(Data_Salary!A1:K1,\"Salary\") returns 0 if it does not exist.",
        "An invented function shows #NAME?; an invented column shows a formula error or a wrong result.",
        "Fix the name yourself, then test the formula on known numbers."], it, n=9)
    m.mc("An AI formula uses SUMIFSX. Excel will show ...", ["#NAME?", "0", "the right answer", "#DIV/0!"], "A",
         "Excel does not recognise invented function names.")

    slide(m, "4.11.10")
    sts = ["Delivered", "Completed", "Cancelled", "Returned"]
    cats = list(O.category.value_counts().index)
    it = [("step 4, verify: the category breakdown minus the control total",
           "=" + "+".join(f'SUMIFS(tOrders[total_price],tOrders[category],"{c}")' for c in cats) + "-SUM(tOrders[total_price])", 0, N),
          ("the result of the pass/fail check on the status breakdown",
           '=IF(' + "+".join(f'SUMIFS(tOrders[total_price],tOrders[order_status],"{s}")' for s in sts) + '=SUM(tOrders[total_price]),"pass","fail")',
           "pass", "text")]
    it += [(f"revenue from {s} orders (one line of the AI's breakdown)", f'=SUMIFS(tOrders[total_price],tOrders[order_status],"{s}")',
            float(O[O.order_status == s].total_price.sum()), N) for s in sts]
    it += [(f"revenue from {c} orders", f'=SUMIFS(tOrders[total_price],tOrders[category],"{c}")', float(O[O.category == c].total_price.sum()), N)
           for c in cats[:5]]
    run(m, "Run the five-step workflow on a new AI answer", [
        "1 Schema prompt (no rows) · 2 Ask · 3 Run on a copy · 4 Verify · 5 Log.",
        "Step 4: the parts of any breakdown must add back to the control total: sum of the parts − SUM(tOrders[total_price]) = 0.",
        "Write the check as pass/fail with IF so it re-runs when the data changes.",
        "Step 5: log the prompt, the check and the outcome (kept or discarded)."], it)
    m.open("List the five steps of the AI-assisted workflow, with one sentence each.",
           "1 Schema prompt: names and types, no rows. 2 Ask one clear task. 3 Run the output on a copy. 4 Verify against a control "
           "total or known answer. 5 Log the prompt, check and outcome.")


# ======================================================================================================== 4.12
def m412(m, k):
    cl = F14.CLAIMS
    tol = [c[3] * (abs(c[1]) if abs(c[1]) > 1 else 1) for c in cl]
    ok = [abs(c[2] - c[1]) <= t for c, t in zip(cl, tol)]
    VER = ["=SUM(tDash25[Sales])",
           '=(SUMIF(tDash25[Store_ID],"ST01",tDash25[Sales])+SUMIF(tDash25[Store_ID],"ST02",tDash25[Sales]))/SUM(tDash25[Sales])',
           "=MEDIAN(tSalary[Annual_Salary_NGN])", '=COUNTIF(tLOS[Readmitted_30d],"Yes")/COUNTA(tLOS[Readmitted_30d])',
           "=SUM(tHotel[Is_Cancelled])/ROWS(tHotel)", "=CORREL(tStudents[Lecture_Attendance_Pct],tStudents[Final_Score])"]
    real = [float(c[2]) for c in cl]

    slide(m, "4.12.1")
    df = pd.DataFrame({"Claim": [c[0] for c in cl], "Claimed": [float(c[1]) for c in cl], "Tolerance": tol, "Verified": real})
    t = m.table(df, "tClaims", "Six claims an AI assistant made, each recomputed with its own formula",
                fmts={"Claimed": "#,##0.000", "Tolerance": "#,##0.000", "Verified": "#,##0.000"},
                calc={"Verdict": ('=IF(ABS([@Verified]-[@Claimed])<=[@Tolerance],"VERIFIED","WRONG")', "gen",
                                  ["VERIFIED" if o else "WRONG" for o in ok])},
                label="tClaims: each Verified cell is its own formula on the data (click one to read it)")
    nf = m.k.b.nf("#,##0.000", border=1, border_color="#BBBBBB")
    for i, fx in enumerate(VER):
        m.ws.write_formula(t.t.r0 + 1 + i, t.t.ci("Verified"), fx, nf, real[i])
    it = [("how many claims are wrong", '=COUNTIF(tClaims[Verdict],"WRONG")', len(cl) - sum(ok), "int"),
          ("how far the median-salary claim is from the truth (claimed − real)", "=12500000-MEDIAN(tSalary[Annual_Salary_NGN])",
           12.5e6 - real[2], N),
          ("how far the cancellation claim is from the truth (claimed − real)", "=0.22-AVERAGE(tHotel[Is_Cancelled])", 0.22 - real[4], "pct"),
          ("how far the correlation claim is from the truth (claimed − real, 2 decimals)",
           "=ROUND(0.81-CORREL(tStudents[Lecture_Attendance_Pct],tStudents[Final_Score]),2)", round(0.81 - real[5], 2), "dec2"),
          ("how far the sales claim is from the truth (claimed − real)", "=733200000-SUM(tDash25[Sales])", 733.2e6 - real[0], N),
          ("how far the Lagos-share claim is from the truth (claimed − real)",
           '=0.3-(SUMIF(tDash25[Store_ID],"ST01",tDash25[Sales])+SUMIF(tDash25[Store_ID],"ST02",tDash25[Sales]))/SUM(tDash25[Sales])',
           0.3 - real[1], "pct"),
          ("how far the readmission claim is from the truth (claimed − real)", '=0.087-COUNTIF(tLOS[Readmitted_30d],"Yes")/ROWS(tLOS)',
           0.087 - real[3], "pct"),
          ("the verified value of claim 3 in tClaims", "=INDEX(tClaims[Verified],3)", real[2], N),
          ("the verified value of claim 5 in tClaims", "=INDEX(tClaims[Verified],5)", real[4], "pct"),
          ("the verdict on claim 6", "=INDEX(tClaims[Verdict],6)", "VERIFIED" if ok[5] else "WRONG", "text")]
    run(m, "Recompute every claim on the data", [
        "List each AI claim with the number it states (tClaims, above).",
        "Write a formula for each claim on the source table: =MEDIAN(tSalary[Annual_Salary_NGN]) for the median claim.",
        "Claimed − real shows how far off it is; right and wrong claims look identical until you check.",
        "Never repeat a claim you have not recomputed."], it)
    m.tf("A hallucinated number is usually easy to spot because it looks odd.", False, "Hallucinations are fluent and plausible.")

    slide(m, "4.12.2")
    rel = lambda i: abs(real[i] - cl[i][1]) / abs(real[i])  # noqa: E731
    it = [("how many claims pass the protocol", '=COUNTIF(tClaims[Verdict],"VERIFIED")', sum(ok), "int"),
          ("the relative error of claim 3 (the median salary)", "=ABS(INDEX(tClaims[Verified],3)-INDEX(tClaims[Claimed],3))/INDEX(tClaims[Verified],3)",
           rel(2), "pct")]
    it += [(f"the relative error of claim {i + 1}", f"=ABS(INDEX(tClaims[Verified],{i + 1})-INDEX(tClaims[Claimed],{i + 1}))/INDEX(tClaims[Verified],{i + 1})",
            rel(i), "pct") for i in (0, 1, 3, 4, 5)]
    it += [("the absolute gap on claim 5", "=ABS(INDEX(tClaims[Verified],5)-INDEX(tClaims[Claimed],5))", abs(real[4] - 0.22), "pct"),
           ("the share of claims that pass", '=COUNTIF(tClaims[Verdict],"VERIFIED")/ROWS(tClaims)', sum(ok) / len(cl), "pct"),
           ("the tolerance set for claim 1", "=INDEX(tClaims[Tolerance],1)", tol[0], N)]
    run(m, "Apply the verification protocol", [
        "1 Recompute from the source. 2 Set a tolerance for rounding. 3 Compare. 4 Mark VERIFIED or WRONG. 5 Correct or remove.",
        "Verdict: =IF(ABS([@Verified]−[@Claimed])<=[@Tolerance],\"VERIFIED\",\"WRONG\").",
        "Relative error = ABS(real − claimed) ÷ real: compare claims of different sizes on one scale.",
        "A rounded-but-true claim (₦733.2m) passes; a plausible but false one (₦12.5m median) fails."], it)
    m.yn("Should the rounded claim 'FY2025 sales were ₦733.2m' pass when the ledger says ₦733,215,255?", "Yes",
         "It is within the rounding tolerance.")

    slide(m, "4.12.3")
    zs = lambda z: f'SUMIFS(tDash25[Sales],tDash25[Zone],"{z}")'  # noqa: E731
    cs = lambda c: f'SUMIFS(tDash25[Sales],tDash25[Category],"{c}")'  # noqa: E731
    tot = float(D25.Sales.sum())
    zn = D25.groupby("Zone").Sales.sum()
    cn = D25.groupby("Category").Sales.sum()
    it = [("the AI zone table's total (South-East missing)", f"={zs('South-West')}+{zs('South-South')}+{zs('North-Central')}",
           float(zn.drop("South-East").sum()), N),
          ("its difference from the ledger control total", f"=SUM(tDash25[Sales])-({zs('South-West')}+{zs('South-South')}+{zs('North-Central')})",
           float(zn["South-East"]), N)]
    for z in ("South-West", "South-South", "North-Central"):
        others = [x for x in ZONES if x != z]
        it.append((f"the difference from the ledger if an AI zone table left out {z}",
                   f"=SUM(tDash25[Sales])-(" + "+".join(zs(x) for x in others) + ")", float(zn[z]), N))
    for c in ("Technology", "Furniture", "Office Supplies"):
        others = [x for x in ("Office Supplies", "Furniture", "Technology") if x != c]
        it.append((f"the difference from the ledger if an AI category table left out {c}",
                   f"=SUM(tDash25[Sales])-(" + "+".join(cs(x) for x in others) + ")", float(cn[c]), N))
    it += [("ledger rows an AI table without South-East would cover", '=ROWS(tDash25)-COUNTIF(tDash25[Zone],"South-East")',
            int((D25.Zone != "South-East").sum()), "int")]
    run(m, "Reconcile an AI table to the control total", [
        "Control total: a figure taken straight from the source, =SUM(tDash25[Sales]) for FY2025 sales.",
        "Add up the AI's table and subtract it from the control total. Any difference means rows are missing or doubled.",
        "Here the difference equals the South-East total exactly: the AI dropped one zone.",
        "Check rows too: the rows behind the AI table must equal the source rows."], it)
    m.yn("The AI's zone table adds up to ₦610.3m but the ledger says ₦733.2m. Do you publish it?", "No",
         "It fails the control total: a zone is missing.")

    slide(m, "4.12.4")
    cases = [("the average Mercyland stay is 5 days", "=AVERAGE(tLOS[LOS_Days])-5", float(LOS.LOS_Days.mean()) - 5, "dec2"),
             ("the average hotel booking is 3 nights", "=AVERAGE(tHotel[Nights])-3", float(H.Nights.mean()) - 3, "dec2"),
             ("the average exam score is 70", "=AVERAGE(tStudents[Final_Score])-70", float(CV.Final_Score.mean()) - 70, "dec2"),
             ("the median online order is ₦50,000", "=MEDIAN(tOrders[total_price])-50000", float(O.total_price.median()) - 50000, N),
             ("the average store sales line is ₦250,000", "=AVERAGE(tDash25[Sales])-250000", float(D25.Sales.mean()) - 250000, N),
             ("Corporate bookings cancel 15% of the time", '=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Sales_Channel],"Corporate")-0.15',
              float(H[H.Sales_Channel == "Corporate"].Is_Cancelled.mean()) - 0.15, "pct"),
             ("average occupancy at Mercyland was 80%", "=AVERAGE(tCensus23[Occupancy_Pct])-0.8", float(C23.Occupancy_Pct.mean()) - 0.8, "pct"),
             ("the average respondent has 10 years of experience", "=AVERAGE(tSalary[Years_of_Experience])-10",
              float(S.Years_of_Experience.mean()) - 10, "dec2"),
             ("study hours and exam score correlate at 0.75", "=CORREL(tStudents[Study_Hours_Wk],tStudents[Final_Score])-0.75",
              float(CV.Study_Hours_Wk.corr(CV.Final_Score)) - 0.75, "dec2"),
             ("the average Mercyland bill is ₦500,000", "=AVERAGE(tLOS[Bill_Amount_NGN])-500000", float(LOS.Bill_Amount_NGN.mean()) - 500000, N)]
    cases = [(f"real minus claimed for the AI claim '{a}'", f, round(v, 2) if fm in ("dec2",) else v, fm) for a, f, v, fm in cases]
    for i, c in enumerate(cases):
        if c[3] == "dec2":
            cases[i] = (c[0], f"=ROUND({c[1][1:]},2)", c[2], "dec2")
    run(m, "Test suspiciously neat claims", [
        "Warning signs: round numbers (22%, 5 days), neat strong links (r = 0.81), figures with no source, columns that do not exist.",
        "For each neat claim, compute real − claimed from the data.",
        "Close but off is the most dangerous case: it survives a quick look.",
        "Keep the claims that pass; correct the rest with the real figure and its formula."], cases)
    m.mc("Which is a warning sign of a hallucination?", ["A suspiciously round number with no source", "A number with its formula",
                                                         "A figure that matches the ledger", "A cited table"], "A", "Recompute it.")

    slide(m, "4.12.5")
    lg = pd.DataFrame({"When": ["2026-01-12 10:40", "2026-01-12 11:05", "2026-01-12 11:30", "2026-01-12 14:10", "2026-01-13 09:15",
                                "2026-01-13 10:00", "2026-01-13 11:45", "2026-01-13 15:20"],
                       "Task": ["Zone revenue SQL", "Explain RANK.EQ ties", "Median salary claim", "Draft summary text",
                                "Category revenue SQL", "Cancellation claim", "Formula for female Senior average", "Slide titles"],
                       "Tool": ["Copilot", "ChatGPT", "ChatGPT", "Copilot", "Copilot", "ChatGPT", "Copilot", "ChatGPT"],
                       "Check": ["Control total", "Microsoft docs", "Recomputed", "Numbers recomputed", "Control total", "Recomputed",
                                 "Filter test", "Word count"],
                       "Outcome": ["Discarded", "Kept", "Corrected", "Corrected", "Kept", "Corrected", "Kept", "Kept"]})
    m.table(lg, "tLog", "Provenance log for the week's AI-assisted work",
            label="tLog: one row per AI use (prompt saved separately); every row has a check and an outcome")
    cnt = lambda c, v: int((lg[c] == v).sum())  # noqa: E731
    it = [("how many AI outputs were discarded", '=COUNTIF(tLog[Outcome],"Discarded")', cnt("Outcome", "Discarded"), "int"),
          ("how many outputs were checked against a control total", '=COUNTIF(tLog[Check],"Control total")', cnt("Check", "Control total"), "int"),
          ("how many outputs were kept", '=COUNTIF(tLog[Outcome],"Kept")', cnt("Outcome", "Kept"), "int"),
          ("how many outputs were corrected", '=COUNTIF(tLog[Outcome],"Corrected")', cnt("Outcome", "Corrected"), "int"),
          ("how many log rows used Copilot", '=COUNTIF(tLog[Tool],"Copilot")', cnt("Tool", "Copilot"), "int"),
          ("how many log rows used ChatGPT", '=COUNTIF(tLog[Tool],"ChatGPT")', cnt("Tool", "ChatGPT"), "int"),
          ("how many Copilot outputs were kept", '=COUNTIFS(tLog[Tool],"Copilot",tLog[Outcome],"Kept")',
           int(((lg.Tool == "Copilot") & (lg.Outcome == "Kept")).sum()), "int"),
          ("how many ChatGPT outputs were corrected", '=COUNTIFS(tLog[Tool],"ChatGPT",tLog[Outcome],"Corrected")',
           int(((lg.Tool == "ChatGPT") & (lg.Outcome == "Corrected")).sum()), "int"),
          ("the share of outputs that were not kept as they came", '=1-COUNTIF(tLog[Outcome],"Kept")/ROWS(tLog)',
           1 - cnt("Outcome", "Kept") / len(lg), "pct"),
          ("how many outputs were recomputed", '=COUNTIF(tLog[Check],"Recomputed")', cnt("Check", "Recomputed"), "int")]
    run(m, "Keep a provenance log you can query", [
        "Log every AI use as a table row: when, task, tool, check performed, outcome. Save the prompt text alongside.",
        "Make it an Excel table (Ctrl+T) so you can count with COUNTIF and COUNTIFS.",
        "A reviewer should be able to trace any number back to its prompt and its check.",
        "Rows with no check are not finished work."], it)
    m.tf("A provenance log only needs the final answer, not the prompt or the check.", False,
         "It records prompt, tool, check and outcome so the work can be audited.")

    slide(m, "4.12.6")
    ao = pd.DataFrame({"Output": ["Zone revenue SQL", "Median salary claim", "Female Senior formula", "Category SQL", "Slide title draft",
                                  "Lead-time explanation", "Chart colour code", "Readmission formula"],
                       "Invents": ["No", "No", "No", "Yes", "No", "No", "No", "Yes"],
                       "Failed_Checks": [2, 1, 0, 0, 0, 0, 0, 1],
                       "Can_Explain": ["Yes", "Yes", "Yes", "Yes", "Yes", "No", "Yes", "Yes"]})
    act = ["Discard" if (a == "Yes" or b >= 2 or c == "No") else "Patch" for a, b, c in zip(ao.Invents, ao.Failed_Checks, ao.Can_Explain)]
    m.table(ao, "tAIOut", "Eight AI outputs and the discard rule", fmts={"Failed_Checks": "int"},
            calc={"Action": ('=IF(OR([@Invents]="Yes",[@Failed_Checks]>=2,[@Can_Explain]="No"),"Discard","Patch")', "gen", act)},
            label="tAIOut: Action = Discard if it invents things, fails checks twice, or you cannot explain it")
    it = [("how many outputs the rule discards", '=COUNTIF(tAIOut[Action],"Discard")', act.count("Discard"), "int"),
          ("the action for output 1 (zone revenue SQL)", "=INDEX(tAIOut[Action],1)", act[0], "text")]
    it += [(f"the action for output {i + 1} ({ao.Output[i]})", f"=INDEX(tAIOut[Action],{i + 1})", act[i], "text") for i in range(1, 8)]
    it += [("how many outputs can be patched", '=COUNTIF(tAIOut[Action],"Patch")', act.count("Patch"), "int"),
           ("how many outputs invented something", '=COUNTIF(tAIOut[Invents],"Yes")', int((ao.Invents == "Yes").sum()), "int")]
    run(m, "Apply the discard rule to each output", [
        "Discard if any of: it invents columns or functions; it fails verification twice; you cannot explain how it works.",
        "Write the rule once as a calculated column: =IF(OR(...),\"Discard\",\"Patch\").",
        "Patch only small issues (formatting, a label); rewrite discarded work yourself.",
        "Log the decision in tLog."], it)
    m.yn("An AI query gives the right total, but you cannot explain how it works. Keep it?", "No", "If you cannot explain it, you cannot sign it.")

    slide(m, "4.12.7")
    nw = len(cl) - sum(ok)
    it = [("days between preparation (12 Jan 2026) and review (13 Jan 2026)", "=DATE(2026,1,13)-DATE(2026,1,12)", 1, "int"),
          ("the sign-off status: ready only if no claim is still wrong", '=IF(COUNTIF(tClaims[Verdict],"WRONG")=0,"Ready","Not ready")',
           "Ready" if nw == 0 else "Not ready", "text"),
          ("how many claims must be corrected before sign-off", '=ROWS(tClaims)-COUNTIF(tClaims[Verdict],"VERIFIED")', nw, "int"),
          ("the share of claims verified, for the sign-off block", '=ROUND(COUNTIF(tClaims[Verdict],"VERIFIED")/ROWS(tClaims),2)',
           round(sum(ok) / len(cl), 2), "pct"),
          ("the status if the log still has a discarded output", '=IF(COUNTIF(tLog[Outcome],"Discarded")>0,"Check the rewrite","Ready")',
           "Check the rewrite", "text"),
          ("days between preparation and a review on 20 Jan 2026", "=DATE(2026,1,20)-DATE(2026,1,12)", 8, "int"),
          ("the status if review must happen within 5 days and happened on 20 Jan",
           '=IF(DATE(2026,1,20)-DATE(2026,1,12)<=5,"On time","Late")', "Late", "text"),
          ("the status for a review on 15 Jan with the same 5-day rule", '=IF(DATE(2026,1,15)-DATE(2026,1,12)<=5,"On time","Late")',
           "On time", "text"),
          ("how many AI uses the reviewer must trace (rows in tLog)", "=ROWS(tLog)", 8, "int")]
    run(m, "Fill the sign-off block with live checks", [
        "The analyst who signs is responsible for every number, however it was produced.",
        "Sign-off block: prepared by, checks done, reviewer, date. Make the status a formula on the checks.",
        "Status: =IF(COUNTIF(tClaims[Verdict],\"WRONG\")=0,\"Ready\",\"Not ready\").",
        "The reviewer re-runs at least the control totals before signing."], it)
    m.tf("If an AI produced a wrong number, the AI vendor is responsible, not the analyst.", False, "The person who signs is responsible.")

    slide(m, "4.12.8")
    ck = pd.DataFrame({"Check": ["Schema only, no rows pasted", "Claims recomputed", "Control total matches", "Provenance logged",
                                 "Discard rule applied", "Second reviewer", "Personal data removed", "Sources cited"],
                       "Pass": ["Yes", "Yes", "Yes", "Yes", "Yes", "No", "Yes", "No"]})
    m.table(ck, "tCheck", "Release checklist for the AI-assisted zone revenue analysis",
            label="tCheck: one row per check; release only when every row passes")
    np_ = int((ck.Pass == "No").sum())
    it = [("how many checks pass", '=COUNTIF(tCheck[Pass],"Yes")', int((ck.Pass == "Yes").sum()), "int"),
          ("the release decision", '=IF(COUNTIF(tCheck[Pass],"No")=0,"Release","Hold")', "Release" if np_ == 0 else "Hold", "text"),
          ("how many checks still fail", '=COUNTIF(tCheck[Pass],"No")', np_, "int"),
          ("the share of checks passed", '=COUNTIF(tCheck[Pass],"Yes")/ROWS(tCheck)', float((ck.Pass == "Yes").mean()), "pct"),
          ("the result of check 6", "=INDEX(tCheck[Pass],6)", "No", "text"),
          ("the result of check 3", "=INDEX(tCheck[Pass],3)", "Yes", "text"),
          ("the name of check 8", "=INDEX(tCheck[Check],8)", ck.Check[7], "text"),
          ("the corrected zone revenue control total in ₦m (1 decimal)", "=ROUND(SUM(tAIZone[Correct_Revenue])/1000000,1)",
           round(float(F14.OKR.sum()) / 1e6, 1), "dec2"),
          ("the number of checks on the list", "=ROWS(tCheck)", len(ck), "int")]
    run(m, "Run the release checklist", [
        "Write each check as a row with Yes or No; make the release decision a formula.",
        "Release: =IF(COUNTIF(tCheck[Pass],\"No\")=0,\"Release\",\"Hold\").",
        "Fix the failing checks (here: a second reviewer and cited sources), then re-run.",
        "Keep the checklist with the file so the next reviewer sees it."], it)
    m.open("Two checks fail (second reviewer, sources cited). Write what you do before release.",
           "Ask a second analyst to review the numbers and the method; add the source tables and prompts to the provenance log; "
           "change both rows to Yes; the release decision then reads Release.")


# ======================================================================================================== 4.13
def m413(m, k):
    slide(m, "4.13.1")
    it = [("how many Mercyland patients were children (under 18)", '=COUNTIF(tLOS[Age],"<18")', int((LOS.Age < 18).sum()), "int"),
          ("how many Kingsway students are flagged at risk", '=COUNTIF(tStudents[At_Risk],"Yes")', int((CV.At_Risk == "Yes").sum()), "int"),
          ("how many patients were 65 or older", '=COUNTIF(tLOS[Age],">=65")', int((LOS.Age >= 65).sum()), "int"),
          ("how many salary respondents gave their gender as Other (a very small group)", '=COUNTIFS(tSalary[Gender],"Other")',
           int((S.Gender == "Other").sum()), "int"),
          ("how many patients were readmitted within 30 days", '=COUNTIFS(tLOS[Readmitted_30d],"Yes")', int((LOS.Readmitted_30d == "Yes").sum()), "int"),
          ("how many patients were under 5", '=COUNTIF(tLOS[Age],"<5")', int((LOS.Age < 5).sum()), "int"),
          ("how many respondents are 25 or younger", '=COUNTIF(tSalary[Age],"<=25")', int((S.Age <= 25).sum()), "int"),
          ("how many students in Arts & Education are at risk", '=COUNTIFS(tStudents[Faculty],"Arts & Education",tStudents[At_Risk],"Yes")',
           int(((CV.Faculty == "Arts & Education") & (CV.At_Risk == "Yes")).sum()), "int"),
          ("how many female patients were in Obstetrics & Gynaecology",
           '=COUNTIFS(tLOS[Department],"Obstetrics & Gynaecology",tLOS[Gender],"Female")',
           int(((LOS.Department == "Obstetrics & Gynaecology") & (LOS.Gender == "Female")).sum()), "int"),
          ("how many hotel guests are returning guests", '=COUNTIF(tHotel[Returning_Guest],"Yes")', int((H.Returning_Guest == "Yes").sum()), "int")]
    run(m, "Count the people behind the rows", [
        "Every row is a person: a patient, a student, an employee, a guest.",
        "Count the groups who could be harmed most if the data leaked: children, at-risk students, tiny groups.",
        "=COUNTIF(tLOS[Age],\"<18\") counts child patients; tiny counts (like 7) need extra care.",
        "Write down who is in each dataset before you start any analysis."], it)
    m.mc("Data ethics is about ...", ["using data fairly, lawfully and safely", "making charts look good", "speed", "file size"], "A",
         "People are behind every row.")

    slide(m, "4.13.2")
    bands = [(21, 24), (25, 29), (30, 34), (35, 39), (40, 49), (50, 62)]
    it = [(f"respondents aged {a}-{b} (a banded quasi-identifier)", f'=COUNTIFS(tSalary[Age],">={a}",tSalary[Age],"<={b}")',
           int(((S.Age >= a) & (S.Age <= b)).sum()), "int") for a, b in bands]
    it += [(f"patients aged {a}-{b}", f'=COUNTIFS(tLOS[Age],">={a}",tLOS[Age],"<={b}")', int(((LOS.Age >= a) & (LOS.Age <= b)).sum()), "int")
           for a, b in ((0, 17), (18, 39), (40, 64), (65, 120))]
    it += [("respondents with the single most common exact age", "=COUNTIF(tSalary[Age],MODE.SNGL(tSalary[Age]))",
            int(S.Age.value_counts().max()), "int")]
    run(m, "Replace exact ages with bands", [
        "Direct identifiers (name, email, phone) never leave the database. Quasi-identifiers (date of birth, exact age, town) "
        "identify people in combination.",
        "Band them: count respondents aged 25-29 with =COUNTIFS(tSalary[Age],\">=25\",tSalary[Age],\"<=29\").",
        "Wide bands make groups larger and people harder to single out.",
        "Analyse by the pseudonym (Respondent_ID, customer_id), never by name."], it, n=9)
    m.pick("Exact date of birth is ...", ["A direct identifier", "A quasi-identifier", "Not personal data"], "A quasi-identifier",
           "Combined with gender and town it can identify a person.")

    slide(m, "4.13.3")
    cc = lambda d, a, b: int(((LOS.Department == d) & (LOS.Age >= a) & (LOS.Age <= b)).sum())  # noqa: E731
    it = [("child patients (under 18) in Cardiology", '=COUNTIFS(tLOS[Department],"Cardiology",tLOS[Age],"<18")', cc("Cardiology", 0, 17), "int"),
          ("the publishable value: the count, or 'Suppressed' if it is below 5",
           '=IF(COUNTIFS(tLOS[Department],"Cardiology",tLOS[Age],"<18")<5,"Suppressed",COUNTIFS(tLOS[Department],"Cardiology",tLOS[Age],"<18"))',
           "Suppressed" if cc("Cardiology", 0, 17) < 5 else str(cc("Cardiology", 0, 17)), "text")]
    for d in ("Surgery", "Internal Medicine", "Obstetrics & Gynaecology"):
        it.append((f"child patients in {d}", f'=COUNTIFS(tLOS[Department],"{d}",tLOS[Age],"<18")', cc(d, 0, 17), "int"))
    for d in ("Paediatrics", "Cardiology", "Surgery"):
        it.append((f"patients aged 80 or over in {d}", f'=COUNTIFS(tLOS[Department],"{d}",tLOS[Age],">=80")', cc(d, 80, 200), "int"))
    it += [("readmitted children in Paediatrics", '=COUNTIFS(tLOS[Department],"Paediatrics",tLOS[Readmitted_30d],"Yes",tLOS[Age],"<18")',
            int(((LOS.Department == "Paediatrics") & (LOS.Readmitted_30d == "Yes") & (LOS.Age < 18)).sum()), "int"),
           ("readmitted patients aged 80+ in Cardiology", '=COUNTIFS(tLOS[Department],"Cardiology",tLOS[Readmitted_30d],"Yes",tLOS[Age],">=80")',
            int(((LOS.Department == "Cardiology") & (LOS.Readmitted_30d == "Yes") & (LOS.Age >= 80)).sum()), "int")]
    run(m, "Aggregate health data with a minimum cell size", [
        "Health data is special-category: publish aggregates only, and suppress any cell below 5.",
        "Count a cell: =COUNTIFS(tLOS[Department],\"Cardiology\",tLOS[Age],\"<18\").",
        "Wrap it: =IF(count<5,\"Suppressed\",count) so small cells never appear.",
        "Remove Patient_Name and Patient_No before any extract (our tLOS already has none)."], it)
    m.yn("A table shows 2 readmitted children in one department. Can it be published as it is?", "No",
         "Cells below 5 are suppressed: they can identify a child.")

    slide(m, "4.13.4")
    nl, cl = LOS.shape[1], 22
    it = [("columns in tLOS", "=COLUMNS(tLOS)", nl, "int"),
          ("tLOS cells you avoid extracting by keeping only 3 columns", "=ROWS(tLOS)*(COLUMNS(tLOS)-3)", len(LOS) * (nl - 3), "int"),
          ("columns to drop from the 22-column admissions extract", "=22-3", 19, "int"),
          ("the share of the 22 columns you keep", "=3/22", 3 / 22, "pct"),
          ("tHotel cells you avoid by keeping only Days_Ahead and Is_Cancelled", "=ROWS(tHotel)*(COLUMNS(tHotel)-2)", len(H) * (H.shape[1] - 2), "int"),
          ("tSalary cells you avoid by keeping 3 columns for the pay-gap question", "=ROWS(tSalary)*(COLUMNS(tSalary)-3)",
           len(S) * (S.shape[1] - 3), "int"),
          ("the share of tLOS columns you keep for a 3-column question", "=3/COLUMNS(tLOS)", 3 / nl, "pct"),
          ("rows you need for a 2023 readmission question", "=COUNTIFS(tLOS[Admit_Date],\">=\"&DATE(2023,1,1),tLOS[Admit_Date],\"<=\"&DATE(2023,12,31))",
           int(((LOS.Admit_Date >= "2023-01-01") & (LOS.Admit_Date <= "2023-12-31")).sum()), "int"),
          ("tStudents cells you avoid by keeping 2 columns", "=ROWS(tStudents)*(COLUMNS(tStudents)-2)", len(CV) * (CV.shape[1] - 2), "int"),
          ("columns to drop from tStudents for a 2-column question", "=COLUMNS(tStudents)-2", CV.shape[1] - 2, "int")]
    run(m, "Extract only what the question needs", [
        "Write the question first: 'Which departments have the highest readmission rate?'",
        "List the columns it needs (Department, Readmitted_30d, year) and drop the rest.",
        "Measure what you avoided: rows × (columns − kept) cells never leave the source system.",
        "Fewer columns means less to protect, less to leak and less to explain."], it)
    m.tf("Extracting every column 'just in case' is good practice.", False, "Minimisation: only what the question needs.")

    slide(m, "4.13.5")
    wb = F14.WBP.reset_index()
    wb.columns = ["Programme", "Respondents", "PHQ9_Positive"]
    m.table(wb, "tWB", "Kingsway wellbeing survey: aggregates by programme (no individual rows)",
            fmts={"Respondents": "int", "PHQ9_Positive": "int"},
            calc={"Rate": ("=[@PHQ9_Positive]/[@Respondents]", "pct", list(wb.PHQ9_Positive / wb.Respondents)),
                  "Publish": ('=IF([@PHQ9_Positive]<5,"Suppress","Publish")', "gen",
                              ["Suppress" if x < 5 else "Publish" for x in wb.PHQ9_Positive])},
            label="tWB: the only form in which the sensitive survey enters this workbook")
    r = wb.set_index("Programme")
    it = [("the smallest programme", "=MIN(tWB[Respondents])", int(wb.Respondents.min()), "int"),
          ("the positive-screen rate in English", '=INDEX(tWB[Rate],MATCH("English",tWB[Programme],0))',
           float(r.PHQ9_Positive["English"] / r.Respondents["English"]), "pct")]
    for p in ("Electrical Engineering", "Accounting", "Computer Science", "Political Science", "Microbiology"):
        it.append((f"the positive-screen rate in {p}", f'=INDEX(tWB[Rate],MATCH("{p}",tWB[Programme],0))',
                   float(r.PHQ9_Positive[p] / r.Respondents[p]), "pct"))
    it += [("how many programme rows must be suppressed", '=COUNTIF(tWB[Publish],"Suppress")', int((wb.PHQ9_Positive < 5).sum()), "int"),
           ("the overall positive-screen rate", "=SUM(tWB[PHQ9_Positive])/SUM(tWB[Respondents])", float(wb.PHQ9_Positive.sum() / wb.Respondents.sum()), "pct"),
           ("how many times fewer unique people after banding age and dropping state (2,725 → 8), to 1 decimal",
            f"=ROUND({F14.UNIQ1}/{F14.UNIQ2},1)", round(F14.UNIQ1 / F14.UNIQ2, 1), "dec2")]
    run(m, "Publish aggregates with a suppression rule", [
        "Anonymise: remove direct identifiers, band quasi-identifiers (age bands, zone instead of state).",
        "Aggregate: publish counts and rates per group, never rows (tWB above).",
        "Suppression: =IF(count<5,\"Suppress\",\"Publish\") on every cell before release.",
        "Measure re-identification risk: count people unique on their combination before and after banding."], it)
    m.mc("Before banding, 2,725 survey respondents were unique on gender + exact age + state + programme. This means ...",
         ["many could be re-identified", "the survey is anonymous", "the data is wrong", "nothing"], "A",
         "Unique combinations single people out.")

    slide(m, "4.13.6")
    us = pd.DataFrame({"Use": ["Readmission study", "Marketing email to customers", "Delivery analysis", "Wellbeing research",
                               "Wellbeing results to employers", "Sales forecast", "Patient follow-up calls", "Survey of salaries"],
                       "Dataset": ["Mercyland", "SuperMart Online", "SuperMart Online", "Wellbeing survey", "Wellbeing survey",
                                   "SuperMart Stores", "Mercyland", "Salary survey"],
                       "Needs_Consent": ["No", "Yes", "No", "Yes", "Yes", "No", "No", "Yes"],
                       "Has_Consent": ["No", "No", "No", "Yes", "No", "No", "No", "Yes"],
                       "Approved": ["Yes", "No", "Yes", "Yes", "No", "Yes", "Yes", "Yes"]})
    allowed = ["Allowed" if (a == "Yes" and (n == "No" or h == "Yes")) else "Not allowed"
               for n, h, a in zip(us.Needs_Consent, us.Has_Consent, us.Approved)]
    m.table(us, "tUses", "Proposed uses of the bootcamp datasets",
            calc={"Decision": ('=IF(AND([@Approved]="Yes",OR([@Needs_Consent]="No",[@Has_Consent]="Yes")),"Allowed","Not allowed")', "gen", allowed)},
            label="tUses: a use is allowed only if it is approved and, where consent is needed, consent was given")
    it = [("how many proposed uses are allowed", '=COUNTIF(tUses[Decision],"Allowed")', allowed.count("Allowed"), "int"),
          ("the decision for use 2 (marketing email)", "=INDEX(tUses[Decision],2)", allowed[1], "text")]
    it += [(f"the decision for use {i + 1} ({us.Use[i].lower()})", f"=INDEX(tUses[Decision],{i + 1})", allowed[i], "text")
           for i in (0, 3, 4, 6)]
    it += [("how many uses need consent", '=COUNTIF(tUses[Needs_Consent],"Yes")', int((us.Needs_Consent == "Yes").sum()), "int"),
           ("how many uses need consent but do not have it", '=COUNTIFS(tUses[Needs_Consent],"Yes",tUses[Has_Consent],"No")',
            int(((us.Needs_Consent == "Yes") & (us.Has_Consent == "No")).sum()), "int"),
           ("how many Mercyland uses are allowed", '=COUNTIFS(tUses[Dataset],"Mercyland",tUses[Decision],"Allowed")',
            sum(1 for d, a in zip(us.Dataset, allowed) if d == "Mercyland" and a == "Allowed"), "int"),
           ("how many uses are not approved", '=COUNTIF(tUses[Approved],"No")', int((us.Approved == "No").sum()), "int")]
    run(m, "Check purpose and consent before each new use", [
        "Each use needs a lawful basis: consent, contract, legal duty, vital or public interest, or legitimate interest.",
        "A new purpose (marketing, sharing with employers) needs its own check, even for data you already hold.",
        "Write the rule as a column: approved AND (no consent needed OR consent given).",
        "Count the uses that fail and stop them before any analysis starts."], it)
    m.yn("Customers gave their data to receive deliveries. Can you email them marketing offers without consent?", "No",
         "Marketing is a new purpose that needs consent.")

    slide(m, "4.13.7")
    s2 = S[S.Gender.isin(["Male", "Female"])]
    gap = lambda **kw: 1 - avg(s2, Gender="Female", **kw) / avg(s2, Gender="Male", **kw)  # noqa: E731
    G = '=1-AVERAGEIFS({s},tSalary[Gender],"Female"{x})/AVERAGEIFS({s},tSalary[Gender],"Male"{x})'
    it = [("the raw gender pay gap, all levels", G.format(s=SAL, x=""), gap(), "pct"),
          ("the pay gap within the Mid level", G.format(s=SAL, x=',tSalary[Seniority],"Mid"'), gap(Seniority="Mid"), "pct")]
    it += [(f"the pay gap within the {lv} level", G.format(s=SAL, x=f',tSalary[Seniority],"{lv}"'), gap(Seniority=lv), "pct")
           for lv in ("Junior", "Senior", "Executive")]
    for f in ("Software Engineering", "Marketing", "Engineering", "Data & Analytics"):
        it.append((f"the pay gap within {f}", G.format(s=SAL, x=f',tSalary[Job_Family],"{f}"'), gap(Job_Family=f), "pct"))
    it += [("how many respondents the Mid-level comparison rests on", '=COUNTIFS(tSalary[Seniority],"Mid",tSalary[Gender],"<>Other")',
            int(((S.Seniority == "Mid") & (S.Gender != "Other")).sum()), "int")]
    run(m, "Test for bias with a within-group comparison", [
        "Raw gap = 1 − female average ÷ male average, over everyone.",
        "Fairness check: compare like with like. Add a Seniority condition to both AVERAGEIFS.",
        "A gap that grows within a level is a lead to investigate, not a conclusion.",
        "Groups too small to report (7 'Other' respondents) are reported only as 'fewer than 10'."], it)
    m.mc("A raw pay gap of 9% shrinks to 2% within one level and grows to 14% within another. You should ...",
         ["investigate the level with the 14% gap", "report only the 9%", "ignore it", "delete the gender column"], "A",
         "Within-group comparisons point to where to look.")

    slide(m, "4.13.8")
    it = [("days from the bootcamp end (31 Mar 2026) to the deletion deadline 30 days later", "=DATE(2026,3,31)+30-DATE(2026,3,31)", 30, "int"),
          ("days left on 15 Apr 2026 before training extracts must be deleted (deadline 30 Apr 2026)", "=DATE(2026,4,30)-DATE(2026,4,15)", 15, "int"),
          ("days a file has been kept if saved on 5 Jan 2026 and checked on 30 Apr 2026", "=DATE(2026,4,30)-DATE(2026,1,5)", 115, "int"),
          ("the status of that file with a 90-day retention rule", '=IF(DATE(2026,4,30)-DATE(2026,1,5)>90,"Delete now","Keep")', "Delete now", "text"),
          ("days kept for a file saved on 1 Mar 2026, checked on 30 Apr 2026", "=DATE(2026,4,30)-DATE(2026,3,1)", 60, "int"),
          ("the status of that file with a 90-day rule", '=IF(DATE(2026,4,30)-DATE(2026,3,1)>90,"Delete now","Keep")', "Keep", "text"),
          ("days kept for a file saved on 10 Oct 2025, checked on 30 Apr 2026", "=DATE(2026,4,30)-DATE(2025,10,10)", 202, "int"),
          ("the status of the 10 Oct 2025 file with a 180-day rule", '=IF(DATE(2026,4,30)-DATE(2025,10,10)>180,"Delete now","Keep")', "Delete now", "text"),
          ("days kept for a file saved on 1 Dec 2025, checked on 30 Apr 2026", "=DATE(2026,4,30)-DATE(2025,12,1)", 150, "int"),
          ("the status of the 1 Dec 2025 file with a 180-day rule", '=IF(DATE(2026,4,30)-DATE(2025,12,1)>180,"Delete now","Keep")', "Keep", "text")]
    run(m, "Apply a retention rule to each file", [
        "Retention rule: how long each kind of data may be kept, then deleted.",
        "Days kept = check date − saved date. Status: =IF(days > rule,\"Delete now\",\"Keep\").",
        "Store on an encrypted laptop; share by restricted link, never as an email attachment.",
        "Record the deletion (date, file, who) in the log."], it)
    m.tf("Personal data may be kept forever if it might be useful later.", False, "Keep it only as long as the purpose needs.")

    slide(m, "4.13.9")
    ac = pd.DataFrame({"User": ["Analyst A", "Analyst B", "Intern C", "Manager D", "Analyst E", "Contractor F", "Analyst G", "DPO H"],
                       "Dataset": ["Mercyland", "Mercyland", "Mercyland", "SuperMart Online", "Salary survey", "Mercyland",
                                   "SuperMart Online", "Mercyland"],
                       "Owner_Approved": ["Yes", "Yes", "No", "Yes", "Yes", "No", "Yes", "Yes"],
                       "Last_Review": pd.to_datetime(["2026-01-05", "2025-06-10", "2025-12-01", "2026-02-01", "2025-09-15", "2025-03-01",
                                                      "2026-01-20", "2026-02-10"])})
    m.table(ac, "tAccess", "Who can open which dataset (access register, reviewed 1 Mar 2026)",
            fmts={"Last_Review": "date"}, label="tAccess: the data owner approves each user; reviews are due every 180 days")
    days = [(pd.Timestamp("2026-03-01") - d).days for d in ac.Last_Review]
    it = [("how many users have access without the owner's approval", '=COUNTIF(tAccess[Owner_Approved],"No")', int((ac.Owner_Approved == "No").sum()), "int"),
          ("days since user 2's last review (on 1 Mar 2026)", "=DATE(2026,3,1)-INDEX(tAccess[Last_Review],2)", days[1], "int"),
          ("how many users have Mercyland access", '=COUNTIF(tAccess[Dataset],"Mercyland")', int((ac.Dataset == "Mercyland").sum()), "int"),
          ("how many Mercyland users lack the owner's approval", '=COUNTIFS(tAccess[Dataset],"Mercyland",tAccess[Owner_Approved],"No")',
           int(((ac.Dataset == "Mercyland") & (ac.Owner_Approved == "No")).sum()), "int"),
          ("how many reviews are older than 180 days on 1 Mar 2026", '=COUNTIF(tAccess[Last_Review],"<"&(DATE(2026,3,1)-180))',
           sum(1 for d in ac.Last_Review if d < pd.Timestamp("2026-03-01") - pd.Timedelta(days=180)), "int")]
    for i in (5, 4, 2, 0):
        it.append((f"days since user {i + 1}'s last review", f"=DATE(2026,3,1)-INDEX(tAccess[Last_Review],{i + 1})", days[i], "int"))
    it.append(("how many SuperMart Online users are approved", '=COUNTIFS(tAccess[Dataset],"SuperMart Online",tAccess[Owner_Approved],"Yes")',
               int(((ac.Dataset == "SuperMart Online") & (ac.Owner_Approved == "Yes")).sum()), "int"))
    run(m, "Review the access register", [
        "Governance assigns roles: the data owner approves access, the analyst documents, the DPO reviews new uses.",
        "Count users without approval: =COUNTIF(tAccess[Owner_Approved],\"No\").",
        "Days since review = review date − Last_Review; anything over 180 days is overdue.",
        "Remove access that is unapproved or overdue, and record the change."], it)
    m.pick("Who approves access to the Mercyland extract?", ["The analyst", "The data owner", "Anyone in the team"], "The data owner",
           "Ownership and approval are governance roles.")


# ======================================================================================================== 4.14
def m414(m, k):
    st = ST.set_index("Store_Name")
    spm = (st.Sales_2025 / st.Floor_Area_sqm)
    med = float(spm.median())
    order = spm.sort_values(ascending=False).index
    slide(m, "4.14.1")
    df = pd.DataFrame({"Store_Name": list(order)})
    tb = m.table(df, "tSPM", "FY2025 sales per m², highest first (live from tDash25 and tStoreBench)",
                 calc={"Sales": ("=SUMIFS(tDash25[Sales],tDash25[Store_Name],[@Store_Name])", N, [float(st.Sales_2025[s]) for s in order]),
                       "Floor_Area": ("=INDEX(tStoreBench[Floor_Area_sqm],MATCH([@Store_Name],tStoreBench[Store_Name],0))", "int",
                                      [int(st.Floor_Area_sqm[s]) for s in order]),
                       "Sales_per_m2": ("=[@Sales]/[@Floor_Area]", N, [float(spm[s]) for s in order]),
                       "vs_Median": ("=[@Sales_per_m2]/MEDIAN([Sales_per_m2])-1", "pct", [float(spm[s] / med - 1) for s in order])},
                 label="tSPM: sales per m² against the chain median (the median is robust to the two large Lagos stores)")
    m.chart("bar", [{"name": "vs median", "categories": tb.ref("Store_Name"), "values": tb.ref("vs_Median"),
                     "points": [{"fill": {"color": "#B23A48" if spm[s] < med else "#1B998B"}} for s in order]}],
            f"{order[-1]} sells {1 - spm[order[-1]] / med:.0%} less per m² than the median store", "", "", rows=16, size=(640, 290),
            legend=False, y_fmt="0%")
    it = [("the chain median sales per m²", "=MEDIAN(tSPM[Sales_per_m2])", med, N),
          ("the store furthest below the median", "=INDEX(tSPM[Store_Name],MATCH(MIN(tSPM[vs_Median]),tSPM[vs_Median],0))", order[-1], "text"),
          ("how many stores are below the median", '=COUNTIF(tSPM[vs_Median],"<0")', int((spm < med).sum()), "int")]
    for s in ("Lagos - Ikeja", "Jos - Rayfield", "Uyo - Ewet", "Abuja - Garki", "Owerri - New Owerri", "Port Harcourt - GRA"):
        it.append((f"the sales per m² of {s}", f'=INDEX(tSPM[Sales_per_m2],MATCH("{s}",tSPM[Store_Name],0))', float(spm[s]), N))
    it.append(("the chain mean sales per m² (compare it with the median)", "=AVERAGE(tSPM[Sales_per_m2])", float(spm.mean()), N))
    run(m, "Benchmark each store against the chain median", [
        "A fit benchmark uses the same definition (FY2025 sales), the same period and comparable units (per m²).",
        "tSPM (above): Sales per m² = Sales ÷ Floor_Area; vs_Median = per m² ÷ MEDIAN of the column − 1.",
        "Use the median, not the mean: two big Lagos stores pull the mean up.",
        "Read the chart: red bars are below the median."], it)
    m.mc("Why benchmark sales per m² rather than total sales?", ["Stores differ in size", "It is a bigger number",
                                                                 "Totals are always wrong", "Excel needs it"], "A",
         "Per m² makes stores of different sizes comparable.")

    slide(m, "4.14.2")
    bul = F14.BUL.copy()
    bdf = pd.DataFrame({"Store_Name": bul.index, "Bulletin_FY_m": bul.fy.values.astype(float), "Months_Added_m": bul.months.values.astype(float)})
    stat = ["OK" if abs(a - c) <= 0.05 else "CHECK" for a, c in zip(bul.fy, bul.ledger)]
    m.table(bdf, "tBulletin", "The PDF's FY column and its 12 months added up (typed from the PDF), against the ledger (₦m)",
            fmts={"Bulletin_FY_m": "dec1", "Months_Added_m": "dec1"},
            calc={"Ledger_m": ("=SUMIFS(tDash25[Sales],tDash25[Store_Name],[@Store_Name])/1000000", "dec2", list(bul.ledger.astype(float))),
                  "Diff_m": ("=[@Bulletin_FY_m]-[@Ledger_m]", "dec2", list((bul.fy - bul.ledger).astype(float))),
                  "Status": ('=IF(ABS([@Diff_m])<=0.05,"OK","CHECK")', "gen", stat)},
            label="tBulletin: Module_4.14_Files › SuperMart_Monthly_Sales_Bulletin_2025.pdf checked against tDash25")
    it = [("how many stores agree with the ledger within ±₦0.05m", '=COUNTIF(tBulletin[Status],"OK")', stat.count("OK"), "int"),
          ("the PDF's FY figure for Lagos - Ikeja (₦m)", '=INDEX(tBulletin[Bulletin_FY_m],MATCH("Lagos - Ikeja",tBulletin[Store_Name],0))',
           float(bul.fy["Lagos - Ikeja"]), "dec2")]
    for s in ("Benin City - Ring Road", "Abuja - Garki", "Owerri - New Owerri"):
        it.append((f"the gap between the months added and the FY column for {s} (₦m)",
                   f'=ROUND(INDEX(tBulletin[Months_Added_m],MATCH("{s}",tBulletin[Store_Name],0))-INDEX(tBulletin[Bulletin_FY_m],MATCH("{s}",tBulletin[Store_Name],0)),1)',
                   round(float(bul.months[s] - bul.fy[s]), 1), "dec2"))
    for s in ("Uyo - Ewet", "Abuja - Garki", "Lagos - Lekki"):
        it.append((f"the PDF minus ledger difference for {s} (₦m, 2 decimals)",
                   f'=ROUND(INDEX(tBulletin[Diff_m],MATCH("{s}",tBulletin[Store_Name],0)),2)', round(float(bul.fy[s] - bul.ledger[s]), 2), "dec2"))
    it += [("the largest positive PDF − ledger difference (₦m, 2 decimals)", "=ROUND(MAX(tBulletin[Diff_m]),2)", round(float(bul["diff"].max()), 2), "dec2"),
           ("the most negative difference (₦m, 2 decimals)", "=ROUND(MIN(tBulletin[Diff_m]),2)", round(float(bul["diff"].min()), 2), "dec2")]
    run(m, "Check a PDF table against the ledger", [
        "Open Module_4.14_Files › SuperMart_Monthly_Sales_Bulletin_2025.pdf. Data › Get Data › From File › From PDF › the store table › Load.",
        "Next to each PDF figure, compute the ledger figure: SUMIFS on tDash25 ÷ 1,000,000 (₦m).",
        "Difference = PDF − ledger; Status = OK if within ±₦0.05m (the PDF rounds to ₦0.1m).",
        "Also add the 12 printed months: rounding each month can make them differ from the FY column."], it)
    m.do([("Open Module_4.14_Files › SuperMart_Monthly_Sales_Bulletin_2025.pdf. Data › Get Data › From File › From PDF, load the store table.",
           "Twelve store rows with monthly figures and an FY column, matching tBulletin.")], data="f414_bul")

    slide(m, "4.14.3")
    def msum(a, b):
        return float(MON[(MON.Month >= a) & (MON.Month <= b)].Sales.sum())
    W = 'tOrders[order_date],">="&DATE({y},1,1),tOrders[order_date],"<="&DATE({y},12,31)'
    o = lambda y, sts=None: float(O[(O.order_date.dt.year == y) & (O.order_status.isin(sts) if sts else True)].total_price.sum())  # noqa: E731
    MW = 'SUMIFS(tMonthly[Sales],tMonthly[Month],">="&DATE({a}),tMonthly[Month],"<="&DATE({b}))'
    it = [("SuperMart Stores, April 2024 to March 2025", "=" + MW.format(a="2024,4,1", b="2025,3,1"), msum("2024-04-01", "2025-03-01"), N),
          ("SuperMart Online 2025 gross (all orders)", f"=SUMIFS(tOrders[total_price],{W.format(y=2025)})", o(2025), N),
          ("SuperMart Online 2025 net (Delivered + Completed)",
           f'=SUMIFS(tOrders[total_price],{W.format(y=2025)},tOrders[order_status],"Delivered")+SUMIFS(tOrders[total_price],{W.format(y=2025)},tOrders[order_status],"Completed")',
           o(2025, ["Delivered", "Completed"]), N),
          ("SuperMart Stores, July 2024 to June 2025", "=" + MW.format(a="2024,7,1", b="2025,6,1"), msum("2024-07-01", "2025-06-01"), N),
          ("SuperMart Stores, April 2023 to March 2024", "=" + MW.format(a="2023,4,1", b="2024,3,1"), msum("2023-04-01", "2024-03-01"), N),
          ("SuperMart Online 2024 gross", f"=SUMIFS(tOrders[total_price],{W.format(y=2024)})", o(2024), N),
          ("SuperMart Online 2024 net",
           f'=SUMIFS(tOrders[total_price],{W.format(y=2024)},tOrders[order_status],"Delivered")+SUMIFS(tOrders[total_price],{W.format(y=2024)},tOrders[order_status],"Completed")',
           o(2024, ["Delivered", "Completed"]), N),
          ("the gap between Online 2025 gross and net", f'=SUMIFS(tOrders[total_price],{W.format(y=2025)},tOrders[order_status],"Cancelled")+'
           f'SUMIFS(tOrders[total_price],{W.format(y=2025)},tOrders[order_status],"Returned")', o(2025, ["Cancelled", "Returned"]), N),
          ("SuperMart Stores, October 2024 to September 2025", "=" + MW.format(a="2024,10,1", b="2025,9,1"), msum("2024-10-01", "2025-09-01"), N),
          ("SuperMart Stores, first half of 2025", "=" + MW.format(a="2025,1,1", b="2025,6,1"), msum("2025-01-01", "2025-06-01"), N)]
    run(m, "Line up periods and definitions before comparing", [
        "Two '2025 sales' figures are comparable only with the same period and definition.",
        "Shift the period with two date conditions on tMonthly[Month]: April 2024 to March 2025.",
        "Gross = all orders; net = Delivered + Completed only. Write both and label which is which.",
        "State the period and definition next to every benchmark figure."], it)
    m.yn("SuperMart Stores FY2025 (Jan-Dec) is ₦733.2m and a rival reports ₦639m for an April year-end. Are they comparable as they are?",
         "No", "Different periods: restate one to match the other.")

    slide(m, "4.14.4")
    RE = F14.RE
    dfc = pd.DataFrame({"Department": list(RE.index)})
    m.table(dfc, "tCI", "2023 readmission rate by department with a 95% interval",
            calc={"Admissions": ("=COUNTIF(tLOS[Department],[@Department])", "int", [int(x) for x in RE.n]),
                  "Rate": ('=COUNTIFS(tLOS[Department],[@Department],tLOS[Readmitted_30d],"Yes")/[@Admissions]', "pct", [float(x) for x in RE.p]),
                  "MoE_95": ("=1.96*SQRT([@Rate]*(1-[@Rate])/[@Admissions])", "pct", [float(x) for x in RE.moe]),
                  "Lower": ("=[@Rate]-[@MoE_95]", "pct", [float(a - c) for a, c in zip(RE.p, RE.moe)]),
                  "Upper": ("=[@Rate]+[@MoE_95]", "pct", [float(a + c) for a, c in zip(RE.p, RE.moe)])},
            label="tCI: margin of error = 1.96 × SQRT(rate × (1 − rate) ÷ admissions)")
    g = lambda d, c: f'INDEX(tCI[{c}],MATCH("{d}",tCI[Department],0))'  # noqa: E731
    lo, hi = RE.p - RE.moe, RE.p + RE.moe
    ov = lambda a, b: "Overlap" if (lo[a] <= hi[b] and lo[b] <= hi[a]) else "Separate"  # noqa: E731
    it = [("the Cardiology lower bound", "=" + g("Cardiology", "Lower"), float(lo["Cardiology"]), "pct"),
          ("whether Surgery and Internal Medicine overlap",
           f'=IF(AND({g("Surgery", "Lower")}<={g("Internal Medicine", "Upper")},{g("Internal Medicine", "Lower")}<={g("Surgery", "Upper")}),"Overlap","Separate")',
           ov("Surgery", "Internal Medicine"), "text")]
    for d in ("Obstetrics & Gynaecology", "Paediatrics", "Surgery"):
        it.append((f"the 95% margin of error for {d}", "=" + g(d, "MoE_95"), float(RE.moe[d]), "pct"))
    for d in ("Surgery", "Internal Medicine"):
        it.append((f"the upper bound for {d}", "=" + g(d, "Upper"), float(hi[d]), "pct"))
    it += [("whether Cardiology and Surgery overlap",
            f'=IF(AND({g("Cardiology", "Lower")}<={g("Surgery", "Upper")},{g("Surgery", "Lower")}<={g("Cardiology", "Upper")}),"Overlap","Separate")',
            ov("Cardiology", "Surgery"), "text"),
           ("the margin of error for the whole hospital's rate",
            '=1.96*SQRT(COUNTIF(tLOS[Readmitted_30d],"Yes")/ROWS(tLOS)*(1-COUNTIF(tLOS[Readmitted_30d],"Yes")/ROWS(tLOS))/ROWS(tLOS))',
            float(1.96 * math.sqrt(F14.RE_ALL * (1 - F14.RE_ALL) / len(LOS))), "pct"),
           ("the width of the Paediatrics interval (upper − lower)", f"={g('Paediatrics', 'Upper')}-{g('Paediatrics', 'Lower')}",
            float(2 * RE.moe["Paediatrics"]), "pct")]
    run(m, "Put an interval on every rate", [
        "A rate from a sample is uncertain. 95% margin of error = 1.96 × SQRT(rate × (1 − rate) ÷ n).",
        "Interval = rate ± margin (tCI above). Small departments get wider intervals.",
        "Two rates differ clearly only if their intervals do not overlap: compare lower and upper bounds with AND.",
        "If intervals overlap, do not rank them: say 'similar'."], it)
    m.tf("Surgery's rate is higher than Internal Medicine's, so Surgery is clearly worse.", False,
         "Their intervals overlap: the difference may be noise.")

    slide(m, "4.14.5")
    srt = spm.sort_values()
    it = [("the lowest sales per m²", "=MIN(tSPM[Sales_per_m2])", float(srt.iloc[0]), N),
          ("its gap to the median", "=MIN(tSPM[vs_Median])", float(srt.iloc[0] / med - 1), "pct"),
          ("the second-lowest sales per m²", "=SMALL(tSPM[Sales_per_m2],2)", float(srt.iloc[1]), N),
          ("the store with the second-lowest sales per m²", "=INDEX(tSPM[Store_Name],MATCH(SMALL(tSPM[Sales_per_m2],2),tSPM[Sales_per_m2],0))",
           srt.index[1], "text"),
          ("the third-lowest sales per m²", "=SMALL(tSPM[Sales_per_m2],3)", float(srt.iloc[2]), N),
          ("the store with the third-lowest sales per m²", "=INDEX(tSPM[Store_Name],MATCH(SMALL(tSPM[Sales_per_m2],3),tSPM[Sales_per_m2],0))",
           srt.index[2], "text"),
          ("the highest sales per m²", "=MAX(tSPM[Sales_per_m2])", float(srt.iloc[-1]), N),
          ("the store with the highest sales per m²", "=INDEX(tSPM[Store_Name],MATCH(MAX(tSPM[Sales_per_m2]),tSPM[Sales_per_m2],0))",
           srt.index[-1], "text"),
          ("the combined floor area of the bottom three stores (by sales per m²)",
           '=SUMIF(tSPM[Sales_per_m2],"<="&SMALL(tSPM[Sales_per_m2],3),tSPM[Floor_Area])',
           int(st.Floor_Area_sqm[list(srt.index[:3])].sum()), "int"),
          ("the combined FY2025 sales of the bottom three stores",
           '=SUMIF(tSPM[Sales_per_m2],"<="&SMALL(tSPM[Sales_per_m2],3),tSPM[Sales])', float(st.Sales_2025[list(srt.index[:3])].sum()), N)]
    run(m, "Build the numbers for the decision memo", [
        "Memo: the decision, the benchmark, the finding, its uncertainty, the recommendation, on one page.",
        "Finding: the lowest stores with SMALL(tSPM[Sales_per_m2],k) and their names with INDEX and MATCH.",
        "Size the recommendation: SUMIF on the bottom three gives their floor area and sales.",
        "Uncertainty: one year of data, store age not adjusted, figures unaudited."], it)
    m.open("Write the four-part memo (benchmark, finding, uncertainty, recommendation) in four sentences.",
           f"Benchmark: chain median sales per m², FY2025 ledger reconciled to the PDF within ±₦0.05m. Finding: {srt.index[0]} is lowest "
           f"at ₦{srt.iloc[0]:,.0f} per m², {1 - srt.iloc[0] / med:.0%} below the median. Uncertainty: one year of data, store age not "
           "adjusted, figures unaudited. Recommendation: a site review for the bottom three stores before allocating the refurbishment budget.")
