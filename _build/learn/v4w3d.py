"""Edition 4 · Week 3 · Module 3.6B KPIs and Time Comparisons with PivotTables.

Year, year-to-date, growth and share figures are checked with SUMIFS / COUNTIFS on tLines (order_year and order_month are
columns of the view); the retail, hospital and university KPI sets are worked on tDash / tDashStores, tAdm23 / tCensus and tCV.
"""
from __future__ import annotations

import pandas as pd

from v4w3k import A, CEN, CV, DS, DSS, L, N, NETX, X, practical, q, slide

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
