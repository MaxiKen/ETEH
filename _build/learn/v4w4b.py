"""Edition 4 · Week 4 · Modules 4.3 (correlation) and 4.4 (simple linear regression)."""
from __future__ import annotations

import math

import numpy as np
import pandas as pd

from v4w4k import CV, H, N, S, TB, X, lab, practical, py, ref, run, ser, slide

fs, att, sh, slp = ("tStudents", "Final_Score"), ("tStudents", "Lecture_Attendance_Pct"), ("tStudents", "Study_Hours_Wk"), \
    ("tStudents", "Sleep_Hrs_Night")
lss, tut, exh = ("tStudents", "Last_Sem_Score"), ("tStudents", "Tutorials_Attended"), ("tStudents", "Exercise_Hrs_Wk")
sal, yx, sage = ("tSalary", "Annual_Salary_NGN"), ("tSalary", "Years_of_Experience"), ("tSalary", "Age")
msc, phd = ("tSalary", "Is_Masters"), ("tSalary", "Is_PhD")
da, ni, gr, rr, rv, can = ("tHotel", "Days_Ahead"), ("tHotel", "Nights"), ("tHotel", "Guest_Requests"), ("tHotel", "Room_Rate_NGN"), \
    ("tHotel", "Reservation_Value_NGN"), ("tHotel", "Is_Cancelled")
los, bill, page = ("tLOS", "LOS_Days"), ("tLOS", "Bill_Amount_NGN"), ("tLOS", "Age")
ds, dp, qty, ov = ("tDash25", "Sales"), ("tDash25", "Profit"), ("tOrders", "quantity"), ("tOrders", "total_price")

NAME = {fs: "final exam score", att: "lecture attendance", sh: "weekly study hours", slp: "hours of sleep", lss: "last semester score",
        tut: "tutorials attended", exh: "weekly exercise hours", sal: "salary", yx: "years of experience", sage: "age",
        msc: "holding a master's (Is_Masters)", phd: "holding a PhD (Is_PhD)", da: "days booked ahead", ni: "nights",
        gr: "guest requests", rr: "room rate", rv: "reservation value", can: "cancelling (Is_Cancelled)", los: "length of stay",
        bill: "bill", page: "patient age", ds: "sales", dp: "profit", qty: "quantity", ov: "order value"}


def r_(a, b):
    return float(np.corrcoef(ser(a), ser(b))[0, 1])


def C(a, b, text=None, rnd=None):
    """CORREL item (2 decimals)."""
    f = f"=CORREL({ref(a)},{ref(b)})"
    v = r_(a, b)
    if rnd is not None:
        f, v = f"=ROUND({f[1:]},{rnd})", round(v, rnd)
    t = text or f"the correlation r between {NAME[a]} and {NAME[b]} in {a[0]} (2 decimals)"
    return (t, f, v, "dec2")


def fit(y, x):
    b, a = np.polyfit(ser(x), ser(y), 1)
    yy, xx = ser(y), ser(x)
    res = yy - (a + b * xx)
    se = math.sqrt((res ** 2).sum() / (len(yy) - 2))
    return float(a), float(b), r_(y, x) ** 2, se


def yfmt(y):
    return N if y in (sal, bill, rv, ov, dp, rr, ds) else "dec2"


def RG(kind, y, x, at=None, text=None, rnd=None):
    a, b, r2, se = fit(y, x)
    Y, Xr = ref(y), ref(x)
    if kind == "SLOPE":
        f, v, fm = f"=SLOPE({Y},{Xr})", b, (N if yfmt(y) == N else "dec3")
        t = f"the slope: change in {NAME[y]} for one more unit of {NAME[x]} ({y[0]}{'' if fm == N else ', 3 decimals'})"
    elif kind == "INTERCEPT":
        f, v, fm = f"=INTERCEPT({Y},{Xr})", a, yfmt(y)
        t = f"the intercept of {NAME[y]} on {NAME[x]} ({y[0]}{'' if fm == N else ', 2 decimals'})"
    elif kind == "RSQ":
        f, v, fm = f"=RSQ({Y},{Xr})", r2, "pct"
        t = f"R² of {NAME[y]} on {NAME[x]} ({y[0]}, as a %)"
    elif kind == "R2C":
        f, v, fm = f"=CORREL({Y},{Xr})^2", r2, "pct"
        t = f"r squared for {NAME[y]} and {NAME[x]} ({y[0]}, as a %)"
    elif kind == "UNEX":
        f, v, fm = f"=1-RSQ({Y},{Xr})", 1 - r2, "pct"
        t = f"the share of the variation in {NAME[y]} NOT explained by {NAME[x]} ({y[0]})"
    elif kind == "EQ":
        f, v, fm = f"=INTERCEPT({Y},{Xr})+SLOPE({Y},{Xr})*{at:g}", a + b * at, ("dec1" if yfmt(y) != N else N)
        t = f"the predicted {NAME[y]} at {at:g} {NAME[x]}, from intercept + slope × {at:g} ({y[0]})"
    elif kind == "FC":
        f, v, fm = f"=FORECAST.LINEAR({at:g},{Y},{Xr})", a + b * at, ("dec1" if yfmt(y) != N else N)
        t = f"FORECAST.LINEAR: the predicted {NAME[y]} at {at:g} {NAME[x]} ({y[0]})"
    elif kind == "STEYX":
        f, v, fm = f"=STEYX({Y},{Xr})", se, (N if yfmt(y) == N else "dec2")
        t = f"the standard error of estimate (STEYX) of {NAME[y]} on {NAME[x]} ({y[0]})"
    else:
        raise KeyError(kind)
    if rnd is not None:
        f = f"=ROUND({f[1:]},{rnd})"
        v = round(v * (100 if fm == "pct" and False else 1), rnd)
        fm = N if rnd < 0 else ({0: "int", 1: "dec1", 2: "dec2", 3: "dec3"}[rnd])
    return (text or t, f, v, fm)


# ======================================================================================================== 4.3
def m43(m, k):
    slide(m, "4.3.1")
    run(m, "Measure how strongly two columns move together", [
        "Click a blank cell. Type =CORREL( and select tStudents[Lecture_Attendance_Pct], type a comma, select "
        "tStudents[Final_Score], close the bracket: r = 0.47.",
        "r runs from −1 (perfect opposite) through 0 (no straight-line link) to +1 (perfect together).",
        "Rough guide: under 0.1 none, 0.1-0.3 weak, 0.3-0.5 moderate, above 0.5 strong.",
        "Keep Final_Score as the second range and change the first to compare factors."],
        [C(att, fs), C(sh, fs), C(lss, fs), C(tut, fs), C(exh, fs), C(slp, fs), C(yx, sal), C(sage, sal), C(page, los)])
    m.pick("r = 0.47 between attendance and exam score is ...", ["strong", "moderate", "weak", "none"], "moderate",
           "Between 0.3 and 0.5 by the slide's guide.")
    m.mc("A correlation of r = −0.9 means ...", ["no relationship", "a strong negative relationship",
                                                  "a weak positive relationship", "one causes the other"], "B",
         "Close to −1: as one rises, the other falls.")

    slide(m, "4.3.2")
    run(m, "Work out Pearson's r and check that order does not matter", [
        "=CORREL(tSalary[Years_of_Experience],tSalary[Annual_Salary_NGN]) gives 0.82.",
        "Swap the two ranges: the answer is the same (r is symmetric).",
        "Both ranges must be the same length and line up row by row: use two columns of the same table.",
        "Change the pair of columns to measure another relationship (hotel, hospital, stores)."],
        [C(yx, sal), (f"the same r with the two ranges swapped (2 decimals)", f"=CORREL({ref(sal)},{ref(yx)})", r_(sal, yx), "dec2"),
         C(ni, rv), C(rr, can), C(gr, can), C(los, bill), C(ds, dp), C(qty, ov), C(da, ni)])
    m.tf("CORREL(A, B) and CORREL(B, A) always give the same answer.", True, "Correlation has no direction.")

    slide(m, "4.3.3")
    cols = [fs, att, sh, lss]
    mat = [[f"{r_(a, b):.2f}" for b in cols] for a in cols]
    m.grid([" ", "Score", "Attend.", "Hours", "Previous"], [[n] + row for n, row in zip(["Score", "Attend.", "Hours", "Previous"], mat)],
           label="The matrix worked out from tStudents (each cell = CORREL of its row and column)")
    run(m, "Read a correlation matrix cell by cell", [
        "Each cell is CORREL(row column, column column); the diagonal is always 1 (a column with itself).",
        "The matrix is symmetric: the cell above the diagonal equals the one below it.",
        "Look along the Score row for the strongest driver; look between drivers for overlap.",
        "Rebuild any cell with CORREL to check it (worked example)."],
        [C(att, sh), C(lss, att), ("the diagonal: a column correlated with itself", f"=CORREL({ref(fs)},{ref(fs)})", 1.0, "dec2"),
         C(sh, lss), C(att, slp), C(sh, slp), C(tut, exh), C(lss, tut), C(att, tut), C(sh, exh), C(slp, exh)])
    m.mc("In a correlation matrix the diagonal cells are always ...", ["1", "0", "−1", "the mean"], "A", "Each column with itself.")

    slide(m, "4.3.4")
    run(m, "Build a salary correlation matrix", [
        "Data › Data Analysis › Correlation › Input Range: Data_Salary columns G:K with headers › tick Labels in first row › "
        "Output Range: a blank cell › OK.",
        "The tool fills only the lower triangle with pasted values.",
        "For a live matrix, type =CORREL(col_i, col_j) in each cell instead (worked example).",
        "Is_Masters and Is_PhD are 0/1 columns: CORREL still works and shows how qualifications move with pay."],
        [C(sage, yx), C(sage, sal), C(msc, sal), C(phd, sal), C(yx, msc), C(sage, phd), C(msc, phd), C(yx, phd), C(sage, msc)])
    m.do([("Run Data › Data Analysis › Correlation on Data_Salary columns G:K (Age to Annual_Salary_NGN) with Labels ticked.",
           "A 5 × 5 lower-triangle matrix; Years_of_Experience and Annual_Salary_NGN show 0.82.")], data="tSalary")
    m.tf("The ToolPak correlation matrix updates by itself when the data changes.", False, "Pasted values: rerun it.")

    slide(m, "4.3.5")
    n = len(CV)
    m.chart("scatter", [{"name": "Students", "categories": ["Data_Students", 1, 3, n, 3], "values": ["Data_Students", 1, 9, n, 9],
                         "trendline": {"type": "linear"}}],
            "More study hours go with higher scores, with wide scatter (r = 0.31)", "Study hours a week", "Final score",
            rows=16, size=(620, 280), legend=False)

    def quad(xk, yk, hx, hy, txt):
        xs, ys = ser(xk), ser(yk)
        ox, oy = (">", "<=")[hx], (">", "<=")[hy]
        f = (f'=COUNTIFS({ref(xk)},"{ox}"&AVERAGE({ref(xk)}),{ref(yk)},"{oy}"&AVERAGE({ref(yk)}))')
        mk = (xs > xs.mean() if hx == 0 else xs <= xs.mean()) & (ys > ys.mean() if hy == 0 else ys <= ys.mean())
        return (txt, f, int(mk.sum()), "int")
    run(m, "Read the scatter by quarters before trusting r", [
        "Select Data_Students columns D (Study_Hours_Wk) and J (Final_Score) › Insert › Scatter (the chart above).",
        "Right-click a point › Add Trendline › Linear. Look for curves, clusters and outliers.",
        "Split the chart at the two averages: count the points in each quarter with COUNTIFS.",
        "A positive r means more points top-right and bottom-left than in the other two quarters."],
        [quad(sh, fs, 0, 0, "students above average on both study hours and score (top-right quarter)"),
         quad(sh, fs, 1, 1, "students at or below average on both (bottom-left quarter)"),
         quad(sh, fs, 1, 0, "students with study hours at or below average but an above-average score (top-left)"),
         quad(sh, fs, 0, 1, "students with above-average study hours but a score at or below average (bottom-right)"),
         quad(att, fs, 0, 0, "students above average on both attendance and score"),
         quad(att, fs, 1, 1, "students at or below average on both attendance and score"),
         quad(att, fs, 1, 0, "students with attendance at or below average but an above-average score"),
         quad(att, fs, 0, 1, "students with above-average attendance but a score at or below average"),
         quad(slp, fs, 0, 0, "students above average on both sleep and score"),
         quad(slp, fs, 1, 1, "students at or below average on both sleep and score")])
    m.yn("Should you look at the scatterplot before you trust r?", "Yes", "A curve or one outlier can fool r.")

    slide(m, "4.3.6")
    rate = lambda lo, hi: float(H[(H.Days_Ahead >= lo) & (H.Days_Ahead <= hi)].Is_Cancelled.mean())  # noqa: E731
    cnt = lambda lo, hi: int(((H.Days_Ahead >= lo) & (H.Days_Ahead <= hi)).sum())  # noqa: E731
    A = 'AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Days_Ahead],">={lo}",tHotel[Days_Ahead],"<={hi}")'
    items = [("the cancellation rate of bookings made 0-7 days ahead", "=" + A.format(lo=0, hi=7), rate(0, 7), "pct"),
             ("the cancellation rate of bookings made 181 or more days ahead",
              '=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Days_Ahead],">=181")', float(H[H.Days_Ahead >= 181].Is_Cancelled.mean()), "pct"),
             ("the cancellation rate, 8-30 days ahead", "=" + A.format(lo=8, hi=30), rate(8, 30), "pct"),
             ("the cancellation rate, 31-90 days ahead", "=" + A.format(lo=31, hi=90), rate(31, 90), "pct"),
             ("the cancellation rate, 91-180 days ahead", "=" + A.format(lo=91, hi=180), rate(91, 180), "pct"),
             ("how many bookings were made 8-30 days ahead",
              '=COUNTIFS(tHotel[Days_Ahead],">=8",tHotel[Days_Ahead],"<=30")', cnt(8, 30), "int"),
             ("how many bookings were made 91-180 days ahead",
              '=COUNTIFS(tHotel[Days_Ahead],">=91",tHotel[Days_Ahead],"<=180")', cnt(91, 180), "int"),
             C(da, can), ("the overall cancellation rate (the mean of the 0/1 column)", "=AVERAGE(tHotel[Is_Cancelled])",
                          float(H.Is_Cancelled.mean()), "pct"),
             ("the cancellation rate of returning guests", '=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Returning_Guest],"Yes")',
              float(H[H.Returning_Guest == "Yes"].Is_Cancelled.mean()), "pct")]
    run(m, "Show the pattern behind an association", [
        "Is_Cancelled is 1 for a cancellation and 0 for a stay, so its AVERAGE is the cancellation rate.",
        "Rate for one lead-time band: AVERAGEIFS(tHotel[Is_Cancelled], tHotel[Days_Ahead], \">=lo\", tHotel[Days_Ahead], \"<=hi\").",
        "Change the two limits for each band: the rate climbs with lead time (r = 0.36).",
        "Ask what else could explain it before claiming 'booking early causes cancelling'."], items)
    m.yn("Ice-cream sales and drownings rise together. Does ice cream cause drowning?", "No", "Hot weather drives both.")

    slide(m, "4.3.7")
    AV = 'AVERAGEIFS(tSalary[{c}],tSalary[Gender],"{g}"{x})'

    def gap(lo, hi):
        sub = S[(S.Years_of_Experience >= lo) & ((S.Years_of_Experience <= hi) if hi is not None else True)]
        f_, m_ = sub[sub.Gender == "Female"].Annual_Salary_NGN.mean(), sub[sub.Gender == "Male"].Annual_Salary_NGN.mean()
        xs = f',tSalary[Years_of_Experience],">={lo}"' + (f',tSalary[Years_of_Experience],"<={hi}"' if hi is not None else "")
        f = "=" + AV.format(c="Annual_Salary_NGN", g="Female", x=xs) + "/" + AV.format(c="Annual_Salary_NGN", g="Male", x=xs) + "-1"
        return (f"the female vs male salary gap among respondents with {lo}{'-' + str(hi) if hi is not None else '+'} years' "
                f"experience (as a %)", f, float(f_ / m_ - 1), "pct")
    F = S[S.Gender == "Female"]
    M = S[S.Gender == "Male"]
    items = [("the raw female vs male salary gap (as a %)",
              "=" + AV.format(c="Annual_Salary_NGN", g="Female", x="") + "/" + AV.format(c="Annual_Salary_NGN", g="Male", x="") + "-1",
              float(F.Annual_Salary_NGN.mean() / M.Annual_Salary_NGN.mean() - 1), "pct"),
             ("the difference in average experience, female minus male (2 decimals)",
              "=" + AV.format(c="Years_of_Experience", g="Female", x="") + "-" + AV.format(c="Years_of_Experience", g="Male", x=""),
              float(F.Years_of_Experience.mean() - M.Years_of_Experience.mean()), "dec2"),
             gap(3, 5), gap(6, 10), gap(11, 15), gap(0, 2), gap(16, None),
             ("the raw female minus male gap in average salary (naira)",
              "=" + AV.format(c="Annual_Salary_NGN", g="Female", x="") + "-" + AV.format(c="Annual_Salary_NGN", g="Male", x=""),
              float(F.Annual_Salary_NGN.mean() - M.Annual_Salary_NGN.mean()), N),
             ("the difference in average age, female minus male (2 decimals)",
              "=" + AV.format(c="Age", g="Female", x="") + "-" + AV.format(c="Age", g="Male", x=""),
              float(F.Age.mean() - M.Age.mean()), "dec2")]
    run(m, "Compare like with like to remove a confounder", [
        "Raw gap: AVERAGEIFS of salary for Female ÷ AVERAGEIFS for Male − 1 (about −9%).",
        "Check a third variable: women in the survey have less experience on average.",
        "Compare within the same experience band: add two more conditions on Years_of_Experience to both AVERAGEIFS.",
        "The gap shrinks within bands: experience explains part (not all) of the raw gap."], items)
    m.mc("A confounder is ...", ["a third variable that drives both things you compare", "a typing error", "the trendline",
                                 "a chart title"], "A", "e.g. experience behind both gender mix and pay.")

    slide(m, "4.3.8")
    run(m, "Round r and give the count when you report", [
        "Report n: =COUNT(tStudents[Lecture_Attendance_Pct]) = 5,840 students.",
        "Round r to 2 decimals: =ROUND(CORREL(...),2) = 0.47.",
        "Say 'associated with', never 'drives' or 'causes'.",
        "Do the same for each relationship you report."],
        [("the number of students behind the attendance result (n)", "=COUNT(tStudents[Lecture_Attendance_Pct])", len(CV), "int"),
         C(att, fs, "r between attendance and score, rounded to 2 decimals with ROUND", rnd=2),
         C(sh, fs, "r between study hours and score, rounded to 2 decimals with ROUND", rnd=2),
         C(lss, fs, "r between last semester score and final score, rounded with ROUND", rnd=2),
         C(da, can, "r between days booked ahead and cancelling, rounded with ROUND", rnd=2),
         C(yx, sal, "r between experience and salary, rounded with ROUND", rnd=2),
         ("the number of hotel bookings behind the lead-time result (n)", "=COUNT(tHotel[Days_Ahead])", len(H), "int"),
         C(los, bill, "r between length of stay and bill, rounded with ROUND", rnd=2),
         C(ds, dp, "r between sales and profit per line, rounded with ROUND", rnd=2)])
    m.mc("Which sentence reports a correlation responsibly?",
         ["Attendance drives exam results.", "Across 5,840 students, attendance and score are associated (r = 0.47).",
          "Raising attendance will raise scores by 47%.", "Attendance explains everything."], "B", "Association, with n and r.")


# ======================================================================================================== 4.4
def m44(m, k):
    slide(m, "4.4.1")
    run(m, "Fit a straight line: slope and intercept", [
        "Outcome y = Annual_Salary_NGN; input x = Years_of_Experience.",
        "=SLOPE(tSalary[Annual_Salary_NGN],tSalary[Years_of_Experience]): ₦614,499 more per extra year, on average.",
        "=INTERCEPT(same two ranges): the predicted salary at 0 years.",
        "y always comes first in SLOPE and INTERCEPT. Change the pair for another model."],
        [RG("SLOPE", sal, yx), RG("INTERCEPT", sal, yx), RG("SLOPE", fs, att), RG("SLOPE", fs, sh), RG("SLOPE", bill, los),
         RG("SLOPE", rv, ni), RG("SLOPE", dp, ds), RG("SLOPE", ov, qty), RG("SLOPE", sal, sage)])
    m.mc("In SLOPE(known_y, known_x), the first range is ...", ["the outcome you want to predict", "the input", "the dates",
                                                                 "any column"], "A", "y first, then x.")

    slide(m, "4.4.2")
    run(m, "Measure how well the line fits with RSQ", [
        "=RSQ(tSalary[Annual_Salary_NGN],tSalary[Years_of_Experience]) = 0.671: experience explains 67% of salary variation.",
        "Intercept and slope give the line; RSQ says how close the points sit to it.",
        "Insert a scatter › Add Trendline › tick Display Equation and Display R-squared: the same numbers.",
        "Change the pair of columns to fit and score another model."],
        [RG("RSQ", sal, yx), RG("INTERCEPT", fs, att), RG("RSQ", fs, att), RG("RSQ", fs, sh), RG("INTERCEPT", fs, sh),
         RG("RSQ", bill, los), RG("INTERCEPT", bill, los), RG("RSQ", rv, ni), RG("RSQ", dp, ds), RG("RSQ", sal, sage)])
    m.tf("A trendline's displayed R² matches RSQ on the same two columns.", True, "Same least-squares line.")

    slide(m, "4.4.3")
    run(m, "Use the equation y = a + b × x", [
        "a = INTERCEPT(...), b = SLOPE(...).",
        "Predicted salary at 5 years: =INTERCEPT(y,x)+SLOPE(y,x)*5 = ₦8,779,398.",
        "Change only the number after the * for another value of x.",
        "Do the same for another model: final score on attendance, bill on length of stay."],
        [RG("EQ", sal, yx, 5), RG("EQ", sal, yx, 10), RG("EQ", sal, yx, 20), RG("EQ", sal, yx, 0), RG("EQ", sal, yx, 15),
         RG("EQ", fs, att, 80), RG("EQ", fs, att, 95), RG("EQ", bill, los, 7), RG("EQ", rv, ni, 3), RG("EQ", fs, sh, 25)])
    m.mc("In Score = 25 + 0.5 × Attendance, what does 0.5 mean?", ["The score with zero attendance",
                                                                  "Each extra attendance point adds 0.5 to the predicted score",
                                                                  "R²", "The error"], "B", "The slope.")
    m.num("Using Score = 25 + 0.5 × Attendance, what score is predicted at 80% attendance?", 65, "25 + 0.5 × 80 = 65.")

    slide(m, "4.4.4")
    run(m, "Read R² two ways: explained and left over", [
        "R² = r × r: =CORREL(y,x)^2 gives the same as RSQ.",
        "Left to other things: =1-RSQ(y,x).",
        "Salary: 67.1% explained by experience, 32.9% by education, job, city and more.",
        "Repeat for another pair of columns."],
        [RG("R2C", sal, yx), RG("UNEX", sal, yx), RG("R2C", fs, att), RG("UNEX", fs, att), RG("R2C", bill, los), RG("UNEX", fs, sh),
         RG("R2C", ov, qty), RG("UNEX", rv, ni), RG("UNEX", dp, ds), RG("R2C", sal, sage)])
    m.mc("R² = 0.22 means ...", ["22% of the variation in y is explained by the model", "the model is 22% wrong",
                                 "y rises by 0.22", "there are 22 rows"], "A", "Share of variation explained.")

    slide(m, "4.4.5")
    a, b, r2, se = fit(sal, yx)
    run(m, "Predict with FORECAST.LINEAR and give a range", [
        "=FORECAST.LINEAR(10,tSalary[Annual_Salary_NGN],tSalary[Years_of_Experience]): the point prediction at 10 years.",
        "=STEYX(same y, same x): the typical miss of the line (₦2.9m).",
        "Rough 95% range: prediction − 2 × STEYX to prediction + 2 × STEYX.",
        "Change the x value (first argument) or the model."],
        [RG("FC", sal, yx, 10), RG("STEYX", sal, yx), RG("FC", sal, yx, 25), RG("FC", sal, yx, 3), RG("FC", fs, att, 70),
         RG("STEYX", fs, att), RG("STEYX", bill, los), RG("FC", bill, los, 10),
         ("the lower end of the rough 95% range at 10 years",
          "=FORECAST.LINEAR(10,tSalary[Annual_Salary_NGN],tSalary[Years_of_Experience])-2*STEYX(tSalary[Annual_Salary_NGN],"
          "tSalary[Years_of_Experience])", a + b * 10 - 2 * se, N),
         ("the upper end of the rough 95% range at 10 years",
          "=FORECAST.LINEAR(10,tSalary[Annual_Salary_NGN],tSalary[Years_of_Experience])+2*STEYX(tSalary[Annual_Salary_NGN],"
          "tSalary[Years_of_Experience])", a + b * 10 + 2 * se, N)])
    m.yn("Is it safe to predict far outside the range of x used to fit the model?", "No", "Extrapolation.")

    slide(m, "4.4.6")
    FL = "FORECAST.LINEAR(AVERAGEIFS(tSalary[Years_of_Experience]{c}),tSalary[Annual_Salary_NGN],tSalary[Years_of_Experience])"

    def miss(lo, hi):
        c = f',tSalary[Years_of_Experience],">={lo}"' + (f',tSalary[Years_of_Experience],"<={hi}"' if hi is not None else "")
        sub = S[(S.Years_of_Experience >= lo) & ((S.Years_of_Experience <= hi) if hi is not None else True)]
        v = sub.Annual_Salary_NGN.mean() - (a + b * sub.Years_of_Experience.mean())
        return (f"actual minus predicted average salary for {lo}{'-' + str(hi) if hi is not None else '+'} years' experience",
                f"=AVERAGEIFS(tSalary[Annual_Salary_NGN]{c})-{FL.format(c=c)}", float(v), N)
    run(m, "Check where the straight line misses", [
        "For one experience band: the band's real average salary (AVERAGEIFS) minus the line's prediction at the band's "
        "average experience (FORECAST.LINEAR of an AVERAGEIFS).",
        "Positive = the line predicts too low; negative = too high.",
        "Repeat for each band: misses that change sign at the ends show the relationship bends.",
        "Note the data range too: never predict outside MIN to MAX of x."],
        [miss(21, None), miss(0, 2), miss(3, 5), miss(6, 10), miss(11, 15), miss(16, 20),
         ("the largest years of experience in the data (the model's upper limit)", "=MAX(tSalary[Years_of_Experience])",
          float(S.Years_of_Experience.max()), "dec1"),
         ("the smallest years of experience in the data", "=MIN(tSalary[Years_of_Experience])", float(S.Years_of_Experience.min()),
          "dec1")])
    m.tf("A regression on survey data proves that experience causes higher pay.", False, "Association only.")

    slide(m, "4.4.7")
    run(m, "Round the model for the reader", [
        "Slope to the nearest ₦1,000: =ROUND(SLOPE(...),-3) = ₦614,000.",
        "R² to 2 decimals: =ROUND(RSQ(...),2) = 0.67.",
        "Give n with COUNT, and one line on limits.",
        "Do the same for the other models you report."],
        [RG("SLOPE", sal, yx, rnd=-3, text="the salary slope rounded to the nearest ₦1,000"),
         RG("RSQ", sal, yx, rnd=2, text="R² of salary on experience rounded to 2 decimals"),
         RG("SLOPE", fs, att, rnd=2, text="the score-on-attendance slope rounded to 2 decimals"),
         RG("RSQ", fs, att, rnd=2, text="R² of score on attendance rounded to 2 decimals"),
         RG("INTERCEPT", sal, yx, rnd=-5, text="the salary intercept rounded to the nearest ₦100,000"),
         ("the number of respondents behind the salary model (n)", "=COUNT(tSalary[Years_of_Experience])", len(S), "int"),
         RG("STEYX", sal, yx, rnd=-3, text="the salary model's STEYX rounded to the nearest ₦1,000"),
         RG("SLOPE", bill, los, rnd=-3, text="the bill-per-extra-day slope rounded to the nearest ₦1,000"),
         RG("RSQ", bill, los, rnd=2, text="R² of bill on length of stay rounded to 2 decimals")])
    m.mc("Which belongs in an honest regression summary?", ["Finding, fit (R²), n and limits", "Only the slope",
                                                             "Every residual", "The colour of the trendline"], "A",
         "Finding, fit, sample and limits.")
