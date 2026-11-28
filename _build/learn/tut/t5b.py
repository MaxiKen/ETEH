"""Capstone tutor sections, modules P.4 - P.5 (edition 3.5): Capstone 2 (Kingsway progression) and Capstone 3 (Mercyland).

Live formulas on tStudents (5,840 students), tAtRiskTop20, tAdmissions (12,626 admissions in 2023) and tCensus (365 days, 200
beds). Figures match the Capstone deck: 72.8% progression, 1,591 at risk; occupancy 86.9% (bed-days), readmission 8.7%.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from tutor import module_sheet as ModuleSheet
from t5common import N, f, table, tp

SC = "tStudents[Final_Score]"
AT = "tStudents[Lecture_Attendance_Pct]"
OK = f'COUNTIFS({SC},">=62",{AT},">=65")'


def build(b, D):
    p4(b, D)
    p5(b, D)


# =====================================================================================================
def p4(b, D):
    cv = D.CV
    n = len(cv)
    ok = (cv.Final_Score >= 62) & (cv.Lecture_Attendance_Pct >= 65)
    nok, nr = int(ok.sum()), int((~ok).sum())
    m = ModuleSheet(b, "P.4 Capstone2 Kingsway")
    m.dataset([("tStudents", "Sheet Data_Students (A1)", "The 2024/25 cohort: one student per row, score, attendance, study habits."),
               ("tAtRiskTop20", "Sheet Data_AtRiskTop20 (A1)", "The 20 lowest-scoring at-risk students (restricted: advisers only)."),
               ("tFlag, tClean4, tAttBand, tFacRate, tCorr, tChecks4", "On this sheet", "The Capstone 2 analysis, step by step.")])
    T = {}

    tp(m, "P.4.1",
       [("Students in the cohort", "=ROWS(tStudents)", n, "int", ""),
        ("Progressed (score ≥ 62 AND attendance ≥ 65%)", f"={OK}", nok, "int", "Both conditions in one COUNTIFS."),
        ("Progression rate", f"={OK}/ROWS(tStudents)", nok / n, "pct", ""),
        ("Gap to the 90% target (points)", f"=({OK}/ROWS(tStudents)-0.9)*100", (nok / n - 0.9) * 100, "dec1", "")],
       [("n", "How many students are at risk (not progressed)?", f"=ROWS(tStudents)-{OK}", nr, "int", "At-risk students"),
        ("t", "Is the 90% target met? (Yes or No)", "No")])

    tp(m, "P.4.2",
       [("Raw rows received", "=5885", 5885, "int", "From the registry extract."),
        ("Duplicate registrations removed", "=45", 45, "int", ""),
        ("Students after cleaning = rows in tStudents", "=5885-45-ROWS(tStudents)", 0, "int", "0 = reconciled with the registry.")],
       [("n", "How many students are in the Engineering faculty?", '=COUNTIF(tStudents[Faculty],"Engineering")',
         int((cv.Faculty == "Engineering").sum()), "int", "Engineering students"),
        ("t", "What is the grain of tStudents: one student or one exam?", "one student", None, None, ("student", "a student"))])

    raw = [" KU/2021/0007 ", "85%", "mech. engineering", "104"]

    def clean(mm):
        df = pd.DataFrame({"Defect": ["Padded key", "Percent as text", "Department variant", "Out-of-range score"], "Before": raw})
        calc = {"After": ('=IF([@Defect]="Padded key",TRIM([@Before]),IF([@Defect]="Percent as text",VALUE(SUBSTITUTE([@Before],"%","")),'
                          'IF([@Defect]="Department variant",PROPER(SUBSTITUTE([@Before],"mech.","mechanical")),MIN(VALUE([@Before]),100))))',
                          "gen", ["KU/2021/0007", 85, "Mechanical Engineering", 100])}
        table(mm, df, "tClean4", "tClean4: one example of each registry defect and the Week 2 formula that fixes it", calc=calc,
              widths={"Defect": 18, "Before": 20, "After": 22})

    tp(m, "P.4.3",
       [("Padded key after TRIM", '=XLOOKUP("Padded key",tClean4[Defect],tClean4[After])', "KU/2021/0007", "gen", "TRIM before any lookup."),
        ("Percent text after VALUE(SUBSTITUTE)", '=XLOOKUP("Percent as text",tClean4[Defect],tClean4[After])', 85, "int", "Now a number.")],
       [("n", "Fix the text '72%' to the number 72 with a formula.", '=VALUE(SUBSTITUTE("72%","%",""))', 72, "int", "72% as a number"),
        ("t", "282 students have a missing category. Do you delete them? (Yes or No)", "No"),
        ("t", "Which label do you give a missing category?", "Not Recorded", None, None, ("not recorded",))],
       extra=clean)

    sample = [("KU/24/0101", 71, 80), ("KU/24/0102", 58, 92), ("KU/24/0103", 66, 61), ("KU/24/0104", 49, 55), ("KU/24/0105", 62, 65)]

    def flag(mm):
        df = pd.DataFrame(sample, columns=["Matric_No", "Final_Score", "Attendance"])
        res = ["No" if s >= 62 and a >= 65 else "Yes" for _, s, a in sample]
        calc = {"At_Risk": ('=IF(AND([@Final_Score]>=62,[@Attendance]>=65),"No","Yes")', "gen", res)}
        table(mm, df, "tFlag", "tFlag: the progression rule applied to five students (62 and 65 are the boundary: 'at least')",
              fmts={"Final_Score": "int", "Attendance": "int"}, calc=calc)

    tp(m, "P.4.4",
       [("At-risk students in tFlag", '=COUNTIF(tFlag[At_Risk],"Yes")', 3, "int", "Score 62 with attendance 65 progresses: ≥, not >."),
        ("Cohort at-risk flags (stored column)", '=COUNTIF(tStudents[At_Risk],"Yes")', nr, "int", "Matches ROWS - progressed.")],
       [("n", "How many students score at least 62 (ignore attendance)?", f'=COUNTIF({SC},">=62")', int((cv.Final_Score >= 62).sum()), "int",
         "Score ≥ 62"),
        ("t", "A student scores 62 with 64% attendance. At risk? (Yes or No)", "Yes")],
       extra=flag)

    bands = ["<70%", "70-79%", "80-89%", "90-100%"]
    br = cv.assign(r=~ok).groupby("Attendance_Band").r.agg(["size", "sum"])

    def attband(mm):
        df = pd.DataFrame({"Attendance_Band": bands})
        calc = {"Students": ('=COUNTIF(tStudents[Attendance_Band],"="&[@Attendance_Band])', "int", [int(br["size"][k]) for k in bands]),
                "At_Risk": ('=COUNTIFS(tStudents[Attendance_Band],"="&[@Attendance_Band],tStudents[At_Risk],"Yes")', "int",
                            [int(br["sum"][k]) for k in bands]),
                "Rate": ("=[@At_Risk]/[@Students]", "pct", [f(br["sum"][k] / br["size"][k]) for k in bands])}
        T["a"] = table(mm, df, "tAttBand", "tAttBand: at-risk rate by attendance band (\"=\"& makes '<70%' a label, not 'less than 70%')", calc=calc)
        mm.s.chart("column", [{"name": "At-risk rate", "categories": T["a"].ref("Attendance_Band"), "values": T["a"].ref("Rate"), "labels": True,
                               "label_fmt": "0.0%"}],
                   "At-risk rate falls as attendance rises", "Attendance band", "At-risk rate", legend=False, y_fmt="0%", rows=14,
                   size=(500, 250))

    fac = cv.assign(r=~ok).groupby("Faculty").r.mean()

    def facrate(mm):
        df = pd.DataFrame({"Faculty": list(fac.index)})
        calc = {"Rate": ('=COUNTIFS(tStudents[Faculty],[@Faculty],tStudents[At_Risk],"Yes")/COUNTIF(tStudents[Faculty],[@Faculty])', "pct",
                         [f(v) for v in fac.values])}
        T["f"] = table(mm, df, "tFacRate", "tFacRate: at-risk rate by faculty", calc=calc, widths={"Faculty": 18})

    tp(m, "P.4.5",
       [("Rate below 70% attendance", '=XLOOKUP("<70%",tAttBand[Attendance_Band],tAttBand[Rate])', f(br["sum"]["<70%"] / br["size"]["<70%"]),
         "pct", ""),
        ("Rate at 90-100%", '=XLOOKUP("90-100%",tAttBand[Attendance_Band],tAttBand[Rate])', f(br["sum"]["90-100%"] / br["size"]["90-100%"]),
         "pct", "Attendance moves the rate far more than faculty.")],
       [("n", "What is the at-risk rate in Engineering?", '=XLOOKUP("Engineering",tFacRate[Faculty],tFacRate[Rate])', f(fac["Engineering"]),
         "pct", "Engineering rate"),
        ("t", "Which faculty has the lowest at-risk rate?", fac.idxmin(), None, None, ("arts", "arts and education"))],
       extra=lambda mm: (attband(mm), facrate(mm)))

    tr = {"Low score only": int(((cv.Final_Score < 62) & (cv.Lecture_Attendance_Pct >= 65)).sum()),
          "Low attendance only": int(((cv.Final_Score >= 62) & (cv.Lecture_Attendance_Pct < 65)).sum()),
          "Score and attendance": int(((cv.Final_Score < 62) & (cv.Lecture_Attendance_Pct < 65)).sum())}
    tp(m, "P.4.6",
       [("Low score only", f'=COUNTIFS({SC},"<62",{AT},">=65")', tr["Low score only"], "int", "Tutorial programme."),
        ("Low attendance only", f'=COUNTIFS({SC},">=62",{AT},"<65")', tr["Low attendance only"], "int", "Pastoral call."),
        ("Both triggers", f'=COUNTIFS({SC},"<62",{AT},"<65")', tr["Score and attendance"], "int", "Adviser meeting first."),
        ("Total = at-risk students", f'=COUNTIFS({SC},"<62",{AT},">=65")+COUNTIFS({SC},">=62",{AT},"<65")+COUNTIFS({SC},"<62",{AT},"<65")',
         nr, "int", "The three triggers add up.")],
       [("n", "How many of the 20 students in tAtRiskTop20 have both triggers?", '=COUNTIF(tAtRiskTop20[Trigger],"Score and attendance")',
         int((D.TOP.Trigger == "Score and attendance").sum()), "int", "Both triggers in the top 20"),
        ("t", "Can the named at-risk list go on the public dashboard? (Yes or No)", "No")])

    lift = 10
    mech = int((~ok & (cv.Lecture_Attendance_Pct < 65) & (cv.Lecture_Attendance_Pct + lift >= 65) & (cv.Final_Score >= 62)).sum())

    def assume(mm):
        mm.h("The assumption sits in a yellow cell")
        mm._A = mm.s.inputs([("Attendance lift (points)", lift, "int", "From the programme design"),
                             ("Students rescued (capstone estimate)", 462, "int", "Includes the predicted exam gain")])

    tp(m, "P.4.7",
       lambda mm: [("Students below 65% attendance", f'=COUNTIF({AT},"<65")', int((cv.Lecture_Attendance_Pct < 65).sum()), "int", ""),
                   ("…who already pass the exam bar and reach 65% with the lift",
                    f'=COUNTIFS({SC},">=62",{AT},"<65",{AT},">="&65-{mm._A["Attendance lift (points)"]})', mech, "int",
                    "Mechanical: attendance is part of the rule."),
                   ("Progression after the lift", f'=({OK}+{mm._A["Students rescued (capstone estimate)"]})/ROWS(tStudents)', (nok + 462) / n,
                    "pct", "Still short of 90%.")],
       [("n", "Progression if only the mechanical students are rescued?", f'=({OK}+COUNTIFS({SC},">=62",{AT},"<65",{AT},">=55"))/ROWS(tStudents)',
         (nok + mech) / n, "pct", "Mechanical only"),
        ("t", "Is the attendance-score link proven cause or association?", "association", None, None, ("an association",))],
       extra=assume)

    xs = ["Lecture_Attendance_Pct", "Study_Hours_Wk", "Last_Sem_Score", "Tutorials_Attended", "Exercise_Hrs_Wk", "Sleep_Hrs_Night"]

    def corr(mm):
        df = pd.DataFrame({"Variable": xs})
        calc = {"r": ([f"=CORREL(tStudents[{x}],tStudents[Final_Score])" for x in xs], "dec2",
                      [float(np.corrcoef(cv[c], cv.Final_Score)[0, 1]) for c in xs])}
        T["c"] = table(mm, df, "tCorr", "tCorr: correlation of each variable with Final_Score (the dashboard's driver chart)", calc=calc,
                       widths={"Variable": 22})
        mm.s.chart("bar", [{"name": "r", "categories": T["c"].ref("Variable"), "values": T["c"].ref("r"), "labels": True, "label_fmt": "0.00"}],
                   "Attendance has the strongest link with the score", "", "r", legend=False, rows=14, size=(520, 250))

    tp(m, "P.4.8",
       [("r: attendance vs score", f"=CORREL({AT},{SC})", float(np.corrcoef(cv.Lecture_Attendance_Pct, cv.Final_Score)[0, 1]), "dec2", ""),
        ("Slope: score points per attendance point", f"=SLOPE({SC},{AT})", float(np.polyfit(cv.Lecture_Attendance_Pct, cv.Final_Score, 1)[0]),
         "dec3", "Week 4 regression.")],
       [("n", "What is r between study hours and the final score?", "=CORREL(tStudents[Study_Hours_Wk],tStudents[Final_Score])",
         float(np.corrcoef(cv.Study_Hours_Wk, cv.Final_Score)[0, 1]), "dec2", "r study hours", 0.006),
        ("t", "Sleep has r close to 0. Strong, weak or no linear link?", "no linear link", None, None, ("none", "no link", "no", "weak"))],
       extra=corr)

    tp(m, "P.4.9",
       [("Faculty with the highest at-risk rate", "=INDEX(tFacRate[Faculty],MATCH(MAX(tFacRate[Rate]),tFacRate[Rate],0))", fac.idxmax(), "gen", ""),
        ("Its rate", "=MAX(tFacRate[Rate])", f(fac.max()), "pct", "")],
       [("o", "Write the 'Finding' line of the Senate paper.",
         f"{nok / n:.1%} progressed; {nr:,} at risk; highest rate in Engineering ({fac['Engineering']:.1%}).")])

    chk = [("Cohort = registry", n, "=ROWS(tStudents)"), ("Progressed = exams office", nok, f"={OK}")]

    def checks(mm):
        df = pd.DataFrame({"Check": [x[0] for x in chk] + ["Triggers add up"], "Control": [n, nok, nr]})
        calc = {"Workbook": (["=ROWS(tStudents)", f"={OK}", f'=COUNTIFS({SC},"<62")+COUNTIFS({SC},">=62",{AT},"<65")'], "int", [n, nok, nr]),
                "Status": ('=IF([@Workbook]=[@Control],"Pass","Fail")', "gen", ["Pass"] * 3)}
        table(mm, df, "tChecks4", "tChecks4: the Capstone 2 verification table", fmts={"Control": "int"}, calc=calc, widths={"Check": 24})

    tp(m, "P.4.10",
       [("Checks passed", '=COUNTIF(tChecks4[Status],"Pass")', 3, "int", "")],
       [("n", "What is the cohort's mean final score (one more control)?", f"=AVERAGE({SC})", float(cv.Final_Score.mean()), "dec2",
         "Mean final score", 0.006)],
       extra=checks)
    m.finish()


# =====================================================================================================
def p5(b, D):
    A, c = D.ADM, D.CEN
    n = len(A)
    occ = float(c.inpatients.sum() / c.open_beds.sum())
    rr = float((A.readmitted_30d == "Yes").mean())
    m = ModuleSheet(b, "P.5 Capstone3 Mercyland")
    m.dataset([("tAdmissions", "Sheet Data_Admissions (A1)", "Every 2023 admission: ward, department, route, stay, age, HMO, bill, readmission."),
               ("tCensus", "Sheet Data_Census (A1)", "One row per day of 2023: inpatients at midnight and 200 open beds."),
               ("tWards, tRecon5, tMonthOcc, tLOSBand, tDeptRR, tEsc, tHMO, tChecks5", "On this sheet",
                "The Capstone 3 analysis, every number a formula.")])
    T = {}
    OCC = "SUM(tCensus[inpatients])/SUM(tCensus[open_beds])"

    tp(m, "P.5.1",
       [("Occupancy 2023 (bed-days)", f"={OCC}", occ, "pct", "Σ inpatients ÷ Σ open beds."),
        ("Gap to the 85% target (points)", f"=({OCC}-0.85)*100", (occ - 0.85) * 100, "dec1", "")],
       [("t", "Should patient names leave the database for the analysis? (Yes or No)", "No"),
        ("t", "Who must validate readmission findings before the board sees them?", "the clinical lead", None, None, ("clinical lead",))])

    wd = pd.DataFrame({"Ward": ["Iroko Ward", "Mahogany Ward", "Obeche Ward", "Baobab Ward"], "First_Bed": [101, 201, 301, 401],
                       "Last_Bed": [160, 250, 350, 440]})

    def wards(mm):
        T["w"] = table(mm, wd, "tWards", "tWards: the ward register (beds = Last_Bed - First_Bed + 1)", fmts={"First_Bed": "int", "Last_Bed": "int"},
                       calc={"Beds": ("=[@Last_Bed]-[@First_Bed]+1", "int", [60, 50, 50, 40])}, widths={"Ward": 16})

    tp(m, "P.5.2",
       [("Total beds", "=SUM(tWards[Beds])", 200, "int", "Matches open_beds in tCensus."),
        ("Admissions in 2023", "=ROWS(tAdmissions)", n, "int", ""), ("Census days in 2023", "=ROWS(tCensus)", len(c), "int", "")],
       [("n", "How many beds has Mahogany Ward?", '=XLOOKUP("Mahogany Ward",tWards[Ward],tWards[Beds])', 50, "int", "Mahogany beds"),
        ("n", "How many 2023 admissions were in Iroko Ward?", '=COUNTIF(tAdmissions[Ward],"Iroko Ward")', int((A.ward == "Iroko Ward").sum()),
         "int", "Iroko admissions")],
       extra=wards)

    bill = float(A.bill_amount_ngn.sum())
    nre = int((A.readmitted_30d == "Yes").sum())
    rc = [("Admissions", n, "=ROWS(tAdmissions)"), ("Billing (₦)", bill, "=SUM(tAdmissions[Bill_Amount_NGN])"),
          ("Readmissions", nre, '=COUNTIF(tAdmissions[Readmitted_30d],"Yes")'), ("Census days", 365, "=ROWS(tCensus)")]

    def recon(mm):
        df = pd.DataFrame({"Control": [x[0] for x in rc], "Database": [x[1] for x in rc]})
        calc = {"Excel": ([x[2] for x in rc], "gen", [x[1] for x in rc]),
                "Result": ('=IF(ABS([@Excel]-[@Database])<0.5,"PASS","FAIL")', "gen", ["PASS"] * 4)}
        table(mm, df, "tRecon5", "tRecon5: database control totals (typed from the SQL output) against Excel (live)", fmts={"Database": "gen"},
              calc=calc, widths={"Control": 14, "Database": 18, "Excel": 18})

    tp(m, "P.5.3",
       [("Controls passed", '=COUNTIF(tRecon5[Result],"PASS")', 4, "int", "Reconcile before any analysis.")],
       [("n", "What is the total 2023 billing in ₦ billions? (2 decimals)", "=SUM(tAdmissions[Bill_Amount_NGN])/10^9", bill / 1e9, "dec2",
         "Billing ₦bn", 0.006)],
       extra=recon)

    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    mo = c.groupby("month").agg(i=("inpatients", "sum"), b=("open_beds", "sum"))

    def monthocc(mm):
        df = pd.DataFrame({"Month": months})
        calc = {"Occupancy": ("=SUMIF(tCensus[month],[@Month],tCensus[inpatients])/SUMIF(tCensus[month],[@Month],tCensus[open_beds])", "pct",
                              [f(mo.i[k] / mo.b[k]) for k in months])}
        T["mo"] = table(mm, df, "tMonthOcc", "tMonthOcc: occupancy by month (bed-days)", calc=calc, widths={"Month": 12})
        mm.s.chart("line", [{"name": "Occupancy", "categories": T["mo"].ref("Month"), "values": T["mo"].ref("Occupancy")}],
                   "Occupancy by month, 2023 (target 85%)", "", "Occupancy", legend=False, y_fmt="0%", rows=14, size=(560, 250))

    need = c.inpatients.sum() / 365 / 0.85 - 200
    tp(m, "P.5.4",
       [("Occupancy (bed-days)", f"={OCC}", occ, "pct", "The right method."),
        ("Days above 95%", '=COUNTIF(tCensus[occupancy_pct],">0.95")', int((c.occupancy_pct > 0.95).sum()), "int", ""),
        ("Extra beds needed for 85%", "=ROUNDUP(SUM(tCensus[inpatients])/ROWS(tCensus)/0.85-200,0)", int(np.ceil(need)), "int",
         "Average inpatients ÷ 0.85, minus the 200 beds.")],
       [("n", "How many days were above 100% (patients on trolleys)?", '=COUNTIF(tCensus[occupancy_pct],">1")', int((c.occupancy_pct > 1).sum()),
         "int", "Days above 100%"),
        ("n", "What was occupancy in December?", '=XLOOKUP("December",tMonthOcc[Month],tMonthOcc[Occupancy])', f(mo.i["December"] / mo.b["December"]),
         "pct", "December occupancy")],
       extra=monthocc)

    LB = [("1-3 days", 1, 3), ("4-7 days", 4, 7), ("8-14 days", 8, 14), ("15-21 days", 15, 21), ("22+ days", 22, 999)]
    cnt = [int(A.los_days.between(a, z).sum()) for _, a, z in LB]

    def losband(mm):
        df = pd.DataFrame({"Band": [x[0] for x in LB], "From": [x[1] for x in LB], "To": [x[2] for x in LB]})
        calc = {"Admissions": ('=COUNTIFS(tAdmissions[LOS_Days],">="&[@From],tAdmissions[LOS_Days],"<="&[@To])', "int", cnt)}
        T["lb"] = table(mm, df, "tLOSBand", "tLOSBand: admissions by length of stay", fmts={"From": "int", "To": "int"}, calc=calc)
        mm.s.chart("column", [{"name": "Admissions", "categories": T["lb"].ref("Band"), "values": T["lb"].ref("Admissions"), "labels": True}],
                   "Most stays are short; a long tail uses the beds", "Length of stay", "Admissions", legend=False, rows=14, size=(520, 250))

    tp(m, "P.5.5",
       [("Mean stay (ALOS)", "=AVERAGE(tAdmissions[LOS_Days])", float(A.los_days.mean()), "dec2", ""),
        ("Median stay", "=MEDIAN(tAdmissions[LOS_Days])", float(A.los_days.median()), "dec1", "Mean > median: right-skewed."),
        ("P90 stay", "=PERCENTILE.INC(tAdmissions[LOS_Days],0.9)", float(A.los_days.quantile(0.9)), "dec1", ""),
        ("Share of bed-days used by 8+ day stays", '=SUMIF(tAdmissions[LOS_Days],">=8")/SUM(tAdmissions[LOS_Days])',
         float(A.los_days[A.los_days >= 8].sum() / A.los_days.sum()), "pct", "")],
       [("n", "What is the mean stay in Mahogany Ward?", '=AVERAGEIF(tAdmissions[Ward],"Mahogany Ward",tAdmissions[LOS_Days])',
         float(A[A.ward == "Mahogany Ward"].los_days.mean()), "dec1", "Mahogany ALOS", 0.06),
        ("n", "How many admissions stayed 22 days or more?", '=XLOOKUP("22+ days",tLOSBand[Band],tLOSBand[Admissions])', cnt[-1], "int", "22+ days")],
       extra=losband)

    r = A.assign(y=A.readmitted_30d == "Yes").groupby("department").y.agg(["size", "mean"])
    r["moe"] = 1.96 * np.sqrt(r["mean"] * (1 - r["mean"]) / r["size"])
    r = r.sort_values("mean", ascending=False)

    def dept(mm):
        df = pd.DataFrame({"Department": list(r.index)})
        calc = {"Admissions": ("=COUNTIF(tAdmissions[Department],[@Department])", "int", [int(v) for v in r["size"]]),
                "Rate": ('=COUNTIFS(tAdmissions[Department],[@Department],tAdmissions[Readmitted_30d],"Yes")/[@Admissions]', "pct",
                         [f(v) for v in r["mean"]]),
                "MoE_95": ("=1.96*SQRT([@Rate]*(1-[@Rate])/[@Admissions])", "pct", [f(v) for v in r.moe]),
                "Low": ("=[@Rate]-[@MoE_95]", "pct", [f(v) for v in r["mean"] - r.moe]),
                "High": ("=[@Rate]+[@MoE_95]", "pct", [f(v) for v in r["mean"] + r.moe]),
                "Flag": (f'=IF([@Low]>{rr},"Above",IF([@High]<{rr},"Below","Within"))', "gen",
                         ["Above" if lo > rr else "Below" if hi < rr else "Within" for lo, hi in zip(r["mean"] - r.moe, r["mean"] + r.moe)])}
        T["d"] = table(mm, df, "tDeptRR", f"tDeptRR: readmission rate with a 95% interval; flag against the hospital rate ({rr:.1%})", calc=calc,
                       widths={"Department": 22})
        mm.s.chart("bar", [{"name": "Rate", "categories": T["d"].ref("Department"), "values": T["d"].ref("Rate"), "labels": True,
                            "label_fmt": "0.0%"}],
                   "Cardiology has the highest readmission rate", "", "Rate", legend=False, y_fmt="0%", rows=14, size=(520, 250))

    tp(m, "P.5.6",
       [("Hospital readmission rate", '=COUNTIF(tAdmissions[Readmitted_30d],"Yes")/ROWS(tAdmissions)', rr, "pct", ""),
        ("Departments flagged Above", '=COUNTIF(tDeptRR[Flag],"Above")', int((r["mean"] - r.moe > rr).sum()), "int",
         "Flag only when the whole interval is above.")],
       [("n", "What is the upper end of the Cardiology interval?", '=XLOOKUP("Cardiology",tDeptRR[Department],tDeptRR[High])',
         f(r["mean"]["Cardiology"] + r.moe["Cardiology"]), "pct", "Cardiology high"),
        ("n", "How many departments are flagged Below (whole interval under the hospital rate)?", '=COUNTIF(tDeptRR[Flag],"Below")',
         int((r["mean"] + r.moe < rr).sum()), "int", "Departments below")],
       extra=dept)

    eps = [("E1", "Yes", 3, 40), ("E2", "No", 16, 52), ("E3", "No", 5, 81), ("E4", "Yes", 20, 78), ("E5", "No", 4, 33)]
    rs = ["Readmitted within 30 days" if y == "Yes" else "Stay of 14+ days" if s >= 14 else "Age 75+" if a >= 75 else "" for _, y, s, a in eps]

    def esc(mm):
        df = pd.DataFrame(eps, columns=["Episode", "Readmitted", "LOS", "Age"])
        calc = {"Reason": ('=IF([@Readmitted]="Yes","Readmitted within 30 days",IF([@LOS]>=14,"Stay of 14+ days",IF([@Age]>=75,"Age 75+","")))',
                           "gen", rs)}
        table(mm, df, "tEsc", "tEsc: the escalation rule (first match wins) on five example episodes", fmts={"LOS": "int", "Age": "int"},
              calc=calc, widths={"Reason": 26})

    Q4 = 'tAdmissions[Admit_Date],">="&DATE(2023,10,1)'
    q = A[A.admit_date >= "2023-10-01"]
    e1 = int((q.readmitted_30d == "Yes").sum())
    e2 = int(((q.readmitted_30d != "Yes") & (q.los_days >= 14)).sum())
    e3 = int(((q.readmitted_30d != "Yes") & (q.los_days < 14) & (q.age >= 75)).sum())
    tp(m, "P.5.7",
       [("Q4: readmitted within 30 days", f'=COUNTIFS({Q4},tAdmissions[Readmitted_30d],"Yes")', e1, "int", "Reason 1."),
        ("Q4: not readmitted, stay 14+ days", f'=COUNTIFS({Q4},tAdmissions[Readmitted_30d],"No",tAdmissions[LOS_Days],">=14")', e2, "int", "Reason 2."),
        ("Q4: total escalations", f'=COUNTIFS({Q4},tAdmissions[Readmitted_30d],"Yes")+COUNTIFS({Q4},tAdmissions[Readmitted_30d],"No",'
                                  f'tAdmissions[LOS_Days],">=14")+COUNTIFS({Q4},tAdmissions[Readmitted_30d],"No",tAdmissions[LOS_Days],"<14",'
                                  'tAdmissions[Age],">=75")', e1 + e2 + e3, "int", "Each case counted once.")],
       [("n", "How many Q4 escalations are for Age 75+ only?",
         f'=COUNTIFS({Q4},tAdmissions[Readmitted_30d],"No",tAdmissions[LOS_Days],"<14",tAdmissions[Age],">=75")', e3, "int", "Age 75+ cases"),
        ("t", "Episode E4 is readmitted AND stayed 20 days. Which reason does it get?", "Readmitted within 30 days", None, None,
         ("readmitted", "readmission"))],
       extra=esc)

    h = (A.groupby("hmo").bill_amount_ngn.sum() / bill).sort_values(ascending=False)

    def hmo(mm):
        df = pd.DataFrame({"HMO": list(h.index)})
        calc = {"Share": ("=SUMIF(tAdmissions[HMO],[@HMO],tAdmissions[Bill_Amount_NGN])/SUM(tAdmissions[Bill_Amount_NGN])", "pct",
                          [f(v) for v in h.values])}
        T["h"] = table(mm, df, "tHMO", "tHMO: share of 2023 billing by payer", calc=calc, widths={"HMO": 30})
        mm.s.chart("bar", [{"name": "Share", "categories": T["h"].ref("HMO"), "values": T["h"].ref("Share"), "labels": True, "label_fmt": "0.0%"}],
                   "NHIA pays about a third of the bills", "", "Share", legend=False, y_fmt="0%", rows=13, size=(520, 240))

    tp(m, "P.5.8",
       [("Largest payer", "=INDEX(tHMO[HMO],MATCH(MAX(tHMO[Share]),tHMO[Share],0))", h.index[0], "gen", ""),
        ("Its share", "=MAX(tHMO[Share])", f(h.iloc[0]), "pct", "")],
       [("n", "What share of billing came from Avon HMO?", '=XLOOKUP("Avon HMO",tHMO[HMO],tHMO[Share])', f(h["Avon HMO"]), "pct", "Avon share")],
       do=[("Build a PivotTable of tAdmissions: Ward in Rows, Average of LOS_Days and Count of Episode_ID in Values; add a slicer on Department.",
            "The dashboard's flow panel; the slicer filters it.")], extra=hmo)

    tp(m, "P.5.9",
       [("Occupancy", f"={OCC}", occ, "pct", "Capacity line."), ("Mean stay (days)", "=AVERAGE(tAdmissions[LOS_Days])", float(A.los_days.mean()), "dec1",
                                                                  "Flow line."),
        ("Readmission rate", '=COUNTIF(tAdmissions[Readmitted_30d],"Yes")/ROWS(tAdmissions)', rr, "pct", "Safety line.")],
       [("o", "Write the board pack 'Action' line.", "Fund 5 staffed beds or a discharge team for 8+ day stays (COO); readmission review in "
                                                      "Cardiology (Medical Director).")])

    def checks(mm):
        df = pd.DataFrame({"Check": ["Admissions = database", "Billing = database", "LOS bands add up"], "Control": [n, bill, n]})
        calc = {"Workbook": (["=ROWS(tAdmissions)", "=SUM(tAdmissions[Bill_Amount_NGN])", "=SUM(tLOSBand[Admissions])"], "gen", [n, bill, n]),
                "Status": ('=IF(ABS([@Workbook]-[@Control])<0.5,"Pass","Fail")', "gen", ["Pass"] * 3)}
        table(mm, df, "tChecks5", "tChecks5: the Capstone 3 verification table", fmts={"Control": "gen"}, calc=calc, widths={"Check": 22})

    tp(m, "P.5.10",
       [("Checks passed", '=COUNTIF(tChecks5[Status],"Pass")', 3, "int", "")],
       [("t", "The escalation list shows patient names. Pass or Fail?", "Fail"),
        ("n", "How many 2023 admissions came through the Emergency route (one more control)?", '=COUNTIF(tAdmissions[Admission_Route],"Emergency")',
         int((A.admission_route == "Emergency").sum()), "int", "Emergency admissions")],
       extra=checks)
    m.finish()
