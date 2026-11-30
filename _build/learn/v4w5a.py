"""Edition 4 · Week 5 · P.1 Project Lifecycle and P.2 Source Register (tutor practical + YOUR TURN per slide)."""
from __future__ import annotations

import pandas as pd

from v4w5k import (A24, B25, BASK, CATS, CV, E, F, N, QS, RET, SEGS, SKU, SM, STO, ZONES, I, cnt, cnts, depth, fn, marg,
                   mask, p_, rows, run, s_, slide, sm, av)

NRET = len(RET)
NBLANK = int(RET.Row_ID.isna().sum())
NDUP = NRET - NBLANK - len(B25)


def rcnt(col, pat):
    return cnt("tReturns", (col, pat))


def m51(m, k):
    # ------------------------------------------------------------ P.1.1
    slide(m, "P.1.1")
    it = [I("lines in the whole POS ledger, all four years", rows("tSM")),
          I("FY2025 sales lines", cnt("tSM", ("Year", 2025))),
          I("FY2024 sales lines", cnt("tSM", ("Year", 2024))),
          I("FY2023 sales lines", cnt("tSM", ("Year", 2023))),
          I("FY2022 sales lines", cnt("tSM", ("Year", 2022))),
          I("stores in the store directory", rows("tStores")),
          I("rows in the dirty 2025 returns file", rows("tReturns")),
          I("products in the product list", rows("tSKU")),
          I("FY2025 orders, one row per basket", rows("tBasket")),
          I("columns in the POS ledger", E("COLUMNS(tSM)", SM.shape[1]))]
    run(m, "Size the project before you plan it", [
        "Open Data_SM, Data_Stores, Data_Basket, Data_SKU and Data_Returns: these are the Capstone 1 inputs.",
        "Count what you have: =ROWS(tSM) gives every line of the ledger; =COUNTIF(tSM[Year],2025) gives one year.",
        "Write each count next to the stage that will use it: acquisition (rows), cleaning (returns), modelling (lines, orders).",
        "These counts become control totals for the later stages, so record them before you change anything."], it)
    m.mc("Skipping the verification stage to save a day usually ...",
         ["moves the cost to the end, where fixing errors is most expensive", "saves the day for good",
          "makes the dashboard faster", "has no effect if the formulas look right"], "A",
         "Every stage ends in a checked output; skipped checks come back as late, expensive surprises.")

    # ------------------------------------------------------------ P.1.2
    slide(m, "P.1.2")
    s25, s24, p25, p24 = s_(2025), s_(2024), p_(2025), p_(2024)
    it = [I("FY2025 sales, the first measure in the brief", s25, N),
          I("FY2025 gross margin, total profit divided by total sales", marg(2025), "pct"),
          I("FY2024 sales", s24, N),
          I("FY2025 profit", p25, N),
          I("FY2024 profit", p24, N),
          I("FY2024 gross margin", marg(2024), "pct"),
          I("sales growth FY2025 vs FY2024", s25 / s24 - 1, "pct"),
          I("the change in margin in percentage points, to 2 decimals", ((marg(2025) - marg(2024)) * 100).rnd(2), "dec2"),
          I("FY2025 quantity sold", s_(2025, col="Quantity")),
          I("profit growth FY2025 vs FY2024", p25 / p24 - 1, "pct")]
    run(m, "Turn the vague request into the brief's numbers", [
        "Vague request: 'Sales are up but profit feels low. Look into it.' Write the decision first: pricing before Q1 2026.",
        "Measures: =SUMIFS(tSM[Sales],tSM[Year],2025) gives FY2025 sales; do the same with tSM[Profit].",
        "Margin = total profit ÷ total sales for the same year (never an average of line margins).",
        "Period: compare FY2025 with FY2024 (calendar years). Put these numbers in the question you send for sign-off."], it)
    m.pick("In the brief, 'Zone' and 'Category' are ...", ["Measures", "Dimensions", "Owners"], "Dimensions",
           "Dimensions slice the measures (sales, profit, margin) into groups.")

    # ------------------------------------------------------------ P.1.3
    slide(m, "P.1.3")
    it = [I("non-blank Order_ID values in the returns file", E("COUNTA(tReturns[Order_ID])", int(RET.Order_ID.notna().sum()))),
          I("the first year in the POS ledger", E("YEAR(MIN(tSM[Order_Date]))", int(SM.Order_Date.min().year))),
          I("the last year in the POS ledger", E("YEAR(MAX(tSM[Order_Date]))", int(SM.Order_Date.max().year))),
          I("the month number of the last order in the ledger", E("MONTH(MAX(tSM[Order_Date]))", int(SM.Order_Date.max().month))),
          I("numeric Row_ID values in the returns file", E("COUNT(tReturns[Row_ID])", int(RET.Row_ID.notna().sum()))),
          I("store IDs listed in the store directory", E("COUNTA(tStores[Store_ID])", len(STO))),
          I("product IDs in the product list", E("COUNTA(tSKU[Product_ID])", len(SKU))),
          I("order IDs in the basket table", E("COUNTA(tBasket[Order_ID])", len(BASK))),
          I("the first month number in the ledger", E("MONTH(MIN(tSM[Order_Date]))", int(SM.Order_Date.min().month))),
          I("sales lines with a Row_ID in the ledger", E("COUNT(tSM[Row_ID])", len(SM)))]
    run(m, "Fill the provenance table before touching the data", [
        "For each file write: source system, extraction date, row count, owner and where the raw copy is kept.",
        "Row count: =COUNTA(tReturns[Order_ID]) counts filled cells; compare it with =ROWS(tReturns) to spot blank rows.",
        "Period covered: =YEAR(MIN(tSM[Order_Date])) and =YEAR(MAX(tSM[Order_Date])) give the first and last year.",
        "Save the provenance table in the workbook: it is the evidence for gate 2."], it)
    m.yn("A colleague emails you a CSV with no owner or date. Should you record it in the provenance table before using it?",
         "Yes", "If you cannot say where a file came from, you cannot defend any number built on it.")

    # ------------------------------------------------------------ P.1.4
    slide(m, "P.1.4")
    blank = E("COUNTBLANK(tReturns[Row_ID])", NBLANK)
    left = E("ROWS(tReturns)-COUNTBLANK(tReturns[Row_ID])", NRET - NBLANK, False)
    ctl = cnt("tSM", ("Order_Date", ">=", pd.Timestamp("2025-01-01")))
    it = [I("spacer rows in the returns, blank Row_ID", blank),
          I("rows left after removing the spacer rows", left),
          I("rows left after also removing the 60 exact duplicates", left - NDUP),
          I("the difference between cleaned rows and the ledger control total", (left - NDUP) - ctl),
          I("the FY2025 control total from the POS ledger", ctl),
          I("blank cells in the empty Column1", E("COUNTBLANK(tReturns[Column1])", NRET)),
          I("rows removed in total, spacer rows plus duplicates", E("ROWS(tReturns)", NRET) - ctl),
          I("blank Quantity cells that are not spacer rows",
            E("COUNTBLANK(tReturns[Quantity])", int(RET.Quantity.isna().sum())) - blank),
          I("the share of received rows that are removed", (E("ROWS(tReturns)", NRET) - ctl) / E("ROWS(tReturns)", NRET), "pct"),
          I("filled Customer_ID cells in the returns", E("COUNTA(tReturns[Customer_ID])", int(RET.Customer_ID.notna().sum())))]
    run(m, "Reconcile the dirty returns row by row", [
        "Start with rows received: =ROWS(tReturns) (3,387).",
        "Spacer rows have no Row_ID: =COUNTBLANK(tReturns[Row_ID]). Subtract them.",
        "Exact duplicates (all columns the same) were counted in Power Query: 60. Subtract them too.",
        "Compare with the control total from the POS ledger, lines dated in 2025: =COUNTIF(tSM[Order_Date],\">=\"&DATE(2025,1,1)). The difference must be 0."],
        it)
    m.tf("Removing duplicates on Order_ID alone is safe because each order has one line.", False,
         "One order can have several lines; de-duplicate on all columns.")

    # ------------------------------------------------------------ P.1.5
    slide(m, "P.1.5")
    it = [I(f"the {q} 2025 gross margin", marg(2025, ("Quarter", q)), "pct") for q in ("Q1", "Q4")]
    lm = B25.Profit / B25.Sales
    it.append(I("the wrong answer: the plain average of FY2025 line margins",
                E("SUMPRODUCT((tSM[Year]=2025)*tSM[Profit]/tSM[Sales])", float(lm.sum())) / cnt("tSM", ("Year", 2025)),
                "pct"))
    it += [I(f"the {q} 2025 gross margin", marg(2025, ("Quarter", q)), "pct") for q in ("Q2", "Q3")]
    it += [I(f"the {q} 2024 gross margin", marg(2024, ("Quarter", q)), "pct") for q in QS]
    it.append(I("the change in Q4 margin, 2025 minus 2024, in points to 2 decimals",
                ((marg(2025, ("Quarter", "Q4")) - marg(2024, ("Quarter", "Q4"))) * 100).rnd(2), "dec2"))
    run(m, "Build the margin measure by quarter, total ÷ total", [
        "In the model the measure is Sum of Profit ÷ Sum of Sales. In cells: =SUMIFS(profit for Q1 2025)/SUMIFS(sales for Q1 2025).",
        "Add one more condition, tSM[Quarter],\"Q1\", to both SUMIFS so the numerator and denominator cover the same lines.",
        "Repeat for Q2 to Q4 and for 2024: this is what the PivotTable's quarter rows show.",
        "Compare with the average of line margins (SUMPRODUCT of Profit/Sales ÷ the line count): it is far off."], it, n=9)
    m.mc("Why is the average of line margins wrong for the company margin?",
         ["A ₦500 line counts as much as a ₦5m line", "AVERAGE cannot handle negatives", "It double counts orders",
          "It ignores 2024"], "A", "Margin must weight each line by its sales: total profit ÷ total sales.")
    MF = "=SUMIFS(tSM[Profit],tSM[Year],{y},tSM[Quarter],[@Quarter])/SUMIFS(tSM[Sales],tSM[Year],{y},tSM[Quarter],[@Quarter])"
    tq = m.table(pd.DataFrame({"Quarter": QS}), "tQM", "SuperMart gross margin by quarter, FY2024 and FY2025",
                 calc={f"Margin_{y}": (MF.format(y=y), "pct", [float(marg(y, ("Quarter", q)).v) for q in QS]) for y in (2024, 2025)},
                 label="tQM: the measure as a live table (one SUMIFS ÷ SUMIFS per quarter), the source of the chart below")
    m.chart("column", [{"name": "FY2024", "categories": tq.ref("Quarter"), "values": tq.ref("Margin_2024"), "gap": 60},
                       {"name": "FY2025", "categories": tq.ref("Quarter"), "values": tq.ref("Margin_2025")}],
            "Margin fell in every quarter of FY2025, most in Q4", "", "Gross margin", rows=15, size=(620, 260), y_fmt="0%")

    # ------------------------------------------------------------ P.1.6
    slide(m, "P.1.6")
    it = [I(f"FY2025 sales in {c}", s_(2025, ("Category", c)), N) for c in CATS]
    it += [I(f"FY2025 sales in the {g} segment", s_(2025, ("Segment", g)), N) for g in SEGS]
    it += [I(f"FY2025 profit in {c}", p_(2025, ("Category", c)), N) for c in CATS]
    it.append(I("FY2025 sales shipped Same Day", s_(2025, ("Ship_Mode", "Same Day")), N))
    run(m, "Compute the number behind each visual", [
        "Each visual answers one question in the brief. Write the question, then the number it shows.",
        "Category column chart: =SUMIFS(tSM[Sales],tSM[Year],2025,tSM[Category],\"Furniture\") is one bar.",
        "Segment cards: the same SUMIFS with tSM[Segment] instead of tSM[Category].",
        "If a visual has no question from the brief, leave it out."], it)
    m.pick("Which chart answers 'Which stores missed target?' best?", ["Pie chart", "Sorted bar chart", "Line chart"],
           "Sorted bar chart", "Ranking questions need sorted bars.")

    # ------------------------------------------------------------ P.1.7
    slide(m, "P.1.7")
    it = [I("basket-table sales minus the Finance control total ₦733,215,255",
            fn("SUM", "tBasket", "Basket_Value", int(BASK.Basket_Value.sum())) - 733215255),
          I("the verdict for product-list FY2025 profit against ₦93,439,242, PASS or FAIL",
            E('IF(SUM(tSKU[Profit_2025])=93439242,"PASS","FAIL")', "PASS"), "text"),
          I("FY2025 quantity minus the control total 12,476", s_(2025, col="Quantity") - 12476),
          I("FY2025 orders minus the control total 1,687", rows("tBasket") - 1687),
          I("total basket value minus FY2025 ledger sales", fn("SUM", "tBasket", "Basket_Value", int(BASK.Basket_Value.sum())) - s_(2025)),
          I("product-list FY2025 sales minus ledger FY2025 sales", fn("SUM", "tSKU", "Sales_2025", int(SKU.Sales_2025.sum())) - s_(2025)),
          I("product-list FY2025 profit minus ledger FY2025 profit", fn("SUM", "tSKU", "Profit_2025", int(SKU.Profit_2025.sum())) - p_(2025)),
          I("ledger lines minus the control total 9,994", E("COUNTA(tSM[Order_ID])", len(SM)) - 9994),
          I("the verdict for ledger lines against 9,994", E('IF(COUNT(tSM[Sales])=9994,"PASS","FAIL")', "PASS"), "text"),
          I("product-list FY2024 sales minus ledger FY2024 sales", fn("SUM", "tSKU", "Sales_2024", int(SKU.Sales_2024.sum())) - s_(2024))]
    run(m, "Prove the headline numbers against control totals", [
        "Get each control total from the source owner (Finance): sales, profit, quantity, orders, lines.",
        "Workbook value minus control total: =SUMIFS(tSM[Sales],tSM[Year],2025,...)-733215255 must give 0.",
        "Turn it into a verdict: =IF(value=control,\"PASS\",\"FAIL\").",
        "Also check one table against another (baskets, product list): different routes, same total."], it)
    m.tf("Checking the dashboard total against another number you calculated yourself is enough verification.", False,
         "Check against a figure from the source owner, never against your own calculation.")

    # ------------------------------------------------------------ P.1.8
    slide(m, "P.1.8")
    it = [I("the mean FY2025 basket value", fn("AVERAGE", "tBasket", "Basket_Value", float(BASK.Basket_Value.mean())), N),
          I("FY2025 sales-weighted discount depth", depth(2025), "pct"),
          I("the median FY2025 basket value", fn("MEDIAN", "tBasket", "Basket_Value", float(BASK.Basket_Value.median())), N),
          I("the plain average FY2025 discount, which the README must warn against", av("tSM", "Discount", ("Year", 2025)), "pct"),
          I("the largest FY2025 basket", fn("MAX", "tBasket", "Basket_Value", int(BASK.Basket_Value.max())), N),
          I("FY2025 target attainment, sales ÷ total target", s_(2025) / fn("SUM", "tStores", "Annual_Target_2025", int(STO.Annual_Target_2025.sum())), "pct"),
          I("the total FY2025 target", fn("SUM", "tStores", "Annual_Target_2025", int(STO.Annual_Target_2025.sum())), N),
          I("the most lines in one basket", fn("MAX", "tBasket", "Lines", int(BASK.Lines.max()))),
          I("the smallest FY2025 basket", fn("MIN", "tBasket", "Basket_Value", int(BASK.Basket_Value.min())), N),
          I("FY2024 sales-weighted discount depth", depth(2024), "pct")]
    run(m, "Write the KPI section of 00_README with live values", [
        "List each KPI with its definition, where it comes from and a plain-English meaning.",
        "Mean basket: =AVERAGE(tBasket[Basket_Value]). Discount depth: SUMPRODUCT of discount × sales ÷ total sales.",
        "Put the live value next to each definition so the README never goes stale.",
        "Add the limitations (calendar years; targets not adjusted for store size)."], it)
    m.mc("Who is the 00_README written for?", ["Someone who must run the work without you", "The builder only",
                                               "The board only", "The AI tool"], "A",
         "Handover means someone else can run and maintain it.")

    # ------------------------------------------------------------ P.1.9
    slide(m, "P.1.9")
    it = [I("gate 3: PASS if cleaned returns rows equal the ledger's FY2025 lines",
            E('IF(ROWS(tReturns)-COUNTBLANK(tReturns[Row_ID])-60=COUNTIF(tSM[Year],2025),"PASS","FAIL")', "PASS"), "text"),
          I("gate 6: PASS if the basket total equals ₦733,215,255",
            E('IF(SUM(tBasket[Basket_Value])=733215255,"PASS","FAIL")', "PASS"), "text"),
          I("blank Profit cells in the ledger", E("COUNTBLANK(tSM[Profit])", 0)),
          I("gate 4: PASS if store key ST07 appears exactly once in the directory",
            E('IF(COUNTIF(tStores[Store_ID],"ST07")=1,"PASS","FAIL")', "PASS"), "text"),
          I("gate 3: PASS if no ledger Sales value is zero or negative", E('IF(MIN(tSM[Sales])>0,"PASS","FAIL")', "PASS"), "text"),
          I("gate 3: PASS if every discount is between 0 and 80%",
            E('IF(AND(MIN(tSM[Discount])>=0,MAX(tSM[Discount])<=0.8),"PASS","FAIL")', "PASS"), "text"),
          I("gate 5: PASS if the ledger has no blank Zone", E('IF(COUNTBLANK(tSM[Zone])=0,"PASS","FAIL")', "PASS"), "text"),
          I("gate 5: loss-making FY2025 lines that the visuals must be able to show", cnts("tSM", ("Profit", "<", 0), ("Year", 2025))),
          I("gate 4: PASS if every store in the directory has a name",
            E('IF(ROWS(tStores)=COUNTA(tStores[Store_Name]),"PASS","FAIL")', "PASS"), "text"),
          I("blank Order_Date cells in the ledger", E("COUNTBLANK(tSM[Order_Date])", 0))]
    run(m, "Write each gate's pass rule as a live check", [
        "Each stage ends with a pass rule. Write it as a formula that says PASS or FAIL by itself.",
        "Gate 3 (cleaning): rows after cleaning = control total, as one IF.",
        "Gate 4 (model): every key in the dimension table is unique; COUNTIF of each key against its own column must be 1.",
        "Work only moves on when the gate cell says PASS."], it)
    m.yn("Gate 3 says FAIL because cleaned rows are 3,311, not 3,312. Should you build the model anyway and fix it later?", "No",
         "Work does not move on until the gate passes.")

    # ------------------------------------------------------------ P.1.10
    slide(m, "P.1.10")
    tb = pd.DataFrame({"Stage": ["Scope", "Acquire", "Clean", "Model", "Visualise", "Verify", "Hand over"],
                       "Share": [0.10, 0.10, 0.25, 0.20, 0.15, 0.10, 0.10]})
    tbox = m.table(tb, "tTimeBox", "Capstone time box: share of the hours for each stage", fmts={"Share": "pct"},
                   calc={"Hours": ("=[@Share]*60", "dec1", list(tb.Share * 60))},
                   label="tTimeBox: the share of a 60-hour capstone for each of the seven stages")
    h = dict(zip(tb.Stage, tb.Share * 60))
    sh = dict(zip(tb.Stage, tb.Share))

    def hrs(st):
        return E(f'INDEX(tTimeBox[Hours],MATCH("{st}",tTimeBox[Stage],0))', h[st])

    it = [I("hours for cleaning", hrs("Clean"), "dec1"),
          I("cleaning hours if the project gets 80 hours", E(f'INDEX(tTimeBox[Share],MATCH("Clean",tTimeBox[Stage],0))*80', sh["Clean"] * 80), "dec1")]
    it += [I(f"hours for the {s} stage", hrs(s), "dec1") for s in ("Model", "Visualise", "Verify")]
    it += [I("total hours in the time box", E("SUM(tTimeBox[Hours])", 60.0), "dec1"),
           I("hours for cleaning plus modelling", E('SUMIF(tTimeBox[Stage],"Clean",tTimeBox[Hours])+SUMIF(tTimeBox[Stage],"Model",tTimeBox[Hours])', h["Clean"] + h["Model"]), "dec1"),
           I("verify hours if the project gets 40 hours", E(f'INDEX(tTimeBox[Share],MATCH("Verify",tTimeBox[Stage],0))*40', sh["Verify"] * 40), "dec1"),
           I("the largest stage share", E("MAX(tTimeBox[Share])", 0.25), "pct"),
           I("stages that get 10% of the time", E('COUNTIF(tTimeBox[Share],0.1)', 4))]
    run(m, "Split 60 hours across the seven stages", [
        "Give every stage a share of the hours before you start (tTimeBox above).",
        "Hours = share × total: the Hours column is =[@Share]*60.",
        "Look up one stage: =INDEX(tTimeBox[Hours],MATCH(\"Clean\",tTimeBox[Stage],0)).",
        "If a stage runs over, take the time from your own buffer, never silently from verification."], it)
    m.tf("Cleaning gets the largest share in this time box.", True, "25% of the hours: cleaning is usually the longest stage.")

    # ------------------------------------------------------------ P.1.11
    slide(m, "P.1.11")
    it = [I(f"{q} 2025 sales", s_(2025, ("Quarter", q)), N) for q in ("Q1", "Q2")]
    it += [I(f"{q} 2025 sales", s_(2025, ("Quarter", q)), N) for q in ("Q3", "Q4")]
    it += [I(f"{q} 2024 sales", s_(2024, ("Quarter", q)), N) for q in QS]
    it += [I("Q4 2025 profit", p_(2025, ("Quarter", "Q4")), N), I("Q4 2024 profit", p_(2024, ("Quarter", "Q4")), N)]
    run(m, "Agree the quarterly control totals with Finance in week 2", [
        "Before you polish the dashboard, send Finance the totals they can check against the general ledger.",
        "Quarterly sales: =SUMIFS(tSM[Sales],tSM[Year],2025,tSM[Quarter],\"Q1\").",
        "Do every quarter of both years; Finance replies 'agreed' or names the difference.",
        "Agreed totals become the control totals for verification."], it)
    m.mc("A surprise in the final meeting, even with correct analysis, is ...",
         ["a stakeholder failure", "a modelling failure", "fine if the numbers are right", "the board's problem"], "A",
         "Fixed touchpoints prevent surprises.")

    # ------------------------------------------------------------ P.1.12
    slide(m, "P.1.12")
    fd = B25[(B25.Category == "Furniture") & (B25.Discount > 0.2)]
    it = [I("FY2025 Furniture lines discounted above 20%", cnt("tSM", ("Year", 2025), ("Category", "Furniture"), ("Discount", ">", 0.2))),
          I("the FY2025 profit on those Furniture lines", p_(2025, ("Category", "Furniture"), ("Discount", ">", 0.2)), N),
          I("FY2025 sales on those Furniture lines", s_(2025, ("Category", "Furniture"), ("Discount", ">", 0.2)), N),
          I("FY2024 Furniture lines discounted above 20%", cnt("tSM", ("Year", 2024), ("Category", "Furniture"), ("Discount", ">", 0.2))),
          I("FY2024 profit on Furniture lines above 20% discount", p_(2024, ("Category", "Furniture"), ("Discount", ">", 0.2)), N),
          I("the FY2025 Furniture margin", marg(2025, ("Category", "Furniture")), "pct"),
          I("the FY2024 Furniture margin", marg(2024, ("Category", "Furniture")), "pct"),
          I("FY2025 Furniture lines at exactly 20% discount, the new cap", cnt("tSM", ("Year", 2025), ("Category", "Furniture"), ("Discount", 0.2))),
          I("the average discount on the FY2025 Furniture lines above 20%",
            av("tSM", "Discount", ("Year", 2025), ("Category", "Furniture"), ("Discount", ">", 0.2)), "pct"),
          I("FY2025 Technology lines discounted above 20%", cnt("tSM", ("Year", 2025), ("Category", "Technology"), ("Discount", ">", 0.2)))]
    assert len(fd) == F.N_CAP
    run(m, "Measure what the decision changed", [
        "The board capped Furniture discounts at 20% from Q1 2026. The review needs the before-figures to compare against.",
        "Lines affected: =COUNTIFS(tSM[Year],2025,tSM[Category],\"Furniture\",tSM[Discount],\">0.2\").",
        "Their profit: the same conditions in SUMIFS on tSM[Profit].",
        "Record these now; next year's review compares the same numbers for 2026."], it)
    m.open("Name one data problem you would raise with the owner of the store returns template, and why.",
           "Stores type '₦' and commas into the Sales column, which turns numbers into text; the template should force numbers.")


def m52(m, k):
    # ------------------------------------------------------------ P.2.1
    slide(m, "P.2.1")
    it = [I("rows in the clean Kingsway cohort", rows("tStudents")),
          I("columns in the Mercyland admissions extract", E("COLUMNS(tAdmissions)", F.ADM.shape[1])),
          I("rows in the Mercyland admissions extract", rows("tAdmissions")),
          I("days in the bed census", rows("tCensus")),
          I("rows in the raw Kingsway registry export", rows("tRegistry")),
          I("SuperMart Online transactions", rows("tOnline")),
          I("rows in the restricted at-risk list", rows("tAtRiskTop20")),
          I("columns in the clean Kingsway cohort", E("COLUMNS(tStudents)", CV.shape[1])),
          I("columns in the dirty returns", E("COLUMNS(tReturns)", RET.shape[1])),
          I("columns in the SuperMart Online table", E("COLUMNS(tOnline)", 9))]
    run(m, "Fill the source register's row counts", [
        "One register row per dataset: file, owner, rows, date registered, permitted use, fingerprint.",
        "Rows: =ROWS(tStudents) for each table on a Data_ sheet; columns: =COLUMNS(tAdmissions).",
        "The SHA-256 fingerprint comes from PowerShell: Get-FileHash file.csv (copy the first 12 characters).",
        "If a later file has a different row count or fingerprint, it is a different file: register it again."], it)
    m.mc("Why record a SHA-256 fingerprint for each file?", ["To prove later that the file is the same one you analysed",
                                                            "To compress the file", "To encrypt it", "To count its rows"], "A",
         "Any change to the file changes the fingerprint.")

    # ------------------------------------------------------------ P.2.2
    slide(m, "P.2.2")
    RR = RET.reset_index(drop=True)

    def first(col, test, k_=0):
        hits = [i for i, v in enumerate(RR[col]) if test(v)]
        return hits[k_]

    tx = lambda v: isinstance(v, str)  # noqa: E731
    sales = [first("Sales", tx, j) for j in range(4)]
    disc = [first("Discount", lambda v: isinstance(v, str) and v not in ("0%",), j) for j in range(2)]
    zone = [first("Zone", lambda v: isinstance(v, str) and v != v.strip(), j) for j in range(2)]
    upper = [first("Store_Name", lambda v: isinstance(v, str) and v.isupper() and "GRA" not in v, j) for j in range(2)]

    def sval(i):
        v = RR.Sales[i]
        return int(str(v).replace("₦", "").replace(",", ""))

    it = [I(f"the cleaned Sales number in row {sales[0] + 1} of the returns",
            E(f'VALUE(SUBSTITUTE(SUBSTITUTE(INDEX(tReturns[Sales],{sales[0] + 1}),"₦",""),",",""))', sval(sales[0])), N),
          I(f"the cleaned Discount in row {disc[0] + 1}",
            E(f'VALUE(SUBSTITUTE(INDEX(tReturns[Discount],{disc[0] + 1}),"%",""))/100', int(RR.Discount[disc[0]][:-1]) / 100), "pct")]
    it += [I(f"the cleaned Sales number in row {i + 1}",
             E(f'VALUE(SUBSTITUTE(SUBSTITUTE(INDEX(tReturns[Sales],{i + 1}),"₦",""),",",""))', sval(i)), N) for i in sales[1:]]
    it.append(I(f"the cleaned Discount in row {disc[1] + 1}",
                E(f'VALUE(SUBSTITUTE(INDEX(tReturns[Discount],{disc[1] + 1}),"%",""))/100', int(RR.Discount[disc[1]][:-1]) / 100), "pct"))
    it += [I(f"the trimmed Zone in row {i + 1}", E(f"TRIM(INDEX(tReturns[Zone],{i + 1}))", RR.Zone[i].strip()), "text") for i in zone]
    it += [I(f"the proper-case Store_Name in row {i + 1}", E(f"PROPER(INDEX(tReturns[Store_Name],{i + 1}))", RR.Store_Name[i].title()), "text")
           for i in upper]
    run(m, "Produce AFTER values from BEFORE cells without touching the raw file", [
        "Never type over the raw file. Read a BEFORE cell with INDEX(tReturns[Sales],row) and transform it in a new cell.",
        "Text money: SUBSTITUTE removes ₦ and commas, VALUE turns the text into a number.",
        "Text percent: remove % with SUBSTITUTE, VALUE, then divide by 100.",
        "Spaces: TRIM. Shouting capitals: PROPER. Each step has a name you can write in the cleaning log."], it, n=9)
    m.tf("Fixing a wrong value directly in the raw CSV is acceptable if you note it in an email.", False,
         "Keep BEFORE untouched; produce AFTER only through named steps.")

    # ------------------------------------------------------------ P.2.3
    slide(m, "P.2.3")
    low = CV[CV.Final_Score < 40]
    g = low.groupby(["Department", "Level"]).size().sort_values(ascending=False, kind="stable")
    cells = list(g.index[:3]) + list(g.index[-3:])

    def c40(d, lv, alt=False):
        cr = [("Department", d), ("Level", lv), ("Final_Score", "<", 40)]
        return cnt("tStudents", *(cr[::-1] if alt else cr))

    def pub(e):
        return E(f'IF({e.f}<5,"Suppressed",{e.f})', "Suppressed" if e.v < 5 else str(e.v))

    d0, l0 = cells[-1]
    it = [I(f"students scoring below 40 in {d0}, level {l0}", c40(d0, l0)),
          I(f"the publishable value for {d0}, level {l0}: the count, or Suppressed below 5", pub(c40(d0, l0)), "text")]
    it += [I(f"students scoring below 40 in {d}, level {lv}", c40(d, lv)) for d, lv in cells[:-1]]
    it += [I(f"the publishable value for {d}, level {lv}", pub(c40(d, lv, True)), "text") for d, lv in (cells[0], cells[-2])]
    it.append(I("students scoring below 40 in the whole cohort", cnt("tStudents", ("Final_Score", "<", 40))))
    run(m, "Apply the minimum cell size before anything is shared", [
        "Names are fictional but treated as real: publish counts, never rows.",
        "Count a cell: =COUNTIFS(tStudents[Department],...,tStudents[Level],...,tStudents[Final_Score],\"<40\").",
        "Wrap it: =IF(count<5,\"Suppressed\",count). Small cells can point at one person.",
        "Cite each source precisely: name, origin, extraction date and owner."], it)
    m.yn("The welfare survey is marked SENSITIVE. May you paste its row-level data into your public portfolio?", "No",
         "Aggregate tables only, with a minimum cell size of 5, and only with the owner's permission.")

    # ------------------------------------------------------------ P.2.4
    slide(m, "P.2.4")
    it = [I("FY2025 sales by a second route, SUMPRODUCT on the year", E("SUMPRODUCT((tSM[Year]=2025)*tSM[Sales])", int(B25.Sales.sum())), N),
          I("FY2025 sales by a third route, a date window",
            sm("tSM", "Sales", ("Order_Date", ">=", pd.Timestamp("2025-01-01")), ("Order_Date", "<=", pd.Timestamp("2025-12-31"))), N),
          I("FY2024 sales by SUMPRODUCT", E("SUMPRODUCT((tSM[Year]=2024)*tSM[Sales])", int(A24.Sales.sum())), N),
          I("FY2025 profit by SUMPRODUCT", E("SUMPRODUCT((tSM[Year]=2025)*tSM[Profit])", int(B25.Profit.sum())), N),
          I("FY2024 profit from the product list", fn("SUM", "tSKU", "Profit_2024", int(SKU.Profit_2024.sum())), N),
          I("FY2024 sales by a date window",
            sm("tSM", "Sales", ("Order_Date", ">=", pd.Timestamp("2024-01-01")), ("Order_Date", "<=", pd.Timestamp("2024-12-31"))), N),
          I("FY2025 quantity by SUMPRODUCT", E("SUMPRODUCT((tSM[Year]=2025)*tSM[Quantity])", int(B25.Quantity.sum()))),
          I("FY2025 lines by SUMPRODUCT", E("SUMPRODUCT(--(tSM[Year]=2025))", len(B25))),
          I("FY2023 sales by SUMPRODUCT", E("SUMPRODUCT((tSM[Year]=2023)*tSM[Sales])", int(SM[SM.Year == 2023].Sales.sum())), N)]
    run(m, "Rerun the total by a second route and get the same number", [
        "Reproducible means a colleague following the README gets ₦733,215,255 too.",
        "Compute the same total two ways: SUMIFS on the year, and SUMPRODUCT((tSM[Year]=2025)*tSM[Sales]).",
        "Then a third way: a date window from 1 Jan to 31 Dec 2025.",
        "If routes disagree, something is hidden (a filter, a text number, a wrong year)."], it)
    m.mc("Your refresh only works on your laptop because a path points at your Downloads folder. The work is ...",
         ["not finished", "finished", "reproducible", "verified"], "A", "If only you can refresh it, it is not finished.")

    # ------------------------------------------------------------ P.2.5
    slide(m, "P.2.5")
    it = [I("the Q4 2025 discount depth", depth(2025, ("Quarter", "Q4")), "pct"),
          I("the Q4 2025 Furniture discount depth", depth(2025, ("Quarter", "Q4"), ("Category", "Furniture")), "pct")]
    it += [I(f"the {q} 2025 discount depth", depth(2025, ("Quarter", q)), "pct") for q in ("Q1", "Q2", "Q3")]
    it += [I(f"the {q} 2024 discount depth", depth(2024, ("Quarter", q)), "pct") for q in QS]
    it.append(I("the Q4 discount depth change, 2025 minus 2024, in points to 1 decimal",
                ((depth(2025, ("Quarter", "Q4"), ) - depth(2024, ("Quarter", "Q4"))) * 100).rnd(1), "dec2"))
    run(m, "Put the fact next to its evidence before writing the recommendation", [
        "Fact: Q4 2025 margin fell to 9.8% as discount depth rose to 14.8%. Both numbers must be live.",
        "Depth for one quarter: SUMPRODUCT((Year=2025)*(Quarter=\"Q4\")*Discount*Sales) ÷ the quarter's sales.",
        "Do every quarter so the trend is evidence, not one point.",
        "Write the recommendation in a separate cell, with an owner and a follow-up date."], it)
    m.pick("'Cap Furniture discounts at 20% from Q1 2026' is ...", ["A fact", "A recommendation", "Evidence"], "A recommendation",
           "Keep facts and recommendations apart.")
