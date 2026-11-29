"""Edition 4 · Week 5 · P.5 Capstone 3: Mercyland Hospital Operations (tutor practical + YOUR TURN per slide)."""
from __future__ import annotations

import math

import numpy as np
import pandas as pd

from v4w5k import ADM, CEN, TB, DEPTS, WARDS, E, N, I, cnt, cnts, fn, rows, run, slide, sm, sm1, av

A = ADM
NA = len(A)
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",
          "December"]
Q4 = ("admit_date", ">=", pd.Timestamp("2023-10-01"))


def sq(e):
    return E(f"SQRT({e.f})", math.sqrt(e.v))


def ci(dept, side):
    p = cnt("tAdmissions", ("department", dept), ("readmitted_30d", "Yes")) / cnt("tAdmissions", ("department", dept))
    n = cnts("tAdmissions", ("department", dept))
    se = sq(p * (1 - p) / n)
    return p - 1.96 * se if side < 0 else p + 1.96 * se


def m55(m, k):
    # ------------------------------------------------------------ P.5.1
    slide(m, "P.5.1")
    occ = fn("SUM", "tCensus", "inpatients", int(CEN.inpatients.sum())) / fn("SUM", "tCensus", "open_beds", int(CEN.open_beds.sum()))
    it = [I("FY2023 occupancy in bed-days, inpatients ÷ staffed beds", occ, "pct"),
          I("the 30-day readmission rate", cnt("tAdmissions", ("readmitted_30d", "Yes")) / rows("tAdmissions"), "pct"),
          I("the mean length of stay in days, to 1 decimal", fn("AVERAGE", "tAdmissions", "los_days", float(A.los_days.mean())).rnd(1), "dec2"),
          I("FY2023 billing in ₦ billions, to 2 decimals", (fn("SUM", "tAdmissions", "bill_amount_ngn", float(A.bill_amount_ngn.sum())) / 1e9).rnd(2), "dec2"),
          I("staffed beds on the census", fn("MAX", "tCensus", "open_beds", int(CEN.open_beds.max()))),
          I("occupancy minus the 85% target, in points to 1 decimal", ((occ - 0.85) * 100).rnd(1), "dec2"),
          I("the median length of stay", fn("MEDIAN", "tAdmissions", "los_days", float(A.los_days.median())), "dec2"),
          I("the share of admissions that came through Emergency", cnt("tAdmissions", ("admission_route", "Emergency")) / rows("tAdmissions"), "pct"),
          I("admissions of patients aged 75 or over", cnt("tAdmissions", ("age", ">=", 75))),
          I("the average bill per admission", fn("AVERAGE", "tAdmissions", "bill_amount_ngn", float(A.bill_amount_ngn.mean())), N)]
    run(m, "Answer the brief's three questions with one number each", [
        "How full are we? Occupancy = Σ inpatients ÷ Σ staffed beds over the year (bed-days), from tCensus.",
        "Who stays longest? Mean and median stay from tAdmissions[los_days].",
        "Which readmissions? =COUNTIF(tAdmissions[readmitted_30d],\"Yes\")/ROWS(tAdmissions).",
        "Data minimisation: tAdmissions holds no names or patient numbers, only what the questions need."], it)
    m.mc("Occupancy for the year should be calculated as ...", ["Σ inpatients ÷ Σ staffed beds", "AVERAGE of daily percentages",
                                                                "MAX of daily percentages", "inpatients ÷ 365"], "A",
         "Sum both over the period, then divide (bed-days).")

    # ------------------------------------------------------------ P.5.2
    slide(m, "P.5.2")
    it = [I(f"2023 admissions to {w}", cnt("tAdmissions", ("ward", w))) for w in WARDS[:2]]
    it += [I(f"2023 admissions to {w}", cnt("tAdmissions", ("ward", w))) for w in WARDS[2:]]
    it += [I(f"2023 admissions under {d}", cnt("tAdmissions", ("department", d))) for d in DEPTS]
    it.append(I("the fewest staffed beds on any census day", fn("MIN", "tCensus", "open_beds", int(CEN.open_beds.min()))))
    run(m, "Describe each table's grain and size", [
        "admissions: one inpatient episode. bed_census: one day. wards: one ward (60 + 50 + 50 + 40 beds).",
        "Count episodes by ward: =COUNTIF(tAdmissions[ward],\"Iroko Ward\").",
        "Do the same by department: the counts become control totals for the extract.",
        "The patients table holds identifiers: it never leaves the database."], it)
    m.yn("Does the capacity analysis need patient names?", "No", "The analysis never needs them; they stay in the database.")

    # ------------------------------------------------------------ P.5.3
    slide(m, "P.5.3")
    win = [("admit_date", ">=", pd.Timestamp("2023-01-01")), ("admit_date", "<=", pd.Timestamp("2023-12-31"))]
    it = [I("2023 admissions, the Excel version of SELECT COUNT(*)", cnt("tAdmissions", *win)),
          I("2023 billing to the naira, the Excel version of SUM(bill_amount_ngn)", fn("SUM", "tAdmissions", "bill_amount_ngn", float(A.bill_amount_ngn.sum())).rnd(0), N),
          I("the average stay, the SQL average of los_days, to 2 decimals", fn("AVERAGE", "tAdmissions", "los_days", float(A.los_days.mean())).rnd(2), "dec2"),
          I("admissions readmitted within 30 days, the Yes row of the GROUP BY", cnts("tAdmissions", ("readmitted_30d", "Yes"))),
          I("admissions not readmitted, the No row", cnt("tAdmissions", ("readmitted_30d", "No"))),
          I("census days in the extract", E("COUNT(tCensus[census_date])", len(CEN))),
          I("Elective admissions", cnt("tAdmissions", ("admission_route", "Elective"))),
          I("Urgent admissions", cnt("tAdmissions", ("admission_route", "Urgent"))),
          I("readmitted plus not readmitted, minus all admissions",
            cnts("tAdmissions", ("readmitted_30d", "Yes")) + cnt("tAdmissions", ("readmitted_30d", "No")) - E("COUNTA(tAdmissions[episode_id])", NA)),
          I("2023 billing for Emergency admissions, to the naira", sm1("tAdmissions", "bill_amount_ngn", ("admission_route", "Emergency")).rnd(0), N)]
    run(m, "Reconcile the Excel extract to the database's control totals", [
        "Run the SQL in DB Browser: COUNT(*), SUM(bill_amount_ngn), AVG(los_days) for 2023, then the GROUP BY on readmitted_30d.",
        "In Excel compute the same numbers from tAdmissions: =COUNTIFS on the 2023 date window, =ROUND(SUM(...),0).",
        "Each Excel number must equal the database number exactly.",
        "Only after the reconciliation passes does the analysis start."], it)
    m.mc("The Excel count is 12,625 and the database says 12,626. What next?",
         ["Find the missing row before any analysis", "Carry on: it is close", "Change the database figure", "Round both"], "A",
         "Reconcile first; one missing row can be a whole category of error.")

    # ------------------------------------------------------------ P.5.4
    slide(m, "P.5.4")
    mo = lambda mm: sm("tCensus", "inpatients", ("month", mm)) / sm("tCensus", "open_beds", ("month", mm))  # noqa: E731
    it = [I("days above 95% occupancy", cnt("tCensus", ("occupancy_pct", ">", 0.95))),
          I("occupancy in January, bed-days", mo("January"), "pct"),
          I("days above 100% occupancy", cnt("tCensus", ("occupancy_pct", ">", 1))),
          I("extra staffed beds needed for 85% on average demand",
            E("ROUNDUP(AVERAGE(tCensus[inpatients])/0.85-AVERAGE(tCensus[open_beds]),0)",
              int(math.ceil(CEN.inpatients.mean() / 0.85 - CEN.open_beds.mean())), False)),
          I("the busiest night's inpatients", fn("MAX", "tCensus", "inpatients", int(CEN.inpatients.max()))),
          I("the average of the daily percentages, to compare with bed-days", fn("AVERAGE", "tCensus", "occupancy_pct", float(CEN.occupancy_pct.mean())), "pct")]
    it += [I(f"occupancy in {mm}, bed-days", mo(mm), "pct") for mm in ("April", "July", "October", "December")]
    it.append(I("days at or below 85% occupancy", cnt("tCensus", ("occupancy_pct", "<=", 0.85))))
    run(m, "Measure occupancy in bed-days and count the pressure days", [
        "Occupied bed-days = SUM(tCensus[inpatients]); available bed-days = SUM(tCensus[open_beds]). Divide.",
        "For one month, SUMIFS both columns on tCensus[month] and divide.",
        "Pressure days: =COUNTIF(tCensus[occupancy_pct],\">0.95\").",
        "Extra beds for 85% = average inpatients ÷ 0.85 − average beds, rounded up."], it)
    mo_occ = [float(CEN[CEN.month == mm].inpatients.sum() / CEN[CEN.month == mm].open_beds.sum()) for mm in MONTHS]
    t = m.table(pd.DataFrame({"Month": MONTHS}), "tMonthOcc", "Mercyland occupancy by month, 2023 (bed-days)",
                calc={"Occupancy": ("=SUMIFS(tCensus[inpatients],tCensus[month],[@Month])/SUMIFS(tCensus[open_beds],tCensus[month],[@Month])",
                                    "pct", mo_occ)},
                label="tMonthOcc: one live bed-day occupancy per month, the source of the chart")
    m.chart("column", [{"name": "Occupancy", "categories": t.ref("Month"), "values": t.ref("Occupancy"), "gap": 50,
                        "points": [{"fill": {"color": "#B23A48" if v > 0.85 else "#9AA5B1"}} for v in mo_occ]}],
            "Occupancy was above the 85% target in most months (red)", "", "Occupancy", rows=15, size=(720, 280), legend=False,
            y_fmt="0%")
    m.tf("The average of daily percentages always equals bed-day occupancy.", False,
         "Only while beds never change; when staffed beds vary, use bed-days.")

    # ------------------------------------------------------------ P.5.5
    slide(m, "P.5.5")
    it = [I(f"the mean stay in {w}, to 1 decimal", av("tAdmissions", "los_days", ("ward", w)).rnd(1), "dec2") for w in ("Mahogany Ward", "Baobab Ward")]
    it += [I("the 90th percentile stay", E("PERCENTILE.INC(tAdmissions[los_days],0.9)", float(np.percentile(A.los_days, 90))), "dec2"),
           I("the share of admissions staying 8 days or more", cnt("tAdmissions", ("los_days", ">=", 8)) / rows("tAdmissions"), "pct"),
           I("the share of bed-days used by stays of 8 days or more",
             sm1("tAdmissions", "los_days", ("los_days", ">=", 8)) / fn("SUM", "tAdmissions", "los_days", int(A.los_days.sum())), "pct")]
    it += [I(f"the mean stay in {w}, to 1 decimal", av("tAdmissions", "los_days", ("ward", w)).rnd(1), "dec2") for w in ("Iroko Ward", "Obeche Ward")]
    it += [I(f"the mean stay for {r} admissions, to 1 decimal", av("tAdmissions", "los_days", ("admission_route", r)).rnd(1), "dec2")
           for r in ("Emergency", "Elective")]
    it.append(I("the longest stay in 2023", fn("MAX", "tAdmissions", "los_days", int(A.los_days.max()))))
    run(m, "Describe a skewed length of stay", [
        "Mean by ward: =ROUND(AVERAGEIFS(tAdmissions[los_days],tAdmissions[ward],\"Mahogany Ward\"),1).",
        "Typical and tail: MEDIAN and PERCENTILE.INC(...,0.9) of los_days.",
        "Long stays: their share of admissions vs their share of bed-days (SUMIF of los_days ÷ SUM of los_days).",
        "The gap between those two shares is the capacity lever."], it)
    m.mc("Stays of 8+ days are 18% of admissions but 42% of bed-days. The capacity lever is ...",
         ["reducing long stays", "admitting fewer short-stay patients", "closing a ward", "nothing"], "A",
         "Long stays use a disproportionate share of beds.")

    # ------------------------------------------------------------ P.5.6
    slide(m, "P.5.6")
    rate = lambda d: cnt("tAdmissions", ("department", d), ("readmitted_30d", "Yes")) / cnt("tAdmissions", ("department", d))  # noqa: E731
    it = [I("the Cardiology 30-day readmission rate", rate("Cardiology"), "pct"),
          I("the lower end of the Cardiology 95% interval", ci("Cardiology", -1), "pct"),
          I("the upper end of the Cardiology 95% interval", ci("Cardiology", 1), "pct")]
    it += [I(f"the {d} readmission rate", rate(d), "pct") for d in DEPTS[1:]]
    it += [I("the lower end of the Surgery 95% interval", ci("Surgery", -1), "pct"),
           I("the upper end of the Obstetrics & Gynaecology 95% interval", ci("Obstetrics & Gynaecology", 1), "pct"),
           I("the lower end of the Paediatrics 95% interval", ci("Paediatrics", -1), "pct")]
    run(m, "Compare each department with the hospital using a 95% interval", [
        "Rate p = readmitted ÷ admissions in the department (COUNTIFS ÷ COUNTIF).",
        "Standard error = SQRT(p × (1 − p) ÷ n), where n is the department's admissions.",
        "95% interval = p ± 1.96 × standard error.",
        "Flag a department only when its whole interval sits above (or below) the hospital rate of 8.7%."], it)
    m.yn("Cardiology's interval is 12.5%-15.8% and the hospital rate is 8.7%. Should Cardiology be flagged for the clinical lead?",
         "Yes", "The whole interval is above the hospital rate. A flag is a question, not a verdict.")

    # ------------------------------------------------------------ P.5.7
    slide(m, "P.5.7")
    q4 = A[A.admit_date >= "2023-10-01"]
    samp = pd.concat([q4[q4.readmitted_30d == "Yes"].head(3), q4[(q4.readmitted_30d == "No") & (q4.los_days >= 14)].head(3),
                      q4[(q4.readmitted_30d == "No") & (q4.los_days < 14) & (q4.age >= 75)].head(3),
                      q4[(q4.readmitted_30d == "Yes") & (q4.age >= 75)].head(1),
                      q4[(q4.readmitted_30d == "No") & (q4.los_days < 14) & (q4.age < 75)].head(4)]).sort_index()
    es = samp[["episode_id", "readmitted_30d", "los_days", "age"]].reset_index(drop=True)
    rs = ["Readmitted within 30 days" if r == "Yes" else "Stay of 14+ days" if l >= 14 else "Age 75+" if a >= 75 else ""
          for r, l, a in zip(es.readmitted_30d, es.los_days, es.age)]
    m.table(es, "tEsc", "Mercyland Q4 2023 escalation sample", fmts={"los_days": "int", "age": "int"},
            calc={"Escalation_reason": ('=IF([@readmitted_30d]="Yes","Readmitted within 30 days",IF([@los_days]>=14,"Stay of 14+ days",'
                                        'IF([@age]>=75,"Age 75+","")))', "gen", rs)},
            label="tEsc: 14 Q4 episodes with the escalation rule as one nested IF (first match wins)")
    TB["tEsc"] = es.assign(Escalation_reason=rs)
    ny = ("readmitted_30d", "No")
    it = [I("Q4 escalations for readmission within 30 days", cnt("tAdmissions", Q4, ("readmitted_30d", "Yes"))),
          I("Q4 escalations for a stay of 14+ days, not readmitted", cnt("tAdmissions", Q4, ny, ("los_days", ">=", 14))),
          I("Q4 escalations for age 75+, not readmitted and stay under 14 days", cnt("tAdmissions", Q4, ny, ("los_days", "<", 14), ("age", ">=", 75))),
          I("Q4 2023 admissions", cnt("tAdmissions", Q4)),
          I("episodes in the sample escalated for age 75+", cnt("tEsc", ("Escalation_reason", "Age 75+"))),
          I("episodes in the sample escalated for readmission", cnt("tEsc", ("Escalation_reason", "Readmitted within 30 days"))),
          I("episodes in the sample with no escalation", E('COUNTBLANK(tEsc[Escalation_reason])', rs.count(""))),
          I("the reason for sample episode 1", E("INDEX(tEsc[Escalation_reason],1)", rs[0] or ""), "text"),
          I("Q4 admissions aged 75+ in total, before the rule's order is applied", cnt("tAdmissions", Q4, ("age", ">=", 75))),
          I("Q4 readmitted patients aged 75+, counted once as readmissions", cnt("tAdmissions", Q4, ("readmitted_30d", "Yes"), ("age", ">=", 75)))]
    it = [x for x in it if x[2] != ""]
    run(m, "Apply the escalation rule in one documented order", [
        "Order of tests: readmitted within 30 days, else a stay of 14+ days, else age 75+.",
        "Each later reason excludes the earlier ones: stay of 14+ days counts only patients not readmitted.",
        "=COUNTIFS(tAdmissions[admit_date],\">=\"&DATE(2023,10,1),tAdmissions[readmitted_30d],\"No\",tAdmissions[los_days],\">=14\").",
        "The same rule, written once (the nested IF in tEsc or the Power Query column), feeds every report."], it)
    m.mc("A readmitted 80-year-old who stayed 20 days is counted as ...", ["Readmitted within 30 days, once", "Age 75+",
                                                                          "Stay of 14+ days", "Three escalations"], "A",
         "First match wins: the order is the rule.")

    # ------------------------------------------------------------ P.5.8
    slide(m, "P.5.8")
    tot = fn("SUM", "tAdmissions", "bill_amount_ngn", float(A.bill_amount_ngn.sum()))
    sh = lambda h, lab=None: sm1("tAdmissions", "bill_amount_ngn", ("hmo", h)) / tot  # noqa: E731
    nh = float(A[A.hmo.str.startswith("NHIA")].bill_amount_ngn.sum())
    it = [I("the national insurance scheme's share of FY billing", E('SUMIF(tAdmissions[hmo],"NHIA*",tAdmissions[bill_amount_ngn])', nh) / tot, "pct"),
          I("Avon HMO's share of FY billing", sh("Avon HMO"), "pct"),
          I("Clearline HMO's share of FY billing", sh("Clearline HMO"), "pct"),
          I("Total Health Trust's share of FY billing", sh("Total Health Trust"), "pct"),
          I("Hallmark HMO's share of FY billing", sh("Hallmark HMO"), "pct")]
    it += [I(f"admissions in {mm}", cnt("tAdmissions", ("month", mm))) for mm in ("January", "June", "December")]
    it.append(I("Avon HMO admissions", cnt("tAdmissions", ("hmo", "Avon HMO"))))
    run(m, "Compute the payer-mix panel", [
        "The dashboard's payer panel shows each payer's share of FY billing.",
        "Share = SUMIF of bills for the payer ÷ SUM of all bills.",
        "The national scheme's long name is matched with a wildcard: \"NHIA*\".",
        "Check the shares add up to 100% before the chart goes on the page."], it)
    m.tf("No payer holds more than about a third of billing, so concentration risk is low.", True, "The largest share is 32.3%.")

    # ------------------------------------------------------------ P.5.9
    slide(m, "P.5.9")
    dg = ["Malaria", "Childbirth", "Trauma", "Pneumonia", "Hypertension", "Diabetes"]
    it = [I(f"admissions for {d}", cnt("tAdmissions", ("diagnosis_group", d))) for d in dg]
    it += [I("billing per occupied bed-day", tot / fn("SUM", "tCensus", "inpatients", int(CEN.inpatients.sum())), N),
           I("the average bill in Mahogany Ward", av("tAdmissions", "bill_amount_ngn", ("ward", "Mahogany Ward")), N),
           I("the average stay for Malaria, to 1 decimal", av("tAdmissions", "los_days", ("diagnosis_group", "Malaria")).rnd(1), "dec2"),
           I("the readmission rate for Diabetes",
             cnt("tAdmissions", ("diagnosis_group", "Diabetes"), ("readmitted_30d", "Yes")) / cnt("tAdmissions", ("diagnosis_group", "Diabetes")), "pct")]
    run(m, "Give each board question one number and one owner", [
        "Capacity, flow and safety: one paragraph, one chart and one recommendation each.",
        "Context numbers: admissions by diagnosis group with COUNTIF on tAdmissions[diagnosis_group].",
        "Value numbers: billing per occupied bed-day = SUM of bills ÷ SUM of census inpatients.",
        "Frequent attenders are counted, never named."], it)
    m.mc("A board recommendation must include ...", ["an owner", "a pie chart", "patient names", "every number you calculated"], "A",
         "One recommendation per question, each with an owner.")

    # ------------------------------------------------------------ P.5.10
    slide(m, "P.5.10")
    bands = [(0, 3), (4, 7), (8, 13), (14, 999)]
    bc = [cnt("tAdmissions", ("los_days", ">=", a), ("los_days", "<=", b)) if b < 999 else cnt("tAdmissions", ("los_days", ">=", a)) for a, b in bands]
    it = [I("the four stay bands added up, minus all admissions", E("+".join(x.f for x in bc), sum(x.v for x in bc), False) - E("COUNT(tAdmissions[los_days])", NA)),
          I("the verdict: Pass if admissions equal the database's 12,626", E('IF(COUNTA(tAdmissions[episode_id])=12626,"Pass","Fail")', "Pass"), "text")]
    it += [I(f"admissions staying {a}-{b} days" if b < 999 else f"admissions staying {a}+ days", x) for (a, b), x in zip(bands, bc)]
    it += [I("billing minus ₦11.88bn, in ₦ billions to 2 decimals", (fn("SUM", "tAdmissions", "bill_amount_ngn", float(A.bill_amount_ngn.sum())) / 1e9 - 11.88).rnd(2), "dec2"),
           I("the verdict: Pass if the census has 365 days", E('IF(ROWS(tCensus)=365,"Pass","Fail")', "Pass"), "text"),
           I("ward admissions added up, minus all admissions",
             E("+".join(cnts("tAdmissions", ("ward", w)).f for w in WARDS), NA, False) - rows("tAdmissions"))]
    run(m, "Verify the board pack before release", [
        "Extract = control totals: admissions and billing equal the database figures.",
        "Bands add up: four COUNTIFS on los_days added together minus all admissions must be 0.",
        "Occupancy is recomputed from the census, not copied from a slide.",
        "No identifiers in any output; every safety flag signed off by the clinical lead."], it)
    m.yn("Could a frequent-attender table listing patient numbers go in the board pack if it is marked confidential?", "No",
         "No identifiers in outputs: count frequent attenders, never name them.")
