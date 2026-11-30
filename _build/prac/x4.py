"""Week 4 extras: pictures, extra summary tables, WHY IT MATTERS / COMMON MISTAKE / TIP, and module KEY POINTS.
Merged into w4.MODULES with pkit.apply_text(MODULES, x4, prefix="X")."""
import numpy as np

import pics as P
import w4a as A
import w4b as B
from pdata import mblk

ng = lambda v: f"₦{v:,.0f}"                                  # noqa: E731


def FA(*parts, title=None, result=None):
    """Formula anatomy: plain strings are punctuation, (text, label) pairs are labelled arguments."""
    return P.formula([(p, None) if isinstance(p, str) else p for p in parts], title, result=result)


# ------------------------------------------------------------------ data
RT = A.RT
_mean, _med, _sd = float(A.A.mean()), float(A.A.median()), float(A.A.std())
_typ = RT.groupby("Type").AnnualRent.median()
SC = A.SC
_fac = SC.groupby("Faculty").Total.mean()
DL = A.DL
_b, _a = np.polyfit(DL.Km, DL.ActualMins, 1)
TS = A.TS.assign(Year=A.TS.Month.str[-4:])
_yr = TS.groupby("Year").Sales_m.sum()
_ma = TS.Sales_m.rolling(3).mean()
_profit = lambda p, c, u: (p - c) * u - A.FIXED                       # noqa: E731
_scn = {k: _profit(*v) for k, v in A.SCN.items()}
_be = A.FIXED / (A.PRICE - A.COST)
_grid = [["Price \\ Units"] + [f"{u:,}" for u in A.unit_cols]] + \
        [[ng(p)] + [f"{_profit(p, A.COST, u) / 1e3:,.0f}k" for u in A.unit_cols] for p in A.price_rows]
_neg = [(i + 1, j + 1) for i, p in enumerate(A.price_rows) for j, u in enumerate(A.unit_cols) if _profit(p, A.COST, u) < 0]
Z = B.ZDF.assign(Change=lambda d: d.Q2 - d.Q1, Pct=lambda d: (d.Q2 / d.Q1 - 1).round(4))
_zchg = dict(rows=[["Zone", "Q1", "Q2", "Change", "Change %"]] + [[r.Zone, int(r.Q1), int(r.Q2), int(r.Change), float(r.Pct)]
                                                              for r in Z.itertuples()] +
             [["All", int(Z.Q1.sum()), int(Z.Q2.sum()), int(Z.Change.sum()), round(float(Z.Q2.sum() / Z.Q1.sum() - 1), 4)]],
             fmts={"Q1": "naira", "Q2": "naira", "Change": "naira", "Change %": "pct"},
             caption="A second summary: the change, in naira and in %")
_fair = [[r[0], r[1], r[2], round(r[2] / r[1], 4)] for r in B.FAIR[1:]]
_fair_all = sum(r[2] for r in B.FAIR[1:]) / sum(r[1] for r in B.FAIR[1:])
_fairblk = dict(rows=[["State", "Applicants", "Approved", "Approval rate"]] + _fair +
                [["All", sum(r[1] for r in _fair), sum(r[2] for r in _fair), round(_fair_all, 4)]],
                fmts={"Approval rate": "pct"}, caption="Approval rate per state (the comparison that reveals the gap)")
_ct = B.CT

X41 = {
    "4.1.1": dict(
        pic=P.cards([("Centre", "mean, median, mode: what is typical?"), ("Spread", "range, IQR, SD: how different?"),
                     ("Shape", "skew, outliers: anything unusual?")], "Three questions descriptive statistics answer",
                    icons=["◎", "↔", "∿"]),
        more=[mblk(RT, "Type", [("Listings", "AnnualRent", "count", "int"), ("Median", "AnnualRent", "median", "naira"),
                                ("Mean", "AnnualRent", "mean", "naira"), ("SD", "AnnualRent", "std", "naira")],
                   caption="The same 30 rents described by type", sort="Median")],
        why=f"Thirty numbers become a few that can be compared: a typical duplex ({ng(_typ['Duplex'])}) costs almost "
            f"three times a typical mini flat ({ng(_typ['Mini flat'])}).",
        mistake="Jumping to charts or models before knowing the centre and spread of the data.",
        tip="Always start an analysis with count, mean, median, min and max."),
    "4.1.2": dict(
        pic=P.hist(list(A.A), "Rents with the mean marked", bins=8, lines={"mean": "mean ₦{v:,.0f}"}, fmt="m"),
        why="The mean uses every value, so it is the basis of totals, budgets and most models.",
        mistake="Quoting the mean of skewed money data as 'what people typically pay'.",
        tip="Mean × count = total: a quick check that the mean is right."),
    "4.1.3": dict(
        pic=P.hist(list(A.A), "Median vs mean: a few expensive homes pull the mean right", bins=8,
                   lines={"median": "median ₦{v:,.0f}", "mean": "mean ₦{v:,.0f}"}, fmt="m"),
        more=[mblk(RT, "Bedrooms", [("Listings", "AnnualRent", "count", "int"), ("Median", "AnnualRent", "median", "naira"),
                                    ("Mean", "AnnualRent", "mean", "naira")], caption="Median and mean by number of bedrooms")],
        why="The median is not moved by a few extreme values, so it describes the typical case honestly.",
        mistake="Thinking the median and the mean should be equal; they differ whenever data is skewed.",
        tip="If mean > median, the data is pulled up by high values (right skew)."),
    "4.1.4": dict(
        pic=P.bars([str(k) for k in RT.Bedrooms.value_counts().sort_index().index], list(RT.Bedrooms.value_counts().sort_index()),
                   "Listings by bedrooms: the tallest bar is the mode", hl=str(int(A._m.iloc[0]))),
        why="The mode answers 'what is most common?', useful for stock, sizes and planning.",
        mistake="Using the mode for continuous money values where every value is different.",
        tip="For categories (Type, Area), a COUNTIF table or PivotTable shows the mode."),
    "4.1.5": dict(
        pic=P.box(list(A.A), "Range covers everything; the box (IQR) covers the middle half", fmt="naira"),
        why="The IQR describes the normal spread without being stretched by one extreme value.",
        mistake="Reporting the range alone, which one outlier can double.",
        tip="Report median with IQR, and mean with SD."),
    "4.1.6": dict(
        pic=P.normal(_mean, _sd, "If rents were normal: about 68% within 1 SD of the mean", xlabel="annual rent (₦)"),
        why="SD gives one number for 'how much do values usually differ from the average'.",
        mistake="Using STDEV.P on a sample; samples use STDEV.S.",
        tip="Variance is SD squared; report SD because it is in naira, not naira²."),
    "4.1.7": dict(
        pic=FA("CV = ", ("SD", "spread"), " / ", ("Mean", "size"), title="Coefficient of variation",
               result="spread relative to size, so groups of different size can be compared"),
        why="CV compares variability between groups whose averages are very different.",
        mistake="Comparing SDs directly: a bigger mean usually means a bigger SD.",
        tip="Format CV as a percentage."),
    "4.1.8": dict(
        pic=P.box(list(A.A), "Q1, median and Q3 split the rents into four equal groups", fmt="naira", annotate=True),
        why="Percentiles answer questions like 'what does the top 10% pay?' or 'what is affordable for most?'.",
        mistake="Mixing QUARTILE.INC and QUARTILE.EXC; they give slightly different answers.",
        tip="Use .INC versions to match the ToolPak and most textbooks."),
    "4.1.9": dict(
        pic=FA("Upper fence = ", ("Q3", ng(A.q3)), " + 1.5 × ", ("IQR", ng(A.q3 - A.q1)), title="The 1.5 × IQR rule",
               result=f"{ng(A.fence)}: L215 at {ng(A.outl.AnnualRent.iloc[0])} is above it"),
        why="Outliers can distort means and models; the rule flags them objectively.",
        mistake="Deleting outliers automatically; first check whether they are errors or real cases.",
        tip="Report results with and without the outlier when it matters."),
    "4.1.10": dict(
        pic=P.path(["File", "Options", "Add-ins", "Excel Add-ins > Go", "tick Analysis ToolPak"], "Enable the ToolPak",
                   result="Data > Data Analysis"),
        why="The ToolPak produces descriptive statistics, correlation and regression tables in one go.",
        mistake="Looking under COM Add-ins; the ToolPak is an Excel Add-in.",
        tip="ToolPak output is static: rerun it if the data changes."),
    "4.1.11": dict(
        pic=P.cards([("Mean, Median, Mode", "centre"), ("Standard Deviation", "spread"), ("Skewness", "> 0 = right tail"),
                     ("Standard Error", "SD / √n: precision of the mean")], "Reading the ToolPak output"),
        why="Knowing each line lets you quote the right one and ignore the rest.",
        mistake="Reporting every line of the output to a manager.",
        tip="Tick Summary statistics and Labels in first row."),
    "4.1.12": dict(
        pic=P.compare(("Weak", ["'The average rent is ₦4.1m'"]),
                      ("Honest", [f"'Typical rent {ng(_med)} (median); middle half {ng(A.q1)} to {ng(A.q3)}; one luxury "
                                  "outlier excluded'"]), "Report the right summary for the shape", tone="badgood"),
        why="Honest summaries prevent wrong decisions (budgets set on inflated averages).",
        mistake="Hiding skew or outliers to make the message simpler.",
        tip="State n, the centre, the spread and anything unusual."),
}

X42 = {
    "4.2.1": dict(
        pic=P.hist(list(A.S), "50 students' totals in bands of 10", bins=list(range(30, 101, 10))),
        more=[mblk(SC, "Faculty", [("Students", "Total", "count", "int"), ("Average", "Total", "mean", "dec1"),
                                   ("SD", "Total", "std", "dec1"), ("Lowest", "Total", "min", "int"), ("Highest", "Total", "max", "int")],
                   caption="The same distribution, faculty by faculty")],
        why=f"Split by faculty, the distribution shows Arts tightly bunched (average {_fac['Arts']:.1f}) and Law lower and "
            f"more spread out ({_fac['Law']:.1f}).",
        mistake="Looking only at the overall average and missing groups that behave differently.",
        tip="FREQUENCY or COUNTIFS per band builds the table behind a histogram."),
    "4.2.2": dict(
        pic=P.normal(float(A.S.mean()), float(A.S.std()), "Normal curve fitted to the marks", shade=(0, 75),
                     marks={75: "75"}, xlabel="total mark"),
        why="If data is roughly normal, mean and SD predict how many fall in any range.",
        mistake="Assuming money data (rents, salaries) is normal; it is usually skewed.",
        tip="NORM.DIST(x, mean, sd, TRUE) gives the share below x."),
    "4.2.3": dict(
        pic_end=P.hist(list(A.S), "What you should see", bins=list(range(30, 101, 10))),
        why="A histogram shows shape at a glance: centre, spread, skew and gaps.",
        mistake="Too few or too many bins, hiding the shape.",
        tip="Format Axis > Bin width lets you match exam bands exactly."),
    "4.2.4": dict(
        pic=P.bars(list(A._prod.index), [round(v / 1e6, 2) for v in A._prod.values], "Sales by product (₦m): a few products carry "
                   "the business", hl=list(A._prod.index[:A._n80]), horizontal=True, fmt="dec1"),
        why=f"The top {A._n80} of 12 products bring about 80% of sales: protect their stock first.",
        mistake="Treating all products equally when stock-outs on a few matter most.",
        tip="Sort descending, add a cumulative % column, and mark where it crosses 80%."),
    "4.2.5": dict(
        pic=FA("=PERCENTRANK.INC(", ("tScores[Total]", "the class"), ",", ("70", "the score"), ")", title="Percentile rank",
               result="share of the class below this score"),
        why="Percentile ranks compare a person with the group, independent of how hard the test was.",
        mistake="Reading 70% rank as 'scored 70%'.",
        tip="Band with IFS on the rank: top 10%, next 40%, …"),
    "4.2.6": dict(
        pic=P.normal(float(A.S.mean()), float(A.S.std()), "z = (value − mean) / SD: distance in SDs",
                     marks={float(A.S.max()): f"top z = {(A.S.max() - A.S.mean()) / A.S.std():.2f}",
                            float(A.S.min()): f"low z = {(A.S.min() - A.S.mean()) / A.S.std():.2f}"}, xlabel="total mark"),
        why="z-scores put different scales on one ruler and flag unusual values (|z| > 2).",
        mistake="Comparing raw scores from tests with very different averages.",
        tip="STANDARDIZE(x, mean, sd) computes z directly."),
    "4.2.7": dict(
        pic=P.matrix("Outliers?", "Shape", [("Symmetric, no outliers", "mean + SD, normal curve"),
                                           ("Symmetric, outliers", "median + IQR, box plot"),
                                           ("Skewed", "median + IQR, histogram"), ("Skewed + outliers", "median + IQR, box plot")],
                     "Choose the summary from the shape"),
        why="The right summary tells the truth about the data; the wrong one misleads.",
        mistake="Always using mean and SD out of habit.",
        tip="Look at the histogram first, then choose."),
}

X43 = {
    "4.3.1": dict(
        pic=P.cards([("r near +1", "rise together"), ("r near 0", "no straight-line link"), ("r near −1", "one rises, other falls")],
                    "Reading r", icons=["↗", "→", "↘"]),
        why="r gives one number for how strongly two measures move together.",
        mistake="Reading r = 0 as 'no relationship'; there may be a curved one.",
        tip="Rough guide: |r| > 0.7 strong, 0.3-0.7 moderate, < 0.3 weak."),
    "4.3.2": dict(
        more=[mblk(DL, "City", [("Deliveries", "Km", "count", "int"), ("Avg km", "Km", "mean", "dec1"),
                                ("Avg minutes", "ActualMins", "mean", "dec1"), ("Avg rating", "Rating", "mean", "dec2")],
                   caption="The same deliveries by city: longer average trips, longer average times")],
        why="The city summary shows the same pattern as r: Abuja has the longest trips and the longest times.",
        mistake="Computing CORREL on columns with blanks or text, which shifts the pairs.",
        tip="CORREL(x, y) = CORREL(y, x): order does not matter."),
    "4.3.3": dict(
        pic=P.sheet([["", "Km", "Mins", "Fee", "Rating"], ["Km", "1", f"{DL.Km.corr(DL.ActualMins):.2f}", "1.00", f"{DL.Km.corr(DL.Rating):.2f}"],
                     ["Mins", "", "1", f"{DL.ActualMins.corr(DL.Fee):.2f}", f"{DL.ActualMins.corr(DL.Rating):.2f}"],
                     ["Fee", "", "", "1", f"{DL.Fee.corr(DL.Rating):.2f}"]], [(1, 3)], "Correlation matrix (upper triangle)",
                    good=[(1, 2)], note="Green: strong and useful. Red: exactly 1 because fee is priced by distance (same information)."),
        why="A matrix shows every pair at once, revealing duplicates and surprises.",
        mistake="Treating r = 1.00 between two inputs as a finding; it means they carry the same information.",
        tip="Read only one triangle; the other is a mirror."),
    "4.3.4": dict(
        pic=P.path(["Data", "Data Analysis", "Correlation", "Input range with labels"], "ToolPak correlation",
                   result="the whole matrix in one go"),
        why="Saves writing many CORREL formulas for big matrices.",
        mistake="Including ID columns in the input range.",
        tip="Put the numeric columns next to each other before running it."),
    "4.3.5": dict(
        pic=P.scatter(list(A._fm.FertiliserKg), list(A._fm.YieldTonnes), "One unusual farm (red) changes r",
                      mark=len(A._fm) - 1, xlabel="fertiliser (kg)", ylabel="yield (t)"),
        why="A single point can create or hide a correlation; the scatter shows it, r does not.",
        mistake="Reporting r without ever looking at the scatter.",
        tip="Compute r with and without the suspicious point."),
    "4.3.6": dict(
        pic=P.scatter(list(A.HEAT.Fans), list(A.HEAT.ColdDrinks), "Fans and cold drinks rise together…",
                      xlabel="fans sold", ylabel="cold drinks sold", note="…but neither causes the other"),
        why="Acting on a false cause wastes money (e.g. promoting fans to sell drinks).",
        mistake="Writing 'X increases Y' from a correlation.",
        tip="Ask: could something else drive both?"),
    "4.3.7": dict(
        pic=P.tree("Heat (temperature)", [("Fans sold", f"r = {A.HEAT.MaxTempC.corr(A.HEAT.Fans):.2f} with heat"),
                                          ("Cold drinks sold", f"r = {A.HEAT.MaxTempC.corr(A.HEAT.ColdDrinks):.2f} with heat")],
                   "A confounder drives both"),
        why="Spotting the confounder explains the correlation correctly.",
        mistake="Ignoring season, size or location, the usual confounders in business data.",
        tip="Compare within one season or one store to remove the confounder."),
    "4.3.8": dict(
        pic=P.compare(("Weak", ["'Longer trips cause late deliveries'"]),
                      ("Responsible", [f"'Distance and time are strongly related (r = {A.r_km:.2f}, n = {len(DL)}); traffic "
                                       "and waiting also matter'"]), "Report correlation responsibly", tone="badgood"),
        why="Careful wording keeps decisions grounded in what the data can show.",
        mistake="Leaving out n; r from 8 points is far less reliable than from 80.",
        tip="State r, n, and one possible other cause."),
}

X44 = {
    "4.4.1": dict(
        pic=P.scatter(list(DL.Km), list(DL.ActualMins), "The regression line: the best straight line through the points",
                      xlabel="km", ylabel="minutes"),
        why="Regression turns a relationship into a formula you can use to predict.",
        mistake="Fitting a straight line to a clearly curved pattern.",
        tip="Right-click a series > Add Trendline > Display Equation."),
    "4.4.2": dict(
        pic=P.cards([("SLOPE()", "minutes per km"), ("INTERCEPT()", "minutes at 0 km"), ("RSQ()", "share explained"),
                     ("ToolPak Regression", "all of these + tests")], "Two ways to fit the line"),
        why="Formulas update with the data; the ToolPak gives the full table once.",
        mistake="Swapping x and y in SLOPE (known_y's come first).",
        tip="SLOPE(y, x): think 'rise over run'."),
    "4.4.3": dict(
        pic=FA("Minutes = ", (f"{_a:.1f}", "intercept: fixed time (loading, parking)"), " + ", (f"{_b:.2f}", "slope: minutes per km"),
               " × km", title="The regression equation"),
        why="Each coefficient has a business meaning you can explain to a manager.",
        mistake="Interpreting the intercept outside the data (a 0 km delivery is not real).",
        tip="Read the slope as 'each extra km adds about … minutes'."),
    "4.4.4": dict(
        pic=P.bars(["Explained by distance", "Other (traffic, waiting…)"], [round(A.r2v * 100, 1), round((1 - A.r2v) * 100, 1)],
                   "R²: how much of the variation the model explains (%)", fmt="dec1"),
        why="R² tells you how far to trust predictions.",
        mistake="Chasing R² = 1; real business data always has unexplained variation.",
        tip="R² = r² for simple regression: a quick check."),
    "4.4.5": dict(
        pic=FA("= ", (f"{_a:.1f}", "intercept"), " + ", (f"{_b:.2f}", "slope"), " × ", ("8", "km"), title="Predict an 8 km delivery",
               result=f"about {_a + _b * 8:.0f} minutes"),
        why="Predictions set customer promises and staffing plans.",
        mistake="Promising the predicted time exactly; add a margin for the unexplained part.",
        tip="FORECAST.LINEAR(8, mins, km) gives the same result."),
    "4.4.6": dict(
        pic=P.compare(("Inside the data", [f"{DL.Km.min():.1f}-{DL.Km.max():.1f} km", "Predictions are reasonable"]),
                      ("Outside (extrapolation)", ["300 km", "Highways, fuel stops: the line no longer applies"]),
                      "Predict only inside the data range"),
        why="Extrapolated predictions can be wildly wrong while looking precise.",
        mistake="Using a model for cases it never saw (new city, new vehicle).",
        tip="Write the valid range next to the equation."),
    "4.4.7": dict(
        pic=P.cards([("Equation", f"Minutes = {_a:.1f} + {_b:.2f} × km"), ("Fit", f"R² = {A.r2v:.2f}, n = {len(DL)}"),
                     ("Range", f"{DL.Km.min():.1f}-{DL.Km.max():.1f} km"), ("Caveat", "traffic not included")],
                    "Everything a regression report needs"),
        why="A complete report lets readers judge how far to trust the model.",
        mistake="Reporting the equation without R² or the range.",
        tip="Keep it to one sentence plus the four facts."),
}

X45 = {
    "4.5.1": dict(
        more=[mblk(TS, "Year", [("Months", "Sales_m", "count", "int"), ("Total (₦m)", "Sales_m", "sum", "dec1"),
                                ("Average (₦m)", "Sales_m", "mean", "dec1"), ("Best month (₦m)", "Sales_m", "max", "dec1")],
                   caption="The 36 months summarised by year")],
        why=f"The yearly totals confirm the growth the line shows: ₦{_yr['2023']:.0f}m → ₦{_yr['2024']:.0f}m → ₦{_yr['2025']:.0f}m.",
        mistake="Mixing months with different numbers of trading days without noting it.",
        tip="Add a t column (1, 2, 3 …) for trend formulas."),
    "4.5.2": dict(
        pic=FA("=SLOPE(", ("tMonthly[Sales_m]", "y: sales"), ",", ("tMonthly[t]", "x: month number"), ")", title="Trend per month",
               result=f"about ₦{A._sl:.2f}m more every month"),
        why="The trend tells you whether the business is growing, flat or shrinking underneath the noise.",
        mistake="Judging trend from the last two months only.",
        tip="Use a year or more of data for a trend."),
    "4.5.3": dict(
        pic=P.bars(["December", "Other months"], [round(A._dec, 1), round(A._oth, 1)], "Average monthly sales (₦m)", hl="December",
                   fmt="dec1"),
        why="Seasonal peaks need stock, cash and staff planned months ahead.",
        mistake="Calling a December spike 'growth'.",
        tip="Compare each month with the same month last year."),
    "4.5.4": dict(
        pic=P.line(list(TS.Month.str[:3] + " " + TS.Month.str[-2:]), [list(TS.Sales_m), [float("nan")] * 2 + [round(v, 1) for v in _ma[2:]]],
                   "3-month moving average smooths the spikes", names=["Monthly sales (₦m)", "3-month average"]),
        why="Smoothing reveals the underlying direction hidden by monthly ups and downs.",
        mistake="A moving average lags behind turning points; it is not a forecast.",
        tip="Use 12 months to remove seasonality completely."),
    "4.5.5": dict(
        pic=P.compare(("FORECAST.LINEAR", ["Straight line", "Ignores the December spike"]),
                      ("FORECAST.ETS", ["Trend + season", "Repeats the December pattern"]), "Two forecasting functions",
                      tone="neutral"),
        why="Using a method that sees the season gives better plans for seasonal businesses.",
        mistake="Feeding ETS dates with gaps or duplicates, causing errors.",
        tip="Data > Forecast Sheet builds an ETS chart with a confidence band."),
    "4.5.6": dict(
        pic=FA("MAPE = AVERAGE(", ("|actual − forecast|", "size of each miss"), " / ", ("actual", "as a share"), ")",
               title="Forecast accuracy"),
        why="Measured accuracy shows how much to trust (and how much buffer to plan for).",
        mistake="Judging a forecast by how good the chart looks.",
        tip="Test on months the model did not see (hold-out)."),
    "4.5.7": dict(
        pic=P.cards([("Forecast line", "the most likely value"), ("Upper bound", "a high but plausible value"),
                     ("Lower bound", "a low but plausible value")], "A forecast is a range"),
        why="Plans should cope with the band, not just the line.",
        mistake="Dropping the band to make the chart look neater.",
        tip="95% is the default confidence; 80% gives a narrower, more practical band."),
    "4.5.8": dict(
        pic=P.cards([("The past repeats", "breaks with shocks"), ("Patterns are stable", "breaks with new competitors"),
                     ("Data is complete", "breaks with missing months")], "Every forecast assumes…", icons=["⟲", "≈", "✓"]),
        why="Knowing the assumptions tells you when to stop trusting the forecast.",
        mistake="Using a pre-shock forecast after prices or policies changed.",
        tip="Write the assumptions under every forecast chart."),
    "4.5.9": dict(
        pic=P.matrix("Seasonal pattern?", "Trend?", [("Trend, no season", "FORECAST.LINEAR"), ("Trend + season", "FORECAST.ETS"),
                                                    ("Flat, no season", "moving average"), ("Flat + season", "FORECAST.ETS")],
                     "Choose the method from the pattern"),
        why="Simple methods for simple series; ETS when season matters.",
        mistake="Using the fanciest method for every series.",
        tip="Plot the series first; the picture chooses the method."),
}

X46 = {
    "4.6.1": dict(
        pic=FA("Profit = (", ("Price", ng(A.PRICE)), " − ", ("Cost", ng(A.COST)), ") × ", ("Units", f"{A.UNITS:,}"), " − ",
               ("Fixed", ng(A.FIXED)), title="The bakery model", result=f"Profit = {ng(_profit(A.PRICE, A.COST, A.UNITS))}"),
        why="What-if analysis turns a model into answers for 'what happens if…?' questions.",
        mistake="Typing numbers inside formulas, so inputs cannot be changed.",
        tip="Inputs in their own cells, coloured yellow; formulas point at them."),
    "4.6.2": dict(
        pic=P.path(["Data", "What-If Analysis", "Goal Seek", "Set profit to 0 by changing Units"], "Goal Seek",
                   result=f"break-even ≈ {_be:,.0f} loaves"),
        why="Goal Seek answers 'how many do we need to…?' instantly.",
        mistake="Setting a cell that has no formula; Goal Seek needs a formula cell.",
        tip="Round up: you cannot sell 0.4 of a loaf."),
    "4.6.3": dict(
        pic=P.compare(("Goal Seek", ["One input", "One target", "One answer"]),
                      ("Data Tables / Scenarios", ["Many inputs", "Many answers at once"]), "When Goal Seek is not enough",
                      tone="neutral"),
        why="Choosing the right tool avoids running Goal Seek twenty times.",
        mistake="Expecting Goal Seek to remember its result; it just changes the input cell.",
        tip="Note the original input value before running Goal Seek."),
    "4.6.4": dict(
        pic=P.bars([ng(p) for p in A.price_rows], [_profit(p, A.COST, A.UNITS) for p in A.price_rows],
                   f"Profit at each price ({A.UNITS:,} loaves)", hl=ng(A.PRICE), fmt="naira"),
        why="One table shows how sensitive profit is to a single input.",
        mistake="Putting the input values in the wrong orientation for the Column input cell.",
        tip="Column of values → Column input cell; row of values → Row input cell."),
    "4.6.5": dict(
        pic=P.sheet(_grid, _neg, "Two-variable data table: profit (₦) for price × units", good=[(3, 2)],
                    note="Red: loss. Green: today's base case."),
        why="Two inputs at once show combinations, not just single changes.",
        mistake="Editing a cell inside the table result; it is one array and cannot be changed in part.",
        tip="Set calculation to Automatic except Data Tables if workbooks get slow."),
    "4.6.6": dict(
        pic=P.sheet(_grid, _neg, "Reading the sensitivity table", good=[(5, 3)],
                    note=f"{len(_neg)} loss-making combinations (red); best in green."),
        why="Managers see the safe zone and the danger zone in one grid.",
        mistake="Reading only the best cell; the losses show the risk.",
        tip="Conditional formatting (red < 0) makes the danger zone visible."),
    "4.6.7": dict(
        pic=P.cards([("Worst", "₦1,100 price, ₦800 cost, 1,800 units"), ("Base", f"{ng(A.PRICE)} price, {ng(A.COST)} cost, "
                     f"{A.UNITS:,} units"), ("Best", "₦1,300 price, ₦720 cost, 3,000 units")], "Scenarios change all inputs together",
                    colors=["#B03A2E", "#0E6E6E", "#3D7A2A"]),
        why="Real futures change several things at once; scenarios keep them consistent.",
        mistake="Combining the best price with the best volume when they cannot happen together.",
        tip="Name input cells so the summary report shows names, not addresses."),
    "4.6.8": dict(
        pic=P.bars(list(_scn), list(_scn.values()), "Profit (₦) under each scenario", colors=["#B03A2E", "#0E6E6E", "#3D7A2A"]),
        why="The range of outcomes shows the owner the risk as well as the plan.",
        mistake="Presenting only the base case.",
        tip="Scenario Manager > Summary creates the comparison sheet."),
    "4.6.9": dict(
        pic=P.cards([("Inputs", "what was changed"), ("Assumptions", "where numbers came from"), ("Date", "when it was run"),
                     ("Author", "who to ask")], "Document every what-if"),
        why="Undocumented models cannot be checked, repeated or trusted.",
        mistake="Leaving old scenarios with no note of which is current.",
        tip="Keep a Notes sheet at the front of every model."),
}

X47 = {
    "4.7.1": dict(
        pic=P.compare(("Table only", ["Reader must find the point", "Decision delayed"]),
                      ("Story", ["Context → finding → action", "Decision made"]), "Numbers inform; stories persuade"),
        why="Analysis only matters if someone acts on it.",
        mistake="Presenting everything you found instead of what matters.",
        tip="Ask: what do I want them to DO after this?"),
    "4.7.2": dict(
        pic=P.flow([("Setup", "where we are"), ("Conflict", "what changed / the problem"), ("Resolution", "what to do")],
                   "Three acts"),
        why="A familiar structure makes any update easy to follow.",
        mistake="Starting with methods and ending with the finding.",
        tip="Rehearse it in three sentences first."),
    "4.7.3": dict(
        pic=P.bars(list(Z.Zone), [round(v * 100, 1) for v in Z.Pct], "Q2 vs Q1 change by zone (%)", hl=B.WZ, fmt="dec1"),
        more=[_zchg],
        why=f"The change table finds the headline: every zone grew except {B.WZ}, which fell {abs(B.WC):.0%}.",
        mistake="Headlining the total (+35%) and hiding the exception that needs action.",
        tip="The headline is usually the exception, not the average."),
    "4.7.4": dict(
        pic=P.stack([("Headline", "one sentence"), ("Key points", "three bullets"), ("Evidence", "charts and tables"),
                     ("Detail", "appendix")], "Message hierarchy", pyramid=True),
        why="Readers who stop early still get the main point.",
        mistake="Burying the headline in paragraph three.",
        tip="If you only had one line, what would it say?"),
    "4.7.5": dict(
        pic=P.cards([("CEO", "the decision"), ("Manager", "the trend + the exception"), ("Analyst", "the full table + method")],
                    "Same data, different depth"),
        why="Matching depth to the audience respects their time and needs.",
        mistake="Showing analysts' tables to executives.",
        tip="Prepare the detail as backup, not as the main slide."),
    "4.7.6": dict(
        pic=P.compare(("Describes", ["'Sales by zone, Q1 vs Q2'"]), ("States the finding", [f"'{B.WZ} is the only zone that fell in Q2'"]),
                      "Titles that state the finding", tone="badgood"),
        why="A finding title tells the reader what to see before they look.",
        mistake="Neutral titles that make the reader do the analysis.",
        tip="Write the title last, after you know the message."),
    "4.7.7": dict(
        pic=P.bars(list(Z.Zone), [int(v) for v in Z.Q2], f"Q2 sales: the callout goes on {B.WZ}", hl=B.WZ, fmt="m"),
        why="One highlight directs attention to the point of the story.",
        mistake="Highlighting several bars, so none stands out.",
        tip="Grey everything else; colour only the bar that matters."),
    "4.7.8": dict(
        pic=P.compare(("Axis starts high", ["Small gaps look huge", "Readers misled"]), ("Axis starts at 0", ["Proportional bars",
                                                                                                         "Honest"]),
                      "Avoid misleading presentations"),
        why="Trust lost to one misleading chart is hard to win back.",
        mistake="Cherry-picking a period that flatters the result.",
        tip="Show the full period and start bars at zero."),
    "4.7.9": dict(
        pic=P.flow([("Headline", "the finding"), ("Evidence", "the numbers"), ("Action", "what to do and by when")],
                   "Written narrative in three parts"),
        why="A clear written structure works in emails, reports and slide notes.",
        mistake="Evidence without an action.",
        tip="Every paragraph starts with its point."),
}

X48 = {
    "4.8.1": dict(
        pic=P.stack([("Executive summary", "half a page"), ("Findings", "1-2 pages"), ("Method", "short"), ("Appendix", "detail")],
                    "Report structure", pyramid=False),
        why="Most readers stop after the summary, so it must carry the message.",
        mistake="A long introduction before any result.",
        tip="Write the summary last."),
    "4.8.2": dict(
        pic=FA('="Sales grew "&', ('TEXT(G,"0%")', "growth from the data"), '&" in Q2; "&', ("WZ", "the exception"), '&" fell."',
               title="A formula that writes the summary sentence"),
        why="Formula-built sentences stay correct when the data is refreshed.",
        mistake="Typing numbers into the summary that later disagree with the tables.",
        tip="TEXT() formats the numbers inside the sentence."),
    "4.8.3": dict(
        pic=P.compare(("Crowded", ["Tight margins, no spacing", "Readers skim"]), ("White space", ["Room around key numbers",
                                                                                                  "Readers focus"]),
                      "White space is not wasted space"),
        why="Space directs attention to what matters.",
        mistake="Shrinking fonts to fit more on a page.",
        tip="Use row heights and blank columns as margins."),
    "4.8.4": dict(
        pic=P.cards([("Right-align numbers", "digits line up"), ("Thousands separators", "₦1,482,660"), ("Bold total", "the key figure"),
                     ("Light borders", "or none")], "Report table design"),
        why="Well-designed tables are read correctly and quickly.",
        mistake="Centred numbers and heavy grid borders.",
        tip="Same number of decimals in a column."),
    "4.8.5": dict(
        pic=P.path(["Page Layout", "Print Titles", "Rows to repeat: $1:$1", "Fit to 1 page wide"], "Page setup",
                   result="headers on every printed page"),
        why="Printed tables without headers are unreadable after page 1.",
        mistake="Letting columns spill onto a second page width.",
        tip="Check Page Break Preview before printing."),
    "4.8.6": dict(
        pic=P.compare(("PDF", ["For readers", "Looks the same everywhere", "Cannot be edited by accident"]),
                      ("XLSX", ["For analysts", "Formulas and data"]), "Send the right file", tone="neutral"),
        why="PDFs keep layout fixed and protect the numbers.",
        mistake="Emailing a workbook with hidden sheets of sensitive data.",
        tip="File > Export > PDF > Options: choose the sheets."),
    "4.8.7": dict(
        pic=P.compare(("Bad names", ["report_final_FINAL2.xlsx"]), ("Good names", ["SalesReport_2025-Q2_v03.xlsx"]),
                      "Version control in file names", tone="badgood"),
        why="Everyone knows which version is current and when it was made.",
        mistake="Overwriting the last version so changes cannot be traced.",
        tip="Date as yyyy-mm-dd sorts correctly."),
    "4.8.8": dict(
        pic=P.cards([("Totals tie", "table = headline"), ("Labels", "units and period"), ("Spelling", "names, places"),
                     ("Fresh eyes", "someone else reads it")], "Review before sending", icons=["=", "Aa", "✓", "◉"]),
        why="One mismatch between a table and a sentence undermines the whole report.",
        mistake="Reviewing your own work only.",
        tip="Read the summary aloud; errors become obvious."),
}

X49 = {
    "4.9.1": dict(
        pic=P.flow([("Answer first", "the headline"), ("Evidence", "2-3 slides"), ("Ask", "the decision you need")],
                   "Presentation structure"),
        why="Audiences remember the beginning and the end.",
        mistake="Saving the conclusion for the last slide.",
        tip="Tell them the answer in the first minute."),
    "4.9.2": dict(
        pic=P.compare(("Topic title", ["'Q2 sales'"]), ("Message title", [f"'Q2 sales up {B.G:.0%}, but {B.WZ} fell'"]),
                      "One message per slide", tone="badgood"),
        why="Reading only the slide titles should tell the whole story.",
        mistake="Two messages fighting on one slide.",
        tip="If you need 'and' in the title, split the slide."),
    "4.9.3": dict(
        pic=P.cards([("Big fonts", "≥ 18 pt on charts"), ("Few bars", "≤ 7 categories"), ("High contrast", "dark on light"),
                     ("Direct labels", "no tiny legends")], "Charts that survive a projector"),
        why="What looks fine on a laptop disappears on a projector.",
        mistake="Pasting a dense dashboard straight onto a slide.",
        tip="Test from the back of the room."),
    "4.9.4": dict(
        pic=P.compare(("Dense", ["Paragraphs on the slide", "Audience reads, stops listening"]),
                      ("Light", ["One line + one chart", "Audience listens"]), "Text density"),
        why="People cannot read and listen at the same time.",
        mistake="Using the slides as your script.",
        tip="Under about 30 words per slide; details go in the notes."),
    "4.9.5": dict(
        pic=P.path(["View", "Slide Master", "fonts, colours, logo"], "Slide master", result="every slide consistent"),
        why="Consistency lets the audience focus on the content.",
        mistake="Formatting each slide by hand.",
        tip="Use the same colour system as the dashboard (3.8.5)."),
    "4.9.6": dict(
        pic=P.sheet([["Zone", "Q1", "Q2"]] + [[r.Zone, f"{r.Q1 / 1e6:.2f}m", f"{r.Q2 / 1e6:.2f}m"] for r in Z.itertuples()],
                    [(list(Z.Zone).index(B.WZ) + 1, 0), (list(Z.Zone).index(B.WZ) + 1, 1), (list(Z.Zone).index(B.WZ) + 1, 2)],
                    "Tables on slides: few rows, one highlight"),
        why="A highlighted row links the table to the headline.",
        mistake="Pasting a 40-row table onto a slide.",
        tip="Round to millions on slides."),
    "4.9.7": dict(
        pic=P.cards([("Why did it fall?", "prepared answer + backup slide"), ("Is the data right?", "control totals"),
                     ("What do you recommend?", "the ask, again")], "Prepare for questions"),
        why="Prepared answers turn hard questions into credibility.",
        mistake="Guessing when you do not know; say you will check and follow up.",
        tip="Keep backup slides after the final slide."),
    "4.9.8": dict(
        pic=FA("Minutes = ", ("Slides", "count"), " × ", ("Minutes per slide", "about 1-2"), title="Timing a presentation"),
        why="Running over loses the audience and the decision.",
        mistake="Rehearsing silently, which is always faster than speaking.",
        tip="Rehearse aloud with a timer."),
    "4.9.9": dict(
        pic=P.cards([("PDF backup", "fonts and layout safe"), ("Embedded fonts", "File > Options > Save"), ("Offline copy", "USB / phone"),
                     ("Alt text", "accessible charts")], "A robust deck"),
        why="Technical failures should not stop the message.",
        mistake="Relying on internet access in the meeting room.",
        tip="Arrive early and test on the actual projector."),
    "4.9.10": dict(
        pic=P.flow([("Headline", "say it plainly"), ("Evidence", "point at the chart"), ("Ask", "a clear decision")],
                   "Delivery in three beats"),
        why="A clear ask turns a presentation into a decision.",
        mistake="Ending with 'any questions?' and no ask.",
        tip="End with: 'I recommend … Can we agree today?'"),
}

X410 = {
    "4.10.1": dict(
        pic=P.cards([("Trace", "where numbers come from"), ("Check", "errors and inconsistencies"), ("Protect", "stop accidental "
                     "changes"), ("Automate", "repeat safely")], "The audit toolkit"),
        why="Spreadsheet errors have cost companies millions; auditing catches them first.",
        mistake="Assuming formulas are right because they show no error.",
        tip="Audit any model before it supports a big decision."),
    "4.10.2": dict(
        pic=P.flow([("Precedents", "cells this formula uses"), ("Formula", "Profit"), ("Dependents", "cells that use it")],
                   "Trace the arrows both ways"),
        why="Arrows show the logic of a model visually.",
        mistake="Forgetting to Remove Arrows, cluttering the sheet.",
        tip="Ctrl+[ jumps to precedents."),
    "4.10.3": dict(
        pic=P.compare(("Show Formulas (Ctrl+`)", ["See every formula at once"]), ("Evaluate Formula", ["Step through one formula"])
                      , "Look inside formulas", tone="neutral"),
        why="Seeing formulas reveals hard-coded numbers and wrong references.",
        mistake="Hard-coded numbers inside formulas (=B2*0.075).",
        tip="Press Ctrl+` again to switch back."),
    "4.10.4": dict(
        pic=P.sheet([["Month", "Diesel (₦)"], ["Jan", "184,000"], ["Feb", "176,500"], ["Mar", "203000"], ["Apr", "191,200"]],
                    [(3, 1)], "A number stored as text is skipped by SUM",
                    note="Error Checking flags it with a green triangle; Watch Window keeps the total in view."),
        why="One text number silently understates totals.",
        mistake="Ignoring green triangles.",
        tip="Formulas > Watch Window keeps key cells visible while you edit."),
    "4.10.5": dict(
        pic=P.flow([("Unlock input cells", "Format Cells > Protection"), ("Protect Sheet", "Review tab"), ("Users edit inputs only",
                    "formulas safe")], "Protect formulas, allow inputs"),
        why="Protection stops accidental damage to formulas.",
        mistake="Thinking sheet protection is security; it is easily removed.",
        tip="Protect Workbook structure to stop sheets being deleted."),
    "4.10.6": dict(
        pic=P.path(["View", "Macros", "Record Macro", "do the steps", "Stop Recording"], "Record a macro",
                   result="the steps replay with one click"),
        why="Repeated formatting or tidying becomes a single click.",
        mistake="Saving as .xlsx, which deletes macros; use .xlsm.",
        tip="Use relative references for macros that work anywhere."),
    "4.10.7": dict(
        pic=P.cards([("Macro", "name"), ("Does", "what it changes"), ("Author", "who to ask"), ("Date", "when")],
                    "Document every macro"),
        why="Undocumented automation becomes a risk when its author leaves.",
        mistake="Running macros from unknown sources.",
        tip="Keep a Macros log sheet in the workbook."),
}

X411 = {
    "4.11.1": dict(
        pic=P.compare(("Good at", ["Drafting formulas and SQL", "Explaining code", "Wording summaries"]),
                      ("Bad at", ["Knowing your data", "Exact arithmetic", "Admitting it is wrong"]), "AI co-pilot: a fast, careless "
                      "assistant", tone="goodbad"),
        why="Knowing the limits lets you use AI safely and productively.",
        mistake="Accepting AI answers because they sound confident.",
        tip="Treat every AI answer as a draft to check."),
    "4.11.2": dict(
        pic=P.stack([("Role", "you are an Excel analyst"), ("Context", "table name, columns, types"), ("Task", "what to produce"),
                     ("Constraints", "Excel 2021, no macros"), ("Format", "formula only, with explanation")], "Prompt structure",
                    pyramid=False),
        why="Each part removes a guess the AI would otherwise make.",
        mistake="One-line prompts like 'make a formula for sales'.",
        tip="Save good prompts as templates."),
    "4.11.3": dict(
        pic=P.schema([("tSales", ["OrderDate (date)", "Store (text)", "Category (text)", "Qty (number)", "Sales (₦)"])], [],
                     "A schema prompt: names and types, no data"),
        why="The AI writes correct formulas without seeing any real rows.",
        mistake="Pasting the actual data (with customer details) into the AI.",
        tip="Give names, types and a made-up example row."),
    "4.11.4": dict(
        pic=P.flow([("AI formula", "draft"), ("Test on known rows", "check by hand"), ("Accept or fix", "only then")],
                   "Test every AI formula"),
        why="Formulas that look right can use the wrong range or condition.",
        mistake="Testing on the whole table where errors hide in the total.",
        tip="Filter a few rows and compare with a manual SUM."),
    "4.11.5": dict(
        pic=P.compare(("AI's SQL", ["One store's March total"]), ("Excel SUMIFS", ["Same store, same month"]), "Cross-check SQL with Excel",
                      tone="neutral", mid="="),
        why="Two methods agreeing is strong evidence the query is right.",
        mistake="Running AI-written UPDATE or DELETE statements on real data.",
        tip="Only run SELECT queries from AI without review."),
    "4.11.6": dict(
        pic=P.flow([("Paste the formula", "no data"), ("AI explains", "in plain words"), ("Evaluate Formula", "confirm step by step")],
                   "Use AI to understand, Excel to confirm"),
        why="Explanations speed up learning inherited workbooks.",
        mistake="Trusting the explanation without stepping through the formula.",
        tip="Ask the AI to explain one function at a time."),
    "4.11.7": dict(
        pic=P.compare(("Without numbers", ["AI invents figures"]), ("With your numbers", ["AI only words them"])
                      , "Give AI the numbers; let it write", tone="badgood"),
        why="Supplying verified numbers stops the AI from making them up.",
        mistake="Asking 'write a summary of our Q2 sales' with no data.",
        tip="Check every number in the AI draft against your tables."),
    "4.11.8": dict(
        pic=P.compare(("Allowed", ["Schemas, made-up rows", "Public data", "Aggregated totals"]),
                      ("Not allowed", ["Names, phones, account numbers", "Health records", "Confidential plans"]),
                      "What may go into an AI tool", tone="goodbad"),
        why="Once pasted, data may be stored or used to train models: you cannot take it back.",
        mistake="Pasting a customer list 'just to clean it'.",
        tip="Follow your organisation's AI policy and the NDPA (4.13)."),
    "4.11.9": dict(
        pic=P.cards([("Hallucination", "invented functions or facts"), ("Old knowledge", "outdated features"),
                     ("Arithmetic slips", "wrong totals"), ("No context", "does not know your business")], "AI limitations"),
        why="Each limitation is a reason to verify.",
        mistake="Using AI arithmetic instead of Excel's.",
        tip="Let Excel calculate; let AI describe."),
    "4.11.10": dict(
        pic=P.flow([("You", "define the question"), ("AI", "drafts"), ("You", "test and verify"), ("You", "sign off")],
                   "AI-assisted workflow: you own the result"),
        why="AI speeds up drafting; responsibility stays with the analyst.",
        mistake="Skipping verification when deadlines are tight.",
        tip="Log AI use in the audit trail (4.12.5)."),
}

X412 = {
    "4.12.1": dict(
        pic=P.compare(("Looks like", ["A confident, well-formatted answer"]), ("Actually", ["Invented numbers or functions"]),
                      "A hallucination looks exactly like a correct answer", tone="neutral"),
        why="Only checking catches hallucinations; style gives no clue.",
        mistake="Trusting answers that include citations without opening them.",
        tip="Ask for a formula, not a final number, then compute it yourself."),
    "4.12.2": dict(
        pic=P.flow(["Recompute the total", "Spot-check rows", "Check the logic", "Sign off"], "Verification protocol", colors="mono"),
        why=f"Recomputing reveals the AI's total of {ng(B.AI_TOTAL)} left out {B._skip.Store}.",
        mistake="Checking only that the answer 'looks about right'.",
        tip="A difference equal to one row's value means a row was skipped."),
    "4.12.3": dict(
        pic=FA("Check = ", ("SUM(AI summary)", "AI's parts"), " − ", ("SUM(source)", "the truth"), title="Control total",
               result="must be 0; anything else means rows were lost or added"),
        why="Control totals are the fastest test of any summary, human or AI.",
        mistake="Accepting a summary whose parts do not add up to the source.",
        tip="Put the check cell next to every summary table."),
    "4.12.4": dict(
        pic=P.compare(("AI average", ["skips the blank row", "looks plausible"]), ("Correct average", ["AVERAGE on the full column"]),
                      "Plausible but wrong", tone="badgood"),
        why="Errors that look reasonable are the dangerous ones.",
        mistake="Checking only extreme answers.",
        tip="Compare against a quick estimate before accepting."),
    "4.12.5": dict(
        pic=P.sheet([["Date", "Tool", "Prompt (short)", "Used for", "Checked by"], ["2025-07-02", "Copilot", "SUMIFS by zone",
                                                                                      "Q2 table", "A. Okafor"]], None,
                    "AI audit trail", good=[(1, 4)]),
        why="A log shows what AI did and who checked it.",
        mistake="No record, so nobody can trace a wrong number later.",
        tip="One row per AI-assisted step."),
    "4.12.6": dict(
        pic=P.cards([("You cannot explain it", "discard"), ("It fails the control total", "discard or redo"),
                     ("It uses data you cannot verify", "discard")], "When to throw it away"),
        why="Fixing an answer you do not understand is riskier than starting again.",
        mistake="Patching AI output until it 'works'.",
        tip="Rebuild with a clearer prompt or by hand."),
    "4.12.7": dict(
        pic=P.flow([("AI drafted", "not responsible"), ("You verified", "responsible"), ("Your name on it", "accountable")],
                   "Responsibility stays with you"),
        why="'The AI said so' is never a defence.",
        mistake="Signing off work you did not check.",
        tip="Sign only what you can explain line by line."),
    "4.12.8": dict(
        pic=P.cards([("Totals", "tie to source"), ("Rows", "none missing"), ("Logic", "formulas checked"), ("Wording", "numbers match"),
                     ("Log", "AI use recorded")], "Verification checklist", icons=["∑", "#", "ƒ", "Aa", "≡"]),
        why="A checklist makes verification routine, not optional.",
        mistake="Skipping checks under time pressure.",
        tip="Attach the ticked checklist to the report."),
}

X413 = {
    "4.13.1": dict(
        pic=P.cards([("Real people", "behind every row"), ("Legal duty", "NDPA 2023"), ("Trust", "lost once, hard to regain")],
                    "Why data ethics matters"),
        why="Analysts handle sensitive data daily; ethics protects people and the organisation.",
        mistake="Treating ethics as someone else's job.",
        tip="Ask 'would this person be comfortable with this use?'"),
    "4.13.2": dict(
        pic=P.sheet([["PatientID", "Name", "Phone", "Age", "Ward"], ["MSH-2001", "Samuel Okon", "08138576985", "44", "Baobab"]],
                    [(1, 1), (1, 2)], "Personal data identifies a person", note="Red: direct identifiers (PII)."),
        why="Knowing what counts as personal data is the first step to protecting it.",
        mistake="Thinking only names are personal; phones, IDs and combinations also identify.",
        tip="Mark PII columns in red when you receive a dataset."),
    "4.13.3": dict(
        pic=P.compare(("PHI", ["Name + diagnosis", "Identifiable health data"]), ("Not PHI", ["Diagnosis counts by ward", "No one identifiable"])
                      , "Health data needs extra care", tone="neutral"),
        why="Health data is sensitive personal data with stricter rules.",
        mistake="Sharing a diagnosis list with names for a 'quick count'.",
        tip="Aggregate before sharing."),
    "4.13.4": dict(
        pic=P.before_after([["Name", "Phone", "Ward", "Diagnosis"]], [["Ward", "Diagnosis"]], [(0, 0), (0, 1)], None,
                           "Keep only what the question needs", mid="delete unneeded columns"),
        why="Data you do not hold cannot leak.",
        mistake="Keeping every column 'just in case'.",
        tip="Start from the question and list the columns it needs."),
    "4.13.5": dict(
        pic=P.compare(("Masked", ["0813****985", "Pattern kept, identity hidden"]), ("Aggregated", ["Obeche: 11 hypertension", "Small "
                                                                                                  "counts suppressed"]),
                      "Two ways to protect identity", tone="neutral"),
        why="Masking and aggregation let analysis continue without exposing people.",
        mistake="Publishing counts of 1 or 2, which can identify someone.",
        tip="Suppress counts below 5 in published tables."),
    "4.13.6": dict(
        pic=P.compare(("Care / service", ["Collected for this", "OK"]), ("Marketing", ["Not why it was collected", "Needs consent"]),
                      "Purpose decides what is allowed"),
        why="Using data for a new purpose without a legal basis breaks the law and trust.",
        mistake="'We already have it, so we can use it.'",
        tip="Check the purpose stated when the data was collected."),
    "4.13.7": dict(
        pic=P.bars([r[0] for r in _fair], [round(r[3] * 100, 1) for r in _fair], "Approval rate by state (%)", fmt="dec1",
                   ref=(round(_fair_all * 100, 1), f"overall {_fair_all:.0%}"), hl=["Kano", "Borno"]),
        more=[_fairblk],
        why="Rates reveal a gap that raw approved counts hide: Kano and Borno applicants are approved far less often.",
        mistake="Comparing counts (approved) instead of rates (approved ÷ applicants).",
        tip="Check outcomes by group before deploying any rule or model."),
    "4.13.8": dict(
        pic=P.cards([("Encrypt", "password-protect files"), ("Limit access", "only who needs it"), ("Retain", "only as long as needed"),
                     ("Delete", "securely when done")], "Secure handling"),
        why="Lost laptops and forwarded emails are the most common data breaches.",
        mistake="Keeping old extracts forever on personal drives.",
        tip="File > Info > Protect Workbook > Encrypt with Password."),
    "4.13.9": dict(
        pic=P.sheet([["Dataset", "Owner", "Access", "Review"], ["Patients", "Head of Records", "Analysts (read)", "Quarterly"]], None,
                    "A data register", good=[(1, 1)]),
        why="Clear ownership means problems are fixed quickly and responsibly.",
        mistake="Nobody knows who approved access.",
        tip="Keep one register for all datasets."),
}

X414 = {
    "4.14.1": dict(
        pic=P.cards([("Same definition", "ALOS counted the same way?"), ("Same period", "a year vs a quarter?"),
                     ("Same type", "hospital size and specialty")], "Is the benchmark fit for comparison?", icons=["=", "◷", "≈"]),
        why="Unfair comparisons lead to wrong conclusions about performance.",
        mistake="Comparing a teaching hospital with a small clinic.",
        tip="Write the fitness checks before showing any comparison."),
    "4.14.2": dict(
        pic=P.flow([("PDF table", "benchmark ALOS"), ("Extract", "Power Query > From PDF"), ("Verify", "matches the PDF total row")],
                   "Extract, then verify"),
        why="Extracted numbers must match the source before they are used.",
        mistake="Skipping the check against the PDF's own total.",
        tip="Compare one row and the total row."),
    "4.14.3": dict(
        pic=FA("Annual = ", ("monthly average", "20 a month"), " × ", ("12", "months"), title="Put both on the same period"),
        why="Comparing a month with a year makes any number look small or big.",
        mistake="Mixing calendar and financial years.",
        tip="State the period next to every benchmark figure."),
    "4.14.4": dict(
        pic=P.compare(("With missing wards", ["average of 2 wards", "describes only part"]), ("Honest report", ["'Based on 2 of 4 wards'",
                                                                                                        "uncertainty stated"]),
                      "Missing data changes what a number means", tone="neutral"),
        why="Readers must know how much of the picture a number covers.",
        mistake="Reporting a partial average as the whole hospital's.",
        tip="Always state coverage: 'n of N'."),
    "4.14.5": dict(
        pic=P.stack([("Finding", "ALOS above benchmark"), ("Evidence", "the numbers and checks"), ("Caveats", "definitions, missing data"),
                     ("Decision", "what to do next")], "Benchmark decision memo", pyramid=False),
        why="A memo turns a comparison into an action with its limits stated.",
        mistake="Stating the gap without a recommended action.",
        tip="Keep the memo to one page."),
}

KEY = {
    "4.1": ["Describe centre (mean, median, mode), spread (range, IQR, SD) and shape (skew, outliers).",
            "Skewed money data: report the median and IQR.",
            "CV compares spread between groups of different size.",
            "Check outliers with 1.5 × IQR; investigate, do not just delete."],
    "4.2": ["A distribution shows how values spread; a histogram draws it.",
            "Normal data: mean and SD predict shares (68% / 95%).",
            "Pareto: a few items carry most of the total.",
            "z-scores measure distance from the mean in SDs; |z| > 2 is unusual."],
    "4.3": ["r measures straight-line association from −1 to +1.",
            "Always look at the scatter before trusting r.",
            "Correlation is not causation; look for confounders.",
            "Report r with n and possible other causes."],
    "4.4": ["Regression fits y = a + b × x to predict.",
            "Slope = change per unit; intercept = starting value.",
            "R² = share of variation explained.",
            "Predict only inside the data range."],
    "4.5": ["A time series has trend, seasonality and noise.",
            "Moving averages smooth; SLOPE measures trend.",
            "FORECAST.ETS handles season; FORECAST.LINEAR does not.",
            "A forecast is a range with assumptions; measure its accuracy."],
    "4.6": ["Build models with input cells and formulas.",
            "Goal Seek: one input to hit a target.",
            "Data tables: one or two inputs across many values.",
            "Scenarios: whole stories; document everything."],
    "4.7": ["Stories get decisions: setup, conflict, resolution.",
            "The headline is usually the exception.",
            "Titles state the finding; one highlight; honest axes."],
    "4.8": ["The executive summary carries the message.",
            "Build summary sentences with formulas so they stay correct.",
            "Clean tables, page setup, PDF for readers, version names, review."],
    "4.9": ["Answer first, evidence next, a clear ask last.",
            "One message per slide; light text; projector-ready charts.",
            "Prepare for questions and time the talk aloud."],
    "4.10": ["Trace precedents and dependents; show and evaluate formulas.",
             "Error Checking and Watch Window catch silent errors.",
             "Protect formulas, allow inputs; record and document macros."],
    "4.11": ["AI is a fast, careless assistant: useful drafts, no guarantees.",
             "Structured prompts with schemas, never real personal data.",
             "Test every AI formula and SQL against known results."],
    "4.12": ["Hallucinations look correct; only checks catch them.",
             "Use control totals and spot checks on every AI output.",
             "Log AI use; you sign off and you are responsible."],
    "4.13": ["PII identifies people; PHI is health data about them.",
             "Minimise, mask and aggregate before sharing.",
             "Purpose and legal basis decide what is allowed.",
             "Check outcomes by group for fairness."],
    "4.14": ["Benchmarks must match definition, period and type.",
             "Extract, verify, align periods, state missing data.",
             "Turn the gap into a decision memo with caveats."],
}
