"""Edition 4 · Week 4 · Modules 4.7 (storytelling), 4.8 (report writing), 4.9 (presentations) and 4.10 (auditing).

Every mini-section: the slide's content, a PRACTICAL that builds the numbers behind the story / report / slide live from the
data, two worked rows, then YOUR TURN questions that repeat the practical with one thing changed.
"""
from __future__ import annotations

import pandas as pd

from v4w4k import AUD, C23, D25, H, LOS, N, ST, ZONES, run, slide

CATS = ["Office Supplies", "Furniture", "Technology"]
DEPTS = ["Internal Medicine", "Obstetrics & Gynaecology", "Surgery", "Paediatrics", "Cardiology"]
ROUTES = ["Emergency", "Urgent", "Elective"]
HMOS = ["NHIA (National Health Insurance)", "Avon HMO", "Clearline HMO", "Total Health Trust", "Hallmark HMO"]
CHANNELS = ["Online Travel Agent", "Walk-in / Travel Agent", "Corporate", "Complimentary", "Airline Crew"]
ROOMS = ["Standard", "Deluxe", "Standard Twin", "Executive", "Business", "Family Suite", "Presidential Suite"]

# ---------------------------------------------------------------- the 12-store story table (tStory, 4.7)
STO = ST[["Store_Name", "Zone", "Annual_Target_2025"]].rename(columns={"Annual_Target_2025": "Target"}).reset_index(drop=True)
_g = D25.groupby("Store_Name").agg(S=("Sales", "sum"), P=("Profit", "sum")).reindex(STO.Store_Name)
STO["Sales"] = _g.S.values.astype(float)
STO["Profit"] = _g.P.values.astype(float)
STO["Att"] = STO.Sales / STO.Target
STO["Gap"] = STO.Sales - STO.Target
TOT = float(D25.Sales.sum())
ZN = D25.groupby("Zone").Sales.sum()


def zs(z, c="Sales"):
    return f'SUMIFS(tDash25[{c}],tDash25[Zone],"{z}")'


def at(name, col):
    return f'INDEX(tStory[{col}],MATCH("{name}",tStory[Store_Name],0))'


def nm(v):
    return f"{v / 1e6:,.1f}m"


# ======================================================================================================== 4.7
def m47(m, k):
    from v4w4k import MON
    y24 = float(MON[MON.Year == 2024].Sales.sum())
    grow = TOT / y24 - 1
    S = STO
    srt = S.sort_values("Gap")

    slide(m, "4.7.1")
    m.table(S[["Store_Name", "Zone", "Target"]], "tStory", "SuperMart FY2025 store results (live from tDash25 and tStoreBench)",
            fmts={"Target": N},
            calc={"Sales": ("=SUMIFS(tDash25[Sales],tDash25[Store_Name],[@Store_Name])", N, list(S.Sales)),
                  "Profit": ("=SUMIFS(tDash25[Profit],tDash25[Store_Name],[@Store_Name])", N, list(S.Profit)),
                  "Attainment": ("=[@Sales]/[@Target]", "pct", list(S.Att)),
                  "Gap": ("=[@Sales]-[@Target]", N, list(S.Gap))},
            label="tStory: one row per store. Sales and Profit are SUMIFS on tDash25; Attainment = Sales ÷ Target; "
                  "Gap = Sales − Target. Every number in this module's story comes from here")
    it = [("total FY2025 sales of the 12 stores (from tStory)", "=SUM(tStory[Sales])", TOT, N),
          ("FY2025 sales in the South-West zone", "=" + zs("South-West"), float(ZN["South-West"]), N)]
    it += [(f"FY2025 sales in the {z} zone", "=" + zs(z), float(ZN[z]), N) for z in ZONES[1:]]
    it += [(f"FY2025 sales of {c}", f'=SUMIFS(tDash25[Sales],tDash25[Category],"{c}")',
            float(D25[D25.Category == c].Sales.sum()), N) for c in CATS]
    it += [("total FY2025 profit of the 12 stores", "=SUM(tStory[Profit])", float(S.Profit.sum()), N)]
    it += [(f"FY2025 profit in the {z} zone", "=" + zs(z, "Profit"), float(D25[D25.Zone == z].Profit.sum()), N) for z in ZONES]
    run(m, "Collect the facts before writing the story", [
        "A story is only as good as its numbers: build them first, each with a formula you can click.",
        "tStory (above) holds one row per store: Sales and Profit are SUMIFS on tDash25, so a corrected extract updates the story.",
        "Chain total: =SUM(tStory[Sales]). Zone total: =SUMIFS(tDash25[Sales],tDash25[Zone],\"South-West\").",
        "Write each fact in one sentence next to its number: 'South-West sold ₦250.1m.'"], it)
    m.mc("Which comes first when building a data story?", ["Checking the numbers with formulas", "Choosing the font",
                                                           "Writing the conclusion", "Picking chart colours"], "A",
         "Every claim must be checkable against the data.")
    m.tf("A good story may leave out numbers that do not support the point, as long as every number shown is correct.", True,
         "Selection is allowed; distortion is not. Omitted detail goes in the appendix.")

    slide(m, "4.7.2")
    it = [("Act 1, the situation: growth of FY2025 sales on 2024", "=SUM(tStory[Sales])/SUMIFS(tMonthly[Sales],tMonthly[Year],2024)-1",
           grow, "pct"),
          ("Act 2, the complication: how many stores missed target", '=COUNTIF(tStory[Attainment],"<1")', int((S.Att < 1).sum()), "int"),
          ("how many stores made a loss", '=COUNTIF(tStory[Profit],"<0")', int((S.Profit < 0).sum()), "int"),
          ("Act 3: the combined shortfall of the stores below target", '=SUMIF(tStory[Gap],"<0")', float(S.Gap[S.Gap < 0].sum()), N),
          ("how many stores reached target", '=COUNTIF(tStory[Attainment],">=1")', int((S.Att >= 1).sum()), "int")]
    it += [(f"how many {z} stores missed target", f'=COUNTIFS(tStory[Zone],"{z}",tStory[Attainment],"<1")',
            int(((S.Zone == z) & (S.Att < 1)).sum()), "int") for z in ZONES]
    it += [(f"how many {z} stores made a loss", f'=COUNTIFS(tStory[Zone],"{z}",tStory[Profit],"<0")',
            int(((S.Zone == z) & (S.Profit < 0)).sum()), "int") for z in ZONES[:3]]
    run(m, "Find one number for each act", [
        "Act 1 (situation): the growth on last year. tMonthly holds the 2024 chain total: SUMIFS on Year = 2024.",
        "Act 2 (complication): COUNTIF on tStory[Attainment] below 1 counts the stores that missed target.",
        "Act 3 (resolution): the shortfall to recover = SUMIF of the negative gaps.",
        "Read the three numbers in order: that is the story in one breath."], it)
    m.pick("'7 of 12 stores missed target' belongs to which act?", ["Situation", "Complication", "Resolution"], "Complication",
           "It is the problem that changes the picture.")
    m.yn("A talk gives the growth figure and the store table but no recommendation. Does it have all three acts?", "No",
         "Act 3 (what to do) is missing.")

    slide(m, "4.7.3")
    mx, mn = S.Att.idxmax(), S.Att.idxmin()
    it = [("the growth figure rounded to a whole percent, for the headline",
           "=ROUND(SUM(tDash25[Sales])/SUMIFS(tMonthly[Sales],tMonthly[Year],2024)-1,2)", round(grow, 2), "pct"),
          ("the store with the largest gap to target", "=INDEX(tStory[Store_Name],MATCH(MIN(tStory[Gap]),tStory[Gap],0))",
           srt.Store_Name.iloc[0], "text"),
          ("the size of the largest gap", "=MIN(tStory[Gap])", float(srt.Gap.iloc[0]), N),
          ("the store with the highest attainment", "=INDEX(tStory[Store_Name],MATCH(MAX(tStory[Attainment]),tStory[Attainment],0))",
           S.Store_Name[mx], "text"),
          ("the store with the lowest attainment", "=INDEX(tStory[Store_Name],MATCH(MIN(tStory[Attainment]),tStory[Attainment],0))",
           S.Store_Name[mn], "text"),
          ("the store with the highest sales", "=INDEX(tStory[Store_Name],MATCH(MAX(tStory[Sales]),tStory[Sales],0))",
           S.Store_Name[S.Sales.idxmax()], "text"),
          ("the store with the lowest profit", "=INDEX(tStory[Store_Name],MATCH(MIN(tStory[Profit]),tStory[Profit],0))",
           S.Store_Name[S.Profit.idxmin()], "text"),
          ("the second-largest gap", "=SMALL(tStory[Gap],2)", float(srt.Gap.iloc[1]), N),
          ("the store with the second-largest gap", "=INDEX(tStory[Store_Name],MATCH(SMALL(tStory[Gap],2),tStory[Gap],0))",
           srt.Store_Name.iloc[1], "text"),
          ("the largest surplus over target", "=MAX(tStory[Gap])", float(srt.Gap.iloc[-1]), N),
          ("the store with the largest surplus", "=INDEX(tStory[Store_Name],MATCH(MAX(tStory[Gap]),tStory[Gap],0))",
           srt.Store_Name.iloc[-1], "text")]
    run(m, "Build the parts of the headline with formulas", [
        "The headline needs: the change (growth %), the size (₦733m), the problem (7 of 12) and the focus (the largest gap).",
        "Round the growth for the sentence: =ROUND(... ,2) gives 0.20, read as 20%.",
        "Name the focus store: =INDEX(tStory[Store_Name],MATCH(MIN(tStory[Gap]),tStory[Gap],0)).",
        "Put the parts together in one sentence of under 25 words."], it)
    m.mc("Which is the strongest headline?", ["FY2025 sales grew 20% to ₦733m, but 7 of 12 stores missed target",
                                              "FY2025 sales results", "Here are the store numbers", "Sales: see table"], "A",
         "It states the finding and its size.")
    m.open("Write the FY2025 headline in one sentence using the numbers you just built.",
           "FY2025 sales grew 20% to ₦733m, but 7 of 12 stores missed target; Abuja - Wuse has the largest gap (−₦8.6m).")

    slide(m, "4.7.4")
    it = [("the South-West share of the 12-store sales", '=SUMIFS(tStory[Sales],tStory[Zone],"South-West")/SUM(tStory[Sales])',
           float(S[S.Zone == "South-West"].Sales.sum() / TOT), "pct"),
          ("the combined loss of the loss-making stores", '=SUMIF(tStory[Profit],"<0")', float(S.Profit[S.Profit < 0].sum()), N)]
    it += [(f"the {z} share of the 12-store sales", f'=SUMIFS(tStory[Sales],tStory[Zone],"{z}")/SUM(tStory[Sales])',
            float(S[S.Zone == z].Sales.sum() / TOT), "pct") for z in ZONES[1:]]
    it += [(f"the {c} share of FY2025 sales", f'=SUMIFS(tDash25[Sales],tDash25[Category],"{c}")/SUM(tDash25[Sales])',
            float(D25[D25.Category == c].Sales.sum() / TOT), "pct") for c in CATS]
    it += [("the combined profit of the profitable stores", '=SUMIF(tStory[Profit],">0")', float(S.Profit[S.Profit > 0].sum()), N),
           ("the share of sales made by the two Abuja stores", '=SUMIFS(tStory[Sales],tStory[Store_Name],"Abuja*")/SUM(tStory[Sales])',
            float(S[S.Store_Name.str.startswith("Abuja")].Sales.sum() / TOT), "pct")]
    run(m, "Rank the supporting points by size", [
        "Supporting points back the headline. Work out each candidate, then keep the two or three biggest.",
        "Zone share: =SUMIFS(tStory[Sales],tStory[Zone],\"South-West\")/SUM(tStory[Sales]).",
        "Loss: =SUMIF(tStory[Profit],\"<0\") adds only the negative profits.",
        "The rest goes to the detail tier (appendix table)."], it)
    m.pick("Where does the full 12-row store table belong?", ["Headline", "Supporting point", "Detail / appendix"],
           "Detail / appendix", "The table is evidence for readers who want to check.")

    slide(m, "4.7.5")
    zatt = lambda z: float(S[S.Zone == z].Sales.sum() / S[S.Zone == z].Target.sum())  # noqa: E731
    q4 = lambda z, a, b: float(D25[(D25.Zone == z) & (D25.Order_Date >= a) & (D25.Order_Date <= b)].Sales.sum())  # noqa: E731
    QS = [("Q1", "2025,1,1", "2025,3,31"), ("Q2", "2025,4,1", "2025,6,30"), ("Q3", "2025,7,1", "2025,9,30"),
          ("Q4", "2025,10,1", "2025,12,31")]

    def qi(z, qn, a, b):
        ta, tb = (pd.Timestamp(*map(int, x.split(","))) for x in (a, b))
        return (f"{z} sales in {qn} 2025 (for the zone manager)",
                f'=SUMIFS(tDash25[Sales],tDash25[Zone],"{z}",tDash25[Order_Date],">="&DATE({a}),tDash25[Order_Date],"<="&DATE({b}))',
                q4(z, ta, tb), N)
    it = [("the South-West attainment (zone sales ÷ zone target), for its zone manager",
           '=SUMIFS(tStory[Sales],tStory[Zone],"South-West")/SUMIFS(tStory[Target],tStory[Zone],"South-West")', zatt("South-West"), "pct"),
          ("the reconciliation for finance: tStory sales minus the ledger total", "=SUM(tStory[Sales])-SUM(tDash25[Sales])", 0, N)]
    it += [(f"the {z} attainment, for its zone manager",
            f'=SUMIFS(tStory[Sales],tStory[Zone],"{z}")/SUMIFS(tStory[Target],tStory[Zone],"{z}")', zatt(z), "pct") for z in ZONES[1:]]
    it += [qi("South-West", *QS[3]), qi("North-Central", *QS[3]), qi("South-South", *QS[0]), qi("South-East", *QS[1])]
    it += [("the number of ledger lines behind the totals, for finance", "=ROWS(tDash25)", len(D25), "int")]
    run(m, "Pick the numbers each audience needs", [
        "Board: the headline and three numbers. Zone managers: their own zone. Finance: proof the totals tie to the ledger.",
        "Zone attainment = SUMIFS of zone sales ÷ SUMIFS of zone targets (both from tStory).",
        "Zone manager by quarter: SUMIFS on Zone plus two date conditions (>= first day, <= last day).",
        "Finance check: SUM(tStory[Sales]) − SUM(tDash25[Sales]) must be 0."], it)
    m.pick("The finance team needs ...", ["a reconciliation to the ledger", "one slide with the headline", "a story about one store"],
           "a reconciliation to the ledger", "Finance must prove the numbers tie.")

    slide(m, "4.7.6")
    wc = lambda s: len(s.split())  # noqa: E731
    W = 'LEN(TRIM("{s}"))-LEN(SUBSTITUTE(TRIM("{s}")," ",""))+1'
    t1 = "7 of 12 stores missed target; Abuja is furthest behind"
    t2 = "Store attainment FY2025"
    t3 = "South-West brings one third of chain sales"
    t4 = "Five stores lost money in FY2025, led by Abuja - Wuse"
    t5 = "Sales grew a fifth while most stores missed their plan"
    pct0 = lambda v: f"{v * 100:.0f}%"  # noqa: E731
    it = [("a live finding title built from tStory", '=COUNTIF(tStory[Attainment],"<1")&" of 12 stores missed target"',
           f"{int((S.Att < 1).sum())} of 12 stores missed target", "text"),
          ("the number of words in the title '" + t1 + "'", "=" + W.format(s=t1), wc(t1), "int"),
          ("a live title naming the best store and its attainment",
           '="Best store: "&INDEX(tStory[Store_Name],MATCH(MAX(tStory[Attainment]),tStory[Attainment],0))&" at "&'
           'TEXT(MAX(tStory[Attainment]),"0%")', f"Best store: {S.Store_Name[mx]} at {pct0(S.Att[mx])}", "text"),
          ("a live title naming the weakest store and its attainment",
           '="Weakest store: "&INDEX(tStory[Store_Name],MATCH(MIN(tStory[Attainment]),tStory[Attainment],0))&" at "&'
           'TEXT(MIN(tStory[Attainment]),"0%")', f"Weakest store: {S.Store_Name[mn]} at {pct0(S.Att[mn])}", "text"),
          ("a live title counting the loss-making stores", '=COUNTIF(tStory[Profit],"<0")&" stores made a loss in FY2025"',
           f"{int((S.Profit < 0).sum())} stores made a loss in FY2025", "text"),
          ("a live title counting the stores on target", '=COUNTIF(tStory[Attainment],">=1")&" of 12 stores reached target"',
           f"{int((S.Att >= 1).sum())} of 12 stores reached target", "text"),
          ("a live growth title", '="Sales grew "&TEXT(SUM(tStory[Sales])/SUMIFS(tMonthly[Sales],tMonthly[Year],2024)-1,"0%")&" in FY2025"',
           f"Sales grew {pct0(grow)} in FY2025", "text"),
          ("the number of words in the label title '" + t2 + "'", "=" + W.format(s=t2), wc(t2), "int"),
          ("the number of words in the title '" + t3 + "'", "=" + W.format(s=t3), wc(t3), "int"),
          ("the number of words in the title '" + t4 + "'", "=" + W.format(s=t4), wc(t4), "int"),
          ("the number of words in the title '" + t5 + "'", "=" + W.format(s=t5), wc(t5), "int")]
    run(m, "Write finding titles that update themselves", [
        "A finding title is a sentence. Build it with & so it changes when the data changes: "
        "=COUNTIF(tStory[Attainment],\"<1\")&\" of 12 stores missed target\".",
        "Format numbers inside the sentence with the text function and \"0%\" (for example 112%).",
        "Check the length: words = LEN(TRIM(title)) − LEN(SUBSTITUTE(TRIM(title),\" \",\"\")) + 1. Aim for 12 or fewer.",
        "Link the chart title to the cell: click the title, type = in the formula bar, click the cell, Enter."], it)
    m.mc("Which is a finding title?", ["7 of 12 stores missed target", "Store attainment", "Chart 3", "FY2025 data"], "A",
         "It states what the chart shows.")

    slide(m, "4.7.7")
    tb = m.tables["tStory"]
    m.chart("column", [{"name": "Attainment", "categories": tb.ref("Store_Name"), "values": tb.ref("Attainment"), "gap": 60,
                        "points": [{"fill": {"color": "#B23A48" if a < 1 else "#9AA5B1"}} for a in S.Att]}],
            "7 of 12 stores missed target (red); Owerri and Abuja - Wuse are furthest behind", "", "Attainment", rows=16,
            size=(720, 300), legend=False, y_fmt="0%")
    order = ["Abuja - Wuse"] + [s for s in S.Store_Name if s != "Abuja - Wuse"]
    it = [("the callout value: Abuja - Wuse attainment", "=" + at("Abuja - Wuse", "Attainment"),
           float(S.set_index("Store_Name").Att["Abuja - Wuse"]), "pct"),
          ("how many bars get a data label if only stores below 90% are labelled", '=COUNTIF(tStory[Attainment],"<0.9")',
           int((S.Att < 0.9).sum()), "int")]
    it += [(f"the bar label of {s}: its attainment", "=" + at(s, "Attainment"), float(S.set_index("Store_Name").Att[s]), "pct")
           for s in order[1:]]
    it += [("how many bars sit between 90% and 100%", '=COUNTIFS(tStory[Attainment],">=0.9",tStory[Attainment],"<1")',
            int(((S.Att >= 0.9) & (S.Att < 1)).sum()), "int")]
    run(m, "Annotate the attainment chart", [
        "The chart above colours each bar by a rule: red below 100% of target, grey otherwise (Format Data Point › Fill, one bar at a time).",
        "Add a target line at 100%: a second series of 1s changed to a line (Change Series Chart Type).",
        "Label only the bars that matter. The callout value comes from tStory with INDEX and MATCH.",
        "Count how many labels you would add before you add them: fewer is clearer."], it, n=9)
    m.tf("Adding data labels to every bar always makes a chart clearer.", False, "Label only what supports the point.")

    slide(m, "4.7.8")
    zv = {z: float(ZN[z]) for z in ZONES}
    r2 = lambda v: round(v, 2)  # noqa: E731
    it = [("the visible South-West bar when the axis starts at ₦120m", f"={zs('South-West')}-120000000", zv["South-West"] - 120e6, N),
          ("how many times taller South-West looks than South-East with the axis at ₦120m",
           f"=ROUND(({zs('South-West')}-120000000)/({zs('South-East')}-120000000),2)",
           r2((zv["South-West"] - 120e6) / (zv["South-East"] - 120e6)), "dec2"),
          ("the true ratio of South-West to South-East sales", f"=ROUND({zs('South-West')}/{zs('South-East')},2)",
           r2(zv["South-West"] / zv["South-East"]), "dec2")]
    it += [(f"the visible {z} bar when the axis starts at ₦120m", f"={zs(z)}-120000000", zv[z] - 120e6, N) for z in ZONES[1:]]
    it += [("how many times taller South-West looks than North-Central with the axis at ₦120m",
            f"=ROUND(({zs('South-West')}-120000000)/({zs('North-Central')}-120000000),2)",
            r2((zv["South-West"] - 120e6) / (zv["North-Central"] - 120e6)), "dec2"),
           ("the true ratio of South-West to North-Central sales", f"=ROUND({zs('South-West')}/{zs('North-Central')},2)",
            r2(zv["South-West"] / zv["North-Central"]), "dec2"),
           ("how many times taller South-West looks than South-East with the axis at ₦100m",
            f"=ROUND(({zs('South-West')}-100000000)/({zs('South-East')}-100000000),2)",
            r2((zv["South-West"] - 100e6) / (zv["South-East"] - 100e6)), "dec2"),
           ("the true ratio of South-South to South-East sales", f"=ROUND({zs('South-South')}/{zs('South-East')},2)",
            r2(zv["South-South"] / zv["South-East"]), "dec2")]
    run(m, "Measure how much a cut axis distorts the chart", [
        "A bar's visible height = value − where the axis starts. With the axis at ₦120m, South-West shows only ₦130.1m of bar.",
        "Apparent ratio = visible bar A ÷ visible bar B. True ratio = value A ÷ value B.",
        "If the two ratios differ a lot, the chart misleads: start bar charts at zero (Format Axis › Minimum = 0).",
        "Repeat for other zones and other axis starts."], it, n=9)
    m.yn("A bar chart's axis starts at ₦120m and South-East looks tiny next to South-West. Is the chart honest?", "No",
         "Bars must start at zero; the true ratio is about 2 to 1.")

    slide(m, "4.7.9")
    bel = S[S.Att < 1]
    it = [("the South-West shortfall (negative gaps only)", '=SUMIFS(tStory[Gap],tStory[Zone],"South-West",tStory[Gap],"<0")',
           float(S[(S.Zone == "South-West") & (S.Gap < 0)].Gap.sum()), N),
          ("the profit of the stores below target", '=SUMIFS(tStory[Profit],tStory[Attainment],"<1")', float(bel.Profit.sum()), N)]
    it += [(f"the {z} shortfall (negative gaps only)", f'=SUMIFS(tStory[Gap],tStory[Zone],"{z}",tStory[Gap],"<0")',
            float(S[(S.Zone == z) & (S.Gap < 0)].Gap.sum()), N) for z in ZONES[1:]]
    it += [("the combined surplus of the stores above target", '=SUMIF(tStory[Gap],">0")', float(S.Gap[S.Gap > 0].sum()), N),
           ("the sales of the stores below target", '=SUMIF(tStory[Attainment],"<1",tStory[Sales])', float(bel.Sales.sum()), N),
           ("the share of chain sales made by the stores below target",
            '=SUMIF(tStory[Attainment],"<1",tStory[Sales])/SUM(tStory[Sales])', float(bel.Sales.sum() / TOT), "pct"),
           ("the average attainment of the stores below target", '=AVERAGEIFS(tStory[Attainment],tStory[Attainment],"<1")', float(bel.Att.mean()), "pct"),
           ("the net gap of the whole chain (all gaps added)", "=SUM(tStory[Gap])", float(S.Gap.sum()), N)]
    run(m, "Write the four paragraphs with live numbers", [
        "Paragraph 1 headline, 2 evidence, 3 implication, 4 the ask.",
        "Implication numbers come from conditional sums on tStory: SUMIFS(tStory[Gap],tStory[Zone],\"South-West\",tStory[Gap],\"<0\").",
        "Every number in the text must appear in a table or chart the reader can check.",
        "Keep paragraphs to two or three sentences."], it, n=9)
    m.open("Write paragraph 3 (the implication) of the FY2025 summary in two sentences, using numbers from tStory.",
           "The 7 stores below target fell ₦34.9m short of plan between them. The largest shortfall is in the North-Central and "
           "South-East zones, where Abuja - Wuse and Owerri are furthest behind.")


# ======================================================================================================== 4.8
def m48(m, k):
    L = LOS
    n = len(L)
    yes = L.Readmitted_30d == "Yes"
    occ = C23.Occupancy_Pct

    slide(m, "4.8.1")
    it = [("the number of admissions for the method section", "=ROWS(tLOS)", n, "int"),
          ("the number of census days", "=ROWS(tCensus23)", len(C23), "int")]
    it += [(f"admissions through the {r} route", f'=COUNTIF(tLOS[Admission_Route],"{r}")', int((L.Admission_Route == r).sum()), "int")
           for r in ROUTES]
    it += [(f"admissions paid by {h.split(' (')[0]}", f'=COUNTIF(tLOS[HMO],"{h}")', int((L.HMO == h).sum()), "int") for h in HMOS[1:]]
    it += [(f"{g} admissions", f'=COUNTIF(tLOS[Gender],"{g}")', int((L.Gender == g).sum()), "int") for g in ("Female", "Male")]
    run(m, "Write the method section from the data", [
        "The method section says where the data came from and how much of it there is.",
        "Row counts: =ROWS(tLOS) for admissions and =ROWS(tCensus23) for census days.",
        "Break the data down the way the report will: by route, by payer, by gender, with COUNTIF.",
        "Each count goes into one method sentence: '12,626 admissions in 2023, 5,750 through the Emergency route.'"], it)
    m.pick("Where do the column definitions go?", ["Executive summary", "Findings", "Appendix"], "Appendix",
           "Detail that supports checking, not the main message.")

    slide(m, "4.8.2")
    rr = lambda d: float((yes & (L.Department == d)).sum() / (L.Department == d).sum())  # noqa: E731
    apj = int(((occ > 0.95) & (C23.Census_Date >= "2023-04-01") & (C23.Census_Date <= "2023-06-30")).sum())
    it = [("the average bed occupancy in 2023", "=AVERAGE(tCensus23[Occupancy_Pct])", float(occ.mean()), "pct"),
          ("the 30-day readmission rate in Cardiology",
           '=COUNTIFS(tLOS[Department],"Cardiology",tLOS[Readmitted_30d],"Yes")/COUNTIF(tLOS[Department],"Cardiology")', rr("Cardiology"),
           "pct"),
          ("how many days occupancy was above 95%", '=COUNTIF(tCensus23[Occupancy_Pct],">0.95")', int((occ > 0.95).sum()), "int"),
          ("how many of those days fell in April to June",
           '=COUNTIFS(tCensus23[Occupancy_Pct],">0.95",tCensus23[Census_Date],">="&DATE(2023,4,1),tCensus23[Census_Date],"<="&DATE(2023,6,30))',
           apj, "int"),
          ("the overall 30-day readmission rate", '=COUNTIF(tLOS[Readmitted_30d],"Yes")/ROWS(tLOS)', float(yes.mean()), "pct")]
    it += [(f"the 30-day readmission rate in {d}",
            f'=COUNTIFS(tLOS[Department],"{d}",tLOS[Readmitted_30d],"Yes")/COUNTIF(tLOS[Department],"{d}")', rr(d), "pct")
           for d in DEPTS if d != "Cardiology"]
    it += [("how many days occupancy was above 90%", '=COUNTIF(tCensus23[Occupancy_Pct],">0.9")', int((occ > 0.9).sum()), "int"),
           ("the highest occupancy of the year", "=MAX(tCensus23[Occupancy_Pct])", float(occ.max()), "pct")]
    run(m, "Build each executive-summary number with a formula", [
        "Finding 2: =AVERAGE(tCensus23[Occupancy_Pct]) and COUNTIF for the days above 95%.",
        "Finding 3: readmission rate = COUNTIFS(department, Yes) ÷ COUNTIF(department).",
        "Add date conditions to locate the peak: ...,tCensus23[Census_Date],\">=\"&DATE(2023,4,1),... .",
        "Write each finding as one sentence with its number; the ask comes last."], it)
    m.mc("An executive summary should be ...", ["one page with the findings and the ask", "the full method",
                                                 "every table in the report", "a list of the data columns"], "A",
         "Busy readers may read nothing else.")

    slide(m, "4.8.3")
    al = lambda d: round(float(L[L.Department == d].LOS_Days.mean()), 1)  # noqa: E731
    bl = lambda d: round(float(L[L.Department == d].Bill_Amount_NGN.mean()), 0)  # noqa: E731
    it = [("the average stay in Internal Medicine, to one decimal", '=ROUND(AVERAGEIFS(tLOS[LOS_Days],tLOS[Department],"Internal Medicine"),1)',
           al("Internal Medicine"), "dec2"),
          ("the average bill in Internal Medicine, to the whole naira",
           '=ROUND(AVERAGEIFS(tLOS[Bill_Amount_NGN],tLOS[Department],"Internal Medicine"),0)', bl("Internal Medicine"), N)]
    it += [(f"the average stay in {d}, to one decimal", f'=ROUND(AVERAGEIFS(tLOS[LOS_Days],tLOS[Department],"{d}"),1)', al(d), "dec2")
           for d in DEPTS[1:]]
    it += [(f"the average bill in {d}, to the whole naira", f'=ROUND(AVERAGEIFS(tLOS[Bill_Amount_NGN],tLOS[Department],"{d}"),0)',
            bl(d), N) for d in DEPTS[1:]]
    run(m, "Prepare the findings block with consistent decimals", [
        "A calm page uses the same number of decimals in a column: stays to 1 decimal, money to whole naira.",
        "Round in the formula, not just the display: =ROUND(AVERAGEIFS(tLOS[LOS_Days],tLOS[Department],\"Surgery\"),1).",
        "Then lay the block out on a grid: left-aligned labels, right-aligned numbers, space between groups.",
        "Use one accent colour for the number you want the reader to see first."], it)
    m.tf("Using four fonts and five colours on one page makes the key finding easier to spot.", False,
         "One family, two or three sizes, one accent colour.")

    slide(m, "4.8.4")
    dp = pd.DataFrame({"Department": DEPTS})
    cnt = [int((L.Department == d).sum()) for d in DEPTS]
    st = [al(d) for d in DEPTS]
    rt = [rr(d) for d in DEPTS]
    m.table(dp, "tDept", "Mercyland departments, 2023 (live from tLOS)",
            calc={"Admissions": ("=COUNTIF(tLOS[Department],[@Department])", "int", cnt),
                  "Avg_Stay_Days": ("=ROUND(AVERAGEIFS(tLOS[LOS_Days],tLOS[Department],[@Department]),1)", "dec1", st),
                  "Readmit_Rate": ('=COUNTIFS(tLOS[Department],[@Department],tLOS[Readmitted_30d],"Yes")/[@Admissions]', "pct", rt)},
            label="tDept: the report table, sorted by admissions; numbers right-aligned with consistent decimals")
    d = pd.DataFrame({"D": DEPTS, "n": cnt, "s": st, "r": rt})
    it = [("the department with the highest readmission rate",
           "=INDEX(tDept[Department],MATCH(MAX(tDept[Readmit_Rate]),tDept[Readmit_Rate],0))", d.D[d.r.idxmax()], "text"),
          ("the rank of Surgery's readmission rate (1 = highest)",
           '=RANK.EQ(INDEX(tDept[Readmit_Rate],MATCH("Surgery",tDept[Department],0)),tDept[Readmit_Rate])',
           int((d.r > d.set_index("D").r["Surgery"]).sum() + 1), "int"),
          ("the highest readmission rate in tDept", "=MAX(tDept[Readmit_Rate])", float(d.r.max()), "pct"),
          ("the department with the longest average stay", "=INDEX(tDept[Department],MATCH(MAX(tDept[Avg_Stay_Days]),tDept[Avg_Stay_Days],0))",
           d.D[d.s.idxmax()], "text"),
          ("the longest average stay in tDept", "=MAX(tDept[Avg_Stay_Days])", float(d.s.max()), "dec2"),
          ("the department with the lowest readmission rate",
           "=INDEX(tDept[Department],MATCH(MIN(tDept[Readmit_Rate]),tDept[Readmit_Rate],0))", d.D[d.r.idxmin()], "text"),
          ("the department with the second-most admissions", "=INDEX(tDept[Department],MATCH(LARGE(tDept[Admissions],2),tDept[Admissions],0))",
           d.sort_values("n").D.iloc[-2], "text"),
          ("the total admissions in tDept (it must equal the extract rows)", "=SUM(tDept[Admissions])", n, "int"),
          ("the shortest average stay in tDept", "=MIN(tDept[Avg_Stay_Days])", float(d.s.min()), "dec2"),
          ("the rank of Paediatrics's average stay (1 = longest)",
           '=RANK.EQ(INDEX(tDept[Avg_Stay_Days],MATCH("Paediatrics",tDept[Department],0)),tDept[Avg_Stay_Days])',
           int((d.s > d.set_index("D").s["Paediatrics"]).sum() + 1), "int")]
    run(m, "Design the department table and read it", [
        "Headers carry units: Avg_Stay_Days, Readmit_Rate. Numbers are right-aligned with consistent decimals.",
        "Sort so the point is obvious (Home › Sort & Filter); highlight the row the text talks about.",
        "Read the table with formulas: =INDEX(tDept[Department],MATCH(MAX(tDept[Readmit_Rate]),tDept[Readmit_Rate],0)). RANK.EQ(value, column) gives a value's position, 1 = largest.",
        "Check the table totals back to the extract: SUM(tDept[Admissions]) = ROWS(tLOS)."], it)
    m.mc("Numbers in a report table should be ...", ["right-aligned with the same decimals", "centred",
                                                     "left-aligned", "in different colours"], "A", "So digits line up for comparison.")

    slide(m, "4.8.5")
    import math
    pg = lambda rows, per: math.ceil(rows / per)  # noqa: E731
    it = [("pages the admissions data would print on at 50 rows a page", "=ROUNDUP(ROWS(tLOS)/50,0)", pg(n, 50), "int"),
          ("pages the census would print on at 31 rows a page", "=ROUNDUP(ROWS(tCensus23)/31,0)", pg(len(C23), 31), "int")]
    for per in (40, 55, 60, 35):
        it.append((f"pages the admissions data would print on at {per} rows a page", f"=ROUNDUP(ROWS(tLOS)/{per},0)", pg(n, per), "int"))
    for per in (40, 50, 25):
        it.append((f"pages the census would print on at {per} rows a page", f"=ROUNDUP(ROWS(tCensus23)/{per},0)", pg(len(C23), per), "int"))
    it.append(("how many pages would show the header row only because of print titles, at 50 rows a page",
               "=ROUNDUP(ROWS(tLOS)/50,0)-1", pg(n, 50) - 1, "int"))
    run(m, "Work out the page count before you print", [
        "Page Layout › Orientation › Landscape; Size › A4; Width: 1 page (Scale to Fit).",
        "Estimate pages = ROUNDUP(rows ÷ rows per page, 0): =ROUNDUP(ROWS(tLOS)/50,0).",
        "Page Layout › Print Titles › Rows to repeat at top: $1:$1, so every page after the first still has headers.",
        "File › Print preview confirms the page count and the footer (Page &[Page] of &[Pages])."], it)
    m.tf("Without print titles, page 2 of a long table has no column headers.", True, "Set them in Page Layout › Print Titles.")

    slide(m, "4.8.6")
    from v4w4k import CR, CV, O, S as SAL
    it = [("patient-level rows 'Entire workbook' would publish from tLOS", "=COUNTA(tLOS[Episode_ID])", n, "int"),
          ("pages of patient rows that would be added at 45 rows a page", "=ROUNDUP(ROWS(tLOS)/45,0)", pg(n, 45), "int"),
          ("person-level rows in tSalary that would also be published", "=ROWS(tSalary)", len(SAL), "int"),
          ("person-level rows in tStudents", "=ROWS(tStudents)", len(CV), "int"),
          ("buyer-level rows in tCustRev", "=ROWS(tCustRev)", len(CR), "int"),
          ("order lines in tOrders", "=ROWS(tOrders)", len(O), "int"),
          ("reservations in tHotel", "=ROWS(tHotel)", len(H), "int"),
          ("person-level rows in tLOS, tSalary and tStudents together", "=ROWS(tLOS)+ROWS(tSalary)+ROWS(tStudents)",
           n + len(SAL) + len(CV), "int"),
          ("pages of student rows at 45 rows a page", "=ROUNDUP(ROWS(tStudents)/45,0)", pg(len(CV), 45), "int"),
          ("pages of salary rows at 45 rows a page", "=ROUNDUP(ROWS(tSalary)/45,0)", pg(len(SAL), 45), "int")]
    run(m, "Check what an export would publish", [
        "File › Export › Create PDF/XPS › Options › Publish what: Active sheet (never Entire workbook for a report).",
        "Before you click Publish, count what the wrong choice would expose: =ROWS(tLOS) patient rows.",
        "Estimate the extra pages it would add: =ROUNDUP(ROWS(tLOS)/45,0).",
        "After export, open the PDF and check the page count matches your plan."], it)
    m.do([("Select the 4.8 Report Writing sheet. File › Export › Create PDF/XPS › Options › Active sheet › OK › Publish.",
           "A PDF of only this sheet; no data sheets inside.")])

    slide(m, "4.8.7")
    beds = lambda b: float(C23.Inpatients.mean() / b)  # noqa: E731
    v01 = float(yes.sum() / (L.Admission_Route == "Emergency").sum())
    it = [("v0.1 readmission rate (wrongly divided by Emergency admissions only)",
           '=COUNTIF(tLOS[Readmitted_30d],"Yes")/COUNTIF(tLOS[Admission_Route],"Emergency")', v01, "pct"),
          ("days between v0.1 and v0.2", "=DATE(2024,1,11)-DATE(2024,1,8)", 3, "int"),
          ("the change from v0.1 to the corrected rate, in percentage points",
           '=COUNTIF(tLOS[Readmitted_30d],"Yes")/COUNTIF(tLOS[Admission_Route],"Emergency")-COUNTIF(tLOS[Readmitted_30d],"Yes")/ROWS(tLOS)',
           v01 - float(yes.mean()), "pct"),
          ("days between v0.2 and v1.0", "=DATE(2024,1,15)-DATE(2024,1,11)", 4, "int"),
          ("days from first draft to approval", "=DATE(2024,1,15)-DATE(2024,1,8)", 7, "int"),
          ("occupancy if a draft wrongly used 210 beds", "=AVERAGE(tCensus23[Inpatients])/210", beds(210), "pct"),
          ("occupancy with the correct 200 beds", "=AVERAGE(tCensus23[Inpatients])/200", beds(200), "pct"),
          ("the occupancy error the 210-bed draft made, in points", "=AVERAGE(tCensus23[Inpatients])/200-AVERAGE(tCensus23[Inpatients])/210",
           beds(200) - beds(210), "pct"),
          ("a v0.1 readmission rate wrongly divided by Urgent admissions",
           '=COUNTIF(tLOS[Readmitted_30d],"Yes")/COUNTIF(tLOS[Admission_Route],"Urgent")',
           float(yes.sum() / (L.Admission_Route == "Urgent").sum()), "pct"),
          ("occupancy if a draft wrongly used 220 beds", "=AVERAGE(tCensus23[Inpatients])/220", beds(220), "pct")]
    run(m, "Log what changed between versions, with numbers", [
        "Each version gets a row in the change log: version, date, author, what changed.",
        "Quantify the change: v0.1 divided readmissions by Emergency admissions only; v0.2 divides by all admissions.",
        "Days between versions: one date minus the other.",
        "Save each version as a new file (Report_v0.2.xlsx), never over the old one."], it)
    m.mc("Which file name follows version control?", ["Mercyland_Report_v1.0.xlsx", "Final_v2_REALfinal.xlsx",
                                                      "Report (copy 3).xlsx", "newest.xlsx"], "A", "A version number tied to the log.")

    slide(m, "4.8.8")
    it = [("the readmission check (Yes + No must equal the rows)",
           '=IF(COUNTIF(tLOS[Readmitted_30d],"Yes")+COUNTIF(tLOS[Readmitted_30d],"No")=ROWS(tLOS),"OK","CHECK")', "OK", "text"),
          ("the route check: admissions by route minus the rows (must be 0)",
           '=COUNTIF(tLOS[Admission_Route],"Emergency")+COUNTIF(tLOS[Admission_Route],"Urgent")+COUNTIF(tLOS[Admission_Route],"Elective")-ROWS(tLOS)',
           0, "int"),
          ("the department table check", '=IF(SUM(tDept[Admissions])=ROWS(tLOS),"OK","CHECK")', "OK", "text"),
          ("the census check (one row per day of 2023)", '=IF(ROWS(tCensus23)=365,"OK","CHECK")', "OK", "text"),
          ("the gender check: Female + Male minus the rows",
           '=COUNTIF(tLOS[Gender],"Female")+COUNTIF(tLOS[Gender],"Male")-ROWS(tLOS)', 0, "int"),
          ("how many blank payer cells there are", "=COUNTBLANK(tLOS[HMO])", int(L.HMO.isna().sum()), "int"),
          ("the stay check (no negative stays)", '=IF(MIN(tLOS[LOS_Days])>=0,"OK","CHECK")',
           "OK" if L.LOS_Days.min() >= 0 else "CHECK", "text"),
          ("the occupancy check (never above 100%)", '=IF(MAX(tCensus23[Occupancy_Pct])<=1,"OK","CHECK")',
           "OK" if occ.max() <= 1 else "CHECK", "text"),
          ("the age check (all ages between 0 and 110)", '=IF(AND(MIN(tLOS[Age])>=0,MAX(tLOS[Age])<=110),"OK","CHECK")',
           "OK" if (L.Age.min() >= 0 and L.Age.max() <= 110) else "CHECK", "text"),
          ("how many blank department cells there are", "=COUNTBLANK(tLOS[Department])", int(L.Department.isna().sum()), "int")]
    run(m, "Run the checklist as formulas", [
        "Write each check as a formula that returns OK or CHECK, so the checklist re-runs itself.",
        "Reconcile parts to the whole: Yes + No = ROWS(tLOS); departments add up to the extract.",
        "Check ranges: no negative stays, occupancy never above 100%, no blank key fields (COUNTBLANK).",
        "Only release when every check reads OK, and ask someone else to proofread the text."], it)
    m.yn("Every number check reads OK, but nobody else has read the text. Is the report ready to release?", "No",
         "The author is the worst person to proofread their own report.")


# ======================================================================================================== 4.9
def m49(m, k):
    canc = H.Is_Cancelled == 1
    VAL = "tHotel[Reservation_Value_NGN]"

    slide(m, "4.9.1")
    it = [("the value of cancelled bookings, 2023-24 (the slide 1 headline)", f"=SUMIFS({VAL},tHotel[Is_Cancelled],1)",
           float(H[canc].Reservation_Value_NGN.sum()), N),
          ("how many bookings were cancelled", "=COUNTIF(tHotel[Is_Cancelled],1)", int(canc.sum()), "int")]
    it += [(f"the value of cancelled bookings checking in during {y}", f"=SUMIFS({VAL},tHotel[Is_Cancelled],1,tHotel[Check_In_Year],{y})",
            float(H[canc & (H.Check_In_Year == y)].Reservation_Value_NGN.sum()), N) for y in (2023, 2024)]
    it += [(f"the value of cancelled {c} bookings", f'=SUMIFS({VAL},tHotel[Is_Cancelled],1,tHotel[Sales_Channel],"{c}")',
            float(H[canc & (H.Sales_Channel == c)].Reservation_Value_NGN.sum()), N) for c in CHANNELS if c != "Complimentary"]
    it += [("how many bookings stayed", "=COUNTIF(tHotel[Is_Cancelled],0)", int((~canc).sum()), "int"),
           ("the value of stayed bookings", f"=SUMIFS({VAL},tHotel[Is_Cancelled],0)", float(H[~canc].Reservation_Value_NGN.sum()), N)]
    run(m, "Find the headline number for slide 1", [
        "Storyboard on paper: slide 1 headline, slides 2-6 evidence, 7-9 options, 10 the decision.",
        "Slide 1 needs one big number: the value of cancelled bookings, =SUMIFS(tHotel[Reservation_Value_NGN],tHotel[Is_Cancelled],1).",
        "Supporting numbers for the evidence slides use the same SUMIFS with one more condition (year, channel).",
        "Write each number on the storyboard card for its slide."], it)
    m.pick("What comes first when building a presentation?", ["A paper storyboard", "The slide template", "Animations"],
           "A paper storyboard", "Story first, slides second.")

    slide(m, "4.9.2")
    cr = lambda col, v: float(H[H[col] == v].Is_Cancelled.mean())  # noqa: E731
    it = [("the overall cancellation rate (slide 2's proof)", "=AVERAGE(tHotel[Is_Cancelled])", float(canc.mean()), "pct"),
          ("the cancellation rate of Online Travel Agent bookings (slide 3's proof)",
           '=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Sales_Channel],"Online Travel Agent")', cr("Sales_Channel", "Online Travel Agent"), "pct")]
    it += [(f"the cancellation rate of {c} bookings", f'=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Sales_Channel],"{c}")',
            cr("Sales_Channel", c), "pct") for c in CHANNELS[1:]]
    it += [(f"the cancellation rate of {r} rooms", f'=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Room_Category],"{r}")',
            cr("Room_Category", r), "pct") for r in ROOMS]
    run(m, "Prove each slide title with one number", [
        "Write the slide title as the finding, then find the single number that proves it.",
        "Is_Cancelled is 1 or 0, so its average is the cancellation rate: =AVERAGE(tHotel[Is_Cancelled]).",
        "Rate for one group: =AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Sales_Channel],\"Corporate\").",
        "If the number does not prove the title, change the title, not the number."], it)
    m.mc("A slide should make ...", ["one point", "as many points as fit", "no points, just data", "three points"], "A",
         "One message, stated in the title.")

    slide(m, "4.9.3")
    BANDS = [("0-7 days", 0, 7), ("8-30 days", 8, 30), ("31-90 days", 31, 90), ("91-180 days", 91, 180), ("181+ days", 181, 999)]
    bd = pd.DataFrame(BANDS, columns=["Band", "From", "To"])
    rate = lambda a, b: float(H[(H.Days_Ahead >= a) & (H.Days_Ahead <= b)].Is_Cancelled.mean())  # noqa: E731
    cntb = lambda a, b: int(((H.Days_Ahead >= a) & (H.Days_Ahead <= b)).sum())  # noqa: E731
    tl = m.table(bd, "tLead", "Atlantic Pearl cancellation rate by how far ahead the booking was made",
                 fmts={"From": "int", "To": "int"},
                 calc={"Bookings": ('=COUNTIFS(tHotel[Days_Ahead],">="&[@From],tHotel[Days_Ahead],"<="&[@To])', "int",
                                    [cntb(a, b) for _, a, b in BANDS]),
                       "Cancel_Rate": ('=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Days_Ahead],">="&[@From],tHotel[Days_Ahead],"<="&[@To])',
                                       "pct", [rate(a, b) for _, a, b in BANDS])},
                 label="tLead: the slide 4 chart data (live from tHotel)")
    m.chart("column", [{"name": "Cancel rate", "categories": tl.ref("Band"), "values": tl.ref("Cancel_Rate"), "gap": 40, "labels": True,
                        "label_fmt": "0%", "points": [{"fill": {"color": "#9AA5B1"}}] * 4 + [{"fill": {"color": "#1B998B"}}]}],
            "Bookings made 6+ months ahead cancel 65% of the time", "", "", rows=15, size=(620, 260), legend=False, y_fmt="0%")
    it = [("the tallest bar's value", "=MAX(tLead[Cancel_Rate])", max(rate(a, b) for _, a, b in BANDS), "pct"),
          ("the cancellation rate of bookings made 0-14 days ahead",
           '=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Days_Ahead],">=0",tHotel[Days_Ahead],"<=14")', rate(0, 14), "pct")]
    for a, b in ((15, 60), (61, 120), (121, 365), (366, 999), (1, 3), (181, 270), (271, 999), (0, 0)):
        lab = f"{a}+ days" if b == 999 else ("on the day of arrival" if a == b == 0 else f"{a}-{b} days")
        it.append((f"the cancellation rate of bookings made {lab} ahead" if a or b else f"the cancellation rate of bookings made {lab}",
                   f'=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Days_Ahead],">={a}",tHotel[Days_Ahead],"<={b}")', rate(a, b), "pct"))
    run(m, "Build a chart that reads from the back of the room", [
        "Few categories: five lead-time bands in tLead (above), each a live AVERAGEIFS with two Days_Ahead conditions.",
        "Insert › Column; delete the gridlines and legend; Gap Width 40% for thick bars.",
        "Data labels on (large font); grey bars, one teal bar for the point (Format Data Point › Fill).",
        "Fonts 18 pt or more on the axis and labels: test by standing two metres from your screen."], it, n=9)
    m.tf("A 3-D chart with gridlines and a legend is the best choice for a projector.", False,
         "Thick bars, direct labels and one highlight colour work best.")

    slide(m, "4.9.4")
    W = 'LEN(TRIM("{s}"))-LEN(SUBSTITUTE(TRIM("{s}")," ",""))+1'
    T = ["Bookings made 6+ months ahead cancel 65% of the time",
         "One booking in three is cancelled",
         "Online travel agent bookings cancel most",
         "Corporate guests almost never cancel",
         "A deposit for early bookings would protect revenue",
         "Cancellations cost the hotel billions of naira in two years",
         "Lead time matters more than room type",
         "Returning guests cancel less than new guests"]
    it = [("the number of words in the slide 4 title", "=" + W.format(s=T[0]), len(T[0].split()), "int"),
          ("the number of characters in the slide 4 title", f'=LEN("{T[0]}")', len(T[0]), "int")]
    for i, t in enumerate(T[1:]):
        if i % 2 == 0:
            it.append((f"the number of words in the title '{t}'", "=" + W.format(s=t), len(t.split()), "int"))
        else:
            it.append((f"the number of characters in the title '{t}'", f'=LEN("{t}")', len(t), "int"))
    it.append(("the number of characters in the title '" + T[1] + "'", f'=LEN("{T[1]}")', len(T[1]), "int"))
    run(m, "Measure the text on a slide with formulas", [
        "Characters: =LEN(\"title\"). Words: LEN(TRIM(t)) − LEN(SUBSTITUTE(TRIM(t),\" \",\"\")) + 1 (count the spaces, add one).",
        "Aim for titles under about 12 words and 70 characters; body text under about 30 words per slide.",
        "Move the extra words to the speaker notes (View › Notes Page).",
        "Re-measure after cutting: the formula updates as you edit the title cell."], it)
    m.yn("A slide holds 120 words of bullet points. Is that a good slide?", "No", "If the audience is reading, it is not listening.")

    slide(m, "4.9.5")
    HX = [("navy #0B2545", "0B", 11, "red"), ("navy #0B2545", "25", 37, "green"), ("navy #0B2545", "45", 69, "blue"),
          ("teal #1B998B", "1B", 27, "red"), ("teal #1B998B", "99", 153, "green"), ("teal #1B998B", "8B", 139, "blue"),
          ("grey #9AA5B1", "9A", 154, "red"), ("grey #9AA5B1", "A5", 165, "green"), ("grey #9AA5B1", "B1", 177, "blue"),
          ("red #B23A48", "B2", 178, "red"), ("red #B23A48", "3A", 58, "green")]
    it = [(f"the {c} value of the {nmx}", f'=HEX2DEC("{h}")', v, "int") for nmx, h, v, c in HX]
    run(m, "Turn the brand colours into the numbers PowerPoint needs", [
        "Brand colours are written as hex codes (#0B2545). PowerPoint's More Colours › Custom box wants red, green and blue numbers.",
        "Split the code into three pairs: 0B, 25, 45. Convert each pair with HEX2DEC: =HEX2DEC(\"0B\") gives 11.",
        "Type the three numbers into Format Shape › Fill › More Colours › Custom › Red / Green / Blue.",
        "Save them once in a theme (Design › Variants › Colours › Customise) so every slide uses the same set."], it, n=9)
    m.mc("Why use one highlight colour in a deck?", ["So the colour always means 'this is the point'", "To save ink",
                                                     "Because PowerPoint allows only one", "It looks more serious"], "A",
         "A new colour on every slide makes people look for meaning that is not there.")

    slide(m, "4.9.6")
    it = [("Online Travel Agent bookings (slide 3 table)", '=COUNTIF(tHotel[Sales_Channel],"Online Travel Agent")',
           int((H.Sales_Channel == "Online Travel Agent").sum()), "int"),
          ("cancelled Online Travel Agent bookings", '=COUNTIFS(tHotel[Sales_Channel],"Online Travel Agent",tHotel[Is_Cancelled],1)',
           int(((H.Sales_Channel == "Online Travel Agent") & canc).sum()), "int")]
    it += [(f"{c} bookings", f'=COUNTIF(tHotel[Sales_Channel],"{c}")', int((H.Sales_Channel == c).sum()), "int") for c in CHANNELS[1:]]
    it += [(f"the share of all bookings made through {c}", f'=COUNTIF(tHotel[Sales_Channel],"{c}")/ROWS(tHotel)',
            float((H.Sales_Channel == c).mean()), "pct") for c in CHANNELS[:3]]
    it += [(f"cancelled {c} bookings", f'=COUNTIFS(tHotel[Sales_Channel],"{c}",tHotel[Is_Cancelled],1)',
            int(((H.Sales_Channel == c) & canc).sum()), "int") for c in ("Walk-in / Travel Agent", "Corporate")]
    run(m, "Build the slide table from the data", [
        "A slide table keeps only the columns the point needs: segment, bookings, cancel rate.",
        "Bookings: =COUNTIF(tHotel[Sales_Channel],\"Online Travel Agent\"). Cancelled: add tHotel[Is_Cancelled],1 with COUNTIFS.",
        "Large type (18 pt or more), light lines, the key row in the highlight colour.",
        "Five rows fit a slide; a 30-row table is a handout."], it)
    m.pick("You must show a 30-row table to the board. Where?", ["On one slide", "As a handout or appendix", "Split over 6 slides"],
           "As a handout or appendix", "Slides show the few rows that make the point.")

    slide(m, "4.9.7")
    import numpy as np
    rc = lambda c: round(float(np.corrcoef(H[c].astype(float), H.Is_Cancelled.astype(float))[0, 1]), 2)  # noqa: E731
    it = [("how many bookings check in during 2023 (the data answer)", "=COUNTIF(tHotel[Check_In_Year],2023)",
           int((H.Check_In_Year == 2023).sum()), "int"),
          ("the correlation of nights booked with cancelling, to 2 decimals", "=ROUND(CORREL(tHotel[Nights],tHotel[Is_Cancelled]),2)",
           rc("Nights"), "dec2"),
          ("how many bookings check in during 2024", "=COUNTIF(tHotel[Check_In_Year],2024)", int((H.Check_In_Year == 2024).sum()), "int"),
          ("the correlation of guest requests with cancelling, to 2 decimals",
           "=ROUND(CORREL(tHotel[Guest_Requests],tHotel[Is_Cancelled]),2)", rc("Guest_Requests"), "dec2"),
          ("the correlation of room rate with cancelling, to 2 decimals",
           "=ROUND(CORREL(tHotel[Room_Rate_NGN],tHotel[Is_Cancelled]),2)", rc("Room_Rate_NGN"), "dec2"),
          ("the correlation of days ahead with cancelling, to 2 decimals",
           "=ROUND(CORREL(tHotel[Days_Ahead],tHotel[Is_Cancelled]),2)", rc("Days_Ahead"), "dec2"),
          ("the cancellation rate of returning guests", "=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Returning_Guest],\"Yes\")",
           float(H[H.Returning_Guest == "Yes"].Is_Cancelled.mean()), "pct"),
          ("the cancellation rate of first-time guests", "=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Returning_Guest],\"No\")",
           float(H[H.Returning_Guest == "No"].Is_Cancelled.mean()), "pct"),
          ("the longest lead time in the data, in days", "=MAX(tHotel[Days_Ahead])", int(H.Days_Ahead.max()), "int"),
          ("the cancellation rate of 2023 check-ins (is it changing?)", "=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Check_In_Year],2023)",
           float(H[H.Check_In_Year == 2023].Is_Cancelled.mean()), "pct"),
          ("the cancellation rate of 2024 check-ins", "=AVERAGEIFS(tHotel[Is_Cancelled],tHotel[Check_In_Year],2024)",
           float(H[H.Check_In_Year == 2024].Is_Cancelled.mean()), "pct"),
          ("the median lead time in days", "=MEDIAN(tHotel[Days_Ahead])", float(H.Days_Ahead.median()), "dec2")]
    run(m, "Prepare evidence for the questions you expect", [
        "List the questions the board will ask: where is the data from, is it causal, what else matters, what we do not know.",
        "Prepare a number for each: row counts by year, and CORREL of each other column with Is_Cancelled.",
        "A weak correlation (near 0) is also an answer: 'room rate hardly matters'.",
        "Keep the answers on a hidden backup slide; say 'I will check' when you do not have one."], it)
    m.yn("Is a correlation of 0.36 between lead time and cancelling proof that booking early causes cancellations?", "No",
         "It is an association; early bookers simply have more time to change plans.")

    slide(m, "4.9.8")
    it = [("the planned talk time for slides 1, 2-6, 7-9 and 10", "=0.5+6+3.5+1", 11, "dec2"),
          ("the spare minutes in a 12-minute slot", "=12-(0.5+6+3.5+1)", 1, "dec2"),
          ("the minutes a 1,430-word script takes at 130 words a minute", "=1430/130", 11, "dec2"),
          ("the minutes a 1,560-word script takes at 130 words a minute", "=1560/130", 12, "dec2"),
          ("the average minutes per evidence slide (6 minutes over 5 slides)", "=6/5", 1.2, "dec2"),
          ("the talk time if slide 8 (1.5 minutes) is dropped", "=11-1.5", 9.5, "dec2"),
          ("the word budget for 12 minutes at 130 words a minute", "=12*130", 1560, "int"),
          ("the word budget for 12 minutes at 120 words a minute", "=12*120", 1440, "int"),
          ("the whole slot including 5 minutes of questions", "=12+5", 17, "int"),
          ("the average minutes per slide over 10 slides", "=11/10", 1.1, "dec2")]
    run(m, "Check that the talk fits the slot", [
        "Add the minutes on the storyboard: 0.5 + 6 + 3.5 + 1.",
        "Script time = words ÷ speaking rate (about 130 words a minute).",
        "Keep a minute spare and pick the slide to drop if you run late.",
        "Rehearse with a timer (Slide Show › Rehearse Timings) and compare with the plan."], it)
    m.tf("Running over is fine if the content is good.", False, "It cuts the questions, where decisions are made.")

    slide(m, "4.9.9")
    alt1 = "Column chart: bookings made 181 or more days ahead cancel 65% of the time, the highest of five bands."
    alt2 = "Chart of cancellation rates."
    alt3 = "Table: Online Travel Agent bookings cancel most at 37.8%; Corporate least at 4.5%."
    alt4 = ("Column chart with five bars showing the cancellation rate by lead time band for the Atlantic Pearl hotel from July 2023 "
            "to December 2024, with the last bar in teal and the others in grey.")
    it = [("expected viewers with a colour-vision deficiency among 24 men (1 in 12)", "=24/12", 2, "dec2"),
          ("the length of the slide 4 alt text", f'=LEN("{alt1}")', len(alt1), "int"),
          ("expected viewers with a colour-vision deficiency among 60 men", "=60/12", 5, "dec2"),
          ("expected viewers with a colour-vision deficiency among 150 men", "=150/12", 12.5, "dec2"),
          ("the length of the alt text '" + alt2 + "'", f'=LEN("{alt2}")', len(alt2), "int"),
          ("the length of the slide 3 alt text", f'=LEN("{alt3}")', len(alt3), "int"),
          ("whether the long alt text fits 125 characters", f'=IF(LEN("{alt4}")<=125,"Fits","Too long")',
           "Fits" if len(alt4) <= 125 else "Too long", "text"),
          ("whether the slide 4 alt text fits 125 characters", f'=IF(LEN("{alt1}")<=125,"Fits","Too long")',
           "Fits" if len(alt1) <= 125 else "Too long", "text"),
          ("expected viewers with a colour-vision deficiency among 36 men", "=36/12", 3, "dec2"),
          ("the length of the long alt text", f'=LEN("{alt4}")', len(alt4), "int")]
    run(m, "Check the deck for accessibility", [
        "About 1 in 12 men has a colour-vision deficiency: expected viewers = men in the room ÷ 12.",
        "Never use colour alone: add data labels or patterns.",
        "Alt text states the finding (right-click the chart › Edit Alt Text). Check its length with LEN; keep it short.",
        "Review › Check Accessibility lists missing alt text and low contrast."], it)
    m.mc("Good alt text for a chart ...", ["states the finding", "says 'chart'", "lists every value", "is left empty"], "A",
         "Screen-reader users need the point, like everyone else.")

    slide(m, "4.9.10")
    ah = lambda d: H[canc & (H.Days_Ahead > d)]  # noqa: E731
    it = [("the value of cancelled bookings made more than 90 days ahead (the deposit policy target)",
           f'=SUMIFS({VAL},tHotel[Is_Cancelled],1,tHotel[Days_Ahead],">90")', float(ah(90).Reservation_Value_NGN.sum()), N),
          ("their share of all cancelled value", f'=SUMIFS({VAL},tHotel[Is_Cancelled],1,tHotel[Days_Ahead],">90")/SUMIFS({VAL},tHotel[Is_Cancelled],1)',
           float(ah(90).Reservation_Value_NGN.sum() / H[canc].Reservation_Value_NGN.sum()), "pct"),
          ("how many cancelled bookings were made more than 90 days ahead", '=COUNTIFS(tHotel[Is_Cancelled],1,tHotel[Days_Ahead],">90")',
           len(ah(90)), "int")]
    for d in (60, 120, 180):
        it.append((f"the value of cancelled bookings made more than {d} days ahead",
                   f'=SUMIFS({VAL},tHotel[Is_Cancelled],1,tHotel[Days_Ahead],">{d}")', float(ah(d).Reservation_Value_NGN.sum()), N))
        it.append((f"how many cancelled bookings were made more than {d} days ahead",
                   f'=COUNTIFS(tHotel[Is_Cancelled],1,tHotel[Days_Ahead],">{d}")', len(ah(d)), "int"))
    it.append(("the share of cancelled value from bookings made more than 180 days ahead",
               f'=SUMIFS({VAL},tHotel[Is_Cancelled],1,tHotel[Days_Ahead],">180")/SUMIFS({VAL},tHotel[Is_Cancelled],1)',
               float(ah(180).Reservation_Value_NGN.sum() / H[canc].Reservation_Value_NGN.sum()), "pct"))
    run(m, "Size the ask before you close", [
        "Open with the headline number; close with the decision and what it is worth.",
        "The ask: a deposit for bookings made 91+ days ahead. Its size: SUMIFS of cancelled value with Days_Ahead \">90\".",
        "Its share of the problem: that SUMIFS ÷ all cancelled value.",
        "Try other cut-offs so you can answer 'why 90 days?'."], it)
    m.open("Write the closing sentence of the Atlantic Pearl talk, including the size of the ask.",
           "We ask the board to approve a deposit policy for bookings made 91 or more days ahead: those cancellations were worth "
           "most of the ₦4.68bn lost.")


# ======================================================================================================== 4.10
def m410(m, k):
    zn = D25.groupby("Zone").Sales.sum().reindex(ZONES).astype(float)
    sub = float(zn.iloc[:3].sum())
    tot = float(zn.sum())
    cor = list(zn / tot)
    smt = [zn.iloc[0] / sub, zn.iloc[1] / sub, 0.15, 1.0]
    A = AUD

    slide(m, "4.10.1")
    it = [("rows flagged ERROR on the audit sheet", f'=COUNTIF({A}!F9:F12,"ERROR")', 4, "int"),
          ("the correct South-West share (column E)", f"={A}!E9", cor[0], "pct"),
          ("the correct South-South share", f"={A}!E10", cor[1], "pct"),
          ("the correct North-Central share", f"={A}!E11", cor[2], "pct"),
          ("the correct South-East share", f"={A}!E12", cor[3], "pct"),
          ("the submitted South-West share (column D)", f"={A}!D9", smt[0], "pct"),
          ("the submitted South-South share", f"={A}!D10", smt[1], "pct"),
          ("how far the submitted South-West share is from the correct one", f"={A}!D9-{A}!E9", smt[0] - cor[0], "pct"),
          ("how far the submitted South-South share is from the correct one", f"={A}!D10-{A}!E10", smt[1] - cor[1], "pct"),
          ("what the submitted shares add up to", f"={A}!D13", sum(smt), "pct")]
    run(m, "Measure how wrong the colleague's sheet is", [
        "Open the '4.10 Audit Case' sheet (tab after the module sheets). Column D is submitted, column E is recomputed from tDash25.",
        "Count the problems: =COUNTIF('4.10 Audit Case'!F9:F12,\"ERROR\").",
        "Measure each error: submitted − correct, row by row.",
        "A sheet that looks finished can still be wrong: never forward it untested."], it)
    m.tf("If a sheet's formatting looks professional, its numbers can be trusted.", False, "Every share on the audit sheet is wrong.")

    slide(m, "4.10.2")
    it = [("the submitted total (C13)", f"={A}!C13", sub, N),
          ("how much the submitted total leaves out", f"=SUM(tDash25[Sales])-{A}!C13", tot - sub, N),
          ("the correct total of the four zones", f"=SUM({A}!C9:C12)", tot, N),
          ("the South-East sales the total leaves out (C12)", f"={A}!C12", float(zn.iloc[3]), N),
          ("how many cells the submitted total adds", f"=COUNT({A}!C9:C11)", 3, "int"),
          ("how many cells it should add", f"=COUNT({A}!C9:C12)", 4, "int"),
          ("how many times too small the submitted total is (correct ÷ submitted, 2 decimals)",
           f"=ROUND(SUM({A}!C9:C12)/{A}!C13,2)", round(tot / sub, 2), "dec2"),
          ("the South-West share with the correct total", f"={A}!C9/SUM({A}!C9:C12)", cor[0], "pct"),
          ("the South-South share with the correct total", f"={A}!C10/SUM({A}!C9:C12)", cor[1], "pct"),
          ("the North-Central share with the correct total", f"={A}!C11/SUM({A}!C9:C12)", cor[2], "pct")]
    run(m, "Trace the total and size error 1", [
        "Click C13 on the audit sheet › Formulas › Trace Precedents: the blue box covers C9:C11 only.",
        "Compare with the control total from the ledger: =SUM(tDash25[Sales]).",
        "Formulas › Trace Dependents on C13: arrows to D9 and D10 show which shares inherit the error.",
        "Formulas › Remove Arrows when done."], it)
    m.do([("On the audit sheet click C13 › Formulas › Trace Precedents, then Trace Dependents.",
           "The precedent box covers C9:C11 (South-East is missing); arrows run to D9 and D10.")])

    slide(m, "4.10.3")
    it = [("the value in D11 (a typed number)", f"={A}!D11", 0.15, "pct"),
          ("the value in D12 as submitted", f"={A}!D12", 1.0, "pct"),
          ("how far the typed D11 is from the correct share", f"=ABS({A}!D11-{A}!E11)", abs(0.15 - cor[2]), "pct"),
          ("how far D12 is from the correct share", f"=ABS({A}!D12-{A}!E12)", abs(1 - cor[3]), "pct"),
          ("D12 once the $ is restored but the total is still wrong", f"={A}!C12/{A}!C13", float(zn.iloc[3] / sub), "pct"),
          ("D11 rewritten as a formula while the total is still wrong", f"={A}!C11/{A}!C13", float(zn.iloc[2] / sub), "pct"),
          ("D12 after all three fixes", f"={A}!C12/SUM({A}!C9:C12)", cor[3], "pct"),
          ("D11 after all three fixes", f"={A}!C11/SUM({A}!C9:C12)", cor[2], "pct"),
          ("the gap between the typed D11 and the formula it should hold with the old total", f"=ABS({A}!D11-{A}!C11/{A}!C13)",
           abs(0.15 - zn.iloc[2] / sub), "pct")]
    run(m, "Expose errors 2 and 3 with Show Formulas", [
        "On the audit sheet press Ctrl+` (Show Formulas): D11 shows 0.15, a typed number, not a formula.",
        "D12 shows =C12/C12: the total lost its $ when the formula was copied down, so it divides by itself.",
        "Select D12 › Formulas › Evaluate Formula › Evaluate: watch C12/C12 become 1.",
        "Press Ctrl+` again to return to values."], it)
    m.mc("D12 should divide C12 by ...", ["$C$13, the fixed total", "C12", "C13 without $", "D13"], "A",
         "An absolute reference keeps pointing at the total when copied.")
    m.do([("Fix the three errors on '4.10 Audit Case': the total in C13, the typed share in D11 and the copied formula in D12.",
           "Column F reads OK on all four rows and D13 shows 100%.")])

    slide(m, "4.10.4")
    it = [("rows reading OK on the audit sheet before fixing", f'=COUNTIF({A}!F9:F12,"OK")', 0, "int"),
          ("what the correct shares add up to", f"=SUM({A}!E9:E12)", 1.0, "pct"),
          ("rows within 5 points of the correct share", f"=SUMPRODUCT(--(ABS({A}!D9:D12-{A}!E9:E12)<0.05))",
           sum(abs(a - b) < 0.05 for a, b in zip(smt, cor)), "int"),
          ("rows within 10 points of the correct share", f"=SUMPRODUCT(--(ABS({A}!D9:D12-{A}!E9:E12)<0.1))",
           sum(abs(a - b) < 0.1 for a, b in zip(smt, cor)), "int"),
          ("rows within 1 point of the correct share", f"=SUMPRODUCT(--(ABS({A}!D9:D12-{A}!E9:E12)<0.01))",
           sum(abs(a - b) < 0.01 for a, b in zip(smt, cor)), "int"),
          ("the largest submitted share", f"=MAX({A}!D9:D12)", max(smt), "pct"),
          ("the smallest submitted share", f"=MIN({A}!D9:D12)", min(smt), "pct"),
          ("how many submitted shares are 100% or more", f'=COUNTIF({A}!D9:D12,">=1")', 1, "int"),
          ("the largest correct share", f"=MAX({A}!E9:E12)", max(cor), "pct"),
          ("the difference between the submitted and correct share totals", f"={A}!D13-{A}!E13", sum(smt) - 1, "pct")]
    run(m, "Watch the checks while you fix", [
        "Formulas › Error Checking: Excel flags C13 with 'Formula omits adjacent cells' (the green triangle).",
        "Formulas › Watch Window › Add Watch: C13, D13 and F9:F12 on the audit sheet.",
        "Build tolerance checks: =SUMPRODUCT(--(ABS(D9:D12−E9:E12)<0.05)) counts rows close enough.",
        "Fix one error at a time and watch the counts change."], it)
    m.do([("Formulas › Watch Window › Add Watch: the audit sheet's C13 and D13. Then fix C13.",
           "The Watch Window shows C13 change to the control total while you stay on this sheet.")])

    slide(m, "4.10.5")
    pl = lambda g: tot * (1 + g)  # noqa: E731
    it = [("the FY2026 plan at 12% growth", "=SUM(tDash25[Sales])*1.12", pl(0.12), N),
          ("the extra sales the 12% growth asks for", "=SUM(tDash25[Sales])*0.12", tot * 0.12, N)]
    it += [(f"the FY2026 plan at {g}% growth", f"=SUM(tDash25[Sales])*(1+{g}%)", pl(g / 100), N) for g in (15, 10, 8, 20)]
    it += [(f"the {z} FY2026 plan at 12% growth", f"={zs(z)}*1.12", float(zn[z]) * 1.12, N) for z in ZONES[:3]]
    it += [("the FY2026 plan if sales fall 5%", "=SUM(tDash25[Sales])*(1-5%)", pl(-0.05), N)]
    run(m, "Protect the plan so only the input can change", [
        "Put the growth assumption in its own yellow cell; the plan = SUM(tDash25[Sales]) × (1 + growth).",
        "Select the growth cell › Ctrl+1 › Protection › untick Locked.",
        "Review › Protect Sheet (practice without a password): the plan formula is now locked, the growth cell is not.",
        "Workbook structure: Review › Protect Workbook. Confidentiality: File › Info › Encrypt with Password."], it)
    m.do([("Type 12% in a cell, unlock it (Ctrl+1 › Protection), write =SUM(tDash25[Sales])*(1+that cell) next to it, then "
           "Review › Protect Sheet. Try typing in both cells.",
           "The plan cell refuses edits; the growth cell accepts them and the plan updates.")])
    m.tf("Sheet protection keeps the file's data confidential.", False, "Only encryption with a password protects confidentiality.")

    slide(m, "4.10.6")
    it = [("hours a year saved if a 25-minute monthly task becomes a 1-minute macro", "=(25-1)*12/60", 4.8, "dec2"),
          ("hours a year saved if a 40-minute weekly task becomes 2 minutes", "=(40-2)*52/60", round(38 * 52 / 60, 2), "dec2"),
          ("hours a year saved for a 15-minute daily task (250 working days) that becomes 1 minute", "=(15-1)*250/60",
           round(14 * 250 / 60, 2), "dec2"),
          ("hours a year saved for a 90-minute monthly task that becomes 5 minutes", "=(90-5)*12/60", round(85 * 12 / 60, 2), "dec2"),
          ("hours a year saved for a 30-minute weekly task that becomes 3 minutes", "=(30-3)*52/60", round(27 * 52 / 60, 2), "dec2"),
          ("hours a year saved for a 10-minute daily task (250 days) that becomes 30 seconds", "=(10-0.5)*250/60",
           round(9.5 * 250 / 60, 2), "dec2"),
          ("months until 6 hours spent building a macro are paid back, if it saves 24 minutes a month", "=6*60/24", 15, "dec2"),
          ("months to pay back 3 hours of building if it saves 45 minutes a month", "=3*60/45", 4, "dec2"),
          ("hours a year saved for a 60-minute quarterly task that becomes 2 minutes", "=(60-2)*4/60", round(58 * 4 / 60, 2), "dec2"),
          ("months to pay back 10 hours of building if it saves 2 hours a month", "=10/2", 5, "dec2")]
    run(m, "Decide whether a task is worth recording as a macro", [
        "Time saved a year = (manual minutes − macro minutes) × times a year ÷ 60.",
        "Payback = build time ÷ time saved per month.",
        "Record it: View › Macros › Record Macro, do the steps once, Stop Recording; save as .xlsm.",
        "Alt+F11 shows the recorded VBA, like the code on the slide."], it)
    m.pick("Which file type keeps a recorded macro?", [".xlsx", ".xlsm", ".csv"], ".xlsm", "A .xlsx copy drops the macro.")
    m.do([("View › Macros › Record Macro, name Refresh_And_Export_Report. Data › Refresh All, then export the 4.8 Report Writing "
           "sheet as PDF. Stop Recording. Alt+F11 to view the code.", "The code shows RefreshAll and ExportAsFixedFormat.")])
    m.yn("A file from an unknown sender asks you to enable macros. Should you?", "No", "Macros are a common route for malware.")

    slide(m, "4.10.7")
    it = [("days between the last test (15 Jan 2024) and 15 Apr 2024", "=DATE(2024,4,15)-DATE(2024,1,15)", 91, "int"),
          ("the status on 15 Apr 2024 if tests are due every 90 days",
           '=IF(DATE(2024,4,15)-DATE(2024,1,15)>90,"Overdue","OK")', "Overdue", "text"),
          ("days between the last test and 1 Mar 2024", "=DATE(2024,3,1)-DATE(2024,1,15)", 46, "int"),
          ("the status on 1 Mar 2024 with a 90-day rule", '=IF(DATE(2024,3,1)-DATE(2024,1,15)>90,"Overdue","OK")', "OK", "text"),
          ("days between the last test and 30 Jun 2024", "=DATE(2024,6,30)-DATE(2024,1,15)", 167, "int"),
          ("the status on 30 Jun 2024 with a 180-day rule", '=IF(DATE(2024,6,30)-DATE(2024,1,15)>180,"Overdue","OK")', "OK", "text"),
          ("days between a test on 2 Oct 2023 and 15 Jan 2024", "=DATE(2024,1,15)-DATE(2023,10,2)", 105, "int"),
          ("the status of that macro on 15 Jan 2024 with a 90-day rule", '=IF(DATE(2024,1,15)-DATE(2023,10,2)>90,"Overdue","OK")',
           "Overdue", "text"),
          ("days between the last test and 31 Dec 2024", "=DATE(2024,12,31)-DATE(2024,1,15)", 351, "int"),
          ("the status on 31 Dec 2024 with a 365-day rule", '=IF(DATE(2024,12,31)-DATE(2024,1,15)>365,"Overdue","OK")', "OK", "text")]
    run(m, "Keep the automation log current", [
        "Log each macro: name, purpose, owner, inputs, outputs, schedule, last test date.",
        "Days since the last test = today's date − last test date (here typed with DATE so the answer is fixed).",
        "Status: =IF(days > rule, \"Overdue\", \"OK\"). Re-test and update the log when it is overdue.",
        "Keep the log on a sheet called Automation_Log inside the workbook."], it)
    m.open("Write the documentation log entry for the macro you recorded in 4.10.6 (name, purpose, owner, inputs, outputs, last "
           "test, what to do if it fails).",
           "Name: Refresh_And_Export_Report. Purpose: monthly refresh and PDF of the report. Owner: reporting analyst. Inputs: the "
           "data connections. Output: Report.pdf. Tested: 2024-01-15. If it fails: run Refresh All by hand, check the data path, "
           "export the PDF manually.")
