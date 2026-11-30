"""Edition 4 · Week 5 · P.6 Workbook QA and P.7 The Ten-Minute Executive Defence (tutor practical + YOUR TURN per slide)."""
from __future__ import annotations

import pandas as pd

from v4w5b import BANDS, whatif, wfx
from v4w5k import (A24, ADM, B25, BASK, CATS, CEN, CV, E, F, N, ONL, QS, RET, SEGS, SKU, SM, STO, ZONES, I, cnt, cnts,
                   depth, fn, marg, p_, rows, run, s_, slide, sm, av)


def m56(m, k):
    # ------------------------------------------------------------ P.6.1
    slide(m, "P.6.1")
    it = [I("ledger lines with a quantity of zero or less", cnt("tSM", ("Quantity", "<=", 0))),
          I("midnight counts above the 200 staffed beds", cnt("tCensus", ("inpatients", ">", 200))),
          I("ledger lines with a discount above 80%", cnt("tSM", ("Discount", ">", 0.8))),
          I("hospital stays below zero days", cnt("tAdmissions", ("los_days", "<", 0))),
          I("clean Kingsway scores above 100", cnt("tStudents", ("Final_Score", ">", 100))),
          I("attendance values above 100%", cnt("tStudents", ("Lecture_Attendance_Pct", ">", 100))),
          I("patients recorded as older than 110", cnt("tAdmissions", ("age", ">", 110))),
          I("ledger lines where profit is larger than sales", E("SUMPRODUCT(--(tSM[Profit]>tSM[Sales]))", int((SM.Profit > SM.Sales).sum()))),
          I("hospital bills of zero or less", cnt("tAdmissions", ("bill_amount_ngn", "<=", 0))),
          I("online transactions with a price of zero or less", cnt("tOnline", ("total_price", "<=", 0)))]
    run(m, "Run a QA sweep for impossible values", [
        "QA proves the workbook gives the right numbers. Start with values that cannot be true.",
        "=COUNTIF(tSM[Quantity],\"<=0\") counts impossible quantities; the answer should be 0.",
        "Do the same for every rule you know: discounts up to 80%, scores up to 100, stays of 0+ days.",
        "A non-zero count is not always an error (midnight counts above 200 mean extra beds were opened): write down why."], it)
    m.mc("An error found by the board instead of in QA costs ...", ["your credibility", "ten minutes", "nothing", "a new chart"], "A",
         "The same error found in QA costs ten minutes.")

    # ------------------------------------------------------------ P.6.2
    slide(m, "P.6.2")
    it = [I("days listed in the census source", E("COUNTA(tCensus[census_date])", len(CEN))),
          I("rows removed from the returns, received minus FY2025 ledger lines", rows("tReturns") - cnt("tSM", ("Year", 2025))),
          I("online transactions in the source", E("COUNTA(tOnline[transaction_id])", len(ONL))),
          I("the first year in the online data", E("YEAR(MIN(tOnline[order_date]))", int(ONL.order_date.min().year))),
          I("the last year in the online data", E("YEAR(MAX(tOnline[order_date]))", int(ONL.order_date.max().year))),
          I("the year covered by the admissions extract", E("YEAR(MIN(tAdmissions[admit_date]))", int(ADM.admit_date.min().year))),
          I("columns in the census table", E("COLUMNS(tCensus)", CEN.shape[1])),
          I("columns in the product list", E("COLUMNS(tSKU)", SKU.shape[1])),
          I("filled Faculty cells in the raw registry", E("COUNTA(tRegistry[Faculty])", len(F.RAW2))),
          I("the last census month number", E("MONTH(MAX(tCensus[census_date]))", int(CEN.census_date.max().month)))]
    run(m, "Fill the README's sources, period and exclusions with live values", [
        "Sources and owners: one line per table with its live row count, e.g. =COUNTA(tCensus[census_date]).",
        "Period: first and last year from MIN and MAX of the date column.",
        "Exclusions: rows received minus rows kept, with the reason (15 blank, 60 duplicate).",
        "Version and contact go at the bottom; the README is always the first sheet."], it)
    m.pick("Which sheet comes first in every deliverable?", ["00_README", "Dashboard", "Data"], "00_README",
           "Purpose, sources, refresh steps, measures, exclusions, limitations, version and contact.")

    # ------------------------------------------------------------ P.6.3
    slide(m, "P.6.3")
    rec = [(t, float(w), float(c)) for t, w, c in F.RECON] + [("Kingsway raw rows vs registry cohort", float(len(F.RAW2)), 5840.0)]
    rd = pd.DataFrame(rec, columns=["Test", "Workbook_value", "Control_total"])
    diff = list(rd.Workbook_value - rd.Control_total)
    res = ["PASS" if abs(d) < 0.5 else "FAIL" for d in diff]
    m.table(rd, "tRecon", "Capstone reconciliation tests", fmts={"Workbook_value": "#,##0", "Control_total": "#,##0"},
            calc={"Difference": ("=[@Workbook_value]-[@Control_total]", "#,##0", diff),
                  "Result": ('=IF(ABS([@Difference])<0.5,"PASS","FAIL")', "gen", res)},
            label="tRecon: seven live tests plus one that must FAIL until the duplicates are removed")
    from v4w5k import TB
    TB["tRecon"] = rd.assign(Difference=diff, Result=res)
    it = [I("tests that PASS", cnt("tRecon", ("Result", "PASS"))),
          I("the difference on the last test", E("INDEX(tRecon[Difference],8)", diff[7])),
          I("tests that FAIL", cnt("tRecon", ("Result", "FAIL"))),
          I("the total absolute difference across all tests", E("SUMPRODUCT(ABS(tRecon[Difference]))", sum(abs(d) for d in diff))),
          I("the result of test 2, FY2025 sales", E("INDEX(tRecon[Result],2)", res[1]), "text"),
          I("the result of test 8", E("INDEX(tRecon[Result],8)", res[7]), "text"),
          I("a live re-test: ledger lines minus the control total in row 1", rows("tSM") - E("INDEX(tRecon[Control_total],1)", rec[0][2])),
          I("a live re-test: FY2025 profit minus the control total in row 3", p_(2025) - E("INDEX(tRecon[Control_total],3)", rec[2][2])),
          I("a live re-test: Kingsway cohort minus the control total in row 5", rows("tStudents") - E("INDEX(tRecon[Control_total],5)", rec[4][2])),
          I("the largest difference in the table", E("MAX(tRecon[Difference])", max(diff)))]
    run(m, "Build the reconciliation table and read it", [
        "One row per test: what is tested, the workbook value, the independent control total.",
        "Difference column: =[@Workbook_value]-[@Control_total]. Result: =IF(ABS([@Difference])<0.5,\"PASS\",\"FAIL\").",
        "Count the passes with COUNTIF; any FAIL stops the release.",
        "Re-test live: the workbook value should be a formula on the data, not a typed number."], it)
    m.mc("Test 8 fails by 45. What does that difference mean?", ["45 duplicate registrations are still in the raw export",
                                                                 "The registry is wrong", "Excel rounding", "Nothing"], "A",
         "Raw rows minus cohort = duplicates; de-duplicate and the test passes.")

    # ------------------------------------------------------------ P.6.4
    slide(m, "P.6.4")
    it = []
    for mo in [1, 2, 3, 6, 9, 10, 11, 12, 4, 5]:
        a = pd.Timestamp(2025, mo, 1)
        b = pd.Timestamp(2026, 1, 1) if mo == 12 else pd.Timestamp(2025, mo + 1, 1)
        it.append(I(f"FY2025 ledger lines dated in {a:%B}", cnt("tSM", ("Order_Date", ">=", a), ("Order_Date", "<", b))))
    run(m, "Check that a refresh changes the row counts it should", [
        "Refresh test: drop next month's file in the folder, Refresh All, and check that the new month's count appears.",
        "Monthly count: =COUNTIFS(tSM[Order_Date],\">=\"&DATE(2025,1,1),tSM[Order_Date],\"<\"&DATE(2025,2,1)).",
        "Keep a log of each month's count; a month that never changes means a pasted value or an old file path.",
        "#REF! after a refresh means a column was renamed in the source."], it)
    m.mc("After adding the December file, the row count is unchanged. The likely cause is ...",
         ["The query still points at the old file", "December had no sales", "Excel is slow", "The chart is wrong"], "A",
         "Row count unchanged = the query points at the old file.")

    # ------------------------------------------------------------ P.6.5
    slide(m, "P.6.5")
    nm = dict(zip(STO.Store_ID, STO.Store_Name))
    order = ["ST12"] + [s for s in STO.Store_ID if s != "ST12"]
    it = [I("blanks in the required Sales field", E("COUNTBLANK(tSM[Sales])", 0)),
          I("error values in the Sales field", E("SUMPRODUCT(--ISERROR(tSM[Sales]))", 0))]
    it += [I(f"FY2025 lines for {nm[s]}", cnt("tSM", ("Year", 2025), ("Store_ID", s))) for s in order]
    it += [I("error values in the Profit field", E("SUMPRODUCT(--ISERROR(tSM[Profit]))", 0)),
           I("zero-sales lines that would divide by zero in a margin", cnt("tSM", ("Sales", 0)))]
    run(m, "Hunt blanks, errors and the smallest group", [
        "Blanks in a required field: =COUNTBLANK(tSM[Sales]). Errors: =SUMPRODUCT(--ISERROR(tSM[Sales])).",
        "Division by zero: count the lines whose denominator could be 0.",
        "Extremes: find the smallest store's FY2025 line count with COUNTIFS, and test that store in every visual.",
        "Write each test and its result in the QA log."], it)
    m.tf("If the chain-level dashboard works, the smallest store's view will work too.", False,
         "Test the smallest group explicitly; small groups break visuals and ratios.")

    # ------------------------------------------------------------ P.6.6
    slide(m, "P.6.6")
    mil = lambda e: (e / 1e6).rnd(1)  # noqa: E731
    it = [I("FY2025 sales in ₦ millions to 1 decimal, for the sign-off record", mil(s_(2025)), "dec2"),
          I("FY2025 profit in ₦ millions to 1 decimal", mil(p_(2025)), "dec2"),
          I("FY2024 sales in ₦ millions to 1 decimal", mil(s_(2024)), "dec2"),
          I("FY2024 profit in ₦ millions to 1 decimal", mil(p_(2024)), "dec2"),
          I("FY2025 margin in points to 2 decimals", (marg(2025) * 100).rnd(2), "dec2"),
          I("FY2025 Furniture sales in ₦ millions to 1 decimal", mil(s_(2025, ("Category", "Furniture"))), "dec2"),
          I("the Kingsway cohort for the record", E("COUNT(tStudents[Final_Score])", len(CV))),
          I("FY2025 orders counted from the basket IDs", E("COUNTA(tBasket[Lines])", len(BASK))),
          I("Mercyland 2023 billing in ₦ millions to 0 decimals", (fn("SUM", "tAdmissions", "bill_amount_ngn", float(ADM.bill_amount_ngn.sum())) / 1e6).rnd(0)),
          I("SuperMart Online total revenue in ₦ millions to 1 decimal", mil(fn("SUM", "tOnline", "total_price", float(ONL.total_price.sum()))), "dec2")]
    run(m, "Write the control totals into the sign-off record", [
        "Sign-off records who tested, what was tested, the control totals, the version and the date.",
        "Round each headline for the record: =ROUND(SUMIFS(tSM[Sales],tSM[Year],2025)/1000000,1).",
        "The tester is a peer, not the builder.",
        "Freeze the signed file as read-only; any change goes into v1.1."], it)
    m.yn("After sign-off you spot a typo in a chart title. Should you fix it in the signed v1.0 file?", "No",
         "The signed file is frozen; changes go into v1.1.")


def m57(m, k):
    # ------------------------------------------------------------ P.7.1
    slide(m, "P.7.1")
    SH = "=SUMIFS(tSM[Sales],tSM[Year],{y},tSM[Category],[@Category])/SUMIFS(tSM[Sales],tSM[Year],{y})"
    MG = "=SUMIFS(tSM[Profit],tSM[Year],{y},tSM[Category],[@Category])/SUMIFS(tSM[Sales],tSM[Year],{y},tSM[Category],[@Category])"
    MX = F.MIX
    m.table(pd.DataFrame({"Category": CATS}), "tMix", "SuperMart rate / mix decomposition FY2024 → FY2025",
            calc={"Share_2024": (SH.format(y=2024), "pct", list(MX.sh24)), "Share_2025": (SH.format(y=2025), "pct", list(MX.sh25)),
                  "Margin_2024": (MG.format(y=2024), "pct", list(MX.mg24)), "Margin_2025": (MG.format(y=2025), "pct", list(MX.mg25)),
                  "Rate_pts": ("=[@Share_2025]*([@Margin_2025]-[@Margin_2024])*100", "dec2", list(MX.rate)),
                  "Mix_pts": ("=([@Share_2025]-[@Share_2024])*[@Margin_2024]*100", "dec2", list(MX.mix))},
            label="tMix: the evidence for 'is it price or mix?', every cell a live formula")
    from v4w5k import TB
    TB["tMix"] = MX.reset_index().rename(columns={"sh24": "Share_2024", "sh25": "Share_2025", "mg24": "Margin_2024",
                                                  "mg25": "Margin_2025", "rate": "Rate_pts", "mix": "Mix_pts"})
    lk = lambda col, c: E(f'ROUND(INDEX(tMix[{col}],MATCH("{c}",tMix[Category],0)),2)', round(float(MX.loc[c, {"Rate_pts": "rate", "Mix_pts": "mix"}[col]]), 2))  # noqa: E731
    it = [I("the total rate effect in points, to 2 decimals", E("ROUND(SUM(tMix[Rate_pts]),2)", round(F.RATE, 2)), "dec2"),
          I("the total mix effect in points, to 2 decimals", E("ROUND(SUM(tMix[Mix_pts]),2)", round(F.MIXE, 2)), "dec2")]
    it += [I(f"the rate effect of {c} in points", lk("Rate_pts", c), "dec2") for c in CATS]
    it += [I(f"the mix effect of {c} in points", lk("Mix_pts", c), "dec2") for c in CATS]
    it += [I("rate plus mix, the total margin change in points, to 2 decimals", E("ROUND(SUM(tMix[Rate_pts])+SUM(tMix[Mix_pts]),2)", round(F.RATE + F.MIXE, 2)), "dec2"),
           I("the category with the most negative rate effect", E("INDEX(tMix[Category],MATCH(MIN(tMix[Rate_pts]),tMix[Rate_pts],0))",
                                                                   MX.rate.idxmin()), "text")]
    run(m, "Have the evidence for each defence area ready in cells", [
        "Decision question: 'is it price or mix?'. tMix answers it: shares and margins by category for both years.",
        "Rate effect = share 2025 × (margin 2025 − margin 2024); mix effect = (share 2025 − share 2024) × margin 2024.",
        "Sum each column: =ROUND(SUM(tMix[Rate_pts]),2) is the price story, the Mix_pts sum is the mix story.",
        "Rate + mix must equal the total margin change: that is your reconciliation for the panel."], it)
    m.mc("The panel asks 'How is margin defined?'. Which area is this?", ["Definition", "Decision", "Limitation", "Evidence"], "A",
         "Definitions, decisions, limitations and evidence are the four areas.")

    # ------------------------------------------------------------ P.7.2
    slide(m, "P.7.2")
    tk = pd.DataFrame({"Segment": ["Headline", "Evidence", "Recommendation", "Limits"], "Minutes": [2, 4, 3, 1]})
    m.table(tk, "tTalk", "Ten-minute defence plan", fmts={"Minutes": "int"},
            calc={"Seconds": ("=[@Minutes]*60", "int", list(tk.Minutes * 60)), "Words": ("=[@Minutes]*130", "int", list(tk.Minutes * 130))},
            label="tTalk: four segments, rehearsed to the clock at about 130 spoken words a minute")
    from v4w5k import TB
    TB["tTalk"] = tk.assign(Seconds=tk.Minutes * 60, Words=tk.Minutes * 130)
    mm = dict(zip(tk.Segment, tk.Minutes))
    lw = lambda s, col="Words", mult=130: E(f'INDEX(tTalk[{col}],MATCH("{s}",tTalk[Segment],0))', mm[s] * mult)  # noqa: E731
    it = [I("words in the Evidence segment", lw("Evidence")),
          I("the Evidence segment's share of the ten minutes", E('SUMIF(tTalk[Segment],"Evidence",tTalk[Minutes])/SUM(tTalk[Minutes])', 0.4), "pct"),
          I("words in the Headline segment", lw("Headline")),
          I("seconds for the Recommendation segment", lw("Recommendation", "Seconds", 60)),
          I("total planned minutes", E("SUM(tTalk[Minutes])", 10)),
          I("total words in the talk", E("SUM(tTalk[Words])", 1300)),
          I("seconds for the Limits segment", lw("Limits", "Seconds", 60)),
          I("words in the Recommendation segment", lw("Recommendation")),
          I("the Recommendation segment's share of the time", E('SUMIF(tTalk[Segment],"Recommendation",tTalk[Minutes])/SUM(tTalk[Minutes])', 0.3), "pct"),
          I("words in the Limits segment", lw("Limits"))]
    run(m, "Plan the ten minutes and budget the words", [
        "Four segments: headline, evidence, recommendation, limits. Give each a number of minutes (tTalk).",
        "Words budget = minutes × 130: =INDEX(tTalk[Words],MATCH(\"Evidence\",tTalk[Segment],0)).",
        "If your script has more words than the budget, cut words, not the limits segment.",
        "Rehearse with a timer until each segment lands within 15 seconds of plan."], it)
    m.tf("The evidence segment should get the most time.", True, "It is where the panel tests that the numbers hold up.")

    # ------------------------------------------------------------ P.7.3
    slide(m, "P.7.3")
    it = [I(f"the FY2025 margin in the {z} zone", marg(2025, ("Zone", z)), "pct") for z in ZONES]
    it += [I(f"FY2025 attainment in the {z} zone", s_(2025, ("Zone", z)) / sm("tStores", "Annual_Target_2025", ("Zone", z)), "pct") for z in ZONES]
    it += [I(f"FY2025 profit in the {z} zone", p_(2025, ("Zone", z)), N) for z in ZONES[:2]]
    run(m, "Know the numbers each demo click will show", [
        "Demo 1: a zone slicer. Before the defence, compute what every visual should show for each zone.",
        "Zone margin: SUMIFS of profit ÷ SUMIFS of sales, both with tSM[Zone],\"South-West\".",
        "Zone attainment: zone sales ÷ SUMIFS(tStores[Annual_Target_2025],tStores[Zone],...).",
        "If the slicer shows anything else on the day, you will notice in a second."], it)
    m.mc("How many interactions should the live demo show?", ["Three, each proving one thing", "As many as possible",
                                                               "None", "One per sheet"], "A", "Three interactions, about 90 seconds.")

    # ------------------------------------------------------------ P.7.4
    slide(m, "P.7.4")
    g0, g5 = whatif(0.2, 0)[0], whatif(0.2, 0.5)[0]
    it = [I("rows excluded from the returns, received minus kept lines", rows("tReturns") - fn("SUM", "tBasket", "Lines", int(BASK.Lines.sum()))),
          I("duplicate rows removed: received minus spacer rows minus kept lines",
            rows("tReturns") - E("COUNTBLANK(tReturns[Row_ID])", int(RET.Row_ID.isna().sum())) - fn("SUM", "tBasket", "Lines", int(BASK.Lines.sum()))),
          I("FY2025 Technology lines", cnt("tSM", ("Year", 2025), ("Category", "Technology"))),
          I("FY2025 Furniture lines", cnt("tSM", ("Year", 2025), ("Category", "Furniture"))),
          I("FY2025 Office Supplies lines", cnt("tSM", ("Year", 2025), ("Category", "Office Supplies"))),
          I("FY2025 lines with any discount", cnt("tSM", ("Year", 2025), ("Discount", ">", 0))),
          I("FY2025 lines at full price", cnts("tSM", ("Discount", 0), ("Year", 2025))),
          I("the spread of the what-if gain between 0% and 50% volume lost",
            E(f"{wfx(0.2, 0).f}-{wfx(0.2, 0.5).f}", int(round(g0)) - int(round(g5)), False), N),
          I("Q4's share of FY2025 sales", s_(2025, ("Quarter", "Q4")) / s_(2025), "pct")]
    run(m, "Prepare the number behind each predictable question", [
        "List the predictable questions: source, definition, exclusions, reconciliation, sample size, assumptions, limits.",
        "Exclusions: rows received minus lines kept, =ROWS(tReturns)-SUM(tBasket[Lines]).",
        "Sample size: all FY2025 lines, split by category, is a census, not a sample.",
        "Assumption: show how little the gain moves between 0% and 50% volume lost."], it, n=7)
    m.yn("The panel asks a question you prepared for. Should you answer with the number and where it comes from?", "Yes",
         "Specific, sourced answers build trust.")

    # ------------------------------------------------------------ P.7.5
    slide(m, "P.7.5")
    it = [I("the FY2025 margin excluding Q4", marg(2025, ("Quarter", "<>", "Q4")), "pct"),
          I("the FY2024 margin excluding Q4", marg(2024, ("Quarter", "<>", "Q4")), "pct"),
          I("the FY2025 margin excluding Furniture", marg(2025, ("Category", "<>", "Furniture")), "pct"),
          I("the FY2024 margin excluding Furniture", marg(2024, ("Category", "<>", "Furniture")), "pct"),
          I("the FY2025 margin on lines discounted 20% or less", marg(2025, ("Discount", "<=", 0.2)), "pct"),
          I("the FY2024 margin on lines discounted 20% or less", marg(2024, ("Discount", "<=", 0.2)), "pct"),
          I("the FY2025 margin in the Consumer segment", marg(2025, ("Segment", "Consumer")), "pct"),
          I("the FY2024 margin in the Consumer segment", marg(2024, ("Segment", "Consumer")), "pct"),
          I("the FY2025 margin excluding the South-West zone", marg(2025, ("Zone", "<>", "South-West")), "pct"),
          I("the FY2024 margin excluding the South-West zone", marg(2024, ("Zone", "<>", "South-West")), "pct")]
    run(m, "Answer a challenge with evidence, not opinion", [
        "Challenge: 'Isn't the fall just a bad Q4?' Restate it, then test it: margin without Q4 for both years.",
        "Exclude with \"<>\": SUMIFS(...,tSM[Quarter],\"<>Q4\") in both the profit and the sales SUMIFS.",
        "If the margin still fell without Q4, say so with the two numbers; if not, concede the point.",
        "Admit what is genuinely uncertain (no competitor prices)."], it)
    m.mc("A panel member says 'I don't believe the discount story.' The best first move is ...",
         ["Restate the concern, then show the evidence", "Repeat the headline louder", "Change the subject",
          "Agree to redo the analysis"], "A", "Restate, answer with evidence, admit genuine uncertainty.")

    # ------------------------------------------------------------ P.7.6
    slide(m, "P.7.6")
    it = [I("the plain average Furniture discount in FY2025", av("tSM", "Discount", ("Year", 2025), ("Category", "Furniture")), "pct"),
          I("the sales-weighted Furniture discount depth in FY2025", depth(2025, ("Category", "Furniture")), "pct")]
    it += [I(f"the plain average {c} discount in FY2025", av("tSM", "Discount", ("Year", 2025), ("Category", c)), "pct") for c in CATS[1:]]
    it += [I(f"the sales-weighted {c} discount depth in FY2025", depth(2025, ("Category", c)), "pct") for c in CATS[1:]]
    it += [I(f"the sales-weighted discount depth for the {g} segment in FY2025", depth(2025, ("Segment", g)), "pct") for g in SEGS]
    it.append(I("the sales-weighted Furniture discount depth in FY2024", depth(2024, ("Category", "Furniture")), "pct"))
    run(m, "Show why 'sales-weighted' matters, in naira", [
        "Technical: 'sales-weighted discount depth'. Business: 'big orders count more than small ones, as in the P&L'.",
        "Plain average: =AVERAGEIFS(tSM[Discount],tSM[Year],2025,tSM[Category],\"Furniture\").",
        "Weighted: SUMPRODUCT of Discount × Sales for the same lines ÷ their sales.",
        "Put the two side by side: the gap is the reason for the technical choice."], it)
    m.pick("'Star schema with a Data Model PivotTable' in business language is ...",
           ["New months drop in and every number updates itself", "A complicated database", "A type of chart"],
           "New months drop in and every number updates itself", "Translate every technical choice into a business consequence.")

    # ------------------------------------------------------------ P.7.7
    slide(m, "P.7.7")
    fd = B25[(B25.Category == "Furniture") & (B25.Discount > 0.2)]
    it = [I(f"Furniture lines the cap re-prices in {q} 2025", cnt("tSM", ("Year", 2025), ("Quarter", q), ("Category", "Furniture"), ("Discount", ">", 0.2))) for q in QS]
    for sc in ["Tables", "Bookcases", "Chairs", "Furnishings"]:
        it.append(I(f"{sc} lines the cap re-prices", cnt("tSM", ("Year", 2025), ("Sub_Category", sc), ("Discount", ">", 0.2))))
    inner = wfx(0.2, 0.25).f[len("ROUND("):-len(",0)")]
    it.append(I("the expected extra profit per month with 25% volume lost",
                E(f"ROUND({inner}/12,0)", int(round(whatif(0.2, 0.25)[0] / 12))), N))
    it.append(I("the FY2025 profit currently lost on the re-priced lines", p_(2025, ("Discount", ">", 0.2), ("Category", "Furniture")), N))
    assert sum(cnt("tSM", ("Year", 2025), ("Quarter", q), ("Category", "Furniture"), ("Discount", ">", 0.2)).v for q in QS) == len(fd)
    run(m, "Make the ask specific: what, who, when, how much", [
        "Decision: cap Furniture discounts at 20% from Q1 FY2026. Owner: Commercial Director. By: today.",
        "Scope the change: =COUNTIFS(tSM[Year],2025,tSM[Quarter],\"Q1\",tSM[Category],\"Furniture\",tSM[Discount],\">0.2\") per quarter.",
        "Expected effect: the what-if gain from P.3.9, also shown per month so it can be tracked.",
        "End on the ask, not on a thank-you slide."], it)
    m.mc("Which close is strongest?", ["Approve the 20% Furniture cap today; owner Commercial Director; about ₦17.8m a year",
                                       "Any questions?", "Thank you for listening", "We could look at discounts"], "A",
         "What to approve, who decides, by when, and the expected effect.")

    # ------------------------------------------------------------ P.7.8
    slide(m, "P.7.8")
    dp = ("Discount", ">", 0.2)
    it = [I(f"FY2025 profit on {c} lines discounted above 20%", p_(2025, ("Category", c), dp), N) for c in ("Office Supplies", "Technology")]
    it += [I("FY2024 profit on all lines discounted above 20%", p_(2024, dp), N),
           I("FY2024 lines discounted above 20%", cnt("tSM", ("Year", 2024), dp)),
           I("FY2025 sales on lines discounted above 20%", s_(2025, dp), N),
           I("FY2024 sales on lines discounted above 20%", s_(2024, dp), N),
           I("FY2025 profit on lines discounted above 40%", p_(2025, ("Discount", ">", 0.4)), N),
           I("FY2024 profit on lines discounted above 40%", p_(2024, ("Discount", ">", 0.4)), N),
           I("FY2025 Office Supplies lines discounted above 20%", cnt("tSM", ("Year", 2025), ("Category", "Office Supplies"), dp)),
           I("the FY2025 margin on lines discounted above 20%", marg(2025, dp), "pct")]
    run(m, "Have the figure ready that you lacked on the day", [
        "Write within a day: what the panel probed, what you could not answer well, what you will change.",
        "The missing figure: deep-discount losses by category, =SUMIFS(tSM[Profit],tSM[Year],2025,tSM[Category],\"Office Supplies\",tSM[Discount],\">0.2\").",
        "Add the year before for context, so the trend is ready too.",
        "Put the figures into the README and one slide for next time."], it)
    m.open("Write one sentence for your reflection note: what the panel probed and what you will change.",
           "The panel probed why discount depth is weighted by sales; I will add the weighting and the ₦47.6m deep-discount loss to the README and one slide.")
