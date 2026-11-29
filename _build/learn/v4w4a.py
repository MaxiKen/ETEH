"""Edition 4 · Week 4 · Modules 4.1 (descriptive statistics) and 4.2 (distributions, Pareto, z-scores)."""
from __future__ import annotations

import math

import numpy as np
import pandas as pd
from scipy.stats import norm as _norm

from v4w4k import (CR, CV, LOS, N, O, S, ST, TB, X, cx, lab, m_, mode1, naira, pc, practical, prank, py, q, ref, run, ser,
                   slide, vfmt)

# short names for the numeric columns
sal, fs, los, ov = ("tSalary", "Annual_Salary_NGN"), ("tStudents", "Final_Score"), ("tLOS", "LOS_Days"), ("tOrders", "total_price")
rr, ds, sh, bill = ("tHotel", "Room_Rate_NGN"), ("tDash25", "Sales"), ("tStudents", "Study_Hours_Wk"), ("tLOS", "Bill_Amount_NGN")
da, yx, att, inp = ("tHotel", "Days_Ahead"), ("tSalary", "Years_of_Experience"), ("tStudents", "Lecture_Attendance_Pct"), \
    ("tCensus23", "Inpatients")
dp, ni, sage, lss = ("tDash25", "Profit"), ("tHotel", "Nights"), ("tSalary", "Age"), ("tStudents", "Last_Sem_Score")
page, rv, nr, slp = ("tLOS", "Age"), ("tHotel", "Reservation_Value_NGN"), ("tCustRev", "Net_Revenue"), ("tStudents", "Sleep_Hrs_Night")
qty, area, occ, mon = ("tOrders", "quantity"), ("tStoreBench", "Floor_Area_sqm"), ("tCensus23", "Occupancy_Pct"), ("tMonthly", "Sales")
tut, exh, gr, s25 = ("tStudents", "Tutorials_Attended"), ("tStudents", "Exercise_Hrs_Wk"), ("tHotel", "Guest_Requests"), \
    ("tStoreBench", "Sales_2025")


def _q1(s):
    return q(s, .25)


def _q3(s):
    return q(s, .75)


STAT = {
    "COUNT": (lambda s: len(s), "=COUNT({r})", "how many numbers {c} holds", "int"),
    "MIN": (lambda s: s.min(), "=MIN({r})", "the smallest value of {c}", "col"),
    "MAX": (lambda s: s.max(), "=MAX({r})", "the largest value of {c}", "col"),
    "SUM": (lambda s: s.sum(), "=SUM({r})", "the total of {c}", "col"),
    "MEAN": (lambda s: s.mean(), "=AVERAGE({r})", "the mean of {c}", "col"),
    "MEDIAN": (lambda s: s.median(), "=MEDIAN({r})", "the median of {c}", "col"),
    "MODE": (mode1, "=MODE.SNGL({r})", "the mode (most common value) of {c}", "col"),
    "RANGE": (lambda s: s.max() - s.min(), "=MAX({r})-MIN({r})", "the range (largest minus smallest) of {c}", "col"),
    "Q1": (_q1, "=QUARTILE.INC({r},1)", "the first quartile (Q1) of {c}", "col"),
    "Q3": (_q3, "=QUARTILE.INC({r},3)", "the third quartile (Q3) of {c}", "col"),
    "IQR": (lambda s: _q3(s) - _q1(s), "=QUARTILE.INC({r},3)-QUARTILE.INC({r},1)", "the interquartile range (Q3 minus Q1) of {c}",
            "col"),
    "SD": (lambda s: s.std(), "=STDEV.S({r})", "the sample standard deviation of {c}", "col"),
    "VAR": (lambda s: s.var(), "=VAR.S({r})", "the sample variance of {c} (2 decimals)", "dec2"),
    "CV": (lambda s: s.std() / s.mean(), "=STDEV.S({r})/AVERAGE({r})", "the coefficient of variation (SD ÷ mean) of {c}", "pct"),
    "SE": (lambda s: s.std() / math.sqrt(len(s)), "=STDEV.S({r})/SQRT(COUNT({r}))", "the standard error of the mean of {c}",
           "colse"),
    "RATIO": (lambda s: s.mean() / s.median(), "=AVERAGE({r})/MEDIAN({r})", "mean ÷ median for {c} (2 decimals)", "dec2"),
    "UF": (lambda s: _q3(s) + 1.5 * (_q3(s) - _q1(s)), "=QUARTILE.INC({r},3)+1.5*(QUARTILE.INC({r},3)-QUARTILE.INC({r},1))",
           "the upper fence (Q3 + 1.5 × IQR) of {c}", "col"),
    "LF": (lambda s: _q1(s) - 1.5 * (_q3(s) - _q1(s)), "=QUARTILE.INC({r},1)-1.5*(QUARTILE.INC({r},3)-QUARTILE.INC({r},1))",
           "the lower fence (Q1 − 1.5 × IQR) of {c}", "col"),
    "NUP": (lambda s: int((s > _q3(s) + 1.5 * (_q3(s) - _q1(s))).sum()),
            '=COUNTIF({r},">"&(QUARTILE.INC({r},3)+1.5*(QUARTILE.INC({r},3)-QUARTILE.INC({r},1))))',
            "how many values of {c} are above the upper fence", "int"),
    "NLO": (lambda s: int((s < _q1(s) - 1.5 * (_q3(s) - _q1(s))).sum()),
            '=COUNTIF({r},"<"&(QUARTILE.INC({r},1)-1.5*(QUARTILE.INC({r},3)-QUARTILE.INC({r},1))))',
            "how many values of {c} are below the lower fence", "int"),
}


def P(k):
    return (lambda s: q(s, k), "=PERCENTILE.INC({r}," + f"{k:g}" + ")", f"the {round(k * 100)}th percentile of " + "{c}", "col")


def W(k):
    lo, hi = ("-STDEV.S({r})", "+STDEV.S({r})") if k == 1 else (f"-{k}*STDEV.S({{r}})", f"+{k}*STDEV.S({{r}})")
    fx = ('=COUNTIFS({r},">="&(AVERAGE({r})' + lo + '),{r},"<="&(AVERAGE({r})' + hi + '))/COUNT({r})')
    return (lambda s: float(((s >= s.mean() - k * s.std()) & (s <= s.mean() + k * s.std())).mean()), fx,
            f"the share of {{c}} within {k} SD of the mean", "pct")


def it(name, key, spec=None):
    """One run() item for statistic `name` on column `key`."""
    fn, fx, text, kind = spec or STAT[name]
    s = ser(key)
    v = fn(s)
    if v is None:
        return None
    v = float(v)
    r = ref(key)
    fm = vfmt(key, v) if kind == "col" else kind
    if kind == "colse":
        fm = N if vfmt(key, v) == N else ("pct" if vfmt(key, v) == "pct" else "dec2")
    if fm == "int" and not float(v).is_integer():
        fm = "dec2"
    return (text.format(c=lab(key)), fx.replace("{r}", r), py(v), fm)


def L(*pairs):
    return [x for x in (it(n, k) if isinstance(n, str) else it(None, k, n) for n, k in pairs) if x]


# ======================================================================================================== 4.1
def m41(m, k):
    x = ser(sal)
    o = ser(ov)

    slide(m, "4.1.1")
    run(m, "Size up a column before you summarise it", [
        "Open Data_Salary and click the column header of Annual_Salary_NGN: the status bar shows Count, Average and Sum "
        "(right-click the status bar to add Minimum and Maximum).",
        "Now type the same checks as formulas in a blank cell: =COUNT(tSalary[Annual_Salary_NGN]) and =MAX(...).",
        "Write the four families down for the column: size (count), centre, spread, shape.",
        "Repeat for any column: the formula is the same, only the table[column] changes."],
        L(("COUNT", sal), ("MAX", sal), ("MIN", sal), ("COUNT", fs), ("MAX", fs), ("MIN", fs), ("MAX", los), ("MIN", ov),
          ("MAX", ov), ("COUNT", rr), ("MIN", rr)))
    m.mc("Which family of statistics does the interquartile range belong to?", ["Centre", "Spread", "Shape", "Size"], "B",
         "It measures how far the middle half of the values is spread.")
    m.tf("One average on its own is a complete description of a column.", False, "Give centre, spread and shape together.")

    slide(m, "4.1.2")
    run(m, "Work out the mean of a column", [
        "Click a blank cell on this sheet.",
        "Type =AVERAGE( then click Data_Salary and select the Annual_Salary_NGN column, so Excel writes tSalary[Annual_Salary_NGN].",
        "Close the bracket and press Enter: ₦11,344,180 (sum ÷ count).",
        "Do the same on tOrders[total_price]: the mean order looks large because a few very big orders pull it up."],
        L(("MEAN", sal), ("MEAN", ov), ("MEAN", fs), ("MEAN", los), ("MEAN", rr), ("MEAN", ds), ("MEAN", sh), ("MEAN", bill),
          ("MEAN", da), ("MEAN", yx)))
    m.mc("The mean of a column is ...", ["the sum of the values divided by how many there are", "the middle value after sorting",
                                         "the most common value", "the largest minus the smallest"], "A", "AVERAGE = SUM ÷ COUNT.")
    m.tf("A handful of very large orders pulls the mean order value up.", True, "The mean uses every value, extremes included.")

    slide(m, "4.1.3")
    run(m, "Find the typical value with MEDIAN, then test the skew", [
        "Type =MEDIAN(tOrders[total_price]): half the orders are below ₦29,300.",
        "Divide the mean by the median: =AVERAGE(tOrders[total_price])/MEDIAN(tOrders[total_price]) gives 4.33.",
        "Rule of thumb: above about 1.2, the data is skewed and the median is the typical value to report.",
        "Repeat the two formulas on another column by changing only the table[column]."],
        L(("MEDIAN", ov), ("RATIO", ov), ("MEDIAN", sal), ("MEDIAN", fs), ("MEDIAN", los), ("MEDIAN", rr), ("MEDIAN", ds),
          ("RATIO", los), ("MEDIAN", bill), ("RATIO", bill), ("MEDIAN", da)))
    m.pick("Order values have mean ÷ median = 4.33. Which value do you report as the typical order?", ["Mean", "Median"], "Median",
           "Strong skew: the median is not pulled by the few huge orders.")
    m.yn("Exam scores have mean ÷ median close to 1.0. Is it fair to quote the mean here?", "Yes",
         "Balanced data: mean and median agree.")

    slide(m, "4.1.4")
    sen = S.Seniority.value_counts()
    md_q = mode1(ser(qty))
    run(m, "Find the most common value and how often it occurs", [
        "Type =MODE.SNGL(tSalary[Annual_Salary_NGN]): ₦12,000,000 is the most common answer.",
        "Count how often it appears: =COUNTIF(tSalary[Annual_Salary_NGN],MODE.SNGL(tSalary[Annual_Salary_NGN])).",
        "For a text column there is no MODE: count each category with COUNTIF and pick the largest.",
        "Change only the table[column] to find the mode of another numeric column."],
        L(("MODE", sal)) + [("how often the salary mode appears",
                             "=COUNTIF(tSalary[Annual_Salary_NGN],MODE.SNGL(tSalary[Annual_Salary_NGN]))",
                             int((x == mode1(x)).sum()), "int")]
        + L(("MODE", qty), ("MODE", los), ("MODE", fs), ("MODE", sh), ("MODE", ni), ("MODE", sage), ("MODE", att))
        + [("how often the most common order quantity appears", "=COUNTIF(tOrders[quantity],MODE.SNGL(tOrders[quantity]))",
            int((ser(qty) == md_q).sum()), "int"),
           ("how many respondents are Senior (count of a text category)", '=COUNTIF(tSalary[Seniority],"Senior")', int(sen["Senior"]),
            "int")])
    m.pick("Which Seniority level is the most common in tSalary? Count each level with COUNTIF.", list(sen.index[:4]),
           sen.index[0], f"{sen.index[0]}: {sen.iloc[0]:,} of {len(S):,}.", data="tSalary")
    m.tf("A salary mode on a round number such as ₦12m mostly shows that people round their answers.", True,
         "It is not a 'typical' pay.")

    slide(m, "4.1.5")
    run(m, "Measure spread with the range and the IQR", [
        "Range: =MAX(tSalary[Annual_Salary_NGN])-MIN(tSalary[Annual_Salary_NGN]) = ₦22,500,000.",
        "Q1 and Q3: =QUARTILE.INC(tSalary[Annual_Salary_NGN],1) and ...,3).",
        "IQR = Q3 − Q1 in one formula: =QUARTILE.INC(r,3)-QUARTILE.INC(r,1) = ₦9,000,000.",
        "The range depends on two extreme people; the IQR describes the middle half, so prefer it in reports."],
        L(("RANGE", sal), ("IQR", sal), ("IQR", fs), ("IQR", los), ("RANGE", los), ("IQR", ov), ("IQR", rr), ("IQR", ds),
          ("RANGE", fs), ("RANGE", rr), ("IQR", bill)))
    m.mc("Why is the IQR usually better than the range in a report?", ["It ignores the most extreme values",
                                                                        "It is always larger", "It uses only the mean",
                                                                        "It counts the rows"], "A",
         "It is the spread of the middle 50%.")

    slide(m, "4.1.6")
    run(m, "Work out the standard deviation and the variance", [
        "Type =STDEV.S(tSalary[Annual_Salary_NGN]): the typical distance of a salary from the mean (₦5,136,701).",
        "Use STDEV.S for a sample (survey, one year of data); STDEV.P only when you have the whole population.",
        "The variance =VAR.S(...) is the SD squared, in squared units: report the SD to managers.",
        "Change the table[column] to measure the spread of another column."],
        L(("SD", sal), ("VAR", fs), ("SD", fs), ("SD", los), ("SD", ov), ("SD", rr), ("SD", sh), ("SD", att), ("VAR", los),
          ("VAR", sh), ("SD", ds)))
    m.tf("The variance of salaries is measured in naira squared.", True, "That is why managers get the SD instead.")
    m.mc("Exam scores have SD 7.2 and mean 66.3. Most students score ...", ["between about 59 and 74", "exactly 66.3",
                                                                         "between 0 and 100 evenly", "above 80"], "A",
         "Mean ± 1 SD covers most values.")

    slide(m, "4.1.7")
    run(m, "Compare spread across different units with the CV", [
        "CV = SD ÷ mean: =STDEV.S(tOrders[total_price])/AVERAGE(tOrders[total_price]) = 219.5%.",
        "Format the cell as a percentage (Ctrl+Shift+5).",
        "Do the same for salary: 45.3%. Order values vary about five times as much, relative to their mean.",
        "Rank the columns by CV, never by raw SD, when their units differ (₦ against days)."],
        L(("CV", ov), ("CV", sal), ("CV", los), ("CV", fs), ("CV", rr), ("CV", ds), ("CV", bill), ("CV", da), ("CV", sh),
          ("CV", ni)))
    cvs = {c: ser(c).std() / ser(c).mean() for c in (ov, los, fs)}
    best = {ov: "Order value", los: "Length of stay", fs: "Exam score"}[max(cvs, key=cvs.get)]
    m.pick("Which varies most relative to its own mean?", ["Order value", "Length of stay", "Exam score"], best,
           "Highest CV.")

    slide(m, "4.1.8")
    run(m, "Read percentiles and quartiles", [
        "P90: =PERCENTILE.INC(tSalary[Annual_Salary_NGN],0.9): 90% of respondents earn this or less.",
        "Q1 is the 25th percentile: =QUARTILE.INC(tSalary[Annual_Salary_NGN],1).",
        "Change the second argument for another percentile (0.1 = P10, 0.75 = P75) or another quartile (3 = Q3).",
        "Say which function you used: PERCENTILE.INC and PERCENTILE.EXC differ on small data."],
        L((P(.9), sal), ("Q1", sal), (P(.1), sal), (P(.9), fs), (P(.25), los), (P(.95), ov), (P(.9), rr), (P(.1), bill),
          ("Q3", fs), (P(.75), sh), (P(.99), da)))
    m.mc("The 90th percentile of salary is ₦18.5m. This means ...", ["90% earn ₦18.5m or less", "90 people earn ₦18.5m",
                                                                    "the mean is ₦18.5m", "10% earn ₦18.5m or less"], "A",
         "Top 10% start there.")

    slide(m, "4.1.9")
    fence = q(o, .75) + 1.5 * (q(o, .75) - q(o, .25))
    run(m, "Flag outliers with the 1.5 × IQR fences", [
        "Upper fence = Q3 + 1.5 × IQR: type it in one formula on tOrders[total_price] (₦226,831).",
        "Count the values above it: =COUNTIF(tOrders[total_price],\">\"&fence) with the fence formula after the &.",
        "Lower fence = Q1 − 1.5 × IQR; values below it are low outliers.",
        "Look at the outliers before removing anything: here they are big electronics orders, the core of the business."],
        L(("UF", ov), ("NUP", ov), ("UF", sal), ("UF", los), ("NUP", los), ("UF", rr), ("NUP", rr), ("UF", bill), ("NUP", bill),
          ("LF", fs), ("NLO", fs))
        + [("the share of all order value that comes from orders above the upper fence",
            '=SUMIF(tOrders[total_price],">"&(QUARTILE.INC(tOrders[total_price],3)+1.5*(QUARTILE.INC(tOrders[total_price],3)'
            '-QUARTILE.INC(tOrders[total_price],1))),tOrders[total_price])/SUM(tOrders[total_price])',
            float(o[o > fence].sum() / o.sum()), "pct")])
    m.yn("The orders above the fence carry most of the money. Should you delete them as errors?", "No",
         "They are real, large orders: report them, do not remove them.")

    slide(m, "4.1.10")
    run(m, "Turn on the ToolPak, run Descriptive Statistics, check two rows", [
        "File › Options › Add-ins › Manage: Excel Add-ins › Go › tick Analysis ToolPak › OK.",
        "Data › Data Analysis › Descriptive Statistics › Input Range: Data_Students column J (Final_Score) with its header; tick "
        "Labels in first row and Summary statistics › Output Range: a blank cell › OK.",
        "Check two rows of the output with live formulas: Sum and Count (worked example).",
        "The ToolPak pastes values: after any data change, run it again; the formulas update by themselves."],
        L(("SUM", fs), ("COUNT", sh), ("SUM", los), ("SUM", ni), ("SUM", qty), ("COUNT", bill), ("SUM", inp), ("SUM", gr),
          ("COUNT", inp), ("SUM", tut)), n=8)
    m.do([("Run Descriptive Statistics on Data_Salary column K (Annual_Salary_NGN) with Labels ticked.",
           "Mean 11,344,180, Median 11,000,000, Mode 12,000,000, Count 1,781."),
          ("Change one salary on Data_Salary, then look at the ToolPak table and at the worked example's formulas.",
           "The ToolPak numbers stay the same (pasted values); the formulas change at once. Press Ctrl+Z to undo.")],
         data="tSalary")
    m.tf("ToolPak output updates by itself when the data changes.", False, "It is pasted values: rerun the tool.")

    slide(m, "4.1.11")
    run(m, "Match each ToolPak row to a function", [
        "In the ToolPak table, Standard Error = Standard Deviation ÷ √Count.",
        "Rebuild it live: =STDEV.S(tSalary[Annual_Salary_NGN])/SQRT(COUNT(tSalary[Annual_Salary_NGN])) = ₦121,717.",
        "SQRT is the square root. The standard error shrinks as the count grows: it is the uncertainty of the mean.",
        "Do the same for another column by changing the table[column] in all three places."],
        L(("SE", sal), ("SE", fs), ("SE", los), ("SE", ov), ("SE", rr), ("SE", bill), ("SE", sh), ("SE", att), ("SE", da)))
    m.mc("In the ToolPak output, 'Standard Error' is ...", ["the uncertainty of the mean", "the spread of the data",
                                                             "the largest error in the data", "the variance"], "A",
         "Report the SD for the spread of the data.")

    slide(m, "4.1.12")
    run(m, "Round to the precision a reader needs", [
        "=ROUND(AVERAGE(tOrders[total_price]),-2) rounds the mean to the nearest ₦100: ₦126,800.",
        "A negative second argument rounds to the left of the decimal point: -3 = nearest ₦1,000, -5 = nearest ₦100,000.",
        "Check the honest wording: the share of orders below the median is 50% by definition.",
        "Write centre + spread + count in one sentence, with the rounded figures."],
        [("the mean order value to the nearest ₦100", "=ROUND(AVERAGE(tOrders[total_price]),-2)", round(o.mean(), -2), N),
         ("the share of orders below the median order value", '=COUNTIF(tOrders[total_price],"<"&MEDIAN(tOrders[total_price]))'
          '/COUNT(tOrders[total_price])', float((o < o.median()).mean()), "pct"),
         ("the mean salary to the nearest ₦100,000", "=ROUND(AVERAGE(tSalary[Annual_Salary_NGN]),-5)", round(x.mean(), -5), N),
         ("the mean hospital bill to the nearest ₦1,000", "=ROUND(AVERAGE(tLOS[Bill_Amount_NGN]),-3)", round(ser(bill).mean(), -3), N),
         ("the mean room rate to the nearest ₦100", "=ROUND(AVERAGE(tHotel[Room_Rate_NGN]),-2)", round(ser(rr).mean(), -2), N),
         ("the mean store sales per line to the nearest ₦1,000", "=ROUND(AVERAGE(tDash25[Sales]),-3)", round(ser(ds).mean(), -3), N),
         ("the median hospital bill to the nearest ₦1,000", "=ROUND(MEDIAN(tLOS[Bill_Amount_NGN]),-3)",
          round(ser(bill).median(), -3), N),
         ("the mean final exam score to 1 decimal", "=ROUND(AVERAGE(tStudents[Final_Score]),1)", round(ser(fs).mean(), 1), "dec1"),
         ("the mean length of stay to 1 decimal", "=ROUND(AVERAGE(tLOS[LOS_Days]),1)", round(ser(los).mean(), 1), "dec1"),
         ("the mean reservation value to the nearest ₦1,000", "=ROUND(AVERAGE(tHotel[Reservation_Value_NGN]),-3)",
          round(ser(rv).mean(), -3), N)])
    m.mc("Which sentence reports order values honestly?",
         ["The average order is ₦126,792.15.", "Half of 11,000 orders are under ₦29,300; a few large orders lift the mean to ₦126,800.",
          "Orders are big.", "The mode order is the best summary."], "B", "Count, the right centre, and why the mean differs.")


# ======================================================================================================== 4.2
def _bin(t, c, lo, hi):
    crit = []
    if lo is not None:
        crit.append((c, ">=", lo))
    if hi is not None:
        crit.append((c, "<=", hi))
    if len(crit) == 1:
        f, v = X("COUNTIF", t, crit)
    else:
        f, v = X("COUNTIFS", t, crit)
    return f, v


def m42(m, k):
    sc = ser(fs)
    x = ser(sal)

    slide(m, "4.2.1")
    items = []
    for lo, hi, txt in [(65, 69, "how many students scored 65 to 69"), (60, 64, "how many students scored 60 to 64"),
                        (None, 54, "how many students scored 54 or less"), (55, 59, "how many students scored 55 to 59"),
                        (70, 74, "how many students scored 70 to 74"), (75, 79, "how many students scored 75 to 79"),
                        (80, None, "how many students scored 80 or more")]:
        f, v = _bin("tStudents", "Final_Score", lo, hi)
        items.append((txt, f, v, "int"))
    for lo, hi, txt in [(1, 2, "how many 2023 admissions stayed 1 to 2 days"), (3, 5, "how many admissions stayed 3 to 5 days"),
                        (6, 10, "how many admissions stayed 6 to 10 days")]:
        f, v = _bin("tLOS", "LOS_Days", lo, hi)
        items.append((txt, f, v, "int"))
    run(m, "Count how often each range of values occurs", [
        "Decide the bins: exam scores in 5-point ranges (55-59, 60-64 ...).",
        "Count one bin with two conditions: =COUNTIFS(tStudents[Final_Score],\">=65\",tStudents[Final_Score],\"<=69\").",
        "Change the two limits for the next bin; open-ended bins need only one condition (COUNTIF).",
        "Divide each count by 5,840 for the share: the shares should add up to 100%."], items, n=8)
    m.tf("Two columns can have the same mean but very different distributions.", True, "That is why we look at the shape.")

    slide(m, "4.2.2")
    mu, sd = sc.mean(), sc.std()
    NF = "=NORM.DIST({x},AVERAGE({r}),STDEV.S({r}),TRUE)"

    def nd(key, xv, txt):
        s = ser(key)
        return (txt, NF.format(x=xv, r=ref(key)), float(_norm.cdf(xv, s.mean(), s.std())), "pct")
    items = [it(None, fs, W(1)), nd(fs, 75, "the normal-curve share of exam scores below 75"), it(None, sal, W(1)),
             it(None, fs, W(2)), it(None, sal, W(2)), nd(fs, 80, "the normal-curve share of exam scores below 80"),
             nd(fs, 60, "the normal-curve share of exam scores below 60"),
             ("the actual share of exam scores of 75 or less", '=COUNTIF(tStudents[Final_Score],"<=75")/COUNT(tStudents[Final_Score])',
              float((sc <= 75).mean()), "pct"),
             nd(sal, 15000000, "the normal-curve share of salaries below ₦15,000,000"),
             it(None, los, W(1)), it(None, att, W(1))]
    run(m, "Test how close a column is to the normal curve", [
        "Share within 1 SD: COUNTIFS between AVERAGE − STDEV.S and AVERAGE + STDEV.S, divided by COUNT (worked example).",
        "Compare with the normal curve: 68.3% within 1 SD and 95.4% within 2 SD.",
        "NORM.DIST(x, mean, SD, TRUE) gives the share below x IF the data were normal.",
        "Compare that with the real share (COUNTIF ÷ COUNT): a big gap means the normal curve would mislead."], items)
    m.mc("In a normal distribution, about what share of values lies within 2 SD of the mean?", ["50%", "68%", "95%", "100%"], "C",
         "68-95-99.7 rule.")

    slide(m, "4.2.3")
    mx, mn = sc.max(), sc.min()
    nb = lambda w: int(math.ceil((mx - mn) / w))  # noqa: E731
    bins = pd.DataFrame({"Lower": list(range(40, 100, 5))})
    bins["Upper"] = bins.Lower + 4
    bins["Bin"] = bins.Lower.astype(str) + "-" + bins.Upper.astype(str)
    cnt = [int(((sc >= a) & (sc <= b)).sum()) for a, b in zip(bins.Lower, bins.Upper)]
    bins = bins[["Bin", "Lower", "Upper"]]
    tb = m.table(bins, "tBins", "Kingsway exam scores in 5-point bins (a histogram table)", fmts={"Lower": "int", "Upper": "int"},
                 calc={"Students": ('=COUNTIFS(tStudents[Final_Score],">="&[@Lower],tStudents[Final_Score],"<="&[@Upper])', "int",
                                    cnt)}, label="tBins: one row per 5-point bin, counted live from tStudents")
    m.chart("column", [{"name": "Students", "categories": tb.ref("Bin"), "values": tb.ref("Students"), "gap": 5}],
            "Most students score 60-74; few are below 55 or above 80", "Final score (5-point bins)", "Students", rows=15,
            size=(620, 260), legend=False)
    items = [("how many bins a width of 5 needs to cover every exam score",
              "=ROUNDUP((MAX(tStudents[Final_Score])-MIN(tStudents[Final_Score]))/5,0)", nb(5), "int"),
             ("how many students the tallest bin of tBins holds", "=MAX(tBins[Students])", max(cnt), "int"),
             ("how many bins a width of 2 needs", "=ROUNDUP((MAX(tStudents[Final_Score])-MIN(tStudents[Final_Score]))/2,0)", nb(2),
              "int"),
             ("how many bins a width of 20 needs", "=ROUNDUP((MAX(tStudents[Final_Score])-MIN(tStudents[Final_Score]))/20,0)",
              nb(20), "int"),
             ("how many bins a width of 10 needs", "=ROUNDUP((MAX(tStudents[Final_Score])-MIN(tStudents[Final_Score]))/10,0)",
              nb(10), "int"),
             ("how many students the smallest non-empty bin holds", '=MINIFS(tBins[Students],tBins[Students],">0")',
              min(c for c in cnt if c > 0), "int"),
             ("the total count in tBins (it must equal the number of students)", "=SUM(tBins[Students])", sum(cnt), "int"),
             ("how many bins of tBins are empty", "=COUNTIF(tBins[Students],0)", sum(1 for c in cnt if c == 0), "int"),
             ("how many bins a width of 5 needs for weekly study hours",
              "=ROUNDUP((MAX(tStudents[Study_Hours_Wk])-MIN(tStudents[Study_Hours_Wk]))/5,0)",
              int(math.ceil((ser(sh).max() - ser(sh).min()) / 5)), "int"),
             ("how many bins a width of 2 needs for length of stay", "=ROUNDUP((MAX(tLOS[LOS_Days])-MIN(tLOS[LOS_Days]))/2,0)",
              int(math.ceil((ser(los).max() - ser(los).min()) / 2)), "int")]
    run(m, "Choose a bin width and check the histogram table", [
        "Bins needed = (largest − smallest) ÷ bin width, rounded up: ROUNDUP(...,0).",
        "tBins above counts each 5-point bin live with COUNTIFS; the column chart is the histogram (gap set small).",
        "Insert › Statistic Chart › Histogram does the same in one click: Format Axis › Bin width 5.",
        "Try width 2 (spiky noise) and width 20 (shape hidden) before choosing."], items)
    m.do([("Select tStudents[Final_Score] › Insert › Insert Statistic Chart › Histogram › Format Axis › Bin width 5.",
           "13 columns peaking at 65-69, like the tBins chart above."),
          ("Change the bin width to 20.", "Only 3 wide blocks: the shape is hidden.")], data="tStudents")

    slide(m, "4.2.4")
    cs = CR.Cum_Share.values
    nrev = CR.Net_Revenue.values
    n = len(CR)
    k80 = int((cs < 0.8).sum()) + 1

    def need(p):
        return int((cs < p).sum()) + 1

    def topn(nn):
        return float(nrev[:nn].sum() / nrev.sum())
    t20 = int(round(0.2 * n))
    items = [("how many customers make up 80% of net revenue", '=COUNTIF(tCustRev[Cum_Share],"<0.8")+1', k80, "int"),
             ("the share of revenue from the top 20% of customers",
              '=SUMIF(tCustRev[Rank],"<="&ROUND(0.2*COUNT(tCustRev[Rank]),0),tCustRev[Net_Revenue])/SUM(tCustRev[Net_Revenue])',
              topn(t20), "pct"),
             ("how many customers make up 50% of net revenue", '=COUNTIF(tCustRev[Cum_Share],"<0.5")+1', need(.5), "int"),
             ("how many customers make up 90% of net revenue", '=COUNTIF(tCustRev[Cum_Share],"<0.9")+1', need(.9), "int"),
             ("the share of revenue from the top 10% of customers",
              '=SUMIF(tCustRev[Rank],"<="&ROUND(0.1*COUNT(tCustRev[Rank]),0),tCustRev[Net_Revenue])/SUM(tCustRev[Net_Revenue])',
              topn(int(round(0.1 * n))), "pct"),
             ("the share of revenue from the top 100 customers",
              '=SUMIF(tCustRev[Rank],"<=100",tCustRev[Net_Revenue])/SUM(tCustRev[Net_Revenue])', topn(100), "pct"),
             ("the share of buyers needed for 80% of revenue", '=(COUNTIF(tCustRev[Cum_Share],"<0.8")+1)/COUNT(tCustRev[Rank])',
              k80 / n, "pct"),
             ("how many customers make up 95% of net revenue", '=COUNTIF(tCustRev[Cum_Share],"<0.95")+1', need(.95), "int"),
             ("the share of revenue from the top 1,000 customers",
              '=SUMIF(tCustRev[Rank],"<=1000",tCustRev[Net_Revenue])/SUM(tCustRev[Net_Revenue])', topn(1000), "pct"),
             ("the share of FY2025 store sales made by Lagos - Ikeja alone",
              '=SUMIF(tDash25[Store_Name],"Lagos - Ikeja",tDash25[Sales])/SUM(tDash25[Sales])',
              float(TB["tDash25"].query("Store_Name=='Lagos - Ikeja'").Sales.sum() / TB["tDash25"].Sales.sum()), "pct")]
    run(m, "Build the Pareto numbers from a ranked table", [
        "tCustRev is already sorted largest first with a running total (Cum_Revenue) and running share (Cum_Share).",
        "Customers for 80%: count the rows whose running share is still below 80%, then add 1 (the row that crosses 80%).",
        "Revenue from the top 20%: SUMIF on Rank ≤ 20% of the buyers, divided by the total.",
        "Report the split the data shows (here 80/37), not a textbook 80/20."], items)
    m.mc("Pareto analysis asks ...", ["which few items make up most of the total", "what the average is",
                                      "which value is most common", "whether sales are rising"], "A", "Sort largest first, add a running share.")

    slide(m, "4.2.5")
    q1, q2, q3 = q(x, .25), q(x, .5), q(x, .75)
    Q = "QUARTILE.INC(tSalary[Annual_Salary_NGN],{k})"
    R = "tSalary[Annual_Salary_NGN]"
    items = [("the percentile rank of a ₦11,000,000 salary", f"=PERCENTRANK.INC({R},11000000)", prank(x, 11000000), "pct"),
             ("how many respondents are in band 2 (above Q1, up to the median)",
              f'=COUNTIFS({R},">"&{Q.format(k=1)},{R},"<="&{Q.format(k=2)})', int(((x > q1) & (x <= q2)).sum()), "int"),
             ("how many are in band 1 (Q1 or less)", f'=COUNTIF({R},"<="&{Q.format(k=1)})', int((x <= q1).sum()), "int"),
             ("how many are in band 3 (above the median, up to Q3)", f'=COUNTIFS({R},">"&{Q.format(k=2)},{R},"<="&{Q.format(k=3)})',
              int(((x > q2) & (x <= q3)).sum()), "int"),
             ("how many are in band 4 (above Q3)", f'=COUNTIF({R},">"&{Q.format(k=3)})', int((x > q3).sum()), "int"),
             ("the percentile rank of a ₦16,000,000 salary", f"=PERCENTRANK.INC({R},16000000)", prank(x, 16000000), "pct"),
             ("the percentile rank of an exam score of 75", "=PERCENTRANK.INC(tStudents[Final_Score],75)", prank(sc, 75), "pct"),
             ("the percentile rank of a 10-day stay", "=PERCENTRANK.INC(tLOS[LOS_Days],10)", prank(ser(los), 10), "pct"),
             ("the percentile rank of an exam score of 60", "=PERCENTRANK.INC(tStudents[Final_Score],60)", prank(sc, 60), "pct"),
             ("the percentile rank of 20 weekly study hours", "=PERCENTRANK.INC(tStudents[Study_Hours_Wk],20)", prank(ser(sh), 20),
              "pct")]
    run(m, "Rank one value and band a column by quartiles", [
        "=PERCENTRANK.INC(tSalary[Annual_Salary_NGN],11000000): the share of salaries below ₦11m.",
        "Band edges are the quartiles: QUARTILE.INC(...,1), (...,2) and (...,3).",
        "Count each band with COUNTIFS between two edges, written as \">\"&edge and \"<=\"&edge.",
        "Bands are uneven when many people share a value (₦7m, ₦16m): count, never assume 25%."], items)
    m.tf("Every quartile band always holds exactly 25% of the rows.", False, "Ties at the edges make bands uneven.")

    slide(m, "4.2.6")
    sb = ST.set_index("Store_Name").Sales_2025.astype(float)
    smu, ssd = sb.mean(), sb.std()
    ZS = "=STANDARDIZE(SUMIF(tStoreBench[Store_Name],\"{s}\",tStoreBench[Sales_2025]),AVERAGE(tStoreBench[Sales_2025]),STDEV.S(tStoreBench[Sales_2025]))"
    items = [(f"the z-score of {s}'s 2025 sales among the 12 stores (2 decimals)", ZS.format(s=s), float((sb[s] - smu) / ssd), "dec2")
             for s in ["Lagos - Ikeja"]]
    items.append(("the z-score of an exam score of 80 (2 decimals)",
                  "=STANDARDIZE(80,AVERAGE(tStudents[Final_Score]),STDEV.S(tStudents[Final_Score]))", float((80 - sc.mean()) / sc.std()),
                  "dec2"))
    for s in ["Port Harcourt - GRA", "Owerri - New Owerri", "Abuja - Wuse", "Jos - Rayfield", "Ibadan - Ring Road"]:
        items.append((f"the z-score of {s}'s 2025 sales among the 12 stores (2 decimals)", ZS.format(s=s),
                      float((sb[s] - smu) / ssd), "dec2"))
    items += [("the z-score of an exam score of 50 (2 decimals)",
               "=STANDARDIZE(50,AVERAGE(tStudents[Final_Score]),STDEV.S(tStudents[Final_Score]))", float((50 - sc.mean()) / sc.std()),
               "dec2"),
              ("the z-score of a ₦20,000,000 salary (2 decimals)",
               "=STANDARDIZE(20000000,AVERAGE(tSalary[Annual_Salary_NGN]),STDEV.S(tSalary[Annual_Salary_NGN]))",
               float((20e6 - x.mean()) / x.std()), "dec2"),
              ("the z-score of a 12-day stay (2 decimals)", "=STANDARDIZE(12,AVERAGE(tLOS[LOS_Days]),STDEV.S(tLOS[LOS_Days]))",
               float((12 - ser(los).mean()) / ser(los).std()), "dec2")]
    run(m, "Put values on one scale with z-scores", [
        "z = (value − mean) ÷ SD. Excel: =STANDARDIZE(value, AVERAGE(range), STDEV.S(range)).",
        "For one store, fetch its sales with SUMIF on tStoreBench, then standardise against all 12 stores.",
        "Positive z = above the average store; +2 or more is unusual.",
        "Change the store name (or the value) and keep the rest of the formula."], items)
    m.mc("A store has z = −0.91. It is ...", ["a little below the average store", "far above average", "exactly average",
                                              "an error"], "A", "Less than 1 SD below the mean.")

    slide(m, "4.2.7")
    run(m, "Let the shape choose the summary", [
        "Test the shape: mean ÷ median. Close to 1 = symmetric; well above 1.2 = right-skewed.",
        "Symmetric: report mean and SD. Skewed: report median, IQR and percentiles.",
        "Few items carry the total: a Pareto table. Different units: CV or z-scores.",
        "Work out the ratio for each column (worked example) and pick the summary."],
        L(("RATIO", sal), ("RATIO", nr), ("RATIO", fs), ("RATIO", rr), ("RATIO", ds), ("RATIO", rv), ("RATIO", sh), ("RATIO", inp),
          ("RATIO", yx), ("RATIO", da)))
    m.pick("Salary: mean ÷ median = 1.03. Which summary fits?", ["Mean and SD", "Median and IQR", "Pareto table"], "Mean and SD",
           "Roughly symmetric.")
    m.pick("Net revenue per buyer: mean ÷ median far above 1.2. Which summary fits?", ["Mean and SD", "Median and IQR",
                                                                                     "Mode only"], "Median and IQR",
           "Heavily skewed.")
