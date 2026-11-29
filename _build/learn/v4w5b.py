"""Edition 4 · Week 5 · P.3 Capstone 1: SuperMart Retail Analytics (tutor practical + YOUR TURN per slide)."""
from __future__ import annotations

import pandas as pd

from v4w5k import (A24, B25, BASK, CATS, E, F, N, QS, RET, SEGS, SKU, SM, STO, ZONES, I, cnt, cnts, depth, fn, marg,
                   mask, p_, rows, run, s_, slide, sm, sm1, av)

BANDS = [("0%", [("Discount", 0)]), ("1-20%", [("Discount", ">", 0), ("Discount", "<=", 0.2)]),
         ("21-40%", [("Discount", ">", 0.2), ("Discount", "<=", 0.4)]), (">40%", [("Discount", ">", 0.4)])]


def whatif(cap, loss, cat="Furniture"):
    x = B25
    hit = (x.Discount > cap) & ((x.Category == cat) if cat else True)
    new = x.Sales / (1 - x.Discount) * (1 - cap)
    return float((hit * ((x.Profit + new - x.Sales) * (1 - loss) - x.Profit)).sum()), int(hit.sum())


def wfx(cap, loss, cat="Furniture"):
    c = f'*(tSM[Category]="{cat}")' if cat else ""
    keep = f"*{1 - loss:g}" if loss else ""
    body = (f"(tSM[Profit]+tSM[Sales]/(1-tSM[Discount])*{1 - cap:g}-tSM[Sales]){keep}-tSM[Profit]" if loss
            else f"tSM[Sales]/(1-tSM[Discount])*{1 - cap:g}-tSM[Sales]")
    f = f"ROUND(SUMPRODUCT((tSM[Year]=2025){c}*(tSM[Discount]>{cap:g})*({body})),0)"
    return E(f, int(round(whatif(cap, loss, cat)[0])))


def m53(m, k):
    # ------------------------------------------------------------ P.3.1
    slide(m, "P.3.1")
    gr = lambda *c: s_(2025, *c) / s_(2024, *c) - 1  # noqa: E731
    it = [I(f"sales growth in {c}, FY2025 vs FY2024", gr(("Category", c)), "pct") for c in CATS[:2]]
    it += [I(f"sales growth in {c}", gr(("Category", c)), "pct") for c in CATS[2:]]
    it += [I(f"sales growth in the {z} zone", gr(("Zone", z)), "pct") for z in ZONES]
    it += [I(f"sales growth in the {g} segment", gr(("Segment", g)), "pct") for g in SEGS]
    run(m, "Break the headline growth down for the success criteria", [
        "The board's question: sales grew 20.4%, so why did margin fall? First check where the growth came from.",
        "Growth for one group = FY2025 sales ÷ FY2024 sales − 1, with the same group condition in both SUMIFS.",
        "=SUMIFS(tSM[Sales],tSM[Year],2025,tSM[Category],\"Furniture\")/SUMIFS(tSM[Sales],tSM[Year],2024,tSM[Category],\"Furniture\")-1.",
        "Success criterion: every number in the memo traces to a cell like this one."], it)
    m.mc("Which is a good success criterion for Capstone 1?",
         ["The board takes a pricing decision using numbers that reconcile to the ledger", "The dashboard has 12 charts",
          "Every cell is coloured", "The file is under 5 MB"], "A", "Success is a decision supported by verified numbers.")

    # ------------------------------------------------------------ P.3.2
    slide(m, "P.3.2")
    it = [I(f"products in the {CATS[0]} category", cnt("tSKU", ("Category", CATS[0]))),
          I("FY2025 lines per order, lines ÷ baskets, to 2 decimals", (cnt("tSM", ("Year", 2025)) / rows("tBasket")).rnd(2), "dec2")]
    it += [I(f"products in the {c} category", cnt("tSKU", ("Category", c))) for c in CATS[1:]]
    it += [I("products that sold in FY2025", cnt("tSKU", ("Sales_2025", ">", 0))),
           I("products that sold in FY2024", cnt("tSKU", ("Sales_2024", ">", 0)))]
    it += [I(f"stores in the {z} zone", cnt("tStores", ("Zone", z))) for z in ZONES]
    it.append(I("the total floor area of the 12 stores in m²", fn("SUM", "tStores", "Floor_Area_sqm", int(STO.Floor_Area_sqm.sum()))))
    run(m, "Write the grain and scale of each source", [
        "Grain = what one row means. tSM: one sales line. tBasket: one order. tSKU: one product. tStores: one store.",
        "Scale: count rows per group, e.g. =COUNTIF(tSKU[Category],\"Furniture\").",
        "Lines are not orders: FY2025 lines ÷ FY2025 baskets shows about 2 lines per order.",
        "Write the inventory in the README so nobody counts lines as orders."], it)
    m.tf("FY2025 orders can be counted with COUNTIF(tSM[Year],2025).", False,
         "That counts lines. Orders need a distinct count of Order_ID (or the basket table).")

    # ------------------------------------------------------------ P.3.3
    slide(m, "P.3.3")
    rc = lambda col, pat: cnt("tReturns", (col, pat))  # noqa: E731
    it = [I("Sales cells typed as text starting with ₦", rc("Sales", "₦*")),
          I("Discount cells typed as text ending in %", rc("Discount", "*%")),
          I("Zone cells with a leading space", rc("Zone", " *")),
          I("Zone cells with a trailing space", rc("Zone", "* ")),
          I("Category cells spelled Office Supply", rc("Category", "Office Supply")),
          I("Category cells spelled Office-Supplies", rc("Category", "Office-Supplies")),
          I("Category cells spelled Technolgy", rc("Category", "Technolgy")),
          I("Category cells spelled Furnitre", rc("Category", "Furnitre")),
          I("Order_Date cells written with slashes, like 14/05/2025", rc("Order_Date", "*/*")),
          I("Order_Date cells written like 04-May-2025", rc("Order_Date", "??-???-????")),
          I("Order_Date cells written with dots, like 2025.06.10", rc("Order_Date", "????.??.??")),
          I("Customer_Name cells holding the placeholder N/A", rc("Customer_Name", "N/A"))]
    run(m, "Count each defect before you fix it", [
        "Each defect gets a named Power Query step and a row count in the defect log.",
        "Count text money: =COUNTIF(tReturns[Sales],\"₦*\") (the * wildcard means 'anything after').",
        "Count padded text: \" *\" finds a leading space, \"* \" a trailing space.",
        "COUNTIF ignores case, so 'technology' and 'Technology' count together: count spelling variants one by one."], it, n=10)
    m.tip("Your counts on the raw file can be a little higher than the slide's defect log (234 vs 231 text Sales): the log was "
          "counted after the 60 duplicate rows were removed, and some duplicates carry the same defect.")
    m.mc("Why must duplicates be removed on all columns, not on Order_ID alone?",
         ["One order has several lines", "Order_ID is text", "Power Query cannot use Order_ID", "It is faster"], "A",
         "De-duplicating on Order_ID would delete genuine lines.")

    # ------------------------------------------------------------ P.3.4
    slide(m, "P.3.4")
    att = lambda sid: s_(2025, ("Store_ID", sid)) / sm("tStores", "Annual_Target_2025", ("Store_ID", sid))  # noqa: E731
    nm = dict(zip(STO.Store_ID, STO.Store_Name))
    it = [I(f"target attainment for {nm[s]}", att(s), "pct") for s in STO.Store_ID]
    run(m, "Compute target attainment store by store", [
        "Attainment = Sum of Sales ÷ Sum of Annual_Target_2025, store by store (the model links the tables on Store_ID).",
        "In cells: SUMIFS of FY2025 sales for ST01 ÷ SUMIFS of tStores[Annual_Target_2025] for ST01.",
        "Discount depth is sales-weighted too: SUMPRODUCT of discount × sales ÷ sales.",
        "Format every ratio as a percentage with one decimal."], it, n=9)
    m.pick("Discount depth should be calculated as ...", ["AVERAGE of Discount", "Σ(Discount × Sales) ÷ Σ Sales",
                                                         "MAX of Discount"], "Σ(Discount × Sales) ÷ Σ Sales",
           "Sales-weighted: a ₦5m line counts more than a ₦500 line.")

    # ------------------------------------------------------------ P.3.5
    slide(m, "P.3.5")
    b = BASK
    it = [I("the mean lines per FY2025 order, to 2 decimals", fn("AVERAGE", "tBasket", "Lines", float(b.Lines.mean())).rnd(2), "dec2"),
          I("the share of orders with 2 or more categories", cnt("tBasket", ("Categories", ">=", 2)) / rows("tBasket"), "pct"),
          I("the most common number of lines per order", fn("MODE.SNGL", "tBasket", "Lines", int(b.Lines.mode()[0]))),
          I("how many times larger the mean basket is than the median, to 1 decimal",
            E("ROUND(AVERAGE(tBasket[Basket_Value])/MEDIAN(tBasket[Basket_Value]),1)",
              round(b.Basket_Value.mean() / b.Basket_Value.median(), 1)), "dec2"),
          I("the 90th percentile basket value", E("PERCENTILE.INC(tBasket[Basket_Value],0.9)", float(b.Basket_Value.quantile(0.9))), N),
          I("orders worth ₦1,000,000 or more", cnt("tBasket", ("Basket_Value", ">=", 1000000))),
          I("single-line orders", cnt("tBasket", ("Lines", 1))),
          I("the mean value of single-line orders", av("tBasket", "Basket_Value", ("Lines", 1)), N),
          I("the mean value of orders with 2 or more categories", av("tBasket", "Basket_Value", ("Categories", ">=", 2)), N),
          I("the share of orders with all 3 categories", cnt("tBasket", ("Categories", 3)) / rows("tBasket"), "pct"),
          I("the share of FY2025 sales in orders of ₦1,000,000 or more",
            sm1("tBasket", "Basket_Value", ("Basket_Value", ">=", 1000000)) / fn("SUM", "tBasket", "Basket_Value", int(b.Basket_Value.sum())), "pct")]
    run(m, "Profile the baskets from the order table", [
        "tBasket has one row per FY2025 order: Lines, Basket_Value and Categories.",
        "Typical order: =AVERAGE(tBasket[Lines]) and =MODE.SNGL(tBasket[Lines]).",
        "Cross-category buying: =COUNTIF(tBasket[Categories],\">=2\")/ROWS(tBasket).",
        "Compare the mean basket with the median: a big gap means a few large orders pull the mean up."], it, n=9)
    m.mc("The mean basket is about 2.9 times the median. This means ...",
         ["a few very large orders pull the mean up", "most orders are large", "the data has errors", "the median is wrong"], "A",
         "Right-skewed values: report the median as the typical basket.")

    # ------------------------------------------------------------ P.3.6
    slide(m, "P.3.6")
    it = []
    for lab, cr in BANDS:
        it.append(I(f"FY2025 profit in the {lab} discount band", p_(2025, *cr), N))
        it.append(I(f"the FY2025 margin in the {lab} band", marg(2025, *cr), "pct"))
    it += [I(f"the {lab} band's share of FY2025 sales", s_(2025, *cr) / s_(2025), "pct") for lab, cr in BANDS]
    it.append(I("FY2025 lines discounted above 20%", cnt("tSM", ("Year", 2025), ("Discount", ">", 0.2))))
    it.append(I("the FY2025 profit lost on lines discounted above 20%", p_(2025, ("Discount", ">", 0.2)), N))
    run(m, "Split FY2025 profit by discount band", [
        "Bands: 0%, 1-20%, 21-40% and above 40%. Each band is two Discount conditions inside SUMIFS.",
        "Profit in the 1-20% band: SUMIFS(tSM[Profit],tSM[Year],2025,tSM[Discount],\">0\",tSM[Discount],\"<=0.2\").",
        "Margin per band = band profit ÷ band sales; share = band sales ÷ all FY2025 sales.",
        "Read the result: the deep bands lose money on every naira sold."], it, n=10)
    bt = pd.DataFrame({"Band": [b for b, _ in BANDS], "Above": [-0.01, 0, 0.2, 0.4], "Up_To": [0, 0.2, 0.4, 1]})
    PF = '=SUMIFS(tSM[Profit],tSM[Year],2025,tSM[Discount],">"&[@Above],tSM[Discount],"<="&[@Up_To])'
    t = m.table(bt, "tBands", "SuperMart FY2025 profit by discount band", fmts={"Above": "pct", "Up_To": "pct"},
                calc={"Profit": (PF, N, [float(p_(2025, *c).v) for _, c in BANDS])},
                label="tBands: one live SUMIFS per band (discount above the lower edge, up to the upper edge), the source of the chart")
    m.chart("column", [{"name": "Profit", "categories": t.ref("Band"), "values": t.ref("Profit"), "gap": 50,
                        "points": [{"fill": {"color": "#B23A48" if p_(2025, *c).v < 0 else "#1B998B"}} for _, c in BANDS]}],
            "Lines discounted above 20% lose money (red)", "", "FY2025 profit (₦)", rows=15, size=(620, 260), legend=False,
            y_fmt="#,##0,,\"m\"")
    m.yn("Rate effect −1.19 points, mix effect +0.51 points. Is the margin fall mainly about product mix?", "No",
         "The rate effect dominates: margins fell inside categories (pricing), not because of the mix.")

    # ------------------------------------------------------------ P.3.7
    slide(m, "P.3.7")
    it = [I("products with no sale in FY2025", cnt("tSKU", ("Sales_2025", 0))),
          I("products sold in FY2024 but not in FY2025, the anti join", cnt("tSKU", ("Sales_2024", ">", 0), ("Sales_2025", 0))),
          I("loss-making products in FY2025", cnt("tSKU", ("Profit_2025", "<", 0))),
          I("the combined FY2025 loss of loss-making products", sm1("tSKU", "Profit_2025", ("Profit_2025", "<", 0)), N),
          I("products new in FY2025, no sale in FY2024", cnt("tSKU", ("Sales_2024", 0), ("Sales_2025", ">", 0)))]
    it += [I(f"loss-making {c} products in FY2025", cnt("tSKU", ("Category", c), ("Profit_2025", "<", 0))) for c in CATS]
    it += [I(f"{c} products with no FY2025 sale", cnt("tSKU", ("Category", c), ("Sales_2025", 0))) for c in CATS]
    it.append(I("loss-making products in FY2024", cnt("tSKU", ("Profit_2024", "<", 0))))
    run(m, "Find slow movers and loss-makers with an anti join", [
        "tSKU lists every product with its FY2024 and FY2025 sales and profit.",
        "No sale in FY2025: =COUNTIF(tSKU[Sales_2025],0).",
        "Anti join, sold last year but not this year: COUNTIFS with Sales_2024 \">0\" and Sales_2025 = 0.",
        "Loss-makers: COUNTIF(... \"<0\") counts them and SUMIF adds up their loss."], it, n=9)
    m.mc("A left anti join between the product list and FY2025 sales returns ...",
         ["products with no FY2025 sale", "products sold in both years", "every product", "only new products"], "A",
         "Anti join: rows in the left table with no match in the right table.")

    # ------------------------------------------------------------ P.3.8
    slide(m, "P.3.8")
    order = ["Abuja - Wuse", "Onitsha - Main Market"] + [s for s in STO.Store_Name if s not in ("Abuja - Wuse", "Onitsha - Main Market")]
    it = [I(f"FY2025 profit for {s}", p_(2025, ("Store_Name", s)), N) for s in order]
    run(m, "Rank the stores by FY2025 profit", [
        "The store ranking is a sorted bar chart of FY2025 profit by store.",
        "One bar: =SUMIFS(tSM[Profit],tSM[Year],2025,tSM[Store_Name],\"Abuja - Wuse\").",
        "Compute every store, then sort largest to smallest; loss-makers go red.",
        "Compare with attainment from P.3.4: a store can hit its sales target and still lose money."], it, n=9)
    sp = sorted(((float(p_(2025, ("Store_Name", s)).v), s) for s in STO.Store_Name), reverse=True)
    t = m.table(pd.DataFrame({"Store_Name": [s for _, s in sp]}), "tStoreP", "SuperMart FY2025 profit by store, sorted",
                calc={"Profit_2025": ("=SUMIFS(tSM[Profit],tSM[Year],2025,tSM[Store_Name],[@Store_Name])", N, [v for v, _ in sp])},
                label="tStoreP: the store ranking as a live table (sorted largest first), the source of the bar chart")
    m.chart("bar", [{"name": "Profit", "categories": t.ref("Store_Name"), "values": t.ref("Profit_2025"), "gap": 40,
                     "points": [{"fill": {"color": "#B23A48" if v < 0 else "#9AA5B1"}} for v, _ in sp]}],
            "Five stores lost money in FY2025 (red)", "", "", rows=18, size=(720, 340), legend=False, y_fmt="#,##0,,\"m\"")
    m.tf("A store that reached 105% of its sales target cannot be loss-making.", False,
         "Benin City - Ring Road reached 105.3% and still lost money.")

    # ------------------------------------------------------------ P.3.9
    slide(m, "P.3.9")
    it = [I("the extra FY2025 profit from capping Furniture discounts at 20%, no volume lost", wfx(0.2, 0), N),
          I("the extra profit with the 20% Furniture cap if 25% of re-priced volume is lost", wfx(0.2, 0.25), N),
          I("the extra profit with the 20% Furniture cap if 50% of volume is lost", wfx(0.2, 0.5), N),
          I("the extra profit with the 20% Furniture cap if 10% of volume is lost", wfx(0.2, 0.1), N),
          I("the extra profit with a 30% Furniture cap, no volume lost", wfx(0.3, 0), N),
          I("the extra profit with a 20% cap on Office Supplies instead, no volume lost", wfx(0.2, 0, "Office Supplies"), N),
          I("the extra profit with a 20% cap on Technology instead, no volume lost", wfx(0.2, 0, "Technology"), N),
          I("the extra profit with a 20% cap on every category, no volume lost", wfx(0.2, 0, None), N),
          I("the extra profit with a 20% cap on every category if 50% of volume is lost", wfx(0.2, 0.5, None), N),
          I("FY2025 Furniture lines that the 20% cap re-prices", cnts("tSM", ("Category", "Furniture"), ("Discount", ">", 0.2), ("Year", 2025)))]
    run(m, "Size the recommendation as a range, not one number", [
        "Re-price each Furniture line discounted above 20%: new sales = Sales ÷ (1 − Discount) × 0.8.",
        "Extra profit per line = new sales − old sales (cost does not change). Add them with SUMPRODUCT.",
        "If some customers walk away, keep only (1 − volume lost) of the new line profit and lose the old profit on the rest.",
        "Show the result for 0%, 25% and 50% volume lost: the memo quotes the range with its assumption."], it)
    m.mc("Why is the effect shown at 0%, 25% and 50% volume lost?", ["The volume response is an assumption, so show a range",
                                                                    "To fill the table", "Excel needs three values",
                                                                    "The board asked for three numbers"], "A",
         "Show the effect as a range with its assumption, never one confident number.")

    # ------------------------------------------------------------ P.3.10
    slide(m, "P.3.10")
    tot = s_(2025)
    parts = lambda col, vals, f=s_: E("+".join(f(2025, (col, v)).f for v in vals), sum(f(2025, (col, v)).v for v in vals), False)  # noqa: E731
    ps = parts("Category", CATS)
    it = [I("FY2025 category sales added up, minus total FY2025 sales", ps - tot),
          I("the verdict: Pass if baskets and product list agree on FY2025 sales",
            E('IF(ABS(SUM(tBasket[Basket_Value])-SUM(tSKU[Sales_2025]))<0.5,"Pass","Fail")', "Pass"), "text"),
          I("FY2025 quarter sales added up, minus total FY2025 sales", parts("Quarter", QS) - tot),
          I("FY2025 zone sales added up, minus total FY2025 sales", parts("Zone", ZONES) - tot),
          I("FY2025 segment profit added up, minus total FY2025 profit", parts("Segment", SEGS, p_) - p_(2025)),
          I("FY2025 category lines added up, minus the FY2025 line count",
            E("+".join(cnt("tSM", ("Year", 2025), ("Category", c)).f for c in CATS), len(B25), False) - cnt("tSM", ("Year", 2025))),
          I("the what-if margin with the cap at 25% volume lost, an estimate",
            (p_(2025) + wfx(0.2, 0.25)) / (s_(2025) + E("ROUND(SUMPRODUCT((tSM[Year]=2025)*(tSM[Category]=\"Furniture\")*(tSM[Discount]>0.2)*(tSM[Sales]/(1-tSM[Discount])*0.8*0.75-tSM[Sales])),0)",
                                                      int(round(float((((B25.Category == 'Furniture') & (B25.Discount > 0.2)) * (B25.Sales / (1 - B25.Discount) * 0.8 * 0.75 - B25.Sales)).sum()))))),
            "pct"),
          I("the verdict: Pass if the basket table holds all 3,312 FY2025 lines", E('IF(SUM(tBasket[Lines])=3312,"Pass","Fail")', "Pass" if BASK.Lines.sum() == 3312 else "Fail"), "text")]
    run(m, "Prove the pack adds up before handover", [
        "Every breakdown must add back to the headline: categories, quarters, zones and segments.",
        "Add the parts with + and subtract the total: the result must be 0.",
        "Compare two independent tables too (baskets and product list) with an IF verdict.",
        "Label estimates as estimates: the what-if margin is not a measured figure."], it, need=5)
    m.mc("The category parts add up to ₦100 less than the total. What does that suggest?",
         ["Some FY2025 lines have a category outside the three, or a typo", "Rounding in Excel", "Nothing: ₦100 is small",
          "The total is wrong"], "A", "A non-zero difference always has a cause: find it before handover.")
    m.yn("All checks pass on your laptop. Should you still open the file on a second machine before handover?", "Yes",
         "Charts, fonts and the ₦ symbol can break on another machine.")
