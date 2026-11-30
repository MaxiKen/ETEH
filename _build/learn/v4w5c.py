"""Edition 4 · Week 5 · P.4 Capstone 2: Kingsway University Progression (tutor practical + YOUR TURN per slide)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from v4w5k import AT, CV, E, FACS, RG, ST, TOP, I, cnt, cnts, fn, rows, run, slide, av

LEVELS = [100, 200, 300, 400]
RK = CV.At_Risk == "Yes"


def rate(*c):
    """At-risk rate for a group: COUNTIFS(group, At_Risk Yes) / COUNTIF(group)."""
    return cnt("tStudents", *c, ("At_Risk", "Yes")) / cnt("tStudents", *c)


def r2(e):
    return e.rnd(2)


def m54(m, k):
    # ------------------------------------------------------------ P.4.1
    slide(m, "P.4.1")
    no = cnt("tStudents", ("At_Risk", "No"))
    it = [I("students in good standing, At_Risk = No", no),
          I("the progression rate, good standing ÷ cohort", no / rows("tStudents"), "pct"),
          I("at-risk students", cnt("tStudents", ("At_Risk", "Yes"))),
          I("the gap to the 90% target in points, to 1 decimal", ((no / rows("tStudents") - 0.9) * 100).rnd(1), "dec2"),
          I("extra students who must progress to reach 90%",
            E(f"ROUNDUP(0.9*ROWS(tStudents),0)-{no.f}", int(np.ceil(0.9 * len(CV))) - int((CV.At_Risk == 'No').sum()), False))]
    for lv in LEVELS:
        e = cnt("tStudents", ("Level", lv), ("At_Risk", "No")) / cnt("tStudents", ("Level", lv))
        it.append(I(f"the progression rate at level {lv}", e, "pct"))
    run(m, "Compute the headline the Senate asked for", [
        "The Senate target: 90% of students in good standing. Good standing is At_Risk = No in tStudents.",
        "Progressed: =COUNTIF(tStudents[At_Risk],\"No\"). Cohort: =ROWS(tStudents).",
        "Rate = progressed ÷ cohort; the gap = rate − 90%, in points.",
        "Break it down by level to see whether the gap is everywhere or in one year group."], it)
    m.mc("The progression rate is 72.8% against a 90% target. The gap is ...", ["−17.2 points", "−17.2%", "+17.2 points",
                                                                                 "72.8 points"], "A",
         "A difference between two percentages is measured in percentage points.")

    # ------------------------------------------------------------ P.4.2
    slide(m, "P.4.2")
    it = [I("filled Matric_No cells in the raw registry export", E("COUNTA(tRegistry[Matric_No])", len(RG))),
          I("duplicate registrations: raw rows minus clean students", rows("tRegistry") - rows("tStudents"))]
    it += [I(f"clean students in {f}", cnt("tStudents", ("Faculty", f))) for f in FACS]
    it += [I(f"clean students at level {lv}", cnt("tStudents", ("Level", lv))) for lv in LEVELS]
    it.append(I("the share of raw rows that are duplicates", (rows("tRegistry") - rows("tStudents")) / rows("tRegistry"), "pct"))
    run(m, "Reconcile the raw export to the registry's cohort", [
        "The registry's published cohort, 5,840, is the control total.",
        "Raw rows: =COUNTA(tRegistry[Matric_No]) on the raw export (5,885).",
        "Raw minus clean = duplicate registrations removed (45). It must match the cleaning log.",
        "Then describe the grain: one student per row, semester 1 2024/25, with faculty and level counts."], it)
    m.tf("If the clean table has 5,841 students, it is close enough to the control total of 5,840.", False,
         "The clean table must match the control total exactly.")

    # ------------------------------------------------------------ P.4.3
    slide(m, "P.4.3")
    rc = lambda col, v: cnt("tRegistry", (col, v))  # noqa: E731
    it = [I("Matric_No cells with a leading space", rc("Matric_No", " *")),
          I("attendance cells typed as text with %", rc("Lecture_Attendance_Pct", "*%")),
          I("Gender cells coded M", rc("Gender", "M")),
          I("Gender cells coded F", rc("Gender", "F")),
          I("scores above 100, out of range", cnt("tRegistry", ("Final_Score", ">", 100))),
          I("Home_Internet cells coded Y", rc("Home_Internet", "Y")),
          I("Home_Internet cells that COUNTIF treats as Yes, any case", rc("Home_Internet", "Yes")),
          I("Department cells spelled Acct", rc("Department", "Acct")),
          I("Department cells spelled Econs", rc("Department", "Econs")),
          I("Department cells spelled Civil Engr", rc("Department", "Civil Engr")),
          I("missing Guardian_Education cells", E("COUNTBLANK(tRegistry[Guardian_Education])", int(RG.Guardian_Education.isna().sum()))),
          I("missing Commute_Band cells", E("COUNTBLANK(tRegistry[Commute_Band])", int(RG.Commute_Band.isna().sum())))]
    run(m, "Log every registry defect with a count", [
        "Order matters: TRIM the IDs first, then remove duplicates, then fix codes and text.",
        "Padded IDs: =COUNTIF(tRegistry[Matric_No],\" *\") counts IDs that start with a space.",
        "Percent as text: \"*%\". Coded gender: \"M\" and \"F\". Out of range: \">100\".",
        "COUNTIF ignores case: 'YES', 'yes' and 'Yes' are counted together, so count variants like 'Y' separately."], it, n=10)
    m.mc("Why TRIM the Matric_No before removing duplicates?", ["' KU/…' and 'KU/…' would look like two students",
                                                                 "TRIM sorts the IDs", "Duplicates have no spaces",
                                                                 "Power Query requires it"], "A",
         "De-duplicate before trimming and padded copies survive as 'different' students.")

    # ------------------------------------------------------------ P.4.4
    slide(m, "P.4.4")
    rule = E('COUNTIFS(tStudents[Final_Score],">="&62,tStudents[Lecture_Attendance_Pct],">="&65)',
             int(((CV.Final_Score >= ST) & (CV.Lecture_Attendance_Pct >= AT)).sum()))
    it = [I("students meeting the progression rule", rule),
          I("the progression % from the rule", rule / rows("tStudents"), "pct")]
    for f in FACS:
        it.append(I(f"students in {f} meeting the rule",
                    cnt("tStudents", ("Faculty", f), ("Final_Score", ">=", ST), ("Lecture_Attendance_Pct", ">=", AT))))
    it += [I("students who would meet a moved rule: score 60+ and attendance 65+",
             cnt("tStudents", ("Final_Score", ">=", 60), ("Lecture_Attendance_Pct", ">=", AT))),
           I("students who would meet a stricter rule: score 62+ and attendance 70+",
             cnt("tStudents", ("Final_Score", ">=", ST), ("Lecture_Attendance_Pct", ">=", 70))),
           I("students meeting the score bar only, ignoring attendance", cnt("tStudents", ("Final_Score", ">=", ST))),
           I("students meeting the attendance bar only, ignoring score", cnt("tStudents", ("Lecture_Attendance_Pct", ">=", AT)))]
    run(m, "Write the rule once, then calculate", [
        "Fix the definition first: progressed = Final_Score ≥ 62 AND Lecture_Attendance_Pct ≥ 65.",
        "AND in COUNTIFS = two conditions in the same formula: =COUNTIFS(tStudents[Final_Score],\">=\"&62,tStudents[Lecture_Attendance_Pct],\">=\"&65).",
        "Progression % = that count ÷ =ROWS(tStudents).",
        "Compute the moved-goalpost versions only to show how much the rule matters, never to pick a nicer number."], it)
    m.yn("After seeing 72.8%, a dean asks you to lower the bar to 60 'to be fair'. Should the Senate paper use the new rule?", "No",
         "Changing the rule after seeing the result is moving the goalposts.")

    # ------------------------------------------------------------ P.4.5
    slide(m, "P.4.5")
    bands = [("below 70%", [("Lecture_Attendance_Pct", "<", 70)]),
             ("70-79%", [("Lecture_Attendance_Pct", ">=", 70), ("Lecture_Attendance_Pct", "<=", 79)]),
             ("80-89%", [("Lecture_Attendance_Pct", ">=", 80), ("Lecture_Attendance_Pct", "<=", 89)]),
             ("90-100%", [("Lecture_Attendance_Pct", ">=", 90)])]
    it = [I(f"the at-risk rate for attendance {lab}", rate(*c), "pct") for lab, c in bands]
    it += [I(f"{f}'s share of all at-risk students", cnt("tStudents", ("Faculty", f), ("At_Risk", "Yes")) / cnts("tStudents", ("At_Risk", "Yes")), "pct")
           for f in FACS]
    it += [I(f"students with attendance {lab}", cnts("tStudents", *c)) for lab, c in bands[:2]]
    run(m, "Find where at-risk students concentrate", [
        "Rate for a group = at-risk students in the group ÷ students in the group.",
        "Attendance below 70%: =COUNTIFS(tStudents[Lecture_Attendance_Pct],\"<70\",tStudents[At_Risk],\"Yes\") ÷ the COUNTIF of the same band.",
        "Share of all at-risk = the group's at-risk count ÷ all at-risk students (it tells you where the volume is).",
        "Rate tells you where risk is sharpest; share tells you where most at-risk students are."], it)
    m.warn("Do not use the Attendance_Band text '<70%' as a COUNTIFS criterion: Excel reads it as 'less than 70%'. Use the "
           "numeric Lecture_Attendance_Pct column instead.")
    ab = pd.DataFrame({"Band": ["Below 70%", "70-79%", "80-89%", "90-100%"], "From": [0, 70, 80, 90], "To": [69, 79, 89, 100]})
    RF = ('=COUNTIFS(tStudents[Lecture_Attendance_Pct],">="&[@From],tStudents[Lecture_Attendance_Pct],"<="&[@To],tStudents[At_Risk],"Yes")'
          '/COUNTIFS(tStudents[Lecture_Attendance_Pct],">="&[@From],tStudents[Lecture_Attendance_Pct],"<="&[@To])')
    rv = [float(((CV.Lecture_Attendance_Pct >= a) & (CV.Lecture_Attendance_Pct <= b) & RK).sum() /
                ((CV.Lecture_Attendance_Pct >= a) & (CV.Lecture_Attendance_Pct <= b)).sum()) for a, b in zip(ab.From, ab.To)]
    t = m.table(ab, "tAttBand", "Kingsway at-risk rate by attendance band", calc={"At_Risk_Rate": (RF, "pct", rv)},
                label="tAttBand: one live rate per band, the source of the chart")
    m.chart("column", [{"name": "At-risk rate", "categories": t.ref("Band"), "values": t.ref("At_Risk_Rate"), "gap": 50}],
            "Below 70% attendance, most students are at risk", "", "At-risk rate", rows=15, size=(620, 260), legend=False, y_fmt="0%")
    m.pick("Attendance below 70% has an at-risk rate of 70.1%; 90%+ has 4.1%. Attendance is ...",
           ["the sharpest signal", "irrelevant", "proof that attendance causes the score"], "the sharpest signal",
           "It is a strong signal, but association is not causation.")

    # ------------------------------------------------------------ P.4.6
    slide(m, "P.4.6")
    it = [I("at-risk students flagged for low score only", cnt("tStudents", ("Final_Score", "<", ST), ("Lecture_Attendance_Pct", ">=", AT))),
          I("at-risk students flagged for low attendance only", cnt("tStudents", ("Final_Score", ">=", ST), ("Lecture_Attendance_Pct", "<", AT))),
          I("at-risk students flagged for both score and attendance", cnt("tStudents", ("Final_Score", "<", ST), ("Lecture_Attendance_Pct", "<", AT))),
          I("students on the top-20 list flagged for low score", cnt("tAtRiskTop20", ("Trigger", "Low score"))),
          I("students on the top-20 list flagged for both", cnt("tAtRiskTop20", ("Trigger", "Score and attendance"))),
          I("the lowest score on the top-20 list", fn("MIN", "tAtRiskTop20", "Final_Score", int(TOP.Final_Score.min()))),
          I("the average attendance on the top-20 list, to 1 decimal",
            fn("AVERAGE", "tAtRiskTop20", "Lecture_Attendance_Pct", float(TOP.Lecture_Attendance_Pct.mean())).rnd(1), "dec2"),
          I("the department of the first student on the list", E("INDEX(tAtRiskTop20[Department],1)", TOP.Department[0]), "text"),
          I("level 100 students on the top-20 list", cnt("tAtRiskTop20", ("Level", 100))),
          I("the trigger of the 20th student on the list", E("INDEX(tAtRiskTop20[Trigger],20)", TOP.Trigger[19]), "text")]
    run(m, "Split the at-risk list by trigger and support route", [
        "Each flagged student needs a trigger, because the trigger decides the support route.",
        "Low score only: =COUNTIFS(tStudents[Final_Score],\"<62\",tStudents[Lecture_Attendance_Pct],\">=65\").",
        "Low attendance only and both: change the two operators.",
        "The named list (tAtRiskTop20) goes to advisers only, never into the Senate paper."], it)
    m.tf("The three trigger counts should add up to the number of at-risk students.", True,
         "868 + 324 + 399 = 1,591: every at-risk student has exactly one trigger.")

    # ------------------------------------------------------------ P.4.7
    slide(m, "P.4.7")

    def mech(lift):
        return cnt("tStudents", ("Lecture_Attendance_Pct", "<", AT), ("Lecture_Attendance_Pct", ">=", AT - lift), ("Final_Score", ">=", ST))

    it = [I("students below 65% attendance", cnt("tStudents", ("Lecture_Attendance_Pct", "<", AT))),
          I("students a 10-point attendance lift would move over 65% who already pass the exam bar", mech(10)),
          I("the same with a 5-point lift", mech(5)),
          I("the same with a 15-point lift", mech(15)),
          I("the same with a 3-point lift", mech(3)),
          I("progression % if the 10-point-lift students progress",
            (cnts("tStudents", ("At_Risk", "No")) + mech(10)) / rows("tStudents"), "pct"),
          I("students within 5 points below the score bar, 57 to 61",
            cnt("tStudents", ("Final_Score", ">=", 57), ("Final_Score", "<", ST))),
          I("students below 65% attendance who also score below 62",
            cnts("tStudents", ("Lecture_Attendance_Pct", "<", AT), ("Final_Score", "<", ST))),
          I("students between 55% and 64% attendance", cnt("tStudents", ("Lecture_Attendance_Pct", ">=", 55), ("Lecture_Attendance_Pct", "<", AT))),
          I("students below 55% attendance", cnt("tStudents", ("Lecture_Attendance_Pct", "<", 55)))]
    run(m, "Size the attendance programme with a stated assumption", [
        "Assumption: the programme lifts attendance by 10 points. Write it in a cell, not in your head.",
        "Mechanical part: students below 65% who would reach 65% and already score 62+ progress by the rule itself.",
        "=COUNTIFS(tStudents[Lecture_Attendance_Pct],\"<65\",tStudents[Lecture_Attendance_Pct],\">=55\",tStudents[Final_Score],\">=62\").",
        "Repeat for 5 and 15 points: present the estimate as a range with its assumption."], it)
    m.mc("R² for attendance is 0.22. The intervention estimate should be presented as ...",
         ["an estimate based on an association", "proof the programme works", "a guaranteed outcome", "irrelevant"], "A",
         "Association, not proof.")

    # ------------------------------------------------------------ P.4.8
    slide(m, "P.4.8")
    xs = [("Lecture_Attendance_Pct", "lecture attendance"), ("Study_Hours_Wk", "weekly study hours"),
          ("Last_Sem_Score", "last semester score"), ("Tutorials_Attended", "tutorials attended"),
          ("Exercise_Hrs_Wk", "weekly exercise hours"), ("Sleep_Hrs_Night", "hours of sleep")]
    it = [I(f"the correlation r between final score and {lab}, to 2 decimals",
            E(f"ROUND(CORREL(tStudents[Final_Score],tStudents[{c}]),2)", round(float(np.corrcoef(CV.Final_Score, CV[c])[0, 1]), 2)), "dec2")
          for c, lab in xs]
    it += [I("R² of final score on attendance, to 2 decimals",
             E("ROUND(RSQ(tStudents[Final_Score],tStudents[Lecture_Attendance_Pct]),2)",
               round(float(np.corrcoef(CV.Final_Score, CV.Lecture_Attendance_Pct)[0, 1] ** 2), 2)), "dec2"),
           I("R² of final score on study hours, to 2 decimals",
             E("ROUND(RSQ(tStudents[Final_Score],tStudents[Study_Hours_Wk]),2)",
               round(float(np.corrcoef(CV.Final_Score, CV.Study_Hours_Wk)[0, 1] ** 2), 2)), "dec2"),
           I("the average final score of students with 90%+ attendance, to 1 decimal",
             av("tStudents", "Final_Score", ("Lecture_Attendance_Pct", ">=", 90)).rnd(1), "dec2"),
           I("the average final score of students below 70% attendance, to 1 decimal",
             av("tStudents", "Final_Score", ("Lecture_Attendance_Pct", "<", 70)).rnd(1), "dec2")]
    run(m, "Rank the drivers of the final score", [
        "One correlation per candidate driver: =ROUND(CORREL(tStudents[Final_Score],tStudents[Lecture_Attendance_Pct]),2).",
        "Swap the second column for each driver and sort the results from strongest to weakest.",
        "RSQ gives the share of variation explained by one driver.",
        "The dashboard shows the top drivers only; near-zero ones stay out of the story."], it)
    m.yn("Sleep has r = −0.02 with the final score. Should the Senate paper recommend a sleep campaign based on this?", "No",
         "Almost no link here: do not build the story on it.")

    # ------------------------------------------------------------ P.4.9
    slide(m, "P.4.9")
    it = [I(f"the at-risk rate in {f}", rate(("Faculty", f)), "pct") for f in FACS]
    it += [I(f"at-risk students in {f}", cnts("tStudents", ("At_Risk", "Yes"), ("Faculty", f))) for f in FACS]
    it += [I(f"the at-risk rate in {d}", rate(("Department", d)), "pct") for d in ("Civil Engineering", "History")]
    run(m, "Put the evidence numbers into the paper's spine", [
        "Finding: 72.8% progressed, 1,591 at risk; the highest rate is in one faculty. Compute the faculty rates.",
        "Rate in a faculty: =COUNTIFS(tStudents[Faculty],\"Engineering\",tStudents[At_Risk],\"Yes\")/COUNTIF(tStudents[Faculty],\"Engineering\").",
        "Evidence: the attendance contrast from P.4.5. Recommendation: owner and estimate from P.4.7.",
        "Risks: association is not causation; monitor every semester."], it)
    m.mc("In what order does the Senate paper run?", ["Context, finding, evidence, recommendation, risks",
                                                      "Evidence, risks, context, finding, recommendation",
                                                      "Recommendation only", "Risks first"], "A",
         "Two pages, in that order.")

    # ------------------------------------------------------------ P.4.10
    slide(m, "P.4.10")
    t1 = cnts("tStudents", ("Final_Score", "<", ST), ("Lecture_Attendance_Pct", ">=", AT))
    t2 = cnts("tStudents", ("Lecture_Attendance_Pct", "<", AT), ("Final_Score", ">=", ST))
    t3 = cnts("tStudents", ("Lecture_Attendance_Pct", "<", AT), ("Final_Score", "<", ST))
    it = [I("cohort minus the registry figure 5,840", E("COUNTA(tStudents[Matric_No])-5840", 0, False)),
          I("the three triggers added up, minus all at-risk students", t1 + t2 + t3 - cnts("tStudents", ("At_Risk", "Yes"))),
          I("the attendance slope: score points per attendance point, to 3 decimals",
            E("ROUND(SLOPE(tStudents[Final_Score],tStudents[Lecture_Attendance_Pct]),3)",
              round(float(np.polyfit(CV.Lecture_Attendance_Pct, CV.Final_Score, 1)[0]), 3)), "dec2"),
          I("the intercept of that line, to 1 decimal",
            E("ROUND(INTERCEPT(tStudents[Final_Score],tStudents[Lecture_Attendance_Pct]),1)",
              round(float(np.polyfit(CV.Lecture_Attendance_Pct, CV.Final_Score, 1)[1]), 1)), "dec2"),
          I("students flagged at risk although they meet the rule, a flag error",
            cnt("tStudents", ("At_Risk", "Yes"), ("Final_Score", ">=", ST), ("Lecture_Attendance_Pct", ">=", AT))),
          I("students not flagged although they fail the score bar", cnt("tStudents", ("At_Risk", "No"), ("Final_Score", "<", ST))),
          I("names on the restricted list", E("COUNTA(tAtRiskTop20[Matric_No])", len(TOP))),
          I("the verdict: Pass if the level counts add up to the cohort",
            E("IF(" + "+".join(f"COUNTIFS(tStudents[Level],{lv})" for lv in LEVELS) + '=ROWS(tStudents),"Pass","Fail")', "Pass"), "text"),
          I("the verdict: Pass if the faculty counts add up to the cohort",
            E("IF(" + "+".join(f'COUNTIFS(tStudents[Faculty],"{f}")' for f in FACS) + '=ROWS(tStudents),"Pass","Fail")', "Pass"), "text")]
    run(m, "Verify the paper's numbers before it goes", [
        "Cohort = registry: COUNTA of the IDs minus 5,840 must be 0.",
        "Triggers add up: the three COUNTIFS added together minus all at-risk students must be 0.",
        "Flag errors: students marked at risk who meet the rule, and the reverse, must both be 0.",
        "Log the attendance slope; confirm the named list stays on the adviser page only."], it)
    m.tf("A slope of 0.282 means each extra attendance point is associated with about 0.28 more score points.", True,
         "Association, not a guarantee for any individual.")
