"""Week 1 INTERACTIVE blocks: one tailored live demo per topic (tutor-only).

Each entry adds live=[LV(...)] to a topic: a small grid of blue input cells, red cells to correct, orange typed values,
green live formulas, dropdowns and conditional formats, plus numbered steps (do -> the class sees).
Numbers quoted in the steps are computed here from the same rows the topic shows, so the text agrees with the cells."""
import pandas as pd

from ikit import BAR, C, H, HL, IN, L, LV, N, OUT, TY, n0, ng
from w1 import MODULES


def _topic(code):
    for m in MODULES:
        for t in m["topics"]:
            if t["code"] == code:
                return t
    raise KeyError(code)


def B(code, k=1):
    """The k-th data block of a topic as a DataFrame (exactly what is on the sheet)."""
    blocks = [b for b in (_topic(code).get("data") or []) if isinstance(b, dict)]
    rows = blocks[k - 1]["rows"]
    return pd.DataFrame(rows[1:], columns=[str(c) for c in rows[0]])


def row_of(df, mask):
    """1-based data-row number of the first row matching mask (for {Field@k} tokens)."""
    return int(df.index[mask][0]) + 1


def pc(x, d=0):
    return f"{x:.{d}%}"


def SP(v, n=4, **k):
    """A bold label merged across n columns."""
    return L(v, span=n, **k)


def CHK(f):
    """A live ✔ / ✘ check cell."""
    return OUT(f, wrap=False)


def tick(inp, ans):
    return f'=IF({inp}="","",IF({inp}="{ans}","✔ right","✘ think again"))'


I = {}

# ============================================================================================================== 1.1
d = B("1.1.1")
_vc = d.Store.value_counts()
_top, _topn = _vc.index[0], int(_vc.iloc[0])
_stores = sorted(d.Store.unique())
I["1.1.1"] = [LV("Guess first, then count", [
    [SP("Class guess: which store appears most often in these 25 orders?"), None, None, None, IN(None)],
    [SP("Orders at the guessed store (live)"), None, None, None, OUT('=IF(@F1="","",COUNTIF({Store:},@F1))', "int", ans="")],
    [SP("Answer (click + to open): busiest store"), None, None, None, C(_top), OUT(f'=COUNTIF({{Store:}},"{_top}")', "int")],
], [
    ("Give the class 15 seconds to scan the 25 orders. No formulas. Ask: 'Which store appears most often?'",
     "Several different answers: by eye the list is just facts, nobody can be sure"),
    ("Click @F1, open the dropdown and pick the most popular guess",
     f"@F2 counts that store's orders at once. Store counts here: {', '.join(f'{s} {n}' for s, n in _vc.items())}"),
    ("Pick the second most popular guess in @F1", "A different count. The class compares the two numbers instead of arguing"),
    ("Click the + in the left margin beside the 'Orders at the guessed store' row", f"{_top} with {_topn} orders. Only counting settled it"),
    ("Say: 'The facts did not change. We processed them, and only then did they answer a question'",
     "This is the line between DATA (1.1.1) and INFORMATION (1.1.2)"),
], reset="Reset: select @F1 and press Delete; click the - in the margin to hide the answer again", hide=[3],
    dv=[("@F1", _stores)])]

d = B("1.1.2")
_g = d.groupby("Store").Sales.agg(["sum", "count"]).sort_values("sum", ascending=False)
_bod = d[d.Store == "Bodija"]
_bk = row_of(d, d.OrderID == _bod.loc[_bod.Sales.idxmax(), "OrderID"])
_bmax = int(_bod.Sales.max())
I["1.1.2"] = [LV("A sentence that writes itself from the data", [
    [SP("Store (pick one)"), None, None, None, IN("Lekki")],
    [SP("Orders"), None, None, None, OUT('=COUNTIF({Store:},@F1)', "int")],
    [SP("Sales"), None, None, None, OUT('=SUMIF({Store:},@F1,{Sales:})', "naira")],
    [SP("Share of all 60 orders' sales"), None, None, None, OUT('=@F3/SUM({Sales:})', "pct")],
    [SP("Sentence for the manager"), None, None, None,
     OUT('=@F1&" made "&TEXT(@F4,"0%")&" of sales: ₦"&TEXT(@F3,"#,##0")&" from "&@F2&" orders."', span=8)],
], [
    ("Point at the 60 raw orders, then at the sentence in @F5", "Data on the left; one sentence a manager can read on the right"),
    ("Pick Bodija in @F1", f"Bodija made {pc(_g.loc['Bodija', 'sum'] / d.Sales.sum())} of sales: {ng(_g.loc['Bodija', 'sum'])} "
                           f"from {_g.loc['Bodija', 'count']} orders"),
    ("Pick Garki", f"Garki: {ng(_g.loc['Garki', 'sum'])} from {_g.loc['Garki', 'count']} orders. Same data, a new answer in one click"),
    (f"Pick Bodija again. Then change Bodija's biggest order, {{Sales@{_bk}}} ({ng(_bmax)}), to 0 as if it was refunded",
     f"The sentence drops to {ng(_g.loc['Bodija', 'sum'] - _bmax)}. Information is processed data: change the data and it follows"),
    ("Ask: 'Which part of this is data, and which part is information?'", "Rows on the left = data; the sentence = information"),
], reset=f"Reset: press Ctrl+Z to bring back {ng(_bmax)} in {{Sales@{_bk}}}; set @F1 back to Lekki",
    dv=[("@F1", sorted(_g.index))])]

_items = [("SM-1003 · Laptop · ₦494,000", "Data"), ("Electronics brings 71% of all sales", "Information"),
          ("Qty = 4", "Data"), ("Lekki is the second-best store", "Information"), ("2025-01-05", "Data"),
          ("Fashion sells less than 3% of the total", "Information")]
I["1.1.3"] = [LV("Data or information? Class vote", [
    [H("Card", span=4), None, None, None, H("Class says"), H("Check")]] + [
    [C(s, span=4), None, None, None, IN(None), CHK(tick(f"@F{i}", a))] for i, (s, a) in enumerate(_items, 2)] + [
    [SP("Score"), None, None, None, OUT('=COUNTIF(@G2:@G7,"✔*")&" / 6"')]],
    [("Read card 1 aloud. Hands up: data or information? Pick the majority answer in @F2 from the dropdown",
      "The check cell answers ✔ or ✘ at once"),
     ("Do cards 2 to 6 the same way, one at a time; argue any ✘ before moving on",
      "Facts with no question (an ID, a quantity, a date) are data; a statement that answers a question is information"),
     ("When all six are in, read the score in @F8", "Aim for 6 / 6. A ✘ is the best moment to restate the difference"),
     ("Ask for one more card from the class and say which it is", "For example '19 orders in January' (information: it was counted)")],
    reset="Reset: select @F2:@F7 and press Delete",
    dv=[("@F2:@F7", ["Data", "Information"])],
    cf=[("@G2:@G7", '=LEFT(@G2,1)="✔"', "good"), ("@G2:@G7", '=LEFT(@G2,1)="✘"', "bad")])]

d = B("1.1.4")
_cities = sorted(d.City.unique())
_rate = {c: (d[d.City == c].Status == "Late").mean() for c in _cities}


def _flag(th):
    return [c for c in _cities if _rate[c] > th]


I["1.1.4"] = [LV("Move the threshold, watch the decision", [
    [SP("Add riders where the late rate is above"), None, None, None, IN(0.5, "pct0")],
    [H("City"), H("Deliveries"), H("Late"), H("Late rate"), H("Decision")]] + [
    [C(c), OUT(f'=COUNTIF({{City:}},@B{i})', "int"), OUT(f'=COUNTIFS({{City:}},@B{i},{{Status:}},"Late")', "int"),
     OUT(f'=@D{i}/@C{i}', "pct"), OUT(f'=IF(@E{i}>@F1,"Add riders","OK")')] for i, c in enumerate(_cities, 3)],
    [("Read the rule in @F1: 'add riders where more than 50% of deliveries are late'", f"Decision column: {', '.join(_flag(0.5)) or 'none'} flagged"),
     ("Type 40% in @F1", f"Now {', '.join(_flag(0.4))} turn red. The data did not change; the rule did"),
     ("Type 25% in @F1", f"{', '.join(_flag(0.25)) if _flag(0.25) else 'No city'}: Lagos sits exactly on 25% and stays OK ('above' means more than)"),
     ("Type 60% in @F1", f"Only {', '.join(_flag(0.6))}. Ask: 'Who should set this number: the analyst or the manager?'"),
     ("Answer: the manager sets the target; the analyst makes the data show it", "Analytics supports the decision, it does not make it")],
    reset="Reset: type 50% back in @F1",
    cf=[("@F3:@F6", '=@F3="Add riders"', "bad"), ("@F3:@F6", '=@F3="OK"', "good")])]

d = B("1.1.5")
_all, _mah = d.LOS.mean(), d[d.Ward == "Mahogany"].LOS.mean()
I["1.1.5"] = [LV("Guess vs data", [
    [H("Question", span=4), None, None, None, H("Class guess"), H("Data says"), H("Guess was off by")],
    [C("Average stay, all patients (days)", span=4), None, None, None, IN(None, "dec1"), OUT('=IF(@F2="","?",AVERAGE({LOS:}))', "dec1"),
     OUT('=IF(@F2="","",ABS(@F2-@G2))', "dec1")],
    [C("Average stay, Mahogany ward (days)", span=4), None, None, None, IN(None, "dec1"),
     OUT('=IF(@F3="","?",AVERAGEIF({Ward:},"Mahogany",{LOS:}))', "dec1"), OUT('=IF(@F3="","",ABS(@F3-@G3))', "dec1")],
], [
    ("Before anyone scrolls the data, ask: 'How many days does a patient stay here, on average?'",
     "Take three answers; type the middle one in @F2. Column G stays '?' until a guess is typed"),
    ("Ask: 'And in Mahogany, the surgical ward?' Type the class guess in @F3", "Most groups guess a small difference"),
    ("Point at columns G and H", f"Data says {_all:.1f} days overall and {_mah:.1f} in Mahogany; column H shows how far each guess was"),
    ("Ask: 'Would you staff Mahogany on the guess or on the data?'",
     "That is why we analyse: guesses are cheap but often wrong, and the data takes one formula"),
], reset="Reset: select @F2:@F3 and press Delete")]

d = B("1.1.6")
_it = sorted(d.Item.unique())
_tom = d[d.Item == "Tomatoes (basket)"]
_tmin, _tmax = int(_tom.Price.min()), int(_tom.Price.max())
_yam = d[d.Item == "Yam (tuber)"]
I["1.1.6"] = [LV("Shopping helper: pick an item, see where to buy", [
    [SP("Item"), None, None, None, IN("Tomatoes (basket)")],
    [SP("How many will you buy?"), None, None, None, IN(10, "int")],
    [SP("Cheapest price"), None, None, None, OUT('=MINIFS({Price:},{Item:},@F1)', "naira")],
    [SP("Cheapest market"), None, None, None, OUT('=XLOOKUP(1,({Item:}=@F1)*({Price:}=@F3),{Market:})',
                                                  ans=_tom.loc[_tom.Price.idxmin(), "Market"])],
    [SP("Dearest price"), None, None, None, OUT('=MAXIFS({Price:},{Item:},@F1)', "naira")],
    [SP("Money saved by comparing"), None, None, None, OUT('=(@F5-@F3)*@F2', "naira")],
], [
    ("Ask: 'Who checks prices before buying?' Then point at @F1: Tomatoes (basket), 10 baskets",
     f"Cheapest {ng(_tmin)} at Kurmi, dearest {ng(_tmax)}; comparing saves {ng((_tmax - _tmin) * 10)}"),
    ("Change @F2 to 50 (a restaurant's monthly order)", f"Saving grows to {ng((_tmax - _tmin) * 50)}: the bigger the decision, the more analysis pays"),
    ("Pick Yam (tuber) in @F1 and type 100 in @F2",
     f"Cheapest {ng(_yam.Price.min())} at {_yam.loc[_yam.Price.idxmin(), 'Market']}; saving {ng((_yam.Price.max() - _yam.Price.min()) * 100)}"),
    ("Ask: 'Kurmi wins every item. Should everyone travel to Kano?'",
     "Not if transport costs more than the saving: good analysis adds the missing cost (domain knowledge, 1.1.13)"),
], reset="Reset: set @F1 back to Tomatoes (basket) and @F2 to 10",
    dv=[("@F1", _it), ("@F2", dict(validate="integer", criteria=">", value=0))])]

d = B("1.1.7")
_pay = d.groupby("Payment").Sales.sum().sort_values(ascending=False)
_meth = list(_pay.index)
I["1.1.7"] = [LV("Rank the payment methods before seeing the answer", [
    [H("Payment"), H("Class rank (1 = biggest)"), H("Sales"), H("Real rank"), H("Check")]] + [
    [C(p), IN(None, "int"), OUT(f'=IF(COUNT(@C2:@C5)<4,"?",SUMIF({{Payment:}},@B{i},{{Sales:}}))', "naira"),
     OUT(f'=IF(COUNT(@C2:@C5)<4,"?",RANK.EQ(@D{i},@D2:@D5))', "int"),
     CHK(f'=IF(@C{i}="","",IF(@C{i}=@E{i},"✔","✘"))')] for i, p in enumerate(sorted(_meth), 2)],
    [("Ask: 'Rank cash, card, POS and transfer by the money they bring in, 1 = biggest'. Type the class ranking in @C2:@C5",
      "Columns D and E show '?' until all four ranks are in, so nobody sees the answer early"),
     ("Type the fourth rank", f"Real order: {', '.join(_meth)}. Transfer alone is {pc(_pay.iloc[0] / _pay.sum())}"),
     ("Count the ✔ marks", "Most classes rank cash too high: a common belief the data corrects"),
     ("Ask: 'Card machines cost a monthly fee. What would you advise?'",
      f"Card brings {pc(_pay['Card'] / _pay.sum())}: the data opens a business discussion, which is analytics in an organisation")],
    reset="Reset: select @C2:@C5 and press Delete",
    dv=[("@C2:@C5", dict(validate="integer", criteria="between", minimum=1, maximum=4))],
    cf=[("@F2:@F5", '=@F2="✔"', "good"), ("@F2:@F5", '=@F2="✘"', "bad")])]

_steps = ["Ask the question", "Collect the data", "Clean the data", "Analyse", "Share the answer"]
_shuf = [2, 4, 0, 3, 1]
I["1.1.8"] = [LV("Put the analyst's cycle in order", [
    [H("Step card", span=4), None, None, None, H("Class order (1-5)"), H("Check")]] + [
    [C(_steps[j], span=4), None, None, None, IN(None, "int"), CHK(f'=IF(@F{i}="","",IF(@F{i}={j + 1},"✔","✘"))')]
    for i, j in enumerate(_shuf, 2)] + [
    [SP("Result"), None, None, None, OUT('=IF(COUNTIF(@G2:@G6,"✔")=5,"Cycle complete","Keep going: "&COUNTIF(@G2:@G6,"✔")&" of 5")', span=3)]],
    [("Read the five shuffled cards. Ask: 'What does an analyst do first?'", "Type 1 next to the card the class picks"),
     ("Fill in 2 to 5 the same way", "Each card shows ✔ or ✘; @F7 counts them"),
     ("If 'Analyse' was put before 'Clean', stop there", "Ask what happens if you analyse dirty data (1.3.5 shows it: ' lagos' and 'Lagos' count twice)"),
     ("When it says 'Cycle complete', link each step to a 1.1 topic", "Ask = 1.1.11, Collect = 1.3.2, Clean = 1.3.5, Analyse = 1.1.5, Share = 1.3.10")],
    reset="Reset: select @F2:@F6 and press Delete",
    dv=[("@F2:@F6", dict(validate="integer", criteria="between", minimum=1, maximum=5))],
    cf=[("@G2:@G6", '=@G2="✔"', "good"), ("@G2:@G6", '=@G2="✘"', "bad"),
        ("@F7", '=LEFT(@F7,5)="Cycle"', "good")])]

_jobs = [("Builds a model to predict which customers will leave next quarter", "Scientist"),
         ("Reports last month's sales by store in Excel", "Analyst"),
         ("Runs workshops and draws the new checkout process", "Business"),
         ("Finds why Ibadan deliveries are late, using SQL and a PivotTable", "Analyst"),
         ("Writes the requirements for a new hospital booking system", "Business"),
         ("Trains a machine-learning model on 2 million transactions in Python", "Scientist")]
I["1.1.9"] = [LV("Who does this job? Analyst, Scientist or Business analyst", [
    [H("Job description", span=4), None, None, None, H("Class says"), H("Check")]] + [
    [C(s, span=4, wrap=True), None, None, None, IN(None), CHK(tick(f"@F{i}", a))] for i, (s, a) in enumerate(_jobs, 2)],
    [("Read job 1. Class shouts Analyst, Scientist or Business; pick it in @F2", "✔ or ✘ appears"),
     ("Do jobs 2 to 6", "Clue words: 'what happened / why' = Analyst, 'predict / model' = Scientist, 'process / requirements' = Business"),
     ("Ask: 'Which job is this course training you for?'", "The Analyst rows: Excel, SQL, Power BI")],
    reset="Reset: select @F2:@F7 and press Delete", heights={i: 30 for i in range(2, 8)},
    dv=[("@F2:@F7", ["Analyst", "Scientist", "Business"])],
    cf=[("@G2:@G7", '=LEFT(@G2,1)="✔"', "good"), ("@G2:@G7", '=LEFT(@G2,1)="✘"', "bad")])]

d = B("1.1.10")
_s = list(d.Sales_m)
_h1, _h2 = sum(_s[:6]), sum(_s[6:])
_h2b = _h2 - _s[11] + _s[10]
I["1.1.10"] = [LV("Reveal the steps one at a time, then stress-test the answer", [
    [SP("Show steps up to (type 0 to 5)"), None, None, None, IN(0, "int")],
    [H("Step"), H("What", span=3), None, None, H("Live result")],
    [C("1"), C("Jan-Jun total", span=3), None, None, OUT('=IF(@F1>=1,SUM({Sales_m@1}:{Sales_m@6}),"·")', "dec1")],
    [C("2"), C("Jul-Dec total", span=3), None, None, OUT('=IF(@F1>=2,SUM({Sales_m@7}:{Sales_m@12}),"·")', "dec1")],
    [C("3"), C("Difference", span=3), None, None, OUT('=IF(@F1>=3,SUM({Sales_m@7}:{Sales_m@12})-SUM({Sales_m@1}:{Sales_m@6}),"·")', "dec1")],
    [C("4"), C("% change", span=3), None, None, OUT('=IF(@F1>=4,SUM({Sales_m@7}:{Sales_m@12})/SUM({Sales_m@1}:{Sales_m@6})-1,"·")', "pct")],
    [C("="), C("Answer", span=3), None, None,
     OUT('=IF(@F1>=5,IF(SUM({Sales_m@7}:{Sales_m@12})>SUM({Sales_m@1}:{Sales_m@6}),"Not slowing: sales grew","Slowing: sales fell"),"·")', span=3)],
], [
    ("Ask: 'Are our sales slowing down?' Do not answer. Ask: 'What would we need to know first?'",
     "The steps show '·' while @F1 is 0. Each time the class suggests the next step, raise @F1 by one"),
    ("Type 1, then 2, then 3, then 4 in @F1", f"{_h1:.1f}, then {_h2:.1f}, then +{_h2 - _h1:.1f}, then {(_h2 / _h1 - 1):+.0%}"),
    ("Type 5", "'Not slowing: sales grew'. Every step can be checked on its own"),
    (f"Stress test: 'What if December was only as good as November?' Type {_s[10]} in {{Sales_m@12}}",
     f"Step 2 falls to {_h2b:.1f}, change {(_h2b / _h1 - 1):+.0%}: still growing, so the answer survives the doubt"),
    ("Type 0 in {Sales_m@7} as if July's file was lost", "The change drops sharply: the steps show exactly which number moved"),
], reset=f"Reset: press Ctrl+Z until {{Sales_m@12}} is {_s[11]} and {{Sales_m@7}} is {_s[6]}; type 0 in @F1")]

_qs = ["Show me the sales.", "What were sales by store last year?",
       "Which store should get extra December staff, based on last December's sales per staff member?"]
I["1.1.11"] = [LV("Score the question: does it name who, decision, period and measure?", [
    [H("Question", span=4), None, None, None, H("Who"), H("Decision"), H("Period"), H("Measure"), H("Score")]] + [
    [C(q, span=4, wrap=True), None, None, None, IN(None), IN(None), IN(None), IN(None),
     OUT(f'=COUNTIF(@F{i}:@I{i},"Yes")&" / 4"')] for i, q in enumerate(_qs, 2)],
    [("Read question 1. For each column ask: 'Does it say who needs it? what decision? what period? what measure?'",
      "Type Yes or No in @F2:@I2 from the dropdowns. Expect 0 / 4"),
     ("Score question 2 the same way", "It names a period and a measure: about 2 / 4"),
     ("Score question 3", "4 / 4 turns green: who (manager), decision (extra staff), period (last December), measure (sales per staff)"),
     ("Ask a volunteer to rewrite question 1 into a 4 / 4 question; type it over the first question and rescore",
      "The class sees that a good question already tells you which data and which formula to use")],
    reset="Reset: select @F2:@I4 and press Delete (retype 'Show me the sales.' in @B2 if it was changed)",
    heights={2: 18, 3: 18, 4: 32},
    dv=[("@F2:@I4", ["Yes", "No"])],
    cf=[("@J2:@J4", '=LEFT(@J2,1)="4"', "good"), ("@F2:@I4", '=@F2="Yes"', "blue")])]

d = B("1.1.12")
_cnt = {c: int((d.Total < c).sum()) for c in (45, 50, 55, 60)}
I["1.1.12"] = [LV("Change the definition of 'failing'", [
    [SP("A student is failing below this total"), None, None, None, IN(50, "int")],
    [SP("Students failing"), None, None, None, OUT('=COUNTIF({Total:},"<"&@F1)', "int")],
    [SP("% of the class"), None, None, None, OUT('=@F2/COUNT({Total:})', "pct")],
    [SP("Verdict against a 10% target"), None, None, None, OUT('=IF(@F3>0.1,"Too many","Within target")')],
], [
    ("Read the vague problem: 'Too many students are failing.' Ask: 'What does failing mean?'", "Type the class answer in @F1 (start with 50)"),
    ("Read @F2:@F4", f"{_cnt[50]} students, {pc(_cnt[50] / len(d))}: 'Within target'"),
    ("Type 55 in @F1 (a stricter faculty pass mark)", f"{_cnt[55]} students, {pc(_cnt[55] / len(d))}: 'Too many'. Same data, different verdict"),
    ("Type 45", f"{_cnt[45]} students: the same as at 50, nobody scored 45-49"),
    ("Ask: 'Who decides the pass mark and the 10% target?'", "The business owns the definition; the analyst writes it down before counting"),
], reset="Reset: type 50 in @F1",
    cf=[("@F4", '=@F4="Too many"', "bad"), ("@F4", '=@F4="Within target"', "good")])]

d = B("1.1.13")
_dm = d.groupby("Diagnosis").LOS.mean()
I["1.1.13"] = [LV("Normal or a red flag? Same stay, different diagnosis", [
    [SP("Diagnosis"), None, None, None, IN("Fracture")],
    [SP("Length of stay (days)"), None, None, None, IN(16, "int")],
    [SP("Normal stay for this diagnosis (average)"), None, None, None, OUT('=AVERAGEIF({Diagnosis:},@F1,{LOS:})', "dec1")],
    [SP("Verdict (more than 1.5 × normal = ask why)"), None, None, None,
     OUT('=IF(@F2>1.5*@F3,"Red flag: ask why","Normal for "&@F1)', span=3)],
], [
    ("Ask: 'A patient stayed 16 days. Problem or not?'", "Most say 'problem'. Point at @F1: Fracture"),
    ("Read @F3 and the verdict", f"Fracture normally {_dm['Fracture']:.1f} days: 'Normal for Fracture'"),
    ("Pick Hypertension in @F1", f"Normal {_dm['Hypertension']:.1f} days: 'Red flag: ask why'. Same 16 days"),
    ("Pick Malaria and type 5 in @F2", f"Normal {_dm['Malaria']:.1f} days, so 5 days is already a red flag"),
    ("Say: 'Excel did the maths. Knowing that fractures heal slowly is domain knowledge'", "Numbers need context to be read correctly"),
], reset="Reset: set @F1 to Fracture and @F2 to 16",
    dv=[("@F1", sorted(_dm.index))], cf=[("@F4", '=LEFT(@F4,3)="Red"', "bad"), ("@F4", '=LEFT(@F4,6)="Normal"', "good")])]

d = B("1.1.14")
_lagos = d[d.City == "Lagos"].Sales
_else = d[d.City != "Lagos"].Sales.mean()
_claims = [("Lagos orders average more than orders elsewhere", '=AVERAGEIF({City:},"Lagos",{Sales:})>AVERAGEIF({City:},"<>Lagos",{Sales:})',
            True),
           ("Every Lagos order beats the average order elsewhere",
            '=COUNTIFS({City:},"Lagos",{Sales:},"<"&AVERAGEIF({City:},"<>Lagos",{Sales:}))=0', False),
           ("Every Lagos order is above ₦100,000", '=MINIFS({Sales:},{City:},"Lagos")>100000', bool(_lagos.min() > 100000)),
           ("The biggest single order came from Lagos", '=MAXIFS({Sales:},{City:},"Lagos")=MAX({Sales:})',
            bool(_lagos.max() == d.Sales.max()))]
I["1.1.14"] = [LV("Claim tester: vote, then let the data decide", [
    [H("Claim", span=4), None, None, None, H("Class vote: true?"), H("Data says"), H("Check")]] + [
    [C(c, span=4, wrap=True), None, None, None, IN(None), OUT(f'=IF(@F{i}="","?",IF({f[1:]},"Yes","No"))'),
     CHK(f'=IF(@F{i}="","",IF(@F{i}=@G{i},"✔","✘ assumption"))')]
    for i, (c, f, a) in enumerate(_claims, 2)],
    [("Read claim 1. Hands up: true or not? Set @F2 to Yes or No for the majority", "Column G reveals the data's verdict only after the vote; H marks it"),
     ("Do claims 2 to 4", f"Claim 2 is the trap: {int((_lagos < _else).sum())} of {len(_lagos)} Lagos orders are below the "
                         f"{ng(_else)} average elsewhere"),
     ("Count the ✘ marks", "Each ✘ is an assumption the data has corrected"),
     ("Ask the class for one more claim and test it with a formula in a spare cell", "Data first, opinion second")],
    reset="Reset: select @F2:@F5 and press Delete", heights={i: 30 for i in range(2, 6)},
    dv=[("@F2:@F5", ["Yes", "No"])],
    cf=[("@H2:@H5", '=LEFT(@H2,1)="✔"', "good"), ("@H2:@H5", '=LEFT(@H2,1)="✘"', "bad")])]

# ============================================================================================================== 1.9
_f = B("1.9.11").head(8).reset_index(drop=True)
_fk = row_of(_f, _f.TxnID == "TX90050")
_ft = int(_f.Fee.sum())
_grid = [[SP("A · report with a TYPED total", 3), None, None, None, SP("B · report with a FORMULA total", 3)],
         [H("TxnID"), H("Type"), H("Fee"), None, H("TxnID"), H("Type"), H("Fee")]]
for i, r in _f.iterrows():
    cell = HL if i + 1 == _fk else C
    _grid.append([C(r.TxnID), C(r.Type), cell(int(r.Fee), "naira"), None, C(r.TxnID), C(r.Type), cell(int(r.Fee), "naira")])
_n = len(_f) + 2
_grid += [[L("Fee total (typed)", span=2), None, TY(_ft, "naira"), None, L("Fee total (=SUM)", span=2), None,
           OUT(f"=SUM(@H3:@H{_n})", "naira")],
          [L("Do A and B agree?", span=2), None,
           OUT(f'=IF(@D{_n + 1}=@H{_n + 1},"Yes: both ₦"&TEXT(@H{_n + 1},"#,##0"),"NO: A is out by ₦"&TEXT(@H{_n + 1}-@D{_n + 1},"#,##0"))', span=5)]]
I["1.9.11"] = dict(
    about="Two copies of the same 8 mobile-money transactions. Report A's total was typed in by hand; report B's total is =SUM. "
         "Today both say the same. Then a fee turns out to be wrong.",
    data=None, tasks=None, link_label="CONCLUSION",
    link=f"Both reports started at {ng(_ft)}. After one fee was corrected, only the formula total followed ({ng(_ft + 25)}); "
         "the typed total kept showing the old number and nothing warned anyone. Store the calculation, not its result.",
    live=[LV("One wrong fee, two reports", _grid, [
        ("Point at A and B", f"Same 8 transactions, both totals say {ng(_ft)}. Ask: 'Which report would you trust next month?'"),
        (f"Point at the red fee of TX90050 in both tables (@D{_fk + 2} and @H{_fk + 2})",
         "Say: 'Every transfer costs ₦50. This one was keyed as ₦25; the agent's receipt says ₦50. It was miswritten'"),
        (f"Type 50 in @D{_fk + 2} (table A) and press Enter",
         f"Table A's total still says {ng(_ft)}. Nothing moved: it is a typed number"),
        (f"Type 50 in @H{_fk + 2} (table B) and press Enter",
         f"Table B's total jumps to {ng(_ft + 25)}. The check row turns red: 'NO: A is out by ₦25'"),
        (f"Click @D{_n + 1}, then @H{_n + 1}, and read the formula bar each time",
         f"A holds the plain number {_ft}; B holds =SUM(H..:H..). Only one of them knows where its number came from"),
        (f"Fix A properly: in @D{_n + 1} type =SUM(@D3:@D{_n})", f"The check row turns green: 'Yes: both ₦{_ft + 25:,}'"),
    ], reset=f"Reset: type 25 in @D{_fk + 2} and @H{_fk + 2}, then type {_ft} in @D{_n + 1}",
        cf=[(f"@D{_n + 2}", f'=LEFT(@D{_n + 2},2)="NO"', "bad"), (f"@D{_n + 2}", f'=LEFT(@D{_n + 2},3)="Yes"', "good")])])


# ============================================================================================================== 1.2
d = B("1.2.1")
_ch = sorted(d.Channel.unique())


def _slice(c):
    x = d if c == "All" else d[d.Channel == c]
    return len(x), int(x.Nights.sum()), int(x.Revenue.sum()), int((x.Status == "Cancelled").sum())


def _iff(f_all, f_one):
    return f'=IF(@F1="All",{f_all},{f_one})'


_a, _o, _w = _slice("All"), _slice("OTA"), _slice("Walk-in")
I["1.2.1"] = [LV("Describe any slice of the month", [
    [SP("Describe which bookings? (channel)"), None, None, None, IN("All")],
    [SP("Bookings"), None, None, None, OUT(_iff("COUNTA({BookingID:})", "COUNTIF({Channel:},@F1)"), "int")],
    [SP("Nights sold"), None, None, None, OUT(_iff("SUM({Nights:})", "SUMIF({Channel:},@F1,{Nights:})"), "int")],
    [SP("Room revenue"), None, None, None, OUT(_iff("SUM({Revenue:})", "SUMIF({Channel:},@F1,{Revenue:})"), "naira")],
    [SP("Cancelled"), None, None, None, OUT(_iff('COUNTIF({Status:},"Cancelled")', 'COUNTIFS({Channel:},@F1,{Status:},"Cancelled")'), "int")],
    [SP("Revenue per booking"), None, None, None, OUT("=@F4/@F2", "naira")],
], [
    ("Read @F2:@F6 with @F1 on All", f"{_a[0]} bookings, {_a[1]} nights, {ng(_a[2])}, {_a[3]} cancelled: what happened this month"),
    ("Pick OTA (online travel agents) in @F1", f"{_o[0]} bookings, {ng(_o[2])} and all {_o[3]} cancellations"),
    ("Pick Walk-in", f"Only {_w[0]} bookings, {ng(_w[2])}"),
    ("Ask: 'Why do all the cancellations come through OTA?'",
     "Nobody can say from these numbers. Descriptive analytics stops at WHAT; WHY is diagnostic (1.2.2)"),
], reset="Reset: set @F1 back to All", dv=[("@F1", ["All"] + _ch)])]

d = B("1.2.2")


def _gap(c):
    lo, hi = d[d.Attendance < c].Total.mean(), d[d.Attendance >= c].Total.mean()
    return int((d.Attendance < c).sum()), lo, hi, hi - lo


_g6, _g7, _g8 = _gap(0.6), _gap(0.7), _gap(0.8)
I["1.2.2"] = [LV("Move the cutoff: does the gap survive?", [
    [SP("Low attendance means below"), None, None, None, IN(0.7, "pct0")],
    [H("Group", span=4), None, None, None, H("Students"), H("Avg total")],
    [C("Below the cutoff", span=4), None, None, None, OUT('=COUNTIF({Attendance:},"<"&@F1)', "int"),
     OUT('=AVERAGEIF({Attendance:},"<"&@F1,{Total:})', "dec1")],
    [C("At or above the cutoff", span=4), None, None, None, OUT('=COUNTIF({Attendance:},">="&@F1)', "int"),
     OUT('=AVERAGEIF({Attendance:},">="&@F1,{Total:})', "dec1")],
    [SP("Gap (above minus below, points)"), None, None, None, None, OUT("=@G4-@G3", "dec1")],
], [
    ("Read the gap with the cutoff at 70%", f"{_g7[0]} students below; {_g7[1]:.1f} against {_g7[2]:.1f}: a gap of {_g7[3]:.1f} points"),
    ("Ask: 'Maybe 70% was a lucky choice?' Type 60% in @F1", f"Gap {_g6[3]:.1f} points ({_g6[0]} students below)"),
    ("Type 80%", f"Gap {_g8[3]:.1f} points: the stricter the line, the wider the gap"),
    ("Say: 'Whatever cutoff we choose, low attenders score lower'",
     "The pattern is robust, so attendance is a likely reason. Still evidence, not proof: ask what else differs between the groups"),
], reset="Reset: type 70% in @F1", cf=[("@G5", "=@G5>0", "good")])]

d = B("1.2.3")
_sm = list(d.Sales_m)
_m1 = _sm[11] + (_sm[11] - _sm[0]) / 11
_m3 = sum(_sm[9:12]) / 3
_dec2 = 62.0
_m1b = _dec2 + (_dec2 - _sm[0]) / 11
_meths = ["Average monthly increase", "Same as last month", "Average of last 3 months"]
I["1.2.3"] = [LV("Three ways to predict January", [
    [SP("Forecast method"), None, None, None, IN(_meths[0], span=2)],
    [SP("Estimate for January 2025 (₦m)"), None, None, None,
     OUT(f'=IF(@F1="{_meths[0]}",{{Sales_m@12}}+({{Sales_m@12}}-{{Sales_m@1}})/11,IF(@F1="{_meths[1]}",{{Sales_m@12}},'
         'AVERAGE({Sales_m@10}:{Sales_m@12})))', "dec1")],
    [SP("Change from December"), None, None, None, OUT("=@F2/{Sales_m@12}-1", "pct")],
], [
    ("Read the estimate with 'Average monthly increase'", f"{_m1:.1f} million: December plus the year's average rise"),
    ("Pick 'Same as last month'", f"{_sm[11]:.1f}: no growth assumed"),
    ("Pick 'Average of last 3 months'", f"{_m3:.1f}: it smooths out the December spike. Three methods, three answers"),
    (f"Pick the first method again. Type {_dec2} in {{Sales_m@12}} as if December had no festive rush",
     f"The estimate falls to {_m1b:.1f}. One unusual month moves a simple forecast a lot"),
    ("Ask: 'Which estimate would you give the manager?'", "Give a range (for example 63 to 76 million) and say why: predictions always carry a caution"),
], reset=f"Reset: Ctrl+Z to bring back {_sm[11]} in {{Sales_m@12}}; set @F1 to '{_meths[0]}'", dv=[("@F1", _meths)])]

d = B("1.2.4")


def _reo(extra=0, stock=None):
    st = d.Stock.copy()
    if stock:
        st.iloc[stock[0]] = stock[1]
    return int((st < d.DailySales * (d.LeadDays + extra)).sum())


_n0, _n1, _n2 = _reo(), _reo(0, (0, 25)), _reo(2, (0, 25))
_short = (d.DailySales * (d.LeadDays + 2) - d.Stock.where(d.index != 0, 25))
_worst = d.Product[_short.idxmax()]
_g24 = [[SP("Extra safety days (supplier delays)"), None, None, None, IN(0, "int")],
        [H("Product", span=2), None, H("Stock"), H("Reorder level"), H("Action")]]
for k in range(1, len(d) + 1):
    i = k + 2
    _g24.append([C(d.Product[k - 1], span=2), None, OUT(f"={{Stock@{k}}}", "int"),
                 OUT(f"={{DailySales@{k}}}*({{LeadDays@{k}}}+@F1)", "int"), OUT(f'=IF(@D{i}<@E{i},"Reorder","OK")')])
_g24.append([SP("To-do list"), None, None, None, OUT(f'=COUNTIF(@F3:@F{len(d) + 2},"Reorder")&" of {len(d)} to reorder"', span=2)])
I["1.2.4"] = [LV("A live to-do list: deliveries and delays change the action", _g24, [
    ("Read the action column and the to-do line", f"{_n0} of {len(d)} products say Reorder (red): the analysis has become a list of actions"),
    ("'20 Android phones just arrived.' Type 25 in {Stock@1} (the data table)", f"Android phone turns OK (green); {_n1} to reorder"),
    ("'The supplier warns of 2 days' delay at the port.' Type 2 in @F1",
     f"Every reorder level rises; now {_n2} of {len(d)} must be reordered"),
    ("Ask: 'Which product would you phone the supplier about first?'",
     f"{_worst}: it is furthest below its level ({int(_short.max())} units short). Prescriptive analytics also ranks the actions"),
], reset=f"Reset: type {int(d.Stock[0])} in {{Stock@1}} and 0 in @F1",
    cf=[(f"@F3:@F{len(d) + 2}", '=@F3="Reorder"', "bad"), (f"@F3:@F{len(d) + 2}", '=@F3="OK"', "good")])]

d = B("1.2.5")
_nd = int((d.Status == "Default").sum())
_lk = row_of(d, d.Status == "Late")
_lsec = d.Status.index[d.Status == "Late"][0]
_lsec = d.Sector[_lsec]
I["1.2.5"] = [LV("Four questions, one switch: the policy trigger", [
    [SP("Tighten lending if the default rate is above"), None, None, None, IN(0.15, "pct0")],
    [SP("Loans in the next batch"), None, None, None, IN(100, "int")],
    [H("Type"), H("Question", span=3), None, None, H("Live answer", span=2)],
    [C("Descriptive"), C("How many loans defaulted?", span=3), None, None, OUT('=COUNTIF({Status:},"Default")', "int")],
    [C("Diagnostic"), C("Manufacturing default rate", span=3), None, None,
     OUT('=COUNTIFS({Sector:},"Manufacturing",{Status:},"Default")/COUNTIF({Sector:},"Manufacturing")', "pct")],
    [C("Predictive"), C("Expected defaults in the next batch", span=3), None, None,
     OUT('=COUNTIF({Status:},"Default")/COUNTA({LoanID:})*@F2', "dec1")],
    [C("Prescriptive"), C("Action", span=3), None, None,
     OUT('=IF(COUNTIF({Status:},"Default")/COUNTA({LoanID:})>@F1,"Tighten lending","Keep policy")', span=2)],
], [
    ("Read the four answers top to bottom", f"{_nd} defaults; manufacturing {pc(0.2)}; about {_nd / len(d) * 100:.1f} of the next 100; "
                                           f"'Keep policy' (book rate {pc(_nd / len(d), 1)} is below 15%)"),
    ("Type 500 in @F2 (a bigger batch)", f"Predictive line: {_nd / len(d) * 500:.1f} expected defaults. Only that line moves"),
    ("Type 10% in @F1 (a more cautious bank)", "Prescriptive flips to 'Tighten lending': same facts, a different policy"),
    (f"Type 15% back. Now loan {d.LoanID[_lk - 1]} ({_lsec}, currently Late) stops paying: type Default in {{Status@{_lk}}}",
     f"All four lines move: {_nd + 1} defaults, book rate {pc((_nd + 1) / len(d), 1)}, and the action becomes 'Tighten lending'"),
], reset=f"Reset: type Late in {{Status@{_lk}}}, 15% in @F1 and 100 in @F2",
    cf=[("@F7", '=@F7="Tighten lending"', "bad"), ("@F7", '=@F7="Keep policy"', "good")])]

_q6 = [("Which store sold the most last month?", "Descriptive"), ("Why did Law students score lower this term?", "Diagnostic"),
       ("How many patients will we admit in December?", "Predictive"), ("Which ward should get two extra nurses?", "Prescriptive"),
       ("What was the average stay in Mahogany?", "Descriptive"), ("Will next term's pass rate fall below 85%?", "Predictive"),
       ("Is low attendance the reason for the failures?", "Diagnostic"), ("Should Garki store close on Sundays?", "Prescriptive")]
I["1.2.6"] = [LV("Sort the questions: which type of analytics?", [
    [H("Question", span=4), None, None, None, H("Class says"), H("Check")]] + [
    [C(q, span=4), None, None, None, IN(None), CHK(tick(f"@F{i}", a))] for i, (q, a) in enumerate(_q6, 2)] + [
    [SP("Score"), None, None, None, OUT('=COUNTIF(@G2:@G9,"✔*")&" / 8"')]],
    [("Read each question; the class answers with the type. Pick it in column F", "✔ or ✘ appears beside each one"),
     ("For every ✘, ask the clue question", "Past fact = Descriptive; 'why' = Diagnostic; future = Predictive; 'should' = Prescriptive"),
     ("Point at the sectors: retail, university, hospital mixed together", "The four types work in every sector, which is the point of this topic")],
    reset="Reset: select @F2:@F9 and press Delete",
    dv=[("@F2:@F9", ["Descriptive", "Diagnostic", "Predictive", "Prescriptive"])],
    cf=[("@G2:@G9", '=LEFT(@G2,1)="✔"', "good"), ("@G2:@G9", '=LEFT(@G2,1)="✘"', "bad")])]


# ============================================================================================================== 1.3
_who = ["matron", "finance director", "medical director"]
_meas = ["longest average stay", "highest total bill", "most readmissions"]
_grp = ["ward", "diagnosis"]
_per = ["this quarter", "last month", "in 2025"]
I["1.3.1"] = [LV("Build a measurable objective from four choices", [
    [SP("Who needs the answer?"), None, None, None, IN(None, span=2)],
    [SP("What do they want to find?"), None, None, None, IN(None, span=2)],
    [SP("Compared across which group?"), None, None, None, IN(None, span=2)],
    [SP("For which period?"), None, None, None, IN(None, span=2)],
    [SP("Objective (live)"), None, None, None,
     OUT('=IF(COUNTA(@F1:@F4)<4,"Choose all four first","Find the "&@F3&" with the "&@F2&" "&@F4&" so the "&@F1&" can act on it.")', span=8)],
    [SP("Data needed"), None, None, None,
     OUT('=IF(@F2="","",IF(@F2="highest total bill","Bill",IF(@F2="most readmissions","Readmitted","LOS"))&" by "&@F3&" from the admissions file")', span=8)],
    [SP("We are finished when"), None, None, None, OUT('=IF(@F3="","","one "&@F3&" is named, with its number, for "&@F4)', span=8)],
], [
    ("Write 'Look at the hospital data' on the board. Ask: 'When would we be finished?'", "Nobody can say: it is not an objective"),
    ("Fill @F1:@F4 from the dropdowns with the class: matron, longest average stay, ward, this quarter",
     "@F5 writes the objective; @F6 and @F7 say which column to use and when the job is done"),
    ("Change @F2 to 'highest total bill' and @F1 to 'finance director'", "The data needed switches from LOS to Bill: the objective decides the column"),
    ("Change @F3 to diagnosis", "The finish line changes too: one diagnosis instead of one ward"),
    ("Ask a volunteer to say the final objective aloud in one breath", "Measurable, with an owner, a period and a finish line"),
], reset="Reset: select @F1:@F4 and press Delete",
    dv=[("@F1", _who), ("@F2", _meas), ("@F3", _grp), ("@F4", _per)])]

_src = [("Till / POS export (daily sales)", "Format changes between exports"), ("Student registration form", "Typing errors"),
        ("Hospital patient database", "Access rights and joining tables"), ("Published PDF price list", "Needs extracting from pages"),
        ("Table on a web page", "Layout changes on the site"), ("Meter or weather sensor", "Missing readings and gaps")]
_probs = sorted(p for _, p in _src)
I["1.3.2"] = [LV("Match each source to its typical problem", [
    [H("Source", span=3), None, None, H("Typical problem (class picks)", span=2), None, H("Check")]] + [
    [C(s, span=3), None, None, IN(None, span=2), None, CHK(tick(f"@E{i}", p))] for i, (s, p) in enumerate(_src, 2)] + [
    [SP("Matched", 3), None, None, OUT('=COUNTIF(@G2:@G7,"✔*")&" / 6"')]],
    [("Read source 1. Ask: 'What usually goes wrong with this kind of data?' Pick the class answer in @E2",
      "✔ or ✘ appears in column G"),
     ("Do sources 2 to 6", "Each problem is used once, so the last ones get easier: let the class reason it out"),
     ("For each ✔ ask: 'So what would you check first?'",
      "Form = spelling and capitals; POS = column names; database = permissions; PDF = numbers read as text; web = refresh breaks; sensor = blanks")],
    reset="Reset: select @E2:@E7 and press Delete", dv=[("@E2:@E7", _probs)],
    cf=[("@G2:@G7", '=LEFT(@G2,1)="✔"', "good"), ("@G2:@G7", '=LEFT(@G2,1)="✘"', "bad")])]

d = B("1.3.3")
_bad = d.loc[d.MonthlySalary.idxmax()]
_bk3 = row_of(d, d.StaffID == _bad.StaffID)
_rk3 = row_of(d, d.Rating > 5)
I["1.3.3"] = [LV("Stop typing errors at the door: data validation", [
    [H("New staff entry"), H("Name", span=2), None, H("MonthlySalary"), H("Rating (1-5)")],
    [IN("EMP-316"), IN("Ngozi Eze", span=2), None, IN(None, "naira"), IN(None, "int")],
    [None],
    [SP("Largest salary in the list (believable?)"), None, None, None, OUT("=MAX({MonthlySalary:})", "naira"),
     OUT('=IF(@F4>2000000,"No: check "&XLOOKUP(@F4,{MonthlySalary:},{StaffID:}),"Yes")')],
    [SP("Ratings outside 1-5"), None, None, None, OUT('=COUNTIF({Rating:},">5")+COUNTIF({Rating:},"<1")', "int")],
], [
    ("Click @E2 and type 4500000 (an extra zero), Enter",
     "Excel refuses: 'Salary must be between ₦50,000 and ₦2,000,000'. The validation rule stops the typo before it exists"),
    ("Type 450000 in @E2", "Accepted"),
    ("Click @F2 and type 7", "Refused: 'Rating is a whole number from 1 to 5'. Type 4: accepted"),
    ("Point at @F4:@G4: the typed list above had no such rule", f"MAX finds {ng(_bad.MonthlySalary)} for {_bad.StaffID}: the check says 'No'"),
    (f"Fix it at the source: type {_bad.MonthlySalary // 10} in {{MonthlySalary@{_bk3}}}",
     "The check turns 'Yes'. Then type 4 over the 7 in {Rating@" + str(_rk3) + "}: 'Ratings outside 1-5' drops to 0"),
    ("Show the rule: click @E2 > Data > Data Validation", "Allow: Whole number, between 50000 and 2000000, with an Error Alert message"),
], reset=f"Reset: delete @E2:@F2; type {_bad.MonthlySalary} in {{MonthlySalary@{_bk3}}} and 7 in {{Rating@{_rk3}}}",
    dv=[("@E2", dict(validate="integer", criteria="between", minimum=50000, maximum=2000000, error_title="Check the salary",
                      error_message="Salary must be between ₦50,000 and ₦2,000,000 a month.", input_title="MonthlySalary",
                      input_message="Whole naira, no commas")),
        ("@F2", dict(validate="integer", criteria="between", minimum=1, maximum=5, error_title="Check the rating",
                     error_message="Rating is a whole number from 1 to 5.", input_title="Rating", input_message="1 = poor ... 5 = excellent"))],
    cf=[("@G4", '=LEFT(@G4,2)="No"', "bad"), ("@G4", '=@G4="Yes"', "good"), ("@F5", "=@F5>0", "bad")])]

import p1  # noqa: E402

I["1.3.4"] = [LV("Next month arrives: one click, no retyping", None, [
    ("Do PRACTICAL steps 1 to 4 above, but do not delete the sheet yet",
     f"A table of {p1._nq1} orders from January to March, with a Source.Name column"),
    ("In File Explorer open Week1_Data\\next_month and copy 2025-04_sales.csv into Week1_Data\\sales_by_month",
     "The folder now holds four monthly files: this is what happens when April's export lands"),
    ("Back in Excel: click inside the table > Data > Refresh All",
     f"The table grows to {p1._nq1 + p1.N_APR} rows; Source.Name now includes 2025-04_sales.csv. Nobody typed or copied a row"),
    ("Ask: 'How long would copying April by hand take, and how many mistakes?'", "That is why connections beat copy-paste"),
    ("Delete 2025-04_sales.csv from sales_by_month (the original stays in next_month), then finish PRACTICAL step 6",
     "Folder and workbook are back as they were"),
], reset=False)]

d = B("1.3.5")
_lag_raw = int((d.State == "Lagos").sum())
_lag_cln = int((d.State.str.strip().str.title() == "Lagos").sum())
I["1.3.5"] = [LV("Cleaning station: type any mess, watch it come out clean", [
    [H("", span=1), H("Type messy text here", span=3), None, None, H("Clean (live)", span=2), None, H("Length before → after")],
    [L("Name"), IN("  mUSA   ibrahim ", span=3), None, None, OUT('=PROPER(TRIM(@C2))', span=2), None,
     OUT('=LEN(@C2)&" → "&LEN(@F2)')],
    [L("State"), IN(" kaduna  ", span=3), None, None, OUT('=PROPER(TRIM(@C3))', span=2), None, OUT('=LEN(@C3)&" → "&LEN(@F3)')],
    [L("Phone"), IN(" 0803-555 1299 ", span=3), None, None,
     OUT('=SUBSTITUTE(SUBSTITUTE(TRIM(@C4),"-","")," ","")', span=2), None, OUT('=LEN(@C4)&" → "&LEN(@F4)')],
    [None],
    [SP("Rows that say Lagos, as typed"), None, None, None, OUT('=COUNTIF({State:},"Lagos")', "int")],
    [SP("Rows that say Lagos, after TRIM"), None, None, None, OUT('=SUMPRODUCT(--(PROPER(TRIM({State:}))="Lagos"))', "int", ans=_lag_cln)],
], [
    ("Read @C2, the name typed with spaces and odd capitals", "@F2: 'Musa Ibrahim'; length drops (spaces removed)"),
    ("Ask a student for their own name typed badly; overwrite @C2 with it", "It comes out clean at once: one formula handles every row"),
    ("Change @C4 to a phone with dots, for example 0803.555.1299", "The dots stay: the formula only removes dashes and spaces. Cleaning rules must match the mess you actually have"),
    ("Point at @F6 and @F7", f"As typed only {_lag_raw} row matches 'Lagos'; after TRIM {_lag_cln}. Hidden spaces split one state into several"),
], reset="Reset: retype '  mUSA   ibrahim ', ' kaduna  ' and ' 0803-555 1299 ' in @C2:@C4")]

d = B("1.3.6")
_prods = sorted(d.Product.unique())
_tot6 = float((d.Qty * d.UnitPrice * (1 - d.Discount)).sum())
_lk6 = row_of(d, d.Product == "Laptop")
_tot6b = _tot6 - 520000 * (0.20 - float(d.Discount[_lk6 - 1])) * int(d.Qty[_lk6 - 1])
I["1.3.6"] = [LV("The new column is a rule: change the inputs, the answer follows", [
    [SP("Product"), None, None, None, IN("Laptop", span=2)],
    [SP("Unit price (looked up from the data)"), None, None, None, OUT('=XLOOKUP(@F1,{Product:},{UnitPrice:})', "naira")],
    [SP("Quantity"), None, None, None, IN(2, "int")],
    [SP("Discount"), None, None, None, IN(0.05, "pct0")],
    [SP("Sales = Qty × UnitPrice × (1 − Discount)"), None, None, None, OUT("=@F3*@F2*(1-@F4)", "naira")],
    [None],
    [SP("All 15 orders, same rule"), None, None, None, OUT("=SUMPRODUCT({Qty:},{UnitPrice:},1-{Discount:})", "naira")],
], [
    ("Read @F1:@F5: 2 laptops at 5% off", f"Sales {ng(2 * 520000 * 0.95)}"),
    ("Pick Blender in @F1 and type 3 in @F3, 10% in @F4", f"Price {ng(38000)} looked up; Sales {ng(3 * 38000 * 0.9)}"),
    ("Point at @F7", f"The same rule over all 15 rows: {ng(_tot6)}. The raw export had no Sales column until we added this rule"),
    (f"'Head office approves 20% off the laptop in order {d.OrderID[_lk6 - 1]}': type 20% in {{Discount@{_lk6}}}",
     f"@F7 drops to {ng(_tot6b)}: the transformed column always reflects the raw inputs"),
], reset=f"Reset: set @F1:@F4 back to Laptop, 2, 5%; type {d.Discount[_lk6 - 1]:.0%} in {{Discount@{_lk6}}}",
    dv=[("@F1", _prods)])]

d = B("1.3.7")
_q7 = ["How long do patients stay?", "How much did we bill?", "How many patients come back?", "Who pays out of pocket?"]
I["1.3.7"] = [LV("Question in, number out", [
    [SP("Question (pick one)"), None, None, None, IN(_q7[0], span=3)],
    [SP("Answer"), None, None, None,
     OUT(f'=IF(@F1="{_q7[0]}",TEXT(AVERAGE({{LOS:}}),"0.0")&" days on average",IF(@F1="{_q7[1]}","₦"&TEXT(SUM({{Bill:}}),"#,##0")&" in total",'
         f'IF(@F1="{_q7[2]}",TEXT(COUNTIF({{Readmitted:}},"Yes")/COUNTA({{PatientID:}}),"0%")&" readmitted",'
         f'COUNTIF({{Payer:}},"Out-of-pocket")&" of "&COUNTA({{PatientID:}})&" patients")))', span=3)],
    [SP("Formula behind it"), None, None, None,
     OUT(f'=IF(@F1="{_q7[0]}","AVERAGE of LOS",IF(@F1="{_q7[1]}","SUM of Bill",IF(@F1="{_q7[2]}","COUNTIF Readmitted = Yes ÷ COUNTA",'
         '"COUNTIF Payer = Out-of-pocket")))', span=3)],
], [
    ("Ask the class which question the hospital should answer first; pick it in @F1", "@F2 answers; @F3 names the formula"),
    ("Go through all four questions", f"{d.LOS.mean():.1f} days; {ng(d.Bill.sum())}; {pc((d.Readmitted == 'Yes').mean())} readmitted; "
                                      f"{int((d.Payer == 'Out-of-pocket').sum())} of {len(d)} pay out of pocket"),
    ("Ask: 'What does each formula need from the data?'", "One column each (LOS, Bill, Readmitted, Payer). Analysis = the right formula on the right column for a question asked first"),
], reset=f"Reset: set @F1 to '{_q7[0]}'", dv=[("@F1", _q7)])]

d = B("1.3.8")
_wards = sorted(d.Ward.unique())


def _interp(w, tgt):
    x = d if w == "All" else d[d.Ward == w]
    a = x.LOS.mean()
    return f"{abs(a - tgt):.1f} days {'longer' if a > tgt else 'shorter'}", int((x.LOS > tgt).sum()), len(x)


_i_all5, _i_mah, _i_iro, _i_all8 = _interp("All", 5), _interp("Mahogany", 5), _interp("Iroko", 5), _interp("All", 8)
_avg8 = 'IF(@F1="All",AVERAGE({LOS:}),AVERAGEIF({Ward:},@F1,{LOS:}))'
I["1.3.8"] = [LV("Number → sentence: pick a ward, set the target", [
    [SP("Ward"), None, None, None, IN("All")],
    [SP("Target stay (days)"), None, None, None, IN(5, "int")],
    [SP("Average stay"), None, None, None, OUT("=" + _avg8, "dec1")],
    [SP("Sentence for the matron"), None, None, None,
     OUT('=IF(@F1="All","Patients","Patients in "&@F1)&" stay "&TEXT(ABS(@F3-@F2),"0.0")&" days "&IF(@F3>@F2,"longer","shorter")'
         '&" than our "&@F2&"-day target; "&IF(@F1="All",COUNTIF({LOS:},">"&@F2),COUNTIFS({Ward:},@F1,{LOS:},">"&@F2))&" of "'
         '&IF(@F1="All",COUNT({LOS:}),COUNTIF({Ward:},@F1))&" were over."', span=8)],
], [
    ("Read @F3 alone: 6.95. Ask: 'Good or bad?'", "Nobody can say without a comparison"),
    ("Read the sentence", f"'Patients stay {_i_all5[0]} than our 5-day target; {_i_all5[1]} of {_i_all5[2]} were over.' Now it is a message"),
    ("Pick Mahogany in @F1", f"{_i_mah[0]}; {_i_mah[1]} of {_i_mah[2]} over: every surgical patient"),
    ("Pick Iroko", f"{_i_iro[0]}; {_i_iro[1]} of {_i_iro[2]} over: close to target"),
    ("Pick All and type 8 in @F2 (a surgical hospital's target)", f"{_i_all8[0]}; {_i_all8[1]} of {_i_all8[2]} over. The comparison decides the message"),
], reset="Reset: set @F1 to All and @F2 to 5", dv=[("@F1", ["All"] + _wards)])]

d = B("1.3.9")
_g39 = [[H("Month"), H("Rain (mm)"), H("Bar (1 block = 10 mm)", span=5)]]
for k in range(1, 13):
    _g39.append([C(d.Month[k - 1]), OUT(f"={{RainfallMm@{k}}}", "int"), BAR(f'=REPT("█",ROUND(@C{k + 1}/10,0))', span=5)])
I["1.3.9"] = [LV("Change the data, watch the bars and the chart", _g39, [
    ("Ask half the class to find the wettest and driest months from the data table, the other half from the bars. Count to five",
     "The bar group answers first: June (329 mm) is longest, December the shortest"),
    ("Point at August's short bar between July and September", f"The 'August break': {d.RainfallMm[7]} mm"),
    ("Type 250 in {RainfallMm@8} (August)", "The August bar and the chart above both fill in: the August break disappears from the picture"),
    ("Ask: 'Is the chart lying?'", "No: it shows exactly the data it is given. A chart is only as true as its numbers"),
], reset=f"Reset: type {d.RainfallMm[7]} back in {{RainfallMm@8}}")]

_st10 = B("1.1.2", 2)
_st10.columns = ["Store", "Sales"]
_st10 = _st10[_st10.Store != "Total"].sort_values("Sales", ascending=False).reset_index(drop=True)
_act = ["Review stock range and opening hours", "Send a mystery shopper this month", "Move two staff from the stronger store"]
_g310 = [[H("Store"), H("Sales (60 orders)")]] + [[C(r.Store), C(int(r.Sales), "naira")] for r in _st10.itertuples()]
_n10 = len(_st10) + 1
_g310 += [[None],
          [SP("Stronger store"), None, None, None, IN("Bodija")],
          [SP("Weaker store"), None, None, None, IN("Garki")],
          [SP("Action"), None, None, None, IN(_act[0], span=3)],
          [SP("Message"), None, None, None,
           OUT(f'=@F{_n10 + 2}&" sold ₦"&TEXT(XLOOKUP(@F{_n10 + 2},@B2:@B{_n10},@C2:@C{_n10}),"#,##0")&", "&TEXT(XLOOKUP(@F{_n10 + 2},@B2:@B{_n10},@C2:@C{_n10})'
               f'/XLOOKUP(@F{_n10 + 3},@B2:@B{_n10},@C2:@C{_n10}),"0.0")&"× "&@F{_n10 + 3}&" (₦"&TEXT(XLOOKUP(@F{_n10 + 3},@B2:@B{_n10},@C2:@C{_n10}),"#,##0")&"). "'
               f'&@F{_n10 + 4}&" at "&@F{_n10 + 3}&"."', span=8)]]
_S10 = _st10.set_index("Store").Sales
I["1.3.10"] = [LV("Message builder: finding + evidence + action", _g310, [
    ("Read the message row", "Finding (Bodija outsold Garki), evidence (the two numbers and the ratio), action (what to do at Garki)"),
    (f"Change the weaker store @F{_n10 + 3} to Ogui", f"Ratio {_S10['Bodija'] / _S10['Ogui']:.1f}×: the sentence rewrites itself"),
    (f"Set the stronger store to Lekki and the weaker to Wuse", f"{_S10['Lekki'] / _S10['Wuse']:.1f}×"),
    (f"Pick another action in @F{_n10 + 4}", "Ask: 'Which action would a store manager actually do this week?'"),
    ("Ask: 'Could a manager act on this without opening the workbook?'", "Yes: that is the test of a good finding"),
], reset=f"Reset: set @F{_n10 + 2} to Bodija, @F{_n10 + 3} to Garki and @F{_n10 + 4} to the first action",
    dv=[(f"@F{_n10 + 2}:@F{_n10 + 3}", list(_st10.Store)), (f"@F{_n10 + 4}", _act)])]

d = B("1.3.11")
_rep = int(B("1.3.11", 2).Value[0])
_gap11 = int(d.Amount.sum()) - _rep
_culp = d.TxnID[d.Amount == _gap11].tolist()
I["1.3.11"] = [LV("Hunt the missing transaction", [
    [SP("Total of the 20 transactions"), None, None, None, OUT("=SUM({Amount:})", "naira")],
    [SP("Agent's paper total"), None, None, None, OUT("={2:Value@1}", "naira")],
    [SP("Gap to explain"), None, None, None, OUT("=@F1-@F2", "naira")],
    [SP("Suspect transaction (type a TxnID)"), None, None, None, IN(None)],
    [SP("Its amount"), None, None, None, OUT('=IF(@F4="","",XLOOKUP(@F4,{TxnID:},{Amount:},"not found"))', "naira", ans="")],
    [SP("Does it explain the gap?"), None, None, None,
     OUT('=IF(@F4="","",IF(@F5=@F3,"✔ Found it: "&@F4&" is missing from the paper","✘ Not this one"))', span=4, ans="")],
], [
    ("Read @F1:@F3", f"The transactions add to {ng(d.Amount.sum())}; the paper says {ng(_rep)}; {ng(_gap11)} is unexplained"),
    ("Ask the class to scan the Amount column for a number that could explain the gap. Type their first suspect in @F4",
     "@F6 says ✘ or ✔"),
    (f"If nobody finds it, type {_culp[0]}", f"'✔ Found it': its {ng(_gap11)} was left off the agent's paper summary"),
    ("Ask: 'What would have happened if we had reported the paper total?'", "A ₦15,800 hole in the books. Check totals against a second source before reporting"),
], reset="Reset: select @F4 and press Delete",
    cf=[("@F6", '=LEFT(@F6,1)="✔"', "good"), ("@F6", '=LEFT(@F6,1)="✘"', "bad")])]

d = B("1.3.12")
_hrs = d.HoursToResolve.dropna()
_dn = d[d.Category.isin(["Data", "Network"])].HoursToResolve.dropna()
_typ = round(float(_hrs.sum()) - 26.9, 1)
_m12 = ["Range too short", "Blank treated as zero", "Averaging averages", "Typed result"]
I["1.3.12"] = [LV("Spot the mistake: what went wrong, and how much it costs", [
    [H("What was calculated", span=3), None, None, H("Wrong"), H("Right"), H("Which mistake?", span=2), None, H("Check")],
    [C("Tickets counted with =COUNTA(B..:B..) over 19 rows", span=3), None, None,
     OUT("=COUNTA({TicketID@1}:{TicketID@19})", "int"), OUT("=COUNTA({TicketID:})", "int"), IN(None, span=2), None, CHK(tick("@G2", _m12[0]))],
    [C("Average hours: SUM ÷ all 20 tickets", span=3), None, None,
     OUT("=SUM({HoursToResolve:})/COUNTA({TicketID:})", "dec1"), OUT("=AVERAGE({HoursToResolve:})", "dec1"), IN(None, span=2), None,
     CHK(tick("@G3", _m12[1]))],
    [C("Average hours for Data + Network = average of the two averages", span=3), None, None,
     OUT('=AVERAGE(AVERAGEIF({Category:},"Data",{HoursToResolve:}),AVERAGEIF({Category:},"Network",{HoursToResolve:}))', "dec1"),
     OUT('=(SUMIF({Category:},"Data",{HoursToResolve:})+SUMIF({Category:},"Network",{HoursToResolve:}))/'
         '(COUNTIFS({Category:},"Data",{HoursToResolve:},">0")+COUNTIFS({Category:},"Network",{HoursToResolve:},">0"))', "dec1"),
     IN(None, span=2), None, CHK(tick("@G4", _m12[2]))],
    [C("Total hours, typed in from yesterday's report", span=3), None, None, TY(_typ, "dec1"), OUT("=SUM({HoursToResolve:})", "dec1"),
     IN(None, span=2), None, CHK(tick("@G5", _m12[3]))],
], [
    ("Card 1: wrong 19, right 20. Ask: 'What went wrong?' Pick the answer in @G2", "✔ Range too short: the last ticket was left out"),
    ("Card 2: pick the mistake in @G3", f"Wrong {_hrs.sum() / len(d):.1f} h, right {_hrs.mean():.1f} h: the 2 unresolved tickets were counted as 0 hours"),
    ("Card 3: pick the mistake in @G4", f"Wrong {(d[d.Category == 'Data'].HoursToResolve.mean() + d[d.Category == 'Network'].HoursToResolve.mean()) / 2:.1f} h, "
              f"right {_dn.mean():.1f} h: Data has more tickets than Network, so a plain average of averages weights them wrongly"),
    ("Card 4: pick the mistake in @G5", f"Wrong {_typ}, right {_hrs.sum():.1f}: a typed total never updates (Law 10, 1.9.11)"),
    ("Ask: 'Which of these would you notice without checking?'", "None of them raises an error. That is why they are the common mistakes"),
], reset="Reset: select @G2:@G5 and press Delete", dv=[("@G2:@G5", _m12)],
    heights={2: 30, 3: 30, 4: 30, 5: 30},
    cf=[("@I2:@I5", '=LEFT(@I2,1)="✔"', "good"), ("@I2:@I5", '=LEFT(@I2,1)="✘"', "bad")])]


# ============================================================================================================== 1.4
d = B("1.4.1")
_big = d.loc[d.Sales.idxmax()]
_bk1 = row_of(d, d.OrderID == _big.OrderID)
_aov = d.Sales.mean()
_aov_x = (d.Sales.sum() - _big.Sales) / (len(d) - 1)
_ret = d[d.Customer == "Returning"].Sales.mean()
_new_x = d[(d.Customer == "New") & (d.OrderID != _big.OrderID)].Sales.mean()
I["1.4.1"] = [LV("One big order: include it or not?", [
    [SP("Customers"), None, None, None, IN("All")],
    [SP(f"Include the biggest order ({_big.OrderID}, {ng(_big.Sales)})?"), None, None, None, IN("Yes")],
    [SP("Orders counted"), None, None, None,
     OUT(f'=IF(@F1="All",COUNTA({{OrderID:}}),COUNTIF({{Customer:}},@F1))-IF(AND(@F2="No",OR(@F1="All",@F1="{_big.Customer}")),1,0)', "int")],
    [SP("Sales counted"), None, None, None,
     OUT(f'=IF(@F1="All",SUM({{Sales:}}),SUMIF({{Customer:}},@F1,{{Sales:}}))-IF(AND(@F2="No",OR(@F1="All",@F1="{_big.Customer}")),{{Sales@{_bk1}}},0)',
         "naira")],
    [SP("AOV = sales ÷ orders"), None, None, None, OUT("=@F4/@F3", "naira")],
], [
    ("Read the AOV with All customers and the big order included", f"{ng(_aov)}"),
    ("Set @F2 to No", f"AOV falls to {ng(_aov_x)}: one order of {ng(_big.Sales)} lifted the KPI by {ng(_aov - _aov_x)}"),
    ("Set @F1 to New, then Returning (keep @F2 on No)", f"New {ng(_new_x)}; Returning {ng(_ret)}"),
    ("Set @F2 back to Yes with New selected", f"New jumps to {ng(d[d.Customer == 'New'].Sales.mean())}: the gap between new and returning was partly one order"),
    ("Ask: 'Which AOV would you put in the monthly report?'", "Report it with the big order, and say in one line that one order lifts it: a KPI needs its context"),
], reset="Reset: set @F1 to All and @F2 to Yes", dv=[("@F1", ["All", "New", "Returning"]), ("@F2", ["Yes", "No"])])]

d = B("1.4.2")
_fac = sorted(d.Faculty.unique())
_fs = d.groupby("Faculty").agg(p=("Total", lambda s: (s >= 50).mean()), a=("Attendance", "mean"))
_cnt42 = 'IF(@F1="All",COUNT({Total:}),COUNTIF({Faculty:},@F1))'
I["1.4.2"] = [LV("Traffic lights: two KPIs against two targets", [
    [SP("Faculty"), None, None, None, IN("All")],
    [H("KPI", span=4), None, None, None, H("Target"), H("Actual"), H("Status")],
    [C("Pass rate (total 50+)", span=4), None, None, None, IN(0.85, "pct0"),
     OUT(f'=IF(@F1="All",COUNTIF({{Total:}},">=50"),COUNTIFS({{Faculty:}},@F1,{{Total:}},">=50"))/{_cnt42}', "pct"),
     OUT('=IF(@G3>=@F3,"On target","Below target")')],
    [C("Average attendance", span=4), None, None, None, IN(0.75, "pct0"),
     OUT('=IF(@F1="All",AVERAGE({Attendance:}),AVERAGEIF({Faculty:},@F1,{Attendance:}))', "pct"),
     OUT('=IF(@G4>=@F4,"On target","Below target")')],
], [
    ("Read both lights with All faculties", f"Pass rate {pc(float((d.Total >= 50).mean()))} on target; attendance {pc(d.Attendance.mean())} below: "
                                           "a good result can hide a problem"),
    ("Pick Arts", f"Both green ({pc(_fs.p['Arts'])} pass, {pc(_fs.a['Arts'])} attendance)"),
    ("Pick Law", f"Both red ({pc(_fs.p['Law'])} pass, {pc(_fs.a['Law'])} attendance): this is where to look first"),
    ("Pick Engineering", f"Pass {pc(_fs.p['Engineering'])} but attendance {pc(_fs.a['Engineering'])}: students pass without coming. Ask: 'Problem or not?'"),
    ("Change the attendance target @F4 to 65%", "More greens. Ask: 'Who should set the targets?' (the university, before the data is seen)"),
], reset="Reset: set @F1 to All, @F3 to 85% and @F4 to 75%", dv=[("@F1", ["All"] + _fac)],
    cf=[("@H3:@H4", '=@H3="On target"', "good"), ("@H3:@H4", '=@H3="Below target"', "bad")])]

d = B("1.4.3")
_al, _ry, _n3 = d.LOS.mean(), int((d.Readmitted == "Yes").sum()), len(d)
I["1.4.3"] = [LV("Trade-off: send patients home sooner", [
    [SP("Discharge every patient this many days earlier"), None, None, None, IN(0, "int")],
    [SP("Extra readmissions for each day cut (assumption)"), None, None, None, IN(2, "int")],
    [H("KPI", span=4), None, None, None, H("Today"), H("After the change")],
    [C("ALOS (days)", span=4), None, None, None, OUT("=AVERAGE({LOS:})", "dec1"), OUT("=@F4-@F1", "dec1")],
    [C("Readmission rate", span=4), None, None, None, OUT('=COUNTIF({Readmitted:},"Yes")/COUNTA({PatientID:})', "pct"),
     OUT('=(COUNTIF({Readmitted:},"Yes")+@F1*@F2)/COUNTA({PatientID:})', "pct")],
], [
    ("Read 'Today'", f"ALOS {_al:.1f} days, readmission {pc(_ry / _n3)}"),
    ("Type 1 in @F1", f"ALOS {_al - 1:.1f} looks better; readmission {pc((_ry + 2) / _n3)} looks worse"),
    ("Type 2 in @F1", f"ALOS {_al - 2:.1f}; readmission {pc((_ry + 4) / _n3)}"),
    ("Type 0 in @F2 ('no harm at all') and then 4 ('very risky')", "The assumption decides whether cutting days is wise: say it out loud whenever you model one"),
    ("Ask: 'Why does a hospital watch both KPIs together?'", "Pushing one (shorter stays) can damage the other (more returns)"),
], reset="Reset: type 0 in @F1 and 2 in @F2",
    cf=[("@G5", "=@G5>@F5", "bad"), ("@G4", "=@G4<@F4", "good")])]

d = B("1.4.4")
_br = sorted(d.Branch.unique())
_g44 = [[SP("Rank the branches by"), None, None, None, IN("Default rate (count)", span=2)],
        [H("Branch"), H("Loans"), H("Defaults"), H("Rate (count)"), H("Share of money (value)"), H("Rank")]]
for i, b in enumerate(_br, 3):
    _g44.append([C(b), OUT(f"=COUNTIF({{Branch:}},@B{i})", "int"), OUT(f'=COUNTIFS({{Branch:}},@B{i},{{Status:}},"Default")', "int"),
                 OUT(f"=@D{i}/@C{i}", "pct"),
                 OUT(f'=SUMIFS({{LoanAmount:}},{{Branch:}},@B{i},{{Status:}},"Default")/SUMIF({{Branch:}},@B{i},{{LoanAmount:}})', "pct"),
                 OUT(f'=IF(@F1="Default rate (count)",RANK.EQ(@E{i},@E3:@E{len(_br) + 2}),RANK.EQ(@F{i},@F3:@F{len(_br) + 2}))', "int")])
_last44 = len(_br) + 2
_ik = d[d.Branch == "Ikeja"].LoanAmount.idxmax()
_ikk = row_of(d, d.index == _ik)
_d44 = d.copy()
_d44.loc[_ik, "Status"] = "Default"
_v44 = {b: _d44[(_d44.Branch == b) & (_d44.Status == "Default")].LoanAmount.sum() / _d44[_d44.Branch == b].LoanAmount.sum() for b in _br}
_ikr = sorted(_v44.values(), reverse=True).index(_v44["Ikeja"]) + 1
I["1.4.4"] = [LV("Count or value? Re-rank the branches", _g44, [
    ("Read the ranks with 'Default rate (count)'", "Kano first (1 of 4 loans); Aba and Onitsha tie at 20%; Ibadan 4th"),
    ("Switch @F1 to 'Money at risk (value)'", "Kano stays first (almost half its money is in default) but Ibadan jumps to 2nd: its one default is a big loan"),
    ("Ask: 'Which branch would you visit first, and why?'", "By value: money lost hurts the bank more than the number of loans"),
    (f"Keep 'Money at risk'. Ikeja's biggest loan ({d.LoanID[_ik]}, {ng(d.LoanAmount[_ik])}) defaults: type Default in {{Status@{_ikk}}}",
     f"Ikeja jumps from rank 5 to rank {_ikr} ({pc(_v44['Ikeja'])} of its money). Every number on the board is live"),
], reset=f"Reset: type {d.Status[_ik]} in {{Status@{_ikk}}}; set @F1 to 'Default rate (count)'",
    dv=[("@F1", ["Default rate (count)", "Money at risk (value)"])],
    cf=[(f"@G3:@G{_last44}", "=@G3=1", "bad")])]

d = B("1.4.5")
_ot5, _n5 = int((d.DaysTaken <= d.TargetDays).sum()), len(d)


def _need5(g):
    import math
    return max(0, math.ceil(round(g * _n5, 6)) - _ot5)


I["1.4.5"] = [LV("Set the goal: how many more on-time applications?", [
    [SP("Goal: share finished within target days"), None, None, None, IN(0.6, "pct0")],
    [SP("On time now"), None, None, None, OUT("=SUMPRODUCT(--({DaysTaken:}<={TargetDays:}))", "int")],
    [SP("On-time rate now"), None, None, None, OUT("=@F2/COUNTA({AppID:})", "pct")],
    [SP("Extra on-time applications needed (out of 30)"), None, None, None, OUT("=MAX(0,ROUNDUP(@F1*COUNTA({AppID:}),0)-@F2)", "int")],
], [
    ("Read @F2:@F4 with the goal at 60%", f"{_ot5} of {_n5} on time ({pc(_ot5 / _n5)}); {_need5(0.6)} more needed"),
    ("Type 80% in @F1", f"{_need5(0.8)} more applications must finish on time: the baseline turns a wish into a number"),
    ("Type 40%", "0 needed: a goal below today's level is not a goal"),
    ("Ask: 'Which office should improve first?' Point at the Office column", "That is the next analysis: on-time rate by office"),
], reset="Reset: type 60% in @F1", cf=[("@F4", "=@F4>0", "bad"), ("@F4", "=@F4=0", "good")])]

d = B("1.4.6")
_cmp = list(d.Campaign)
_ro = dict(zip(d.Campaign, d.Sales / d.Spend))
I["1.4.6"] = [LV("Move the budget: where does ₦1 work hardest?", [
    [SP("Take money from"), None, None, None, IN("TV Spot NTA", span=2)],
    [SP("Give it to"), None, None, None, IN("Google Search", span=2)],
    [SP("Amount moved"), None, None, None, IN(1000000, "naira")],
    [SP("Return on spend: from → to"), None, None, None,
     OUT('=TEXT(XLOOKUP(@F1,{Campaign:},{Sales:})/XLOOKUP(@F1,{Campaign:},{Spend:}),"0.00")&" → "&TEXT(XLOOKUP(@F2,{Campaign:},{Sales:})/XLOOKUP(@F2,{Campaign:},{Spend:}),"0.00")',
         span=2)],
    [SP("Extra sales if each keeps its return"), None, None, None,
     OUT("=@F3*(XLOOKUP(@F2,{Campaign:},{Sales:})/XLOOKUP(@F2,{Campaign:},{Spend:})-XLOOKUP(@F1,{Campaign:},{Sales:})/XLOOKUP(@F1,{Campaign:},{Spend:}))",
         "naira")],
], [
    ("Read @F4:@F5", f"TV returns ₦{_ro['TV Spot NTA']:.2f} per ₦1, Google ₦{_ro['Google Search']:.2f}; moving ₦1m adds about "
                          f"{ng(1e6 * (_ro['Google Search'] - _ro['TV Spot NTA']))}"),
    ("Change 'Give it to' to WhatsApp Blast", f"Return ₦{_ro['WhatsApp Blast']:.2f}: extra {ng(1e6 * (_ro['WhatsApp Blast'] - _ro['TV Spot NTA']))}"),
    ("Type 10000000 in @F3 (₦10m into WhatsApp)", "A huge number. Ask: 'Will 1,000 WhatsApp blasts really keep returning ₦8 each?'"),
    ("Say: 'A KPI describes what happened at that spend level'", "Small, tested moves first; the assumption 'each keeps its return' breaks at scale"),
], reset="Reset: set @F1 to TV Spot NTA, @F2 to Google Search and @F3 to 1000000",
    dv=[("@F1:@F2", _cmp)], cf=[("@F5", "=@F5>0", "good"), ("@F5", "=@F5<0", "bad")])]

d = B("1.4.7")
_it7 = d[(d.Dept == "IT") & (d.Status == "Active")].sort_values("MonthlySalary", ascending=False)
_q1, _q2 = _it7.iloc[0], _it7.iloc[1]
_k1, _k2 = row_of(d, d.StaffID == _q1.StaffID), row_of(d, d.StaffID == _q2.StaffID)
_d7 = d.copy()
_d7.loc[_d7.StaffID.isin([_q1.StaffID, _q2.StaffID]), "Status"] = "Left"
_left0 = int((d.Status == "Left").sum())
I["1.4.7"] = [LV("Resignation day: watch the HR KPIs move", [
    [H("KPI", span=4), None, None, None, H("Live")],
    [C("Turnover (all staff)", span=4), None, None, None, OUT('=COUNTIF({Status:},"Left")/COUNTA({StaffID:})', "pct")],
    [C("Turnover in IT", span=4), None, None, None, OUT('=COUNTIFS({Dept:},"IT",{Status:},"Left")/COUNTIF({Dept:},"IT")', "pct")],
    [C("Average salary, active staff", span=4), None, None, None, OUT('=AVERAGEIF({Status:},"Active",{MonthlySalary:})', "naira")],
    [C("Monthly payroll, active staff", span=4), None, None, None, OUT('=SUMIF({Status:},"Active",{MonthlySalary:})', "naira")],
], [
    ("Read the four KPIs", f"Turnover {pc(_left0 / len(d), 1)}, IT {pc(((d.Dept == 'IT') & (d.Status == 'Left')).sum() / (d.Dept == 'IT').sum())}, "
                           f"average {ng(d[d.Status == 'Active'].MonthlySalary.mean())}"),
    (f"'{_q1.Name} ({_q1.StaffID}), IT, resigns today.' Type Left in {{Status@{_k1}}}",
     f"Turnover {pc((_left0 + 1) / len(d), 1)}; IT {pc(((d.Dept == 'IT') & (d.Status == 'Left')).sum() / (d.Dept == 'IT').sum() + 0.1)}"),
    (f"'And {_q2.Name} ({_q2.StaffID}) follows.' Type Left in {{Status@{_k2}}}",
     f"Turnover {pc((_left0 + 2) / len(d), 1)}; average active salary falls to {ng(_d7[_d7.Status == 'Active'].MonthlySalary.mean())}: "
     "the two best-paid IT staff left"),
    ("Ask: 'The payroll fell. Is that good news?'", "No: the people who left were senior. One KPI alone would mislead; together they tell the story"),
], reset=f"Reset: type Active in {{Status@{_k1}}} and {{Status@{_k2}}}")]

d = B("1.4.8")
_bf = {b: float((d.ActualMins <= d.PromisedMins + b).mean()) for b in (0, 5, 10, 15)}
I["1.4.8"] = [LV("Guess the buffer: how many extra minutes make 80% on time?", [
    [SP("Class guess: minutes to add to every promise"), None, None, None, IN(None, "int")],
    [SP("Buffer being tested"), None, None, None, IN(0, "int")],
    [SP("On time with this buffer"), None, None, None, OUT("=SUMPRODUCT(--({ActualMins:}<={PromisedMins:}+@F2))", "int")],
    [SP("On-time rate"), None, None, None, OUT("=@F3/COUNTA({DeliveryID:})", "pct")],
    [SP("Hits the 80% goal?"), None, None, None, OUT('=IF(@F4>=0.8,"Yes","Not yet")')],
], [
    ("Ask: 'Half our deliveries are late. How many minutes would we need to add to every promise to reach 80% on time?' Type the class guess in @F1",
     "Most guess 15 to 30 minutes"),
    ("Type the class guess in @F2 as well", "Read the on-time rate it gives"),
    ("Try 5 in @F2", f"{pc(_bf[5])}: already past 80%. Most late deliveries are late by only a few minutes"),
    ("Try 0, 10 and 15", f"{pc(_bf[0])}, {pc(_bf[10])}, {pc(_bf[15])}"),
    ("Ask: 'Fix the promise or fix the riders?'", "A KPI plus a what-if turns 'we are always late' into a concrete choice"),
], reset="Reset: delete @F1; type 0 in @F2", cf=[("@F5", '=@F5="Yes"', "good"), ("@F5", '=@F5="Not yet"', "bad")])]

d = B("1.4.9")
_sa, _wa, _tn, _n9 = d.GoldGperT.mean(), float((d.GoldGperT * d.Tonnes).sum() / d.Tonnes.sum()), int(d.Tonnes.sum()), len(d)
_sa2 = (d.GoldGperT.sum() + 15) / (_n9 + 1)
_wa2 = float(((d.GoldGperT * d.Tonnes).sum() + 15 * 20) / (_tn + 20))
I["1.4.9"] = [LV("Add one tiny, rich sample", [
    [SP("New sample: grade (g/t)"), None, None, None, IN(None, "dec2")],
    [SP("New sample: tonnes it represents"), None, None, None, IN(None, "int")],
    [H("Average grade", span=4), None, None, None, H("Before"), H("With the new sample")],
    [C("Simple average", span=4), None, None, None, OUT("=AVERAGE({GoldGperT:})", "dec2"),
     OUT('=IF(@F1="",@F4,(SUM({GoldGperT:})+@F1)/(COUNT({GoldGperT:})+1))', "dec2")],
    [C("Weighted by tonnes", span=4), None, None, None, OUT("=SUMPRODUCT({GoldGperT:},{Tonnes:})/SUM({Tonnes:})", "dec2"),
     OUT('=IF(@F1="",@F5,(SUMPRODUCT({GoldGperT:},{Tonnes:})+@F1*@F2)/(SUM({Tonnes:})+@F2))', "dec2")],
], [
    ("Read 'Before'", f"Simple {_sa:.2f} g/t, weighted {_wa:.2f} g/t"),
    ("'A geologist brings one lucky hand sample: 15 g/t from 20 tonnes.' Type 15 in @F1 and 20 in @F2",
     f"Simple jumps to {_sa2:.2f}; weighted barely moves ({_wa2:.2f})"),
    ("Change @F2 to 5000 (a big, rich block)", "Now the weighted average moves a lot: the grade counts in proportion to its tonnes"),
    ("Ask: 'Which number would you give an investor?'", "The weighted one: the simple average lets a 20-tonne sample count as much as a 2,000-tonne one"),
], reset="Reset: select @F1:@F2 and press Delete")]

d = B("1.4.10")
_crit = ["Total sales", "Sales per staff member", "Sales per m²"]
_g410 = [[SP("Decide by"), None, None, None, IN(_crit[1], span=2)],
         [H("Store"), H("Sales"), H("Staff"), H("Floor m²"), H("Score"), H("Rank")]]
_n410 = len(d) + 2
for i in range(3, _n410 + 1):
    k = i - 2
    _g410.append([OUT(f"={{Store@{k}}}"), OUT(f"={{Sales@{k}}}", "naira"), OUT(f"={{Staff@{k}}}", "int"), OUT(f"={{FloorSqm@{k}}}", "int"),
                  OUT(f'=IF(@F1="{_crit[0]}",@C{i},IF(@F1="{_crit[1]}",@C{i}/@D{i},@C{i}/@E{i}))', "naira"),
                  OUT(f"=RANK.EQ(@F{i},@F3:@F{_n410})", "int")])
_g410.append([SP("The machine goes to"), None, None, None, OUT(f"=XLOOKUP(MAX(@F3:@F{_n410}),@F3:@F{_n410},@B3:@B{_n410})", span=2)])
_w = {c: d.loc[(d.Sales if c == _crit[0] else d.Sales / (d.Staff if c == _crit[1] else d.FloorSqm)).idxmax(), "Store"] for c in _crit}
I["1.4.10"] = [LV("Change the criterion, change the winner", _g410, [
    ("Read the winner with 'Sales per staff member'", f"{_w[_crit[1]]}: its staff are the busiest, so a self-checkout helps most there"),
    ("Switch @F1 to Total sales", f"{_w[_crit[0]]} wins: biggest, but not the busiest per person"),
    ("Switch to Sales per m²", f"{_w[_crit[2]]}: a different question (space), a different answer"),
    ("Ask: 'Which criterion matches the decision we are making?'", "A checkout machine saves staff time, so sales per staff member is the right measure"),
    (f"With 'Sales per staff member' on, type 6 in {{Staff@{row_of(d, d.Store == 'Bodija')}}} (Bodija loses 10 staff)",
     "Bodija now wins: data-driven decisions follow the data when it changes"),
], reset=f"Reset: type {int(d.Staff[d.Store == 'Bodija'].iloc[0])} in {{Staff@{row_of(d, d.Store == 'Bodija')}}}; set @F1 to '{_crit[1]}'",
    dv=[("@F1", _crit)], cf=[(f"@G3:@G{_n410}", "=@G3=1", "good")])]


# ============================================================================================================== 1.5
_till = [("Rice 50kg", 78000, 2), ("Vegetable oil 5L", 16500, 3), ("Noodles carton", 9800, 5)]
_tsum = sum(p * q for _, p, q in _till)
I["1.5.1"] = [LV("A live till: the class calls the quantities", [
    [H("Item", span=2), None, H("Price"), H("Qty"), H("Line total")]] + [
    [C(n, span=2), None, C(p, "naira"), IN(q, "int"), OUT(f"=@D{i}*@E{i}", "naira")] for i, (n, p, q) in enumerate(_till, 2)] + [
    [SP("Subtotal"), None, None, None, OUT("=SUM(@F2:@F4)", "naira")],
    [SP("VAT 7.5%"), None, None, None, OUT("=@F5*7.5%", "naira")],
    [SP("To pay"), None, None, None, OUT("=@F5+@F6", "naira")],
], [
    ("Read the till", f"Subtotal {ng(_tsum)}, to pay {ng(_tsum * 1.075)}"),
    ("Ask a student: 'How many bags of rice?' Type the answer in @E2", "Line total, subtotal, VAT and 'to pay' all change at once"),
    ("Ask two more students for the oil and noodles quantities", "Every answer updates instantly: nobody re-adds anything"),
    ("Click @F7 and read the formula bar", "=F..+F..: the cell stores the rule, not the answer. That is what makes Excel more than a table"),
    ("Type 0 in all three quantities", "Everything drops to ₦0 and comes back when you type again: the formulas wait for data"),
], reset=f"Reset: type {_till[0][2]}, {_till[1][2]} and {_till[2][2]} back in @E2:@E4")]

_feat = [("SUM", "every version", '=IFERROR(SUM(1,1)&"","✘")', "2"), ("IFS", "2019 and later", '=IFERROR(IFS(1=1,"✔ works"),"✘ #NAME?")', "✔ works"),
         ("TEXTJOIN", "2019 and later", '=IFERROR(TEXTJOIN("",TRUE,"✔"," works"),"✘ #NAME?")', "✔ works"),
         ("XLOOKUP", "2021 and Microsoft 365", '=IFERROR(XLOOKUP(2,{1,2},{"✘","✔ works"}),"✘ #NAME?")', "✔ works"),
         ("LET", "2021 and Microsoft 365", '=IFERROR(LET(x,"✔ works",x),"✘ #NAME?")', "✔ works"),
         ("UNIQUE (dynamic arrays)", "2021 and Microsoft 365", '=IFERROR(INDEX(UNIQUE({"✔ works";"✔ works"}),1),"✘ #NAME?")', "✔ works")]
I["1.5.2"] = [LV("Feature detector: open this block on any laptop", [
    [H("Function", span=2), None, H("Needs Excel", span=2), None, H("On this laptop")]] + [
    [C(f, span=2), None, C(v, span=2), None, OUT(fx, ans=a)] for f, v, fx, a in _feat],
    [("Point at column F on the tutor laptop (Excel 2021)", "Every row shows ✔ works (SUM shows 2)"),
     ("Ask: 'Who has Excel 2016, Excel for the web or a Mac?' Open this workbook on that machine (or on Excel for the web)",
      "Older versions show ✘ #NAME? from IFS/TEXTJOIN (2016) or XLOOKUP/LET/UNIQUE (2019): the version decides which functions exist"),
     ("Do File > Account > About Excel on the tutor laptop", "The version and build: compare with the detector"),
     ("Say: 'If a file shows #NAME? on XLOOKUP, check the version before blaming the formula'", "This course needs Excel 2021 or Microsoft 365")],
    reset=False, cf=[("@F2:@F7", '=LEFT(@F2,1)="✘"', "bad"), ("@F2:@F7", '=LEFT(@F2,1)<>"✘"', "good")])]

_plat = ["Windows desktop", "Mac desktop", "Excel for the web", "Phone or tablet"]
_feats = [("Formulas and charts", ["Yes", "Yes", "Yes", "Basic"]), ("Power Query (Week 2)", ["Yes", "Yes, fewer sources", "Refresh only", "No"]),
          ("Power Pivot / Data Model (Week 3)", ["Yes", "No", "No", "No"]), ("Macros / VBA", ["Yes", "Yes", "No", "No"]),
          ("PivotTables", ["Yes", "Yes", "Yes", "View only"])]


def _pf(vals):
    return "=" + "".join(f'IF(@F1="{p}","{v}",' for p, v in zip(_plat[:3], vals[:3])) + f'"{vals[3]}"' + ")" * 3


I["1.5.3"] = [LV("Pick your platform, see what you can do", [
    [SP("My platform"), None, None, None, IN(_plat[0], span=2)],
    [H("Feature", span=4), None, None, None, H("Available?", span=2)]] + [
    [C(f, span=4), None, None, None, OUT(_pf(v), span=2)] for f, v in _feats] + [
    [SP("Ready for this course?"), None, None, None,
     OUT('=IF(@F1="Windows desktop","Yes: everything works",IF(@F1="Mac desktop","Mostly: borrow a Windows laptop for Week 3","Use a Windows laptop for class"))',
         span=4)]],
    [("Ask each student which platform they use; start with Windows desktop in @F1", "Every feature says Yes"),
     ("Pick Mac desktop", "Power Pivot says No: Week 3's Data Model needs Windows"),
     ("Pick Excel for the web, then Phone or tablet", "More and more No's: good for viewing and light edits only"),
     ("Ask: 'Whose laptop needs sorting out before Week 2?'", "Plan it now, not on the day of the Power Query class")],
    reset="Reset: set @F1 to Windows desktop", dv=[("@F1", _plat)],
    cf=[("@F3:@F7", '=@F3="No"', "bad"), ("@F3:@F7", '=LEFT(@F3,3)="Yes"', "good")])]

_keeps = [("Formulas", "Yes", "No", "Yes"), ("₦ formats and colours", "Yes", "No", "Yes"), ("Several sheets", "Yes", "No", "Yes"),
          ("Excel tables", "Yes", "No", "Yes"), ("Macros", "No", "No", "Yes")]
_g154 = [[H("Does it survive?", span=3), None, None, H(".xlsx"), H(".csv"), H(".xlsm"), H("Score")]]
for i, (f, a, b, c) in enumerate(_keeps, 2):
    _g154.append([C(f, span=3), None, None, IN(None), IN(None), IN(None),
                  OUT(f'=IF(COUNTA(@E{i}:@G{i})<3,"",(@E{i}="{a}")+(@F{i}="{b}")+(@G{i}="{c}")&" / 3")')])
I["1.5.4"] = [LV("Predict, then prove: what survives each format?", _g154, [
    ("Before opening any file, fill the grid with the class: Yes or No for each cell", "Column H scores each row out of 3 when the row is full"),
    ("Run the PRACTICAL above: open the .xlsx, the .csv and the .xls", "The files prove each answer: the CSV keeps values only"),
    ("Go back to rows that scored below 3 / 3 and fix them", "The surprise for most classes: CSV loses even the second sheet"),
    ("Ask: 'You must email data to a bank's system. Which format? You must keep working on it. Which format?'",
     ".csv for the system (values only); .xlsx for your own work; .xlsm only when it has macros"),
], reset="Reset: select @E2:@G6 and press Delete", dv=[("@E2:@G6", ["Yes", "No"])],
    cf=[("@H2:@H6", '=LEFT(@H2,1)="3"', "good"), ("@H2:@H6", '=AND(@H2<>"",LEFT(@H2,1)<>"3")', "bad")])]

I["1.5.5"] = [LV("File-name checker: is this name safe?", [
    [SP("Proposed file name"), None, None, None, IN("Book1 (3) final FINAL.xlsx", span=4)],
    [H("Rule", span=4), None, None, None, H("Pass?")],
    [C("Has a year-month date (2025-01)", span=4), None, None, None,
     OUT('=IF(ISNUMBER(SEARCH("20??-??",@F1)),"✔","✘")')],
    [C("No spaces (use _ or -)", span=4), None, None, None, OUT('=IF(ISERROR(SEARCH(" ",@F1)),"✔","✘")')],
    [C("No 'final', 'copy' or '(1)'", span=4), None, None, None,
     OUT('=IF(AND(ISERROR(SEARCH("final",@F1)),ISERROR(SEARCH("copy",@F1)),ISERROR(SEARCH("(",@F1))),"✔","✘")')],
    [C("Ends in .xlsx", span=4), None, None, None, OUT('=IF(RIGHT(@F1,5)=".xlsx","✔","✘")')],
    [SP("Score"), None, None, None, OUT('=COUNTIF(@F3:@F6,"✔")&" / 4"')],
], [
    ("Read the name in @F1 and the four checks", "1 / 4: only the extension is right"),
    ("Ask the class for a better name; type it in @F1", "Each rule ticks as it is met"),
    ("Type SuperMart_Sales_2025-01.xlsx", "4 / 4: what, which and when, no spaces, no 'final'"),
    ("Press F12 and save a copy of this workbook to the Desktop with a 4 / 4 name, then delete it", "Ctrl+S saves; F12 asks where and under what name"),
], reset="Reset: type 'Book1 (3) final FINAL.xlsx' in @F1",
    cf=[("@F3:@F6", '=@F3="✔"', "good"), ("@F3:@F6", '=@F3="✘"', "bad")])]

I["1.5.6"] = [LV("How much work could a power cut cost you?", [
    [SP("AutoRecover saves every (minutes)"), None, None, None, IN(10, "int")],
    [SP("Power cuts per week while you work"), None, None, None, IN(3, "int")],
    [SP("AutoSave (file on OneDrive)"), None, None, None, IN("Off")],
    [SP("Work lost per cut, on average (minutes)"), None, None, None, OUT('=IF(@F3="On",0,@F1/2)', "dec1")],
    [SP("Work lost per week (minutes)"), None, None, None, OUT("=@F4*@F2", "dec1")],
    [SP("Work lost per 12-week term (hours)"), None, None, None, OUT("=@F5*12/60", "dec1")],
], [
    ("Read @F4:@F6 with Excel's default 10 minutes", "5 minutes per cut, 15 a week, 3 hours a term"),
    ("Ask: 'How many power cuts did you have this week?' Type the class answer in @F2", "The loss grows with every cut"),
    ("Type 5 in @F1 (then do File > Options > Save > every 5 minutes)", "Half the loss"),
    ("Set @F3 to On", "Zero: AutoSave writes every change to OneDrive. Version History (File > Info) brings back older copies"),
], reset="Reset: @F1 10, @F2 3, @F3 Off", dv=[("@F3", ["On", "Off"])])]

_parts = [("I show the address of the selected cell, like F12", "Name Box"), ("I show what is really inside a cell", "Formula bar"),
          ("I hold tabs such as Home, Insert and Data", "Ribbon"), ("I show the file name at the very top", "Title bar"),
          ("I add up selected numbers without a formula", "Status bar"), ("I let you move between sheets", "Sheet tabs")]
I["1.5.7"] = [LV("What am I? Point, then name it", [
    [H("Riddle", span=4), None, None, None, H("Class says", span=2), None, H("Check")]] + [
    [C(q, span=4), None, None, None, IN(None, span=2), None, CHK(tick(f"@F{i}", a))] for i, (q, a) in enumerate(_parts, 2)],
    [("Read riddle 1. A volunteer walks to the screen and points at the part; the class names it. Pick it in @F2", "✔ or ✘"),
     ("Do riddles 2 to 6 with a new volunteer each time", "Everybody now has the same names for the parts"),
     ("Final test: say 'look at the formula bar' and 'click the Name Box' without pointing", "The whole class looks at the right place")],
    reset="Reset: select @F2:@F7 and press Delete", dv=[("@F2:@F7", sorted(a for _, a in _parts))],
    cf=[("@H2:@H7", '=LEFT(@H2,1)="✔"', "good"), ("@H2:@H7", '=LEFT(@H2,1)="✘"', "bad")])]

_hunt = [("Home > Number > Percent Style (%)", 0.25, '=IF(LEFT(CELL("format",@D{i}),1)="P","✔ found it","…")'),
         ("Home > Number > Comma Style", 1234567, '=IF(LEFT(CELL("format",@D{i}),1)=",","✔ found it","…")'),
         ("Home > Number > Short Date (from the format list)", 45717, '=IF(LEFT(CELL("format",@D{i}),1)="D","✔ found it","…")'),
         ("Home > Number > Increase Decimal (until it shows 3.50)", 3.5, '=IF(LEFT(CELL("format",@D{i}),1)="F","✔ found it","…")')]
I["1.5.8"] = [LV("Ribbon hunt: find the command, press F9, get a tick", [
    [H("Command to find", span=2), None, H("Cell"), H("Proof (press F9)", span=2)]] + [
    [C(c, span=2), None, IN(v), OUT(f.format(i=i), span=2, ans="…")] for i, (c, v, f) in enumerate(_hunt, 2)],
    [("A volunteer clicks @D2 and finds Percent Style on the ribbon (Home tab, Number group). Press F9", "@E2 shows ✔ found it; 0.25 now reads 25%"),
     ("Next volunteer: Comma Style on @D3, then F9", "1,234,567.00 and a tick"),
     ("Next: Short Date on @D4 (the format dropdown in the Number group), then F9", "45717 becomes a date in March 2025"),
     ("Next: Increase Decimal on @D5 until it shows 3.50, then F9", "A tick. Ask: 'Which tab and group were all four in?' (Home > Number)")],
    reset="Reset: select @D2:@D5 > Home > Number format list > General; press F9",
    cf=[("@E2:@E5", '=LEFT(@E2,1)="✔"', "good")])]

I["1.5.9"] = [LV("Race: mouse vs KeyTips", [
    [H("Task", span=2), None, H("Mouse player"), H("KeyTips player"), H("KeyTips keys")],
    [C("Make it a percentage", span=2), None, IN(0.18), IN(0.18), C("Alt, H, P")],
    [C("Comma style", span=2), None, IN(2500000), IN(2500000), C("Alt, H, K")],
    [C("Bold", span=2), None, IN("Total"), IN("Total"), C("Ctrl+B (or Alt, H, 1)")],
    [None],
    [SP("Seconds taken (type them)"), None, None, None, IN(None, "int"), IN(None, "int")],
    [SP("Winner"), None, None, None, OUT('=IF(COUNT(@F6:@G6)<2,"",IF(@F6<@G6,"Mouse","KeyTips"))')],
], [
    ("Choose two volunteers. Mouse player works on column D, KeyTips player on column E. Start a phone stopwatch",
     "Both do the three tasks in their own column"),
    ("Type both times in @F6 (mouse) and @G6 (KeyTips)", "@F7 names the winner. With a little practice KeyTips win"),
    ("Press Alt once on the screen", "Letters appear on every tab: Alt then H opens Home and shows the letters of every Home command"),
    ("Right-click Sort A to Z (Data tab) > Add to Quick Access Toolbar; then press Alt", "The new QAT button has its own number (Alt, 4 or similar): one key for a command you use every day"),
], reset="Reset: retype 0.18, 2500000 and Total in @D2:@E4 with General format and no bold; delete @F6:@G6")]

I["1.5.10"] = [LV("Backstage hunt: answers only File > Info can give", [
    [H("Question", span=4), None, None, None, H("Class answer", span=2), None, H("Check")],
    [C("Who is the Author of this workbook?", span=4), None, None, None, IN(None, span=2), None, CHK(tick("@F2", "ETEH Bootcamp"))],
    [C("What is the Company property?", span=4), None, None, None, IN(None, span=2), None, CHK(tick("@F3", "ETEH"))],
    [C("Which year was it created?", span=4), None, None, None, IN(None, "int", span=2), None,
     CHK('=IF(@F4="","",IF(@F4=2026,"✔ right","✘ think again"))')],
    [C("What is the Title property?", span=4), None, None, None, IN(None, span=2), None,
     CHK(tick("@F5", f"ETEH Week 1 Tutor Practicals"))],
], [
    ("Ask the four questions. Nobody can answer from the sheet", "The answers are workbook properties"),
    ("Click File > Info (Backstage view). On the right: Properties > Show All Properties", "Title, Author, Company and Created are all there"),
    ("Type the answers in @F2:@F5", "Four ticks"),
    ("Change Title to 'ETEH Week 1 - edited' in Backstage, press Esc", "Properties are part of the file: they help people find and trust it"),
], reset="Reset: delete @F2:@F5; set the Title back to 'ETEH Week 1 Tutor Practicals' in File > Info and close without saving",
    cf=[("@H2:@H5", '=LEFT(@H2,1)="✔"', "good"), ("@H2:@H5", '=LEFT(@H2,1)="✘"', "bad")])]

I["1.5.11"] = [LV("Four cells all show 24. What is really inside?", [
    [H("Cell"), H("Shows"), H("Class guess", span=2), None, H("Reveal (formula bar)", span=2)],
    [C("A"), C(24), IN(None, span=2), None, OUT('=IF(@D2="","?",IF(ISFORMULA(@C2),"formula",IF(ISTEXT(@C2),"text","typed number")))', span=2, ans="?")],
    [C("B"), OUT("=12*2"), IN(None, span=2), None, OUT('=IF(@D3="","?",IF(ISFORMULA(@C3),"formula",IF(ISTEXT(@C3),"text","typed number")))', span=2, ans="?")],
    [C("C"), C("24", "text"), IN(None, span=2), None, OUT('=IF(@D4="","?",IF(ISFORMULA(@C4),"formula",IF(ISTEXT(@C4),"text","typed number")))', span=2, ans="?")],
    [C("D"), C(23.6, "int"), IN(None, span=2), None, OUT('=IF(@D5="","?",IF(@C5<>24,"typed 23.6, formatted to 0 decimals","typed number"))', span=2, ans="?")],
    [None],
    [SP("Sum of the four cells"), None, None, None, OUT("=SUM(@C2:@C5)", "dec1")],
], [
    ("Point at @C2:@C5: all show 24. Ask: 'Are they the same?' Take guesses (typed number / formula / text) into column D",
     "Column F reveals each one as soon as a guess is typed"),
    ("Click each cell and read the formula bar; type its address in the Name Box to jump", "24, =12*2, 24 (left-aligned text), 23.6"),
    ("Point at @F7", "71.6, not 96: SUM skips the text cell and uses the real 23.6. The formula bar tells the truth; the cell can mislead"),
    ("Type @C5 in the Name Box and press Enter", "The cursor jumps straight there: the Name Box is also a 'go to' box"),
], reset="Reset: select @D2:@D5 and press Delete", dv=[("@D2:@D5", ["typed number", "formula", "text"])])]

I["1.5.12"] = [LV("Call the address", [
    [H(""), H("Sales"), H("City"), H("Rider"), H("Km")],
    [C("Order 1"), C(240000, "naira"), HL("Kano"), C("Musa"), C(3.6)],
    [C("Order 2"), C(312000, "naira"), C("Lagos"), C("Joy"), HL(19.7)],
    [C("Order 3"), HL(494000, "naira"), C("Abuja"), C("Ada"), C(4.2)],
    [None],
    [H("Red cell", span=2), None, H("Class says the address", span=2), None, H("Check")],
    [C("Kano", span=2), None, IN(None, span=2), None, CHK('=IF(@D7="","",IF(UPPER(@D7)="@D2","✔ right","✘ it is @D2"))')],
    [C("19.7", span=2), None, IN(None, span=2), None, CHK('=IF(@D8="","",IF(UPPER(@D8)="@F3","✔ right","✘ it is @F3"))')],
    [C("₦494,000", span=2), None, IN(None, span=2), None, CHK('=IF(@D9="","",IF(UPPER(@D9)="@C4","✔ right","✘ it is @C4"))')],
    [SP("Column number of the Rider column (=COLUMN)"), None, None, None, OUT("=COLUMN(@E1)", "int")],
], [
    ("Point at the red 'Kano'. Ask: 'What is its address?' (column letter first, then row number)", "Type the answer in @D7: ✔ or ✘ with the right address"),
    ("Do the other two red cells", "Students read the column letter at the top and the row number at the left"),
    ("Click any cell and look at the Name Box and the highlighted headers", "The active cell's column letter and row number light up"),
    ("Point at @F10", "Rider is in column E, column number 5: Excel counts columns as numbers too"),
], reset="Reset: select @D7:@D9 and press Delete")]

d = B("1.5.13")
_r13 = d.AnnualRent
_dup = d[d.Type == "Duplex"].AnnualRent
_q13 = [("Select {AnnualRent@1}:{AnnualRent@10}. What is the Sum?", "=SUM({AnnualRent@1}:{AnnualRent@10})", int(_r13[:10].sum())),
        ("Select {AnnualRent:}. What is the Average?", "=AVERAGE({AnnualRent:})", float(_r13.mean())),
        ("Select {Bedrooms:}. What is the Sum?", "=SUM({Bedrooms:})", int(d.Bedrooms.sum())),
        ("Select {Area:}. What is the Count?", "=COUNTA({Area:})", len(d))]
I["1.5.13"] = [LV("Status-bar race: select, read, check", [
    [H("Challenge", span=4), None, None, None, H("Class reads"), H("Check")]] + [
    [C(q, span=4), None, None, None, IN(None, "int"), CHK(f'=IF(@F{i}="","",IF(ROUND(@F{i},0)=ROUND({f[1:]},0),"✔","✘"))')]
    for i, (q, f, _) in enumerate(_q13, 2)],
    [("Read challenge 1. A volunteer selects the range; the class reads the status bar aloud. Type the number in @F2", "✔ when it matches"),
     ("Do challenges 2 to 4", f"Sum {ng(_q13[0][2])}; Average {ng(_q13[1][2])}; Sum {_q13[2][2]}; Count {_q13[3][2]} (text gives Count only)"),
     ("Right-click the status bar > tick Minimum and Maximum; select {AnnualRent:} again",
      f"Min {ng(_r13.min())} and Max {ng(_r13.max())} appear"),
     ("View > Page Layout, then View > Normal (or the three icons at the bottom right)", "The sheet as printed pages, then back")],
    reset="Reset: select @F2:@F5 and press Delete",
    cf=[("@G2:@G5", '=@G2="✔"', "good"), ("@G2:@G5", '=@G2="✘"', "bad")])]

I["1.5.14"] = [LV("Guess the size of one sheet", [
    [H("Question", span=4), None, None, None, H("Class guess"), H("Excel says")],
    [C("How many rows in one sheet?", span=4), None, None, None, IN(None, "int"), OUT('=IF(@F2="","?",ROWS(B:B))', "int", ans="?")],
    [C("How many columns?", span=4), None, None, None, IN(None, "int"), OUT('=IF(@F3="","?",COLUMNS(1:1))', "int", ans="?")],
    [C("Years of daily sales that fit in the rows", span=4), None, None, None, None, OUT("=1048576/365", "int")],
], [
    ("Ask for guesses for rows and columns; type them in @F2 and @F3", "Column G reveals 1,048,576 and 16,384"),
    ("Press Ctrl+Down Arrow in an empty column, then Ctrl+Right Arrow in an empty row", "Row 1,048,576 and column XFD: the edges of the grid"),
    ("Point at @G4", "Almost 2,900 years of daily sales in one column"),
    ("Ask: 'So why does a 300,000-row file feel slow?'", "Size is rarely the limit; formulas and layout are. Week 2 (Power Query) handles big files"),
], reset="Reset: delete @F2:@F3; press Ctrl+Home")]

d = B("1.5.15")
I["1.5.15"] = [LV("Race: mouse vs keyboard on 50 rows", [
    [H("Task", span=4), None, None, None, H("Keys")],
    [C("Jump to the last transaction", span=4), None, None, None, C("Ctrl+Down")],
    [C("Select the whole Amount column of data", span=4), None, None, None, C("Ctrl+Shift+Down")],
    [C("Jump to the last column", span=4), None, None, None, C("Ctrl+Right")],
    [C("Back to the top of the sheet", span=4), None, None, None, C("Ctrl+Home")],
    [None],
    [SP("Last TxnID (type what you landed on)"), None, None, None, IN(None), CHK(tick("@F7", d.TxnID.iloc[-1]))],
    [SP("Seconds: mouse player / keyboard player"), None, None, None, IN(None, "int"), IN(None, "int")],
    [SP("Keyboard was faster by (seconds)"), None, None, None, OUT('=IF(COUNT(@F8:@G8)<2,"",@F8-@G8)', "int")],
], [
    ("Two volunteers: one may only scroll and click, the other only uses the keys in column F. Time each doing tasks 1 to 4",
     "Type the times in @F8 and @G8"),
    ("Ask the keyboard player for the last TxnID; type it in @F7", f"✔ {d.TxnID.iloc[-1]}"),
    ("Point at @F9", "The keyboard player is usually several seconds faster on 50 rows; on 10,000 rows the mouse loses by minutes"),
    ("Click {Amount@1} and press Ctrl+Shift+Down, then read the status bar", f"Sum {ng(d.Amount.sum())}: select, then read"),
], reset="Reset: delete @F7:@G8; press Ctrl+Home",
    cf=[("@G7", '=LEFT(@G7,1)="✔"', "good"), ("@G7", '=LEFT(@G7,1)="✘"', "bad")])]

I["1.5.16"] = [LV("A live link to a sheet that does not exist yet", [
    [SP("Value in A1 of a sheet named Practice"), None, None, None, OUT('=IFERROR(INDIRECT("\'Practice\'!A1"),"no Practice sheet yet")', span=3,
                                                                     ans="no Practice sheet yet")],
    [SP("Number of sheets in this workbook"), None, None, None, OUT("=SHEETS()", "int", ans=10)],
], [
    ("Read @F1 and @F2", "'no Practice sheet yet'; 10 sheets"),
    ("Press Shift+F11; double-click the new tab, type Practice, Enter", "A new sheet. Back here @F2 says 11"),
    ("On Practice type 500 in A1, then come back to this sheet", "@F1 shows 500: one sheet can read another"),
    ("Right-click the Practice tab > Tab Colour > green; drag the tab to the end", "Colour and order help people find sheets; the link still works"),
    ("Rename Practice to Practice2", "@F1 says 'no Practice sheet yet': a link written as text breaks when a sheet is renamed (normal references follow the rename)"),
], reset="Reset: right-click the Practice2 tab > Delete; @F1 and @F2 go back to the start")]

I["1.5.17"] = [LV("Show the Developer tab and add a real checkbox", [
    [SP("Order subtotal"), None, None, None, C(250000, "naira")],
    [SP("Checkbox linked here (TRUE / FALSE)"), None, None, None, IN(False)],
    [SP("VAT"), None, None, None, OUT("=IF(@F2,@F1*7.5%,0)", "naira")],
    [SP("To pay"), None, None, None, OUT("=@F1+@F3", "naira")],
], [
    ("File > Options > Customize Ribbon > tick Developer > OK", "A Developer tab appears on the ribbon"),
    ("Developer > Insert > Check Box (Form Control); draw it beside @F2; right-click it > Edit Text: Add VAT",
     "A real checkbox on the sheet"),
    ("Right-click the checkbox > Format Control > Cell link: @F2 > OK", "Ticking it writes TRUE in @F2; unticking writes FALSE"),
    ("Tick and untick the box", f"'To pay' switches between {ng(250000)} and {ng(250000 * 1.075)}: a control drives the formula"),
    ("File > Options > General: show the default font and 'Include this many sheets'", "Personal preferences; the Developer tab is the one this course needs"),
], reset="Reset: right-click the checkbox > Cut (deletes it); type FALSE in @F2")]


# ============================================================================================================== 1.6
_try = ["2025-03-02", "2/3/2025", "3 March", "08035551201", "0803 555 1201", "1,500", "15%", "'2025"]
_isdate = 'IFERROR(OR(LEFT(CELL("format",@D{i}),1)="D",AND(@D{i}>=36526,@D{i}<=54789,@D{i}=INT(@D{i}))),FALSE)'
_read = ('=IF(@D{i}="","",IF(ISTEXT(@D{i}),"Text: sits on the left, cannot be added",IF(ISLOGICAL(@D{i}),"Logical",IF(' + _isdate + ','
         '"Date: a number underneath ("&TEXT(@D{i},"0")&")",IF(LEFT(CELL("format",@D{i}),1)="P","Percentage: stored as "&@D{i},'
         '"Number: sits on the right, shown as "&TEXT(@D{i},"0"))))))')
I["1.6.1"] = [LV("Type it and see how Excel reads it", [
    [H("Try typing", span=2), None, H("Type here"), H("Excel read it as", span=5)]] + [
    [C(t, span=2), None, IN(None), OUT(_read.format(i=i), span=5, ans="")] for i, t in enumerate(_try, 2)],
    [("Type the first suggestion, 2025-03-02, in @D2 exactly as written", "'Date: a number underneath (45718)'. It sits on the right"),
     ("Type 2/3/2025 in @D3", "A date too, but is it 2 March or 3 February? It depends on the laptop's region: that is why we type yyyy-mm-dd"),
     ("Type 08035551201 in @D5", "Number 8035551201: the leading 0 is gone. Phone numbers must be text"),
     ("Type 0803 555 1201 in @D6 and '2025 in @D9", "Both Text: spaces and the apostrophe keep them as text"),
     ("Ask students for any entry they are unsure about and type it in a spare row", "The read-out settles every argument"),
     ("Point at the alignment of @D2:@D9", "Numbers and dates on the right, text on the left: a quick visual check")],
    reset="Reset: select @D2:@D9 > Home > Clear > Clear All, then format them as General")]

_types = [("a number", '=IF(@D{i}="","",IF(AND(ISNUMBER(@D{i}),NOT(' + _isdate + ')),"✔","✘"))'),
          ("text", '=IF(@D{i}="","",IF(ISTEXT(@D{i}),"✔","✘"))'),
          ("a date", '=IF(@D{i}="","",IF(AND(ISNUMBER(@D{i}),' + _isdate + '),"✔","✘"))'),
          ("a logical (TRUE / FALSE)", '=IF(@D{i}="","",IF(ISLOGICAL(@D{i}),"✔","✘"))'),
          ("an error", '=IF(ISERROR(@D{i}),"✔",IF(@D{i}="","","✘"))'),
          ("a blank", '=IF(ISBLANK(@D{i}),"✔ (it is empty)","✘")')]
I["1.6.2"] = [LV("Type challenge: make Excel produce each data type", [
    [H("Make a cell that holds…", span=2), None, H("Type here"), H("Check")]] + [
    [C(t, span=2), None, IN(None), CHK(f.format(i=i)) if "CELL" not in f else OUT(f.format(i=i), ans="")]
    for i, (t, f) in enumerate(_types, 2)] + [
    [SP("Types produced"), None, None, None, OUT('=COUNTIF(@E2:@E7,"✔*")&" / 6"', ans="1 / 6")]],
    [("Ask the class for something to type in @D2 that is a number", "✔. Then text in @D3 (any word)"),
     ("@D4 needs a date: someone types 2025-06-12", "✔ date"),
     ("@D5 needs a logical: type TRUE, or =5>3", "✔: TRUE and FALSE are their own type"),
     ("@D6 needs an error: ask how. Type =1/0", "#DIV/0! and ✔: errors are values too, and 1.7.12 explains each one"),
     ("Point at @D7: already ✔ while it is empty", "Blank is a type. Type a space in @D7: ✘. A space is text, not blank, a common hidden problem"),
     ("Read @F8", "6 / 6: number, text, date, logical, error, blank")],
    reset="Reset: select @D2:@D7 > Home > Clear > Clear All",
    cf=[("@E2:@E7", '=LEFT(@E2,1)="✔"', "good"), ("@E2:@E7", '=LEFT(@E2,1)="✘"', "bad")])]

d = B("1.6.3")
_valid = ["Abeokuta", "Abuja", "Enugu", "Ibadan", "Ilorin", "Kaduna", "Kano", "Lagos", "Onitsha"]
_bad3 = [(row_of(d, d.City == c), c) for c in d.City if c not in _valid]
_g163 = [[H("Allowed cities")]] + [[C(c)] for c in _valid]
_g163[1] += [None, SP("Cities not in the allowed list"), None, None, None,
             OUT(f"=SUMPRODUCT(--(COUNTIF(@B2:@B{len(_valid) + 1},{{City:}})=0))", "int", ans=len(_bad3))]
_g163[2] += [None, SP("Customers in Lagos"), None, None, None, OUT('=COUNTIF({City:},"Lagos")', "int")]
_g163[3] += [None, SP("Customers in Kaduna"), None, None, None, OUT('=COUNTIF({City:},"Kaduna")', "int")]
I["1.6.3"] = [LV("Typo counter: edit, replace and clear", _g163, [
    ("Read the counter in @H2", f"{len(_bad3)} cities are not in the allowed list: {', '.join(c for _, c in _bad3)}"),
    (f"Click {{City@{_bad3[0][0]}}} ({_bad3[0][1]}), press F2, delete the extra s, Enter",
     "F2 edits inside the cell. The counter drops by one; Lagos customers go from 1 to 2"),
    (f"Click {{City@{_bad3[1][0]}}} ({_bad3[1][1]}) and just type Kaduna, Enter", "Typing replaces the whole cell. Counter 0 turns green; Kaduna 1"),
    ("Click {Area@12}, press Delete", "The text goes but the border stays: Delete clears contents only"),
    ("Press Ctrl+Z, then Home > Clear > Clear All on {Area@12}", "Text and border both gone. Ctrl+Z again to restore"),
], reset=f"Reset: type {_bad3[0][1]} in {{City@{_bad3[0][0]}}} and {_bad3[1][1]} in {{City@{_bad3[1][0]}}}; Ctrl+Z any Area change",
    cf=[("@H2", "=@H2=0", "good"), ("@H2", "=@H2>0", "bad")])]

d = B("1.6.4")
_rent3 = int(d.AnnualRent[2])
I["1.6.4"] = [LV("Hide vs delete: watch four formulas react", [
    [H("Formula", span=4), None, None, None, H("Live")],
    [C("SUM of AnnualRent", span=4), None, None, None, OUT("=SUM({AnnualRent:})", "naira")],
    [C("SUBTOTAL(109, …) of AnnualRent: skips hidden rows", span=4), None, None, None, OUT("=SUBTOTAL(109,{AnnualRent:})", "naira")],
    [C("COUNTA of ListingID", span=4), None, None, None, OUT("=COUNTA({ListingID:})", "int")],
    [C(f"One cell: the third listing's rent ({d.ListingID[2]})", span=4), None, None, None, OUT("={AnnualRent@3}", "naira")],
], [
    ("Read the four results", f"{ng(d.AnnualRent.sum())}, the same, {len(d)}, {ng(_rent3)}"),
    (f"Right-click the row number of {d.ListingID[2]} > Hide", f"SUM stays; SUBTOTAL drops by {ng(_rent3)}; the single-cell link still shows {ng(_rent3)}. Hidden data still exists"),
    ("Select the rows either side > right-click > Unhide", "Back to the start"),
    (f"Select {d.ListingID[2]}'s row number and press Ctrl+- (delete)", f"SUM and SUBTOTAL drop by {ng(_rent3)}, COUNTA shows {len(d) - 1}, and the single-cell link shows #REF!: its cell is gone"),
    ("Press Ctrl+Z. Then select the same row and press Ctrl+Shift+= (insert)", "A blank row appears; SUM's range grows to include it: inserting inside a range is safe"),
    ("Double-click the right border of column header {Area} (Area)", "The column fits its longest area name"),
], reset="Reset: Ctrl+Z until the inserted row is gone and all rows are visible")]

d = B("1.6.5")
_v1 = int(d.Qty[0] * d.UnitPrice[0])
I["1.6.5"] = [LV("Paste the value, then change the data", [
    [H("", span=3), None, None, H("Holds"), H("Value")],
    [C("Formula: first order Qty × UnitPrice", span=3), None, None, OUT('=IF(ISFORMULA(@F2),"formula","value")', ans="formula"),
     OUT("={Qty@1}*{UnitPrice@1}", "naira")],
    [C("Paste Special > Values here →", span=3), None, None, OUT('=IF(@F3="","",IF(ISFORMULA(@F3),"formula","value only"))', ans=""),
     IN(None, "naira")],
    [C("Do they still agree?", span=3), None, None, None, OUT('=IF(@F3="","",IF(@F2=@F3,"Yes","No: the pasted copy is stale"))', span=3, ans="")],
    [None],
    [C("Paste Special > Multiply: copy this 1.1 →", span=3), None, None, None, IN(1.1, "dec2")],
], [
    ("Click @F2, Ctrl+C. Click @F3, right-click > Paste Values (the 123 icon)", f"@F3 shows {ng(_v1)}; @E3 says 'value only'"),
    (f"Change {{Qty@1}} from {int(d.Qty[0])} to 5", f"@F2 becomes {ng(5 * int(d.UnitPrice[0]))}; @F3 stays {ng(_v1)}: 'No: the pasted copy is stale'"),
    ("Press Ctrl+Z. Ask: 'When would you WANT a frozen value?'", "When sending a final report, or before deleting the data a formula points at"),
    ("Copy @F6 (1.1). Select {UnitPrice:} > right-click > Paste Special > Multiply > OK", "Every price rises 10% in one move, with no helper column"),
    ("Press Ctrl+Z", "Prices back to normal"),
], reset="Reset: delete @F3; Ctrl+Z any price or Qty change")]

_fill = [("Mon", None), ("Q1", None), ("INV-0001", None), (5, 10), ("Lagos", None)]
_g166 = [[H("Example 1"), H("Example 2"), H("Fill →"), H("→"), H("Last cell"), H("Class predicts it"), H("Check")]]
for i, (a, b) in enumerate(_fill, 2):
    _g166.append([IN(a), IN(b) if b is not None else C(None), C(None), C(None), C(None), IN(None),
                  CHK(f'=IF(OR(@F{i}="",@G{i}=""),"",IF(@F{i}=@G{i},"✔ the class was right","✘ Excel did "&@F{i}))')])
I["1.6.6"] = [LV("Predict, then drag: what will AutoFill put in the last cell?", _g166, [
    ("For each row ask: 'If I drag this right as far as @F2, what lands in that last cell?' Type the class prediction in column G",
     "Typical guesses: Thu, Q4, INV-0004, 25, 'Lagos 2'"),
    ("Select @B2 and drag its fill handle (the small square, bottom-right) to @F2", "Tue, Wed, Thu, Fri: four cells, so Fri. Many guessed Thu: count the cells"),
    ("Drag Q1 from @B3 to @F3", "Q2, Q3, Q4, then Q1 again: quarters wrap round"),
    ("Drag INV-0001 from @B4 to @F4", "INV-0005: a number at the end keeps counting"),
    ("Select @B5:@C5 (5 and 10) together and drag to @F5", "15, 20, 25: two examples set the step"),
    ("Drag Lagos from @B6 to @F6", "Lagos in every cell: no pattern, so AutoFill copies. Hold Ctrl while dragging a number to switch between copy and series"),
], reset="Reset: select @C2:@G6 and press Delete, then type 10 back in @C5",
    cf=[("@H2:@H6", '=LEFT(@H2,1)="✔"', "good"), ("@H2:@H6", '=LEFT(@H2,1)="✘"', "bad")])]

d = B("1.6.7")
_names = list(d.Name[:4])
_g167 = [[H("Name (source)", span=2), None, H("Flash Fill (Ctrl+E)"), H("Formula"), H("Still agree?")]]
for i, n in enumerate(_names, 2):
    _g167.append([IN(n, span=2), None, C(None), OUT(f'=LEFT(@B{i},FIND(" ",@B{i})-1)'),
                  CHK(f'=IF(@D{i}="","",IF(@D{i}=@E{i},"✔","✘ stale"))')])
I["1.6.7"] = [LV("Flash Fill vs a formula: change a name", _g167, [
    (f"Type {_names[0].split()[0]} in @D2, then click @D3 and press Ctrl+E", "Flash Fill fills the other first names; column F says ✔"),
    ("Point at column E", "A formula does the same job: =LEFT(name, FIND(\" \", name)-1)"),
    ("Change @B3 to 'Zainab Ige'", "The formula says Zainab; the Flash Fill cell still says the old name: ✘ stale. Flash Fill typed values, once"),
    ("Ask: 'Which would you use on next month's list?'", "Flash Fill for a one-off clean-up; a formula when the data will change"),
], reset=f"Reset: type '{_names[1]}' back in @B3; select @D2:@D5 and press Delete",
    cf=[("@F2:@F5", '=LEFT(@F2,1)="✔"', "good"), ("@F2:@F5", '=LEFT(@F2,1)="✘"', "bad")])]

_looks = [("Number, 1000 separator", "#,##0"), ("Currency ₦", "₦#,##0"), ("Millions (custom)", '₦0.0,,"m"'),
          ("Scientific", "0.00E+00"), ("Leave General", "General")]
_g168 = [[H("Apply this with Ctrl+1", span=2), None, H("The cell"), H("Value underneath"), H("Same as the first?")]]
for i, (lab, _) in enumerate(_looks, 2):
    _g168.append([C(lab, span=2), None, IN(6300000), OUT(f"=@D{i}*1", "0"), CHK(f'=IF(@D{i}=@$D$2,"✔ same value","✘ changed")')])
I["1.6.8"] = [LV("Five looks, one value", _g168 + [[None],
              [SP("Typed as text: '6,300,000 naira'", 2), None, IN("6,300,000 naira"), OUT('=IF(ISNUMBER(@D8),"number","TEXT: SUM will skip it")', span=3)]], [
    ("Select @D2, press Ctrl+1 > Number > 0 decimals, tick 'Use 1000 separator'", "6,300,000. Column E still shows 6300000; F says ✔ same value"),
    ("@D3: Ctrl+1 > Currency, symbol ₦, 0 decimals", "₦6,300,000"),
    ("@D4: Ctrl+1 > Custom, type ₦0.0,,\"m\"", "₦6.3m: each comma after the 0 divides the display by 1,000. The value is still 6300000"),
    ("@D5: Ctrl+1 > Scientific", "6.30E+06"),
    ("Point at @D8 (typed with the word naira)", "It is text: no format can make it add up. Format numbers; never type units into them"),
], reset="Reset: select @D2:@D6 > Ctrl+1 > General", cf=[("@F2:@F6", '=LEFT(@F2,1)="✔"', "good")])]

I["1.6.9"] = [LV("The % trap: same keystrokes, two results", [
    [H("", span=3), None, None, H("Cell formatted as %"), H("Cell left General")],
    [C("Room rate", span=3), None, None, C(63000, "naira"), C(63000, "naira")],
    [C("Type 10 here for a 10% discount", span=3), None, None, IN(None, "pct0"), IN(None)],
    [C("Price after discount = rate × (1 − discount)", span=3), None, None, OUT("=@E2*(1-@E3)", "naira"), OUT("=@F2*(1-@F3)", "naira")],
    [None],
    [C("Type 45718 here (date-formatted)", span=3), None, None, IN(None, "date")],
], [
    ("Type 10 in @E3 (already formatted as %)", f"It becomes 10%; the price is {ng(63000 * 0.9)}"),
    ("Type 10 in @F3 (General)", f"It stays 10, meaning 1000%; the price is {ng(63000 * (1 - 10))}: a negative price"),
    ("Fix @F3: type 10% (with the sign) or 0.1", f"{ng(63000 * 0.9)}. Format first, or type the % sign"),
    ("Type 45718 in @E6", "2025-03-02: a date is a formatted number, and the format decides what you see"),
], reset="Reset: select @E3:@F3 and @E6 and press Delete",
    cf=[("@E4:@F4", "=@E4<0", "bad"), ("@E4:@F4", "=@E4>0", "good")])]

_mt = [("EMP-305", "Bolaji Agu", 298000), ("EMP-301", "Precious Ekanem", 366000), ("EMP-303", "Precious Okeke", 406000),
       ("EMP-302", "Mfon Adeola", 587000)]
_g1610 = [[dict(v="Merged title (Merge & Center)", role="label", span=3), None, None, None,
           dict(v="Centred title (Center Across Selection)", role="label", across=3)],
          [H("StaffID"), H("Name"), H("Salary"), None, H("StaffID"), H("Name"), H("Salary")]]
for a, b, c in _mt:
    _g1610.append([C(a), C(b), C(c, "naira"), None, C(a), C(b), C(c, "naira")])
I["1.6.10"] = [LV("The merge trap: try to sort both lists", _g1610, [
    ("Click @B1, then @F1. Read the Name Box and the formula bar", "@B1 is one merged cell covering three; @F1 holds the text and @G1:@H1 are still separate cells"),
    ("Select @B1:@D6 (title + list) > Data > Sort A to Z", "Excel refuses: 'To do this, all the merged cells need to be the same size'"),
    ("Select @F1:@H6 > Data > Sort > by Salary, Largest to Smallest", "It sorts. The title still looks centred, and nothing is merged"),
    ("Click @F1 > Ctrl+1 > Alignment", "Horizontal: Center Across Selection. Same look, none of the problems"),
], reset="Reset: Ctrl+Z the sort")]

d = B("1.6.11")
_dist = {m: int((d.Total >= m).sum()) for m in (70, 60, 75)}
_kl = d.loc[d.Total.idxmin()]
_klk = row_of(d, d.MatricNo == _kl.MatricNo)
I["1.6.11"] = [LV("A rule that follows a number: move the distinction mark", [
    [SP("Distinction mark (totals at or above turn green)"), None, None, None, IN(70, "int")],
    [SP("Students at or above it"), None, None, None, OUT('=COUNTIF({Total:},">="&@F1)', "int")],
], [
    ("Look at the Total column", f"{_dist[70]} totals are already green: a live conditional format (Home > Conditional Formatting > Manage Rules shows it)"),
    ("Type 60 in @F1", f"{_dist[60]} green at once. The rule reads the mark from @F1, so nobody re-colours anything"),
    ("Type 75", f"Only {_dist[75]}"),
    (f"Type 70 back. Do the topic's own step (Less Than 50, red). Then change {{Total@{_klk}}} ({_kl.Name}, {int(_kl.Total)}) to 72",
     "Red disappears and green appears on that cell: formatting follows the data"),
], reset=f"Reset: type 70 in @F1 and {int(_kl.Total)} in {{Total@{_klk}}}; Home > Conditional Formatting > Clear Rules from Selected Cells for the red rule only",
    cf=[("{Total:}", "={Total@1}>=@$F$1", "good")])]

d = B("1.6.12")
_fq = [(d.TicketID.iloc[-1], "Priority", d.Priority.iloc[-1]), (d.TicketID.iloc[-3], "Channel", d.Channel.iloc[-3]),
       (d.TicketID.iloc[-4], "Category", d.Category.iloc[-4])]
I["1.6.12"] = [LV("Where am I? Answer without scrolling up", [
    [H("Question", span=4), None, None, None, H("Class answer", span=2), None, H("Check")]] + [
    [C(f"{c} of ticket {t}?", span=4), None, None, None, IN(None, span=2), None, CHK(tick(f"@F{i}", a))] for i, (t, c, a) in enumerate(_fq, 2)],
    [(f"Scroll so that only the last tickets show (header off screen). Ask question 1", "Students hesitate: which column is Priority?"),
     ("Click {TicketID@1} > View > Freeze Panes > Freeze Panes. Scroll down again", "The header stays on screen; question 1 is answered at once. Type it in @F2"),
     ("Answer questions 2 and 3 the same way", "✔ ✔"),
     ("View > Split, then View > Split again", "Four panes you can scroll separately, then gone"),
     ("View > Freeze Panes > Unfreeze Panes", "Back to normal (the next topic needs the sheet unfrozen)")],
    reset="Reset: delete @F2:@F4; make sure the panes are unfrozen",
    cf=[("@H2:@H4", '=LEFT(@H2,1)="✔"', "good"), ("@H2:@H4", '=LEFT(@H2,1)="✘"', "bad")])]

I["1.6.13"] = [LV("Predict the pages, then fix them", [
    [H("", span=4), None, None, None, H("Class guess"), H("Print preview says")],
    [C("Pages before any setting (this delivery list)", span=4), None, None, None, IN(None, "int"), IN(None, "int")],
    [C("Pages after Width: 1 page", span=4), None, None, None, IN(None, "int"), IN(None, "int")],
], [
    ("Select the 41 rows of the delivery list (header + 40). Ask: 'How many pages will this print on?' Type the guess in @F2",
     "Most guess 1"),
    ("Page Layout > Print Area > Set Print Area. Then Ctrl+P", "Two or more pages: the last columns fall onto their own page. Type the real number in @G2"),
    ("Esc. Page Layout > Width: 1 page; Orientation: Landscape. Ctrl+P again", "All 10 columns on one page wide. Type the number in @G3"),
    ("Page Layout > Print Titles > Rows to repeat at top: the header row. Ctrl+P and page down", "Every page starts with the header"),
], reset="Reset: Page Layout > Print Area > Clear Print Area; Width: Automatic; delete @F2:@G3")]

d = B("1.6.14")
_allowed = ["North-Central", "North-East", "North-West", "South-East", "South-South", "South-West"]
_codes = int((d.Zone.fillna("").str.len() == 2).sum())
_blanks = int(d.Zone.isna().sum())
_g1614 = [[H("Allowed zones")]] + [[C(z)] for z in _allowed]
_g1614[1] += [None, SP("Zone codes left (SW, SE ...)"), None, None, None, OUT("=SUMPRODUCT(--(LEN({Zone:})=2))", "int")]
_g1614[2] += [None, SP("Blank zones left"), None, None, None, OUT("=COUNTBLANK({Zone:})", "int")]
_g1614[3] += [None, SP("Not an allowed spelling"), None, None, None,
              OUT(f"=SUMPRODUCT(--(COUNTIF(@B2:@B7,{{Zone:}})=0))", "int", ans=_codes + _blanks)]
_blank_rows = [(row_of(d, d.Vendor == v), s) for v, s in zip(d.Vendor[d.Zone.isna()], d.State[d.Zone.isna()])]
_zone_of = {"Kaduna": "North-West", "Oyo": "South-West"}
I["1.6.14"] = [LV("Clean-up scoreboard: get every counter to 0", _g1614, [
    ("Read the scoreboard", f"{_codes} codes, {_blanks} blanks, {_codes + _blanks} cells not allowed"),
    ("Select {Zone:} > Ctrl+H: Find SW, Replace with South-West, tick Options > 'Match entire cell contents' > Replace All",
     f"'{int((d.Zone == 'SW').sum())} replacements'; the codes counter drops"),
    ("Repeat for SE → South-East, NW → North-West, SS → South-South", "Codes left: 0 (green)"),
    ("Select {Zone:} > F5 > Special > Blanks > OK", f"The {_blanks} empty cells are selected together"),
    ("Type the right zone in each: " + "; ".join(f"{{Zone@{k}}} ({s}) {_zone_of.get(s, '?')}" for k, s in _blank_rows),
     "Blanks 0; 'not allowed' 0. All green"),
    ("Select {Zone:} > Data > Data Validation > List > Source: select @B2:@B7 > OK. Try typing 'SW' in a zone cell",
     "Refused: the list stops the problem coming back"),
], reset="Reset: Ctrl+Z back through the changes (or retype the codes and clear the two blanks); Data Validation > Clear All",
    cf=[("@H2:@H4", "=@H2=0", "good"), ("@H2:@H4", "=@H2>0", "bad")])]


# ============================================================================================================== 1.7
d = B("1.7.1")
_ops = ["*", "+", "-", "/"]
_k171 = 1
I["1.7.1"] = [LV("Build a formula from its parts", [
    [SP("Pick an order"), None, None, None, IN(d.OrderID[0]), None, N("Each order's Qty and UnitPrice come from the table above")],
    [SP("Pick an operator"), None, None, None, IN("*")],
    [SP("Qty  (operator)  UnitPrice"), None, None, None,
     OUT('=INDEX({Qty:},MATCH(@F1,{OrderID:},0))&"  "&@F2&"  "&TEXT(INDEX({UnitPrice:},MATCH(@F1,{OrderID:},0)),"#,##0")', span=3)],
    [SP("Result"), None, None, None,
     OUT('=CHOOSE(MATCH(@F2,{"*","+","-","/"},0),INDEX({Qty:},MATCH(@F1,{OrderID:},0))*INDEX({UnitPrice:},MATCH(@F1,{OrderID:},0)),'
         'INDEX({Qty:},MATCH(@F1,{OrderID:},0))+INDEX({UnitPrice:},MATCH(@F1,{OrderID:},0)),'
         'INDEX({Qty:},MATCH(@F1,{OrderID:},0))-INDEX({UnitPrice:},MATCH(@F1,{OrderID:},0)),'
         'INDEX({Qty:},MATCH(@F1,{OrderID:},0))/INDEX({UnitPrice:},MATCH(@F1,{OrderID:},0)))', "#,##0.####")],
    [None],
    [SP("Type any formula here →"), None, None, None, IN(None)],
    [SP("What is inside that cell"), None, None, None,
     OUT('=IF(@F6="","",IFERROR(FORMULATEXT(@F6),"A typed value, not a formula: "&@F6))', span=3, ans="")],
], [
    ("Read @F3 and @F4", f"{int(d.Qty[0])}  *  {int(d.UnitPrice[0]):,} gives {ng(d.Qty[0] * d.UnitPrice[0])}: a formula is cells plus an operator"),
    ("Change @F2 to +", f"{int(d.Qty[0] + d.UnitPrice[0]):,}: the formula still works, but the answer is meaningless. Choose the operator that matches the question"),
    ("Put * back and pick another order in @F1", "The line value follows the order: one formula, any row"),
    ("Type 240000 in @F6", "@F7: 'A typed value, not a formula'. It looks the same as a formula result"),
    (f"Now click @F6 and type ={{Qty@{_k171}}}*{{UnitPrice@{_k171}}} (click the cells instead of typing their names)",
     f"@F7 shows the formula text. Same {ng(d.Qty[0] * d.UnitPrice[0])}, but this one will update"),
], reset=f"Reset: type {d.OrderID[0]} in @F1, * in @F2; delete @F6", dv=[("@F1", "{OrderID:}"), ("@F2", _ops)])]

d = B("1.7.2")
_fn = ["SUM", "AVERAGE", "MIN", "MAX", "COUNT"]
_vals = {"SUM": d.Bill.sum(), "AVERAGE": d.Bill.mean(), "MIN": d.Bill.min(), "MAX": d.Bill.max(), "COUNT": len(d)}
I["1.7.2"] = [LV("One range, five functions: pick a name", [
    [SP("Function name"), None, None, None, IN("SUM")],
    [SP("The formula you would type"), None, None, None, OUT('="="&@F1&"("&"{Bill:}"&")"', span=2)],
    [SP("Result on the 20 bills"), None, None, None,
     OUT('=CHOOSE(MATCH(@F1,{"SUM","AVERAGE","MIN","MAX","COUNT"},0),SUM({Bill:}),AVERAGE({Bill:}),MIN({Bill:}),MAX({Bill:}),COUNT({Bill:}))', "#,##0")],
    [SP("Without a function: the + formula you would need"), None, None, None,
     OUT('=IF(@F1="SUM","{Bill@1}+{Bill@2}+ … +{Bill@20}  (20 cells)",IF(@F1="AVERAGE","(… 20 cells …)/20","no simple + version"))', span=4)],
], [
    ("Read @F2:@F3", f"=SUM(...) gives {ng(_vals['SUM'])}: one name, one range"),
    ("Change @F1 to AVERAGE, then MIN, then MAX", f"{ng(_vals['AVERAGE'])}, {ng(_vals['MIN'])}, {ng(_vals['MAX'])}: same range, different question"),
    ("Pick COUNT", "20: how many bills, not how much"),
    ("Point at @F4 for MAX", "No simple + version: functions do jobs that arithmetic cannot"),
    ("In a spare cell type =SUM( and stop", "The tooltip shows SUM(number1, [number2], …): the arguments the function needs"),
], reset="Reset: type SUM in @F1", dv=[("@F1", _fn)])]

d = B("1.7.3")
_plus = "=" + "+".join(f"{{Revenue@{k}}}" for k in range(1, len(d) + 1))
_k3 = 5
I["1.7.3"] = [LV("Insert a booking: which total notices?", [
    [H("", span=3), None, None, H("Total"), H("Formula inside", span=3)],
    [C("Formula: every cell added with +", span=3), None, None, OUT(_plus, "naira"),
     C("=F…+F…+F…  (10 separate references)", span=3, text=True)],
    [C("Function: =SUM(range)", span=3), None, None, OUT("=SUM({Revenue:})", "naira"), C("=SUM(first:last)", span=3, text=True)],
    [C("Difference", span=3), None, None, OUT("=@E3-@E2", "naira")],
], [
    ("Read @E2 and @E3", f"Both {ng(d.Revenue.sum())}: the same answer today"),
    (f"Select the row number of {d.BookingID[_k3 - 1]} and press Ctrl+Shift+= to insert a row above it",
     "A blank row inside the bookings"),
    ("Type a new booking in it: AP-5011, Suite, 2, 150000, and 300000 under Revenue",
     f"SUM grows to {ng(d.Revenue.sum() + 300000)}; the + formula stays {ng(d.Revenue.sum())}. Difference ₦300,000 turns red"),
    ("Click @E2 and press F2", "The coloured boxes skip the new row: the + formula never heard of it"),
    (f"Ctrl+Z twice. Now delete the row of {d.BookingID[1]} (Ctrl+-)", "SUM simply shrinks; the + formula shows #REF!: one of its cells is gone"),
], reset="Reset: Ctrl+Z until the 10 original bookings are back",
    cf=[("@E4", "=@E4<>0", "bad")])]

_eq = [("5+3", "Text"), ("=5+3", "Calculation"), ("+5+3", "Calculation"), ("'=5+3", "Text"), ("= 5 + 3", "Calculation")]
_g174 = [[H("Type exactly", span=2), None, H("Class predicts"), H("Type it here"), H("Excel did", span=2), None, H("Check")]]
for i, (t, a) in enumerate(_eq, 2):
    _g174.append([C(t, span=2, text=True), None, IN(None), IN(None),
                  OUT(f'=IF(@E{i}="","",IF(ISFORMULA(@E{i}),"Calculation = "&@E{i},"Text: "&@E{i}))', span=2, ans=""), None,
                  OUT(f'=IF(OR(@D{i}="",@E{i}=""),"",IF(LEFT(@F{i},4)=LEFT(@D{i},4),"✔","✘"))', wrap=False, ans="")])
I["1.7.4"] = [LV("Text or calculation? Predict, then type", _g174, [
    ("For each row ask: 'Will Excel calculate this, or keep it as text?' Pick in column D", "Most get 5+3 and =5+3 right"),
    ("Type each entry in column E exactly as shown in column B", "5+3 stays text; =5+3 gives 8"),
    ("Look at @E4 (+5+3) in the formula bar", "Excel added the = for you: =+5+3. A leading + also starts a formula"),
    ("Look at @E5 ('=5+3)", "The apostrophe forces text: a way to show a formula without running it"),
    ("@E6 (= 5 + 3)", "Spaces inside are fine; only the first character matters"),
], reset="Reset: select @D2:@E6 and press Delete", dv=[("@D2:@D6", ["Text", "Calculation"])],
    cf=[("@H2:@H6", '=@H2="✔"', "good"), ("@H2:@H6", '=@H2="✘"', "bad")])]

_bod = [("=2+3*4", 2 + 3 * 4), ("=(2+3)*4", (2 + 3) * 4), ("=10-4/2", 10 - 4 / 2), ("=2^3*2", 2 ** 3 * 2), ("=-2^2", 4)]
_g175 = [[H("Formula", span=2), None, H("Class predicts"), H("Excel says"), H("Check")]]
for i, (f, v) in enumerate(_bod, 2):
    _g175.append([C(f, span=2, text=True), None, IN(None), OUT(f, ans=v), CHK(f'=IF(@D{i}="","",IF(@D{i}=@E{i},"✔","✘"))')])
_g175 += [[None],
          [SP("Target: make 20 using only 2, 3 and 4 →", 2), None, IN(None),
           OUT('=IF(@D8="","",IF(AND(@D8=20,ISNUMBER(FIND("2",FORMULATEXT(@D8))),ISNUMBER(FIND("3",FORMULATEXT(@D8))),'
               'ISNUMBER(FIND("4",FORMULATEXT(@D8)))),"✔ hit: "&FORMULATEXT(@D8),"✘ "&@D8&", try again"))', span=3, ans="")]]
I["1.7.5"] = [LV("BODMAS: predict before you press Enter", _g175, [
    ("Cover column E. Read the first formula and ask for a prediction; type it in @D2", "Many say 20; Excel says 14: × before +"),
    ("Do the rest one at a time", "20 (brackets first), 8 (÷ before −), 16 (power first)"),
    ("Last row, =-2^2 (@E6)", "Excel says 4: the minus sign is applied before the power. Write =-(2^2) for −4"),
    ("Ask a student to type a formula in @D8 that makes 20 from 2, 3 and 4", "For example =(2+3)*4. The check needs 20 and all three digits"),
], reset="Reset: select @D2:@D6 and @D8 and press Delete",
    cf=[("@F2:@F6", '=@F2="✔"', "good"), ("@F2:@F6", '=@F2="✘"', "bad")])]

d = B("1.7.6")
_trap = {3: "price", 4: "cost"}
_g176 = [[H("Product", span=2), None, H("Profit per unit"), H("Formula inside", span=3)]]
for k in range(1, 6):
    if k == 3:
        f = f"={{UnitPrice@{k}}}-{int(d.UnitCost[k - 1])}"
    elif k == 4:
        f = f"={int(d.UnitPrice[k - 1])}-{{UnitCost@{k}}}"
    else:
        f = f"={{UnitPrice@{k}}}-{{UnitCost@{k}}}"
    _g176.append([C(d.Product[k - 1], span=2), None, OUT(f, "naira"), C("(press Ctrl+` to see)", span=3)])
_g176 += [[SP("Total of these five", 2), None, OUT("=SUM(@D2:@D6)", "naira")],
          [SP("Same total straight from the table", 2), None,
           OUT("=SUMPRODUCT({UnitPrice@1}:{UnitPrice@5}-{UnitCost@1}:{UnitCost@5})", "naira")]]
_p6 = d.head(5)
I["1.7.6"] = [LV("Two of these formulas have a number typed in. Find them", _g176, [
    ("Read @D2:@D6 and both totals", f"All look right; both totals are {ng((_p6.UnitPrice - _p6.UnitCost).sum())}"),
    (f"Change {{UnitCost@3}} ({d.Product[2]}) from {int(d.UnitCost[2]):,} to 30000",
     f"The table total drops by {ng(30000 - d.UnitCost[2])}; @D4 does not move. @D8 and @D7 disagree (red)"),
    (f"Change {{UnitPrice@4}} ({d.Product[3]}) from {int(d.UnitPrice[3]):,} to 20000", "@D5 does not move either"),
    ("Press Ctrl+` (the key left of 1) to show formulas", f"@D4 holds ...-{int(d.UnitCost[2])} and @D5 holds {int(d.UnitPrice[3])}-...: typed numbers go stale"),
    ("Fix both by clicking the cells instead of typing numbers. Ctrl+` again", "The totals agree again (green)"),
], reset=f"Reset: type {int(d.UnitCost[2])} in {{UnitCost@3}} and {int(d.UnitPrice[3])} in {{UnitPrice@4}}",
    cf=[("@D7:@D8", "=@D$7<>@D$8", "bad"), ("@D7:@D8", "=@D$7=@D$8", "good")])]

d = B("1.7.7")
_g177 = [[SP("VAT rate (one cell)", 3), None, None, IN(0.075, "pct")],
         [H("Product"), H("Price"), None, None, H("VAT with $  (=Price*@$E$1)", tok=True), H("VAT without $  (copied)"), H("Formula in that cell", span=2)]]
for j in range(5):
    gi = 3 + j
    _g177.append([C(d.Product[j]), OUT(f"={{UnitPrice@{j + 1}}}", "naira"), None, None,
                  OUT(f"=@C{gi}*@$E$1", "naira"), OUT(f"=@C{gi}*@E{1 + j}", "naira"),
                  C(f"=@C{gi}*@E{1 + j}", tok=True, span=2)])
I["1.7.7"] = [LV("Copy a VAT formula down, with and without $", _g177, [
    ("Point at @F3:@F7 and @G3:@G7", f"With $: every row has VAT. Without $: only {d.Product[0]} is right; the rest show ₦0"),
    ("Read column H", "Without $ the rate reference slid down one row per row (@E1, @E2, @E3 …), onto empty cells"),
    ("Change the rate in @E1 to 10%", "The whole $ column updates; the copied column still has one correct cell"),
    ("Click @G3, click on @E1 inside the formula bar and press F4", "It becomes @$E$1. Copy @G3 down to @G7: all rows correct now"),
    ("Press F4 again two more times on that reference", "@E$1 (row locked), then @$E1 (column locked): mixed references"),
], reset="Reset: type 7.5% in @E1; Ctrl+Z the copy (column G must again show one right row and four ₦0)",
    ok_empty=["E2", "E3", "E4", "E5"])]

d = B("1.7.8")
I["1.7.8"] = [LV("Payroll calculator: pick a staff member", [
    [SP("Staff member"), None, None, None, IN(d.Name[0])],
    [SP("Pay rise to test"), None, None, None, IN(0, "pct0")],
    [SP("Working days this month"), None, None, None, IN(22, "int")],
    [None],
    [SP("Monthly salary after the rise  (salary × (1 + rise))"), None, None, None,
     OUT("=INDEX({MonthlySalary:},MATCH(@F1,{Name:},0))*(1+@F2)", "naira")],
    [SP("Annual salary  (× 12)"), None, None, None, OUT("=@F5*12", "naira")],
    [SP("Bonus  (× bonus %)"), None, None, None, OUT("=@F5*INDEX({Bonus:},MATCH(@F1,{Name:},0))", "naira")],
    [SP("Daily rate  (÷ working days)"), None, None, None, OUT("=@F5/@F3", "naira")],
    [SP("Change from the old salary  (−)"), None, None, None, OUT("=@F5-INDEX({MonthlySalary:},MATCH(@F1,{Name:},0))", "naira")],
], [
    ("Read @F5:@F9", f"{d.Name[0]}: {ng(d.MonthlySalary[0])} a month, {ng(d.MonthlySalary[0] * 12)} a year, bonus {ng(d.MonthlySalary[0] * d.Bonus[0])}, {ng(d.MonthlySalary[0] / 22)} a day"),
    ("Type 10% in @F2", f"Every line moves; the change is {ng(d.MonthlySalary[0] * 0.1)}. All four operators are at work"),
    ("Type 20 in @F3", f"Only the daily rate changes: {ng(d.MonthlySalary[0] * 1.1 / 20)}"),
    ("Type 0 in @F3", "#DIV/0!: dividing by zero is impossible (more in 1.7.12)"),
    ("Pick another name in @F1", "Same formulas, new person"),
], reset=f"Reset: {d.Name[0]} in @F1, 0% in @F2, 22 in @F3", dv=[("@F1", "{Name:}")])]

d = B("1.7.9")
_kano = d[d.City == "Kano"].RainfallMm
_kz = row_of(d, (d.City == "Kano") & (d.RainfallMm == 0))
_fx = '=IF(@F1="Both",{f}({{RainfallMm:}}),{f}IFS({{RainfallMm:}},{{City:}},@F1))'
I["1.7.9"] = [LV("Pick a city, then break COUNT", [
    [SP("City"), None, None, None, IN("Both")],
    [SP("SUM"), None, None, None, OUT('=IF(@F1="Both",SUM({RainfallMm:}),SUMIFS({RainfallMm:},{City:},@F1))', "#,##0")],
    [SP("AVERAGE"), None, None, None, OUT(_fx.format(f="AVERAGE"), "#,##0.0")],
    [SP("MIN"), None, None, None, OUT(_fx.format(f="MIN"), "#,##0")],
    [SP("MAX"), None, None, None, OUT(_fx.format(f="MAX"), "#,##0")],
    [SP("COUNT  (numbers only)"), None, None, None, OUT('=IF(@F1="Both",COUNT({RainfallMm:}),COUNTIFS({City:},@F1,{RainfallMm:},">=0"))', "int")],
    [SP("COUNTA  (anything not empty)"), None, None, None, OUT('=IF(@F1="Both",COUNTA({RainfallMm:}),COUNTIFS({City:},@F1,{RainfallMm:},"<>"))', "int")],
], [
    ("Read the results for Both", f"Total {d.RainfallMm.sum():,} mm, average {d.RainfallMm.mean():.1f}, MIN 0, MAX {d.RainfallMm.max()}, 24 numbers"),
    ("Pick Kano in @F1", f"Average {_kano.mean():.1f}, MIN 0: Kano has {int((_kano == 0).sum())} dry months. 0 is a number, so it counts"),
    (f"Type dry over {{RainfallMm@{_kz}}} (a Kano 0)", f"COUNT drops to 11 while COUNTA stays 12; the Kano average rises to {_kano.sum() / (len(_kano) - 1):.1f}: text is skipped"),
    ("Delete that cell instead (blank)", "Same effect: a blank is not a zero. Missing months make the average look wetter"),
    ("Pick Lagos", f"Average {d[d.City == 'Lagos'].RainfallMm.mean():.1f}: more than double Kano's"),
], reset=f"Reset: type 0 in {{RainfallMm@{_kz}}}, Both in @F1", dv=[("@F1", ["Both", "Lagos", "Kano"])])]

d = B("1.7.10")
_st = "Benue"
_avg = d[d.State == _st].YieldTonnes.mean()
I["1.7.10"] = [LV("Fill the fx boxes, the checker marks it", [
    [SP("State to average"), None, None, None, IN(_st)],
    [SP("Build it here with fx: AVERAGEIF →"), None, None, None, IN(None, "dec2")],
    [SP("Checker"), None, None, None,
     OUT('=IF(@F2="","",IF(NOT(ISFORMULA(@F2)),"✘ that was typed, not built",IF(ROUND(@F2,2)=ROUND(AVERAGEIF({State:},@F1,{YieldTonnes:}),2),'
         '"✔ correct: "&FORMULATEXT(@F2),"✘ check the three boxes")))', span=4, ans="")],
], [
    ("Click @F2 > fx (left of the formula bar) > search 'average if' > AVERAGEIF > OK", "The Function Arguments box opens with three boxes"),
    ("Range: select {State:}. Criteria: click @F1. Average_range: select {YieldTonnes:}. OK",
     f"{_avg:.2f} tonnes; the checker says ✔ and shows the formula fx wrote"),
    ("Change @F1 to Ogun", f"{d[d.State == 'Ogun'].YieldTonnes.mean():.2f}: it was built with a cell, so it updates"),
    ("Click @F2 and press fx again", "The same box reopens with your entries: an easy way to edit a long formula"),
], reset=f"Reset: delete @F2, type {_st} in @F1", dv=[("@F1", sorted(d.State.unique()))],
    cf=[("@F3", '=LEFT(@F3,1)="✔"', "good"), ("@F3", '=LEFT(@F3,1)="✘"', "bad")])]

d = B("1.7.11")
_bills = [int(x) for x in d.Bill[:8]]
_gap = 4                                # 0-based position left empty: a meter not read this month
_g1711 = [[H("Meter"), H("Bill")]]
for j in range(8):
    _g1711.append([C(d.MeterNo[j]), C(_bills[j], "naira") if j != _gap else HL(None, "naira")])
_g1711 += [[L("Alt+= here →"), IN(None, "naira"), None, OUT('=IF(@C10="","",IF(@C10=SUM(@C2:@C9),"✔ all 8 rows","✘ AutoSum stopped at the gap: only "&TEXT(@C10,"#,##0")))', span=4, ans="")]]
_below = sum(_bills[_gap + 1:])
I["1.7.11"] = [LV("AutoSum guesses the range: watch it guess wrong", _g1711, [
    ("Click @C10 and press Alt+=", f"Excel proposes a range: only the cells below the gap ({d.MeterNo[_gap]} has no reading)"),
    ("Press Enter", f"{ng(_below)} and ✘: AutoSum stops at the first empty cell"),
    (f"Type 0 in @C{2 + _gap}", f"Still {ng(_below)}: the formula keeps its old range. Click @C10, press F2 to see"),
    ("Delete @C10. Select @C2:@C10 and press Alt+=", f"✔ {ng(sum(_bills))}: select the range first and AutoSum cannot guess wrong"),
    ("Home > AutoSum drop-down > Max in a spare cell", "The same trick gives AVERAGE, COUNT, MAX and MIN"),
], reset=f"Reset: delete @C10 and @C{2 + _gap}",
    cf=[("@E10", '=LEFT(@E10,1)="✔"', "good"), ("@E10", '=LEFT(@E10,1)="✘"', "bad")])]

d = B("1.7.12")
_err = ('"#NULL!: two ranges that do not meet","#DIV/0!: dividing by zero or by an empty cell","#VALUE!: text where a number is needed",'
        '"#REF!: the cell it pointed at was deleted","#NAME?: a misspelt function or name","#NUM!: an impossible number",'
        '"#N/A: the value was not found","getting data","#SPILL!: something blocks the answer","","","","#CALC!: an empty result"')
_dec = '=IF(@E{i}="","",IF(NOT(ISERROR(@E{i})),"No error",IFERROR(INDEX({{' + _err + '}},ERROR.TYPE(@E{i})),"another error")))'
_make = [("Divide by zero", "=10/0"), ("Misspell a function", "=SUMM(5)"), ("Add text to a number", '="abc"+1'),
         ("Square root of a negative", "=SQRT(-4)"), ("Look up a city that is not there", '=MATCH("Zaria",{"Kano","Lagos"},0)')]
_g1712 = [[H("Make this error", span=2), None, H("Type"), H("Here"), H("Excel's message decoded", span=4)]]
for i, (lab, f) in enumerate(_make, 2):
    _g1712.append([C(lab, span=2), None, C(f, text=True), IN(None), OUT(_dec.format(i=i), span=4, ans="")])
_g1712 += [[None],
           [SP("Speed of delivery (km/h)", 2), None, IN(d.DeliveryID[3]),
            OUT('=INDEX({Km:},MATCH(@D8,{DeliveryID:},0))/(INDEX({ActualMins:},MATCH(@D8,{DeliveryID:},0))/60)', "dec1", ans="#DIV/0!"),
            OUT(_dec.format(i=8), span=4, ans="#DIV/0!: dividing by zero or by an empty cell")]]
I["1.7.12"] = [LV("Error factory: make each error, then read it", _g1712, [
    ("Type the five formulas from column D into @E2:@E6, one at a time", "Each error appears; column F explains it in plain words"),
    ("Point at @E8: delivery DL-7004", "#DIV/0!: its ActualMins is 0"),
    (f"Pick {d.DeliveryID[6]} in @D8", "#VALUE!: someone typed n/a in ActualMins"),
    ("Pick DL-7001", f"{d.Km[0] / (d.ActualMins[0] / 60):.1f} km/h: no error"),
    ("Fix the data: type 45 for DL-7004's ActualMins, then pick it again", f"{d.Km[3] / 0.75:.1f} km/h. Fix the cause first; hide errors with IFERROR only when they are expected"),
], reset=f"Reset: delete @E2:@E6, type 0 back in DL-7004's ActualMins, pick {d.DeliveryID[3]} in @D8",
    dv=[("@D8", "{DeliveryID:}")])]

d = B("1.7.13")
_q = [int(x) for x in d.Qty[:8]]
_p = [int(x) for x in d.UnitPrice[:8]]
_hole = 4
_g1713 = [[H("Order"), H("UnitPrice"), H("Qty"), H("Sales")]]
for j in range(8):
    _g1713.append([C(d.OrderID[j]), C(_p[j], "naira"), HL(None) if j == _hole else C(_q[j]), C(None, "naira")])
_g1713 += [[SP("Sales cells filled", 3), None, None, OUT('=COUNT(@E2:@E9)&" of 8"')]]
I["1.7.13"] = [LV("Double-click the fill handle: where does it stop?", _g1713, [
    ("Click @E2, type =@C2*@D2, Enter. Click @E2 again", f"{ng(_p[0] * _q[0])}"),
    ("Double-click the small square at the bottom-right of @E2", f"It fills down and stops at {d.OrderID[_hole - 1]}: the red Qty cell next to it is empty. @E10 says {_hole} of 8"),
    ("Ask: 'Would you have noticed in a list of 5,000 rows?'", "Always press Ctrl+Down after filling to check it reached the end"),
    (f"Type {_q[_hole]} in the red cell. Select @E2:@E{1 + _hole} and double-click the fill handle again", "8 of 8"),
    ("Click @E9 and press F2", "=@C9*@D9: each copy points at its own row (relative references)"),
], reset="Reset: delete @E2:@E9 and the red Qty cell")]

r14, u14, h14 = B("1.7.14", 1), B("1.7.14", 2), B("1.7.14", 3)
_m0 = 1 - r14.UnitCost.sum() / r14.UnitPrice.sum()
I["1.7.14"] = [LV("Three sectors, three dials", [
    [H("Sector", span=2), None, H("Dial"), H("Set to"), H("Live result", span=2), None, H("Status")],
    [C("Retail", span=2), None, C("Discount on every price"), IN(0, "pct0"),
     OUT("=1-SUM({1:UnitCost:})/(SUM({1:UnitPrice:})*(1-@E2))", "pct", span=2), None,
     CHK('=IF(@F2<0.1,"✘ margin below 10%","✔ healthy margin")')],
    [C("University", span=2), None, C("Pass mark"), IN(50, "int"),
     OUT('=COUNTIF({2:Total:},">="&@E3)/COUNT({2:Total:})', "pct", span=2), None, CHK('=IF(@F3<0.75,"✘ under 75% pass","✔ 75%+ pass")')],
    [C("Hospital", span=2), None, C("New admissions today"), IN(0, "int"),
     OUT("=(SUM({3:Occupied:})+@E4)/SUM({3:Beds:})", "pct", span=2), None, CHK('=IF(@F4>0.85,"✘ over 85%: crowding","✔ room to spare")')],
], [
    ("Read @F2:@F4", f"Margin {pc(_m0, 1)}, pass rate {pc((u14.Total >= 50).mean(), 1)}, occupancy {pc(h14.Occupied.sum() / h14.Beds.sum(), 1)}"),
    ("Ask: 'How big a discount before the margin falls under 10%?' Try 5% in @E2, then 10%",
     f"5% → {pc(1 - r14.UnitCost.sum() / (r14.UnitPrice.sum() * 0.95), 1)}; 10% → {pc(1 - r14.UnitCost.sum() / (r14.UnitPrice.sum() * 0.9), 1)} (red)"),
    ("Pass mark 55 in @E3", f"{pc((u14.Total >= 55).mean(), 1)}: red. The same scores look very different under a stricter rule"),
    ("Admissions: type 2, then 3 in @E4", f"{pc((h14.Occupied.sum() + 2) / h14.Beds.sum(), 1)} then {pc((h14.Occupied.sum() + 3) / h14.Beds.sum(), 1)}: the 85% line is crossed"),
    ("Ask: 'What is the same in all three?'", "Each is a sum or count divided by another: the same few formulas work in any sector"),
], reset="Reset: 0% in @E2, 50 in @E3, 0 in @E4",
    cf=[("@H2:@H4", '=LEFT(@H2,1)="✔"', "good"), ("@H2:@H4", '=LEFT(@H2,1)="✘"', "bad")])]


# ============================================================================================================== 1.8
d = B("1.8.1")
_all = "{StaffID@1}:{Status@%d}" % len(d)
_k2 = 2
I["1.8.1"] = [LV("Dataset health check: break the rules, watch the checks", [
    [H("Rule", span=4), None, None, None, H("Live check"), H("OK?")],
    [C("One record per row: every StaffID is different", span=4), None, None, None,
     OUT('=SUMPRODUCT(({StaffID:}<>"")/COUNTIF({StaffID:},{StaffID:}&""))&" unique of "&ROWS({StaffID:})'),
     CHK('=IF(SUMPRODUCT(({StaffID:}<>"")/COUNTIF({StaffID:},{StaffID:}&""))=ROWS({StaffID:}),"✔","✘")')],
    [C("No empty cells in the rectangle", span=4), None, None, None, OUT(f'=COUNTBLANK({_all})&" empty"'),
     CHK(f'=IF(COUNTBLANK({_all})=0,"✔","✘")')],
    [C("One fact per cell: no Location holds two places", span=4), None, None, None,
     OUT('=COUNTIF({Location:},"*/*")+COUNTIF({Location:},"*,*")&" cells with two facts"', ans="0 cells with two facts"),
     CHK('=IF(COUNTIF({Location:},"*/*")+COUNTIF({Location:},"*,*")=0,"✔","✘")', )],
    [C("Numbers stored as numbers: every salary adds up", span=4), None, None, None,
     OUT('=COUNT({MonthlySalary:})&" of "&ROWS({MonthlySalary:})&" are numbers"'),
     CHK('=IF(COUNT({MonthlySalary:})=ROWS({MonthlySalary:}),"✔","✘")')],
], [
    ("Read the four checks", f"All ✔: {len(d)} records, {len(d.columns)} variables, one fact per cell. This rectangle is a dataset"),
    (f"Type {d.StaffID[0]} over {{StaffID@{_k2}}}", f"Rule 1 ✘: {len(d) - 1} unique of {len(d)}. Two rows now claim to be the same person"),
    (f"Ctrl+Z. Type Kano/Lagos in {{Location@1}}", "Rule 3 ✘: one cell, two facts. You can no longer count staff per city"),
    (f"Ctrl+Z. Type 366,000 naira in {{MonthlySalary@1}}", "Rule 4 ✘ (text, not a number), and the totals will quietly skip it"),
    (f"Ctrl+Z. Delete {{Dept@3}}", "Rule 2 ✘: an empty cell. Is it unknown, or did someone forget?"),
], reset="Reset: Ctrl+Z until all four checks are ✔",
    cf=[("@G2:@G5", '=@G2="✔"', "good"), ("@G2:@G5", '=@G2="✘"', "bad")])]

d = B("1.8.2")
_vars = list(d.columns)
I["1.8.2"] = [LV("Pick a record and a variable: they cross at one cell", [
    [SP("Record (a row): StaffID"), None, None, None, IN(d.StaffID[6])],
    [SP("Variable (a column)"), None, None, None, IN("Location")],
    [SP("The cell where they cross"), None, None, None,
     OUT('=IFERROR(INDEX({StaffID@1}:{Status@%d},MATCH(@F1,{StaffID:},0),MATCH(@F2,{StaffID}{h}:{Status}{h},0)),"not found")' % len(d), span=2)],
    [SP("Its address"), None, None, None,
     OUT('=IFERROR(CHAR(64+COLUMN({StaffID@1})-1+MATCH(@F2,{StaffID}{h}:{Status}{h},0))&(ROW({StaffID@1})-1+MATCH(@F1,{StaffID:},0)),"")')],
    [None],
    [SP("Records (rows)"), None, None, None, OUT("=ROWS({StaffID:})", "int")],
    [SP("Variables (columns)"), None, None, None, OUT("=COLUMNS({StaffID}{h}:{Status}{h})", "int")],
], [
    ("Read @F3:@F4", f"{d.Name[6]}'s Location is {d.Location[6]}: one record × one variable = one cell"),
    ("Change @F2 to MonthlySalary, then Rating", f"{int(d.MonthlySalary[6]):,}, then {int(d.Rating[6])}: the same record, different facts"),
    ("Change @F1 to another StaffID", "The same variable for a different person"),
    ("Ask: 'Where would a new staff member go? A new fact, like Phone?'", f"A new row (records {len(d)} → {len(d) + 1}); a new column (variables {len(d.columns)} → {len(d.columns) + 1})"),
    ("Right-click the Status column header > Insert, type Phone in the header", f"@F7 becomes {len(d.columns) + 1}. Ctrl+Z"),
], reset=f"Reset: {d.StaffID[6]} in @F1, Location in @F2", dv=[("@F1", "{StaffID:}"), ("@F2", _vars)])]

n3 = B("1.8.3", 1)
_lk = int(n3.AnnualRent[(n3.Area == "Lekki Phase 1") & (n3.Type == "Duplex")].iloc[0])
I["1.8.3"] = [LV("Sort one column in each: which keeps its rows together?", [
    [H("Rent of the Lekki Phase 1 Duplex (should be " + f"{ng(_lk)})", span=4), None, None, None, H("Reads"), H("OK?")],
    [C("From the normal range (left)", span=4), None, None, None,
     OUT('=SUMIFS({1:AnnualRent:},{1:Area:},"Lekki Phase 1",{1:Type:},"Duplex")', "naira"), CHK(f'=IF(@F2={_lk},"✔","✘ rows scrambled")')],
    [C("From the Excel table (right)", span=4), None, None, None,
     OUT('=SUMIFS(tCompare[AnnualRent],tCompare[Area],"Lekki Phase 1",tCompare[Type],"Duplex")', "naira"),
     CHK(f'=IF(@F3={_lk},"✔","✘ rows scrambled")')],
], [
    ("Read @F2:@F3", f"Both {ng(_lk)}"),
    ("Left range: select only its AnnualRent cells > Data > Sort Largest to Smallest. In the warning choose 'Continue with the current selection'",
     "Rents move, areas do not. @F2 now reads someone else's rent: ✘ rows scrambled"),
    ("Press Ctrl+Z", "Fixed. The warning was there to protect you"),
    ("Table: click the AnnualRent filter button > Sort Largest to Smallest", "Whole rows move together: @F3 stays ✔"),
    ("Click any cell in the table and look at the ribbon", "A Table Design tab, and the table's name tCompare: things a normal range does not have"),
], reset="Reset: Ctrl+Z the sorts",
    cf=[("@G2:@G3", '=LEFT(@G2,1)="✔"', "good"), ("@G2:@G3", '=LEFT(@G2,1)="✘"', "bad")])]

d = B("1.8.4")
I["1.8.4"] = [LV("Is it a table yet? A cell that only works once it is", [
    [SP("Bookings in a table called tBookings"), None, None, None,
     OUT('=IFERROR(ROWS(INDIRECT("tBookings[BookingID]")),"no table called tBookings yet")', span=3, ans="no table called tBookings yet")],
    [SP("Cancelled bookings in tBookings"), None, None, None,
     OUT('=IFERROR(COUNTIF(INDIRECT("tBookings[Status]"),"Cancelled"),"…")', span=3, ans="…")],
], [
    ("Read @F1", "'no table called tBookings yet': the bookings are a normal range"),
    ("Click {BookingID@1} > Ctrl+T > tick 'My table has headers' > OK", "Bands and filter buttons appear, but @F1 still says no: the new table is called Table1 or similar"),
    ("Table Design > Table Name: type tBookings > Enter", f"@F1 shows {len(d)} and @F2 shows {int((d.Status == 'Cancelled').sum())}: the formula found the table by name"),
    ("Type a new booking in the row under the table: AP-5026, then Tab across, Status Cancelled", f"The table grows: {len(d) + 1} bookings, {int((d.Status == 'Cancelled').sum()) + 1} cancelled"),
    ("Table Design > Convert to Range > Yes", "Back to a normal range: @F1 goes back to 'no table'"),
], reset="Reset: delete the new booking row; if the table still exists, Table Design > Convert to Range, then Home > Clear > Clear Formats on the old table area")]

d = B("1.8.5")
_crops = sorted(d.Crop.unique())
I["1.8.5"] = [LV("Table formatting that follows a choice", [
    [SP("Highlight this crop in the table"), None, None, None, IN("Rice")],
    [SP("Farms growing it"), None, None, None, OUT("=COUNTIF(tStyle[Crop],@F1)", "int")],
    [SP("Average yield (tonnes)"), None, None, None, OUT("=AVERAGEIF(tStyle[Crop],@F1,tStyle[YieldTonnes])", "dec2")],
], [
    ("Read @F2:@F3", f"Rice: {int((d.Crop == 'Rice').sum())} farms, {d[d.Crop == 'Rice'].YieldTonnes.mean():.2f} t each. Their rows are highlighted"),
    ("Pick Cassava in @F1", f"Only {int((d.Crop == 'Cassava').sum())} rows light up, at {d[d.Crop == 'Cassava'].YieldTonnes.mean():.2f} t: cassava is weighed fresh, so it is heavier"),
    ("Click in the table > Table Design > pick a dark style", "The highlight still sits on top: conditional formatting beats the table style"),
    ("Table Design > untick Banded Rows; tick First Column", "Stripes go; FarmID turns bold. Pick the style back"),
], reset="Reset: Rice in @F1; restore the original table style", dv=[("@F1", _crops)],
    cf=[("{FarmID@1}:{YieldTonnes@%d}" % len(d), "=${Crop@1}=@$F$1", "blue")])]

d = B("1.8.6")
_stores = sorted(d.Store.unique())
_cats = sorted(d.Category.unique())
_v = lambda s, c: int(d[(d.Store == s) & (d.Category == c)].Sales.sum())
I["1.8.6"] = [LV("Structured references read like a sentence", [
    [SP("Store"), None, None, None, IN("Bodija")],
    [SP("Category"), None, None, None, IN("Electronics")],
    [SP("Sales  =SUMIFS(tOrders[Sales], tOrders[Store], store, tOrders[Category], category)"), None, None, None,
     OUT("=SUMIFS(tOrders[Sales],tOrders[Store],@F1,tOrders[Category],@F2)", "naira")],
    [SP("The formula inside @F3, live"), None, None, None, OUT('=FORMULATEXT(@F3)', span=4, ans="")],
    [SP("Orders in the table"), None, None, None, OUT("=ROWS(tOrders[OrderID])", "int")],
], [
    ("Read @F3", f"Bodija Electronics: {ng(_v('Bodija', 'Electronics'))}. Read @F4 aloud: it says what it adds, no cell addresses"),
    ("Pick Lekki and Home", f"{ng(_v('Lekki', 'Home'))}"),
    ("Pick Garki and Home", "₦0: no such orders. A zero, not an error"),
    ("Rename the table's Sales header to Revenue (type over it)", "@F4 now reads tOrders[Revenue]: Excel rewrote the formula for you. With C5:C34 nobody would notice the meaning"),
    ("Type Sales back in the header", "The formula follows again"),
], reset="Reset: Bodija in @F1, Electronics in @F2; header back to Sales", dv=[("@F1", _stores), ("@F2", _cats)])]

d = B("1.8.7")
_top = d.sort_values("Total", ascending=False, kind="stable")
_fac = d.sort_values(["Faculty", "Total"], ascending=[True, False], kind="stable")
I["1.8.7"] = [LV("Who is in row 1? Predict, sort, check", [
    [H("", span=3), None, None, H("Live: first row of tSort", span=2), None, H("Class predicts"), H("Check")],
    [C("Name in the first row", span=3), None, None, OUT("=INDEX(tSort[Name],1)", span=2), None, IN(None),
     CHK('=IF(@G2="","",IF(@G2=@E2,"✔","✘"))')],
    [C("Name in the last row", span=3), None, None, OUT("=INDEX(tSort[Name],ROWS(tSort[Name]))", span=2), None, IN(None),
     CHK('=IF(@G3="","",IF(@G3=@E3,"✔","✘"))')],
    [C("Total in the first row", span=3), None, None, OUT("=INDEX(tSort[Total],1)", "int", span=2)],
], [
    ("Read @E2:@E4", f"Data in matric-number order: {d.Name[0]} first"),
    ("Ask: 'After sorting by Total, largest first, who is first? Who is last?' Type the guesses in @G2:@G3", "Students scan the Total column"),
    ("Total filter button > Sort Largest to Smallest", f"{_top.Name.iloc[0]} ({_top.Total.iloc[0]}) first, {_top.Name.iloc[-1]} ({_top.Total.iloc[-1]}) last. Ask: '{_top.Name.iloc[1]} also has {_top.Total.iloc[1]}: why second?' Ties keep their old order"),
    ("Data > Sort > Faculty A to Z, Add Level > Total Largest to Smallest > OK", f"{_fac.Name.iloc[0]} ({_fac.Faculty.iloc[0]}, {_fac.Total.iloc[0]}) is first: the best student in the first faculty"),
    ("MatricNo filter button > Sort A to Z", "Back to the original order"),
], reset="Reset: sort MatricNo A to Z; delete @G2:@G3",
    cf=[("@H2:@H3", '=@H2="✔"', "good"), ("@H2:@H3", '=@H2="✘"', "bad")])]

d = B("1.8.8")
_ch = [(int(d[d.City == "Ibadan"].Fee.sum()), int((d.City == "Ibadan").sum()), "City = Ibadan"),
       (int(d[d.Status == "Late"].Fee.sum()), int((d.Status == "Late").sum()), "Status = Late"),
       (int(d[d.Rider == "Rukayat Okafor"].Fee.sum()), int((d.Rider == "Rukayat Okafor").sum()), "Rider = Rukayat Okafor")]
_g188 = [[SP("Rows showing  =SUBTOTAL(103, …)"), None, None, None, OUT("=SUBTOTAL(103,tFilter[DeliveryID])", "int")],
         [SP("Fees showing  =SUBTOTAL(109, …)"), None, None, None, OUT("=SUBTOTAL(109,tFilter[Fee])", "naira")],
         [SP("All fees  =SUM(…), ignores the filter"), None, None, None, OUT("=SUM(tFilter[Fee])", "naira")],
         [None],
         [H("Crack the filter: make the table show…", span=4), None, None, None, H("Cracked?")]]
for j, (fee, n, _) in enumerate(_ch):
    gi = 6 + j
    _g188.append([C(f"{n} rows worth {ng(fee)}", span=4), None, None, None,
                  CHK(f'=IF(AND(@F1={n},@F2={fee}),"✔ cracked","…")')])
I["1.8.8"] = [LV("Crack the filter", _g188, [
    ("Read @F1:@F3", f"{len(d)} rows, {ng(d.Fee.sum())} both ways: nothing filtered yet"),
    ("Challenge 1: ask the class which filter gives the first target. Try their idea", f"Answer: {_ch[0][2]}. @F2 drops to {ng(_ch[0][0])}; @F3 stays {ng(d.Fee.sum())}"),
    ("Clear the filter (Data > Clear). Challenge 2", f"{_ch[1][2]}: {_ch[1][1]} rows"),
    ("Clear. Challenge 3: only 5 rows", f"{_ch[2][2]}. Ask: 'which one cell tells you the filter is on?' The funnel icon on the header"),
    ("Data > Clear", f"All {len(d)} rows back"),
], reset="Reset: Data > Clear (all filters off)",
    cf=[("@F6:@F8", '=LEFT(@F6,1)="✔"', "good")])]

d = B("1.8.9")
_u = d.drop_duplicates()
_dups = len(d) - len(_u)
_over = int(d.Amount.sum() - _u.Amount.sum())
I["1.8.9"] = [LV("Duplicate detector: before and after", [
    [SP("Rows in the table"), None, None, None, OUT("=ROWS(tDup[TxnID])", "int")],
    [SP("Different TxnIDs"), None, None, None, OUT("=SUMPRODUCT(1/COUNTIF(tDup[TxnID],tDup[TxnID]))", "int")],
    [SP("Duplicate rows"), None, None, None, OUT("=@F1-@F2", "int")],
    [SP("Total amount"), None, None, None, OUT("=SUM(tDup[Amount])", "naira")],
    [None],
    [SP("If only the Agent box were ticked, rows left"), None, None, None, OUT("=SUMPRODUCT(1/COUNTIF(tDup[Agent],tDup[Agent]))", "int")],
], [
    ("Read @F1:@F4", f"{len(d)} rows, {len(_u)} different IDs: {_dups} duplicates. The total is overstated by {ng(_over)}"),
    ("Ask: 'Which columns should Remove Duplicates compare?' Point at @F6", f"Agent alone would leave only {d.Agent.nunique()} rows: real transactions deleted. Compare all columns, or the ID"),
    ("Click in the table > Data > Remove Duplicates > keep all boxes ticked > OK", f"'{_dups} duplicate values found and removed; {len(_u)} unique values remain'. @F3 is 0; the total drops by {ng(_over)}"),
    ("Press Ctrl+Z", f"The {_dups} copies come back: always check the count message before you move on"),
], reset="Reset: Ctrl+Z until @F1 shows %d" % len(d),
    cf=[("@F3", "=@F3>0", "bad"), ("@F3", "=@F3=0", "good")])]

d = B("1.8.10")
_mg = int((d.UnitPrice - d.UnitCost).sum())
I["1.8.10"] = [LV("Watch the table grow", [
    [SP("Rows in tCalc"), None, None, None, OUT("=ROWS(tCalc[ProductID])", "int")],
    [SP("Columns in tCalc"), None, None, None, OUT("=COLUMNS(tCalc[#Headers])", "int", ans=len(d.columns))],
    [SP("Total of a Margin column"), None, None, None,
     OUT('=IFERROR(SUM(INDIRECT("tCalc[Margin]")),"no Margin column yet")', "naira", span=2, ans="no Margin column yet")],
], [
    ("Read @F1:@F3", f"{len(d)} rows, {len(d.columns)} columns, no Margin column"),
    ("Type Margin in the cell right of UnitCost's header, Enter", f"The table grows: @F2 shows {len(d.columns) + 1}. @F3 shows ₦0 (an empty column)"),
    ("In the first Margin cell type = then click UnitPrice, type -, click UnitCost, Enter", f"Excel writes =[@UnitPrice]-[@UnitCost] and fills all {len(d)} rows: @F3 = {ng(_mg)}"),
    ("Type P13 under the last ProductID, then a price and cost", f"@F1 shows {len(d) + 1}; the Margin formula copied itself into the new row"),
], reset="Reset: delete the P13 row (right-click > Delete > Table Rows) and the Margin column (right-click > Delete > Table Columns)")]

d = B("1.8.11")
_dflt = int(d[d.Status == "Default"].LoanAmount.sum())
I["1.8.11"] = [LV("Name the table, then use the name", [
    [SP("Loan book in a table called tLoans"), None, None, None,
     OUT('=IFERROR(SUM(INDIRECT("tLoans[LoanAmount]")),"no table called tLoans yet")', "naira", span=3, ans="no table called tLoans yet")],
    [SP("Share of the book in Default"), None, None, None,
     OUT('=IFERROR(SUMIFS(INDIRECT("tLoans[LoanAmount]"),INDIRECT("tLoans[Status]"),"Default")/SUM(INDIRECT("tLoans[LoanAmount]")),"…")',
         "pct", ans="…")],
], [
    ("Read @F1", "'no table called tLoans yet': the table exists, but with a meaningless name"),
    ("Click in the table > Table Design > Table Name: type tLoans > Enter", f"@F1 = {ng(d.LoanAmount.sum())}; @F2 = {pc(_dflt / d.LoanAmount.sum(), 1)}"),
    ("Table Design > tick Total Row. Under LoanAmount pick Sum", f"{ng(d.LoanAmount.sum())} at the bottom of the table"),
    ("Status filter button > tick only Default", f"The Total Row shows {ng(_dflt)}: it uses SUBTOTAL, so it follows the filter. @F1 still shows the full book"),
    ("Data > Clear", "All 20 loans again"),
], reset="Reset: Data > Clear; untick Total Row; rename the table back to tTotal")]

d = B("1.8.12")
_n = len(d)
I["1.8.12"] = [LV("Add a month: which average notices?", [
    [H("", span=4), None, None, None, H("Rows used"), H("Average price")],
    [C("By table name  =AVERAGE(tGrow[PricePerLitre])", span=4), None, None, None,
     OUT("=ROWS(tGrow[PricePerLitre])", "int"), OUT("=AVERAGE(tGrow[PricePerLitre])", "dec1")],
    [C("By address  =AVERAGE(first:last cell)", span=4), None, None, None,
     OUT("=ROWS({PricePerLitre@1}:{PricePerLitre@%d})" % _n, "int"), OUT("=AVERAGE({PricePerLitre@1}:{PricePerLitre@%d})" % _n, "dec1")],
], [
    ("Read @F2:@G3", f"Both use {_n} rows and give {d.PricePerLitre.mean():.1f}"),
    ("Type Kano, Jan, 1010 in the row under the table", f"The table grows: row count {_n + 1}, average {(d.PricePerLitre.sum() + 1010) / (_n + 1):.1f}. The address version still says {_n} rows"),
    ("Ask: 'Next month someone adds June for Kano. Which report would be wrong?'", "The address one, silently. Tables keep every formula, chart and pivot up to date"),
], reset="Reset: right-click the Kano row > Delete > Table Rows",
    cf=[("@G2:@G3", "=@$G$2<>@$G$3", "bad")])]


# ============================================================================================================== 1.9
_cases = [("Each cell in a Location column says 'Ikeja, Lagos'", "Untidy", "Law 3: two values in one cell"),
          ("Jan, Feb, Mar … Dec are twelve separate columns of prices", "Untidy", "Law 2: Month is one variable spread over 12 columns"),
          ("One row per transaction: TxnID, Date, Agent, Amount", "Tidy", "Every row a record, every column a variable"),
          ("The total at the bottom was typed in from a calculator", "Untidy", "Law 10: a typed result goes stale"),
          ("Unresolved tickets have an empty satisfaction cell", "Tidy", "Law 7: blank = unknown, which is correct"),
          ("Check-in dates are typed as 03/04/2025", "Untidy", "Law 6: March or April? Use yyyy-mm-dd"),
          ("A blank row separates January's sales from February's", "Untidy", "Law 5: Ctrl+T, sort and filters stop at the gap")]
_g191 = [[H("Situation", span=4), None, None, None, H("Class vote"), H("Verdict", span=3)]]
for i, (s_, a, why) in enumerate(_cases, 2):
    _g191.append([C(s_, span=4), None, None, None, IN(None),
                  OUT(f'=IF(@F{i}="","",IF(@F{i}="{a}","✔ {a}: {why}","✘ It is {a.lower()}: {why}"))', span=3, ans="")])
_g191.append([SP("Class score"), None, None, None, OUT(f'=COUNTIF(@G2:@G{len(_cases) + 1},"✔*")&" / {len(_cases)}"', ans=f"0 / {len(_cases)}")])
I["1.9.1"] = [LV("Tidy or untidy? Vote first, then reveal", _g191, [
    ("Read situation 1 aloud. Hands up: tidy or untidy? Pick the majority in @F2", "The verdict names the law it breaks or follows"),
    ("Go through the rest the same way", "Each verdict previews one of the laws in this module"),
    ("Read @F9", "Use the score to see which laws need the most attention today"),
], reset=f"Reset: select @F2:@F{len(_cases) + 1} and press Delete", dv=[(f"@F2:@F{len(_cases) + 1}", ["Tidy", "Untidy"])],
    cf=[(f"@G2:@G{len(_cases) + 1}", '=LEFT(@G2,1)="✔"', "good"), (f"@G2:@G{len(_cases) + 1}", '=LEFT(@G2,1)="✘"', "bad")])]

t2 = B("1.9.2", 2)
_tw_top = '=IF(MAX({1:Total 1:})>=MAX({1:Total 2:}),INDEX({1:Student 1:},MATCH(MAX({1:Total 1:}),{1:Total 1:},0)),INDEX({1:Student 2:},MATCH(MAX({1:Total 2:}),{1:Total 2:},0)))'
I["1.9.2"] = [LV("Same question, two layouts: count the effort", [
    [SP("Count students at or above this total"), None, None, None, IN(60, "int")],
    [None],
    [H("", span=2), None, H("Untidy (2 per row)", span=2), None, H("Tidy (1 per row)", span=2), None, H("Agree?")],
    [C("Students at or above", span=2), None, OUT('=COUNTIF({1:Total 1:},">="&@F1)+COUNTIF({1:Total 2:},">="&@F1)', "int", span=2), None,
     OUT('=COUNTIF({2:Total:},">="&@F1)', "int", span=2), None, CHK('=IF(@D4=@F4,"✔","✘")')],
    [C("Top student", span=2), None, OUT(_tw_top, span=2), None, OUT("=INDEX({2:Name:},MATCH(MAX({2:Total:}),{2:Total:},0))", span=2), None,
     CHK('=IF(@D5=@F5,"✔","✘")')],
    [C("Formula length (characters)", span=2), None, OUT("=LEN(FORMULATEXT(@D5))", "int", span=2, ans=""), None,
     OUT("=LEN(FORMULATEXT(@F5))", "int", span=2, ans=""), None],
    [C("Average for Engineering only", span=2), None, C("impossible: no Faculty column", span=2), None,
     OUT('=AVERAGEIF({2:Faculty:},"Engineering",{2:Total:})', "dec1", span=2)],
], [
    ("Read @D4:@F5", f"Both layouts agree: {int((t2.Total >= 60).sum())} students at 60+, top {t2.Name[t2.Total.idxmax()]}"),
    ("Change @F1 to 50, then 70", f"{int((t2.Total >= 50).sum())}, then {int((t2.Total >= 70).sum())}: still the same answers"),
    ("Point at @D6:@F6", "The untidy formula is several times longer: every question needs two halves glued together"),
    ("Point at @D7", "The untidy layout has no room for a Faculty: one record per row leaves space for every fact"),
], reset="Reset: type 60 in @F1",
    cf=[("@H4:@H5", '=@H4="✔"', "good"), ("@H4:@H5", '=@H4="✘"', "bad")])]

w3 = B("1.9.3", 1)
_mk, _mo = ["Bodija", "Kurmi", "Mile 12", "Oil Mill", "Wuse"], ["Jan", "Feb", "Mar", "Apr"]
_wide_all = "{1:Jan@1}:{1:Apr@%d}" % len(w3)
I["1.9.3"] = [LV("Ask three questions of each layout", [
    [SP("Market"), None, None, None, IN("Mile 12")],
    [SP("Month"), None, None, None, IN("Apr")],
    [None],
    [H("Question", span=2), None, H("Wide (untidy)", span=2), None, H("Long (tidy)", span=2), None, H("Agree?")],
    [C("Price for that market and month", span=2), None,
     OUT(f"=INDEX({_wide_all},MATCH(@F1,{{1:Market:}},0),MATCH(@F2,{{1:Jan}}{{1:h}}:{{1:Apr}}{{1:h}},0))", "naira", span=2), None,
     OUT("=SUMIFS({2:Price:},{2:Market:},@F1,{2:Month:},@F2)", "naira", span=2), None, CHK('=IF(@D5=@F5,"✔","✘")')],
    [C("Average for that month (all markets)", span=2), None,
     OUT(f"=AVERAGE(INDEX({_wide_all},0,MATCH(@F2,{{1:Jan}}{{1:h}}:{{1:Apr}}{{1:h}},0)))", "naira", span=2), None,
     OUT("=AVERAGEIFS({2:Price:},{2:Month:},@F2)", "naira", span=2), None, CHK('=IF(ROUND(@D6,0)=ROUND(@F6,0),"✔","✘")')],
    [C("Average for that market (all months)", span=2), None,
     OUT(f"=AVERAGE(INDEX({_wide_all},MATCH(@F1,{{1:Market:}},0),0))", "naira", span=2), None,
     OUT("=AVERAGEIFS({2:Price:},{2:Market:},@F1)", "naira", span=2), None, CHK('=IF(ROUND(@D7,0)=ROUND(@F7,0),"✔","✘")')],
], [
    ("Read @D5:@F7", f"Mile 12 in April: {ng(int(w3.set_index('Market').loc['Mile 12', 'Apr']))} both ways; the averages agree too"),
    ("Change the market and month", "Still the same answers. So why prefer the long layout?"),
    ("Click @D5, @D6 and @D7 in turn and read the formula bar", "Three different shapes: a row, a column, a cell. The long layout uses the same AVERAGEIFS pattern every time: just name the column to filter"),
    ("Ask: 'May prices arrive. What changes in each layout?'", "Wide: a new column, and every range must be stretched. Long: five new rows at the bottom, same formulas"),
    ("Click in the long table > Insert > PivotTable > OK; Market to Rows, Month to Columns, Price to Values", "The wide view rebuilt from the long data in seconds. The reverse is much harder"),
], reset="Reset: Mile 12 in @F1, Apr in @F2; delete any PivotTable sheet", dv=[("@F1", _mk), ("@F2", _mo)],
    cf=[("@H5:@H7", '=@H5="✔"', "good"), ("@H5:@H7", '=@H5="✘"', "bad")])]

d = B("1.9.4")
I["1.9.4"] = [LV("Split station: type a location, the formulas split it", [
    [SP("Type a location here (Store, City)"), None, None, None, IN(d.Location[0], span=2)],
    [SP("Store  =LEFT(text, FIND(\",\", text)-1)"), None, None, None,
     OUT('=IFERROR(LEFT(@F1,FIND(",",@F1)-1),"✘ no comma: cannot split")', span=2)],
    [SP("City  =TRIM(MID(text, FIND(\",\", text)+1, 50))"), None, None, None,
     OUT('=IFERROR(TRIM(MID(@F1,FIND(",",@F1)+1,50)),"✘ no comma: cannot split")', span=2)],
    [None],
    [SP("Orders in this city (counted from the combined column)"), None, None, None, IN("Lagos")],
    [SP("Count with a wildcard  =COUNTIF(Location, \"*, \"&city)"), None, None, None, OUT('=COUNTIF({Location:},"*, "&@F5)', "int")],
], [
    ("Read @F2:@F3", f"{d.Location[0].split(',')[0]} and {d.Location[0].split(',')[1].strip()}: two facts that were sharing one cell"),
    ("Type Wuse, Abuja in @F1", "Wuse and Abuja"),
    ("Type Wuse - Abuja (dash, no comma)", "✘ no comma: one inconsistent entry breaks the rule. Splitting needs a consistent separator"),
    ("Read @F6, then change @F5 to Abuja", f"Counting from a combined column needs wildcard tricks: {int(d.Location.str.endswith(', Lagos').sum())} Lagos orders. After splitting it is a plain COUNTIF on City"),
    ("Do the topic's step: select {Location:} > Data > Text to Columns > Delimited > Comma", "Store and City in two columns: tidy"),
], reset=f"Reset: type '{d.Location[0]}' in @F1 and Lagos in @F5; Ctrl+Z any Text to Columns",
    cf=[("@F2:@F3", '=LEFT(@F2,1)="✘"', "bad")])]

u5 = B("1.9.5", 1)
_z5 = [z for z in u5.Zone if isinstance(z, str)]
_box = "OFFSET({1:Zone@1},0,0,%d,3)" % len(u5)
_hdr = "OFFSET({1:Zone}{1:h},0,0,1,3)"
I["1.9.5"] = [LV("Two header rows mislead a lookup", [
    [SP("Zone"), None, None, None, IN("South-South")],
    [SP("Quarter"), None, None, None, IN("Q2")],
    [None],
    [SP("Untidy: look up the header 'Sales' (row 1 only)"), None, None, None,
     OUT(f'=INDEX({_box},MATCH(@F1,{{1:Zone:}},0),MATCH("Sales",{_hdr},0))', "naira")],
    [SP("Tidy: look up the header 'Sales_' & quarter"), None, None, None,
     OUT('=IF(@F2="Q1",INDEX({2:Sales_Q1:},MATCH(@F1,{2:Zone:},0)),INDEX({2:Sales_Q2:},MATCH(@F1,{2:Zone:},0)))', "naira")],
    [SP("Do they agree?"), None, None, None, CHK('=IF(@F4=@F5,"✔ same","✘ the untidy lookup found the wrong Sales column")')],
], [
    ("Read @F4:@F6", "Q2 for South-South: the tidy lookup says ₦96,000, the untidy one ₦1,059,800. Two columns are both called 'Sales'; MATCH takes the first (Q1)"),
    ("Change @F2 to Q1", "They agree, by luck. Back to Q2"),
    ("Do the topic's step: click in the untidy block > Ctrl+T", "Excel uses only the first row as headers (Sales, Sales2) and Q1/Q2 become a data row. Ctrl+Z"),
    ("Ask: 'How do we fix it?'", "One header row with unique names: Sales_Q1, Sales_Q2"),
], reset="Reset: South-South in @F1, Q2 in @F2", dv=[("@F1", _z5), ("@F2", ["Q1", "Q2"])],
    cf=[("@F6", '=LEFT(@F6,1)="✘"', "bad"), ("@F6", '=LEFT(@F6,1)="✔"', "good")])]

d = B("1.9.6")
_gk = int(d.index[d.BookingID.isna()][0]) + 1
_top = d.iloc[:_gk - 1].sort_values("Revenue", ascending=False).iloc[0]
_best = d.dropna().sort_values("Revenue", ascending=False).iloc[0]
I["1.9.6"] = [LV("Sort with a blank row in the way", [
    [SP("Blank rows inside the list"), None, None, None, OUT("=SUMPRODUCT(--(LEN({BookingID:})=0))", "int")],
    [SP("Booking in the first row"), None, None, None, OUT("=INDEX({BookingID:},1)")],
    [SP("Its revenue"), None, None, None, OUT("=INDEX({Revenue:},1)", "naira")],
    [SP("Is it the biggest booking?"), None, None, None,
     CHK('=IF(INDEX({Revenue:},1)=MAX({Revenue:}),"✔ yes","✘ the biggest is "&TEXT(MAX({Revenue:}),"₦#,##0")&", further down")')],
], [
    ("Read @F1:@F4", f"1 blank row; the first booking is {d.BookingID[0]}"),
    ("Click {Revenue@1} > Data > Sort Largest to Smallest (Z→A)", f"Only the top part sorts: {_top.BookingID} ({ng(_top.Revenue)}) comes first. @F4: ✘ the biggest is {ng(_best.Revenue)}"),
    ("Press Ctrl+Z. Click {BookingID@1} and press Ctrl+Down", f"The cursor stops above the blank row: Excel thinks the list ends there"),
    (f"Right-click the row number of the blank row (just above {d.BookingID[_gk]}) > Delete", "@F1 shows 0"),
    ("Sort Largest to Smallest again", f"{_best.BookingID} ({ng(_best.Revenue)}) on top: ✔"),
], reset="Reset: Ctrl+Z until the blank row is back and the list is in BookingID order",
    cf=[("@F1", "=@F1>0", "bad"), ("@F1", "=@F1=0", "good"), ("@F4", '=LEFT(@F4,1)="✘"', "bad"), ("@F4", '=LEFT(@F4,1)="✔"', "good")])]

d = B("1.9.7")
_slash = [k for k, t in enumerate(d.CheckIn_as_typed, 1) if len(t) == 10 and t[2] == "/" and t[5] == "/"]
_g197 = [[H("Typed as text"), H("UK laptop (dd/mm)", span=2), None, H("US laptop (mm/dd)", span=2), None, H("Same date?", span=2)]]
for i, k in enumerate(_slash, 2):
    t = f"{{CheckIn_as_typed@{k}}}"
    _g197.append([OUT(f"={t}"), OUT(f"=DATE(RIGHT({t},4),MID({t},4,2),LEFT({t},2))", "date", span=2), None,
                  OUT(f"=DATE(RIGHT({t},4),LEFT({t},2),MID({t},4,2))", "date", span=2), None,
                  CHK(f'=IF(@C{i}=@E{i},"✔ safe","✘ "&ABS(@C{i}-@E{i})&" days apart")')])
_n7 = len(_slash) + 2
_g197 += [[None],
          [SP("Type a date as yyyy-mm-dd →", 2), None, IN(None, "date", span=2), None,
           OUT(f'=IF(@D{_n7 + 1}="","",IF(ISNUMBER(@D{_n7 + 1}),"✔ a real date: "&TEXT(@D{_n7 + 1},"dddd d mmmm yyyy"),"✘ still text"))', span=3, ans="")]]
I["1.9.7"] = [LV("Same text, two laptops, different dates", _g197, [
    ("Read the rows", "The same typed text gives two different dates depending on the laptop's region"),
    ("Point at the ✘ cells", "Months apart: a booking jumps from April to March, July or December, and the monthly report is wrong"),
    (f"Type 2025-04-03 in @D{_n7 + 1}", "✔ a real date with its weekday: yyyy-mm-dd is read the same way everywhere"),
    (f"Type 03/04/2025 in @D{_n7 + 1}", "On a UK laptop 3 April, on a US laptop 4 March: the class sees why ISO is the rule"),
], reset=f"Reset: delete @D{_n7 + 1}",
    cf=[(f"@G2:@G{_n7 - 1}", '=LEFT(@G2,1)="✘"', "bad"), (f"@G2:@G{_n7 - 1}", '=LEFT(@G2,1)="✔"', "good")])]

d = B("1.9.8")
_un = [k for k, r in enumerate(d.Resolved, 1) if r == "No"]
_yes = row_of(d, d.TicketID == "TK-30019")
I["1.9.8"] = [LV("Blank or zero: watch the average", [
    [H("", span=4), None, None, None, H("CSAT_blank"), H("CSAT_zero")],
    [C("Average", span=4), None, None, None, OUT("=AVERAGE({CSAT_blank:})", "dec2"), OUT("=AVERAGE({CSAT_zero:})", "dec2")],
    [C("Scores counted (COUNT)", span=4), None, None, None, OUT("=COUNT({CSAT_blank:})", "int"), OUT("=COUNT({CSAT_zero:})", "int")],
    [C("Unknown scores left blank", span=4), None, None, None, OUT("=COUNTBLANK({CSAT_blank:})", "int"), OUT("=COUNTBLANK({CSAT_zero:})", "int")],
    [C("Average of resolved tickets only (AVERAGEIF)", span=4), None, None, None, None,
     OUT('=AVERAGEIF({Resolved:},"Yes",{CSAT_zero:})', "dec2")],
], [
    ("Read @F2:@G3", f"{d.CSAT_blank.mean():.2f} vs {d.CSAT_zero.mean():.2f}: the 2 zeros are not real scores, but they pull the average down"),
    (f"Ticket TK-30019 reopens: type No in {{Resolved@{_yes}}}, delete {{CSAT_blank@{_yes}}} and type 0 in {{CSAT_zero@{_yes}}}",
     f"The blank column now averages the {int(d.CSAT_blank.count()) - 1} real scores; the zero column drops to {(d.CSAT_zero.sum() - d.CSAT_zero[_yes - 1]) / len(d):.2f}"),
    ("Point at @G5", "AVERAGEIF can rescue the zero column, but only if everyone remembers to use it. A blank is simpler and honest"),
    (f"Ask: 'What if a customer really scored 0?'", "Then 0 is right. Blank = not measured; 0 = measured as zero"),
], reset=f"Reset: Yes in {{Resolved@{_yes}}}, {int(d.CSAT_zero[_yes - 1])} in {{CSAT_blank@{_yes}}} and {{CSAT_zero@{_yes}}}")]

_raw = B("1.9.10").head(8)
_g199 = [[H("OrderID"), H("Store"), H("Sales"), None, H("Report squeezed beside the data", span=3)]]
_rep = [("Total sales", "=SUM(@D2:@D9)"), ("Wuse sales", '=SUMIF(@C2:@C9,"Wuse",@D2:@D9)'), ("Orders", "=COUNTA(@B2:@B9)")]
for j, r in enumerate(_raw.itertuples(index=False)):
    row = [C(r.OrderID), C(r.Store), C(int(r.Sales), "naira"), None]
    if j < 3:
        row += [L(_rep[j][0]), None, OUT(_rep[j][1], "naira" if j < 2 else "int")]
    _g199.append(row)
_g199 += [[None],
          [SP("A report on its own sheet called Report (its cell A1)", 4), None, None, None,
           OUT('=IFERROR(INDIRECT("\'Report\'!A1"),"no Report sheet yet")', span=3, ans="no Report sheet yet")]]
I["1.9.9"] = [LV("Filter the raw data: what happens to the report beside it?", _g199, [
    ("Point at the report in @F2:@H4", f"Total {ng(_raw.Sales.sum())}, Wuse {ng(_raw[_raw.Store == 'Wuse'].Sales.sum())}, 8 orders"),
    ("Select @B1:@D9 > Data > Filter. Store filter > tick only Wuse", "Six data rows hide, and two lines of the report vanish with them: they share rows"),
    ("Data > Clear; Data > Filter (off). Press Shift+F11, name the new sheet Report", "@F11 still says 'no Report sheet yet' until the name matches"),
    ("On Report: A1 type =, click this sheet, click the Total cell (@H2), Enter", f"@F11 shows {ng(_raw.Sales.sum())}: the report points at the raw data from its own sheet"),
    ("Filter the raw data again", "The Report sheet is untouched. Raw data on one sheet, reports on another"),
], reset="Reset: Data > Filter off; right-click the Report tab > Delete")]

d = B("1.9.10")
_sw = ["South-West", "SW", "South West"]
_true = int(d[d.Zone.str.lower().str.replace(" ", "-").isin(["south-west", "sw"])].Sales.sum())
_exact = int(d[d.Zone.str.lower() == "south-west"].Sales.sum())
I["1.9.10"] = [LV("The South-West report is short of money", [
    [SP("South-West sales, as a report would add them  =SUMIF(Zone, \"South-West\", Sales)"), None, None, None,
     OUT('=SUMIF({Zone:},"South-West",{Sales:})', "naira")],
    [SP("South-West sales, all spellings included"), None, None, None,
     OUT('=SUMIF({Zone:},"South-West",{Sales:})+SUMIF({Zone:},"SW",{Sales:})+SUMIF({Zone:},"South West",{Sales:})', "naira")],
    [SP("Missing from the report"), None, None, None, OUT("=@F2-@F1", "naira")],
    [SP("Different zone spellings Excel sees"), None, None, None, OUT("=SUMPRODUCT(1/COUNTIF({Zone:},{Zone:}))", "int")],
], [
    ("Read @F1:@F4", f"The report shows {ng(_exact)}; {ng(_true - _exact)} is missing because of SW and South West. Excel sees {d.Zone.str.lower().nunique()} zones; there are 5"),
    ("Select {Zone:} > Ctrl+H: SW → South-West, Options > Match entire cell contents > Replace All", "Missing drops"),
    ("Ctrl+H again: South West → South-West", "Missing ₦0 (green). Zones seen: 5"),
    ("Point at the south-west cell", "Excel's COUNTIF and SUMIF ignore case, so it was counted already. Fix it anyway: other tools may not"),
    ("Do the topic's step: Data Validation > List on {Zone:}. Try typing SW", "Refused: the vocabulary is controlled"),
], reset="Reset: Ctrl+Z the replacements; Data Validation > Clear All",
    cf=[("@F3", "=@F3>0", "bad"), ("@F3", "=@F3=0", "good")])]

d = B("1.9.12")
_reg = list(B("1.8.1").columns)
_g1912 = [[SP("Look up a column"), None, None, None, IN("HireDate")],
          [SP("Meaning"), None, None, None, OUT('=IFERROR(INDEX({Meaning:},MATCH(@F1,{Column:},0)),"✘ not documented")', span=3)],
          [SP("Type"), None, None, None, OUT('=IFERROR(INDEX({Type:},MATCH(@F1,{Column:},0)),"")', span=2)],
          [SP("Source"), None, None, None, OUT('=IFERROR(INDEX({Source:},MATCH(@F1,{Column:},0)),"")', span=2)],
          [None],
          [H("Staff register column"), H("Documented?"), None, H("Staff register column"), H("Documented?")]]
_half = (len(_reg) + 1) // 2
_r = 7 + _half
_add = f"@B${_r + 2}"
for j in range(_half):
    gi = 7 + j
    row = [C(_reg[j]), CHK(f'=IF(COUNTIF({{Column:}},@B{gi})+COUNTIF({_add},@B{gi})>0,"✔","✘ add it")'), None]
    if j + _half < len(_reg):
        row += [C(_reg[j + _half]), CHK(f'=IF(COUNTIF({{Column:}},@E{gi})+COUNTIF({_add},@E{gi})>0,"✔","✘ add it")')]
    _g1912.append(row)
_g1912 += [[None] * 1, [H("Add a dictionary row:  Column"), H("Meaning", span=2), None, H("Type"), H("Source", span=2)],
           [IN(None), IN(None, span=2), None, IN(None), IN(None, span=2)]]
I["1.9.12"] = [LV("Data dictionary: look up, then find the gap", _g1912, [
    ("Pick HireDate, then MonthlySalary in @F1", "What it means, its type and where it came from, without asking anyone"),
    ("Point at the Documented? checks", "Every column of the 1.8 staff register is checked against the dictionary. Gender: ✘ add it"),
    ("Fill the blue row: Gender | Staff gender | Text (list) | HR system", "Gender turns ✔: documentation is part of the dataset"),
    ("Pick Gender in @F1", "It is still 'not documented' up there: the lookup reads the dictionary table only. Move the new row into the dictionary to finish"),
], reset="Reset: HireDate in @F1; delete the blue dictionary row", dv=[("@F1", _reg)],
    cf=[("@C7:@C%d" % (_r - 1), '=LEFT(@C7,1)="✘"', "bad"), ("@F7:@F%d" % (6 + len(_reg) - _half), '=LEFT(@F7,1)="✘"', "bad"),
        ("@C7:@C%d" % (_r - 1), '=LEFT(@C7,1)="✔"', "good"), ("@F7:@F%d" % (6 + len(_reg) - _half), '=LEFT(@F7,1)="✔"', "good")])]


LIVE = {k: (v if isinstance(v, dict) else dict(live=v)) for k, v in I.items()}
