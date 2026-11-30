"""Week 4 tutor practicals, part A: 4.1 descriptive stats, 4.2 distributions, 4.3 correlation, 4.4 regression,
4.5 forecasting, 4.6 what-if."""
from pkit import M, T

# eight days of sales (₦'000) with one obvious outlier
DAYS = [["Day", "Sales"], ["Mon", 12], ["Tue", 15], ["Wed", 15], ["Thu", 18], ["Fri", 20], ["Sat", 22], ["Sun", 25], ["Mon2", 60]]
R = "C~1:C~n"

m41 = M("4.1 Descriptive Stats", "Module 4.1 Descriptive Statistics", [
    T("4.1.1", "What Descriptive Statistics Do", "They describe data in a few numbers: the centre (mean, median), the spread (SD, IQR) and the shape.", data=DAYS),
    T("4.1.2", "Mean", "Mean = total ÷ count. Pulled up by extremes.", data=DAYS, tasks=[("=AVERAGE(C~1:C~n)", f"=AVERAGE({R})", "dec2")]),
    T("4.1.3", "Median", "The middle value: not pulled by the 60.", data=DAYS,
      tasks=[("=MEDIAN(C~1:C~n)", f"=MEDIAN({R})", "dec1"), ("Mean without the 60 =AVERAGE(C~1:C~7)", "=AVERAGE(C~1:C~7)", "dec2")]),
    T("4.1.4", "Mode", "The most frequent value.", data=DAYS, tasks=[("=MODE.SNGL(C~1:C~n)", f"=MODE.SNGL({R})", "int")]),
    T("4.1.5", "Range and Interquartile Range", "Range = max − min (one extreme ruins it). IQR = Q3 − Q1 (middle half).", data=DAYS,
      tasks=[("Range =MAX(C~1:C~n)-MIN(C~1:C~n)", f"=MAX({R})-MIN({R})", "int"),
             ("IQR =QUARTILE.INC(C~1:C~n,3)-QUARTILE.INC(C~1:C~n,1)", f"=QUARTILE.INC({R},3)-QUARTILE.INC({R},1)", "dec2")]),
    T("4.1.6", "Variance and Standard Deviation", "SD = typical distance from the mean. Use .S for a sample, .P for the whole population.", data=DAYS,
      tasks=[("=VAR.S(C~1:C~n)", f"=VAR.S({R})", "dec2"), ("=STDEV.S(C~1:C~n)", f"=STDEV.S({R})", "dec2"),
             ("Without the 60 =STDEV.S(C~1:C~7)", "=STDEV.S(C~1:C~7)", "dec2")]),
    T("4.1.7", "Coefficient of Variation", "CV = SD ÷ mean: compares spread between things of different size.",
      data=[["Store", "Mean", "SD"], ["Ikeja", 1000, 150], ["Jos", 200, 60]],
      tasks=[("CV Ikeja =D~1/C~1", "=D~1/C~1", "pct"), ("CV Jos =D~2/C~2", "=D~2/C~2", "pct")]),
    T("4.1.8", "Percentiles and Quartiles", "P90 = 90% of values are at or below it.", data=DAYS,
      tasks=[("Q1 =QUARTILE.INC(C~1:C~n,1)", f"=QUARTILE.INC({R},1)", "dec2"), ("P90 =PERCENTILE.INC(C~1:C~n,0.9)", f"=PERCENTILE.INC({R},0.9)", "dec2")]),
    T("4.1.9", "Outliers and the 1.5 x IQR Rule", "Upper fence = Q3 + 1.5 × IQR. Anything above is an outlier to check (not delete).", data=DAYS,
      tasks=[("Upper fence =QUARTILE.INC(C~1:C~n,3)+1.5*(QUARTILE.INC(C~1:C~n,3)-QUARTILE.INC(C~1:C~n,1))",
              f"=QUARTILE.INC({R},3)+1.5*(QUARTILE.INC({R},3)-QUARTILE.INC({R},1))", "dec2"),
             ("Outliers above the fence =COUNTIF(C~1:C~n,\">\"&34.375)", f"=COUNTIF({R},\">\"&34.375)", "int")]),
    T("4.1.10", "Enabling the Analysis ToolPak", "Turn it on once.",
      steps=[("File > Options > Add-ins > Manage: Excel Add-ins > Go > tick Analysis ToolPak > OK", "Data > Data Analysis appears on the right")]),
    T("4.1.11", "Descriptive Statistics Output Explained", "One click gives the full summary; check it against the formulas above.", data=DAYS,
      steps=[("Data > Data Analysis > Descriptive Statistics > Input C~h:C~n, tick Labels in first row and Summary statistics > Output: E~h", "Mean 23.375, Median 19, Mode 15, SD 15.38, Range 48, Count 8")],
      tasks=[("Standard error = SD ÷ √n =STDEV.S(C~1:C~n)/SQRT(COUNT(C~1:C~n))", f"=STDEV.S({R})/SQRT(COUNT({R}))", "dec2")]),
    T("4.1.12", "Reporting Descriptive Statistics Honestly", "Skewed data or outliers: report the median and IQR, and say how many outliers.",
      data=[["Weak", "Honest"], ["Average daily sales were ₦23,375", "Typical daily sales were ₦19,000 (median); one ₦60,000 day lifted the average to ₦23,375"]]),
])

SC = [["Student", "Score"], ["S1", 45], ["S2", 52], ["S3", 58], ["S4", 61], ["S5", 64], ["S6", 67], ["S7", 70], ["S8", 72], ["S9", 78], ["S10", 85]]
PAR = [["Product", "Sales"], ["Rice", 520], ["Oil", 260], ["Sugar", 90], ["Salt", 50], ["Soap", 45], ["Matches", 35]]
m42 = M("4.2 Distributions & Z", "Module 4.2 Distributions and Z-Scores", [
    T("4.2.1", "What a Distribution Is", "How often each value (or band) occurs.", data=SC,
      tasks=[("Scores in the 60s =COUNTIFS(C~1:C~n,\">=60\",C~1:C~n,\"<70\")", "=COUNTIFS(C~1:C~n,\">=60\",C~1:C~n,\"<70\")", "int")]),
    T("4.2.2", "Normal Distribution", "Bell-shaped. With mean 60 and SD 10, about 68% of scores fall between 50 and 70.",
      data=[["Mean", "SD", "Score"], [60, 10, 75]],
      tasks=[("Share below 75 =NORM.DIST(D~1,B~1,C~1,TRUE)", "=NORM.DIST(D~1,B~1,C~1,TRUE)", "pct"),
             ("Share between 50 and 70 =NORM.DIST(70,B~1,C~1,TRUE)-NORM.DIST(50,B~1,C~1,TRUE)", "=NORM.DIST(70,B~1,C~1,TRUE)-NORM.DIST(50,B~1,C~1,TRUE)", "pct")]),
    T("4.2.3", "Histograms for Distribution Analysis", "Count per band, then a column chart (or Insert > Histogram).",
      data=[dict(rows=SC), dict(rows=[["Band", "From", "To"], ["40s", 40, 49], ["50s", 50, 59], ["60s", 60, 69], ["70s", 70, 79], ["80s", 80, 89]], at="F")],
      tasks=[("Count for the 50s =COUNTIFS(C~1:C~n,\">=\"&G~2,C~1:C~n,\"<=\"&H~2)", "=COUNTIFS(C~1:C~n,\">=\"&G~2,C~1:C~n,\"<=\"&H~2)", "int")],
      steps=[("Select C~h:C~n > Insert > Histogram > double-click the axis > Bin width 10", "Bars 1, 2, 3, 3, 1")]),
    T("4.2.4", "Pareto Analysis (the 80/20 Rule)", "Sort largest first; the cumulative % shows the few items that make most of the total.", data=PAR,
      tasks=[("Share of the top 2 =SUM(C~1:C~2)/SUM(C~1:C~n)", "=SUM(C~1:C~2)/SUM(C~1:C~n)", "pct"),
             ("Cumulative % at Sugar =SUM($C$~1:C~3)/SUM($C$~1:$C$~n)", "=SUM($C$~1:C~3)/SUM($C$~1:$C$~n)", "pct")],
      steps=[("Select B~h:C~n > Insert > Statistic Chart > Pareto", "Bars largest first with a cumulative % line")]),
    T("4.2.5", "Percentile Rank and Banding", "PERCENTRANK = share of values below. Band with IFS.", data=SC,
      tasks=[("Percentile rank of S8 (72) =PERCENTRANK.INC(C~1:C~n,C~8)", "=PERCENTRANK.INC(C~1:C~n,C~8)", "pct"),
             ("Band for S8 =IFS(C~8>=PERCENTILE.INC(C~1:C~n,0.75),\"Top 25%\",C~8>=MEDIAN(C~1:C~n),\"Upper middle\",TRUE,\"Lower half\")",
              "=IFS(C~8>=PERCENTILE.INC(C~1:C~n,0.75),\"Top 25%\",C~8>=MEDIAN(C~1:C~n),\"Upper middle\",TRUE,\"Lower half\")", "gen")]),
    T("4.2.6", "Z-Scores and Standardisation", "z = (x − mean) ÷ SD: how many SDs from the mean. |z| > 2 is unusual.", data=SC,
      tasks=[("z for S10 (85) =STANDARDIZE(C~10,AVERAGE(C~1:C~n),STDEV.S(C~1:C~n))", "=STANDARDIZE(C~10,AVERAGE(C~1:C~n),STDEV.S(C~1:C~n))", "dec2"),
             ("Same by hand =(C~10-AVERAGE(C~1:C~n))/STDEV.S(C~1:C~n)", "=(C~10-AVERAGE(C~1:C~n))/STDEV.S(C~1:C~n)", "dec2")]),
    T("4.2.7", "Choosing the Right Distribution Summary", "Pick the summary by the shape.",
      data=[["Shape", "Centre", "Spread", "Picture"], ["Roughly symmetric", "Mean", "SD", "Histogram"], ["Skewed / outliers", "Median", "IQR", "Box plot"],
            ["Few items carry most", "Top-N share", "Cumulative %", "Pareto"]]),
])

ADS = [["Store", "Ad spend", "Sales", "Staff"], ["Ikeja", 50, 1050, 9], ["Ewet", 40, 950, 8], ["Wuse", 30, 700, 7], ["Kano", 20, 420, 6], ["Jos", 25, 560, 4]]
scatter = dict(type="scatter", cats="C~1:C~n", vals=["D~1:D~n"], title="More ad spend, more sales", x_title="Ad spend (₦'000)", y_title="Sales (₦'000)")
m43 = M("4.3 Correlation", "Module 4.3 Correlation", [
    T("4.3.1", "What Correlation Measures", "r from −1 to +1: how closely two numbers move together in a straight line. 0 = no straight-line link."),
    T("4.3.2", "Pearson Correlation", "=CORREL(x, y).", data=ADS, tasks=[("Ad spend vs sales =CORREL(C~1:C~n,D~1:D~n)", "=CORREL(C~1:C~n,D~1:D~n)", "dec3")], chart=scatter),
    T("4.3.3", "Correlation Matrix", "Every pair of variables in one grid; the diagonal is always 1.", data=ADS,
      tasks=[("Ad spend vs staff =CORREL(C~1:C~n,E~1:E~n)", "=CORREL(C~1:C~n,E~1:E~n)", "dec3"), ("Sales vs staff =CORREL(D~1:D~n,E~1:E~n)", "=CORREL(D~1:D~n,E~1:E~n)", "dec3")]),
    T("4.3.4", "Building a Correlation Matrix in Excel", "Data Analysis > Correlation builds it in one step.", data=ADS,
      steps=[("Data > Data Analysis > Correlation > Input C~h:E~n > Grouped by Columns > tick Labels > Output G~h", "A 3 × 3 triangle; Ad spend vs Sales 0.984")]),
    T("4.3.5", "Reading Scatterplots Before Trusting r", "One extreme point can create or hide a correlation. Always look first.",
      data=[["x", "y"], [1, 2], [2, 1], [3, 3], [4, 2], [20, 20]],
      tasks=[("r with the extreme point =CORREL(B~1:B~n,C~1:C~n)", "=CORREL(B~1:B~n,C~1:C~n)", "dec2"), ("r without it =CORREL(B~1:B~4,C~1:C~4)", "=CORREL(B~1:B~4,C~1:C~4)", "dec2")],
      chart=dict(type="scatter", cats="B~1:B~n", vals=["C~1:C~n"], title="One point makes r look strong")),
    T("4.3.6", "Correlation Is Not Causation", "Fan sales and ice-cream sales move together because both follow the heat, not because one causes the other.",
      data=[["Month", "Temp °C", "Fans", "Ice cream"], ["Jan", 30, 40, 200], ["Feb", 33, 55, 260], ["Mar", 35, 70, 310], ["Apr", 34, 62, 290], ["Jul", 26, 20, 120]],
      tasks=[("Fans vs ice cream =CORREL(D~1:D~n,E~1:E~n)", "=CORREL(D~1:D~n,E~1:E~n)", "dec2")]),
    T("4.3.7", "Confounding Variables", "Temperature is the confounder: it drives both.",
      data=[["Month", "Temp °C", "Fans", "Ice cream"], ["Jan", 30, 40, 200], ["Feb", 33, 55, 260], ["Mar", 35, 70, 310], ["Apr", 34, 62, 290], ["Jul", 26, 20, 120]],
      tasks=[("Temp vs fans =CORREL(C~1:C~n,D~1:D~n)", "=CORREL(C~1:C~n,D~1:D~n)", "dec2"), ("Temp vs ice cream =CORREL(C~1:C~n,E~1:E~n)", "=CORREL(C~1:C~n,E~1:E~n)", "dec2")]),
    T("4.3.8", "Reporting Correlation Responsibly", "Say r, n, the picture, and 'linked with', not 'causes'.",
      data=[["Weak", "Responsible"], ["Ads cause sales", "Across 5 stores, ad spend and sales moved closely together (r = 0.98); 5 stores is a small sample and other factors may explain it"]]),
])

reg_tasks = [("Slope =SLOPE(D~1:D~n,C~1:C~n)", "=SLOPE(D~1:D~n,C~1:C~n)", "dec2"), ("Intercept =INTERCEPT(D~1:D~n,C~1:C~n)", "=INTERCEPT(D~1:D~n,C~1:C~n)", "dec2")]
m44 = M("4.4 Regression", "Module 4.4 Regression", [
    T("4.4.1", "What Linear Regression Does", "Fits the best straight line y = a + b·x to predict y from x.", data=ADS, chart=dict(scatter, trend=True, title="Best-fit line")),
    T("4.4.2", "Simple Linear Regression", "One x (ad spend), one y (sales).", data=ADS, tasks=reg_tasks,
      steps=[("Data > Data Analysis > Regression > Y: D~h:D~n, X: C~h:C~n, Labels > Output G~h", "Coefficients table: Intercept and Ad spend")]),
    T("4.4.3", "The Regression Equation and Coefficients", "Sales = intercept + slope × ad spend. Slope = extra sales per ₦1 of ads.", data=ADS, tasks=reg_tasks,
      chart=dict(scatter, trend="eq", title="Equation on the chart")),
    T("4.4.4", "R-Squared", "R² = share of the variation in y explained by x (0 to 1).", data=ADS,
      tasks=[("=RSQ(D~1:D~n,C~1:C~n)", "=RSQ(D~1:D~n,C~1:C~n)", "dec3"), ("Same as r² =CORREL(C~1:C~n,D~1:D~n)^2", "=CORREL(C~1:C~n,D~1:D~n)^2", "dec3")]),
    T("4.4.5", "Making Predictions with a Regression", "Predict sales for ad spend 35.", data=ADS,
      tasks=[("=FORECAST.LINEAR(35,D~1:D~n,C~1:C~n)", "=FORECAST.LINEAR(35,D~1:D~n,C~1:C~n)", "dec1"),
             ("Same with the equation =INTERCEPT(D~1:D~n,C~1:C~n)+SLOPE(D~1:D~n,C~1:C~n)*35", "=INTERCEPT(D~1:D~n,C~1:C~n)+SLOPE(D~1:D~n,C~1:C~n)*35", "dec1")]),
    T("4.4.6", "Regression Limitations", "Only valid inside the data range (20 to 50). Ad spend 500 gives a silly answer.", data=ADS,
      tasks=[("Prediction at 500 =FORECAST.LINEAR(500,D~1:D~n,C~1:C~n)", "=FORECAST.LINEAR(500,D~1:D~n,C~1:C~n)", "int")]),
    T("4.4.7", "Reporting a Regression Honestly", "Give the equation, R², n and the valid range.",
      data=[["Report line"], ["Sales ≈ 27.1 + 21.5 × ad spend (R² = 0.97, n = 5 stores, valid for ad spend ₦20k-₦50k); association, not proof of cause"]]),
])

TS = [["Month", "t", "Sales"]] + [[m, i + 1, v] for i, (m, v) in enumerate(zip(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], [111, 100, 107, 120, 109, 116, 129, 118, 125, 138, 127, 134]))]
line_ts = dict(type="line", cats="B~1:B~n", vals=["D~1:D~n"], title="Sales trend upward through the year")
m45 = M("4.5 Forecasting", "Module 4.5 Forecasting", [
    T("4.5.1", "What a Time Series Is", "Values in time order at equal steps (here: months).", data=TS, chart=line_ts),
    T("4.5.2", "Trend Identification", "The long-run direction. A trendline or SLOPE shows it.", data=TS,
      tasks=[("Average rise per month =SLOPE(D~1:D~n,C~1:C~n)", "=SLOPE(D~1:D~n,C~1:C~n)", "dec2")], chart=dict(line_ts, trend=True)),
    T("4.5.3", "Seasonality", "A pattern that repeats every season: here, in every quarter the 1st month is high and the 2nd month is low.", data=TS,
      tasks=[("Average of 1st months (Jan, Apr, Jul, Oct) =AVERAGE(D~1,D~4,D~7,D~10)", "=AVERAGE(D~1,D~4,D~7,D~10)", "dec2"),
             ("Average of 2nd months (Feb, May, Aug, Nov) =AVERAGE(D~2,D~5,D~8,D~11)", "=AVERAGE(D~2,D~5,D~8,D~11)", "dec2")],
      chart=dict(type="line", cats="B~1:B~n", vals=["D~1:D~n"], title="Up in Jan, Apr, Jul, Oct; down the month after")),
    T("4.5.4", "Moving Averages", "Average of the last 3 months smooths the noise.", data=TS,
      tasks=[("3-month average at Mar =AVERAGE(D~1:D~3)", "=AVERAGE(D~1:D~3)", "dec2"), ("3-month average at Dec =AVERAGE(D~10:D~12)", "=AVERAGE(D~10:D~12)", "dec2")],
      steps=[("Type the Mar formula in E~3, fill down to E~12 > add as a second line on the chart", "A smoother line")]),
    T("4.5.5", "FORECAST.ETS", "Exponential smoothing that handles trend and seasonality.", data=TS,
      tasks=[dict(label="Next month (t = 13) =FORECAST.ETS(13,D~1:D~n,C~1:C~n)", formula="=FORECAST.ETS(13,D~1:D~n,C~1:C~n)", fmt="dec1",
                  ans="Excel works it out"),
             ("Compare: straight line =FORECAST.LINEAR(13,D~1:D~n,C~1:C~n)", "=FORECAST.LINEAR(13,D~1:D~n,C~1:C~n)", "dec1")]),
    T("4.5.6", "Measuring Forecast Accuracy", "MAE = average size of the error. MAPE = average % error.",
      data=[["Month", "Actual", "Forecast"], ["Sep", 124, 128], ["Oct", 120, 126], ["Nov", 135, 130], ["Dec", 142, 135]],
      tasks=[("MAE =SUMPRODUCT(ABS(C~1:C~n-D~1:D~n))/ROWS(C~1:C~n)", "=SUMPRODUCT(ABS(C~1:C~n-D~1:D~n))/ROWS(C~1:C~n)", "dec2"),
             ("MAPE =SUMPRODUCT(ABS(C~1:C~n-D~1:D~n)/C~1:C~n)/ROWS(C~1:C~n)", "=SUMPRODUCT(ABS(C~1:C~n-D~1:D~n)/C~1:C~n)/ROWS(C~1:C~n)", "pct")]),
    T("4.5.7", "Forecast Charts and Confidence Bands", "Data > Forecast Sheet draws the forecast with upper and lower bounds.", data=TS,
      steps=[("Select C~h:D~n > Data > Forecast Sheet > End 15 > Create", "A new sheet: forecast line plus a shaded band that widens with time")]),
    T("4.5.8", "Forecast Limitations and Assumptions", "A forecast assumes the past pattern continues. Shocks (price changes, strikes, new competitors) break it.",
      data=[["Assumption", "Breaks when"], ["Trend continues", "A new competitor opens"], ["Season repeats", "Holiday dates move"], ["No big shocks", "Fuel price jumps"]]),
    T("4.5.9", "Choosing a Forecasting Method", "Match the method to the series.",
      data=[["Series looks like", "Use"], ["Flat and noisy", "Moving average"], ["Steady trend", "FORECAST.LINEAR / trendline"], ["Trend + season", "FORECAST.ETS / Forecast Sheet"]]),
])

# what-if model: profit = units × (price − cost) − fixed
WI = [["Price", "Cost", "Units", "Fixed"], [500, 300, 1200, 180000]]
price_rows = [400, 450, 500, 550, 600]
unit_cols = [1000, 1200, 1400]
m46 = M("4.6 What-If", "Module 4.6 What-If Analysis", [
    T("4.6.1", "What Is What-If Analysis?", "Change an input, watch the output. Model: Profit = Units × (Price − Cost) − Fixed.", data=WI,
      tasks=[("Profit =D~1*(B~1-C~1)-E~1", "=D~1*(B~1-C~1)-E~1", "naira")]),
    T("4.6.2", "Goal Seek", "Find the input that gives a target output.", data=WI,
      tasks=[("Profit =D~1*(B~1-C~1)-E~1", "=D~1*(B~1-C~1)-E~1", "naira"), ("Check: break-even units =E~1/(B~1-C~1)", "=E~1/(B~1-C~1)", "int")],
      steps=[("Click the Profit yellow cell > Data > What-If Analysis > Goal Seek: To value 0, By changing D~1", "Units becomes 900 (break-even)")]),
    T("4.6.3", "Goal Seek Limitations", "One input, one output, one answer; it overwrites the input. Undo with Ctrl+Z or retype the value."),
    T("4.6.4", "One-Variable Data Tables", "Profit for several prices at once.", data=WI,
      steps=[("In H~h type =D~1*(B~1-C~1)-E~1; in G~1:G~5 type 400, 450, 500, 550, 600", "A column of prices"),
             ("Select G~h:H~5 > Data > What-If Analysis > Data Table > Column input cell: B~1", "Profit for each price")],
      result=[["Price", "Profit"]] + [[p, 1200 * (p - 300) - 180000] for p in price_rows], result_fmts={"Profit": "naira"}),
    T("4.6.5", "Two-Variable Data Tables", "Price down the side, units across the top.", data=WI,
      steps=[("In G~h type =D~1*(B~1-C~1)-E~1; prices in G~1:G~5; units 1000, 1200, 1400 in H~h:J~h", "An empty grid"),
             ("Select G~h:J~5 > Data Table: Row input D~1, Column input B~1", "Profit for every price × units pair")],
      result=[["Price \\ Units"] + unit_cols] + [[p] + [u * (p - 300) - 180000 for u in unit_cols] for p in price_rows]),
    T("4.6.6", "Reading a Sensitivity Table", "Find where profit turns positive; see which input moves profit most.",
      data=[["Price \\ Units", 1000, 1200, 1400]] + [[p] + [u * (p - 300) - 180000 for u in unit_cols] for p in price_rows],
      tasks=[("Loss-making cells =COUNTIF(C~1:E~n,\"<0\")", "=COUNTIF(C~1:E~n,\"<0\")", "int"), ("Best case =MAX(C~1:E~n)", "=MAX(C~1:E~n)", "naira")]),
    T("4.6.7", "Scenario Manager", "Save named sets of inputs (Worst / Base / Best) and switch between them.", data=WI,
      steps=[("Data > What-If Analysis > Scenario Manager > Add: Worst, changing B~1:D~1, values 450, 320, 1000", "Scenario saved"),
             ("Add Base (500, 300, 1200) and Best (550, 290, 1400) > Show each", "The inputs change; Profit follows")]),
    T("4.6.8", "Scenario Summary Reports", "Scenario Manager > Summary puts all scenarios side by side.", data=WI,
      steps=[("Scenario Manager > Summary > Result cells: the Profit cell", "A new sheet: Worst −₦50,000, Base ₦60,000, Best ₦184,000")],
      result=[["Scenario", "Price", "Cost", "Units", "Profit"], ["Worst", 450, 320, 1000, 1000 * (450 - 320) - 180000], ["Base", 500, 300, 1200, 1200 * 200 - 180000],
              ["Best", 550, 290, 1400, 1400 * (550 - 290) - 180000]]),
    T("4.6.9", "Documenting What-If Analysis", "Write down inputs, scenarios, the date and who ran it, next to the model.",
      data=[["Item", "Example"], ["Model", "Profit = Units × (Price − Cost) − Fixed"], ["Inputs", "B~1:E~1 on this sheet"], ["Scenarios", "Worst / Base / Best"], ["Run by / date", "Tutor, today"]]),
])

MODULES = [m41, m42, m43, m44, m45, m46]
