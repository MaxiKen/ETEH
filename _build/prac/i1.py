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
], reset="Reset: type 70% in @F1", cf=[("@G6", "=@G6>0", "good")])]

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


LIVE = {k: (v if isinstance(v, dict) else dict(live=v)) for k, v in I.items()}
