"""Edition 4 · Week 3 · Module 3.6B KPIs and Time Comparisons with PivotTables.

Year, year-to-date, growth and share figures are checked with SUMIFS / COUNTIFS on tLines (order_year and order_month are
columns of the view); the retail, hospital and university KPI sets are worked on tDash / tDashStores, tAdm23 / tCensus and tCV.
"""
from __future__ import annotations

import pandas as pd

from v4w3k import A, CEN, CV, DS, DSS, DV, L, N, NETX, TX, X, practical, q, slide

NETL = L[L.order_status.isin(["Delivered", "Completed"])]


def ny(y, months=None):
    d = NETL[NETL.order_year == y]
    if months:
        d = d[d.order_month.str[-2:].astype(int) <= months]
    return d.total_price.sum()


def m36b(m, k):
    # 3.6.15
    slide(m, "3.6.15")
    f23, v23 = NETX("tLines", [("order_year", "=", 2023)])
    m.worked([("2023 net revenue (Year on Rows)", f23, v23, N, "one PivotTable row")], label="Worked example: a year row checked")
    for y in [2022, 2021]:
        f, v = NETX("tLines", [("order_year", "=", y)])
        m.num(f"Same steps: {y} net revenue.", v, "SUMIFS × 2 statuses.", fmt=N, formula=f, data="tLines")
    f, v = NETX("tLines", [("order_year", "=", 2024)], count=True)
    m.num("Same steps: 2024 net lines.", v, "COUNTIFS × 2.", formula=f, data="tLines")
    f, v = NETX("tLines", [("order_date", ">=", pd.Timestamp(2025, 11, 1)), ("order_date", "<", pd.Timestamp(2025, 12, 1))])
    m.num("Same steps, Year then Month on Rows: November 2025 net revenue.", v, "order_month = 2025-11.", fmt=N, formula=f, data="tLines")
    m.mc("Every year shows the same total. Why?", ["tDimDate is not related to the fact table", "The data has one year", "Values is a Count",
                                                  "The slicer is off"], "A", "Relate on the order date.")

    # 3.6.16
    slide(m, "3.6.16")
    fm, vm = NETX("tLines", [("order_year", "=", 2025), ("order_date", "<", pd.Timestamp(2025, 4, 1))])
    m.worked([("2025 year to date at March", fm, vm, N, "Jan + Feb + Mar")], label="Worked example: YTD checked")
    for mo, nm in [(6, "June"), (9, "September")]:
        f, v = NETX("tLines", [("order_year", "=", 2025), ("order_date", "<", pd.Timestamp(2025, mo + 1, 1))])
        m.num(f"Same steps: 2025 year to date at {nm}.", v, "Months up to and including.", fmt=N, formula=f, data="tLines")
    f, v = NETX("tLines", [("order_year", "=", 2024), ("order_date", "<", pd.Timestamp(2024, 7, 1))])
    m.num("Same steps: 2024 year to date at June.", v, "Restarts each January.", fmt=N, formula=f, data="tLines")
    m.tf("December's year to date must equal the year's total.", True, "₦386,719,300 for 2025.")
    m.pick("Running Total In: which Base field?", ["Month", "Year", "category"], "Month", "Not Year.")

    # 3.6.17
    slide(m, "3.6.17")
    v22, v24, v25 = ny(2022), ny(2024), ny(2025)
    m.worked([("2023 growth on 2022 (%)", f"=ROUND(100*({v23:.0f}/{v22:.0f}-1),1)", round(100 * (v23 / v22 - 1), 1), "dec1", "% Difference From"),
              ("2023 difference from 2022", f"={v23:.0f}-{v22:.0f}", v23 - v22, N, "Difference From")],
             label="Worked example: growth from two PivotTable rows")
    m.num("Same steps: 2025 growth on 2024 (%, 1 decimal).", round(100 * (v25 / v24 - 1), 1), "This ÷ last − 1.", fmt="dec1",
          formula=f"=ROUND(100*({v25:.0f}/{v24:.0f}-1),1)")
    m.num("Same steps: 2025 difference from 2024.", v25 - v24, "This − last.", fmt=N, formula=f"={v25:.0f}-{v24:.0f}")
    v21 = ny(2021)
    m.num("Same steps: 2022 growth on 2021 (%, 1 decimal).", round(100 * (v22 / v21 - 1), 1), "This ÷ last − 1.", fmt="dec1",
          formula=f"=ROUND(100*({v22:.0f}/{v21:.0f}-1),1)")
    m.mc("Why is 2020's % Difference From cell blank?", ["There is no previous year", "An error", "It was filtered out", "Zero sales"], "A",
         "Correct as blank.")
    m.pick("Base item for growth on last year?", ["(previous)", "2024", "(next)"], "(previous)", "Keeps working next year.")

    # 3.6.18
    slide(m, "3.6.18")
    tot = NETL.total_price.sum()
    fz = ('=ROUND(100*(SUMIFS(tLines[total_price],tLines[customer_zone],"South-West",tLines[order_status],"Delivered")+SUMIFS(tLines[total_price],'
          f'tLines[customer_zone],"South-West",tLines[order_status],"Completed"))/{tot:.0f},1)')
    sw = NETL[NETL.customer_zone == "South-West"].total_price.sum()
    m.worked([("South-West share (%)", fz, round(100 * sw / tot, 1), "dec1", "% of Column Total")], label="Worked example: a zone share")
    for z in ["South-South", "North-East", "North-West"]:
        v = NETL[NETL.customer_zone == z].total_price.sum()
        f = (f'=ROUND(100*(SUMIFS(tLines[total_price],tLines[customer_zone],"{z}",tLines[order_status],"Delivered")+SUMIFS(tLines[total_price],'
             f'tLines[customer_zone],"{z}",tLines[order_status],"Completed"))/{tot:.0f},1)')
        m.num(f"Same steps: {z} share (%, 1 decimal).", round(100 * v / tot, 1), "Zone ÷ total.", fmt="dec1", formula=f, data="tLines")
    f, v = NETX("tLines", [("customer_zone", "North-East")], count=True)
    m.num("Same steps: North-East net lines.", v, "COUNTIFS × 2.", formula=f, data="tLines")
    m.pick("Years on Columns; each year's zone shares should add to 100%. Use…", ["% of Column Total", "% of Grand Total", "% of Row Total"],
           "% of Column Total", "Each column on its own.")

    # 3.6.19
    slide(m, "3.6.19")
    m.worked([("₦#,##0 on net revenue (TEXT shows the look)", f'=TEXT({tot:.0f},"#,##0")', f"{tot:,.0f}", "gen", "Number Format in the field"),
              ("0.0% on a share", '=TEXT(0.516,"0.0%")', "51.6%", "gen", "")], label="Worked example: the formats")
    m.short('Same steps: =TEXT(0.238,"0.0%") shows…', "23.8%", "One decimal.")
    m.short('Same steps: =TEXT(9919,"#,##0") shows…', "9,919", "Thousands separator.")
    m.pick("Rename 'Count of transaction_id' to…", ["Lines", "Net revenue", "Growth %"], "Lines", "Plain words.")
    m.mc("You format the cells, not the field, then refresh. Result?", ["The format may be lost", "It stays forever", "The values change",
                                                                       "Excel locks the cells"], "A", "Use Value Field Settings.")
    m.tf("A custom name cannot be exactly the same as the source field name.", True, "Add a space or new word.")

    # 3.6.20
    slide(m, "3.6.20")
    s, p = DS.Sales.sum(), DS.Profit.sum()
    m.worked([("Sales FY2025", "=SUM(tDash[Sales])", s, N, ""),
              ("Margin % = Profit ÷ Sales", "=ROUND(100*SUM(tDash[Profit])/SUM(tDash[Sales]),2)", round(100 * p / s, 2), "dec2", "12.74"),
              ("Basket value = Sales ÷ 1,687 orders", "=ROUND(SUM(tDash[Sales])/1687,0)", round(s / 1687), N, "distinct orders")],
             label="Worked example: the retail KPIs")
    m.num("Same steps: units per basket (Quantity ÷ 1,687 orders, 1 decimal).", round(DS.Quantity.sum() / 1687, 1), "Sum of Quantity ÷ orders.",
          fmt="dec1", formula="=ROUND(SUM(tDash[Quantity])/1687,1)", data="tDash")
    m.num("Same steps: target attainment (%, 1 decimal).", round(100 * s / DSS.Target.sum(), 1), "Sales ÷ total annual target.", fmt="dec1",
          formula="=ROUND(100*SUM(tDashStores[Sales])/SUM(tDashStores[Target]),1)", data="tDashStores")
    sws = DS[DS.Zone == "South-West"]
    f, v = X("SUMIFS", "tDash", [("Zone", "South-West")], "Profit")
    m.num("Same steps: South-West margin % (2 decimals).", round(100 * sws.Profit.sum() / sws.Sales.sum(), 2), "Zone profit ÷ zone sales.",
          fmt="dec2", formula=f'=ROUND(100*{f[1:]}/SUMIFS(tDash[Sales],tDash[Zone],"South-West"),2)', data="tDash")
    q(m, "Same steps: Technology Sales.", "SUMIFS", "tDash", [("Category", "Technology")], "SUMIFS.", col="Sales", fmt=N)
    m.mc("Why divide by distinct orders, not lines?", ["One order has several lines", "Lines are blank", "Orders are faster", "Excel requires it"],
         "A", "Basket = order.")

    # 3.6.21
    slide(m, "3.6.21")
    m.worked([("2023 admissions", "=COUNTA(tAdm23[Episode_ID])", len(A), "int", "count of rows"),
              ("ALOS (days, 1 decimal)", "=ROUND(AVERAGE(tAdm23[LOS_Days]),1)", round(A.LOS_Days.mean(), 1), "dec1", ""),
              ("Median LOS", "=MEDIAN(tAdm23[LOS_Days])", A.LOS_Days.median(), "int", "a few long stays pull the average up")],
             label="Worked example: the hospital KPIs (2023)")
    m.num("Same steps: 30-day readmission rate (%, 1 decimal).", round(100 * (A.Readmitted_30d == "Yes").mean(), 1), "Yes ÷ admissions.",
          fmt="dec1", formula='=ROUND(100*COUNTIF(tAdm23[Readmitted_30d],"Yes")/COUNTA(tAdm23[Episode_ID]),1)', data="tAdm23")
    m.num("Same steps: cost per admission (whole naira).", round(A.Bill_Amount_NGN.mean()), "Average of the bill.", fmt=N,
          formula="=ROUND(AVERAGE(tAdm23[Bill_Amount_NGN]),0)", data="tAdm23")
    m.num("Same steps: average occupancy from the census (%, 1 decimal).", round(100 * CEN.Occupancy_Pct.mean(), 1), "Daily census.", fmt="dec1",
          formula="=ROUND(100*AVERAGE(tCensus[Occupancy_Pct]),1)", data="tCensus")
    f, v = X("AVERAGEIFS", "tAdm23", [("Department", "Surgery")], "LOS_Days")
    m.num("Same steps: Surgery average length of stay, to 1 decimal.", round(v, 1), "AVERAGEIFS.", fmt="dec1", formula=f"=ROUND({f[1:]},1)", data="tAdm23")
    m.pick("Bed occupancy comes from…", ["The daily bed census", "Admissions", "Patients"], "The daily bed census", "Different grain.")

    # 3.6.22
    slide(m, "3.6.22")
    m.worked([("Enrolment", "=COUNTA(tCV[Matric_No])", len(CV), "int", ""),
              ("Average exam score (1 decimal)", "=ROUND(AVERAGE(tCV[Final_Score]),1)", round(CV.Final_Score.mean(), 1), "dec1", "")],
             label="Worked example: the university KPIs")
    m.num("Same steps: Grade A rate (%, 1 decimal).", round(100 * (CV.Grade == "A").mean(), 1), "A ÷ enrolment.", fmt="dec1",
          formula='=ROUND(100*COUNTIF(tCV[Grade],"A")/COUNTA(tCV[Matric_No]),1)', data="tCV")
    m.num("Same steps: average attendance (%, 1 decimal).", round(CV.Lecture_Attendance_Pct.mean(), 1), "AVERAGE.", fmt="dec1",
          formula="=ROUND(AVERAGE(tCV[Lecture_Attendance_Pct]),1)", data="tCV")
    q(m, "Same steps: at-risk students (At_Risk = Yes).", "COUNTIFS", "tCV", [("At_Risk", "Yes")], "The flag.")
    q(m, "Same steps: Engineering students at risk.", "COUNTIFS", "tCV", [("Faculty", "Engineering"), ("At_Risk", "Yes")], "Two conditions.")
    m.mc("With 'below 60' instead of 'below 62', at-risk falls from 1,591 to 1,206. Lesson?", ["Write each definition down",
                                                                                               "The data changed", "Excel rounded", "Use averages"],
         "A", "Definitions change results.")

    # 3.6.23
    slide(m, "3.6.23")
    f20, v20 = NETX("tLines", [("order_year", "=", 2020)])
    m.worked([("2020 after relating order_date", f20, v20, N, "not ₦1,256,619,400")], label="Worked example: compare with the source")
    q(m, "Same steps: 2025 net lines for Card payments (the view has payment_method).", "COUNTIFS", "tLines",
      [("order_year", "=", 2025), ("payment_method", "Card")], "Compare with the PivotTable cell.")
    q(m, "Same steps: Gold tier gross value in 2024.", "SUMIFS", "tLines", [("membership_tier", "Gold"), ("order_year", "=", 2024)], "Two filters.",
      col="total_price", fmt=N)
    m.pick("After a source change, what do you do first?", ["Data › Refresh All", "Rebuild the PivotTable", "Retype the totals"],
           "Data › Refresh All", "PivotTables do not update on their own.")
    m.mc("Same number on every row. First check?", ["Diagram View relationships", "Number format", "Column width", "Sheet name"], "A",
         "Commonest fault.")

    # 3.6.24
    slide(m, "3.6.24")
    m.worked([("Gross total", "=SUM(tTransactions[total_price])+0", 1394713700, N, "Values › Sum")], label="Worked example: the first row of the table")
    m.pick("Unique customers?", ["Distinct Count", "Running Total In", "% Difference From", "% of Grand Total"], "Distinct Count", "Data Model only.")
    m.pick("Year to date?", ["Running Total In", "Distinct Count", "% Difference From"], "Running Total In", "Base field Month.")
    m.pick("Growth on last year?", ["% Difference From (previous)", "% of Grand Total", "Running Total In"], "% Difference From (previous)",
           "Base field Year.")
    m.pick("Category share?", ["% of Grand Total", "Distinct Count", "Running Total In"], "% of Grand Total", "Shares add to 100%.")
    m.pick("Where is the Net flag made?", ["Power Query (Conditional Column)", "The PivotTable", "A chart"], "Power Query (Conditional Column)",
           "Flags in Power Query.")
    m.mc("A number looks wrong. Ask first…", ["Which filters is this cell under?", "Is the font right?", "Is the file saved?",
                                             "How wide is the column?"], "A", "Filters.")


# ====================================================================================================== 3.7
ZONES = ["South-West", "South-South", "North-Central", "South-East"]
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
M_FMT = '#,##0,,"m"'


def _mrange(mo, extra=""):
    nxt = f"DATE(2025,{mo + 1},1)" if mo < 12 else "DATE(2026,1,1)"
    return f'tDash[Order_Date],">="&DATE(2025,{mo},1),tDash[Order_Date],"<"&{nxt}{extra}'


def m37(m, k):
    import pandas as pd
    zs = DS.groupby("Zone")[["Sales", "Profit"]].sum()
    dfz = pd.DataFrame({"Zone": ZONES})
    # 3.7.1
    slide(m, "3.7.1")
    tz = m.table(dfz, "tChZone", "FY2025 sales and margin by zone (live SUMIFS on tDash)",
                 calc={"Sales": ("=SUMIFS(tDash[Sales],tDash[Zone],[@Zone])", N, [float(zs.loc[z, "Sales"]) for z in ZONES]),
                       "Profit": ("=SUMIFS(tDash[Profit],tDash[Zone],[@Zone])", N, [float(zs.loc[z, "Profit"]) for z in ZONES]),
                       "Margin": ("=[@Profit]/[@Sales]", "pct", [float(zs.loc[z, "Profit"] / zs.loc[z, "Sales"]) for z in ZONES])},
                 label="The chart data: FY2025 by zone (live SUMIFS on tDash; every 3.7 zone chart reads this table)")
    m.chart("column", [{"name": "Sales", "categories": tz.ref("Zone"), "values": tz.ref("Sales"), "labels": True, "label_fmt": M_FMT}],
            "South-West led FY2025 with ₦250.1m", y_fmt=M_FMT, legend=False)
    practical(m, "From default to effective", [
        "Select tChZone[Zone] and tChZone[Sales] › Insert › Column › Clustered Column.",
        "Delete the legend; change the title to the finding: South-West led FY2025 with ₦250.1m.",
        "Chart Design › Change Colors: one colour; remove any 3D effect."])
    m.worked([("Height of the tallest bar (South-West)", "=" + tz.cell(0, "Sales"), float(zs.loc["South-West", "Sales"]), N, "the title's number"),
              ("Shown in ₦m (1 decimal)", f"=ROUND({tz.cell(0, 'Sales')}/1000000,1)", round(zs.loc["South-West", "Sales"] / 1e6, 1), "dec1", "₦250.1m")],
             label="Worked example: the number the title states")
    for i, z in enumerate(ZONES[1:], 1):
        m.num(f"Same steps: the {z} bar in ₦m (1 decimal).", round(zs.loc[z, "Sales"] / 1e6, 1), "÷ 1,000,000.", fmt="dec1",
              formula=f"=ROUND({tz.cell(i, 'Sales')}/1000000,1)", data="tChZone")
    m.mc("Which is the best chart title?", ["South-West led FY2025 with ₦250.1m", "Sum of Sales by Zone", "Chart 1", "Sales"], "A", "States the finding.")
    m.tf("3D effects make a chart easier to read.", False, "They distort.")

    # 3.7.2
    slide(m, "3.7.2")
    m.worked([("Series in the zone chart", "=COLUMNS(tChZone[Sales])", 1, "int", "one series → delete the legend"),
              ("Points in that series", "=ROWS(tChZone)", 4, "int", "one column per zone")], label="Worked example: count the parts")
    m.short("Which key opens the Format pane of the selected chart part?", "Ctrl+1", "Any part.", alts=("ctrl 1", "ctrl+ 1"))
    m.pick("Which part shows ₦0 to ₦300m?", ["Value axis", "Category axis", "Legend", "Chart title"], "Value axis", "The scale.")
    m.pick("Which part lists the zones?", ["Category axis", "Value axis", "Legend"], "Category axis", "The groups.")
    m.tf("Excel's default chart is a finished chart.", False, "A starting point.")

    # 3.7.3
    slide(m, "3.7.3")
    m.worked([("Select the whole chart", "(click the white border)", "Chart area", "gen", "move, size, fonts"),
              ("Select the inner region", "(click inside, near the gridlines)", "Plot area", "gen", "make room for labels")],
             label="Worked example: two selections")
    m.pick("You want all chart text in Calibri 10. Select…", ["Chart area", "Plot area", "A data label"], "Chart area", "Fonts on the chart area.")
    m.pick("Long labels are cut off. Resize…", ["Plot area", "Chart area", "Legend"], "Plot area", "Without shrinking the chart.")
    m.tf("A font set on the plot area changes the chart title.", False, "Set fonts on the chart area.")
    m.yn("Does the plot area hold the gridlines?", "Yes", "Series and gridlines.")

    # 3.7.4
    slide(m, "3.7.4")
    sw, se = zs.loc["South-West", "Sales"], zs.loc["South-East", "Sales"]
    m.worked([("True ratio South-West ÷ South-East", f"=ROUND({tz.cell(0, 'Sales')}/{tz.cell(3, 'Sales')},1)", round(sw / se, 1), "dec1", "axis from ₦0"),
              ("Apparent ratio, axis from ₦100m", f"=ROUND(({tz.cell(0, 'Sales')}-100000000)/({tz.cell(3, 'Sales')}-100000000),1)",
               round((sw - 1e8) / (se - 1e8), 1), "dec1", "misleading")], label="Worked example: a truncated axis exaggerates")
    ss, nc = zs.loc["South-South", "Sales"], zs.loc["North-Central", "Sales"]
    m.num("Same steps: true ratio South-South ÷ North-Central (1 decimal).", round(ss / nc, 1), "From zero.", fmt="dec1",
          formula=f"=ROUND({tz.cell(1, 'Sales')}/{tz.cell(2, 'Sales')},1)", data="tChZone")
    m.num("Same steps: apparent ratio with the axis starting at ₦100m (1 decimal).", round((ss - 1e8) / (nc - 1e8), 1), "Subtract ₦100m from both.",
          fmt="dec1", formula=f"=ROUND(({tz.cell(1, 'Sales')}-100000000)/({tz.cell(2, 'Sales')}-100000000),1)", data="tChZone")
    m.pick("Column and bar value axes should start at…", ["Zero", "The smallest value", "₦100m"], "Zero", "Honest lengths.")
    m.pick("To show ₦250m instead of 250,128,366 use…", ["Display units: Millions", "A smaller font", "A log scale"], "Display units: Millions",
           "Format Axis.")

    # 3.7.5
    slide(m, "3.7.5")
    m.worked([("Gridlines kept", "(Format › Major gridlines › light grey)", "Major only", "gen", "minor removed")], label="Worked example: the clean-up")
    m.pick("Gridline colour?", ["Light grey", "Black", "Red"], "Light grey", "Do not compete with the data.")
    m.yn("Every column has a data label. Keep the gridlines?", "No", "Labels do the job.")
    m.tf("Minor gridlines usually help.", False, "Clutter.")
    m.pick("Tick marks on a monthly axis?", ["None", "Every month, heavy", "Every day"], "None", "Clean.")

    # 3.7.6
    slide(m, "3.7.6")
    m.worked([("Series in the chart", "=COLUMNS(tChZone[[Sales]:[Profit]])", 2, "int", "sales + profit: direct labels")],
             label="Worked example: legend or not?")
    m.yn("Zone sales chart, 1 series: keep the legend?", "No", "The title says it.")
    m.yn("All 4 zones by month, 4 lines: keep a legend?", "Yes", "Top of the chart.")
    m.pick("With 2 or 3 lines, best is…", ["Label each line at its end", "Legend at the bottom-right", "No labels"], "Label each line at its end",
           "Direct labels.")
    m.mc("Why avoid a legend far from the data?", ["The eye jumps back and forth", "It costs memory", "It hides gridlines", "It breaks refresh"],
         "A", "Every point needs a trip.")

    # 3.7.7
    slide(m, "3.7.7")
    m.worked([("South-West label as ₦m", f'="₦"&TEXT({tz.cell(0, "Sales")}/1000000,"0.0")&"m"', f"₦{sw / 1e6:.1f}m", "gen", "readable")],
             label="Worked example: a short label")
    for i, z in [(1, "South-South"), (3, "South-East")]:
        v = zs.loc[z, "Sales"]
        m.short(f"Same steps: the {z} label.", f"₦{v / 1e6:.1f}m", "₦ + millions, 1 decimal.", alts=(f"{v / 1e6:.1f}m", f"{v / 1e6:.1f}"))
    m.pick("Monthly line with 48 points: label…", ["Only the peak", "Every point", "None, ever"], "Only the peak", "Label what matters.")
    m.tf("Labels like ₦250,128,366 are the most readable.", False, "Show ₦250.1m.")

    # 3.7.8
    slide(m, "3.7.8")
    dfm = pd.DataFrame({"Month_No": list(range(1, 13)), "Month": MON})
    ms = DS.groupby(DS.Order_Date.dt.month).Sales.sum()
    nxt = 'IF([@Month_No]=12,DATE(2026,1,1),DATE(2025,[@Month_No]+1,1))'
    calc = {"Sales": (f'=SUMIFS(tDash[Sales],tDash[Order_Date],">="&DATE(2025,[@Month_No],1),tDash[Order_Date],"<"&{nxt})', N,
                      [float(ms[i]) for i in range(1, 13)])}
    zm = DS.groupby([DS.Order_Date.dt.month, "Zone"]).Sales.sum().unstack().fillna(0)
    for z in ZONES:
        calc[z.replace("-", "_")] = (f'=SUMIFS(tDash[Sales],tDash[Zone],"{z}",tDash[Order_Date],">="&DATE(2025,[@Month_No],1),tDash[Order_Date],"<"&{nxt})',
                                     N, [float(zm.loc[i, z]) for i in range(1, 13)])
    tm = m.table(dfm, "tChMonth", "FY2025 monthly sales, total and by zone (live SUMIFS on tDash)", fmts={"Month_No": "gen"}, calc=calc,
                 label="The chart data: FY2025 by month (live SUMIFS on tDash)")
    m.chart("line", [{"name": "Sales", "categories": tm.ref("Month"), "values": tm.ref("Sales")}],
            "Sales build to a late-year peak; November was the best month", y_fmt=M_FMT, legend=False)
    m.worked([("Best month's sales", "=MAX(tChMonth[Sales])", float(ms.max()), N, "title fact"),
              ("Which month", "=INDEX(tChMonth[Month],MATCH(MAX(tChMonth[Sales]),tChMonth[Sales],0))", MON[int(ms.idxmax()) - 1], "gen", "annotation")],
             label="Worked example: the facts behind the title and annotation")
    m.num("Same steps: the weakest month's sales.", float(ms.min()), "MIN of the column.", fmt=N, formula="=MIN(tChMonth[Sales])", data="tChMonth")
    m.short("Same steps: which month was weakest?", MON[int(ms.idxmin()) - 1], "INDEX/MATCH on MIN.", data="tChMonth")
    m.short("Same steps: which month was best for South-West?", MON[int(zm["South-West"].idxmax()) - 1], "INDEX/MATCH on MAX of the zone column.",
            data="tChMonth")
    m.mc("Which part states the scope (shop, period, unit)?", ["Subtitle", "Title", "Annotation", "Legend"], "A", "Title = finding.")

    # 3.7.9
    slide(m, "3.7.9")
    m.worked([("Question: which store sold most?", "(comparison, 12 long names)", "Bar", "gen", "")], label="Worked example: question → chart")
    m.pick("How did sales move month by month?", ["Line", "Pie", "Scatter", "Treemap"], "Line", "Time.")
    m.pick("Does study time relate to score?", ["Scatter", "Line", "Pie", "Column"], "Scatter", "Relationship.")
    m.pick("How long do patients stay?", ["Histogram", "Pie", "Line", "Doughnut"], "Histogram", "Distribution.")
    m.pick("Share of customers by tier (4 parts)?", ["Pie", "Line", "Scatter", "Histogram"], "Pie", "Part of a whole, few slices.")
    m.pick("Compare 4 zones?", ["Column", "Scatter", "Line", "Funnel"], "Column", "Comparison.")
    m.tf("Use a different chart type on each page for variety.", False, "Pick for the question.")

    # 3.7.10
    slide(m, "3.7.10")
    m.chart("column", [{"name": "Sales", "categories": tz.ref("Zone"), "values": tz.ref("Sales")},
                       {"name": "Profit", "categories": tz.ref("Zone"), "values": tz.ref("Profit")}],
            "Clustered columns: sales and profit by zone, FY2025", y_fmt=M_FMT)
    m.worked([("South-West profit column", "=" + tz.cell(0, "Profit"), float(zs.loc["South-West", "Profit"]), N, "second series")],
             label="Worked example: read a clustered column")
    for i, z in enumerate(ZONES[1:], 1):
        m.num(f"Same steps: the {z} profit column.", float(zs.loc[z, "Profit"]), "Read tChZone.", fmt=N, formula="=" + tz.cell(i, "Profit"),
              data="tChZone")
    m.pick("Category names are long and turn diagonal. Switch to…", ["Bar", "Pie", "Line"], "Bar", "Horizontal.")
    m.pick("To show parts of a total in each column use…", ["Stacked column", "Clustered column", "Scatter"], "Stacked column", "Stacked.")

    # 3.7.11
    slide(m, "3.7.11")
    st = DSS.sort_values("Sales", ascending=False)
    dfs = pd.DataFrame({"Store": st.Store_Name.tolist()})
    ts = m.table(dfs, "tChStore", "FY2025 sales by store, largest first (live SUMIFS on tDashStores)",
                 calc={"Sales": ("=SUMIFS(tDashStores[Sales],tDashStores[Store_Name],[@Store])", N, [float(x) for x in st.Sales])},
                 label="The chart data: 12 stores, sorted largest first")
    m.chart("bar", [{"name": "Sales", "categories": ts.ref("Store"), "values": ts.ref("Sales")}], "Lagos - Ikeja sold most in FY2025",
            y_fmt=M_FMT, legend=False, size=(720, 360), rows=19,
            extra=lambda ch: ch.set_y_axis({"reverse": True, "num_font": {"size": 8}}))
    m.worked([("Top bar", "=INDEX(tChStore[Store],1)", st.Store_Name.iloc[0], "gen", "largest on top: Categories in reverse order"),
              ("Its sales", "=MAX(tChStore[Sales])", float(st.Sales.iloc[0]), N, "")], label="Worked example: read the sorted bars")
    m.short("Same steps: the store in the second bar.", st.Store_Name.iloc[1], "INDEX row 2.", data="tChStore")
    m.short("Same steps: the store in the bottom bar.", st.Store_Name.iloc[-1], "INDEX row 12.", data="tChStore")
    m.num("Same steps: sales of the third bar.", float(st.Sales.iloc[2]), "LARGE(…,3).", fmt=N, formula="=LARGE(tChStore[Sales],3)", data="tChStore")
    m.num("Same steps: sales of the bottom bar.", float(st.Sales.iloc[-1]), "MIN.", fmt=N, formula="=MIN(tChStore[Sales])", data="tChStore")
    m.mc("Excel drew the largest bar at the bottom. Fix?", ["Format Axis › Categories in reverse order", "Sort the data descending again",
                                                           "Delete the axis", "Use a pie"], "A", "First row is drawn at the bottom.")

    # 3.7.12
    slide(m, "3.7.12")
    m.chart("line", [{"name": z, "categories": tm.ref("Month"), "values": tm.ref(z.replace("-", "_"))} for z in ZONES],
            "FY2025 monthly sales by zone", y_fmt=M_FMT)
    m.worked([("South-West, November", "=" + tm.cell(10, "South_West"), float(zm.loc[11, "South-West"]), N, "one point on the line")],
             label="Worked example: read a point")
    for z, mo in [("South-South", 9), ("North-Central", 1), ("South-East", 12)]:
        col = z.replace("-", "_")
        m.num(f"Same steps: {z}, {MON[mo - 1]}.", float(zm.loc[mo, z]), "Read tChMonth.", fmt=N, formula="=" + tm.cell(mo - 1, col), data="tChMonth")
    m.pick("Zones on the category axis of a line chart imply…", ["A trend that does not exist", "A correct trend", "Nothing"],
           "A trend that does not exist", "Lines need ordered categories.")

    # 3.7.13
    slide(m, "3.7.13")
    m.chart("area", [{"name": z, "categories": tm.ref("Month"), "values": tm.ref(z.replace("-", "_"))} for z in ZONES],
            "Stacked area: the four zones add up to total sales", subtype="stacked", y_fmt=M_FMT)
    m.worked([("Top of the stack in March (all zones)", f"=SUM({tm.cell(2, 'South_West')}:{tm.cell(2, 'South_East')})", float(ms[3]), N,
               "= tChMonth[Sales] for March")], label="Worked example: layers add up")
    for mo in [7, 10]:
        m.num(f"Same steps: top of the stack in {MON[mo - 1]}.", float(ms[mo]), "Sum the four zone cells.", fmt=N,
              formula=f"=SUM({tm.cell(mo - 1, 'South_West')}:{tm.cell(mo - 1, 'South_East')})", data="tChMonth")
    m.num("Same steps: the South-West share of the June stack (%, 1 decimal).", round(100 * zm.loc[6, "South-West"] / ms[6], 1), "Bottom layer ÷ top.",
          fmt="dec1", formula=f"=ROUND(100*{tm.cell(5, 'South_West')}/{tm.cell(5, 'Sales')},1)", data="tChMonth")
    m.mc("Which layer of a stacked area is easiest to read?", ["The bottom one", "The top one", "The middle one", "All equally"], "A",
         "Upper layers float.")

    # 3.7.14
    slide(m, "3.7.14")
    tiers = ["Silver", "Gold", "Bronze", "Platinum"]
    from v4w3k import CU
    tc = CU.membership_tier.value_counts()
    tt = m.table(pd.DataFrame({"Tier": tiers}), "tChTier", "Customers by membership tier (live COUNTIFS on tCustomers)",
                 calc={"Customers": ("=COUNTIFS(tCustomers[membership_tier],[@Tier])", "int", [int(tc[t]) for t in tiers])},
                 label="The chart data: customers by tier")
    m.chart("pie", [{"name": "Customers", "categories": tt.ref("Tier"), "values": tt.ref("Customers"), "labels": True}],
            "Customers by membership tier", size=(480, 300))
    m.worked([("Silver share (%)", f"=ROUND(100*{tt.cell(0, 'Customers')}/SUM(tChTier[Customers]),1)", round(100 * tc["Silver"] / len(CU), 1),
               "dec1", "29.7%")], label="Worked example: a slice")
    for i, t in enumerate(tiers[1:], 1):
        m.num(f"Same steps: {t} share (%, 1 decimal).", round(100 * tc[t] / len(CU), 1), "Slice ÷ whole.", fmt="dec1",
              formula=f"=ROUND(100*{tt.cell(i, 'Customers')}/SUM(tChTier[Customers]),1)", data="tChTier")
    m.mc("Silver 29.7% and Gold 29.5% look identical in the pie. Better chart?", ["Bar", "Doughnut", "3D pie", "Area"], "A", "Bars show the order.")
    m.num("About how many slices at most for a readable pie?", 5, "About five.")

    # 3.7.15
    slide(m, "3.7.15")
    pm = TX.groupby("payment_method").total_price.sum().sort_values(ascending=False)
    top = pm.index[:4].tolist()
    calc = {"Value": ('=IF([@Method]="Other",SUM(tTransactions[total_price])-SUMIFS(tTransactions[total_price],tTransactions[payment_method],"Paystack")'
                      '-SUMIFS(tTransactions[total_price],tTransactions[payment_method],"Flutterwave")-SUMIFS(tTransactions[total_price],'
                      'tTransactions[payment_method],"Bank Transfer")-SUMIFS(tTransactions[total_price],tTransactions[payment_method],"Cash on Delivery"),'
                      'SUMIFS(tTransactions[total_price],tTransactions[payment_method],[@Method]))', N, [float(pm[t]) for t in top] + [float(pm[4:].sum())])}
    tp = m.table(pd.DataFrame({"Method": top + ["Other"]}), "tChPay", "Order value by payment method, top four + Other (live SUMIFS)", calc=calc,
                 label="The chart data: payment methods")
    m.chart("doughnut", [{"name": "Value", "categories": tp.ref("Method"), "values": tp.ref("Value"), "labels": True, "label_fmt": M_FMT}],
            "Order value by payment method", size=(480, 300))
    m.worked([("Paystack share (%)", f"=ROUND(100*{tp.cell(0, 'Value')}/SUM(tChPay[Value]),1)", round(100 * pm["Paystack"] / pm.sum(), 1), "dec1", "")],
             label="Worked example: a ring segment")
    for i, t in enumerate(top[1:] + ["Other"], 1):
        v = pm[t] if t != "Other" else pm[4:].sum()
        m.num(f"Same steps: {t} share (%, 1 decimal).", round(100 * v / pm.sum(), 1), "Segment ÷ total.", fmt="dec1",
              formula=f"=ROUND(100*{tp.cell(i, 'Value')}/SUM(tChPay[Value]),1)", data="tChPay")
    m.mc("Why group USSD and Card into Other?", ["Small slices become unreadable", "They are wrong", "Excel limits slices to 5", "To hide them"],
         "A", "Top four + Other.")

    # 3.7.16
    slide(m, "3.7.16")
    r = CV[["Lecture_Attendance_Pct", "Final_Score"]].corr().iloc[0, 1]
    m.worked([("Correlation attendance ↔ score", "=ROUND(CORREL(tCV[Lecture_Attendance_Pct],tCV[Final_Score]),2)", round(r, 2), "dec2",
               "CORREL: −1 to 1; Insert › Scatter for the picture")], label="Worked example: measure the relationship")
    r2 = CV[["Study_Hours_Wk", "Final_Score"]].corr().iloc[0, 1]
    m.num("Same steps: correlation study hours ↔ score (2 decimals).", round(r2, 2), "CORREL.", fmt="dec2",
          formula="=ROUND(CORREL(tCV[Study_Hours_Wk],tCV[Final_Score]),2)", data="tCV")
    r3 = CV[["Sleep_Hrs_Night", "Final_Score"]].corr().iloc[0, 1]
    m.num("Same steps: correlation sleep hours ↔ score (2 decimals).", round(r3, 2), "CORREL.", fmt="dec2",
          formula="=ROUND(CORREL(tCV[Sleep_Hrs_Night],tCV[Final_Score]),2)", data="tCV")
    m.pick("r = −0.02 means…", ["No relationship", "Strong positive", "Strong negative"], "No relationship", "Near zero.")
    m.tf("A correlation of 0.47 proves attendance causes higher scores.", False, "Correlation is not cause.")
    m.pick("Both axes of a scatter chart are…", ["Numbers", "Categories", "Dates only"], "Numbers", "Pairs of values.")

    # 3.7.17
    slide(m, "3.7.17")
    m.chart("column", [{"name": "Sales", "categories": tz.ref("Zone"), "values": tz.ref("Sales")}],
            "Sales (columns) and margin (line, right axis)", y_fmt=M_FMT, y_title="Sales ₦m",
            secondary={"type": "line", "name": "Margin", "categories": tz.ref("Zone"), "values": tz.ref("Margin"), "y2_fmt": "0%", "y2_title": "Margin %"})
    m.worked([("South-East margin (line point)", f"=ROUND(100*{tz.cell(3, 'Margin')},1)", round(100 * zs.loc["South-East", "Profit"] / se, 1), "dec1",
               "beats North-Central")], label="Worked example: read the secondary axis")
    for i, z in enumerate(ZONES[:3]):
        m.num(f"Same steps: {z} margin (%, 1 decimal).", round(100 * zs.loc[z, "Profit"] / zs.loc[z, "Sales"], 1), "Margin × 100.", fmt="dec1",
              formula=f"=ROUND(100*{tz.cell(i, 'Margin')},1)", data="tChZone")
    m.pick("Why a secondary axis for margin?", ["It is on a different scale (%)", "To add colour", "Excel requires it"], "It is on a different scale (%)",
           "₦m vs %.")
    m.tf("Both value axes of a combo chart should be titled.", True, "₦m and %.")

    # 3.7.18
    slide(m, "3.7.18")
    st_ = TX.groupby("order_status").total_price.sum()
    m.worked([("Bridge start: gross order value", "=SUM(tTransactions[total_price])*1", float(TX.total_price.sum()), N, "first bar (a total)"),
              ("Step: minus cancelled", '=-SUMIFS(tTransactions[total_price],tTransactions[order_status],"Cancelled")', -float(st_["Cancelled"]), N,
               "a fall")], label="Worked example: a gross-to-net waterfall (SuperMart Online)")
    m.num("Same steps: the 'minus returned' step.", -float(st_["Returned"]), "Negative SUMIFS.", fmt=N,
          formula='=-SUMIFS(tTransactions[total_price],tTransactions[order_status],"Returned")', data="tTransactions")
    m.num("Same steps: the end bar (net).", float(st_["Delivered"] + st_["Completed"]), "Gross − cancelled − returned.", fmt=N,
          formula='=SUM(tTransactions[total_price])-SUMIFS(tTransactions[total_price],tTransactions[order_status],"Cancelled")'
                  '-SUMIFS(tTransactions[total_price],tTransactions[order_status],"Returned")', data="tTransactions")
    m.pick("The end bar is drawn as another step. Fix?", ["Right-click › Set as total", "Delete it", "Change to a line"], "Right-click › Set as total",
           "Total bar.")
    m.mc("Which Excel version first has the Waterfall chart?", ["Excel 2016", "Excel 2007", "Excel 2010", "Only Microsoft 365"], "A",
         "So Excel 2019 has it.")

    # 3.7.19
    slide(m, "3.7.19")
    m.worked([("Shipped as % of placed", f"=ROUND(100*COUNTA(tDeliveries[delivery_id])/COUNTA(tTransactions[transaction_id]),1)",
               round(100 * len(DV) / len(TX), 1), "dec1", "stage 2")], label="Worked example: a funnel stage")
    m.num("Same steps: delivered or completed as % of placed (1 decimal).", round(100 * 9919 / len(TX), 1), "Stage 3 ÷ stage 1.", fmt="dec1",
          formula="=ROUND(100*9919/COUNTA(tTransactions[transaction_id]),1)", data="tTransactions")
    m.num("Same steps: delivered or completed as % of shipped (1 decimal).", round(100 * 9919 / len(DV), 1), "Stage 3 ÷ stage 2.", fmt="dec1",
          formula="=ROUND(100*9919/COUNTA(tDeliveries[delivery_id]),1)", data="tDeliveries")
    m.num("Lines lost between placed and shipped.", len(TX) - len(DV), "11,000 − 10,430.")
    m.tf("Stages of a funnel must each be a subset of the one before.", True, "Otherwise not a funnel.")

    # 3.7.20
    slide(m, "3.7.20")
    sub = NETL.groupby("subcategory").total_price.sum()
    f, v = NETX("tLines", [("subcategory", "Phones")])
    m.worked([("Phones rectangle (net revenue)", f, v, N, "largest")], label="Worked example: one rectangle's value")
    for s_ in ["Laptops", "Furniture", "Appliances"]:
        f, v = NETX("tLines", [("subcategory", s_)])
        m.num(f"Same steps: {s_} net revenue.", v, "SUMIFS × 2.", fmt=N, formula=f, data="tLines")
    m.pick("A treemap answers…", ["Which parts are biggest?", "How did it change over time?", "Is there a correlation?"],
           "Which parts are biggest?", "Areas.")
    m.tf("A treemap shows exact values for small rectangles.", False, "Too small to label.")

    # 3.7.21
    slide(m, "3.7.21")
    bins = [(0, 4), (5, 9), (10, 14), (15, 19), (20, 24), (25, 29), (30, None)]
    cnt = [int(((A.LOS_Days >= a) & ((A.LOS_Days <= b) if b else True)).sum()) for a, b in bins]
    th = m.table(pd.DataFrame({"Bin": [f"{a}–{b}" if b else f"{a}+" for a, b in bins], "From": [a for a, _ in bins],
                               "To": [b if b else 999 for _, b in bins]}), "tChLOS", "Length of stay bins, 2023 admissions (live COUNTIFS on tAdm23)",
                 fmts={"From": "gen", "To": "gen"},
                 calc={"Admissions": ('=COUNTIFS(tAdm23[LOS_Days],">="&[@From],tAdm23[LOS_Days],"<="&[@To])', "int", cnt)},
                 label="The chart data: 5-day bins (Excel 2019: Insert › Statistic › Histogram, or this column chart with gap 0)")
    m.chart("column", [{"name": "Admissions", "categories": th.ref("Bin"), "values": th.ref("Admissions"), "gap": 0}],
            "Most stays are short; a long right tail (2023)", legend=False)
    m.worked([("Stays of 0–4 days", "=" + th.cell(0, "Admissions"), cnt[0], "int", "tallest bar"),
              ("Check: bins add to all admissions", "=SUM(tChLOS[Admissions])", len(A), "int", "")], label="Worked example: read the bins")
    m.num("Same steps: stays of 5–9 days.", cnt[1], "Second bar.", formula=f'=COUNTIFS(tAdm23[LOS_Days],">=5",tAdm23[LOS_Days],"<=9")', data="tAdm23")
    m.num("Same steps: stays of 10 days or more.", sum(cnt[2:]), "Bars 3 to 7.", formula=f"=SUM({th.cell(2, 'Admissions')}:{th.cell(6, 'Admissions')})",
          data="tChLOS")
    m.num("Same steps: share of stays of 0–4 days (%, 1 decimal).", round(100 * cnt[0] / len(A), 1), "Bar ÷ total.", fmt="dec1",
          formula=f"=ROUND(100*{th.cell(0, 'Admissions')}/SUM(tChLOS[Admissions]),1)", data="tChLOS")
    m.mc("Why do histogram bars touch?", ["The axis is a continuous scale", "To save space", "A formatting error", "Excel 2019 cannot add gaps"],
         "A", "Continuous.")

    # 3.7.22
    slide(m, "3.7.22")
    qs = A.LOS_Days.quantile([0.25, 0.5, 0.75])
    m.worked([("Q1 of LOS (bottom of the box)", "=QUARTILE.INC(tAdm23[LOS_Days],1)", float(qs[0.25]), "dec1", ""),
              ("Median (line in the box)", "=QUARTILE.INC(tAdm23[LOS_Days],2)", float(qs[0.5]), "dec1", "= MEDIAN")],
             label="Worked example: the box of all 2023 stays")
    m.num("Same steps: Q3 (top of the box).", float(qs[0.75]), "QUARTILE.INC 3.", fmt="dec1", formula="=QUARTILE.INC(tAdm23[LOS_Days],3)", data="tAdm23")
    m.num("Same steps: interquartile range (Q3 − Q1).", float(qs[0.75] - qs[0.25]), "Box height.", fmt="dec1",
          formula="=QUARTILE.INC(tAdm23[LOS_Days],3)-QUARTILE.INC(tAdm23[LOS_Days],1)", data="tAdm23")
    m.num("Same steps: the longest 2023 stay (top whisker or outlier).", int(A.LOS_Days.max()), "MAX.", formula="=MAX(tAdm23[LOS_Days])",
          data="tAdm23")
    m.pick("Which department's stays are short and tightly grouped?", ["Obstetrics & Gynaecology", "Surgery", "Cardiology"],
           "Obstetrics & Gynaecology", "Small, low box.")

    # 3.7.23
    slide(m, "3.7.23")
    sm = DS.groupby(["Store_Name", DS.Order_Date.dt.month]).Sales.sum().unstack().fillna(0)
    ik = sm.loc["Lagos - Ikeja"]
    m.worked([("Lagos - Ikeja, January", f'=SUMIFS(tDash[Sales],tDash[Store_Name],"Lagos - Ikeja",{_mrange(1)})', float(ik[1]), N, "first point"),
              ("Lagos - Ikeja, December", f'=SUMIFS(tDash[Sales],tDash[Store_Name],"Lagos - Ikeja",{_mrange(12)})', float(ik[12]), N, "last point: Up")],
             label="Worked example: the ends of one sparkline")
    for s_, mo in [("Jos - Rayfield", 1), ("Jos - Rayfield", 12), ("Lagos - Lekki", 12)]:
        m.num(f"Same steps: {s_}, {MON[mo - 1]}.", float(sm.loc[s_, mo]), "SUMIFS on store and month.", fmt=N,
              formula=f'=SUMIFS(tDash[Sales],tDash[Store_Name],"{s_}",{_mrange(mo)})', data="tDash")
    m.pick("Jos - Rayfield: January ₦15.6m, December ₦7.7m. Shape?", ["Down", "Up", "Flat"], "Down", "Ends lower.")
    m.pick("To compare rows fairly, set the sparkline axis to…", ["Same for All Sparklines", "Automatic for Each Sparkline"],
           "Same for All Sparklines", "One scale.")
