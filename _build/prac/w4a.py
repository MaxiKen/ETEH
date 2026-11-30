"""Week 4 tutor practicals, part A: 4.1 descriptive stats, 4.2 distributions, 4.3 correlation, 4.4 regression,
4.5 forecasting, 4.6 what-if.

Each module shows its dataset ONCE as a named table (first topic that needs it); later topics in the same module point back to it
with structured references. Every number in notes and steps is computed from pdata."""
import random

import numpy as np
import pandas as pd

from pdata import DELIV, FARM, MONTHLY, RAIN, RENT, RETAIL, UNIV, blk, rows
from pkit import M, T


def ng(x):
    return f"{'−' if x < 0 else ''}₦{abs(x):,.0f}"


# ------------------------------------------------------------------------------------------- 4.1 rents (skewed, with outliers)
RT = RENT[["ListingID", "Area", "Type", "Bedrooms", "AnnualRent"]]
A = RT.AnnualRent
X = "tRent[AnnualRent]"
q1, med, q3 = (float(np.percentile(A, p)) for p in (25, 50, 75))
fence = q3 + 1.5 * (q3 - q1)
outl = RT[A > fence]
_m = A.mode()
REF1 = "Use tRent (the 30 listings in 4.1.1)."
_cv = RENT.groupby("Area").AnnualRent.agg(["count", "mean", "std"]).query("count >= 5").reset_index()
_cv.columns = ["Area", "Listings", "Mean", "SD"]
_cv["Mean"] = _cv.Mean.round(0).astype(int)
_cv["SD"] = _cv.SD.round(0).astype(int)


def r1(c, title, note, **kw):
    return T(c, title, f"{note} {REF1}", **kw)


m41 = M("4.1 Descriptive Stats", "Module 4.1 Descriptive Statistics", [
    T("4.1.1", "What Descriptive Statistics Do", "They describe data in a few numbers: the centre (mean, median), the spread (SD, IQR) and the shape. "
      "30 rental listings in five cities; every 4.1 topic uses this table.", data=[blk(RT, table="tRent", caption="Rental listings ({n})")]),
    r1("4.1.2", "Mean", "Mean = total ÷ count. Pulled up by a few very expensive homes.", tasks=[(f"=AVERAGE({X})", f"=AVERAGE({X})", "naira")]),
    r1("4.1.3", "Median", "The middle value: not pulled by the extremes.",
       tasks=[(f"=MEDIAN({X})", f"=MEDIAN({X})", "naira"), ("How far the mean sits above the median", f"=AVERAGE({X})-MEDIAN({X})", "naira")]),
    r1("4.1.4", "Mode", "The most frequent value: useful for categories, rarely for prices (every rent is different).",
       tasks=[('Most common number of bedrooms =MODE.SNGL(tRent[Bedrooms])', "=MODE.SNGL(tRent[Bedrooms])", "int"),
              (f'Listings with that many bedrooms =COUNTIF(tRent[Bedrooms],MODE.SNGL(tRent[Bedrooms]))', "=COUNTIF(tRent[Bedrooms],MODE.SNGL(tRent[Bedrooms]))", "int")]),
    r1("4.1.5", "Range and Interquartile Range", "Range = max − min (one extreme ruins it). IQR = Q3 − Q1 (the middle half).",
       tasks=[(f"Range =MAX({X})-MIN({X})", f"=MAX({X})-MIN({X})", "naira"),
              (f"IQR =QUARTILE.INC({X},3)-QUARTILE.INC({X},1)", f"=QUARTILE.INC({X},3)-QUARTILE.INC({X},1)", "naira")]),
    r1("4.1.6", "Variance and Standard Deviation", "SD = typical distance from the mean. Use .S for a sample, .P for the whole population.",
       tasks=[(f"=STDEV.S({X})", f"=STDEV.S({X})", "naira"), (f"=STDEV.P({X})", f"=STDEV.P({X})", "naira"),
              (f"Variance =VAR.S({X}) (in naira², hard to read)", f"=VAR.S({X})", "int")]),
    T("4.1.7", "Coefficient of Variation", "CV = SD ÷ mean: compares spread between things of different size. Rents in the areas with 5+ listings:",
      data=[blk(_cv)], tasks=[(f"CV {_cv.Area[0]} =E~1/D~1", "=E~1/D~1", "pct"), (f"CV {_cv.Area[1]} =E~2/D~2", "=E~2/D~2", "pct")]),
    r1("4.1.8", "Percentiles and Quartiles", "P90 = 90% of values are at or below it.",
       tasks=[(f"Q1 =QUARTILE.INC({X},1)", f"=QUARTILE.INC({X},1)", "naira"), (f"Q3 =QUARTILE.INC({X},3)", f"=QUARTILE.INC({X},3)", "naira"),
              (f"P90 =PERCENTILE.INC({X},0.9)", f"=PERCENTILE.INC({X},0.9)", "naira")]),
    r1("4.1.9", "Outliers and the 1.5 x IQR Rule", f"Upper fence = Q3 + 1.5 × IQR. Anything above is an outlier to CHECK, not delete "
       f"(here: {', '.join(outl.ListingID)}).",
       tasks=[(f"Upper fence =QUARTILE.INC({X},3)+1.5*(QUARTILE.INC({X},3)-QUARTILE.INC({X},1))",
               f"=QUARTILE.INC({X},3)+1.5*(QUARTILE.INC({X},3)-QUARTILE.INC({X},1))", "naira"),
              ("Outliers above the fence", f'=COUNTIF({X},">"&(QUARTILE.INC({X},3)+1.5*(QUARTILE.INC({X},3)-QUARTILE.INC({X},1))))', "int")]),
    T("4.1.10", "Enabling the Analysis ToolPak", "Turn it on once.",
      steps=[("File > Options > Add-ins > Manage: Excel Add-ins > Go > tick Analysis ToolPak > OK", "Data > Data Analysis appears on the right")]),
    r1("4.1.11", "Descriptive Statistics Output Explained", "One click gives the full summary; check it against the formulas above.",
       steps=[("Data > Data Analysis > Descriptive Statistics > Input: the AnnualRent column with its header, tick Labels in first row and "
               "Summary statistics > Output: a cell to the right",
               f"Mean {A.mean():,.0f}, Median {med:,.0f}, SD {A.std():,.0f}, Range {A.max() - A.min():,.0f}, Count {len(A)}")],
       tasks=[(f"Standard error = SD ÷ √n =STDEV.S({X})/SQRT(COUNT({X}))", f"=STDEV.S({X})/SQRT(COUNT({X}))", "naira")]),
    T("4.1.12", "Reporting Descriptive Statistics Honestly", "Skewed data or outliers: report the median and IQR, and say how many outliers.",
      data=[["Weak", "Honest"], [f"The average rent is {ng(A.mean())}",
                                 f"A typical listing rents for {ng(med)} a year (median; middle half {ng(q1)}-{ng(q3)}); "
                                 f"{len(outl)} very expensive listing{'s' * (len(outl) != 1)} lift{'s' * (len(outl) == 1)} the average to {ng(A.mean())}"]]),
])

# ------------------------------------------------------------------------------------------- 4.2 scores and products
SC = UNIV[["MatricNo", "Faculty", "CA", "Exam", "Total"]]
S = SC.Total
Y = "tScores[Total]"
mu, sd = float(S.mean()), float(S.std())
_prod = RETAIL.groupby("Product").Sales.sum().sort_values(ascending=False)
PAR = [["Product", "Sales"]] + [[k, int(v)] for k, v in _prod.items()]
_cum = _prod.cumsum() / _prod.sum()
_n80 = int((_cum < 0.8).sum()) + 1
BANDS = [["Band", "From", "To"]] + [[f"{a}s", a, a + 9] for a in range(30, 100, 10) if ((S >= a) & (S <= a + 9)).any()]
_bc = [int(((S >= b[1]) & (S <= b[2])).sum()) for b in BANDS[1:]]
_hi = int(S.idxmax()) + 1
_k = int(S.sub(S.quantile(0.7)).abs().idxmin()) + 1
REF2 = "Use tScores (the 50 students in 4.2.1)."


def r2(c, title, note, **kw):
    return T(c, title, f"{note} {REF2}", **kw)


m42 = M("4.2 Distributions & Z", "Module 4.2 Distributions and Z-Scores", [
    T("4.2.1", "What a Distribution Is", "How often each value (or band) occurs. 50 Kingsway students' total marks:",
      data=[blk(SC, table="tScores", caption="Student marks ({n})")],
      tasks=[(f'Totals in the 60s =COUNTIFS({Y},">=60",{Y},"<70")', f'=COUNTIFS({Y},">=60",{Y},"<70")', "int")]),
    r2("4.2.2", "Normal Distribution", f"Bell-shaped. These marks have mean {mu:.1f} and SD {sd:.1f}; if they were normal, about 68% "
       "would sit within 1 SD of the mean.",
       tasks=[(f"Expected share below 75 =NORM.DIST(75,AVERAGE({Y}),STDEV.S({Y}),TRUE)", f"=NORM.DIST(75,AVERAGE({Y}),STDEV.S({Y}),TRUE)", "pct"),
              (f'Actual share below 75 =COUNTIF({Y},"<75")/COUNT({Y})', f'=COUNTIF({Y},"<75")/COUNT({Y})', "pct")]),
    T("4.2.3", "Histograms for Distribution Analysis", f"Count per band, then a column chart (or Insert > Histogram). {REF2}",
      data=[dict(rows=BANDS)],
      tasks=[(f"Count for the {BANDS[2][0]} =COUNTIFS(tScores[Total],\">=\"&C~2,tScores[Total],\"<=\"&D~2)",
              '=COUNTIFS(tScores[Total],">="&C~2,tScores[Total],"<="&D~2)', "int")],
      steps=[("Select the Total column of tScores > Insert > Histogram > double-click the axis > Bin width 10",
              "Bars " + ", ".join(map(str, _bc)) + " (" + ", ".join(b[0] for b in BANDS[1:]) + ")")]),
    T("4.2.4", "Pareto Analysis (the 80/20 Rule)", f"Sort largest first; the cumulative % shows the few items that make most of the total. "
      f"Here {_n80} of {len(_prod)} products make 80% of sales.", data=[dict(rows=PAR, fmts={"Sales": "naira"})],
      tasks=[("Share of the top 2 =SUM(C~1:C~2)/SUM(C~1:C~n)", "=SUM(C~1:C~2)/SUM(C~1:C~n)", "pct"),
             (f"Cumulative % at {PAR[3][0]} =SUM($C$~1:C~3)/SUM($C$~1:$C$~n)", "=SUM($C$~1:C~3)/SUM($C$~1:$C$~n)", "pct")],
      steps=[("Select B~h:C~n > Insert > Statistic Chart > Pareto", "Bars largest first with a cumulative % line")]),
    r2("4.2.5", "Percentile Rank and Banding", "PERCENTRANK = share of values below. Band with IFS.",
       tasks=[(f"Percentile rank of {SC.MatricNo[_k - 1]} ({S[_k - 1]}) =PERCENTRANK.INC({Y},INDEX({Y},{_k}))", f"=PERCENTRANK.INC({Y},INDEX({Y},{_k}))", "pct"),
              ("Band for the same student", f'=IFS(INDEX({Y},{_k})>=PERCENTILE.INC({Y},0.75),"Top 25%",INDEX({Y},{_k})>=MEDIAN({Y}),"Upper middle",TRUE,"Lower half")', "gen")]),
    r2("4.2.6", "Z-Scores and Standardisation", "z = (x − mean) ÷ SD: how many SDs from the mean. |z| > 2 is unusual.",
       tasks=[(f"z for the top student ({S.max()}) =STANDARDIZE(MAX({Y}),AVERAGE({Y}),STDEV.S({Y}))", f"=STANDARDIZE(MAX({Y}),AVERAGE({Y}),STDEV.S({Y}))", "dec2"),
              (f"Same by hand =(MAX({Y})-AVERAGE({Y}))/STDEV.S({Y})", f"=(MAX({Y})-AVERAGE({Y}))/STDEV.S({Y})", "dec2"),
              (f"z for the lowest ({S.min()})", f"=STANDARDIZE(MIN({Y}),AVERAGE({Y}),STDEV.S({Y}))", "dec2")]),
    T("4.2.7", "Choosing the Right Distribution Summary", "Pick the summary by the shape.",
      data=[["Shape", "Centre", "Spread", "Picture"], ["Roughly symmetric", "Mean", "SD", "Histogram"], ["Skewed / outliers", "Median", "IQR", "Box plot"],
            ["Few items carry most", "Top-N share", "Cumulative %", "Pareto"]]),
])

# ------------------------------------------------------------------------------------------- 4.3 / 4.4 deliveries
DL = DELIV.dropna(subset=["ActualMins"])[["DeliveryID", "City", "Km", "ActualMins", "Fee", "Rating"]].reset_index(drop=True)
DL["ActualMins"] = DL.ActualMins.astype(int)
r_km = DL.Km.corr(DL.ActualMins)
REF3 = f"Use tDeliv (the {len(DL)} deliveries in 4.3.2)."
_fm = FARM[["FarmID", "FertiliserKg", "YieldTonnes"]].sort_values("YieldTonnes").reset_index(drop=True)   # biggest yield last
_big = _fm.iloc[-1]
_rw, _ro = _fm.FertiliserKg.corr(_fm.YieldTonnes), _fm.iloc[:-1].FertiliserKg.corr(_fm.iloc[:-1].YieldTonnes)
_kano = RAIN[RAIN.City == "Kano"][["Month", "MaxTempC"]].reset_index(drop=True)
_rng = random.Random(404)
HEAT = _kano.assign(Fans=[int(round((t - 30) * 38 + _rng.uniform(-12, 12))) for t in _kano.MaxTempC],
                    ColdDrinks=[int(round((t - 30) * 210 + 300 + _rng.uniform(-60, 60))) for t in _kano.MaxTempC])
scatter = dict(type="scatter", cats="D~1:D~n", vals=["E~1:E~n"], title=f"Longer trips take longer (r = {r_km:.2f})", x_title="Km", y_title="Minutes")


def r3(c, title, note, **kw):
    return T(c, title, f"{note} {REF3}", **kw)


m43 = M("4.3 Correlation", "Module 4.3 Correlation", [
    T("4.3.1", "What Correlation Measures", "r from −1 to +1: how closely two numbers move together in a straight line. 0 = no straight-line link."),
    T("4.3.2", "Pearson Correlation", "=CORREL(x, y). Courier deliveries in four cities; 4.3 and 4.4 use this table.",
      data=[blk(DL, table="tDeliv", caption="Deliveries ({n})")],
      tasks=[("Km vs minutes =CORREL(tDeliv[Km],tDeliv[ActualMins])", "=CORREL(tDeliv[Km],tDeliv[ActualMins])", "dec3"),
             ("Km vs rating =CORREL(tDeliv[Km],tDeliv[Rating])", "=CORREL(tDeliv[Km],tDeliv[Rating])", "dec3")], chart=scatter),
    r3("4.3.3", "Correlation Matrix", "Every pair of variables in one grid; the diagonal is always 1.",
       tasks=[("Minutes vs rating =CORREL(tDeliv[ActualMins],tDeliv[Rating])", "=CORREL(tDeliv[ActualMins],tDeliv[Rating])", "dec3"),
              ("Km vs fee =CORREL(tDeliv[Km],tDeliv[Fee])", "=CORREL(tDeliv[Km],tDeliv[Fee])", "dec3")]),
    r3("4.3.4", "Building a Correlation Matrix in Excel", "Data Analysis > Correlation builds it in one step.",
       steps=[("Data > Data Analysis > Correlation > Input: the Km, ActualMins, Fee and Rating columns with headers > Grouped by Columns > tick Labels",
               f"A 4 × 4 triangle; Km vs ActualMins {r_km:.3f}; Km vs Fee {DL.Km.corr(DL.Fee):.3f} (the fee is priced by distance)")]),
    T("4.3.5", "Reading Scatterplots Before Trusting r", f"One extreme point can create or hide a correlation. Farm {_big.FarmID} "
      f"(last row) reported {_big.YieldTonnes} tonnes, probably a typing error; it {'hides' if _ro > _rw else 'inflates'} the fertiliser-yield "
      f"link (r {_rw:.2f} with it, {_ro:.2f} without).",
      data=[blk(_fm, hl=[(len(_fm), "YieldTonnes")])],
      tasks=[("r with every farm =CORREL(C~1:C~n,D~1:D~n)", "=CORREL(C~1:C~n,D~1:D~n)", "dec2"),
             (f"r without {_big.FarmID} =CORREL(C~1:C~{len(_fm) - 1},D~1:D~{len(_fm) - 1})", f"=CORREL(C~1:C~{len(_fm) - 1},D~1:D~{len(_fm) - 1})", "dec2")],
      chart=dict(type="scatter", cats="C~1:C~n", vals=["D~1:D~n"], title="One farm sits far above the rest", x_title="Fertiliser (kg)", y_title="Tonnes")),
    T("4.3.6", "Correlation Is Not Causation", "In Kano, fan sales and cold-drink sales move together because both follow the heat, not because "
      "one causes the other.", data=[blk(HEAT, table="tHeat")],
      tasks=[("Fans vs cold drinks =CORREL(tHeat[Fans],tHeat[ColdDrinks])", "=CORREL(tHeat[Fans],tHeat[ColdDrinks])", "dec2")]),
    T("4.3.7", "Confounding Variables", "Temperature is the confounder: it drives both. Use tHeat (the Kano table in 4.3.6).",
      tasks=[("Temp vs fans =CORREL(tHeat[MaxTempC],tHeat[Fans])", "=CORREL(tHeat[MaxTempC],tHeat[Fans])", "dec2"),
             ("Temp vs cold drinks =CORREL(tHeat[MaxTempC],tHeat[ColdDrinks])", "=CORREL(tHeat[MaxTempC],tHeat[ColdDrinks])", "dec2")]),
    T("4.3.8", "Reporting Correlation Responsibly", "Say r, n, the picture, and 'linked with', not 'causes'.",
      data=[["Weak", "Responsible"], ["Distance causes slow deliveries",
                                     f"Across {len(DL)} deliveries, longer trips were linked with longer delivery times (r = {r_km:.2f}); traffic and "
                                     "time of day may also play a part"]]),
])

b, a0 = np.polyfit(DL.Km, DL.ActualMins, 1)
r2v = r_km ** 2
_x = 8
reg_tasks = [("Slope =SLOPE(tDeliv[ActualMins],tDeliv[Km])", "=SLOPE(tDeliv[ActualMins],tDeliv[Km])", "dec2"),
             ("Intercept =INTERCEPT(tDeliv[ActualMins],tDeliv[Km])", "=INTERCEPT(tDeliv[ActualMins],tDeliv[Km])", "dec2")]
m44 = M("4.4 Regression", "Module 4.4 Regression", [
    T("4.4.1", "What Linear Regression Does", f"Fits the best straight line y = a + b·x to predict y from x. Uses tDeliv from 4.3.2 "
      "(on the 4.3 sheet); the small table below is a copy of Km and minutes for the chart.",
      data=[blk(DL, ["DeliveryID", "City", "Km", "ActualMins"])], chart=dict(scatter, trend=True, title="Best-fit line")),
    T("4.4.2", "Simple Linear Regression", "One x (km), one y (minutes).", tasks=reg_tasks,
      steps=[("Data > Data Analysis > Regression > Y: the ActualMins column, X: the Km column (with headers), tick Labels > New Worksheet",
              f"Coefficients: Intercept {a0:.2f}, Km {b:.2f}")]),
    T("4.4.3", "The Regression Equation and Coefficients", f"Minutes = intercept + slope × km. Slope = extra minutes per extra km (about {b:.1f}).",
      tasks=reg_tasks),
    T("4.4.4", "R-Squared", "R² = share of the variation in y explained by x (0 to 1).",
      tasks=[("=RSQ(tDeliv[ActualMins],tDeliv[Km])", "=RSQ(tDeliv[ActualMins],tDeliv[Km])", "dec3"),
             ("Same as r² =CORREL(tDeliv[Km],tDeliv[ActualMins])^2", "=CORREL(tDeliv[Km],tDeliv[ActualMins])^2", "dec3")]),
    T("4.4.5", "Making Predictions with a Regression", f"Predict the minutes for an {_x} km trip.",
      tasks=[(f"=FORECAST.LINEAR({_x},tDeliv[ActualMins],tDeliv[Km])", f"=FORECAST.LINEAR({_x},tDeliv[ActualMins],tDeliv[Km])", "dec1"),
             (f"Same with the equation =INTERCEPT(…)+SLOPE(…)*{_x}", f"=INTERCEPT(tDeliv[ActualMins],tDeliv[Km])+SLOPE(tDeliv[ActualMins],tDeliv[Km])*{_x}", "dec1")]),
    T("4.4.6", "Regression Limitations", f"Only valid inside the data range ({DL.Km.min()} to {DL.Km.max()} km). A 300 km trip gives a silly answer "
      "(that is a different kind of trip).",
      tasks=[("Prediction at 300 km =FORECAST.LINEAR(300,tDeliv[ActualMins],tDeliv[Km])", "=FORECAST.LINEAR(300,tDeliv[ActualMins],tDeliv[Km])", "int"),
             ("Shortest and longest trip in the data", '=MIN(tDeliv[Km])&" to "&MAX(tDeliv[Km])&" km"', "gen")]),
    T("4.4.7", "Reporting a Regression Honestly", "Give the equation, R², n and the valid range.",
      data=[["Report line"], [f"Minutes ≈ {a0:.1f} + {b:.2f} × km (R² = {r2v:.2f}, n = {len(DL)} deliveries, valid for {DL.Km.min()}-{DL.Km.max()} km); "
                              "association, not proof of cause"]]),
])

# ------------------------------------------------------------------------------------------- 4.5 monthly sales 2023-2025
TS = MONTHLY[["Month", "MonthNo", "t", "Sales_m"]].copy()
TS["Month"] = pd.to_datetime(TS.Month).dt.strftime("%b %Y")
_sl = np.polyfit(TS.t, TS.Sales_m, 1)[0]
_dec = TS.Sales_m[TS.Month.str.startswith("Dec")].mean()
_oth = TS.Sales_m[~TS.Month.str.startswith("Dec")].mean()
_tr = TS.head(30)
_bb, _aa = np.polyfit(_tr.t, _tr.Sales_m, 1)
ACC = TS.tail(6).assign(Forecast=lambda d: (_aa + _bb * d.t).round(1))[["Month", "Sales_m", "Forecast"]].rename(columns={"Sales_m": "Actual"})
line_ts = dict(type="line", cats="B~1:B~n", vals=["E~1:E~n"], title=f"Sales grow about ₦{_sl:.1f}m a month, with a December peak")
REF5 = "Use tMonthly (36 months in 4.5.1)."
TSR = "tMonthly[Sales_m]"
TT = "tMonthly[t]"
m45 = M("4.5 Forecasting", "Module 4.5 Forecasting", [
    T("4.5.1", "What a Time Series Is", "Values in time order at equal steps: SuperMart monthly sales in ₦ millions, Jan 2023 to Dec 2025.",
      data=[blk(TS, table="tMonthly", fmts={"Sales_m": "dec1"})], chart=line_ts),
    T("4.5.2", "Trend Identification", f"The long-run direction. A trendline or SLOPE shows it. {REF5}",
      tasks=[(f"Average rise per month (₦m) =SLOPE({TSR},{TT})", f"=SLOPE({TSR},{TT})", "dec2")]),
    T("4.5.3", "Seasonality", f"A pattern that repeats every year: December is far above the other months (₦{_dec:.1f}m vs ₦{_oth:.1f}m on average). {REF5}",
      tasks=[("Average December =AVERAGEIFS(tMonthly[Sales_m],tMonthly[MonthNo],12)", "=AVERAGEIFS(tMonthly[Sales_m],tMonthly[MonthNo],12)", "dec1"),
             ('Average of the other months =AVERAGEIFS(tMonthly[Sales_m],tMonthly[MonthNo],"<>12")', '=AVERAGEIFS(tMonthly[Sales_m],tMonthly[MonthNo],"<>12")', "dec1")]),
    T("4.5.4", "Moving Averages", f"Average of the last 3 months smooths the noise. {REF5}",
      tasks=[('3-month average at Mar 2023 (t 1-3) =AVERAGEIFS(tMonthly[Sales_m],tMonthly[t],">=1",tMonthly[t],"<=3")',
              '=AVERAGEIFS(tMonthly[Sales_m],tMonthly[t],">=1",tMonthly[t],"<=3")', "dec2"),
             ("3-month average at Dec 2025 (t 34-36)", '=AVERAGEIFS(tMonthly[Sales_m],tMonthly[t],">=34",tMonthly[t],"<=36")', "dec2")],
      steps=[("Next to tMonthly, in the row for Mar 2023, type =AVERAGE( over the Sales_m cells of Jan-Mar 2023 ); fill down to Dec 2025 > add it to the chart",
              "A smoother line with the December spikes flattened")]),
    T("4.5.5", "FORECAST.ETS", f"Exponential smoothing that handles trend and seasonality. {REF5}",
      tasks=[dict(label=f"Next month (t = 37) =FORECAST.ETS(37,{TSR},{TT})", formula=f"=FORECAST.ETS(37,{TSR},{TT})", fmt="dec1",
                  ans="Excel works it out"),
             (f"Compare: straight line =FORECAST.LINEAR(37,{TSR},{TT})", f"=FORECAST.LINEAR(37,{TSR},{TT})", "dec1")]),
    T("4.5.6", "Measuring Forecast Accuracy", "MAE = average size of the error. MAPE = average % error. A straight-line forecast built on the first "
      "30 months, checked against the last 6:", data=[blk(ACC, fmts={"Actual": "dec1", "Forecast": "dec1"})],
      tasks=[("MAE =SUMPRODUCT(ABS(C~1:C~n-D~1:D~n))/ROWS(C~1:C~n)", "=SUMPRODUCT(ABS(C~1:C~n-D~1:D~n))/ROWS(C~1:C~n)", "dec2"),
             ("MAPE =SUMPRODUCT(ABS(C~1:C~n-D~1:D~n)/C~1:C~n)/ROWS(C~1:C~n)", "=SUMPRODUCT(ABS(C~1:C~n-D~1:D~n)/C~1:C~n)/ROWS(C~1:C~n)", "pct")]),
    T("4.5.7", "Forecast Charts and Confidence Bands", f"Data > Forecast Sheet draws the forecast with upper and lower bounds. {REF5}",
      steps=[("Select the t and Sales_m columns of tMonthly > Data > Forecast Sheet > Forecast End 42 > Create",
              "A new sheet: forecast line plus a shaded band that widens with time")]),
    T("4.5.8", "Forecast Limitations and Assumptions", "A forecast assumes the past pattern continues. Shocks (price changes, strikes, new competitors) break it.",
      data=[["Assumption", "Breaks when"], ["Trend continues", "A new competitor opens"], ["Season repeats", "Holiday dates move"], ["No big shocks", "Fuel price jumps"]]),
    T("4.5.9", "Choosing a Forecasting Method", "Match the method to the series.",
      data=[["Series looks like", "Use"], ["Flat and noisy", "Moving average"], ["Steady trend", "FORECAST.LINEAR / trendline"], ["Trend + season", "FORECAST.ETS / Forecast Sheet"]]),
])

# ------------------------------------------------------------------------------------------- 4.6 what-if: a bakery's monthly profit
PRICE, COST, UNITS, FIXED = 1200, 750, 2400, 650000
WI = [["Price", "Cost", "Units", "Fixed"], [PRICE, COST, UNITS, FIXED]]
WF = {"Price": "naira", "Cost": "naira", "Units": "int", "Fixed": "naira"}


def profit(p=PRICE, c=COST, u=UNITS, f=FIXED):
    return u * (p - c) - f


price_rows = [1000, 1100, 1200, 1300, 1400]
unit_cols = [1800, 2400, 3000]
SCN = {"Worst": (1100, 800, 1800), "Base": (PRICE, COST, UNITS), "Best": (1300, 720, 3000)}
wi_blk = dict(rows=WI, fmts=WF)
m46 = M("4.6 What-If", "Module 4.6 What-If Analysis", [
    T("4.6.1", "What Is What-If Analysis?", "Change an input, watch the output. Mama Tee's Bakery, one month of bread: Profit = Units × (Price − Cost) − Fixed.",
      data=[wi_blk], tasks=[("Profit =D~1*(B~1-C~1)-E~1", "=D~1*(B~1-C~1)-E~1", "naira")]),
    T("4.6.2", "Goal Seek", "Find the input that gives a target output.", data=[wi_blk],
      tasks=[("Profit =D~1*(B~1-C~1)-E~1", "=D~1*(B~1-C~1)-E~1", "naira"), ("Check: break-even units =E~1/(B~1-C~1)", "=E~1/(B~1-C~1)", "dec1")],
      steps=[("Click the Profit yellow cell > Data > What-If Analysis > Goal Seek: To value 0, By changing D~1",
              f"Units becomes {FIXED / (PRICE - COST):,.1f} (break-even: about {int(-(-FIXED // (PRICE - COST))):,} loaves)")]),
    T("4.6.3", "Goal Seek Limitations", "One input, one output, one answer; it overwrites the input. Undo with Ctrl+Z or retype the value."),
    T("4.6.4", "One-Variable Data Tables", "Profit for several prices at once.", data=[wi_blk],
      steps=[(f"In H~h type =D~1*(B~1-C~1)-E~1; in G~1:G~5 type {', '.join(map(str, price_rows))}", "A column of prices"),
             ("Select G~h:H~5 > Data > What-If Analysis > Data Table > Column input cell: B~1", "Profit for each price")],
      result=[["Price", "Profit"]] + [[p, profit(p=p)] for p in price_rows], result_fmts={"Price": "naira", "Profit": "naira"}),
    T("4.6.5", "Two-Variable Data Tables", "Price down the side, units across the top.", data=[wi_blk],
      steps=[(f"In G~h type =D~1*(B~1-C~1)-E~1; prices in G~1:G~5; units {', '.join(map(str, unit_cols))} in H~h:J~h", "An empty grid"),
             ("Select G~h:J~5 > Data Table: Row input D~1, Column input B~1", "Profit for every price × units pair")],
      result=[["Price \\ Units"] + unit_cols] + [[p] + [profit(p=p, u=u) for u in unit_cols] for p in price_rows]),
    T("4.6.6", "Reading a Sensitivity Table", "Find where profit turns positive; see which input moves profit most.",
      data=[[["Price \\ Units"] + unit_cols] + [[p] + [profit(p=p, u=u) for u in unit_cols] for p in price_rows]][0],
      tasks=[('Loss-making cells =COUNTIF(C~1:E~n,"<0")', '=COUNTIF(C~1:E~n,"<0")', "int"), ("Best case =MAX(C~1:E~n)", "=MAX(C~1:E~n)", "naira")]),
    T("4.6.7", "Scenario Manager", "Save named sets of inputs (Worst / Base / Best) and switch between them.", data=[wi_blk],
      steps=[("Data > What-If Analysis > Scenario Manager > Add: Worst, changing B~1:D~1, values " + ", ".join(map(str, SCN["Worst"])), "Scenario saved"),
             (f"Add Base ({', '.join(map(str, SCN['Base']))}) and Best ({', '.join(map(str, SCN['Best']))}) > Show each", "The inputs change; Profit follows")]),
    T("4.6.8", "Scenario Summary Reports", "Scenario Manager > Summary puts all scenarios side by side.", data=[wi_blk],
      steps=[("Scenario Manager > Summary > Result cells: the Profit cell", "A new sheet: " + ", ".join(f"{k} {ng(profit(*v))}" for k, v in SCN.items()))],
      result=[["Scenario", "Price", "Cost", "Units", "Profit"]] + [[k, *v, profit(*v)] for k, v in SCN.items()],
      result_fmts={"Price": "naira", "Cost": "naira", "Profit": "naira"}),
    T("4.6.9", "Documenting What-If Analysis", "Write down inputs, scenarios, the date and who ran it, next to the model.",
      data=[["Item", "Example"], ["Model", "Profit = Units × (Price − Cost) − Fixed"], ["Inputs", "Price, Cost, Units, Fixed (4.6.1)"],
            ["Scenarios", "Worst / Base / Best"], ["Run by / date", "Tutor, today"]]),
])

MODULES = [m41, m42, m43, m44, m45, m46]
