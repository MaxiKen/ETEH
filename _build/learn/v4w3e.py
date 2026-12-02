"""Edition 4 · Week 3 · Modules 3.8 Dashboard Development, 3.9 Three Dashboard Blueprints and 3.10 File Extracts into Power
Query, PivotTables and Dashboards.

3.8 builds a live KPI-card table (tCards: All + 4 zones) and the store/quarter tables behind the dashboard visuals; 3.9 works the
three blueprints' KPI specifications on tDash / tDashStores, tCV and tAdm23 / tCensus; 3.10 profiles the dirty Mercyland
extract staged on Data_MsDirty (tMsDirty, every column text, exactly as received).
"""
from __future__ import annotations

import pandas as pd

from v4w3k import CEN, CV, DS, DSS, N, A, X, D as DATA, practical, q, slide

ZONES = ["South-West", "South-South", "North-Central", "South-East"]
M_FMT = '#,##0,,"m"'
T = pd.Timestamp
LD = DATA.LD


def _zone(df, z):
    return df if z == "All" else df[df.Zone == z]


def m38(m, k):
    cards = ["All"] + ZONES
    sales = [float(_zone(DS, z).Sales.sum()) for z in cards]
    prof = [float(_zone(DS, z).Profit.sum()) for z in cards]
    targ = [float(_zone(DSS, z).Target.sum()) for z in cards]

    # 3.8.1
    slide(m, "3.8.1")
    tc = m.table(pd.DataFrame({"Zone": cards}), "tCards", "KPI cards: All zones and each zone (live formulas on tDash / tDashStores)",
                 calc={"Net_sales": ('=IF([@Zone]="All",SUM(tDash[Sales]),SUMIFS(tDash[Sales],tDash[Zone],[@Zone]))', N, sales),
                       "Profit": ('=IF([@Zone]="All",SUM(tDash[Profit]),SUMIFS(tDash[Profit],tDash[Zone],[@Zone]))', N, prof),
                       "Margin": ("=[@Profit]/[@Net_sales]", "pct", [p / s for p, s in zip(prof, sales)]),
                       "Target": ('=IF([@Zone]="All",SUM(tDashStores[Target]),SUMIFS(tDashStores[Target],tDashStores[Zone],[@Zone]))', N, targ),
                       "Attainment": ("=[@Net_sales]/[@Target]", "pct", [s / t for s, t in zip(sales, targ)])},
                 label="The card engine: one row per slicer choice (a slicer on Zone shows one of these rows)")
    practical(m, "Four cards from the card engine", [
        "Insert › Shapes › Rounded Rectangle; type = in the formula bar and click tCards' Net_sales cell for All › Enter.",
        "Repeat for Profit, Margin and Attainment; set the card value large, the label medium (3.8.6).",
        "Check: the All row equals the POS total ₦733,215,255."])
    m.worked([("Net sales card (All)", "=INDEX(tCards[Net_sales],1)", sales[0], N, "a dashboard monitors"),
              ("Margin card (All, %, 1 decimal)", f"=ROUND(100*INDEX(tCards[Margin],1),1)", round(100 * prof[0] / sales[0], 1), "dec1", "12.7%")],
             label="Worked example: read the cards")
    m.num("Same steps: Profit card (All).", prof[0], "Read tCards.", fmt=N, formula="=INDEX(tCards[Profit],1)", data="tCards")
    m.num("Same steps: Target attainment card (All, %, 1 decimal).", round(100 * sales[0] / targ[0], 1), "Attainment × 100.", fmt="dec1",
          formula=f"=ROUND(100*INDEX(tCards[Attainment],1),1)", data="tCards")
    m.tf("A dashboard with twenty charts monitors better than one with four cards.", False, "That is a report squeezed onto one page.")
    m.pick("A dashboard…", ["monitors", "explains in paragraphs", "lists every row"], "monitors", "A report explains.")

    # 3.8.2
    slide(m, "3.8.2")
    m.worked([("Reconciles: card = POS total", f"=INDEX(tCards[Net_sales],1)=SUM(tDash[Sales])", "TRUE", "gen", "principle 5")],
             label="Worked example: check a principle on the sheet")
    m.short("Same steps: do the four zone cards add to the All card? Type TRUE or FALSE for "
            "=SUM of the four zone Net_sales cells = the All cell.", "TRUE", "They reconcile.", data="tCards")
    m.pick("Where does the most important KPI go?", ["Largest and top-left", "Bottom-right", "Anywhere"], "Largest and top-left", "Hierarchy.")
    m.pick("Red is used only for…", ["Stores below target", "Decoration", "Every second bar"], "Stores below target", "Colour for meaning.")
    m.mc("The dashboard total differs from the ledger by ₦1. Result?", ["It will not be trusted", "Nobody notices", "It is fine", "Excel fixes it"],
         "A", "Every number reconciles.")

    # 3.8.3
    slide(m, "3.8.3")
    m.worked([("Is my zone on target? (South-West)", f'=IF(INDEX(tCards[Attainment],2)>=1,"On target","Behind")',
               "On target" if sales[1] >= targ[1] else "Behind", "gen", "decision: act on stores behind")], label="Worked example: question → answer")
    for i, z in [(2, "South-South"), (4, "South-East")]:
        m.short(f"Same steps: is {z} on target? (On target / Behind)", "On target" if sales[i] >= targ[i] else "Behind", "Attainment ≥ 100%?",
                data="tCards")
    m.pick("Which visual answers 'Which stores lag?'", ["Store bar chart", "Monthly line", "Margin card"], "Store bar chart", "Ranking.")
    m.pick("Which visual answers 'When do sales peak?'", ["Monthly line", "Pie", "Attainment card"], "Monthly line", "Trend.")
    m.mc("A planning mistake?", ["Starting from 'what can we chart?'", "Listing decisions first", "Naming the audience", "Writing KPI definitions"],
         "A", "Start from decisions.")

    # 3.8.4
    slide(m, "3.8.4")
    m.worked([("Reading order", "(Z pattern)", "Top-left → across → down → across", "gen", "KPIs on top")], label="Worked example: the scan path")
    m.pick("What sits at the top?", ["Zone selector + 4 KPI cards", "QA checklist", "Source note"], "Zone selector + 4 KPI cards", "Read first.")
    m.pick("What sits at the bottom?", ["QA checklist and source note", "KPI cards", "Store bar"], "QA checklist and source note", "Read last.")
    m.pick("To line up charts exactly use…", ["Format › Align", "Dragging by eye", "Zoom"], "Format › Align", "Neat grid.")
    m.tf("Equal column widths make a grid easier to keep.", True, "Common edges.")

    # 3.8.5
    slide(m, "3.8.5")
    f, v = X("COUNTIFS", "tDashStores", [("Attainment", ">=", 1)])
    m.worked([("Stores at or above target (navy)", f, v, "int", "")], label="Worked example: count each colour")
    q(m, "Same steps: stores below target (red).", "COUNTIFS", "tDashStores", [("Attainment", "<", 1)], "COUNTIFS.")
    q(m, "Same steps: South-West stores below target.", "COUNTIFS", "tDashStores", [("Zone", "South-West"), ("Attainment", "<", 1)], "Two conditions.")
    m.short("Same steps: the store with the highest attainment.", DSS.loc[DSS.Attainment.idxmax(), "Store_Name"], "INDEX/MATCH on MAX.",
            data="tDashStores")
    m.num("Same steps: the lowest attainment (%, 1 decimal).", round(100 * DSS.Attainment.min(), 1), "MIN × 100.", fmt="dec1",
          formula="=ROUND(100*MIN(tDashStores[Attainment]),1)", data="tDashStores")
    m.mc("Why add a label as well as red/green?", ["About 1 man in 12 cannot tell red from green", "To fill space", "Excel needs it", "Fashion"],
         "A", "Accessibility.")

    # 3.8.6
    slide(m, "3.8.6")
    m.worked([("KPI value as ₦m", f'="₦"&TEXT(INDEX(tCards[Net_sales],1)/1000000,"0.0")&"m"', f"₦{sales[0] / 1e6:.1f}m", "gen", "large size")],
             label="Worked example: a short KPI value")
    m.short("Same steps: the South-South card value.", f"₦{sales[2] / 1e6:.1f}m", "₦ + millions.", alts=(f"{sales[2] / 1e6:.1f}m",), data="tCards")
    m.short("Same steps: the All profit card value.", f"₦{prof[0] / 1e6:.1f}m", "₦ + millions.", alts=(f"{prof[0] / 1e6:.1f}m",), data="tCards")
    m.num("How many font sizes are enough?", 3, "Large, medium, small.")
    m.pick("Which size for the source note?", ["Small", "Large", "Medium"], "Small", "Least important.")

    # 3.8.7
    slide(m, "3.8.7")
    m.worked([("South-East net sales card", "=INDEX(tCards[Net_sales],5)", sales[4], N, "slicer = South-East"),
              ("South-East attainment (%, 1 decimal)", f"=ROUND(100*INDEX(tCards[Attainment],5),1)", round(100 * sales[4] / targ[4], 1), "dec1",
               "the comparison")], label="Worked example: one zone's cards")
    m.num("Same steps: South-East profit card.", prof[4], "Read tCards.", fmt=N, formula="=INDEX(tCards[Profit],5)", data="tCards")
    m.num("Same steps: North-Central margin card (%, 1 decimal).", round(100 * prof[3] / sales[3], 1), "Margin × 100.", fmt="dec1",
          formula=f"=ROUND(100*INDEX(tCards[Margin],4),1)", data="tCards")
    m.num("Same steps: South-West attainment card (%, 1 decimal).", round(100 * sales[1] / targ[1], 1), "Attainment × 100.", fmt="dec1",
          formula=f"=ROUND(100*INDEX(tCards[Attainment],2),1)", data="tCards")
    m.mc("A card shows ₦122.9m with nothing else. Problem?", ["No comparison: is it good or bad?", "Too small", "Wrong font", "None"], "A",
         "Add target or last year.")

    # 3.8.8
    slide(m, "3.8.8")
    m.worked([("How much in total?", "(KPI)", "KPI card", "gen", "not a pie")], label="Worked example: question → visual")
    m.pick("Which store is behind?", ["Sorted bar of attainment", "Pie", "Line"], "Sorted bar of attainment", "Ranking.")
    m.pick("How did sales move?", ["Line by month", "Pie per month", "Card"], "Line by month", "Trend.")
    m.pick("Profit against sales by zone?", ["Combo chart", "Two pies", "Treemap"], "Combo chart", "Two scales.")
    m.pick("Actual against target?", ["Bar with a target marker", "Doughnut", "Scatter"], "Bar with a target marker", "Comparison to a goal.")
    m.tf("Show the same KPI in two chart types on one dashboard.", False, "Readers look for a difference.")

    # 3.8.9
    slide(m, "3.8.9")
    f, v = X("SUMIFS", "tDashStores", [("Zone", "South-West")], "Target")
    m.worked([("South-West button: target behind the attainment", f, v, N, "")], label="Worked example: what one slicer button shows")
    q(m, "Same steps: South-South target.", "SUMIFS", "tDashStores", [("Zone", "South-South")], "SUMIFS.", col="Target", fmt=N)
    q(m, "Same steps: North-Central stores (count).", "COUNTIFS", "tDashStores", [("Zone", "North-Central")], "COUNTIFS.")
    q(m, "Same steps: South-East lines on tDash.", "COUNTIFS", "tDash", [("Zone", "South-East")], "COUNTIFS.")
    m.pick("Where is Insert Slicer?", ["PivotTable Analyze tab", "Home tab", "File › Options"], "PivotTable Analyze tab", "Click in the PivotTable.")
    m.yn("Keep the Clear Filter button visible?", "Yes", "Shows the filtered state.")

    # 3.8.10
    slide(m, "3.8.10")
    se_st = DSS[DSS.Zone == "South-East"]
    m.worked([("Store bars after connecting (South-East)", '=COUNTIF(tDashStores[Zone],"South-East")', len(se_st), "int", "3 stores")],
             label="Worked example: what a connected slicer does")
    m.num("Same steps: bars shown for South-West.", int((DSS.Zone == "South-West").sum()), "COUNTIF.", formula='=COUNTIF(tDashStores[Zone],"South-West")',
          data="tDashStores")
    m.num("Same steps: bars shown for North-Central.", int((DSS.Zone == "North-Central").sum()), "COUNTIF.",
          formula='=COUNTIF(tDashStores[Zone],"North-Central")', data="tDashStores")
    m.pick("Right-click the slicer › …", ["Report Connections", "Format Slicer", "Size and Properties"], "Report Connections", "Tick every PivotTable.")
    m.mc("PivotTables from different caches. Can one slicer drive them?", ["No: build all from one table or the Data Model", "Yes, always",
                                                                          "Only on Mac", "Only with VBA"], "A", "Same cache.")

    # 3.8.11
    slide(m, "3.8.11")

    def qsum(qq):
        a, b = T(2025, 3 * qq - 2, 1), (T(2025, 3 * qq + 1, 1) if qq < 4 else T(2026, 1, 1))
        return float(DS[(DS.Order_Date >= a) & (DS.Order_Date < b)].Sales.sum())
    f, v = X("SUMIFS", "tDash", [("Order_Date", ">=", T(2025, 10, 1)), ("Order_Date", "<", T(2026, 1, 1))], "Sales")
    m.worked([("Q4 sales (timeline at QUARTERS)", f, v, N, "the biggest quarter")], label="Worked example: one quarter")
    q(m, "Same steps: Q1 sales.", "SUMIFS", "tDash", [("Order_Date", ">=", T(2025, 1, 1)), ("Order_Date", "<", T(2025, 4, 1))], "Jan–Mar.", col="Sales",
      fmt=N)
    q(m, "Same steps: Q3 sales.", "SUMIFS", "tDash", [("Order_Date", ">=", T(2025, 7, 1)), ("Order_Date", "<", T(2025, 10, 1))], "Jul–Sep.", col="Sales",
      fmt=N)
    m.num("Same steps: Q4 share of FY2025 (%, 1 decimal).", round(100 * qsum(4) / DS.Sales.sum(), 1), "Q4 ÷ year.", fmt="dec1",
          formula=f"=ROUND(100*{f[1:]}/SUM(tDash[Sales]),1)", data="tDash")
    m.mc("Order_Date does not appear in Insert Timeline. Why?", ["The dates are text", "Too many rows", "No slicer yet", "It is hidden"], "A",
         "Convert to real dates.")

    # 3.8.12
    slide(m, "3.8.12")
    m.worked([("Control on the dashboard", "(visible, many PivotTables)", "Slicer", "gen", "")], label="Worked example: which control")
    m.pick("Analysis sheet, one PivotTable?", ["Report filter", "Slicer"], "Report filter", "Fine there.")
    m.pick("Dashboard with 4 PivotTables?", ["Slicer", "Report filter"], "Slicer", "Visible, many.")
    m.mc("A forgotten report filter causes…", ["A pivot showing part of the data while everyone assumes all", "An error", "A crash", "Nothing"],
         "A", "Easy to miss.")
    m.tf("A report filter can control several PivotTables at once.", False, "One PivotTable.")

    # 3.8.13
    slide(m, "3.8.13")
    f, v = X("COUNTIFS", "tDash", [("Store_Name", "Owerri - New Owerri")])
    m.worked([("Rows behind Owerri's value (drill-through)", f, v, "int", "double-click shows them")], label="Worked example: drill-through checked")
    for cat in ["Office Supplies", "Technology", "Furniture"]:
        q(m, f"Same steps: Owerri - New Owerri, {cat} sales.", "SUMIFS", "tDash", [("Store_Name", "Owerri - New Owerri"), ("Category", cat)],
          "Two conditions.", col="Sales", fmt=N)
    q(m, "Same steps: rows behind Lagos - Lekki.", "COUNTIFS", "tDash", [("Store_Name", "Lagos - Lekki")], "COUNTIFS.")
    m.pick("Before sharing the file, delete…", ["The drill-through sheets", "The data sheets", "The slicers"], "The drill-through sheets",
           "A new sheet each time.")

    # 3.8.14
    slide(m, "3.8.14")
    m.worked([("Protect sheet: tick", "(Review › Protect Sheet)", "Use PivotTable & PivotChart", "gen", "slicers still work")],
             label="Worked example: protect without breaking")
    m.pick("Gridlines off is on which tab?", ["View", "Home", "Data"], "View", "View › Gridlines.")
    m.mc("Protected without allowing pivot use. Result?", ["The slicers stop working", "Nothing", "Charts vanish", "File will not save"], "A",
         "Allow it.")
    m.yn("Should the dashboard sit on its own sheet?", "Yes", "Separate from data.")
    m.pick("Align charts with…", ["Format › Align", "Arrow keys only", "Zoom"], "Format › Align", "Neat grid.")

    # 3.8.15
    slide(m, "3.8.15")
    m.worked([("Page setup", "(Page Layout)", "Landscape, Fit to 1 page", "gen", "matches the screen")], label="Worked example: one printed page")
    m.pick("Orientation?", ["Landscape", "Portrait"], "Landscape", "Wide screen.")
    m.pick("Print area?", ["Dashboard range only", "Whole workbook", "Data sheet"], "Dashboard range only", "No stray data.")
    m.mc("Fit to 1 page on a huge sheet gives…", ["Text too small to read", "Perfect print", "Two pages", "An error"], "A", "Design for the page.")
    m.tf("Check the exported PDF before sending it.", True, "Fonts, slicers, charts readable.")

    # 3.8.16
    slide(m, "3.8.16")
    m.worked([("Status text for ST02", '=IF(INDEX(tDashStores[Attainment],MATCH("ST02",tDashStores[Store_ID],0))>=1,"On target","Below")', "On target",
               "gen", "text, not only colour")], label="Worked example: status as text")
    for sid in ["ST07", "ST09", "ST12"]:
        a = float(DSS.loc[DSS.Store_ID == sid, "Attainment"].iloc[0])
        m.short(f"Same steps: status text for {sid}.", "On target" if a >= 1 else "Below", "IF on INDEX/MATCH.", data="tDashStores")
    m.num("Minimum contrast ratio for text (to 1).", 4.5, "4.5:1.", fmt="dec1")
    m.pick("Charts for screen-reader users need…", ["Alt text", "3D", "More colours"], "Alt text", "Right-click › Edit Alt Text.")

    # 3.8.17
    slide(m, "3.8.17")
    m.worked([("Zones add up to the total", "=INDEX(tCards[Net_sales],2)+INDEX(tCards[Net_sales],3)+INDEX(tCards[Net_sales],4)+INDEX(tCards[Net_sales],5)=SUM(tDash[Sales])", "TRUE", "gen",
               "a stated check with a result")], label="Worked example: one QA check")
    m.short("Same steps: =SUM of the four zone Profit cells = the All Profit cell. TRUE or FALSE?", "TRUE", "Reconciles.", data="tCards")
    m.num("Same steps: errors visible on tCards (count of error cells, expected 0).", 0, "None.")
    m.pick("Default view when the file opens?", ["Zone = All", "Zone = South-East", "Blank"], "Zone = All", "Useful default.")
    m.mc("'It looked fine' is…", ["Not QA", "Good QA", "Enough", "A pass"], "A", "Expected value + recorded result.")


def m39(m, k):
    s25 = float(DS.Sales.sum())
    # 3.9.1
    slide(m, "3.9.1")
    m.worked([("Growth against FY2024 (%, 1 decimal)", "=ROUND(100*(SUM(tDash[Sales])/609205599-1),1)", round(100 * (s25 / 609205599 - 1), 1), "dec1",
               "FY2024 = ₦609,205,599"),
              ("Loss-making lines", '=COUNTIFS(tDash[Profit],"<0")', int((DS.Profit < 0).sum()), "int", "drill-down table")],
             label="Worked example: the retail KPI specification")
    q(m, "Same steps: loss-making lines in South-West.", "COUNTIFS", "tDash", [("Profit", "<", 0), ("Zone", "South-West")], "Two conditions.")
    q(m, "Same steps: loss-making Furniture lines.", "COUNTIFS", "tDash", [("Profit", "<", 0), ("Category", "Furniture")], "Two conditions.")
    q(m, "Same steps: total loss on loss-making lines.", "SUMIFS", "tDash", [("Profit", "<", 0)], "SUMIFS on Profit < 0.", col="Profit", fmt=N)
    m.num("Same steps: stores on target (of 12).", int((DSS.Attainment >= 1).sum()), "Attainment ≥ 100%.")
    m.pick("Slicers in this blueprint?", ["Zone and Month", "Faculty and Level", "Department and HMO"], "Zone and Month", "Retail.")
    m.tf("Every KPI needs a written definition and source before building.", True, "Specification first.")

    # 3.9.2
    slide(m, "3.9.2")
    f, v = X("AVERAGEIFS", "tCV", [("Faculty", "Arts & Education")], "Final_Score")
    m.worked([("Arts & Education average score", f"=ROUND({f[1:]},1)", round(v, 1), "dec1", "highest bar")], label="Worked example: the faculty bar")
    for fac in ["Engineering", "Science", "Social Sciences"]:
        f, v = X("AVERAGEIFS", "tCV", [("Faculty", fac)], "Final_Score")
        m.num(f"Same steps: {fac} average score (1 decimal).", round(v, 1), "AVERAGEIFS.", fmt="dec1", formula=f"=ROUND({f[1:]},1)", data="tCV")
    sci = CV[CV.Faculty == "Science"]
    m.num("Same steps: Science Grade A share (%, 1 decimal).", round(100 * (sci.Grade == "A").mean(), 1), "A ÷ faculty students.", fmt="dec1",
          formula='=ROUND(100*COUNTIFS(tCV[Faculty],"Science",tCV[Grade],"A")/COUNTIF(tCV[Faculty],"Science"),1)', data="tCV")
    m.mc("Who may see the named at-risk list?", ["Advisers who need it", "Everyone", "The public", "Other students"], "A", "Personal data.")

    # 3.9.3
    slide(m, "3.9.3")
    c23 = CEN[(CEN.Census_Date >= T(2023, 1, 1)) & (CEN.Census_Date < T(2024, 1, 1))]
    f, v = X("AVERAGEIFS", "tCensus", [("Census_Date", ">=", T(2023, 1, 1)), ("Census_Date", "<", T(2024, 1, 1))], "Occupancy_Pct")
    m.worked([("2023 average occupancy (%, 1 decimal)", f"=ROUND(100*{f[1:]},1)", round(100 * c23.Occupancy_Pct.mean(), 1), "dec1",
               "from the daily census")], label="Worked example: occupancy for 2023")
    q(m, "Same steps: 2023 days above 95% occupancy.", "COUNTIFS", "tCensus",
      [("Census_Date", ">=", T(2023, 1, 1)), ("Census_Date", "<", T(2024, 1, 1)), ("Occupancy_Pct", ">", 0.95)], "Above the top band.")
    for hmo in ["Avon HMO", "Clearline HMO"]:
        f, v = X("AVERAGEIFS", "tAdm23", [("HMO", hmo)], "Bill_Amount_NGN")
        m.num(f"Same steps: average bill for {hmo}, to the whole naira.", round(v), "AVERAGEIFS.", fmt=N, formula=f"=ROUND({f[1:]},0)", data="tAdm23")
    f, v = X("AVERAGEIFS", "tAdm23", [("Department", "Cardiology")], "LOS_Days")
    m.num("Same steps: Cardiology average length of stay (1 decimal).", round(v, 1), "AVERAGEIFS.", fmt="dec1", formula=f"=ROUND({f[1:]},1)",
          data="tAdm23")
    m.pick("Occupancy needs which table?", ["The daily census", "Admissions", "Doctors"], "The daily census", "Different grain.")


def m310(m, k):
    gl = LD.Gender.str.lower()
    # 3.10.1
    slide(m, "3.10.1")
    practical(m, "Profile the extract before loading", [
        "Open Data_MsDirty (tMsDirty: the CSV exactly as received, every column text).",
        "Power Query: View › Column quality, Column distribution, Column profile (based on entire data set).",
        "Write down blanks and distinct values per column; decide an action for each."])
    m.worked([("Rows received", "=ROWS(tMsDirty)", len(LD), "int", "matches the file"),
              ("Blank Discharge_Date", '=COUNTIF(tMsDirty[Discharge_Date],"")', int((LD.Discharge_Date == "").sum()), "int", "flag; don't guess")],
             label="Worked example: two profile numbers")
    m.num("Same steps: blank HMO.", int((LD.HMO == "").sum()), "COUNTIF blank.", formula='=COUNTIF(tMsDirty[HMO],"")', data="tMsDirty")
    m.num("Same steps: Gender written female in any case (Female + female).", int((gl == "female").sum()), "COUNTIF ignores case.",
          formula='=COUNTIF(tMsDirty[Gender],"female")', data="tMsDirty")
    m.num("Same steps: Gender written F.", int((LD.Gender == "F").sum()), "COUNTIF.", formula='=COUNTIF(tMsDirty[Gender],"F")', data="tMsDirty")
    m.num("Same steps: Ward values containing iroko (any spelling or case).", int(LD.Ward.str.lower().str.contains("iroko").sum()), "Wildcards.",
          formula='=COUNTIF(tMsDirty[Ward],"*iroko*")', data="tMsDirty")
    m.pick("A blank Discharge_Date: action?", ["Flag it and ask the source system", "Guess the admit date + 5", "Delete the row"],
           "Flag it and ask the source system", "Never guess dates.")

    # 3.10.2
    slide(m, "3.10.2")
    m.worked([("Bills written with commas", '=COUNTIF(tMsDirty[Bill_Amount_NGN],"*,*")', int(LD.Bill_Amount_NGN.str.contains(",").sum()), "int",
               "e.g. 754,146.44")], label="Worked example: a staging check")
    m.num("Same steps: Admission_Route written EMERG.", int((LD.Admission_Route == "EMERG").sum()), "COUNTIF.",
          formula='=COUNTIF(tMsDirty[Admission_Route],"EMERG")', data="tMsDirty")
    m.num("Same steps: Admission_Route values with a trailing space ('Elective ').", int((LD.Admission_Route == "Elective ").sum()),
          "Wildcard: Elective then any one character.", formula='=COUNTIF(tMsDirty[Admission_Route],"Elective?")', data="tMsDirty")
    m.num("Staging rows expected after the import (SELECT COUNT(*)).", len(LD), "Same as the CSV.", data="f310_mercy")
    m.pick("Staging columns are typed as…", ["Text: exactly as received", "Numbers", "Dates"], "Text: exactly as received", "Clean later.")
    m.tf("Fix the data while importing to save time.", False, "Stage as received, then clean with checks.")

    # 3.10.3
    slide(m, "3.10.3")
    wd = LD.Ward.str.strip().str.lower().str.replace(r"\s+", " ", regex=True)
    m.worked([("Distinct Ward spellings", "(SELECT Ward, COUNT(*) … GROUP BY Ward)", int(LD.Ward.nunique()), "int", "clean to 4"),
              ("Exactly 'Iroko Ward'", '=COUNTIF(tMsDirty[Ward],"Iroko Ward")', int((LD.Ward.str.lower() == "iroko ward").sum()), "int",
               "COUNTIF ignores case, not spaces")], label="Worked example: what the checks find")
    m.num("Same steps: exactly 'Obeche Ward' (any case).", int((LD.Ward.str.lower() == "obeche ward").sum()), "COUNTIF.",
          formula='=COUNTIF(tMsDirty[Ward],"Obeche Ward")', data="tMsDirty")
    m.num("Same steps: rows that will be Mahogany Ward after cleaning (includes Mahogony).", int(wd.str.startswith("mahog").sum()), "Wildcard mahog*.",
          formula='=COUNTIF(tMsDirty[Ward],"mahog*")', data="tMsDirty")
    m.num("Exact duplicate rows (Power Query › Remove Duplicates removes them).", int(LD.duplicated().sum()), "From the check query.")
    m.num("Ward values expected after cleaning.", 4, "Iroko, Obeche, Baobab, Mahogany.")
    m.pick("Fix 'BAOBAB WARD ' with…", ["Trim and then Capitalize Each Word", "Delete the rows", "Replace with blank"], "Trim and then Capitalize Each Word",
           "Power Query Format.")

    # 3.10.4
    slide(m, "3.10.4")
    f, v = X("COUNTIFS", "tAdm23", [("Readmitted_30d", "Yes"), ("Admission_Route", "Emergency")])
    em = int((A.Admission_Route == "Emergency").sum())
    m.worked([("2023 Emergency readmissions", f, v, "int", ""),
              ("Emergency readmission rate (%, 1 decimal)", f'=ROUND(100*{f[1:]}/COUNTIF(tAdm23[Admission_Route],"Emergency"),1)', round(100 * v / em, 1),
               "dec1", "% of Row Total")], label="Worked example: one PivotTable cell, on the cleaned 2023 table")
    for route in ["Urgent", "Elective"]:
        n = int((A.Admission_Route == route).sum())
        y = int(((A.Admission_Route == route) & (A.Readmitted_30d == "Yes")).sum())
        m.num(f"Same steps: {route} readmission rate (%, 1 decimal).", round(100 * y / n, 1), "Yes ÷ route admissions.", fmt="dec1",
              formula=f'=ROUND(100*COUNTIFS(tAdm23[Readmitted_30d],"Yes",tAdm23[Admission_Route],"{route}")/COUNTIF(tAdm23[Admission_Route],"{route}"),1)',
              data="tAdm23")
    q(m, "Same steps: 2023 Surgery admissions.", "COUNTIFS", "tAdm23", [("Department", "Surgery")], "Count of Episode_ID.")
    m.mc("Why must route and department be cleaned first?", ["EMERG and Emergency would be separate rows", "Speed", "Colours", "Fonts"], "A",
         "One value per meaning.")

    # 3.10.5
    slide(m, "3.10.5")
    m.worked([("Admissions: source vs dashboard", "=ROWS(tAdm23)=12626", "TRUE", "gen", "PASS"),
              ("Billing control (2023)", "=ROUND(SUM(tAdm23[Bill_Amount_NGN]),2)", round(float(A.Bill_Amount_NGN.sum()), 2), "dec2", "compare with SQL")],
             label="Worked example: reconcile the 2023 dashboard")
    q(m, "Same steps: billing for Emergency admissions (2 decimals).", "SUMIFS", "tAdm23", [("Admission_Route", "Emergency")], "SUMIFS.",
      col="Bill_Amount_NGN", fmt="dec2")
    m.num("Same steps: average bill control (2 decimals).", round(float(A.Bill_Amount_NGN.mean()), 2), "AVERAGE.", fmt="dec2",
          formula="=ROUND(AVERAGE(tAdm23[Bill_Amount_NGN]),2)", data="tAdm23")
    m.mc("Source 58,856, dashboard 58,855. Verdict?", ["FAIL: find the row", "PASS: close enough", "Round it", "Ignore"], "A", "One row is a FAIL.")
    m.pick("Publish when…", ["The dashboard agrees with the SQL and the source", "The dashboard looks good", "The boss asks"], "The dashboard agrees with the SQL and the source",
           "Record the check.")
