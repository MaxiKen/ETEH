"""Edition 4 · Week 5 · P.8 Portfolio & CV and P.9 Interviews & Roadmap (tutor practical + YOUR TURN per slide)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from v4w5k import (A24, ADM, AT, B25, BASK, CATS, CEN, CV, E, F, FACS, N, ONL, QS, RET, RG, SM, ST, STO, TB, WARDS, ZONES,
                   I, cnt, cnts, depth, fn, marg, p_, rows, run, s_, slide, sm, sm1, av)


def tx(e, fmt, val, pre="", post=""):
    """TEXT(...) wrapper: an E whose value is the formatted text."""
    f = f'TEXT({e.f},"{fmt}")'
    if pre:
        f = f'"{pre}"&' + f
    if post:
        f = f + f'&"{post}"'
    return E(f, f"{pre}{val}{post}")


def r2(x):
    return round(float(x), 2)


def m58(m, k):
    # ------------------------------------------------------------ P.8.1
    slide(m, "P.8.1")
    m25, m24 = marg(2025), marg(2024)
    occ = fn("SUM", "tCensus", "inpatients", int(CEN.inpatients.sum())) / fn("SUM", "tCensus", "open_beds", int(CEN.open_beds.sum()))
    prog = cnt("tStudents", ("Final_Score", ">=", ST), ("Lecture_Attendance_Pct", ">=", AT)) / rows("tStudents")
    it = [I("the FY2025 margin as headline text, one decimal", tx(m25, "0.0%", f"{m25.v * 100:.1f}%"), "text"),
          I("the occupancy headline: Occupancy, the rate, then vs 85% target",
            E(f'"Occupancy "&TEXT({occ.f},"0.0%")&" vs 85% target"', f"Occupancy {occ.v * 100:.1f}% vs 85% target"), "text"),
          I("the FY2024 margin as headline text", tx(m24, "0.0%", f"{m24.v * 100:.1f}%"), "text"),
          I("the Kingsway progression rate as headline text", tx(prog, "0.0%", f"{prog.v * 100:.1f}%"), "text"),
          I("the occupancy rate as headline text", tx(occ, "0.0%", f"{occ.v * 100:.1f}%"), "text"),
          I("FY2025 sales growth as headline text", tx(s_(2025) / s_(2024) - 1, "0.0%", f"{(B25.Sales.sum() / A24.Sales.sum() - 1) * 100:.1f}%"), "text"),
          I("the at-risk count as headline text with a thousands comma",
            tx(cnt("tStudents", ("At_Risk", "Yes")),
               "#,##0", f"{int((CV.At_Risk == 'Yes').sum()):,}"), "text"),
          I("the margin headline: Margin, FY2024 rate, to, FY2025 rate",
            E(f'"Margin "&TEXT({m24.f},"0.0%")&" to "&TEXT({m25.f},"0.0%")', f"Margin {m24.v * 100:.1f}% to {m25.v * 100:.1f}%"), "text"),
          I("the readmission rate as headline text",
            tx(cnt("tAdmissions", ("readmitted_30d", "Yes")) / rows("tAdmissions"),
               "0.0%", f"{(ADM.readmitted_30d == 'Yes').mean() * 100:.1f}%"), "text")]
    run(m, "Turn each project into one headline number, as text", [
        "One headline number per project: margin, progression, occupancy.",
        "TEXT turns a live number into a label: =TEXT(margin formula,\"0.0%\") gives 12.7%.",
        "Join words and numbers with &: =\"Occupancy \"&TEXT(...,\"0.0%\")&\" vs 85% target\".",
        "Live headlines update with the data, so the portfolio never quotes a stale number."], it)
    m.mc("Why does a portfolio beat a certificate for a recruiter?", ["It shows what you built and found, and can be checked",
                                                                     "It is longer", "It has more colours", "It lists courses"], "A",
         "A recruiter can open a portfolio and check it.")

    # ------------------------------------------------------------ P.8.2
    slide(m, "P.8.2")
    p1 = lambda e: (e * 100).rnd(1)  # noqa: E731
    it = [I("the Q4 2025 margin in percent to 1 decimal, for the Finding line", p1(marg(2025, ("Quarter", "Q4"))), "dec2"),
          I("the Q4 2025 discount depth in percent to 1 decimal", p1(depth(2025, ("Quarter", "Q4"))), "dec2"),
          I("FY2025 sales growth in percent to 1 decimal, for the Question line", p1(s_(2025) / s_(2024) - 1), "dec2"),
          I("the FY2024 margin in percent to 1 decimal", p1(m24), "dec2"),
          I("the FY2025 margin in percent to 1 decimal", p1(m25), "dec2"),
          I("the Q4 2024 margin in percent to 1 decimal", p1(marg(2024, ("Quarter", "Q4"))), "dec2"),
          I("the Q4 2024 discount depth in percent to 1 decimal", p1(depth(2024, ("Quarter", "Q4"))), "dec2"),
          I("the FY2025 Furniture discount depth in percent to 1 decimal", p1(depth(2025, ("Category", "Furniture"))), "dec2"),
          I("sub-categories that sold in FY2025, counted from Phones to Fasteners: products in Phones", cnt("tSKU", ("Sub_Category", "Phones"))),
          I("products in the Chairs sub-category", cnt("tSKU", ("Sub_Category", "Chairs")))]
    run(m, "Write the six headings with numbers that round the same way everywhere", [
        "Headings: question, data, method, finding, recommendation, outcome.",
        "Round once, in a cell: =ROUND(margin*100,1) gives 9.8 for the Finding line.",
        "Use the same rounded cell in the write-up, the slide and the CV, so every copy agrees.",
        "Add one dashboard screenshot and the reconciliation evidence."], it)
    m.pick("Which heading holds 'Board adopted the cap for Q1 2026'?", ["Finding", "Recommendation", "Outcome"], "Outcome",
           "Outcome is what happened after the recommendation.")

    # ------------------------------------------------------------ P.8.3
    slide(m, "P.8.3")
    cells = [("Surgery", "60-74"), ("Cardiology", "18-39"), ("Obstetrics & Gynaecology", "40-59"), ("Surgery", "0-17"),
             ("Internal Medicine", "75+"), ("Cardiology", "75+"), ("Paediatrics", "0-17")]

    def rc(d, b, alt=False):
        c = [("department", d), ("age_band", b), ("readmitted_30d", "Yes")]
        return cnt("tAdmissions", *(c[::-1] if alt else c))

    def pub(e):
        return E(f'IF({e.f}<5,"Suppress",{e.f})', "Suppress" if e.v < 5 else str(e.v))

    it = [I(f"readmitted {cells[0][0]} patients aged {cells[0][1]}", rc(*cells[0])),
          I(f"the publishable value for that cell: the count, or Suppress below 5", pub(rc(*cells[0], True)), "text")]
    it += [I(f"readmitted {d} patients aged {b}", rc(d, b)) for d, b in cells[1:]]
    it.append(I(f"the publishable value for readmitted {cells[3][0]} patients aged {cells[3][1]}", pub(rc(*cells[3], True)), "text"))
    run(m, "Suppress small cells before a table leaves the workbook", [
        "Portfolio rule: counts only, never names; suppress any cell under 5.",
        "Count a cell: =COUNTIFS(tAdmissions[department],\"Surgery\",tAdmissions[age_band],\"60-74\",tAdmissions[readmitted_30d],\"Yes\").",
        "Wrap it: =IF(count<5,\"Suppress\",count).",
        "Crop or blur any screenshot that shows a name column."], it)
    m.yn("A portfolio table shows '3 patients with 5 admissions'. Should that cell be published?", "No",
         "Cells under 5 are suppressed: they can identify people.")

    # ------------------------------------------------------------ P.8.4
    slide(m, "P.8.4")
    fl = pd.DataFrame({"Order": [0, 1, 2, 3], "Name": ["README", "Writeup", "Dashboard", "Workbook_sample"],
                       "Version": ["1.0", "1.0", "1.0", "1.0"], "Date": ["2026-01-20"] * 4, "Ext": [".txt", ".pdf", ".pdf", ".xlsx"]})
    names = [f"{o:02d}_{n}_v{v}_{d}{e}" for o, n, v, d, e in zip(fl.Order, fl.Name, fl.Version, fl.Date, fl.Ext)]
    m.table(fl, "tFiles", "Portfolio folder: one file per row, in reading order", fmts={"Order": "int"},
            calc={"File_Name": ('=TEXT([@Order],"00")&"_"&[@Name]&"_v"&[@Version]&"_"&[@Date]&[@Ext]', "gen", names)},
            label="tFiles: the file name is built from order, name, version and date, so every name follows the rule")
    TB["tFiles"] = fl.assign(File_Name=names)
    it = [I("the file name in row 2", E("INDEX(tFiles[File_Name],2)", names[1]), "text"),
          I("PDF files in the folder", cnt("tFiles", ("Ext", ".pdf"))),
          I("the file name in row 4", E("INDEX(tFiles[File_Name],4)", names[3]), "text"),
          I("the file name in row 3", E("INDEX(tFiles[File_Name],3)", names[2]), "text"),
          I("the characters in the last file name", E("LEN(INDEX(tFiles[File_Name],4))", len(names[3]))),
          I("files dated 2026-01-20", cnt("tFiles", ("Date", "2026-01-20"))),
          I("the characters in the first file name", E("LEN(INDEX(tFiles[File_Name],1))", len(names[0]))),
          I("files at version 1.0", E('COUNTIF(tFiles[Version],"1.0")', 4)),
          I("the order number of the dashboard file", E('INDEX(tFiles[Order],MATCH("Dashboard",tFiles[Name],0))', 2))]
    run(m, "Name every file by one rule", [
        "One folder, in reading order: README, write-up, dashboard export, workbook sample.",
        "Name = order (two digits) _ name _v version _ date and extension, built by formula in tFiles.",
        "TEXT([@Order],\"00\") keeps the leading zero, so files sort in reading order.",
        "Never send 'final_FINAL2.xlsx': version and date go in every name."], it)
    m.mc("Why put a two-digit order number at the start of each file name?", ["So the files sort in reading order",
                                                                              "Windows requires it", "To hide the file", "It looks technical"],
         "A", "00_, 01_, 02_ sort in the order the reviewer should read them.")

    # ------------------------------------------------------------ P.8.5
    slide(m, "P.8.5")
    it = [I("the ledger size for the bullet, with a thousands comma", tx(rows("tSM"), "#,##0", f"{len(SM):,}"), "text"),
          I("FY2025 sales for the bullet, as ₦ and millions to 1 decimal",
            E(f'"₦"&TEXT({s_(2025).f}/1000000,"0.0")&"m"', f"₦{B25.Sales.sum() / 1e6:.1f}m"), "text"),
          I("loss-making products for the bullet", tx(cnt("tSKU", ("Profit_2025", "<", 0)), "0", str(int((F.SKU.Profit_2025 < 0).sum()))), "text"),
          I("the cohort size for the bullet", tx(rows("tStudents"), "#,##0", f"{len(CV):,}"), "text"),
          I("true SuperMart Online revenue for the bullet, in ₦ billions to 2 decimals",
            E('"₦"&TEXT(SUM(tOnline[total_price])/1000000000,"0.00")&"bn"', f"₦{ONL.total_price.sum() / 1e9:.2f}bn"), "text"),
          I("the margin decline in points for the bullet, 1 decimal", tx((m24 - m25) * 100, "0.0", f"{(m24.v - m25.v) * 100:.1f}"), "text"),
          I("admissions analysed for the bullet", tx(rows("tAdmissions"), "#,##0", f"{len(ADM):,}"), "text"),
          I("Mercyland billing for the bullet, in ₦ billions to 2 decimals",
            E('"₦"&TEXT(SUM(tAdmissions[bill_amount_ngn])/1000000000,"0.00")&"bn"', f"₦{ADM.bill_amount_ngn.sum() / 1e9:.2f}bn"), "text"),
          I("raw registry rows cleaned, for the bullet", tx(rows("tRegistry"), "#,##0", f"{len(RG):,}"), "text")]
    run(m, "Pull every CV number from a live cell", [
        "Bullet = action verb + method + scale + result. Each number must be defensible from your workbook.",
        "Scale: =TEXT(ROWS(tSM),\"#,##0\") gives 9,994 with the comma.",
        "Money: =\"₦\"&TEXT(sales/1000000,\"0.0\")&\"m\" gives ₦733.2m.",
        "If you cannot point at the cell, take the number out of the CV."], it)
    m.mc("Which bullet is strongest?", ["Diagnosed a 0.7-point margin decline with rate/mix analysis; flagged 271 loss-making SKUs",
                                        "Used Excel for analysis", "Found some problems", "Worked hard on data"], "A",
         "Verb + method + scale + result.")

    # ------------------------------------------------------------ P.8.6
    slide(m, "P.8.6")
    rr = lambda f, v, d=2: E(f"ROUND({f},{d})", round(float(v), d) if d else int(round(float(v))))  # noqa: E731
    cr = lambda a, b: float(np.corrcoef(a, b)[0, 1])  # noqa: E731
    it = [I("the correlation between lines and basket value, to 2 decimals",
            rr("CORREL(tBasket[Lines],tBasket[Basket_Value])", cr(BASK.Lines, BASK.Basket_Value)), "dec2"),
          I("the standard deviation of basket value, to the naira", rr("STDEV.S(tBasket[Basket_Value])", BASK.Basket_Value.std(), 0), N),
          I("the lower quartile of basket value", E("QUARTILE.INC(tBasket[Basket_Value],1)", float(np.percentile(BASK.Basket_Value, 25))), N),
          I("the upper quartile of basket value", E("QUARTILE.INC(tBasket[Basket_Value],3)", float(np.percentile(BASK.Basket_Value, 75))), N),
          I("the correlation between patient age and length of stay, to 2 decimals",
            rr("CORREL(tAdmissions[age],tAdmissions[los_days])", cr(ADM.age, ADM.los_days)), "dec2"),
          I("the correlation between length of stay and bill, to 2 decimals",
            rr("CORREL(tAdmissions[los_days],tAdmissions[bill_amount_ngn])", cr(ADM.los_days, ADM.bill_amount_ngn)), "dec2"),
          I("the extra bill per extra day of stay, the slope, to the naira",
            rr("SLOPE(tAdmissions[bill_amount_ngn],tAdmissions[los_days])", np.polyfit(ADM.los_days, ADM.bill_amount_ngn, 1)[0], 0), N),
          I("the standard deviation of length of stay, to 2 decimals", rr("STDEV.S(tAdmissions[los_days])", ADM.los_days.std()), "dec2"),
          I("the correlation between quantity and price online, to 2 decimals",
            rr("CORREL(tOnline[quantity],tOnline[total_price])", cr(ONL.quantity, ONL.total_price)), "dec2"),
          I("R² of bill on length of stay, to 2 decimals",
            rr("RSQ(tAdmissions[bill_amount_ngn],tAdmissions[los_days])", cr(ADM.los_days, ADM.bill_amount_ngn) ** 2), "dec2")]
    run(m, "Prove each tool line on your CV with one live result", [
        "List only what you can demonstrate. For 'Statistics', show it: a correlation, a spread, quartiles, a slope.",
        "=ROUND(CORREL(tBasket[Lines],tBasket[Basket_Value]),2) and =ROUND(STDEV.S(tBasket[Basket_Value]),0).",
        "Explain each result in one plain sentence; that is the interview test.",
        "For AI: say you used it for drafts and checked every output against control totals."], it)
    m.tf("Listing Python on your CV is fine if you watched a tutorial once.", False, "List only tools you can demonstrate.")

    # ------------------------------------------------------------ P.8.7
    slide(m, "P.8.7")
    tl = fn("SUM", "tAdmissions", "los_days", int(ADM.los_days.sum()))
    it = [I(f"{w}'s share of all bed-days", sm1("tAdmissions", "los_days", ("ward", w)) / tl, "pct") for w in WARDS]
    it += [I(f"{w}'s share of admissions", cnt("tAdmissions", ("ward", w)) / rows("tAdmissions"), "pct") for w in WARDS]
    run(m, "Find the one striking, anonymised number for a post", [
        "A post points people at your portfolio; it needs one striking number from anonymised training data.",
        "Bed-day share of a ward = its total los_days ÷ all los_days: SUMIF ÷ SUM.",
        "Compare with its share of admissions: a big gap is the story.",
        "Never post row-level data or anything that identifies a patient."], it)
    m.tf("A post may include a screenshot of the admissions table if names are not visible.", False,
         "Publish totals only: row-level data stays private even without names.")
    m.mc("Mahogany Ward has a much larger share of bed-days than of admissions. The post's message is ...",
         ["its patients stay much longer", "it admits the most patients", "it has the most beds", "nothing"], "A",
         "More bed-days per admission = longer stays.")

    # ------------------------------------------------------------ P.8.8
    slide(m, "P.8.8")
    it = [I(f"raw rows minus clean students in {f}", cnt("tRegistry", ("Faculty", f)) - cnts("tStudents", ("Faculty", f))) for f in FACS]
    it += [I(f"Department cells spelled {v}", cnt("tRegistry", ("Department", v))) for v in ("Micro-biology", "Computer Sci.", "Elect. Engineering")]
    it += [I("Matric_No cells with a trailing space", cnt("tRegistry", ("Matric_No", "* "))),
           I("Home_Internet cells coded N", cnt("tRegistry", ("Home_Internet", "N")))]
    run(m, "Have specifics ready for 'what was hardest?'", [
        "Answer with specifics from your work: 5,885 rows, 45 double registrations, 25 padded IDs.",
        "Where did the duplicates sit? Raw rows minus clean rows, faculty by faculty.",
        "=COUNTIF(tRegistry[Faculty],\"Science\")-COUNTIFS(tStudents[Faculty],\"Science\").",
        "Rehearse 'walk me through it' in 60 seconds: question, KPI cards, one chart, recommendation."], it)
    m.pick("'How did you verify it?' The best answer is ...", ["Seven reconciliation tests: all PASS with ₦0 difference",
                                                              "I checked it carefully", "The formulas looked right"],
           "Seven reconciliation tests: all PASS with ₦0 difference", "Specifics from your work.")

    # ------------------------------------------------------------ P.8.9
    slide(m, "P.8.9")
    it = [I("FY2023 sales", s_(2023), N),
          I("FY2023 margin", marg(2023), "pct"),
          I("FY2022 sales", s_(2022), N),
          I("FY2022 margin", marg(2022), "pct"),
          I("sales growth FY2024 vs FY2023", s_(2024) / s_(2023) - 1, "pct"),
          I("sales growth FY2023 vs FY2022", s_(2023) / s_(2022) - 1, "pct"),
          I("FY2023 profit", p_(2023), N),
          I("FY2022 profit", p_(2022), N),
          I("FY2023 sales-weighted discount depth", depth(2023), "pct"),
          I("FY2022 sales-weighted discount depth", depth(2022), "pct")]
    run(m, "Refresh the numbers when you revisit a project", [
        "Twice a year, reopen each project and refresh its numbers and links.",
        "Add the longer view a reviewer will ask about: FY2022 and FY2023 alongside FY2024 and FY2025.",
        "Same formulas, different year: =SUMIFS(tSM[Sales],tSM[Year],2023).",
        "Retire any project you would no longer defend."], it)
    m.mc("Adding about one project a quarter signals to a recruiter that ...", ["you keep learning", "you are unfocused",
                                                                                "you change jobs often", "nothing"], "A",
         "A maintained portfolio shows continuing growth.")


def m59(m, k):
    # ------------------------------------------------------------ P.9.1
    slide(m, "P.9.1")
    it = [I("Delivered online transactions", cnt("tOnline", ("order_status", "Delivered"))),
          I("revenue from Delivered transactions", sm1("tOnline", "total_price", ("order_status", "Delivered")).rnd(0), N),
          I("Completed transactions", cnt("tOnline", ("order_status", "Completed"))),
          I("Cancelled transactions", cnt("tOnline", ("order_status", "Cancelled"))),
          I("Returned transactions", cnt("tOnline", ("order_status", "Returned"))),
          I("the share of transactions returned", cnts("tOnline", ("order_status", "Returned")) / rows("tOnline"), "pct"),
          I("the average Delivered transaction value", av("tOnline", "total_price", ("order_status", "Delivered")), N),
          I("revenue from Completed transactions", sm1("tOnline", "total_price", ("order_status", "Completed")).rnd(0), N),
          I("the largest single transaction", fn("MAX", "tOnline", "total_price", float(ONL.total_price.max())), N),
          I("transactions paid by Paystack", cnt("tOnline", ("payment_method", "Paystack")))]
    run(m, "Drill the live-Excel-test basics against the clock", [
        "Live Excel tests reward speed on the basics: COUNTIF, SUMIF, AVERAGEIFS on a new table.",
        "Status counts: =COUNTIF(tOnline[order_status],\"Delivered\").",
        "Revenue: =ROUND(SUMIF(tOnline[order_status],\"Delivered\",tOnline[total_price]),0).",
        "Time yourself: ten answers in ten minutes is a good target."], it)
    m.pick("Which interview format tests end-to-end analysis?", ["Take-home case", "SQL screen", "Behavioural"], "Take-home case",
           "The capstones are your practice for it.")

    # ------------------------------------------------------------ P.9.2
    slide(m, "P.9.2")
    sm25 = B25.groupby("Store_ID").agg(S=("Sales", "sum"), P=("Profit", "sum"))
    stm = STO[["Store_ID", "Store_Name", "Zone"]].copy()
    stm["Margin_2025"] = [float(sm25.P[s] / sm25.S[s]) for s in stm.Store_ID]
    m.table(stm[["Store_ID", "Store_Name", "Zone"]], "tStoreM", "SuperMart FY2025 margin by store",
            calc={"Margin_2025": ("=SUMIFS(tSM[Profit],tSM[Year],2025,tSM[Store_ID],[@Store_ID])/SUMIFS(tSM[Sales],tSM[Year],2025,tSM[Store_ID],[@Store_ID])",
                                  "pct", list(stm.Margin_2025))},
            label="tStoreM: the PivotTable 'Store × Margin' rebuilt as a live table, ready to sort")
    TB["tStoreM"] = stm
    best = stm.loc[stm.Margin_2025.idxmax()]
    worst = stm.loc[stm.Margin_2025.idxmin()]
    it = [I("FY2025 South-South sales", s_(2025, ("Zone", "South-South")), N),
          I("the share of FY2025 lines at 40%+ discount",
            E('COUNTIFS(tSM[Year],2025,tSM[Discount],">=0.4")/COUNTIFS(tSM[Year],2025)', float((B25.Discount >= 0.4).mean())), "pct"),
          I("FY2025 South-West sales", s_(2025, ("Zone", "South-West")), N),
          I("FY2025 North-Central sales", s_(2025, ("Zone", "North-Central")), N),
          I("FY2025 South-East sales", s_(2025, ("Zone", "South-East")), N),
          I("the highest-margin store", E("INDEX(tStoreM[Store_Name],MATCH(MAX(tStoreM[Margin_2025]),tStoreM[Margin_2025],0))", best.Store_Name), "text"),
          I("its margin", E("MAX(tStoreM[Margin_2025])", float(best.Margin_2025)), "pct"),
          I("the lowest-margin store", E("INDEX(tStoreM[Store_Name],MATCH(MIN(tStoreM[Margin_2025]),tStoreM[Margin_2025],0))", worst.Store_Name), "text"),
          I("stores with a negative FY2025 margin", cnt("tStoreM", ("Margin_2025", "<", 0))),
          I("the second-highest store margin", E("LARGE(tStoreM[Margin_2025],2)", float(stm.Margin_2025.nlargest(2).iloc[1])), "pct")]
    run(m, "Do the live test: clean, summarise, answer, explain", [
        "Question 1: FY2025 South-South sales, =SUMIFS(tSM[Sales],tSM[Year],2025,tSM[Zone],\"South-South\").",
        "Question 2: highest-margin store. Build Store × Margin (tStoreM above), then INDEX/MATCH on the MAX.",
        "Question 3: the share of lines at 40%+ discount, COUNTIFS ÷ COUNTIFS.",
        "Explain one number out loud: what it is, how it was built, and how you checked it."], it)
    m.mc("In a live test you are asked to 'explain one number'. You should say ...",
         ["what it measures, how you built it and how you checked it", "only the number", "that Excel calculated it",
          "nothing; numbers speak for themselves"], "A", "Definition, method, check.")

    # ------------------------------------------------------------ P.9.3
    slide(m, "P.9.3")
    net = ONL[ONL.order_status.isin(["Delivered", "Completed"])]
    br = net.groupby("brand_name").total_price.agg(["count", "sum"]).sort_values("sum", ascending=False)

    def orders(b):
        return E(f'COUNTIFS(tOnline[brand_name],"{b}",tOnline[order_status],"Delivered")+COUNTIFS(tOnline[brand_name],"{b}",tOnline[order_status],"Completed")',
                 int(br.loc[b, "count"]), False)

    def rev(b):
        return E(f'ROUND(SUMIFS(tOnline[total_price],tOnline[brand_name],"{b}",tOnline[order_status],"Delivered")'
                 f'+SUMIFS(tOnline[total_price],tOnline[brand_name],"{b}",tOnline[order_status],"Completed"),0)', int(round(br.loc[b, "sum"])))

    top = list(br.index[:6])
    it = [I(f"{top[0]} net orders, Delivered plus Completed", orders(top[0])), I(f"{top[0]} net revenue", rev(top[0]), N)]
    for b in top[1:]:
        it += [I(f"{b} net orders", orders(b)), I(f"{b} net revenue", rev(b), N)]
    run(m, "Check the SQL screen's result in Excel", [
        "The query joins transactions to products (many-to-one) and keeps Delivered and Completed orders.",
        "Excel check for one brand: COUNTIFS for Delivered + COUNTIFS for Completed gives its orders.",
        "Revenue: the same two conditions in SUMIFS on tOnline[total_price], added.",
        "If Excel and SQL disagree, suspect the join (a many-to-many join multiplies rows)."], it, n=9)
    m.mc("Before writing a JOIN in a SQL screen, you should first state ...", ["the cardinality of the join", "the font",
                                                                              "the number of columns", "the database size"], "A",
         "Many-to-one joins keep row counts; many-to-many joins multiply them.")

    # ------------------------------------------------------------ P.9.4
    slide(m, "P.9.4")
    la = RG.Lecture_Attendance_Pct
    num = pd.to_numeric(la.where(la.map(lambda v: not isinstance(v, str))), errors="coerce")
    it = [I("numeric attendance values in the raw export", E("COUNT(tRegistry[Lecture_Attendance_Pct])", int(num.notna().sum()))),
          I("attendance values stored as text: filled cells minus numbers",
            E("COUNTA(tRegistry[Lecture_Attendance_Pct])-COUNT(tRegistry[Lecture_Attendance_Pct])", int(la.notna().sum() - num.notna().sum()), False)),
          I("the highest raw final score", fn("MAX", "tRegistry", "Final_Score", int(RG.Final_Score.max()))),
          I("the lowest raw final score", fn("MIN", "tRegistry", "Final_Score", int(RG.Final_Score.min()))),
          I("the average raw final score, to 1 decimal", fn("AVERAGE", "tRegistry", "Final_Score", float(RG.Final_Score.astype(float).mean())).rnd(1), "dec2"),
          I("missing Lecturer_Rating cells", E("COUNTBLANK(tRegistry[Lecturer_Rating])", int(RG.Lecturer_Rating.isna().sum()))),
          I("raw rows at level 100", cnt("tRegistry", ("Level", 100))),
          I("the highest numeric attendance value", fn("MAX", "tRegistry", "Lecture_Attendance_Pct", float(num.max()))),
          I("filled Gender cells", E("COUNTA(tRegistry[Gender])", int(RG.Gender.notna().sum()))),
          I("the average clean final score, to 1 decimal, to compare", fn("AVERAGE", "tStudents", "Final_Score", float(CV.Final_Score.mean())).rnd(1), "dec2")]
    run(m, "Profile a new dataset before deciding anything", [
        "'How do you approach a new dataset?' Understand the question, profile, check quality, then decide.",
        "Profile with COUNT vs COUNTA: =COUNTA(column)-COUNT(column) reveals numbers stored as text.",
        "MIN and MAX reveal impossible values (a score above 100); COUNTBLANK reveals gaps.",
        "Write the decision next to each finding (TRIM, de-duplicate, cap at 100)."], it)
    m.mc("COUNTA minus COUNT on a numeric column is 292. This tells you ...", ["292 values are stored as text",
                                                                             "292 values are blank", "292 duplicates", "nothing"], "A",
         "COUNT counts numbers only; COUNTA counts every filled cell.")

    # ------------------------------------------------------------ P.9.5
    slide(m, "P.9.5")
    tot = fn("SUM", "tOnline", "total_price", float(ONL.total_price.sum()))
    it = [I("true SuperMart Online revenue, all transactions", tot.rnd(0), N),
          I("how many times too big the AI query's ₦7,191,095,600 was, to 1 decimal", (E(f"{F.BAD_TOT:.0f}", F.BAD_TOT) / tot).rnd(1), "dec2"),
          I("how many times too many rows the AI query returned, 56,725 vs the table, to 1 decimal", (E(f"{F.BAD_N}", F.BAD_N) / rows("tOnline")).rnd(1), "dec2"),
          I("the inflated revenue minus the true revenue", (E(f"{F.BAD_TOT:.0f}", F.BAD_TOT) - tot).rnd(0), N),
          I("net revenue, Delivered plus Completed",
            E('ROUND(SUMIFS(tOnline[total_price],tOnline[order_status],"Delivered")+SUMIFS(tOnline[total_price],tOnline[order_status],"Completed"),0)',
                            int(round(float(net.total_price.sum())))), N),
          I("revenue from Returned transactions", sm1("tOnline", "total_price", ("order_status", "Returned")).rnd(0), N),
          I("revenue from Cancelled transactions", sm1("tOnline", "total_price", ("order_status", "Cancelled")).rnd(0), N),
          I("the share of revenue that is net", E('SUMIFS(tOnline[total_price],tOnline[order_status],"Delivered")/SUM(tOnline[total_price])',
                                                    float(ONL[ONL.order_status == "Delivered"].total_price.sum() / ONL.total_price.sum())), "pct")]
    it[-1] = ("the share of all revenue that comes from Delivered transactions",) + it[-1][1:]
    run(m, "Rebuild the numbers in your STAR story", [
        "Situation: an AI-written query returned ₦7.19bn and 56,725 rows from an 11,000-row table.",
        "Task/Action: compare with a control total, =SUM(tOnline[total_price]), and with =ROWS(tOnline).",
        "Measure how wrong it was: inflated ÷ true, rows returned ÷ rows in the table.",
        "Result: the correct figure was published and a control-total check was added to every SQL deliverable."], it, n=6)
    m.mc("Which part of the STAR answer should take the most time?", ["Action", "Situation", "Task", "None"], "A",
         "Interviewers want to hear what you did.")
    m.pick("In STAR, 'checked the result against the ledger' belongs to ...", ["Situation", "Action", "Result"], "Action",
           "Action is what you did.")

    # ------------------------------------------------------------ P.9.6
    slide(m, "P.9.6")
    subs = ["Phones", "Chairs", "Binders", "Storage", "Copiers", "Tables", "Accessories", "Machines", "Appliances", "Bookcases"]
    it = []
    for sc in subs:
        it.append(I(f"the FY2025 margin of the {sc} sub-category", marg(2025, ("Sub_Category", sc)), "pct"))
    run(m, "Rebuild Capstone 1's measures as a first Power BI project", [
        "In Power BI each of these becomes a DAX measure; in Excel it is SUMIFS ÷ SUMIFS.",
        "Margin by sub-category: SUMIFS of profit ÷ SUMIFS of sales, with tSM[Sub_Category],\"Phones\".",
        "Write down the Excel answer first; your Power BI measure must give the same number.",
        "Power Query, the star schema and slicer thinking transfer directly."], it)
    m.tf("Power Query skills from Excel transfer directly to Power BI.", True, "The same engine and M language.")

    # ------------------------------------------------------------ P.9.7
    slide(m, "P.9.7")
    pm = ["Paystack", "Flutterwave", "Bank Transfer", "Cash on Delivery", "USSD", "Card"]
    dl = ("order_status", "Delivered")
    it = [I("Paystack orders, Delivered only", cnt("tOnline", ("payment_method", "Paystack"), dl)),
          I("Paystack revenue, Delivered only", sm("tOnline", "total_price", ("payment_method", "Paystack"), dl).rnd(0), N)]
    for p in pm[1:]:
        it += [I(f"{p} orders, Delivered only", cnt("tOnline", ("payment_method", p), dl)),
               I(f"{p} revenue, Delivered only", sm("tOnline", "total_price", ("payment_method", p), dl).rnd(0), N)]
    run(m, "Reproduce the GROUP BY query in Excel", [
        "The query groups Delivered transactions by payment_method and returns orders and revenue.",
        "One row of the result: =COUNTIFS(tOnline[payment_method],\"Paystack\",tOnline[order_status],\"Delivered\").",
        "Revenue: the same conditions in SUMIFS on tOnline[total_price], rounded to the naira.",
        "Next steps for SQL: CTEs, window functions and indexes, then PostgreSQL."], it, n=9)
    m.mc("Which comes after SELECT and JOIN on the SQL roadmap?", ["CTEs and window functions", "Pie charts", "Macros",
                                                                  "Conditional formatting"], "A", "Then indexes and a server database.")

    # ------------------------------------------------------------ P.9.8
    slide(m, "P.9.8")
    RR = RET.reset_index(drop=True)
    locs = [i for i, v in enumerate(RR.Store_Location) if isinstance(v, str)]
    pick = []
    seen = set()
    for i in locs:
        v = RR.Store_Location[i]
        if v not in seen:
            seen.add(v)
            pick.append(i)
        if len(pick) == 5:
            break
    city = lambda i: E(f'LEFT(INDEX(tReturns[Store_Location],{i + 1}),FIND(",",INDEX(tReturns[Store_Location],{i + 1}))-1)',
                       RR.Store_Location[i].split(",")[0])  # noqa: E731
    it = [I(f"the city from Store_Location in row {pick[0] + 1}", city(pick[0]), "text"),
          I("Customer_Name cells with a trailing space", cnt("tReturns", ("Customer_Name", "* ")))]
    it += [I(f"the city from Store_Location in row {i + 1}", city(i), "text") for i in pick[1:]]
    it += [I("Quantity cells left blank in the raw returns", E("COUNTBLANK(tReturns[Quantity])", int(RR.Quantity.isna().sum()))),
           I("filled Store_Location cells", E("COUNTA(tReturns[Store_Location])", len(locs))),
           I("Customer_Name cells with a leading space", cnt("tReturns", ("Customer_Name", " *")))]
    run(m, "Re-create cleaning steps you will later write in pandas", [
        "A first Python project re-creates the SuperMart cleaning log from the dirty CSV.",
        "Split a combined column: the city is everything before the comma, =LEFT(x,FIND(\",\",x)-1); in pandas, str.split(',').",
        "Count padded names: =COUNTIF(tReturns[Customer_Name],\"* \"); in pandas, str.strip() fixes them.",
        "Your pandas counts must match these Excel counts: the same control-total habit."], it)
    m.mc("A good first Python project is ...", ["re-creating the SuperMart cleaning log from the dirty CSV",
                                                "building a neural network", "rewriting Excel", "a mobile app"], "A",
         "Small, real and checkable against numbers you already know.")
