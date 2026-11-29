"""Edition 4 · Week 4 · Modules 4.5 (time series and forecasting) and 4.6 (what-if analysis)."""
from __future__ import annotations

import calendar

import numpy as np
import pandas as pd

import w4_m5_6 as F6
from v4w4k import H, MON, N, practical, py, run, slide

MS = "tMonthly[Sales]"
YR = MON.groupby("Year").Sales.sum()
MSHORT = [calendar.month_abbr[i] for i in range(1, 13)]


def ys(y):
    return f"SUMIFS({MS},tMonthly[Year],{y})"


def rows(a, b):
    """Data_Monthly rows for months t = a..b (row = t + 1)."""
    return f"Data_Monthly!E{a + 1}:E{b + 1}"


def mavg(a, b):
    return float(MON.Sales.iloc[a - 1:b].mean())


def mname(t):
    d = MON.Month.iloc[t - 1]
    return d.strftime("%b %Y")


# ======================================================================================================== 4.5
def m45(m, k):
    s = MON.Sales.astype(float)
    t = MON.t.astype(float)
    n = len(MON)

    slide(m, "4.5.1")
    m.chart("line", [{"name": "Monthly sales", "categories": ["Data_Monthly", 1, 0, n, 0], "values": ["Data_Monthly", 1, 4, n, 4]}],
            "Sales rise from 2024, with peaks every September and November-December", "", "", y_fmt='₦#,##0,,"m"', rows=15,
            size=(620, 260), legend=False, extra=lambda ch: ch.set_x_axis({"num_format": "mmm yy", "num_font": {"size": 8},
                                                                          "interval_unit": 3}))
    run(m, "Total a time series by year and compare years", [
        "tMonthly holds one row per month in date order, with t = 1 to 48, Year and Month_No.",
        "Year total: =SUMIFS(tMonthly[Sales],tMonthly[Year],2022).",
        "Change on the year before: this year's SUMIFS ÷ last year's SUMIFS − 1.",
        "The line chart above is the first look at any time series: Insert › Line on Month and Sales."],
        [("total sales in 2022", "=" + ys(2022), YR[2022], N), ("the change from 2022 to 2023", f"={ys(2023)}/{ys(2022)}-1",
                                                               YR[2023] / YR[2022] - 1, "pct"),
         ("total sales in 2023", "=" + ys(2023), YR[2023], N), ("total sales in 2024", "=" + ys(2024), YR[2024], N),
         ("total sales in 2025", "=" + ys(2025), YR[2025], N),
         ("the change from 2023 to 2024", f"={ys(2024)}/{ys(2023)}-1", YR[2024] / YR[2023] - 1, "pct"),
         ("the change from 2024 to 2025", f"={ys(2025)}/{ys(2024)}-1", YR[2025] / YR[2024] - 1, "pct"),
         ("the best single month in the 48 months", f"=MAX({MS})", s.max(), N),
         ("the weakest single month", f"=MIN({MS})", s.min(), N),
         ("how many months the series holds", "=ROWS(tMonthly)", n, "int")])
    m.mc("A time series is ...", ["values recorded in time order at regular intervals", "a list of customers", "a pie chart",
                                  "a random sample"], "A", "One value per month, in order.")

    slide(m, "4.5.2")
    b_all = np.polyfit(t, s, 1)
    b36 = np.polyfit(t[:36], s[:36], 1)
    b_late = np.polyfit(t[12:], s[12:], 1)
    b25 = np.polyfit(t[36:], s[36:], 1)
    r2 = float(np.corrcoef(t, s)[0, 1] ** 2)
    run(m, "Measure the trend with a straight line through the months", [
        "Slope over all 48 months: =SLOPE(tMonthly[Sales],tMonthly[t]) = the average rise per month.",
        "For part of the series, use the cell range of those rows (2022-24 = Data_Monthly!E2:E37 with B2:B37).",
        "The 12-month average smooths out the season: one number per year.",
        "Compare slopes for different windows: is growth speeding up?"],
        [("the trend slope per month over all 48 months", f"=SLOPE({MS},tMonthly[t])", b_all[0], N),
         ("the trend slope per month in 2022-24", "=SLOPE(Data_Monthly!E2:E37,Data_Monthly!B2:B37)", b36[0], N),
         ("the trend slope per month in 2023-25", "=SLOPE(Data_Monthly!E14:E49,Data_Monthly!B14:B49)", b_late[0], N),
         ("the trend slope per month in 2025 alone", "=SLOPE(Data_Monthly!E38:E49,Data_Monthly!B38:B49)", b25[0], N),
         ("the trend line's starting level (intercept, all 48 months)", f"=INTERCEPT({MS},tMonthly[t])", b_all[1], N),
         ("the trend value at month 48 (Dec 2025)", f"=FORECAST.LINEAR(48,{MS},tMonthly[t])", b_all[1] + b_all[0] * 48, N),
         ("R² of the straight-line trend (as a %)", f"=RSQ({MS},tMonthly[t])", r2, "pct"),
         ("the 12-month average for 2025 (one number for the year)", f"=AVERAGEIFS({MS},tMonthly[Year],2025)", YR[2025] / 12, N),
         ("the 12-month average for 2022", f"=AVERAGEIFS({MS},tMonthly[Year],2022)", YR[2022] / 12, N)])
    m.tf("A positive slope over 48 months means every single month beat the one before.", False,
         "The trend is the average direction; single months still go up and down.")

    slide(m, "4.5.3")
    SIX = (f'=AVERAGEIFS({MS},tMonthly[Month_No],{{mo}},tMonthly[Year],"<=2024")/AVERAGEIFS({MS},tMonthly[Year],"<=2024")')
    tr = MON[MON.Year <= 2024]
    si = tr.groupby("Month_No").Sales.mean() / tr.Sales.mean()
    run(m, "Work out a seasonal index for each month", [
        "Seasonal index = the month's average sales ÷ the average of all months (2022-24 here).",
        "Month average: AVERAGEIFS(tMonthly[Sales], tMonthly[Month_No], 1, tMonthly[Year], \"<=2024\").",
        "Divide by AVERAGEIFS(tMonthly[Sales], tMonthly[Year], \"<=2024\"): 1.00 = an average month.",
        "Change the Month_No for each month: above 1 = a strong month, below 1 = a weak one."],
        [(f"the seasonal index of {MSHORT[mo - 1]} (2 decimals)", SIX.format(mo=mo), float(si[mo]), "dec2")
         for mo in (1, 9, 2, 3, 4, 7, 8, 10, 11, 12)])
    m.pick("Which month is the strongest of the year on the 2022-24 seasonal index?", ["Jan", "Sep", "Nov", "Dec"],
           MSHORT[int(si.idxmax()) - 1], "Highest index.")

    slide(m, "4.5.4")
    run(m, "Smooth the series with moving averages", [
        "3-month moving average for Dec 2025: =AVERAGE(Data_Monthly!E47:E49) (Oct, Nov, Dec 2025).",
        "12-month moving average for Dec 2025: =AVERAGE(Data_Monthly!E38:E49).",
        "Move the window: each month's average uses that month and the ones before it (row = t + 1).",
        "Data › Data Analysis › Moving Average does the same for every month with a chart."],
        [(f"the 3-month moving average for {mname(48)}", f"=AVERAGE({rows(46, 48)})", mavg(46, 48), N),
         (f"the 12-month moving average for {mname(48)}", f"=AVERAGE({rows(37, 48)})", mavg(37, 48), N),
         (f"the 3-month moving average for {mname(45)}", f"=AVERAGE({rows(43, 45)})", mavg(43, 45), N),
         (f"the 3-month moving average for {mname(42)}", f"=AVERAGE({rows(40, 42)})", mavg(40, 42), N),
         (f"the 3-month moving average for {mname(36)}", f"=AVERAGE({rows(34, 36)})", mavg(34, 36), N),
         (f"the 3-month moving average for {mname(39)}", f"=AVERAGE({rows(37, 39)})", mavg(37, 39), N),
         (f"the 6-month moving average for {mname(48)}", f"=AVERAGE({rows(43, 48)})", mavg(43, 48), N),
         (f"the 12-month moving average for {mname(36)}", f"=AVERAGE({rows(25, 36)})", mavg(25, 36), N),
         (f"the 12-month moving average for {mname(24)}", f"=AVERAGE({rows(13, 24)})", mavg(13, 24), N),
         (f"the 3-month moving average for {mname(12)}", f"=AVERAGE({rows(10, 12)})", mavg(10, 12), N)])
    m.do([("Data › Data Analysis › Moving Average: Input range Data_Monthly!E2:E49, Interval 3, Output range G2, tick Chart Output.",
           "A column of 3-month averages (the first two show #N/A) and a chart: the smoothed line lags the peaks.")], data="tMonthly")
    m.tf("A 12-month moving average removes most of the seasonal pattern.", True, "Every window holds one of each month.")

    slide(m, "4.5.5")
    fc = F6.HWF["fc"]
    ETS = "=FORECAST.ETS(DATE(2026,{mo},1),tMonthly[Sales],tMonthly[Month],12)"
    lin = lambda x: float(b_all[1] + b_all[0] * x)  # noqa: E731
    run(m, "Forecast 2026 with FORECAST.ETS, then compare a straight line", [
        "=FORECAST.ETS(DATE(2026,1,1),tMonthly[Sales],tMonthly[Month],12): target date, values, dates, season length 12.",
        "Change the month in DATE for each month of 2026 (fill a column, then SUM for the year).",
        "For comparison, a straight line ignores the season: =FORECAST.LINEAR(49,tMonthly[Sales],tMonthly[t]) for Jan 2026.",
        "Excel tunes its own ETS settings, so its figures can differ slightly from the slide; the method is the same."],
        [("the ETS forecast for January 2026", ETS.format(mo=1), float(fc[0]), N, "level + trend + season (Excel 2016+)"),
         ("the ETS forecast for December 2026", ETS.format(mo=12), float(fc[11]), N, "Excel recalculates its own fit"),
         ("the straight-line forecast for January 2026 (t = 49)", f"=FORECAST.LINEAR(49,{MS},tMonthly[t])", lin(49), N),
         ("the straight-line forecast for June 2026 (t = 54)", f"=FORECAST.LINEAR(54,{MS},tMonthly[t])", lin(54), N),
         ("the straight-line forecast for December 2026 (t = 60)", f"=FORECAST.LINEAR(60,{MS},tMonthly[t])", lin(60), N),
         ("the straight-line total for all of 2026 (12 × the forecast at the middle month, t = 54.5)",
          f"=12*FORECAST.LINEAR(54.5,{MS},tMonthly[t])", 12 * lin(54.5), N),
         ("actual sales in January 2025 (to compare with the January 2026 forecast)",
          f"=SUMIFS({MS},tMonthly[Year],2025,tMonthly[Month_No],1)", float(s.iloc[36]), N),
         ("actual sales in December 2025", f"=SUMIFS({MS},tMonthly[Year],2025,tMonthly[Month_No],12)", float(s.iloc[47]), N)])
    m.mc("In FORECAST.ETS(target, values, timeline, 12), what does 12 tell Excel?", ["The season repeats every 12 months",
                                                                                   "Forecast 12 months", "Use 12 decimals",
                                                                                   "Skip 12 rows"], "A", "Seasonality = 12.")
    m.tf("A straight-line forecast reproduces the September and December peaks.", False, "It ignores the season.")

    slide(m, "4.5.6")
    hw = np.round(F6.HWB["fc"], 0)
    act = s.iloc[36:48].values
    bk = pd.DataFrame({"Month_No": range(1, 13), "Month": MSHORT, "ETS_Forecast": hw})
    err = act - hw
    calc = {"Actual": (f"=SUMIFS({MS},tMonthly[Year],2025,tMonthly[Month_No],[@Month_No])", N, [py(x) for x in act]),
            "Error": ("=[@Actual]-[@ETS_Forecast]", N, [py(x) for x in err]),
            "Abs_Error": ("=ABS([@Error])", N, [py(abs(x)) for x in err]),
            "Abs_Pct": ("=[@Abs_Error]/[@Actual]", "pct", [float(abs(e) / a) for e, a in zip(err, act)])}
    tb = m.table(bk, "tBack", "2025 held out: a forecast made from 2022-24 (pasted values) against the 2025 actuals",
                 fmts={"Month_No": "int", "ETS_Forecast": N}, calc=calc,
                 label="tBack: 2025 held back. ETS_Forecast was made from 2022-24 only; the other columns are live")
    ae, ap = np.abs(err), np.abs(err) / act
    run(m, "Score a forecast against months it did not see", [
        "Error = Actual − Forecast for each month (tBack, above).",
        "Abs_Error = ABS(Error), so misses above and below do not cancel; Abs_Pct = Abs_Error ÷ Actual.",
        "MAE = AVERAGE(tBack[Abs_Error]): the average size of a miss in naira. MAPE = AVERAGE(tBack[Abs_Pct]).",
        "Also check the bias: the average Error (positive = the forecast was too low)."],
        [("MAE: the average absolute error", "=AVERAGE(tBack[Abs_Error])", float(ae.mean()), N),
         ("MAPE: the average absolute % error", "=AVERAGE(tBack[Abs_Pct])", float(ap.mean()), "pct"),
         ("the largest single-month miss (absolute error)", "=MAX(tBack[Abs_Error])", float(ae.max()), N),
         ("the smallest single-month miss", "=MIN(tBack[Abs_Error])", float(ae.min()), N),
         ("the largest % miss in one month", "=MAX(tBack[Abs_Pct])", float(ap.max()), "pct"),
         ("the bias: the average error", "=AVERAGE(tBack[Error])", float(err.mean()), N),
         ("how many months the forecast was too high (Error below 0)", '=COUNTIF(tBack[Error],"<0")', int((err < 0).sum()), "int"),
         ("the total forecast vs the total actual for 2025 (forecast ÷ actual − 1)", "=SUM(tBack[ETS_Forecast])/SUM(tBack[Actual])-1",
          float(hw.sum() / act.sum() - 1), "pct"),
         ("MAE as a share of the average month", "=AVERAGE(tBack[Abs_Error])/AVERAGE(tBack[Actual])", float(ae.mean() / act.mean()),
          "pct"),
         ("how many months were missed by less than 10%", '=COUNTIF(tBack[Abs_Pct],"<0.1")', int((ap < 0.1).sum()), "int")])
    m.pick("Which measure is in % and so compares series of different sizes?", ["MAE", "MAPE"], "MAPE", "Percentage error.")

    slide(m, "4.5.7")
    m.chart("line", [{"name": "Actual 2025", "categories": tb.ref("Month"), "values": tb.ref("Actual")},
                     {"name": "Forecast made from 2022-24", "categories": tb.ref("Month"), "values": tb.ref("ETS_Forecast"),
                      "dash": "dash"}],
            "The forecast made from 2022-24 follows 2025's shape", "", "", y_fmt='₦#,##0,,"m"', rows=15, size=(620, 260))
    sde = float(np.std(err, ddof=1))
    band = lambda i, sg: float(hw[i - 1] + sg * 1.96 * sde)  # noqa: E731
    B = "=INDEX(tBack[ETS_Forecast],{i}){sg}1.96*STDEV.S(tBack[Error])"
    run(m, "Draw a rough confidence band around the forecast", [
        "The spread of past misses: =STDEV.S(tBack[Error]).",
        "Rough 95% band for a month: forecast ± 1.96 × that spread (INDEX picks the month's forecast).",
        "Shade the band lighter than the line, and dash the forecast so readers see it is not actual data.",
        "Data › Forecast Sheet draws the same idea for future months automatically."],
        [("the spread of the forecast misses (SD of Error)", "=STDEV.S(tBack[Error])", sde, N),
         ("the upper band for December", B.format(i=12, sg="+"), band(12, 1), N),
         ("the lower band for December", B.format(i=12, sg="-"), band(12, -1), N),
         ("the upper band for January", B.format(i=1, sg="+"), band(1, 1), N),
         ("the lower band for January", B.format(i=1, sg="-"), band(1, -1), N),
         ("the upper band for June", B.format(i=6, sg="+"), band(6, 1), N),
         ("the full width of the band (upper minus lower)", "=2*1.96*STDEV.S(tBack[Error])", 2 * 1.96 * sde, N),
         ("the Month_No of the highest forecast", "=MATCH(MAX(tBack[ETS_Forecast]),tBack[ETS_Forecast],0)", int(np.argmax(hw)) + 1,
          "int"),
         ("the Month_No of the highest actual month", "=MATCH(MAX(tBack[Actual]),tBack[Actual],0)", int(np.argmax(act)) + 1, "int")])
    m.do([("Select Data_Monthly A1:A49 and E1:E49 › Data › Forecast Sheet › Forecast End 2026-12-01 › Options: Confidence Interval "
           "95%, Seasonality: Set Manually 12 › Create.",
           "A new sheet with Forecast, Lower Confidence Bound and Upper Confidence Bound columns and the chart.")], data="tMonthly")
    m.pick("On a forecast chart, the confidence band should be drawn ...", ["lighter than the line", "darker than the line"],
           "lighter than the line", "It is context, not the message.")

    slide(m, "4.5.8")

    def q4(y, lo, hi, txt):
        v = MON[(MON.Year == y) & (MON.Month_No >= lo) & (MON.Month_No <= hi)].Sales.sum() / YR[y]
        if hi == 12:
            f = f'=SUMIFS({MS},tMonthly[Year],{y},tMonthly[Month_No],">={lo}")/{ys(y)}'
        else:
            f = f'=SUMIFS({MS},tMonthly[Year],{y},tMonthly[Month_No],"<={hi}")/{ys(y)}'
        return (txt, f, float(v), "pct")
    mx25 = MON[MON.Year == 2025].Sales.max()
    run(m, "Test the assumptions behind a forecast", [
        "Same seasonal shape? Compare the share of each year's sales that falls in Q4 (Oct-Dec).",
        "Q4 share = SUMIFS with Month_No \">=10\" ÷ the year total.",
        "One-off months inflate the base: check the best month's share of the year (MAXIFS ÷ year total).",
        "If the shares move a lot from year to year, widen the band or shorten the horizon."],
        [q4(2025, 10, 12, "the share of 2025 sales made in Q4"), q4(2024, 10, 12, "the share of 2024 sales made in Q4"),
         q4(2023, 10, 12, "the share of 2023 sales made in Q4"), q4(2022, 10, 12, "the share of 2022 sales made in Q4"),
         q4(2025, 1, 3, "the share of 2025 sales made in Q1"), q4(2024, 1, 3, "the share of 2024 sales made in Q1"),
         ("the best month of 2025 as a share of the 2025 total", f"=MAXIFS({MS},tMonthly[Year],2025)/{ys(2025)}", float(mx25 / YR[2025]),
          "pct"),
         ("the best month of 2024 as a share of the 2024 total", f"=MAXIFS({MS},tMonthly[Year],2024)/{ys(2024)}",
          float(MON[MON.Year == 2024].Sales.max() / YR[2024]), "pct"),
         ("the weakest month of 2025", f"=MINIFS({MS},tMonthly[Year],2025)", float(MON[MON.Year == 2025].Sales.min()), N)])
    m.mc("Which event would most likely break the 2026 forecast?", ["A new competitor opening next door", "Using a different font",
                                                                    "Renaming the sheet", "Sorting the table"], "A",
         "Forecasts assume no shocks.")

    slide(m, "4.5.9")
    ly = s.iloc[24:36].values
    ln = np.polyval(b36, np.arange(37, 49))
    mt = pd.DataFrame({"Month_No": range(1, 13), "Month": MSHORT, "ETS": hw})
    ape = lambda f_: np.abs(act - f_) / act  # noqa: E731
    calc = {"Actual": (f"=SUMIFS({MS},tMonthly[Year],2025,tMonthly[Month_No],[@Month_No])", N, [py(x) for x in act]),
            "Same_Month_LY": (f"=SUMIFS({MS},tMonthly[Year],2024,tMonthly[Month_No],[@Month_No])", N, [py(x) for x in ly]),
            "Straight_Line": ("=FORECAST.LINEAR(36+[@Month_No],Data_Monthly!$E$2:$E$37,Data_Monthly!$B$2:$B$37)", N,
                              [float(x) for x in ln]),
            "APE_ETS": ("=ABS([@Actual]-[@ETS])/[@Actual]", "pct", [float(x) for x in ape(hw)]),
            "APE_LY": ("=ABS([@Actual]-[@Same_Month_LY])/[@Actual]", "pct", [float(x) for x in ape(ly)]),
            "APE_Line": ("=ABS([@Actual]-[@Straight_Line])/[@Actual]", "pct", [float(x) for x in ape(ln)])}
    m.table(mt, "tMethods", "Three ways to forecast 2025 from 2022-24, scored against the 2025 actuals",
            fmts={"Month_No": "int", "ETS": N}, calc=calc,
            label="tMethods: three methods side by side (APE = absolute % error for each month)")
    run(m, "Choose the method with the smallest error", [
        "tMethods forecasts each month of 2025 three ways: same month last year, a straight line fitted on 2022-24, and ETS.",
        "Each APE column = ABS(Actual − forecast) ÷ Actual.",
        "MAPE of a method = AVERAGE of its APE column; the lowest MAPE wins on this test.",
        "Prefer the simplest method that is nearly as accurate as the best one."],
        [("MAPE of the ETS forecast", "=AVERAGE(tMethods[APE_ETS])", float(ape(hw).mean()), "pct"),
         ("MAPE of 'same month last year'", "=AVERAGE(tMethods[APE_LY])", float(ape(ly).mean()), "pct"),
         ("MAPE of the straight line", "=AVERAGE(tMethods[APE_Line])", float(ape(ln).mean()), "pct"),
         ("the worst month's % error for the straight line", "=MAX(tMethods[APE_Line])", float(ape(ln).max()), "pct"),
         ("the worst month's % error for 'same month last year'", "=MAX(tMethods[APE_LY])", float(ape(ly).max()), "pct"),
         ("the worst month's % error for ETS", "=MAX(tMethods[APE_ETS])", float(ape(hw).max()), "pct"),
         ("how many months the straight line missed by less than 10%", '=COUNTIF(tMethods[APE_Line],"<0.1")',
          int((ape(ln) < 0.1).sum()), "int"),
         ("how many months ETS missed by less than 10%", '=COUNTIF(tMethods[APE_ETS],"<0.1")', int((ape(hw) < 0.1).sum()), "int"),
         ("the best month's % error for 'same month last year'", "=MIN(tMethods[APE_LY])", float(ape(ly).min()), "pct")])
    best = min({"ETS": ape(hw).mean(), "Same month last year": ape(ly).mean(), "Straight line": ape(ln).mean()}.items(),
               key=lambda kv: kv[1])[0]
    m.pick("Which method had the lowest MAPE on 2025?", ["ETS", "Same month last year", "Straight line"], best, "Smallest MAPE.")


# ======================================================================================================== 4.6
R, D_, VC, FC = 320, 365, 28000, 3600000000


def prof(o, a, fc=FC):
    return R * D_ * o * (a - VC) - fc


def PF(o, a, fc=FC):
    return f"=320*365*{o:g}*({a:.0f}-28000)-{fc:.0f}"


def m46(m, k):
    h24 = H[(H.Check_In_Year == 2024) & (H.Is_Cancelled == 0)]
    h23 = H[(H.Check_In_Year == 2023) & (H.Is_Cancelled == 0)]
    SY = 'SUMIFS(tHotel[{c}],tHotel[Check_In_Year],{y},tHotel[Is_Cancelled],0{x})'

    def adr(cat=None, y=2024):
        sub = H[(H.Check_In_Year == y) & (H.Is_Cancelled == 0)]
        x = ""
        if cat:
            sub = sub[sub.Room_Category == cat]
            x = f',tHotel[Room_Category],"{cat}"'
        return (f"the {y} average daily rate{' for ' + cat + ' rooms' if cat else ''}: stayed revenue ÷ room nights",
                "=" + SY.format(c="Reservation_Value_NGN", y=y, x=x) + "/" + SY.format(c="Nights", y=y, x=x),
                float(sub.Reservation_Value_NGN.sum() / sub.Nights.sum()), N)

    slide(m, "4.6.1")
    run(m, "Build the model's inputs from the data", [
        "ADR (average daily rate) = stayed revenue ÷ room nights sold: two SUMIFS on tHotel for 2024, Is_Cancelled = 0.",
        "Occupancy = room nights sold ÷ (320 rooms × 366 nights in 2024).",
        "Profit = rooms × 365 × occupancy × (ADR − ₦28,000 variable cost) − ₦3.6bn fixed cost.",
        "Each input is one cell: change it and the profit changes. That is what-if analysis."],
        [adr(), ("the 2024 occupancy (room nights ÷ 320 × 366)", "=" + SY.format(c="Nights", y=2024, x="") + "/(320*366)",
                 float(h24.Nights.sum() / (320 * 366)), "pct"),
         ("room nights sold in 2024", "=" + SY.format(c="Nights", y=2024, x=""), int(h24.Nights.sum()), "int"),
         ("stayed revenue in 2024", "=" + SY.format(c="Reservation_Value_NGN", y=2024, x=""), float(h24.Reservation_Value_NGN.sum()), N),
         adr("Standard"), adr("Deluxe"), adr("Executive"), adr(None, 2023),
         ("the base-case profit (occupancy 47%, ADR ₦103,300)", PF(0.47, 103300), prof(0.47, 103300), N),
         ("the profit if ADR stayed at ₦103,300 but occupancy reached 50%", PF(0.5, 103300), prof(0.5, 103300), N)])
    m.mc("What-if analysis means ...", ["changing inputs to see how the result changes", "checking spelling",
                                        "sorting data", "drawing a pie chart"], "A", "Inputs → model → result.")

    slide(m, "4.6.2")
    need = lambda P, o: VC + (P + FC) / (R * D_ * o)  # noqa: E731
    G = "=28000+({p:.0f}+3600000000)/(320*365*{o:g})"
    run(m, "Find the input that hits a target (Goal Seek, worked by algebra)", [
        "Data › What-If Analysis › Goal Seek: Set cell = profit, To value = 1000000000, By changing = the ADR cell.",
        "Check Goal Seek's answer by algebra: ADR = 28,000 + (target + fixed cost) ÷ (320 × 365 × occupancy).",
        "Put the answer back into the model: the profit must equal the target.",
        "Change the target or the occupancy and solve again."],
        [("the ADR needed for ₦1bn profit at 47% occupancy", G.format(p=1e9, o=0.47), need(1e9, 0.47), N),
         ("the profit at that ADR (it must be ₦1bn)", "=320*365*0.47*((28000+(1000000000+3600000000)/(320*365*0.47))-28000)-3600000000",
          1e9, N),
         ("the ADR needed for ₦2bn profit at 47% occupancy", G.format(p=2e9, o=0.47), need(2e9, 0.47), N),
         ("the break-even ADR, for zero profit, at 47% occupancy", G.format(p=0, o=0.47), need(0, 0.47), N),
         ("the ADR needed for ₦1bn profit at 50% occupancy", G.format(p=1e9, o=0.5), need(1e9, 0.5), N),
         ("the ADR needed for ₦1bn profit at 55% occupancy", G.format(p=1e9, o=0.55), need(1e9, 0.55), N),
         ("the ADR needed for ₦500m profit at 45% occupancy", G.format(p=5e8, o=0.45), need(5e8, 0.45), N),
         ("the ADR increase on ₦103,300 needed for ₦1bn at 47%", "=28000+(1000000000+3600000000)/(320*365*0.47)-103300",
          need(1e9, 0.47) - 103300, N),
         ("the break-even ADR at 40% occupancy", G.format(p=0, o=0.4), need(0, 0.4), N)])
    m.do([("Type the model on a blank sheet: occupancy 47%, ADR 103300, and the profit formula. Data › What-If Analysis › Goal Seek: "
           "Set cell = profit, To value 1000000000, By changing = ADR.", "ADR becomes about 111,795, the same as the worked example.")])
    m.tf("Goal Seek changes exactly one input cell.", True, "For several inputs, use scenarios.")

    slide(m, "4.6.3")
    oc = lambda P, a: (P + FC) / (R * D_ * (a - VC))  # noqa: E731
    OQ = "=({p:.0f}+3600000000)/(320*365*({a:.0f}-28000))"
    run(m, "Check whether Goal Seek's answer is possible", [
        "Solve for occupancy instead: (target + fixed cost) ÷ (320 × 365 × (ADR − 28,000)).",
        "An occupancy above 100% is impossible: Goal Seek still returns it without a warning.",
        "Always sanity-check the answer against the real limits (rooms, demand, prices).",
        "Change the target or the ADR and test again."],
        [("the occupancy needed for ₦1bn at ADR ₦103,300", OQ.format(p=1e9, a=103300), oc(1e9, 103300), "pct"),
         ("the occupancy needed for ₦6bn at ADR ₦103,300", OQ.format(p=6e9, a=103300), oc(6e9, 103300), "pct"),
         ("the occupancy needed for ₦3bn at ADR ₦103,300", OQ.format(p=3e9, a=103300), oc(3e9, 103300), "pct"),
         ("the occupancy needed for ₦2bn at ADR ₦103,300", OQ.format(p=2e9, a=103300), oc(2e9, 103300), "pct"),
         ("the break-even occupancy at ADR ₦103,300", OQ.format(p=0, a=103300), oc(0, 103300), "pct"),
         ("the occupancy needed for ₦4bn at ADR ₦103,300", OQ.format(p=4e9, a=103300), oc(4e9, 103300), "pct"),
         ("the occupancy needed for ₦1bn at ADR ₦120,000", OQ.format(p=1e9, a=120000), oc(1e9, 120000), "pct"),
         ("the occupancy needed for ₦5bn at ADR ₦120,000", OQ.format(p=5e9, a=120000), oc(5e9, 120000), "pct")])
    m.yn("Goal Seek returns 109% occupancy for a ₦6bn target. Is the target reachable at this ADR?", "No",
         "More than 100% of rooms is impossible.")

    slide(m, "4.6.4")
    run(m, "Fill a one-variable data table (worked as formulas)", [
        "Type occupancies 40%, 45% ... 70% down a column; put =profit cell one row above and one column right of the first value.",
        "Select the block › Data › What-If Analysis › Data Table › Column input cell = the occupancy cell › OK.",
        "Each row recalculates the model with that occupancy (ADR fixed at ₦100,000).",
        "The worked rows show the same model typed out, so you can check any row."],
        [(f"the profit at {round(o * 100)}% occupancy and ADR ₦100,000", PF(o, 100000), prof(o, 100000), N)
         for o in (0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.35, 0.75)])
    m.do([("Build the one-variable Data Table on a blank sheet (occupancy 40%-70% in steps of 5%).",
           "The values match the worked example: −₦236,160,000 at 40% and ₦604,800,000 at 50%.")])

    slide(m, "4.6.5")
    run(m, "Read a two-variable data table (occupancy × ADR)", [
        "Occupancies down the side, ADRs across the top, the profit formula in the top-left corner.",
        "Data › What-If Analysis › Data Table › Row input cell = ADR, Column input cell = occupancy.",
        "Each cell = the model at that row's occupancy and that column's ADR.",
        "Check any cell with the typed model (worked example)."],
        [(f"the profit at {round(o * 100)}% occupancy and ADR ₦{a // 1000}k", PF(o, a), prof(o, a), N)
         for o, a in ((0.4, 80000), (0.6, 120000), (0.5, 80000), (0.7, 80000), (0.4, 120000), (0.5, 120000), (0.7, 120000),
                      (0.6, 80000), (0.45, 120000))])
    m.mc("A two-variable data table changes ...", ["two inputs at once, one down the side and one across the top", "two outputs",
                                                   "two sheets", "two charts"], "A", "Row and column input cells.")

    slide(m, "4.6.6")
    be = lambda a: FC / (R * D_ * (a - VC))  # noqa: E731
    run(m, "Find the break-even point in a sensitivity table", [
        "For each ADR, the lowest profitable occupancy is the break-even: fixed cost ÷ (320 × 365 × (ADR − 28,000)).",
        "In the grid, it is the first row where the profit turns positive.",
        "The steeper the change from row to row, the more sensitive profit is to that input.",
        "Change the ADR to read another column."],
        [(f"the break-even occupancy at ADR ₦{a:,}", f"=3600000000/(320*365*({a}-28000))", be(a), "pct")
         for a in (80000, 100000, 90000, 110000, 120000, 130000, 95036, 111564)]
        + [("the extra profit from 5 more points of occupancy at ADR ₦100,000", "=320*365*0.05*(100000-28000)",
            R * D_ * 0.05 * 72000, N)])
    m.tf("At a higher ADR, the hotel breaks even at a lower occupancy.", True, "Each night earns more.")

    slide(m, "4.6.7")
    sc = pd.DataFrame({"Scenario": list(F6.SCEN), "Occupancy": [v[0] for v in F6.SCEN.values()],
                       "ADR": [round(float(v[1]), 0) for v in F6.SCEN.values()], "Fixed_Cost": [v[2] for v in F6.SCEN.values()]})
    sc["P"] = [prof(o, a, f) for o, a, f in zip(sc.Occupancy, sc.ADR, sc.Fixed_Cost)]
    sc["Rv"] = [R * D_ * o * a for o, a in zip(sc.Occupancy, sc.ADR)]
    m.table(sc[["Scenario", "Occupancy", "ADR", "Fixed_Cost"]], "tScen", "Three Atlantic Pearl 2025 scenarios",
            fmts={"Occupancy": "pct", "ADR": N, "Fixed_Cost": N},
            calc={"Revenue": ("=320*365*[@Occupancy]*[@ADR]", N, [float(x) for x in sc.Rv]),
                  "Profit": ("=320*365*[@Occupancy]*([@ADR]-28000)-[@Fixed_Cost]", N, [float(x) for x in sc.P])},
            label="tScen: the scenario inputs as Scenario Manager would store them, with live profit")
    P = dict(zip(sc.Scenario, sc.P))
    Rv = dict(zip(sc.Scenario, sc.Rv))
    run(m, "Store and compare named scenarios", [
        "Data › What-If Analysis › Scenario Manager › Add: name Pessimistic, changing cells = occupancy, ADR, fixed cost; type its "
        "values. Repeat for Base and Optimistic.",
        "Show each scenario: the model cells switch to its values.",
        "tScen above holds the same three scenarios with live profit; read one with SUMIF on the Scenario name.",
        "Change the name in SUMIF to read another scenario."],
        [("the Pessimistic profit", '=SUMIF(tScen[Scenario],"Pessimistic",tScen[Profit])', P["Pessimistic"], N),
         ("the Base profit", '=SUMIF(tScen[Scenario],"Base",tScen[Profit])', P["Base"], N),
         ("the Optimistic profit", '=SUMIF(tScen[Scenario],"Optimistic",tScen[Profit])', P["Optimistic"], N),
         ("the Base revenue", '=SUMIF(tScen[Scenario],"Base",tScen[Revenue])', Rv["Base"], N),
         ("the Optimistic revenue", '=SUMIF(tScen[Scenario],"Optimistic",tScen[Revenue])', Rv["Optimistic"], N),
         ("the Pessimistic revenue", '=SUMIF(tScen[Scenario],"Pessimistic",tScen[Revenue])', Rv["Pessimistic"], N),
         ("Optimistic profit minus Base profit",
          '=SUMIF(tScen[Scenario],"Optimistic",tScen[Profit])-SUMIF(tScen[Scenario],"Base",tScen[Profit])',
          P["Optimistic"] - P["Base"], N),
         ("how many scenarios make a loss", '=COUNTIF(tScen[Profit],"<0")', int((sc.P < 0).sum()), "int"),
         ("the Pessimistic profit if fixed cost had stayed at ₦3.6bn", PF(float(sc.Occupancy[0]), float(sc.ADR[0])),
          prof(float(sc.Occupancy[0]), float(sc.ADR[0])), N)])
    m.mc("Scenario Manager is the right tool when ...", ["several inputs change together as a named case",
                                                         "one input must hit a target", "you need a chart",
                                                         "you want to sort"], "A", "Named sets of inputs.")

    slide(m, "4.6.8")
    run(m, "Summarise the scenarios for management", [
        "Scenario Manager › Summary › Result cells = profit › OK: a new sheet with one column per scenario.",
        "Read worst and best case with MIN and MAX of tScen[Profit]; the swing = best − worst.",
        "Name the best and worst scenario with INDEX + MATCH.",
        "Report the swing as the range management must plan for."],
        [("the worst-case profit", "=MIN(tScen[Profit])", float(sc.P.min()), N),
         ("the best-case profit", "=MAX(tScen[Profit])", float(sc.P.max()), N),
         ("the swing (best minus worst)", "=MAX(tScen[Profit])-MIN(tScen[Profit])", float(sc.P.max() - sc.P.min()), N),
         ("the name of the best scenario", "=INDEX(tScen[Scenario],MATCH(MAX(tScen[Profit]),tScen[Profit],0))",
          sc.Scenario[sc.P.idxmax()], "text"),
         ("the name of the worst scenario", "=INDEX(tScen[Scenario],MATCH(MIN(tScen[Profit]),tScen[Profit],0))",
          sc.Scenario[sc.P.idxmin()], "text"),
         ("the Base profit margin (profit ÷ revenue)", '=SUMIF(tScen[Scenario],"Base",tScen[Profit])/SUMIF(tScen[Scenario],"Base",'
          'tScen[Revenue])', P["Base"] / Rv["Base"], "pct"),
         ("the average profit across the three scenarios", "=AVERAGE(tScen[Profit])", float(sc.P.mean()), N),
         ("the gap between the highest and lowest occupancy", "=MAX(tScen[Occupancy])-MIN(tScen[Occupancy])",
          float(sc.Occupancy.max() - sc.Occupancy.min()), "pct"),
         ("the gap between the highest and lowest ADR", "=MAX(tScen[ADR])-MIN(tScen[ADR])", float(sc.ADR.max() - sc.ADR.min()), N)])
    m.tf("A scenario summary is pasted values: it does not update when you edit a scenario.", True, "Create it again.")

    slide(m, "4.6.9")
    run(m, "Record where every input came from", [
        "Inputs: count the rows and dates the model used (2024 stayed bookings from tHotel).",
        "Assumptions: list every typed number (320 rooms, ₦28,000, ₦3.6bn, scenario values) with its source.",
        "Tools: name each what-if tool used and where its output is.",
        "Limits: annual averages, no seasonality, demand caps assumed."],
        [("the 2024 stayed bookings behind the inputs", "=COUNTIFS(tHotel[Check_In_Year],2024,tHotel[Is_Cancelled],0)", len(h24), "int"),
         ("all rows in tHotel", "=ROWS(tHotel)", len(H), "int"),
         ("the cancelled bookings in 2024 (left out of the model)", "=COUNTIFS(tHotel[Check_In_Year],2024,tHotel[Is_Cancelled],1)",
          int(((H.Check_In_Year == 2024) & (H.Is_Cancelled == 1)).sum()), "int"),
         ("the stayed bookings in 2023", "=COUNTIFS(tHotel[Check_In_Year],2023,tHotel[Is_Cancelled],0)", len(h23), "int"),
         ("room nights sold in 2023", "=" + SY.format(c="Nights", y=2023, x=""), int(h23.Nights.sum()), "int"),
         ("stayed revenue in 2023", "=" + SY.format(c="Reservation_Value_NGN", y=2023, x=""), float(h23.Reservation_Value_NGN.sum()), N),
         ("the 2024 cancellation rate", "=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Check_In_Year],2024)",
          float(H[H.Check_In_Year == 2024].Is_Cancelled.mean()), "pct"),
         ("the 2023 cancellation rate", "=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Check_In_Year],2023)",
          float(H[H.Check_In_Year == 2023].Is_Cancelled.mean()), "pct")])
    m.open("Write the four-line documentation note (inputs, assumptions, tools, limits) for the Atlantic Pearl model.",
           "Inputs: 2024 stayed bookings from tHotel. Assumptions: 320 rooms, ₦28,000 variable cost, ₦3.6bn fixed cost, scenario "
           "values. Tools: Goal Seek, one- and two-variable data tables, three scenarios. Limits: annual averages, no seasonality.")
