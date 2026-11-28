"""Week 4 tutor sections, modules 4.1 - 4.4 (edition 3.5): descriptive statistics, distributions, correlation and simple regression.

Every result is a live formula on the Data_ tables; cached values are worked out here with Excel's definitions (QUARTILE.INC
= linear interpolation, STDEV.S with the sample correction), and verify_xlsx.py recomputes them independently.
Charts: a histogram of exam scores, the Pareto curve, store z-scores, two scatterplots (one with a trendline) and the average miss by band.
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd
from scipy import stats

from tutor import module_sheet as ModuleSheet
from t4common import N, f, tp

S_ = "tSalary[Annual_Salary_NGN]"
O_ = "tOrders[total_price]"
E_ = "tStudents[Final_Score]"
L_ = "tLOS[LOS_Days]"


def q(s, k):
    return float(np.percentile(s, k * 25))


def pc(s, p):
    return float(np.percentile(s, p * 100))


def sd(s):
    return float(pd.Series(s).std(ddof=1))


def mode1(s):
    """MODE.SNGL: ties go to the value that appears first."""
    s = list(s)
    c = pd.Series(s).value_counts()
    top = c.max()
    return next(v for v in s if c[v] == top)


def dref(sheet, df, col):
    """Chart reference to one column of a Data_ table that starts in A1."""
    j = list(df.columns).index(col)
    return [sheet, 1, j, len(df), j]


def prank(arr, x, sig=3):
    v = sorted(arr)
    r = sum(1 for a in v if a < x)
    fct = 10 ** sig
    return math.floor(r / (len(v) - 1) * fct) / fct


def build(b, D):
    m41(b, D)
    m42(b, D)
    m43(b, D)
    m44(b, D)


# =====================================================================================================
def m41(b, D):
    S, O, CV, L = D.S.Annual_Salary_NGN, D.O.total_price, D.CV.Final_Score, D.LOS.LOS_Days
    m = ModuleSheet(b, "4.1 Descriptive Stats", "4.1  Descriptive Statistics",
                    "Tutor walk-through after Module 4.1: centre, spread and shape, worked live on four real columns", "4.1.1 - 4.1.12")
    m.dataset([("tSalary", "Sheet Data_Salary (A1)", f"{len(S):,} salary survey respondents: Annual_Salary_NGN is the main example."),
               ("tOrders", "Sheet Data_Orders (A1)", f"{len(O):,} SuperMart Online order lines: total_price is the skewed example."),
               ("tStudents", "Sheet Data_Students (A1)", f"{len(CV):,} Kingsway students: Final_Score."),
               ("tLOS", "Sheet Data_LOS (A1)", f"{len(L):,} Mercyland 2023 admissions: LOS_Days (length of stay).")])

    tp(m, "4.1.1",
       [("Count (size)", f"=COUNT({S_})", len(S), "int", "How many values the summary describes."),
        ("Median (centre)", f"=MEDIAN({S_})", f(S.median()), N, "Half earn less, half more."),
        ("Q1 (spread: bottom of the middle 50%)", f"=QUARTILE.INC({S_},1)", q(S, 1), N, ""),
        ("Q3 (spread: top of the middle 50%)", f"=QUARTILE.INC({S_},3)", q(S, 3), N, ""),
        ("Mean ÷ median (shape)", f"=AVERAGE({S_})/MEDIAN({S_})", f(S.mean() / S.median()), "dec2", "Near 1: balanced, no long tail.")],
       [("n", "How many exam scores are in tStudents?", f"=COUNT({E_})", len(CV), "int", "Count of exam scores"),
        ("n", "What is the median exam score?", f"=MEDIAN({E_})", f(CV.median()), "dec1", "Median exam score")],
       steps=["Pick one numeric column.", "Report one number for each family: size, centre, spread and shape.",
              "Use the median and quartiles when a few very large values pull the mean up (4.1.3)."])

    big10 = sorted(O, reverse=True)[9]
    trim = (O.sum() - O[O >= big10].sum()) / (len(O) - (O >= big10).sum())
    tp(m, "4.1.2",
       [("Mean salary", f"=AVERAGE({S_})", f(S.mean()), N, "Close to the median: salaries are balanced."),
        ("Mean order value", f"=AVERAGE({O_})", f(O.mean()), N, "Far above the median order (4.1.3)."),
        ("Mean without the 10 largest orders", f'=(SUM({O_})-SUMIF({O_},">="&LARGE({O_},10)))/(COUNT({O_})-COUNTIF({O_},">="&LARGE({O_},10)))',
         f(trim), N, "Ten orders out of 11,000 move the mean.")],
       [("n", "What is the mean exam score? (1 decimal)", f"=AVERAGE({E_})", f(CV.mean()), "dec1", "Mean exam score"),
        ("n", "What is the mean length of stay in 2023? (2 decimals)", f"=AVERAGE({L_})", f(L.mean()), "dec2", "Mean length of stay")],
       steps=["Type =AVERAGE( and select the column (a structured reference such as tSalary[Annual_Salary_NGN]).",
              "Compare it with the median: a big gap means outliers or a long tail."])

    tp(m, "4.1.3",
       [("Median order (typical order)", f"=MEDIAN({O_})", f(O.median()), N, "Half of all orders are smaller."),
        ("Mean order", f"=AVERAGE({O_})", f(O.mean()), N, ""),
        ("Mean ÷ median", f"=AVERAGE({O_})/MEDIAN({O_})", f(O.mean() / O.median()), "dec2", "Above about 1.2: report the median.")],
       [("n", "What is the median length of stay in 2023 (days)?", f"=MEDIAN({L_})", f(L.median()), "dec1", "Median length of stay"),
        ("n", "What is the median salary?", f"=MEDIAN({S_})", f(S.median()), N, "Median salary")])

    ms, mq, ml = mode1(S), mode1(D.O.quantity), mode1(L)
    tp(m, "4.1.4",
       [("Most common salary", f"=MODE.SNGL({S_})", f(ms), N, "MODE.SNGL returns one value."),
        ("Respondents on that salary", f"=COUNTIF({S_},MODE.SNGL({S_}))", int((S == ms).sum()), "int", ""),
        ("Respondents at Senior level (the modal level)", '=COUNTIF(tSalary[Seniority],"Senior")', int((D.S.Seniority == "Senior").sum()), "int",
         "For text, count each level; the largest count is the mode."),
        ("Most common order quantity", "=MODE.SNGL(tOrders[quantity])", int(mq), "int", "")],
       [("n", "What is the most common length of stay in 2023 (days)?", f"=MODE.SNGL({L_})", int(ml), "int", "Modal length of stay"),
        ("n", "How many 2023 admissions had exactly that length of stay?", f"=COUNTIF({L_},MODE.SNGL({L_}))", int((L == ml).sum()), "int",
         "Admissions at the mode")])

    tp(m, "4.1.5",
       [("Minimum", f"=MIN({S_})", f(S.min()), N, ""), ("Maximum", f"=MAX({S_})", f(S.max()), N, ""),
        ("Range", f"=MAX({S_})-MIN({S_})", f(S.max() - S.min()), N, "Uses only the two extremes."),
        ("IQR (Q3 - Q1)", f"=QUARTILE.INC({S_},3)-QUARTILE.INC({S_},1)", q(S, 3) - q(S, 1), N, "The middle 50%: not moved by outliers.")],
       [("n", "What is the IQR of exam scores?", f"=QUARTILE.INC({E_},3)-QUARTILE.INC({E_},1)", q(CV, 3) - q(CV, 1), "dec1", "IQR of exam scores"),
        ("n", "What is the range of length of stay in 2023 (days)?", f"=MAX({L_})-MIN({L_})", int(L.max() - L.min()), "int", "Range of stay")])

    tp(m, "4.1.6",
       [("Variance (sample)", f"=VAR.S({S_})", f(pd.Series(S).var(ddof=1)), N, "In squared naira: hard to read."),
        ("Standard deviation (sample)", f"=STDEV.S({S_})", sd(S), N, "Typical distance from the mean, in naira.")],
       [("n", "What is the standard deviation of exam scores? (2 decimals)", f"=STDEV.S({E_})", sd(CV), "dec2", "SD of exam scores"),
        ("n", "What is the standard deviation of length of stay? (2 decimals)", f"=STDEV.S({L_})", sd(L), "dec2", "SD of length of stay")],
       note="STDEV.S treats the data as a sample (divides by n - 1); STDEV.P divides by n. With thousands of rows the difference is tiny.")

    tp(m, "4.1.7",
       [("CV of order value", f"=STDEV.S({O_})/AVERAGE({O_})", sd(O) / O.mean(), "pct", "Varies most."),
        ("CV of exam score", f"=STDEV.S({E_})/AVERAGE({E_})", sd(CV) / CV.mean(), "pct", "Varies least.")],
       [("n", "What is the coefficient of variation of salary? (as a %)", f"=STDEV.S({S_})/AVERAGE({S_})", sd(S) / S.mean(), "pct", "CV of salary"),
        ("n", "What is the coefficient of variation of length of stay?", f"=STDEV.S({L_})/AVERAGE({L_})", sd(L) / L.mean(), "pct", "CV of stay")])



    tp(m, "4.1.8",
       [("P10", f"=PERCENTILE.INC({S_},0.1)", pc(S, .1), N, "10% earn less."), ("P50 (the median)", f"=PERCENTILE.INC({S_},0.5)", pc(S, .5), N, ""),
        ("P90", f"=PERCENTILE.INC({S_},0.9)", pc(S, .9), N, "The top 10% start here.")],
       [("n", "What is the 90th percentile order value?", f"=PERCENTILE.INC({O_},0.9)", pc(O, .9), N, "P90 order value"),
        ("n", "What is the 25th percentile exam score?", f"=PERCENTILE.INC({E_},0.25)", pc(CV, .25), "dec1", "P25 exam score")])

    q1, q3 = q(O, 1), q(O, 3)
    fence = q3 + 1.5 * (q3 - q1)
    lq1, lq3 = q(L, 1), q(L, 3)
    lf = lq3 + 1.5 * (lq3 - lq1)
    fx_f = f"(QUARTILE.INC({O_},3)+1.5*(QUARTILE.INC({O_},3)-QUARTILE.INC({O_},1)))"
    tp(m, "4.1.9",
       [("Q1", f"=QUARTILE.INC({O_},1)", q1, N, ""), ("Q3", f"=QUARTILE.INC({O_},3)", q3, N, ""),
        ("Upper fence = Q3 + 1.5 x IQR", f"={fx_f}", fence, N, "Values above are outliers by this rule."),
        ("Orders above the fence", f'=COUNTIF({O_},">"&{fx_f})', int((O > fence).sum()), "int", ""),
        ("Their share of order value", f'=SUMIF({O_},">"&{fx_f})/SUM({O_})', f(O[O > fence].sum() / O.sum()), "pct",
         "Outliers here are real big orders: investigate, do not delete.")],
       [("n", "What is the upper fence for length of stay (days)?", f"=QUARTILE.INC({L_},3)+1.5*(QUARTILE.INC({L_},3)-QUARTILE.INC({L_},1))", lf,
         "dec1", "Upper fence for stay"),
        ("n", "How many 2023 admissions stayed longer than that fence?",
         f'=COUNTIF({L_},">"&(QUARTILE.INC({L_},3)+1.5*(QUARTILE.INC({L_},3)-QUARTILE.INC({L_},1))))', int((L > lf).sum()), "int", "Long-stay outliers")],
       steps=["Work out Q1 and Q3 with QUARTILE.INC.", "IQR = Q3 - Q1; fences = Q1 - 1.5 x IQR and Q3 + 1.5 x IQR.",
              "Count and inspect the values outside the fences before deciding what to do."])

    tp(m, "4.1.10", None, [],
       steps=True,
       do=[("Turn on the Analysis ToolPak (File › Options › Add-ins › Manage Excel Add-ins › Go › tick Analysis ToolPak).",
            "Data › Data Analysis appears at the right of the Data tab."),
           ("Open Data › Data Analysis and scroll the list of tools.", "Descriptive Statistics, Histogram, Correlation and Regression are listed.")])

    se = sd(S) / math.sqrt(len(S))
    tp(m, "4.1.11",
       [("Standard error = STDEV.S / SQRT(COUNT)", f"=STDEV.S({S_})/SQRT(COUNT({S_}))", se, N, "How precisely the mean is known."),
        ("Confidence level (95%) = CONFIDENCE.T", f"=CONFIDENCE.T(0.05,STDEV.S({S_}),COUNT({S_}))",
         f(stats.t.ppf(.975, len(S) - 1) * se), N, "The mean is within this of the true mean, 95% of the time.")],
       [("n", "What is the standard error of the mean exam score? (3 decimals)", f"=STDEV.S({E_})/SQRT(COUNT({E_}))", sd(CV) / math.sqrt(len(CV)), "dec3",
         "Standard error of exam mean", 0.0006)],
       do=[("Data › Data Analysis › Descriptive Statistics. Input range: Data_Salary column K with its header; tick Labels in first row, "
            "Summary statistics and Confidence Level (95%). Output to a new sheet.",
            "Mean, Standard Error, Median, Mode, Standard Deviation, Range and Count match the worked solutions in 4.1.2 - 4.1.11 "
            "(ignore the Kurtosis and Skewness rows: they are not part of this course).")])

    tp(m, "4.1.12",
       [("Median order", f"=MEDIAN({O_})", f(O.median()), N, "The typical customer."),
        ("Orders above the outlier fence", f'=COUNTIF({O_},">"&{fx_f})', int((O > fence).sum()), "int", "What lifts the mean."),
        ("Mean order", f"=AVERAGE({O_})", f(O.mean()), N, "Report it only with the median beside it.")],
       [("o", "Rewrite 'The average stay at Mercyland is 5 days' honestly, using the median, IQR and the long-stay outliers from 4.1.9.",
         f"Half of the {len(L):,} admissions in 2023 stayed {L.median():.0f} days or less (IQR {lq1:.0f} to {lq3:.0f} days); "
         f"{int((L > lf).sum())} long stays lift the mean to {L.mean():.1f} days.")])
    m.finish()


# =====================================================================================================
def m42(b, D):
    CV = D.CV.Final_Score
    S = D.S.Annual_Salary_NGN
    m = ModuleSheet(b, "4.2 Distributions & Z", "4.2  Distribution Analysis",
                    "Tutor walk-through after Module 4.2: histograms, the normal curve, Pareto, percentile bands and z-scores",
                    "4.2.1 - 4.2.7")
    m.dataset([("tStudents", "Sheet Data_Students (A1)", "Kingsway exam scores: the histogram and normal-curve examples."),
               ("tCustRev", "Sheet Data_CustRev (A1)", f"{len(D.CR):,} SuperMart Online buyers, net revenue largest first: the Pareto example."),
               ("tSalary", "Sheet Data_Salary (A1)", "Salary: percentile bands."),
               ("tDash25 / tStoreBench", "Sheets Data_Dash25, Data_StoreBench (A1)", "FY2025 store sales, profit and targets: z-scores."),
               ("tBins, tStoreZ", "On this sheet", "Histogram bins and the store z-score table: every cell is a formula.")])
    lo = [0] + list(range(55, 100, 5))
    hi = [54] + list(range(59, 100, 5))
    hi[-1] = 100
    labels = ["Below 55"] + [f"{a}-{b_}" for a, b_ in zip(lo[1:], hi[1:])]
    labels[-1] = "95-100"
    cnt = [int(((CV >= a) & (CV <= b_)).sum()) for a, b_ in zip(lo, hi)]
    T = {}

    def bins(mm):
        df = pd.DataFrame({"Bin": labels, "Lower": lo, "Upper": hi})
        calc = {"Students": ("=COUNTIFS(tStudents[Final_Score],\">=\"&[@Lower],tStudents[Final_Score],\"<=\"&[@Upper])", "int", cnt),
                "Share": ("=[@Students]/COUNT(tStudents[Final_Score])", "pct", [c / len(CV) for c in cnt])}
        mm.h("tBins: exam scores in 5-point bins (the histogram's source)")
        T["b"] = mm.s.table(df, "tBins", fmts={"Lower": "int", "Upper": "int"}, calc=calc, widths={"Bin": 10, "Students": 10, "Share": 9})
        mm.s.r += 1
        mm.s.chart("column", [{"name": "Students", "categories": T["b"].ref("Bin"), "values": T["b"].ref("Students"), "gap": 10}],
                   f"Exam scores peak at {labels[int(np.argmax(cnt))]}, with tails on both sides", "Final score", "Students", legend=False,
                   rows=16, size=(640, 290))

    pk = int(np.argmax(cnt))
    tp(m, "4.2.1",
       [("Students in the peak bin", "=MAX(tBins[Students])", max(cnt), "int", ""),
        ("Peak bin", "=INDEX(tBins[Bin],MATCH(MAX(tBins[Students]),tBins[Students],0))", labels[pk], "gen", "The most common range of scores."),
        ("Bins add up to every student", "=SUM(tBins[Students])", len(CV), "int", "Check: equals COUNT(tStudents[Final_Score]).")],
       [("n", "How many students scored 70-74?", '=COUNTIFS(tStudents[Final_Score],">=70",tStudents[Final_Score],"<=74")', int(((CV >= 70) & (CV <= 74)).sum()), "int",
         "Students scoring 70-74"),
        ("n", "What share of students scored below 55?", '=COUNTIF(tStudents[Final_Score],"<55")/COUNT(tStudents[Final_Score])', f((CV < 55).mean()), "pct",
         "Share below 55")],
       steps=["List the bins with a lower and an upper limit.", "COUNTIFS between the limits gives each bin's count.",
              "Plot the counts as columns with no gaps: that is a histogram."], extra=bins)

    mu, s_ = CV.mean(), sd(CV)
    w1 = ((CV >= mu - s_) & (CV <= mu + s_)).mean()
    w2 = ((CV >= mu - 2 * s_) & (CV <= mu + 2 * s_)).mean()
    sw1 = ((S >= S.mean() - sd(S)) & (S <= S.mean() + sd(S))).mean()
    W1 = f'=COUNTIFS({E_},">="&(AVERAGE({E_})-STDEV.S({E_})),{E_},"<="&(AVERAGE({E_})+STDEV.S({E_})))/COUNT({E_})'
    tp(m, "4.2.2",
       [("Exam scores within 1 SD of the mean", W1, f(w1), "pct", "A normal curve has 68.3%."),
        ("Chance of a score at or below 75, if normal", f"=NORM.DIST(75,AVERAGE({E_}),STDEV.S({E_}),TRUE)", f(stats.norm.cdf(75, mu, s_)), "pct",
         "Compare: actual share at or below 75 is below."),
        ("Actual share at or below 75", f'=COUNTIF({E_},"<=75")/COUNT({E_})', f((CV <= 75).mean()), "pct", "")],
       [("n", "What share of exam scores lie within 2 SD of the mean?", W1.replace("STDEV.S", "2*STDEV.S"), f(w2), "pct", "Within 2 SD"),
        ("n", "What share of salaries lie within 1 SD of the mean salary?",
         f'=COUNTIFS({S_},">="&(AVERAGE({S_})-STDEV.S({S_})),{S_},"<="&(AVERAGE({S_})+STDEV.S({S_})))/COUNT({S_})', f(sw1), "pct", "Salary within 1 SD")],
       note="If far more or far fewer than 68% sit within 1 SD of the mean, the data is not close to a normal curve.")

    tp(m, "4.2.3",
       [("Lowest score", f"=MIN({E_})", int(CV.min()), "int", ""), ("Highest score", f"=MAX({E_})", int(CV.max()), "int", ""),
        ("Bins needed at width 5", f"=ROUNDUP((MAX({E_})-MIN({E_})+1)/5,0)", math.ceil((CV.max() - CV.min() + 1) / 5), "int", "About 10-15 bins usually shows the shape.")],
       [("n", "How many bins are needed at a width of 2 points?", f"=ROUNDUP((MAX({E_})-MIN({E_})+1)/2,0)", math.ceil((CV.max() - CV.min() + 1) / 2), "int",
         "Bins at width 2"),
        ("t", "In tBins, which bin holds the most students?", labels[pk], "=INDEX(tBins[Bin],MATCH(MAX(tBins[Students]),tBins[Students],0))", "Peak bin")],
       do=[("Select Data_Students column J (Final_Score). Insert › Insert Statistic Chart › Histogram. Then Format Axis › Bin width 5.",
            f"A histogram peaking at {labels[pk]}, like the chart under 4.2.1."),
           ("Change the bin width to 2, then 20.", "Width 2 looks spiky (noise); width 20 hides the shape in a few blocks.")])

    cr = D.CR
    k80 = int((cr.Cum_Share < 0.8).sum()) + 1
    top20 = round(0.2 * len(cr))

    def pareto(mm):
        mm.s.chart("line", [{"name": "Cumulative share of revenue", "categories": dref("Data_CustRev", cr, "Rank"),
                             "values": dref("Data_CustRev", cr, "Cum_Share")}],
                   f"{k80:,} of {len(cr):,} buyers ({k80 / len(cr):.0%}) bring 80% of net revenue", "Customers, largest first", "Cumulative share",
                   legend=False, y_fmt="0%", rows=15, size=(640, 270),
                   extra=lambda ch: ch.set_x_axis({"name": "Customers, largest first", "interval_unit": 400, "num_font": {"size": 8}}))

    tp(m, "4.2.4",
       [("Net revenue, all buyers", "=SUM(tCustRev[Net_Revenue])", f(cr.Net_Revenue.sum()), N, "Delivered + Completed."),
        ("Check against tOrders", '=SUMIFS(tOrders[total_price],tOrders[order_status],"Delivered")+SUMIFS(tOrders[total_price],tOrders[order_status],"Completed")',
         f(cr.Net_Revenue.sum()), N, "Must equal the line above."),
        ("Customers needed for 80% of revenue", '=COUNTIF(tCustRev[Cum_Share],"<0.8")+1', k80, "int", ""),
        ("Share of buyers that is", '=(COUNTIF(tCustRev[Cum_Share],"<0.8")+1)/COUNT(tCustRev[Rank])', k80 / len(cr), "pct", "Not 20%: the 80/20 rule is a rough guide.")],
       [("n", "What share of net revenue comes from the top 20% of buyers?",
         '=SUMIF(tCustRev[Rank],"<="&ROUND(0.2*COUNT(tCustRev[Rank]),0),tCustRev[Net_Revenue])/SUM(tCustRev[Net_Revenue])',
         f(cr.Net_Revenue[:top20].sum() / cr.Net_Revenue.sum()), "pct", "Top-20% share"),
        ("n", "How many buyers bring the first 50% of revenue?", '=COUNTIF(tCustRev[Cum_Share],"<0.5")+1', int((cr.Cum_Share < .5).sum()) + 1, "int",
         "Buyers for 50%")],
       steps=["Total each customer's net revenue (a PivotTable on tOrders, filtered to Delivered and Completed).",
              "Sort largest first and add a running total; divide by the grand total for the cumulative share.",
              "Count the customers until the cumulative share reaches 80%."], extra=pareto)

    q1s, q2s, q3s = q(S, 1), q(S, 2), q(S, 3)
    tp(m, "4.2.5",
       [("Percentile rank of ₦12,000,000", f"=PERCENTRANK.INC({S_},12000000)", prank(S, 12e6), "pct", "Share of respondents below ₦12m."),
        ("Band 1 (up to Q1)", f'=COUNTIF({S_},"<="&QUARTILE.INC({S_},1))', int((S <= q1s).sum()), "int", ""),
        ("Band 2 (Q1 to median)", f'=COUNTIFS({S_},">"&QUARTILE.INC({S_},1),{S_},"<="&QUARTILE.INC({S_},2))', int(((S > q1s) & (S <= q2s)).sum()), "int",
         "Bands are not exactly 25% when many people share a salary.")],
       [("n", "What is the percentile rank of an exam score of 75?", f"=PERCENTRANK.INC({E_},75)", prank(CV, 75), "pct", "Percentile rank of 75"),
        ("n", "How many respondents are in Band 4 (salary above Q3)?", f'=COUNTIF({S_},">"&QUARTILE.INC({S_},3))', int((S > q3s).sum()), "int", "Band 4 count")])

    st = D.STO.copy()
    g = D.D25.groupby("Store_Name").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    st["Sales"] = st.Store_Name.map(g.Sales)
    st["Profit"] = st.Store_Name.map(g.Profit)
    st["Margin"] = st.Profit / st.Sales
    st["Attain"] = st.Sales / st.Annual_Target_2025

    def z(c):
        return (st[c] - st[c].mean()) / st[c].std(ddof=1)
    st["zS"], st["zM"], st["zA"] = z("Sales"), z("Margin"), z("Attain")
    st["Comp"] = (st.zS + st.zM + st.zA) / 3

    def ztable(mm):
        df = pd.DataFrame({"Store_Name": st.Store_Name})
        calc = {"Sales": ("=SUMIF(tDash25[Store_Name],[@Store_Name],tDash25[Sales])", N, [f(x) for x in st.Sales]),
                "Margin": ("=SUMIF(tDash25[Store_Name],[@Store_Name],tDash25[Profit])/[@Sales]", "pct", [f(x) for x in st.Margin]),
                "Attainment": ("=[@Sales]/XLOOKUP([@Store_Name],tStoreBench[Store_Name],tStoreBench[Annual_Target_2025])", "pct", [f(x) for x in st.Attain]),
                "z_Sales": ("=STANDARDIZE([@Sales],AVERAGE([Sales]),STDEV.S([Sales]))", "dec2", [f(x) for x in st.zS]),
                "z_Margin": ("=STANDARDIZE([@Margin],AVERAGE([Margin]),STDEV.S([Margin]))", "dec2", [f(x) for x in st.zM]),
                "z_Attain": ("=STANDARDIZE([@Attainment],AVERAGE([Attainment]),STDEV.S([Attainment]))", "dec2", [f(x) for x in st.zA]),
                "Composite": ("=AVERAGE([@z_Sales],[@z_Margin],[@z_Attain])", "dec2", [f(x) for x in st.Comp])}
        mm.h("tStoreZ: FY2025 store measures and their z-scores")
        T["z"] = mm.s.table(df, "tStoreZ", calc=calc, widths={"Store_Name": 24, "Sales": 14, "Margin": 9, "Attainment": 11, "z_Sales": 9,
                                                               "z_Margin": 9, "z_Attain": 9, "Composite": 10})
        mm.s.r += 1
        mm.s.chart("bar", [{"name": "z (sales)", "categories": T["z"].ref("Store_Name"), "values": T["z"].ref("z_Sales")}],
                   f"Only {st.Store_Name[st.zS.idxmax()]} is more than 2 SD above the average store", "", "z-score", legend=False, rows=16, size=(640, 290))

    top = st.loc[st.zS.idxmax()]
    tp(m, "4.2.6",
       [("Average store sales", "=AVERAGE(tStoreZ[Sales])", f(st.Sales.mean()), N, ""),
        ("SD of store sales", "=STDEV.S(tStoreZ[Sales])", f(st.Sales.std(ddof=1)), N, ""),
        (f"z of {top.Store_Name}", "=MAX(tStoreZ[z_Sales])", f(top.zS), "dec2", "(sales - mean) / SD: 2.6 SDs above the average store.")],
       [("n", "What is the sales z-score of Abuja - Wuse? (2 decimals)", '=XLOOKUP("Abuja - Wuse",tStoreZ[Store_Name],tStoreZ[z_Sales])',
         f(st.set_index("Store_Name").zS["Abuja - Wuse"]), "dec2", "z of Wuse"),
        ("n", "How many stores have a sales z-score above +1 or below -1?", '=COUNTIF(tStoreZ[z_Sales],">1")+COUNTIF(tStoreZ[z_Sales],"<-1")',
         int((st.zS.abs() > 1).sum()), "int", "Stores beyond 1 SD")],
       extra=ztable)


    O = D.O.total_price
    tp(m, "4.2.7",
       [("Salary: mean ÷ median", f"=AVERAGE({S_})/MEDIAN({S_})", f(S.mean() / S.median()), "dec2", "Near 1: mean and SD are fine."),
        ("Order value: mean ÷ median", f"=AVERAGE({O_})/MEDIAN({O_})", f(O.mean() / O.median()), "dec2", "Far above 1: use median and IQR.")],
       [("t", "Length of stay has a mean of 5.0 days, a median of 4 and a few very long stays. Which centre should you report: mean or median?",
         "median"),
        ("t", "Store sales, margin and attainment are in different units. Which score puts them on one scale?", "z-score", None, None,
         ("z-scores", "z", "z score", "standardise", "standardize"))])
    m.finish()


# =====================================================================================================
def m43(b, D):
    CV, H, S = D.CV, D.H, D.S
    y = CV.Final_Score
    m = ModuleSheet(b, "4.3 Correlation", "4.3  Correlation Analysis",
                    "Tutor walk-through after Module 4.3: CORREL, the matrix, scatterplots, causation and confounders", "4.3.1 - 4.3.8")
    m.dataset([("tStudents", "Sheet Data_Students (A1)", "Kingsway: exam score against attendance, study hours, previous score, tutoring, sleep and exercise."),
               ("tHotel", "Sheet Data_Hotel (A1)", "Atlantic Pearl: Days_Ahead and Is_Cancelled (1 = cancelled), for the causation example."),
               ("tSalary", "Sheet Data_Salary (A1)", "Salary by gender and experience: the confounder example.")])
    DR = [("Lecture_Attendance_Pct", "Attendance %"), ("Study_Hours_Wk", "Hours studied"), ("Last_Sem_Score", "Previous score"),
          ("Tutorials_Attended", "Tutoring"), ("Exercise_Hrs_Wk", "Physical activity"), ("Sleep_Hrs_Night", "Sleep hours")]
    r = {c: float(np.corrcoef(CV[c], y)[0, 1]) for c, _ in DR}
    tp(m, "4.3.1",
       [(f"r: {lab}", f"=CORREL(tStudents[{c}],tStudents[Final_Score])", r[c], "dec3", "") for c, lab in DR[:4]],
       [("n", "What is r between physical activity (Exercise_Hrs_Wk) and exam score? (3 decimals)", "=CORREL(tStudents[Exercise_Hrs_Wk],tStudents[Final_Score])",
         r["Exercise_Hrs_Wk"], "dec3", "r exercise", 0.0006),
        ("t", "Is that link strong, moderate, weak or none?", "none", None, None, ("no link", "no relationship"))],
       note="Rough guide: |r| below 0.1 none; 0.1-0.3 weak; 0.3-0.5 moderate; above 0.5 strong.")

    tp(m, "4.3.2",
       [("CORREL: attendance and score", "=CORREL(tStudents[Lecture_Attendance_Pct],tStudents[Final_Score])", r["Lecture_Attendance_Pct"], "dec3", ""),
        ("PEARSON gives the same", "=PEARSON(tStudents[Lecture_Attendance_Pct],tStudents[Final_Score])", r["Lecture_Attendance_Pct"], "dec3", ""),
        ("r squared (shared variation)", "=RSQ(tStudents[Final_Score],tStudents[Lecture_Attendance_Pct])", r["Lecture_Attendance_Pct"] ** 2, "pct",
         "About a fifth of the variation in scores.")],
       [("n", "What is r squared for study hours and exam score? (as a %)", "=RSQ(tStudents[Final_Score],tStudents[Study_Hours_Wk])", r["Study_Hours_Wk"] ** 2, "pct", "r² hours"),
        ("n", "What is r between sleep and exam score? (3 decimals)", "=CORREL(tStudents[Sleep_Hrs_Night],tStudents[Final_Score])", r["Sleep_Hrs_Night"], "dec3", "r sleep", 0.0006)])

    M = ["Lecture_Attendance_Pct", "Study_Hours_Wk", "Last_Sem_Score"]
    pairs = [("Final_Score", c) for c in M] + [(M[0], M[1]), (M[0], M[2]), (M[1], M[2])]
    tp(m, "4.3.3",
       [(f"{a} with {c}", f"=CORREL(tStudents[{a}],tStudents[{c}])", float(np.corrcoef(CV[a], CV[c])[0, 1]), "dec3", "") for a, c in pairs],
       [("t", "Which driver is most strongly correlated with Final_Score?", "Lecture_Attendance_Pct", None, None, ("attendance", "lecture attendance")),
        ("n", "What is r between attendance and study hours? (3 decimals)", "=CORREL(tStudents[Lecture_Attendance_Pct],tStudents[Study_Hours_Wk])",
         float(np.corrcoef(CV[M[0]], CV[M[1]])[0, 1]), "dec3", "r attendance-hours", 0.0006)],
       note="The drivers are nearly uncorrelated with each other, so each tells you something different about the score.")

    tp(m, "4.3.4", None, [],
       steps=["Data › Data Analysis › Correlation.", "Input range: the adjacent columns (with headers); tick Labels in first row.",
              "Output range: an empty area; then add a colour scale (Home › Conditional Formatting)."],
       do=[("Run Data Analysis › Correlation on Data_Students columns D:J (Study_Hours_Wk to Final_Score, with headers).",
            "A 7 x 7 lower-triangle matrix; the Final_Score row matches the CORREL values in 4.3.1."),
           ("Add a 3-colour scale to the matrix.", "Attendance and hours stand out; the rest are pale.")])

    def scat(mm):
        mm.s.chart("scatter", [{"name": "Students", "categories": dref("Data_Students", CV, "Study_Hours_Wk"), "values": dref("Data_Students", CV, "Final_Score"),
                                "trendline": {"type": "linear"}}],
                   f"More study hours go with higher scores, but loosely (r = {r['Study_Hours_Wk']:.2f})", "Hours studied a week", "Final score",
                   legend=False, rows=16, size=(640, 290),
                   extra=lambda ch: ch.set_y_axis({"name": "Final score", "min": 30, "max": 100, "num_font": {"size": 8}}))

    tp(m, "4.3.5",
       [("r, all students", "=CORREL(tStudents[Study_Hours_Wk],tStudents[Final_Score])", r["Study_Hours_Wk"], "dec3", "Read the scatter below before trusting it."),
        ("Scores of 80 or more", '=COUNTIF(tStudents[Final_Score],">=80")', int((y >= 80).sum()), "int", "A few high scorers sit above the cloud."),
        ("Fewest / most hours a week", '=MIN(tStudents[Study_Hours_Wk])&" to "&MAX(tStudents[Study_Hours_Wk])', f"{int(CV.Study_Hours_Wk.min())} to {int(CV.Study_Hours_Wk.max())}",
         "gen", "")],
       [("n", "How many students study more than 30 hours a week?", '=COUNTIF(tStudents[Study_Hours_Wk],">30")', int((CV.Study_Hours_Wk > 30).sum()), "int",
         "Students over 30 hours"),
        ("o", "Describe the scatter in one sentence: direction, strength and anything odd.",
         "Upward and loose: more hours go with higher scores on average, with wide scatter at every level and a few high scorers above the cloud.")],
       extra=scat)

    LB = [(0, 7, "0-7"), (8, 30, "8-30"), (31, 90, "31-90"), (91, 180, "91-180"), (181, 9999, "181+")]
    rate = {lab: float(H.Is_Cancelled[(H.Days_Ahead >= a) & (H.Days_Ahead <= b_)].mean()) for a, b_, lab in LB}
    nn = {lab: int(((H.Days_Ahead >= a) & (H.Days_Ahead <= b_)).sum()) for a, b_, lab in LB}
    rl = float(np.corrcoef(H.Days_Ahead, H.Is_Cancelled)[0, 1])

    def lead(mm):
        df = pd.DataFrame({"Days_Ahead": [x[2] for x in LB], "From": [x[0] for x in LB], "To": [x[1] for x in LB]})
        calc = {"Bookings": ("=COUNTIFS(tHotel[Days_Ahead],\">=\"&[@From],tHotel[Days_Ahead],\"<=\"&[@To])", "int", [nn[x[2]] for x in LB]),
                "Cancel_Rate": ("=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Days_Ahead],\">=\"&[@From],tHotel[Days_Ahead],\"<=\"&[@To])", "pct",
                                [rate[x[2]] for x in LB])}
        mm.h("tLead: cancellation rate by days booked ahead")
        t = mm.s.table(df, "tLead", fmts={"From": "int", "To": "int"}, calc=calc, widths={"Days_Ahead": 11, "Bookings": 10, "Cancel_Rate": 12})
        mm.s.r += 1
        mm.s.chart("column", [{"name": "Cancel rate", "categories": t.ref("Days_Ahead"), "values": t.ref("Cancel_Rate"), "labels": True, "label_fmt": "0%"}],
                   f"Bookings made 6+ months ahead cancel {rate['181+']:.0%} of the time", "Days booked ahead", "", legend=False, y_fmt="0%", rows=15,
                   size=(560, 260))

    tp(m, "4.3.6",
       [("r: days ahead and cancelled", "=CORREL(tHotel[Days_Ahead],tHotel[Is_Cancelled])", rl, "dec3", "Moderate positive link."),
        ("Cancel rate, booked 0-7 days ahead", "=XLOOKUP(\"0-7\",tLead[Days_Ahead],tLead[Cancel_Rate])", rate["0-7"], "pct", "")],
       [("n", "What is the cancellation rate for bookings made 181+ days ahead?", '=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Days_Ahead],">=181")',
         rate["181+"], "pct", "Cancel rate 181+"),
        ("o", "Does booking early cause cancellation? Give one other explanation.",
         "No: early bookers simply have more time for plans to change, and OTA bookings (which cancel more) are made earlier.")],
       extra=lead)

    gF = S[S.Gender == "Female"].Annual_Salary_NGN.mean() - S[S.Gender == "Male"].Annual_Salary_NGN.mean()
    gX = S[S.Gender == "Female"].Years_of_Experience.mean() - S[S.Gender == "Male"].Years_of_Experience.mean()
    band = S[(S.Years_of_Experience >= 6) & (S.Years_of_Experience <= 10)]
    gB = band[band.Gender == "Female"].Annual_Salary_NGN.mean() - band[band.Gender == "Male"].Annual_Salary_NGN.mean()
    AV = "AVERAGEIFS(tSalary[{c}],tSalary[Gender],\"{g}\"{x})"
    xb = ',tSalary[Years_of_Experience],">=6",tSalary[Years_of_Experience],"<=10"'
    tp(m, "4.3.7",
       [("Raw gap: female minus male average salary", "=" + AV.format(c="Annual_Salary_NGN", g="Female", x="") + "-" + AV.format(c="Annual_Salary_NGN", g="Male", x=""),
         f(gF), N, "The headline gap."),
        ("Experience gap (years)", "=" + AV.format(c="Years_of_Experience", g="Female", x="") + "-" + AV.format(c="Years_of_Experience", g="Male", x=""),
         f(gX), "dec2", "Women in the survey have less experience: a confounder."),
        ("Gap at the same experience (6-10 years)", "=" + AV.format(c="Annual_Salary_NGN", g="Female", x=xb) + "-" + AV.format(c="Annual_Salary_NGN", g="Male", x=xb),
         f(gB), N, "Compare like with like.")],
       [("n", "What is the female minus male gap for 0-2 years of experience?",
         "=" + AV.format(c="Annual_Salary_NGN", g="Female", x=xb.replace(">=6", ">=0").replace("<=10", "<=2")) + "-"
         + AV.format(c="Annual_Salary_NGN", g="Male", x=xb.replace(">=6", ">=0").replace("<=10", "<=2")),
         f(S[(S.Years_of_Experience <= 2) & (S.Gender == "Female")].Annual_Salary_NGN.mean() - S[(S.Years_of_Experience <= 2) & (S.Gender == "Male")].Annual_Salary_NGN.mean()),
         N, "Gap at 0-2 years")])

    tp(m, "4.3.8",
       [("r, attendance and score", "=ROUND(CORREL(tStudents[Lecture_Attendance_Pct],tStudents[Final_Score]),2)", round(r["Lecture_Attendance_Pct"], 2), "dec2", "Report 2 decimals."),
        ("Students (n)", "=COUNT(tStudents[Final_Score])", len(y), "int", "Always give n.")],
       [("o", "Write one responsible sentence about study hours and exam score.",
         f"Across {len(y):,} Kingsway students in 2024/25, study hours and exam score are moderately associated (r = {r['Study_Hours_Wk']:.2f}); this shows association, not cause.")])
    m.finish()


# =====================================================================================================
def m44(b, D):
    S = D.S
    y = S.Annual_Salary_NGN.values.astype(float)
    x = S.Years_of_Experience.values.astype(float)
    m = ModuleSheet(b, "4.4 Regression")
    m.dataset([("tSalary", "Sheet Data_Salary (A1)", "Salary survey: Annual_Salary_NGN (y, the outcome) against Years_of_Experience (x, the input)."),
               ("tPredict, tMiss", "On this sheet", "Predictions worked out step by step, and the average miss by experience band.")])
    sl, ic = np.polyfit(x, y, 1)
    rr = float(np.corrcoef(x, y)[0, 1])
    r2s = rr ** 2
    sey = math.sqrt(((y - ic - sl * x) ** 2).sum() / (len(y) - 2))
    SY = "tSalary[Annual_Salary_NGN],tSalary[Years_of_Experience]"
    tp(m, "4.4.1",
       [("Extra salary per year of experience (slope)", f"=SLOPE({SY})", f(sl), N, "The answer to the question, on average."),
        ("Respondents behind it", "=COUNT(tSalary[Annual_Salary_NGN])", len(y), "int", "")],
       [("n", "What salary does the line give at 0 years (the intercept)?", f"=INTERCEPT({SY})", f(ic), N, "Intercept")],
       steps=["Name the outcome (y): Annual_Salary_NGN.", "Name the input (x): Years_of_Experience.", "Fit the straight line y = a + b x and read b."])

    def chart(mm):
        mm.s.chart("scatter", [{"name": "Respondents", "categories": dref("Data_Salary", S, "Years_of_Experience"),
                                "values": dref("Data_Salary", S, "Annual_Salary_NGN"),
                                "trendline": {"type": "linear", "display_equation": True, "display_r_squared": True}}],
                   f"Each extra year goes with about ₦{sl / 1e3:,.0f}k more salary (R² {r2s:.2f})", "Years of experience", "Annual salary (₦)",
                   legend=False, y_fmt='₦#,##0.0,,"m"', rows=16, size=(640, 300))

    tp(m, "4.4.2",
       [("Slope (b)", f"=SLOPE({SY})", f(sl), N, "Naira per year of experience."), ("Intercept (a)", f"=INTERCEPT({SY})", f(ic), N, "Salary at 0 years."),
        ("R-squared", f"=RSQ({SY})", r2s, "dec3", "Share of salary variation explained by experience.")],
       [("n", "Predict the salary for 5 years of experience with FORECAST.LINEAR.", f"=FORECAST.LINEAR(5,{SY})", f(ic + sl * 5), N,
         "Prediction at 5 years"),
        ("n", "What is R-squared for Study_Hours_Wk and Final_Score in tStudents? (3 decimals)", "=RSQ(tStudents[Final_Score],tStudents[Study_Hours_Wk])",
         float(np.corrcoef(D.CV.Study_Hours_Wk, D.CV.Final_Score)[0, 1] ** 2), "dec3", "R² hours and score", 0.0006)],
       do=[("Right-click any point on the scatter below › Add Trendline › Linear; tick Display Equation and Display R-squared.",
            f"y = {sl:,.0f}x + {ic:,.0f}; R² = {r2s:.4f} (the same as SLOPE, INTERCEPT and RSQ).")], extra=chart)

    YRS = [0, 5, 10, 20]

    def predict(mm):
        df = pd.DataFrame({"Years": YRS})
        calc = {"Intercept_a": (f"=INTERCEPT({SY})", N, [f(ic)] * len(YRS)),
                "Slope_b": (f"=SLOPE({SY})", N, [f(sl)] * len(YRS)),
                "b_x_Years": ("=[@Slope_b]*[@Years]", N, [f(sl * v) for v in YRS]),
                "Predicted": ("=[@Intercept_a]+[@b_x_Years]", N, [f(ic + sl * v) for v in YRS])}
        mm.h("tPredict: the equation worked out with actual values (Predicted = a + b × Years)")
        mm.s.table(df, "tPredict", fmts={"Years": "int"}, calc=calc)
        mm.s.r += 1

    tp(m, "4.4.3",
       [("Salary at 10 years = a + b × 10", f"=INTERCEPT({SY})+SLOPE({SY})*10", f(ic + sl * 10), N, ""),
        ("Same with FORECAST.LINEAR", f"=FORECAST.LINEAR(10,{SY})", f(ic + sl * 10), N, "One function does the same sum."),
        ("From 5 to 10 years the prediction rises by", "=XLOOKUP(10,tPredict[Years],tPredict[Predicted])-XLOOKUP(5,tPredict[Years],tPredict[Predicted])",
         f(sl * 5), N, "5 × the slope.")],
       [("n", "Predict the salary for 15 years of experience (a + b × 15).", f"=INTERCEPT({SY})+SLOPE({SY})*15", f(ic + sl * 15), N,
         "Prediction at 15 years"),
        ("n", "Predict the salary for 3 years of experience.", f"=FORECAST.LINEAR(3,{SY})", f(ic + sl * 3), N, "Prediction at 3 years")],
       extra=predict)
    tp(m, "4.4.4",
       [("Correlation r", f"=CORREL({SY})", rr, "dec3", ""), ("R-squared = r × r", f"=CORREL({SY})^2", r2s, "pct", ""),
        ("RSQ gives the same", f"=RSQ({SY})", r2s, "pct", ""), ("Left to other things", f"=1-RSQ({SY})", 1 - r2s, "pct", "Education, job, city …")],
       [("n", "What share of the variation in Final_Score does Lecture_Attendance_Pct explain in tStudents?",
         "=RSQ(tStudents[Final_Score],tStudents[Lecture_Attendance_Pct])", float(np.corrcoef(D.CV.Lecture_Attendance_Pct, D.CV.Final_Score)[0, 1] ** 2),
         "pct", "R² attendance and score")])
    p10 = ic + sl * 10
    tp(m, "4.4.5",
       [("Point prediction, 10 years", f"=FORECAST.LINEAR(10,{SY})", f(p10), N, ""),
        ("Standard error of the estimate (STEYX)", f"=STEYX({SY})", f(sey), N, "Typical size of a miss."),
        ("Lower end = prediction − 2 × STEYX", f"=FORECAST.LINEAR(10,{SY})-2*STEYX({SY})", f(p10 - 2 * sey), N, ""),
        ("Upper end = prediction + 2 × STEYX", f"=FORECAST.LINEAR(10,{SY})+2*STEYX({SY})", f(p10 + 2 * sey), N, "Give the range, not just the point.")],
       [("n", "What is the lower end of the rough 95% range for 5 years of experience?", f"=FORECAST.LINEAR(5,{SY})-2*STEYX({SY})",
         f(ic + sl * 5 - 2 * sey), N, "Lower end at 5 years"),
        ("n", "How wide is the rough 95% range (upper minus lower)?", f"=4*STEYX({SY})", f(4 * sey), N, "Width of the range")])

    RB = [(0, 2, "0-2"), (3, 5, "3-5"), (6, 10, "6-10"), (11, 15, "11-15"), (16, 20, "16-20"), (21, 99, "21+")]
    res = y - (ic + sl * x)
    rb = {lab: float(res[(x >= a) & (x <= b_)].mean()) for a, b_, lab in RB}

    def miss(mm):
        df = pd.DataFrame({"Years": [t[2] for t in RB], "From": [t[0] for t in RB], "To": [t[1] for t in RB]})
        fx = (f"=SUMPRODUCT((tSalary[Years_of_Experience]>=[@From])*(tSalary[Years_of_Experience]<=[@To])*(tSalary[Annual_Salary_NGN]-INTERCEPT({SY})"
              f"-SLOPE({SY})*tSalary[Years_of_Experience]))/COUNTIFS(tSalary[Years_of_Experience],\">=\"&[@From],tSalary[Years_of_Experience],\"<=\"&[@To])")
        mm.h("tMiss: average miss (actual − predicted salary) by experience band")
        t = mm.s.table(df, "tMiss", fmts={"From": "int", "To": "int"}, calc={"Avg_Miss": (fx, N, [rb[t_[2]] for t_ in RB])})
        mm.s.r += 1
        mm.s.chart("column", [{"name": "Average miss", "categories": t.ref("Years"), "values": t.ref("Avg_Miss")}],
                   "The straight line over-predicts at both ends of experience", "Years of experience", "Average miss (₦)", legend=False,
                   y_fmt='₦#,##0.0,,"m"', rows=15, size=(560, 260))

    tp(m, "4.4.6",
       [("Fewest years in the data", "=MIN(tSalary[Years_of_Experience])", f(x.min()), "dec1", ""),
        ("Most years", "=MAX(tSalary[Years_of_Experience])", f(x.max()), "dec1", "Do not predict beyond this range."),
        ("Average miss, 21+ years", '=XLOOKUP("21+",tMiss[Years],tMiss[Avg_Miss])', rb["21+"], N, "Negative: the line predicts too high.")],
       [("t", "Can the model predict a salary for 45 years of experience? (Yes or No)", "No"),
        ("o", "Name one input missing from the model that probably affects salary.", "Job family, city or employer size: none is in the model.")],
       extra=miss)
    tp(m, "4.4.7",
       [("Slope in ₦m (2 decimals)", f"=ROUND(SLOPE({SY})/1000000,2)", round(sl / 1e6, 2), "dec2", "Finding."),
        ("R-squared (whole %)", f"=ROUND(RSQ({SY}),2)", round(r2s, 2), "pct0", "Fit."),
        ("Respondents (n)", "=COUNT(tSalary[Annual_Salary_NGN])", len(y), "int", "Limits: say who was in the sample.")],
       [("o", "Write the three-line summary (finding, fit, limits) for HR.",
         f"Each year of experience goes with about ₦{sl / 1e6:.2f}m more salary a year, on average. Experience explains {r2s:.0%} of the "
         f"variation in salary. Limits: {len(y):,} survey respondents, association only, the line misses at both ends.")])
    m.finish()
