"""Week 3 INTERACTIVE blocks: one tailored live demo per topic (tutor-only).

Each entry adds live=[LV(...)] to a topic: a small grid of blue input cells, red cells to correct, orange typed values,
green live formulas, dropdowns and conditional formats, plus numbered steps (do -> the class sees).
Numbers quoted in the steps are computed here from the same rows the topic shows, so the text agrees with the cells."""
import pandas as pd

from ikit import BAR, C, H, HL, IN, L, LV, N, OUT, TY, n0, ng
from w3 import MODULES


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


def pc(x, d=0):
    return f"{x:.{d}%}"


def SP(v, n=4, **k):
    """A bold label merged across n columns."""
    return L(v, span=n, **k)


def CHK(f, **k):
    """A live ✔ / ✘ check cell."""
    return OUT(f, wrap=False, **k)


def tick(inp, ans):
    return f'=IF({inp}="","",IF({inp}="{ans}","✔ right","✘ think again"))'


_x = lambda s: '"' + str(s).replace('"', '""') + '"'           # Excel string literal
_arr = lambda xs: "{" + ",".join(_x(v) for v in xs) + "}"
_srt = lambda xs: sorted(set(xs), key=lambda v: str(v).lower())


def _CHK(rng):
    """Green ✔ / red ✘ conditional formats for a range of check cells."""
    a = rng.split(":")[0][1:]
    return [(rng, f'=LEFT(@{a},1)="✔"', "good"), (rng, f'=LEFT(@{a},1)="✘"', "bad")]


def quiz(rows, head=("Question", "Class answer", "Check", "Why"), score=True):
    """Question | blue answer (F:G) | ✔/✘ (H) | reason revealed once answered (I:M). rows = [(question, answer, why)]."""
    g = [[H(head[0], span=4), None, None, None, H(head[1], span=2), None, H(head[2])] + ([H(head[3], span=5)] if head[3] else [])]
    for i, (q, a, why) in enumerate(rows, 2):
        row = [C(q, span=4), None, None, None, IN(None, span=2), None, CHK(tick(f"@F{i}", a).replace("✘ think again", f"✘ {a}"))]
        if head[3]:
            row.append(OUT(f'=IF(@F{i}="","",{_x(why)})', span=5, ans=""))
        g.append(row)
    n = len(rows) + 1
    if score:
        g += [[None], [SP("Class score"), None, None, None, OUT(f'=COUNTIF(@H2:@H{n},"✔*")&" / {len(rows)}"', ans=f"0 / {len(rows)}")]]
    return g, n


I = {}


# ============================================================================================================== 3.1
import w3a as _w3a

_cu, _od = B("3.1.1"), B("3.1.1", 2)                 # tCustomers, tOrders
_m31 = _od.merge(_cu, on="customer_id")
_cust = lambda cid: _cu.set_index("customer_id").loc[cid]
_ordr = lambda oid: _od.set_index("order_id").loc[oid]
_OF = lambda c, f: f"INDEX(tOrders[{f}],MATCH({c},tOrders[order_id],0))"
_CF = lambda c, f: f"INDEX(tCustomers[{f}],MATCH({c},tCustomers[customer_id],0))"

# ---------------------------------------------------------------- 3.1.1 one question, two tables
_q1, _q2 = "SM-1016", "Chinedu Etim"
_o1 = _ordr(_q1); _c1 = _cust(_o1.customer_id)
_cid2 = _cu.set_index("name").loc[_q2, "customer_id"]
_g311 = [[SP("Question 1: who placed order"), None, None, None, IN(_q1, span=2)],
         [SP("orders table says: customer_id"), None, None, None, OUT("=" + _OF("@F1", "customer_id"), span=2, ans=_o1.customer_id)],
         [SP("customers table says: name"), None, None, None, OUT("=" + _CF("@F2", "name"), span=2, ans=_c1["name"])],
         [SP("…and city"), None, None, None, OUT("=" + _CF("@F2", "city"), span=2, ans=_c1.city)],
         [SP("Sales on that order"), None, None, None, OUT("=" + _OF("@F1", "sales"), "#,##0", span=2, ans=int(_o1.sales))],
         [None],
         [SP("Question 2: everything about customer"), None, None, None, IN(_q2, span=2)],
         [SP("customers table says: customer_id"), None, None, None, OUT("=INDEX(tCustomers[customer_id],MATCH(@F7,tCustomers[name],0))", span=2, ans=_cid2)],
         [SP("orders table says: number of orders"), None, None, None, OUT("=COUNTIF(tOrders[customer_id],@F8)", "int", ans=int((_od.customer_id == _cid2).sum()))],
         [SP("…and their total sales"), None, None, None, OUT("=SUMIF(tOrders[customer_id],@F8,tOrders[sales])", "#,##0", span=2, ans=int(_od.sales[_od.customer_id == _cid2].sum()))]]
_o3 = _ordr("SM-1003"); _c3 = _cust(_o3.customer_id)
_none = [n for n in _cu.name if (_od.customer_id == _cu.set_index("name").loc[n, "customer_id"]).sum() == 0]
I["3.1.1"] = [LV("Ask the database: one question, two tables", _g311, [
    ("Read Question 1", f"{_q1} belongs to {_o1.customer_id}; the customers table turns that into {_c1['name']}, {_c1.city}: ₦{int(_o1.sales):,}"),
    ("Change @F1 to SM-1003", f"{_o3.customer_id}: {_c3['name']}, {_c3.city}. The answer always needs both tables"),
    ("Read Question 2", f"{_q2} is {_cid2}: {int((_od.customer_id == _cid2).sum())} orders, ₦{int(_od.sales[_od.customer_id == _cid2].sum()):,}"),
    (f"Change @F7 to {_none[-1]}", "0 orders: the database knows the customer before they ever buy"),
    ("Ask: 'If there were only one table, where would the name and city go?'", "Typed again on every order: the flat file of 3.1.5"),
], reset=f"Reset: {_q1} in @F1; {_q2} in @F7",
    dv=[("@F1", {"validate": "list", "source": "=${2:order_id}${2:1}:${2:order_id}${2:n}"}),
        ("@F7", {"validate": "list", "source": "=${name}${1:1}:${name}${1:n}"})])]

# ---------------------------------------------------------------- 3.1.2 name the part
_parts = ["Table", "Record (row)", "Field (column)", "Value"]
_c4 = _cu.iloc[3]
_rows2 = [("Everything about customers: all 12 rows", "Table", "One kind of thing, one table"),
          (" · ".join(str(v) for v in _c4.values), "Record (row)", "One customer, one row"),
          ("The city column", "Field (column)", "One fact, asked of every customer"),
          (f"'{_cu.city.iloc[5]}' in one cell", "Value", "One fact about one customer"),
          (f"Everything SuperMart knows about {_cu.name.iloc[-1]}", "Record (row)", "A record is all the fields of one item"),
          ("The segment of every customer", "Field (column)", "A field runs down the table")]
_g312, _n2 = quiz(_rows2, head=("Point at…", "It is a…", "Check", "Why"))
_g312 += [[None], [SP("Records (rows)"), None, None, None, OUT("=ROWS({customer_id:})", "int", ans=len(_cu))],
          [SP("Fields (columns)"), None, None, None, OUT("=COLUMNS({customer_id}{h}:{joined}{h})", "int", ans=len(_cu.columns))],
          [SP("Values (cells) = records × fields"), None, None, None, OUT(f"=@F{_n2 + 4}*@F{_n2 + 5}", "int", ans=len(_cu) * len(_cu.columns))]]
I["3.1.2"] = [LV("Point and name it: table, record, field or value?", _g312, [
    ("Point at the part on the customers table above. The class names it; pick the answer in column F", "A tick or the right word, and why"),
    ("Read the three counts", f"{len(_cu)} records × {len(_cu.columns)} fields = {len(_cu) * len(_cu.columns)} values"),
    ("Ask: 'Is the header row a record?'", "No: the header holds the field names; records start under it"),
    ("Ask: 'Add one customer: what grows?'", f"Records go to {len(_cu) + 1}; fields stay {len(_cu.columns)}. Tables grow down, not across"),
], reset=f"Reset: select @F2:@F{_n2} and press Delete", dv=[(f"@F2:@F{_n2}", _parts)], cf=_CHK(f"@H2:@H{_n2}"))]

# ---------------------------------------------------------------- 3.1.3 key tester
_kf = list(_cu.columns)
_K = f"CHOOSE(MATCH(@F1,{_arr(_kf)},0)," + ",".join(f"{{{f}:}}" for f in _kf) + ")"
_g313 = [[SP("Candidate key field"), None, None, None, IN("customer_id", span=2)],
         [SP("Rows"), None, None, None, OUT("=ROWS({customer_id:})", "int", ans=len(_cu))],
         [SP("Different values"), None, None, None, OUT(f"=SUMPRODUCT(1/COUNTIF({_K},{_K}))", "int", ans=len(_cu))],
         [SP("Blank cells"), None, None, None, OUT(f'=SUMPRODUCT(--({_K}=""))', "int", ans=0)],
         [SP("Verdict"), None, None, None, CHK('=IF(AND(@F3=@F2,@F4=0),IF(@F1="customer_id","✔ unique and never blank: the primary key",'
                                              '"✔ unique today, but nothing stops a repeat tomorrow"),"✘ "&(@F2-@F3)&" repeated value(s): not a key")')],
         [None],
         [SP("New customer: type an ID"), None, None, None, IN("C013", span=2)],
         [SP("The database says"), None, None, None, CHK('=IF(@F7="","✘ a key cannot be blank",IF(COUNTIF({customer_id:},@F7)>0,"✘ "&@F7&" already exists: insert refused","✔ accepted: "&@F7&" is new"))')]]
I["3.1.3"] = [LV("Key tester: can this field be the primary key?", _g313, [
    ("Read the verdict for customer_id", f"✔ {len(_cu)} rows, {len(_cu)} different values, no blanks"),
    ("Change @F1 to city", f"✘ only {_cu.city.nunique()} cities for {len(_cu)} customers: {len(_cu) - _cu.city.nunique()} repeats"),
    ("Change @F1 to segment", f"✘ {_cu.segment.nunique()} values: every customer is Retail or Corporate"),
    ("Change @F1 to name", "✔ unique today. Ask: 'Would you trust it?' Two people called Chinedu Etim can join tomorrow; an ID is made to be unique"),
    ("Change @F7 to C005", "✘ already exists: a database refuses a second C005"),
    ("Clear @F7", "✘ a key cannot be blank"),
], reset="Reset: customer_id in @F1; C013 in @F7", dv=[("@F1", _kf)], cf=_CHK("@F5") + _CHK("@F8"))]

# ---------------------------------------------------------------- 3.1.4 orphan checker
_o4, _c4b = B("3.1.4"), B("3.1.4", 2)
_noord = [c for c in _c4b.customer_id if c not in set(_o4.customer_id)]
_nm4 = _c4b.set_index("customer_id").name
_left = f'(COUNTIF({{customer_id:}},{{2:customer_id:}})+({{2:customer_id:}}=@F1))=0'
_g314 = [[SP("New order for customer_id"), None, None, None, IN("C008", span=2)],
         [SP("Found in customers?"), None, None, None,
          CHK('=IF(@F1="","",IF(COUNTIF({2:customer_id:},@F1)>0,"✔ "&INDEX({2:name:},MATCH(@F1,{2:customer_id:},0))&", "&INDEX({2:city:},MATCH(@F1,{2:customer_id:},0)),"✘ orphan: there is no customer "&@F1))')],
         [None],
         [SP("Orders above whose customer is missing"), None, None, None, OUT("=SUMPRODUCT(--(COUNTIF({2:customer_id:},{customer_id:})=0))", "int", ans=0)],
         [SP("Customers with no order yet (counting the new one)"), None, None, None, OUT(f"=SUMPRODUCT(--({_left}))", "int", ans=len(_noord) - 1)],
         [SP("Who?"), None, None, None, OUT(f'=TEXTJOIN(", ",TRUE,IF({_left},{{2:name:}},""))', span=6, dyn=True, ans=", ".join(_nm4[c] for c in _noord if c != "C008"))]]
I["3.1.4"] = [LV("Orphan checker: does the customer exist?", _g314, [
    ("Read @F2", f"✔ C008 is {_nm4['C008']}: his first order. Customers with no order drop from {len(_noord)} to {len(_noord) - 1}"),
    ("Change @F1 to C013", "✘ orphan. A database with a foreign-key rule refuses this order; without the rule it shows up as a blank customer in every report"),
    ("Change @F1 to C001", f"✔ {_nm4['C001']}: an existing customer, so the 'no order yet' list is back to {len(_noord)}"),
    ("Ask: 'Which way round is allowed?'", "A customer with no orders is fine (a new sign-up). An order with no customer is a broken link"),
], reset="Reset: C008 in @F1", cf=_CHK("@F2"))]

# ---------------------------------------------------------------- 3.1.5 update anomaly
_fl = B("3.1.5")
_ce = _fl[_fl.name == "Chinedu Etim"].reset_index(drop=True)
_g315 = [[SP("Chinedu Etim moves to"), None, None, None, IN("Abuja", span=2)],
         [SP("Flat file: rows fixed so far (of 10)"), None, None, None, IN(3, "int")],
         [None],
         [H("#"), H("order_id", span=2), None, H("sales", span=2), None, H("Flat file: city typed on the row", span=2), None, H("Relational: city read from customers", span=2)]]
_a5 = len(_g315) + 1
for k, rr in _ce.iterrows():
    r = len(_g315) + 1
    _g315.append([C(k + 1), C(rr.order_id, span=2), None, C(int(rr.sales), "#,##0", span=2), None,
                  OUT(f'=IF(@B{r}<=@$F$2,@$F$1,"Lagos")', span=2, ans="Abuja" if k < 3 else "Lagos"), None, OUT("=@$F$1", span=2, ans="Abuja")])
_b5 = len(_g315)
_s3 = int(_ce.sales[:3].sum()); _sa = int(_ce.sales.sum())
_g315 += [[None],
          [SP("Cells you had to edit"), None, None, None, None, OUT("=MIN(@F2,10)", "int", span=2, ans=3), None, C(1, "int", span=2)],
          [SP("Orders still saying Lagos"), None, None, None, None, OUT(f'=COUNTIF(@G{_a5}:@G{_b5},"Lagos")', "int", span=2, ans=7), None,
           OUT(f'=COUNTIF(@I{_a5}:@I{_b5},"Lagos")', "int", span=2, ans=0)],
          [SP("Chinedu's sales credited to the new city"), None, None, None, None, OUT(f"=SUMIF(@G{_a5}:@G{_b5},@F1,@E{_a5}:@E{_b5})", "#,##0", span=2, ans=_s3), None,
           OUT(f"=SUMIF(@I{_a5}:@I{_b5},@F1,@E{_a5}:@E{_b5})", "#,##0", span=2, ans=_sa)],
          [SP("Verdict"), None, None, None, None, CHK(f'=IF(@G{_b5 + 3}=0,"✔ consistent","✘ disagrees with itself")'), None, CHK('="✔ consistent"')]]
I["3.1.5"] = [LV("Chinedu moves house: fix the flat file, fix the relational design", _g315, [
    ("Read the two city columns", f"3 of 10 rows fixed: the flat file says Chinedu lives in Abuja AND Lagos. Only ₦{_s3:,} of his ₦{_sa:,} counts as Abuja"),
    ("Change @F2 to 10", "✔ consistent, after 10 edits. The relational design needed 1 (his row in customers)"),
    ("Ask: 'What happens when one row is missed in a 60,000-row file?'", "Reports split him across two cities and nobody notices"),
    ("Set @F2 back to 3. Change @F1 to Ibadan", "The relational column changes all 10 rows at once; the flat file only the rows someone typed"),
], reset="Reset: Abuja in @F1; 3 in @F2", dv=[("@F2", {"validate": "integer", "criteria": "between", "minimum": 0, "maximum": 10})],
    cf=[(f"@G{_a5}:@G{_b5}", f"=@$G{_a5}<>@$I{_a5}", "bad")] + _CHK(f"@G{_b5 + 5}") + _CHK(f"@I{_b5 + 5}"))]

# ---------------------------------------------------------------- 3.1.6 which problem does relational design solve?
_one = [c for c, n in _od.customer_id.value_counts().items() if n == 1][0]
_an = ["Repetition", "Update anomaly", "Insert anomaly", "Delete anomaly"]
_rows6 = [("Name, city and segment are typed again on every order", "Repetition", "The same facts stored many times: wasted space and typing"),
          ("Chinedu Etim moves city: 10 rows need editing", "Update anomaly", "Miss one and the data disagrees with itself"),
          ("A new customer signs up but has not ordered: the flat file has nowhere to put them", "Insert anomaly", "No order row, no customer"),
          (f"Delete order {_od.order_id[_od.customer_id == _one].iloc[0]} ({_cust(_one)['name']}'s only order): her details vanish too", "Delete anomaly",
           "Removing an event removes the facts about the person"),
          ("After a rushed edit, half of a customer's rows say Lagos and half say Abuja", "Update anomaly", "Copies drift apart"),
          ("The flat file grows to 180,000 customer cells at 60,000 orders", "Repetition", "Repeats grow with every order (3.1.7)")]
_g316, _n6 = quiz(_rows6, head=("What goes wrong in the flat file", "Problem", "Check", "Why"))
I["3.1.6"] = [LV("Name the problem: four ways a flat file goes wrong", _g316, [
    ("Read each line. The class names the problem; pick it in column F", "A tick or the right name, and why"),
    ("Ask: 'How many customers can the flat file in 3.1.5 show?'", f"{_fl.name.nunique()}. The customers table has {len(_cu)}: {len(_cu) - _fl.name.nunique()} are invisible because they never ordered (insert anomaly)"),
    ("Ask: 'What fixes all four?'", "Store each fact once, in its own table, and link with keys: change once, correct everywhere"),
], reset=f"Reset: select @F2:@F{_n6} and press Delete", dv=[(f"@F2:@F{_n6}", _an)], cf=_CHK(f"@H2:@H{_n6}"))]

# ---------------------------------------------------------------- 3.1.7 growth calculator
_g317 = [[SP("Orders"), None, None, None, IN(30, "#,##0")],
         [SP("Customers"), None, None, None, IN(12, "#,##0")],
         [SP("Customer fields copied onto each order"), None, None, None, IN(3, "int")],
         [None],
         [H("Design", span=4), None, None, None, H("Customer cells", span=2), None, H("Size", span=6)],
         [C("Flat file: fields × orders", span=4), None, None, None, OUT("=@F3*@F1", "#,##0", span=2, ans=90), None,
          OUT('=REPT("█",ROUND(@F6/MAX(@F6,@F7,1)*30,0))', "bar", span=6, ans="█" * 30)],
         [C("Relational: fields × customers", span=4), None, None, None, OUT("=@F3*@F2", "#,##0", span=2, ans=36), None,
          OUT('=REPT("█",ROUND(@F7/MAX(@F6,@F7,1)*30,0))', "bar", span=6, ans="█" * 12)],
         [None],
         [SP("Cells saved"), None, None, None, OUT("=@F6-@F7", "#,##0", span=2, ans=54)],
         [SP("Saving"), None, None, None, OUT('=IF(@F6=0,"",@F9/@F6)', "pct0", ans=0.6)],
         [SP("Orders per customer"), None, None, None, OUT('=IF(@F2=0,"",@F1/@F2)', "dec1", ans=2.5)]]
I["3.1.7"] = [LV("Growth calculator: how big does the flat file get?", _g317, [
    ("Read the bars", "30 orders: 90 cells against 36. 54 saved (60%)"),
    ("Change @F1 to 60000 and @F2 to 4000", "180,000 against 12,000: 168,000 saved (93%), the figure in the table above"),
    ("Change @F3 to 8 (add phone, email, address, date of birth, ward)", f"Saved jumps to {8 * 60000 - 8 * 4000:,}: every extra field is copied 60,000 times"),
    ("Change @F2 to 60000 (every customer buys once)", "Saving 0%: relational design pays off when the same customer repeats"),
    ("Ask: 'What is SuperMart's ratio?'", f"{len(_od) / len(_cu):.1f} orders per customer today, and it rises every month"),
], reset="Reset: 30 in @F1; 12 in @F2; 3 in @F3")]

# ---------------------------------------------------------------- 3.1.8 follow the keys
_P, _S = _w3a.PROD, _w3a.STOR
_lk = lambda key, ids, vals: f"INDEX({_arr(vals)},MATCH({key},{_arr(ids)},0))"
_oc = lambda f: _OF("@$F$1", f)
_cid, _sid, _pid = _oc("customer_id"), _oc("store_id"), _oc("product_id")
_q8 = "SM-1016"; _o8 = _ordr(_q8)


def _story(o):
    c, s, p = _cust(o.customer_id), _S.set_index("store_id").loc[o.store_id], _P.set_index("product_id").loc[o.product_id]
    return c, s, p, f"{c['name']} from {c.city} bought {int(o.qty)} × {p['product']} at {s['store']} ({s.zone})"


_c8, _s8, _p8, _st8 = _story(_o8)
_g318 = [[SP("Start at order"), None, None, None, IN(_q8, span=2)],
         [None],
         [H("Hop", span=2), None, H("Table", span=2), None, H("Key used", span=2), None, H("What you find there", span=6)],
         [C(1, span=2), None, C("orders", span=2), None, OUT('="order_id = "&@F1', span=2, ans=f"order_id = {_q8}"), None,
          OUT(f'={_cid}&" · "&{_sid}&" · "&{_pid}&" · qty "&{_oc("qty")}', span=6, ans=f"{_o8.customer_id} · {_o8.store_id} · {_o8.product_id} · qty {int(_o8.qty)}")],
         [C(2, span=2), None, C("customers", span=2), None, OUT(f'="customer_id = "&{_cid}', span=2, ans=f"customer_id = {_o8.customer_id}"), None,
          OUT(f'={_CF(_cid, "name")}&", "&{_CF(_cid, "city")}', span=6, ans=f"{_c8['name']}, {_c8.city}")],
         [C(3, span=2), None, C("stores", span=2), None, OUT(f'="store_id = "&{_sid}', span=2, ans=f"store_id = {_o8.store_id}"), None,
          OUT(f'={_lk(_sid, _S.store_id, _S.store)}&", "&{_lk(_sid, _S.store_id, _S.zone)}', span=6, ans=f"{_s8['store']}, {_s8.zone}")],
         [C(4, span=2), None, C("products", span=2), None, OUT(f'="product_id = "&{_pid}', span=2, ans=f"product_id = {_o8.product_id}"), None,
          OUT(f'={_lk(_pid, _P.product_id, _P["product"])}&", "&{_lk(_pid, _P.product_id, _P.category)}', span=6, ans=f"{_p8['product']}, {_p8.category}")],
         [None],
         [SP("The answer in one sentence"), None, None, None,
          OUT(f'={_CF(_cid, "name")}&" from "&{_CF(_cid, "city")}&" bought "&{_oc("qty")}&" × "&{_lk(_pid, _P.product_id, _P["product"])}&" at "&{_lk(_sid, _S.store_id, _S.store)}'
              f'&" ("&{_lk(_sid, _S.store_id, _S.zone)}&")"', span=8, ans=_st8)]]
_st8b = _story(_ordr("SM-1008"))[3]
I["3.1.8"] = [LV("Follow the keys: one order, four tables", _g318, [
    ("Read the four hops", f"{_st8}. Every hop uses a key stored on the order"),
    ("Change @F1 to SM-1008", f"{_st8b}"),
    ("Ask: 'Can you go from customers straight to stores?'", "No: no column links them. You always pass through orders, the table in the middle"),
    ("Point at the table above", "orders holds three foreign keys (customer_id, store_id, product_id): it is the fact table; the other three are lookups"),
], reset=f"Reset: {_q8} in @F1", dv=[("@F1", {"validate": "list", "source": "=INDIRECT(\"tOrders[order_id]\")"})])]

# ---------------------------------------------------------------- 3.1.9 type detective and the date-sort trap
import datetime as _dt
_types = ["TEXT", "INTEGER", "REAL"]
_rows9 = [("Phone number 08031234567", "TEXT", "A leading 0 and no maths: store it as text"),
          ("qty: 3", "INTEGER", "Whole numbers you count"),
          ("Average rating 4.5", "REAL", "It has decimals"),
          ("order_date 2025-02-04", "TEXT", "SQLite keeps dates as ISO text 'yyyy-mm-dd'"),
          ("sales: 240000 naira", "INTEGER", "Whole naira amounts"),
          ("customer_id C001", "TEXT", "Letters and digits: an ID, not a number"),
          ("Discount rate 0.15", "REAL", "A fraction")]
_g319, _n9 = quiz(_rows9, head=("Value", "SQLite type", "Check", "Why"))
_dA, _dB = _dt.date(2025, 2, 4), _dt.date(2025, 1, 15)
_g319 += [[None], [H("The date-sort trap: two dates stored as text", span=12)]]
_ra, _rb = len(_g319) + 1, len(_g319) + 2
_g319 += [[SP("Date A"), None, None, None, IN(_dA, "date", span=2)],
          [SP("Date B"), None, None, None, IN(_dB, "date", span=2)],
          [H("Stored as", span=4), None, None, None, H("A", span=2), None, H("B", span=2), None, H("Text sort puts first", span=2), None, H("Right?", span=2)]]
for lab, f, py in [("ISO text yyyy-mm-dd", "yyyy-mm-dd", "%Y-%m-%d"), ("Day-first text dd/mm/yyyy", "dd/mm/yyyy", "%d/%m/%Y")]:
    r = len(_g319) + 1
    ta, tb = _dA.strftime(py), _dB.strftime(py)
    first = "A" if ta < tb else "B"
    _g319.append([C(lab, span=4), None, None, None, OUT(f'=TEXT(@F{_ra},"{f}")', span=2, ans=ta), None, OUT(f'=TEXT(@F{_rb},"{f}")', span=2, ans=tb), None,
                  OUT(f'=IF(@F{r}<@H{r},"A","B")', span=2, ans=first), None,
                  OUT(f'=IF(@J{r}=IF(@F{_ra}<@F{_rb},"A","B"),"✔ right","✘ wrong order")', span=2, ans="✔ right" if first == ("A" if _dA < _dB else "B") else "✘ wrong order")])
_r1, _r2 = len(_g319) - 1, len(_g319)


def _trap(a, b):
    out = []
    for py in ("%Y-%m-%d", "%d/%m/%Y"):
        first = "A" if a.strftime(py) < b.strftime(py) else "B"
        out.append("✔" if first == ("A" if a < b else "B") else "✘")
    return out


_t1, _t2 = _trap(_dA, _dt.date(2025, 2, 10)), _trap(_dA, _dt.date(2024, 12, 25))
I["3.1.9"] = [LV("Type detective, then the date-sort trap", _g319, [
    ("Read each value. The class picks the SQLite type in column F", "A tick or the right type, and why"),
    ("Read the trap rows", f"A = 4 Feb, B = 15 Jan. ISO text puts B first {_trap(_dA, _dB)[0]}; day-first text puts '04/02/2025' first {_trap(_dA, _dB)[1]}: text is compared character by character"),
    (f"Change @F{_rb} to 10 Feb 2025", f"ISO {_t1[0]}, day-first {_t1[1]}: the trap hides while the months match"),
    (f"Change @F{_rb} to 25 Dec 2024", f"ISO {_t2[0]}, day-first {_t2[1]}: '04…' sorts before '25…', so a 2025 date lands before a 2024 one"),
    ("Ask: 'Why does ISO always work?'", "Year, then month, then day: the biggest unit comes first, so text order = date order"),
], reset=f"Reset: select @F2:@F{_n9} and press Delete; 4 Feb 2025 in @F{_ra}; 15 Jan 2025 in @F{_rb}", dv=[(f"@F2:@F{_n9}", _types)],
    cf=_CHK(f"@H2:@H{_n9}") + _CHK(f"@L{_r1}:@L{_r2}"))]

# ---------------------------------------------------------------- 3.1.10 a view is a saved question
_lag = _m31[_m31.city == "Lagos"]
_base = 'COUNTIFS(tCustomers[customer_id],tOrders[customer_id],tCustomers[city],"Lagos")'
_cities = _srt(_cu.city)
_g3110 = [[SP("Customer"), None, None, None, IN("C003", span=2)],
          [SP("…now lives in"), None, None, None, IN(_cust("C003").city, span=2)],
          [SP("Customer name"), None, None, None, OUT("=" + _CF("@F1", "name"), span=2, ans=_cust("C003")["name"])],
          [None],
          [H("", span=4), None, None, None, H("Orders", span=2), None, H("Sales", span=2)],
          [C("View lagos_orders (runs its query every time)", span=4), None, None, None,
           OUT(f'=SUMPRODUCT((tOrders[customer_id]<>@F1)*{_base})+IF(@F2="Lagos",COUNTIF(tOrders[customer_id],@F1),0)', "int", span=2, ans=len(_lag)), None,
           OUT(f'=SUMPRODUCT((tOrders[customer_id]<>@F1)*{_base}*tOrders[sales])+IF(@F2="Lagos",SUMIF(tOrders[customer_id],@F1,tOrders[sales]),0)', "#,##0", span=2,
               ans=int(_lag.sales.sum()))],
          [C("Copy pasted at 9:00 (a frozen table)", span=4), None, None, None, TY(len(_lag), "int", span=2), None, TY(int(_lag.sales.sum()), "#,##0", span=2)],
          [SP("Is the copy still right?"), None, None, None, CHK('=IF(@F6=@F7,"✔ same","✘ out of date by "&ABS(@F6-@F7)&" order(s)")')]]
_n001 = int((_od.customer_id == "C001").sum())
I["3.1.10"] = [LV("A view stores the question, not the answer", _g3110, [
    ("Read the two rows", f"View and copy agree: {len(_lag)} orders from Lagos customers, ₦{int(_lag.sales.sum()):,}"),
    ("Change @F2 to Lagos", f"{_cust('C003')['name']}'s order joins the view: {len(_lag) + 1}. The copy still says {len(_lag)}: ✘"),
    ("Change @F1 to C001 and @F2 to Abuja", f"Chinedu Etim's {_n001} orders leave the view: {len(_lag) - _n001}. The copy has no idea"),
    ("In DB Browser: UPDATE customers SET city = 'Abuja' WHERE customer_id = 'C001'; then SELECT * FROM lagos_orders;", f"{len(_lag) - _n001} rows: the view re-ran its query. Undo with city = 'Lagos'"),
], reset=f"Reset: C003 in @F1; {_cust('C003').city} in @F2", dv=[("@F1", list(_cu.customer_id)), ("@F2", _cities)], cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 3.1.11 star or recording design?
_kinds = ["Fact table", "Dimension table", "Recording design", "Star schema"]
_rows11 = [("fSales: one row per sale, with qty and sales", "Fact table", "Events with numbers you add up"),
           ("dStore: store, city, zone", "Dimension table", "Describes where"),
           ("dDate: one row per day, with month and year", "Dimension table", "Describes when"),
           ("Typing a new order at the till, fast and without repeats", "Recording design", "Many small tables: each fact typed once"),
           ("A PivotTable of sales by zone and month", "Star schema", "One fact table, filtered by its dimensions"),
           ("orders, order_lines, payments, addresses: many small linked tables", "Recording design", "Built for capturing, not for reports"),
           ("Which table do the SUMs in a PivotTable come from?", "Fact table", "Values come from the fact; labels from dimensions")]
_g3111, _n11 = quiz(_rows11, head=("Item", "It is…", "Check", "Why"))
I["3.1.11"] = [LV("Fact, dimension, recording or star? Sort them", _g3111, [
    ("Read each line. The class picks; type the answer in column F", "A tick or the right answer, and why"),
    ("Ask: 'Who needs which design?'", "The till needs the recording design; the analyst reshapes it into a star for PivotTables (3.5)"),
    ("Ask: 'In a star, what is in the middle?'", "The fact table: who, what, where and when sit around it as dimensions"),
], reset=f"Reset: select @F2:@F{_n11} and press Delete", dv=[(f"@F2:@F{_n11}", _kinds)], cf=_CHK(f"@H2:@H{_n11}"))]


# ============================================================================================================== 3.2
_R = _w3a.run
_n1 = lambda q: _R(q)[1][0]
_ocols = list(_od.columns)
_OK = lambda cell, cols=None: f"CHOOSE(MATCH({cell},{_arr(cols or _ocols)},0)," + ",".join(f"tOrders[{c}]" for c in (cols or _ocols)) + ")"

# ---------------------------------------------------------------- 3.2.1 which clause answers which question?
_cl = ["SELECT", "FROM", "WHERE", "GROUP BY", "ORDER BY", "LIMIT"]
_rows321 = [("Which columns do you want?", "SELECT", "The list after SELECT"),
            ("Which table holds them?", "FROM", "The table after FROM"),
            ("Which rows should stay?", "WHERE", "A test every row must pass"),
            ("One row per what?", "GROUP BY", "Collapse rows into groups"),
            ("In what order?", "ORDER BY", "ASC or DESC"),
            ("How many rows at most?", "LIMIT", "Keep the first n")]
_g321, _n321 = quiz(_rows321, head=("The question", "Clause", "Check", "What it does"))
_s1 = _n321 + 4
_g321 += [[None], [SP("Show me (columns)"), None, None, None, IN("order_id, sales", span=4)],
          [SP("from (table)"), None, None, None, IN("orders", span=2)],
          [SP("only rows where (blank = all)"), None, None, None, IN("store_id = 'ST01'", span=4)],
          [SP("The SQL"), None, None, None, OUT(f'="SELECT "&@F{_s1}&" FROM "&@F{_s1 + 1}&IF(@F{_s1 + 2}="",""," WHERE "&@F{_s1 + 2})&";"', span=8,
                                                ans="SELECT order_id, sales FROM orders WHERE store_id = 'ST01';")]]
I["3.2.1"] = [LV("SQL is a question: match each clause to its job, then write one", _g321, [
    ("Read each question. The class names the clause; pick it in column F", "A tick or the right clause, and what it does"),
    (f"Read @F{_s1 + 3}", f"A full SQL question, built from plain words: {_n1(chr(10).join(['SELECT COUNT(*) FROM orders', 'WHERE store_id = ' + chr(39) + 'ST01' + chr(39)]))} rows in DB Browser (3.2.7)"),
    (f"Clear @F{_s1 + 2}", f"The WHERE part disappears: every row comes back ({len(_od)})"),
    (f"Change @F{_s1 + 1} to customers and @F{_s1} to name, city", "SELECT name, city FROM customers; the same pattern for any table"),
], reset=f"Reset: select @F2:@F{_n321} and press Delete; order_id, sales in @F{_s1}; orders in @F{_s1 + 1}; store_id = 'ST01' in @F{_s1 + 2}",
    dv=[(f"@F2:@F{_n321}", _cl), (f"@F{_s1 + 1}", ["orders", "customers", "products", "stores"])], cf=_CHK(f"@H2:@H{_n321}"))]

# ---------------------------------------------------------------- 3.2.2 one file holds the whole database: read the script
_scr = [r[0] for r in B("3.2.2").itertuples(index=False)]
_S2 = "$B${1:1}:$B${1:n}"
_crt = lambda t: next(x for x in _scr if x.startswith(f"CREATE TABLE {t} "))
_pk = lambda s: s[s.find("(") + 1:s.find(" ", s.find("("))]
_g322 = [[SP("Table"), None, None, None, IN("orders", span=2)],
         [SP("Its CREATE TABLE line"), None, None, None, OUT(f'=INDEX({_S2},MATCH("CREATE TABLE "&@F1&" *",{_S2},0))', span=8, wrap=True, ans=_crt("orders"))],
         [SP("Primary key"), None, None, None, OUT('=MID(@F2,FIND("(",@F2)+1,FIND(" ",@F2,FIND("(",@F2))-FIND("(",@F2)-1)', span=2, ans=_pk(_crt("orders")))],
         [SP("Columns"), None, None, None, OUT('=LEN(@F2)-LEN(SUBSTITUTE(@F2,",",""))+1', "int", ans=_crt("orders").count(",") + 1)],
         [SP("Foreign keys (REFERENCES)"), None, None, None, OUT('=(LEN(@F2)-LEN(SUBSTITUTE(@F2,"REFERENCES","")))/10', "int", ans=_crt("orders").count("REFERENCES"))],
         [SP("INSERT lines = rows the table will hold"), None, None, None, OUT(f'=COUNTIF({_S2},"INSERT INTO "&@F1&" *")', "int", ans=len(_od))],
         [None],
         [SP("Whole script: lines"), None, None, None, OUT(f"=ROWS({_S2})", "int", ans=len(_scr))],
         [SP("…CREATE TABLE lines"), None, None, None, OUT(f'=COUNTIF({_S2},"CREATE TABLE*")', "int", ans=sum(x.startswith("CREATE TABLE") for x in _scr))],
         [SP("…INSERT lines"), None, None, None, OUT(f'=COUNTIF({_S2},"INSERT*")', "int", ans=sum(x.startswith("INSERT") for x in _scr))]]
_cnt = lambda t: sum(x.startswith(f"INSERT INTO {t} ") for x in _scr)
I["3.2.2"] = [LV("Script reader: what will this one file contain?", _g322, [
    ("Read the orders rows", f"Primary key order_id, {_crt('orders').count(',') + 1} columns, {_crt('orders').count('REFERENCES')} foreign keys, {_cnt('orders')} rows"),
    ("Change @F1 to customers", f"Key customer_id, no foreign keys, {_cnt('customers')} rows: a lookup table"),
    ("Change @F1 to stores, then products", f"{_cnt('stores')} and {_cnt('products')} rows. All four tables come from {len(_scr)} lines"),
    ("Ask: 'Where is the database server?'", "There is none: SQLite keeps the whole database in one .db file. Copy the file and you have copied the database"),
    ("As in the PRACTICAL above: New Database > shop_test.db > Execute SQL > paste this script > Run", "The same four tables appear; then delete shop_test.db"),
], reset="Reset: orders in @F1", dv=[("@F1", ["customers", "products", "stores", "orders"])], heights={2: 48})]

# ---------------------------------------------------------------- 3.2.3 which tool?
_tools = ["DB Browser", "sqlite3 command line", "Excel via ODBC"]
_rows323 = [("Look at the tables and try a query, clicking", "DB Browser", "Point and click, with a results grid"),
            ("Run the same checks every night on a server with no screen", "sqlite3 command line", "sqlite3 shop.db < checks.sql runs unattended"),
            ("Refresh a sales report in Excel every morning", "Excel via ODBC", "Data > Refresh All re-runs the query (3.3)"),
            ("Import a CSV into a new table with a wizard", "DB Browser", "File > Import > Table from CSV file"),
            ("Build a PivotTable straight from the database", "Excel via ODBC", "The query result lands in Excel"),
            ("Type .tables to list the tables", "sqlite3 command line", "Dot-commands belong to the command-line tool")]
_g323, _n323 = quiz(_rows323, head=("The job", "Tool", "Check", "Why"))
I["3.2.3"] = [LV("Pick the tool for the job", _g323, [
    ("Read each job. The class picks the tool in column F", "A tick or the right tool, and why"),
    ("Ask: 'Do the three tools see different data?'", "No: they all open the same shop.db file. Only the way you work changes"),
    ("Open DB Browser and point at Execute SQL", "This is where the rest of 3.2 happens"),
], reset=f"Reset: select @F2:@F{_n323} and press Delete", dv=[(f"@F2:@F{_n323}", _tools)], cf=_CHK(f"@H2:@H{_n323}"))]

# ---------------------------------------------------------------- 3.2.4 read the schema
_rows324 = [("Type of qty in orders", "INTEGER", "Whole numbers"),
            ("Primary key of stores", "store_id", "store_id TEXT PRIMARY KEY"),
            ("Table that orders.product_id points to", "products", "REFERENCES products(product_id)"),
            ("Type of order_date", "TEXT", "ISO text, as in 3.1.9"),
            ("Number of columns in orders", "8", "order_id … returned"),
            ("The orders column that points to customers", "customer_id", "REFERENCES customers(customer_id)")]
_g324, _n324 = quiz(_rows324, head=("Find in Database Structure", "Class answer (type it)", "Check", "Where it shows"))
for i, (q, a, why) in enumerate(_rows324, 2):
    _g324[i - 1][6] = CHK(f'=IF(@F{i}="","",IF(TRIM(@F{i}&"")="{a}","✔ right","✘ {a}"))')
I["3.2.4"] = [LV("Read the schema: answer from the Database Structure tab", _g324, [
    ("Open shop.db > Database Structure > expand each table", "Every column with its type; keys say PRIMARY KEY or REFERENCES"),
    ("The class reads the answers off the screen; type them in column F", "A tick, or the right answer and where it shows"),
    ("Ask: 'Why look here before writing a query?'", "Exact column names and types: a typo such as order_dte is an error, and a TEXT date needs quotes"),
], reset=f"Reset: select @F2:@F{_n324} and press Delete", cf=_CHK(f"@H2:@H{_n324}"))]

# ---------------------------------------------------------------- 3.2.5 profile a column before you query
_K5 = _OK("@$F$1")
_od2 = _od.copy()


def _prof(c):
    s = _od2[c]
    num = pd.api.types.is_numeric_dtype(s)
    return dict(n=len(s), d=s.nunique(), b=int((s.astype(str) == "").sum()), lo=(int(s.min()) if num else sorted(s)[0]),
                hi=(int(s.max()) if num else sorted(s)[-1]), kind="numbers" if num else "text")


_p = _prof("sales")
_g325 = [[SP("Column of orders"), None, None, None, IN("sales", span=2)],
         [None],
         [SP("Rows"), None, None, None, OUT(f"=ROWS({_K5})", "int", ans=_p["n"])],
         [SP("Different values"), None, None, None, OUT(f"=SUMPRODUCT(1/COUNTIF({_K5},{_K5}))", "int", ans=_p["d"])],
         [SP("Blank cells"), None, None, None, OUT(f'=SUMPRODUCT(--({_K5}=""))', "int", ans=_p["b"])],
         [SP("Numbers or text?"), None, None, None, OUT(f'=IF(COUNT({_K5})=ROWS({_K5}),"numbers","text")', span=2, ans=_p["kind"])],
         [SP("Smallest (or first A to Z)"), None, None, None, OUT(f"=IF(COUNT({_K5})>0,MIN({_K5}),INDEX(SORT({_K5}),1))", "#,##0", span=2, dyn=True, ans=_p["lo"])],
         [SP("Largest (or last A to Z)"), None, None, None, OUT(f"=IF(COUNT({_K5})>0,MAX({_K5}),INDEX(SORT({_K5},,-1),1))", "#,##0", span=2, dyn=True, ans=_p["hi"])]]
_pd_, _pr, _pc_ = _prof("order_date"), _prof("returned"), _prof("customer_id")
I["3.2.5"] = [LV("Look before you query: a 10-second profile of any column", _g325, [
    ("Read the sales profile", f"{_p['d']} different values from ₦{_p['lo']:,} to ₦{_p['hi']:,}: one order is far bigger than the rest (SM-1016)"),
    ("Change @F1 to order_date", f"Text, from {_pd_['lo']} to {_pd_['hi']}: dates are TEXT in SQLite, so they need quotes in WHERE"),
    ("Change @F1 to returned", f"{_pr['d']} values ({', '.join(_srt(_od.returned))}): a Yes/No flag"),
    ("Change @F1 to customer_id", f"{_pc_['d']} different customers among {len(_od)} orders; the customers table has {len(_cu)} (3.1.4)"),
    ("Change @F1 to order_id", f"{_prof('order_id')['d']} different values in {len(_od)} rows: unique, so it is the key"),
    ("In DB Browser: Browse Data > Table: orders", "The same rows; now every query result can be checked against what you saw"),
], reset="Reset: sales in @F1", dv=[("@F1", _ocols)])]

# ---------------------------------------------------------------- 3.2.6 SELECT: pick the columns
_on = {"order_id", "order_date", "sales"}
_g326 = [[H("Column", span=2), None, H("In SELECT?")]]
for c in _ocols:
    _g326.append([C(c, span=2), None, IN("Yes" if c in _on else "No")])
_n6c = len(_ocols) + 1
_tick6 = f"@D2:@D{_n6c}"


def _row6(k):
    parts = []
    for i, c in enumerate(_ocols, 2):
        v = f"INDEX(tOrders[{c}],{k})"
        if c == "sales":
            v = f'TEXT({v},"#,##0")'
        parts.append(f'IF(@D{i}="Yes",{v},"")')
    return f'=TEXTJOIN(" · ",TRUE,{",".join(parts)})'


_sel = " · ".join(str(_od.iloc[0][c]) if c != "sales" else f"{int(_od.iloc[0][c]):,}" for c in _ocols if c in _on)
_g326 += [[None],
          [SP("The SQL"), None, None, None, OUT(f'=IF(COUNTIF({_tick6},"Yes")=0,"✘ pick at least one column",IF(COUNTIF({_tick6},"Yes")={len(_ocols)},"SELECT *",'
                                               f'"SELECT "&TEXTJOIN(", ",TRUE,IF({_tick6}="Yes",@B2:@B{_n6c},"")))&" FROM orders;")', span=8, dyn=True,
                                               ans="SELECT order_id, order_date, sales FROM orders;")],
          [SP("Columns returned"), None, None, None, OUT(f'=COUNTIF({_tick6},"Yes")', "int", ans=len(_on))],
          [SP("Cells returned (× 30 rows)"), None, None, None, OUT(f"=@F{_n6c + 3}*ROWS(tOrders[order_id])", "#,##0", ans=len(_on) * len(_od))],
          [None], [H("Preview: the first three rows", span=12)]]
for k in range(1, 4):
    rr = _od.iloc[k - 1]
    _g326.append([OUT(_row6(k), span=12, dyn=True, ans=" · ".join(str(rr[c]) if c != "sales" else f"{int(rr[c]):,}" for c in _ocols if c in _on))])
I["3.2.6"] = [LV("Column picker: tick the columns, read the SELECT", _g326, [
    ("Read the SQL and the preview", f"SELECT order_id, order_date, sales FROM orders; first row {_sel}"),
    ("Set qty and returned to Yes", "They join the SELECT in table order, and the preview grows"),
    ("Set every column to Yes", f"SELECT *: all {len(_ocols)} columns. Handy to explore, wasteful in reports"),
    ("Set every column to No", "✘ pick at least one column: SELECT needs something to show"),
    ("Paste the SQL from the step above into DB Browser > Execute SQL", "The same columns as the preview, 30 rows"),
], reset=f"Reset: Yes for order_id, order_date and sales; No for the rest", dv=[(_tick6, ["Yes", "No"])],
    cf=[(_tick6, '=@D2="Yes"', "good")])]

# ---------------------------------------------------------------- 3.2.7 WHERE builder
_wf = ["store_id", "customer_id", "product_id", "qty", "sales", "returned"]
_ops = ["=", "<>", ">", ">=", "<", "<="]
_opw = ["equals", "is not", "greater than", "at least", "less than", "at most"]
_K7 = _OK("@$F$1", _wf)
_cond7 = f"CHOOSE(MATCH(@$F$2,{_arr(_opw)},0),{_K7}=@$F$3,{_K7}<>@$F$3,{_K7}>@$F$3,{_K7}>=@$F$3,{_K7}<@$F$3,{_K7}<=@$F$3)"


def _w7(f, op, v):
    vv = f"'{v}'" if isinstance(v, str) else v
    q = f"SELECT order_id, sales FROM orders WHERE {f} {op} {vv}"
    r = _R(q)[1:]
    return len(r), sum(x[1] for x in r), [x[0] for x in r]


_e7 = _w7("store_id", "=", "ST01")
_g327 = [[SP("Field"), None, None, None, IN("store_id", span=2)],
         [SP("Test"), None, None, None, IN("equals", span=2)],
         [SP("Value"), None, None, None, IN("ST01", span=2)],
         [SP("The WHERE line"), None, None, None, OUT('="WHERE "&@F1&" "&CHOOSE(MATCH(@F2,' + _arr(_opw) + ',0),' + ",".join(_x(o) for o in _ops) + ')&" "&IF(ISNUMBER(@F3),@F3,"\'"&@F3&"\'")&";"', span=6, ans="WHERE store_id = 'ST01';")],
         [None],
         [SP("Rows that pass"), None, None, None, OUT(f"=SUMPRODUCT(--({_cond7}))", "int", ans=_e7[0])],
         [SP("Their sales"), None, None, None, OUT(f"=SUMPRODUCT(({_cond7})*tOrders[sales])", "#,##0", span=2, ans=_e7[1])],
         [SP("Which orders"), None, None, None, OUT(f'=TEXTJOIN(", ",TRUE,IF({_cond7},tOrders[order_id],""))', span=8, wrap=True, dyn=True, ans=", ".join(_e7[2]))]]
_e7b, _e7c, _e7d = _w7("store_id", "=", "ST03"), _w7("sales", ">=", 400000), _w7("returned", "=", "Yes")
I["3.2.7"] = [LV("WHERE builder: field, test, value", _g327, [
    ("Read the result", f"{_e7[0]} rows: {', '.join(_e7[2])}, as in DB Browser above"),
    ("Change @F3 to ST03", f"{_e7b[0]} rows, ₦{_e7b[1]:,}: Bodija is the busiest store"),
    ("Change @F1 to sales, @F2 to at least, @F3 to 400000", f"{_e7c[0]} rows. The WHERE line has no quotes: numbers are written bare"),
    ("Change @F1 to returned, @F2 to equals, @F3 to Yes", f"{_e7d[0]} returned orders: {', '.join(_e7d[2])}"),
    ("Ask: 'Why 'ST01' in quotes but 400000 without?'", "Text goes in single quotes; numbers do not. WHERE store_id = ST01 without quotes is an error ('no such column')"),
], reset="Reset: store_id in @F1; equals in @F2; ST01 in @F3", dv=[("@F1", _wf), ("@F2", _opw)], heights={8: 32})]

# ---------------------------------------------------------------- 3.2.8 AND / OR / NOT: the 2 × 2 grid
_qa = lambda a: f"(tOrders[sales]{'>=' if a else '<'}@$F$1)"
_qb = lambda b: f'(tOrders[returned]{"=" if b else "<>"}"Yes")'


def _inc(a, b):
    bv = f'IF(@$F$3="Yes",{"FALSE" if b else "TRUE"},{"TRUE" if b else "FALSE"})'
    return f'IF(@$F$2="AND",AND({"TRUE" if a else "FALSE"},{bv}),OR({"TRUE" if a else "FALSE"},{bv}))'


_g328 = [[SP("Condition A: sales >="), None, None, None, IN(200000, "#,##0", span=2)],
         [SP("Joined by"), None, None, None, IN("AND")],
         [SP("NOT in front of condition B?"), None, None, None, IN("Yes")],
         [SP("Condition B: returned = 'Yes'"), None, None, None, N("fixed")],
         [SP("The WHERE line"), None, None, None, OUT('="WHERE sales >= "&@F1&" "&@F2&" "&IF(@F3="Yes","NOT ","")&"returned = \'Yes\';"', span=8,
                                                       ans="WHERE sales >= 200000 AND NOT returned = 'Yes';")],
         [None],
         [H("Orders", span=2), None, H("returned = Yes", span=2), None, H("returned = No", span=2)]]
_q0 = len(_g328) + 1
_cells8 = {}
for a, lab in ((1, "sales >= A"), (0, "sales < A")):
    r = len(_g328) + 1
    row = [C(lab, span=2), None]
    for b, col in ((1, "D"), (0, "F")):
        row += [OUT(f"=SUMPRODUCT({_qa(a)}*{_qb(b)})", "int", span=2, ans=_n1(f"select count(*) from orders where (sales>=200000)={a} and (returned='Yes')={b}")), None]
        _cells8[(a, b)] = f"@{col}{r}"
    _g328.append(row)
_g328 += [[None], [SP("Rows returned (green cells)"), None, None, None,
                   OUT("=" + "+".join(f"IF({_inc(a, b)},{c},0)" for (a, b), c in _cells8.items()), "int", ans=_n1("select count(*) from orders where sales>=200000 and not returned='Yes'"))]]


def _c8(t, comb, neg):
    b = "not returned='Yes'" if neg else "returned='Yes'"
    return _n1(f"select count(*) from orders where sales>={t} {comb} {b}")


I["3.2.8"] = [LV("AND, OR, NOT: watch which boxes light up", _g328, [
    ("Read the grid", f"AND NOT lights one box: big orders that were not returned, {_c8(200000, 'and', 1)} rows (DB Browser agrees)"),
    ("Change @F2 to OR", f"Three boxes light up: {_c8(200000, 'or', 1)} rows. OR is generous: either test is enough"),
    ("Change @F3 to No (and @F2 back to AND)", f"Big orders that WERE returned: {_c8(200000, 'and', 0)} row" + ("s" if _c8(200000, 'and', 0) != 1 else "") + ". NOT flips condition B"),
    ("Set AND, NOT = Yes, then change @F1 to 400000", f"{_c8(400000, 'and', 1)} rows: a stricter A shrinks the green box"),
    ("Ask: 'Which word makes results smaller, AND or OR?'", "AND (both must pass) shrinks; OR (either passes) grows"),
], reset="Reset: 200000 in @F1; AND in @F2; Yes in @F3", dv=[("@F2", ["AND", "OR"]), ("@F3", ["Yes", "No"])],
    cf=[(c.replace("@", "@"), f"={_inc(a, b)}", "good") for (a, b), c in _cells8.items()])]


# ---------------------------------------------------------------- 3.2.9 ORDER BY lab
_sf9 = ["sales", "order_date", "qty", "store_id"]
_K9 = _OK("@$F$1", _sf9)
_dir9 = 'IF(@$F$2="ASC",1,-1)'


def _sort9(f, asc):
    d = _od.sort_values(f, ascending=asc, kind="stable")
    return list(zip(d.order_id, d[f]))


_s9 = _sort9("sales", False)
_g329 = [[SP("ORDER BY"), None, None, None, IN("sales", span=2)],
         [SP("Direction"), None, None, None, IN("DESC")],
         [SP("The SQL"), None, None, None, OUT('="SELECT order_id, "&@F1&" FROM orders ORDER BY "&@F1&" "&@F2&";"', span=8, ans="SELECT order_id, sales FROM orders ORDER BY sales DESC;")],
         [None],
         [H("#"), H("order_id", span=2), None, H("Sorted value", span=2)]]
for k in range(1, 6):
    _g329.append([C(k), OUT(f"=INDEX(SORTBY(tOrders[order_id],{_K9},{_dir9}),{k})", span=2, dyn=True, ans=_s9[k - 1][0]), None,
                  OUT(f"=INDEX(SORT({_K9},,{_dir9}),{k})", "#,##0", span=2, dyn=True, ans=int(_s9[k - 1][1]))])
_a9s, _d9, _q9 = _sort9("sales", True), _sort9("order_date", False), _sort9("qty", False)
I["3.2.9"] = [LV("ORDER BY lab: pick a column and a direction", _g329, [
    ("Read the top five", f"DESC: {_s9[0][0]} ₦{int(_s9[0][1]):,} first, as in DB Browser"),
    ("Change @F2 to ASC", f"Smallest first: {_a9s[0][0]} ₦{int(_a9s[0][1]):,}"),
    ("Change @F1 to order_date and @F2 to DESC", f"Newest first: {_d9[0][0]} on {_d9[0][1]}. ISO text dates sort correctly (3.1.9)"),
    ("Change @F1 to qty", f"{_q9[0][0]} ({_q9[0][1]}) then a run of {_q9[1][1]}s: ties. Excel keeps table order; SQLite may return ties in any order"),
    ("Ask: 'How do you make ties predictable?'", "Add a second column: ORDER BY qty DESC, sales DESC"),
], reset="Reset: sales in @F1; DESC in @F2", dv=[("@F1", _sf9), ("@F2", ["ASC", "DESC"])])]

# ---------------------------------------------------------------- 3.2.10 LIMIT, with and without ORDER BY
_top = _od.sort_values("sales", ascending=False, kind="stable").reset_index(drop=True)
_g3210 = [[SP("LIMIT"), None, None, None, IN(5, "int")],
          [SP("ORDER BY sales DESC included?"), None, None, None, IN("Yes")],
          [SP("The SQL"), None, None, None, OUT('="SELECT order_id, sales FROM orders"&IF(@F2="Yes"," ORDER BY sales DESC","")&" LIMIT "&@F1&";"', span=8,
                                                ans="SELECT order_id, sales FROM orders ORDER BY sales DESC LIMIT 5;")],
          [None],
          [H("#"), H("order_id", span=2), None, H("sales", span=2), None, H("Returned by LIMIT?", span=2)]]
_a10 = len(_g3210) + 1
for k in range(1, 11):
    r = len(_g3210) + 1
    _g3210.append([C(k), OUT(f'=IF(@$F$2="Yes",INDEX(SORTBY(tOrders[order_id],tOrders[sales],-1),{k}),INDEX(tOrders[order_id],{k}))', span=2, dyn=True, ans=_top.order_id[k - 1]), None,
                   OUT(f'=IF(@$F$2="Yes",INDEX(SORT(tOrders[sales],,-1),{k}),INDEX(tOrders[sales],{k}))', "#,##0", span=2, dyn=True, ans=int(_top.sales[k - 1])), None,
                   OUT(f'=IF(@B{r}<=@$F$1,"✔ returned","cut")', span=2, ans="✔ returned" if k <= 5 else "cut")])
_b10 = len(_g3210)
_t5, _f5 = int(_top.sales[:5].sum()), int(_od.sales[:5].sum())
_g3210 += [[None],
           [SP("Sales of the rows returned"), None, None, None, OUT(f'=SUMIF(@G{_a10}:@G{_b10},"✔*",@E{_a10}:@E{_b10})', "#,##0", span=2, ans=_t5)],
           [SP("The real top N would be"), None, None, None, OUT("=SUMPRODUCT(LARGE(tOrders[sales],SEQUENCE(@F1)))", "#,##0", span=2, dyn=True, ans=_t5)],
           [SP("Check"), None, None, None, OUT(f'=IF(@F{_b10 + 2}=@F{_b10 + 3},"✔ a real top "&@F1,"✘ not the top "&@F1&": just the first rows stored")', wrap=False, ans="✔ a real top 5")]]
I["3.2.10"] = [LV("LIMIT keeps the first n rows: but first by what?", _g3210, [
    ("Read the list", f"ORDER BY then LIMIT 5: the five biggest orders, ₦{_t5:,}"),
    ("Change @F2 to No", f"SM-1001 to SM-1005: just the first five rows stored, ₦{_f5:,}. ✘ not a top 5"),
    ("Set @F2 back to Yes. Change @F1 to 1", f"The single biggest order: {_top.order_id[0]}"),
    ("Change @F1 to 10", f"Ten rows. Look at #5 and #6: {_top.order_id[4]} and {_top.order_id[5]} tie at ₦{int(_top.sales[4]):,}, so LIMIT 5 keeps only one. A second sort column decides which"),
    ("Ask: 'What does ORDER BY order_date DESC LIMIT 1 give?'", f"The newest order: {_od.sort_values('order_date').order_id.iloc[-1]}"),
], reset="Reset: 5 in @F1; Yes in @F2", dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": 10}), ("@F2", ["Yes", "No"])],
    cf=[(f"@G{_a10}:@G{_b10}", f'=LEFT(@G{_a10},1)="✔"', "good")] + _CHK(f"@F{_b10 + 4}"))]

# ---------------------------------------------------------------- 3.2.11 GROUP BY machine
_gf = ["store_id", "customer_id", "product_id", "returned"]
_ag = ["COUNT", "SUM", "AVG", "MAX"]
_G = _OK("@$F$1", _gf)
_agx = f'CHOOSE(MATCH(@F2,{_arr(_ag)},0),"COUNT(*)","SUM(sales)","AVG(sales)","MAX(sales)")'


def _grp(f, a):
    g = _od.groupby(f).sales
    return {"COUNT": g.size(), "SUM": g.sum(), "AVG": g.mean(), "MAX": g.max()}[a].sort_index()


_g11 = _grp("store_id", "COUNT")
_g3211 = [[SP("GROUP BY"), None, None, None, IN("store_id", span=2)],
          [SP("Summary"), None, None, None, IN("COUNT")],
          [SP("HAVING summary > (blank = none)"), None, None, None, IN(None, "#,##0", span=2)],
          [SP("The SQL"), None, None, None, OUT(f'="SELECT "&@F1&", "&{_agx}&" FROM orders GROUP BY "&@F1&IF(@F3="",""," HAVING "&{_agx}&" > "&@F3)&";"', span=8,
                                                ans="SELECT store_id, COUNT(*) FROM orders GROUP BY store_id;")],
          [None],
          [H("Group", span=2), None, H("Summary", span=2), None, H("Kept by HAVING?", span=2)]]
_a11 = len(_g3211) + 1
for k in range(1, 10):
    r = len(_g3211) + 1
    lab = _g11.index[k - 1] if k <= len(_g11) else ""
    _g3211.append([OUT(f'=IFERROR(INDEX(SORT(UNIQUE({_G})),{k}),"")', span=2, dyn=True, ans=lab), None,
                   OUT(f'=IF(@B{r}="","",CHOOSE(MATCH(@$F$2,{_arr(_ag)},0),COUNTIF({_G},@B{r}),SUMIF({_G},@B{r},tOrders[sales]),AVERAGEIF({_G},@B{r},tOrders[sales]),'
                       f'MAXIFS(tOrders[sales],{_G},@B{r})))', "#,##0", span=2, ans=int(_g11[lab]) if lab else ""), None,
                   OUT(f'=IF(@B{r}="","",IF(@$F$3="","✔",IF(@D{r}>@$F$3,"✔","✘ filtered out")))', span=2, ans="✔" if lab else "")])
_b11 = len(_g3211)
_g3211 += [[None], [SP("Rows in → groups out → kept"), None, None, None,
                    OUT(f'=ROWS(tOrders[order_id])&" → "&COUNTIF(@B{_a11}:@B{_b11},"?*")&" → "&COUNTIF(@F{_a11}:@F{_b11},"✔")', span=4, ans=f"30 → {len(_g11)} → {len(_g11)}")]]
_gs, _gc, _gr, _ga = _grp("store_id", "SUM"), _grp("customer_id", "COUNT"), _grp("returned", "SUM"), _grp("customer_id", "AVG")
I["3.2.11"] = [LV("GROUP BY machine: one row per group", _g3211, [
    ("Read the groups", f"30 rows in, {len(_g11)} groups out: {_g11.idxmax()} has the most orders ({int(_g11.max())})"),
    ("Change @F2 to SUM", f"{_gs.idxmax()} ₦{int(_gs.max()):,}: the same numbers as DB Browser"),
    ("Set @F2 to COUNT and type 3 in @F3", f"HAVING keeps the {int((_g11 > 3).sum())} stores with more than 3 orders. WHERE filters rows; HAVING filters groups"),
    ("Clear @F3. Change @F1 to customer_id", f"{len(_gc)} groups (customers who ordered): {_gc.idxmax()} has {int(_gc.max())}"),
    ("Change @F2 to AVG", f"{_ga.idxmax()} has the highest average order (₦{int(_ga.max()):,}): few orders, one huge"),
    ("Change @F1 to returned, @F2 to SUM", f"Yes: ₦{int(_gr['Yes']):,} of sales came back as returns"),
], reset="Reset: store_id in @F1; COUNT in @F2; clear @F3", dv=[("@F1", _gf), ("@F2", _ag)],
    cf=[(f"@F{_a11}:@F{_b11}", f'=LEFT(@F{_a11},1)="✘"', "bad")])]

# ---------------------------------------------------------------- 3.2.12 JOIN: how many rows come back?
_last = _od.iloc[-1]
_g3212 = [[SP("Join type"), None, None, None, IN("INNER", span=2)],
          [SP("ON clause written?"), None, None, None, IN("Yes")],
          [SP(f"Break one key: {_last.order_id}'s customer_id becomes C099?"), None, None, None, IN("No")],
          [SP("The SQL"), None, None, None, OUT('="SELECT o.order_id, c.name FROM orders o "&IF(@F1="LEFT","LEFT JOIN","JOIN")&" customers c"&IF(@F2="Yes"," ON c.customer_id = o.customer_id","")&";"',
                                                span=8, ans="SELECT o.order_id, c.name FROM orders o JOIN customers c ON c.customer_id = o.customer_id;")],
          [None],
          [SP("Rows in orders"), None, None, None, OUT("=ROWS(tOrders[order_id])", "int", ans=len(_od))],
          [SP("Rows in customers"), None, None, None, OUT("=ROWS(tCustomers[customer_id])", "int", ans=len(_cu))],
          [SP("Rows the JOIN returns"), None, None, None,
           OUT('=IF(@F2="No",@F6*@F7,IF(@F1="LEFT",@F6,SUMPRODUCT(--(COUNTIF(tCustomers[customer_id],tOrders[customer_id])>0))-IF(@F3="Yes",1,0)))', "#,##0", ans=len(_od))],
          [SP(f"Name shown for {_last.order_id}"), None, None, None,
           OUT(f'=IF(@F2="No","(paired with every customer)",IF(@F3="Yes",IF(@F1="LEFT","(blank: NULL)","(row dropped)"),{_CF(_x(_last.customer_id), "name")}))', span=4,
               ans=_cust(_last.customer_id)["name"])],
          [SP("Verdict"), None, None, None, CHK('=IF(@F2="No","✘ every order paired with every customer: "&TEXT(@F8,"#,##0")&" rows",IF(@F8=@F6,"✔ one row per order","✘ "&(@F6-@F8)&" order(s) lost"))')]]
I["3.2.12"] = [LV("JOIN counter: one row per order, or not?", _g3212, [
    ("Read the counts", f"INNER JOIN with ON: {len(_od)} rows, one per order. {_last.order_id} shows {_cust(_last.customer_id)['name']}"),
    ("Change @F3 to Yes", f"{len(_od) - 1} rows: an INNER JOIN silently drops the order whose customer does not exist"),
    ("Change @F1 to LEFT", f"Back to {len(_od)}: LEFT JOIN keeps every order and shows a blank (NULL) name where there is no match"),
    ("Set @F3 to No. Change @F2 to No", f"{len(_od) * len(_cu):,} rows: without ON, every order meets every customer (the Cartesian trap of 3.4.7)"),
    ("Set @F2 back to Yes; run the SQL from @F4 in DB Browser", f"{len(_od)} rows, as the counter says"),
], reset="Reset: INNER in @F1; Yes in @F2; No in @F3", dv=[("@F1", ["INNER", "LEFT"]), ("@F2", ["Yes", "No"]), ("@F3", ["Yes", "No"])], cf=_CHK("@F10"))]

# ---------------------------------------------------------------- 3.2.13 DISTINCT counter
_df = ["customer_id", "store_id", "product_id", "returned", "qty"]
_K1, _K2 = _OK("@$F$1", _df), _OK("@$F$2", _df)
_g3213 = [[SP("SELECT DISTINCT"), None, None, None, IN("customer_id", span=2)],
          [SP("…and also (a second column)"), None, None, None, IN("(none)", span=2)],
          [SP("The SQL"), None, None, None, OUT('="SELECT DISTINCT "&@F1&IF(@F2="(none)","",", "&@F2)&" FROM orders;"', span=8, ans="SELECT DISTINCT customer_id FROM orders;")],
          [None],
          [SP("Rows without DISTINCT"), None, None, None, OUT("=ROWS(tOrders[order_id])", "int", ans=len(_od))],
          [SP("Rows with DISTINCT"), None, None, None, OUT(f'=IF(@F2="(none)",SUMPRODUCT(1/COUNTIF({_K1},{_K1})),SUMPRODUCT(1/COUNTIFS({_K1},{_K1},{_K2},{_K2})))', "int",
                                                         ans=_od.customer_id.nunique())],
          [SP("What comes back"), None, None, None, OUT(f'=IF(@F2="(none)",TEXTJOIN(", ",TRUE,SORT(UNIQUE({_K1}))),TEXTJOIN(", ",TRUE,SORT(UNIQUE({_K1}&"+"&{_K2}))))',
                                                        span=8, wrap=True, dyn=True, ans=", ".join(_srt(_od.customer_id)))]]
_pairs = _od.groupby(["customer_id", "returned"]).ngroups
I["3.2.13"] = [LV("DISTINCT counter: one copy of each row", _g3213, [
    ("Read the counts", f"{len(_od)} orders, {_od.customer_id.nunique()} different customers: C005, C008 and C012 never ordered (3.1.4)"),
    ("Change @F2 to returned", f"{_pairs} rows: DISTINCT works on the whole row, so C001+No and C001+Yes are both kept"),
    ("Set @F2 to (none). Change @F1 to store_id, then returned", f"{_od.store_id.nunique()}, then {_od.returned.nunique()}: the list of different values"),
    ("Change @F1 to product_id", f"{_od.product_id.nunique()} of the {len(_P)} products have been sold: a quick way to find what never sells"),
    ("Ask: 'DISTINCT or GROUP BY?'", "DISTINCT only lists; GROUP BY lists and lets you COUNT or SUM each value (3.2.11)"),
], reset="Reset: customer_id in @F1; (none) in @F2", dv=[("@F1", _df), ("@F2", ["(none)"] + _df)], heights={7: 32})]

# ---------------------------------------------------------------- 3.2.14 put the clauses in order
_ql = [r[0] for r in B("3.2.14").itertuples(index=False)]
_show14 = [3, 0, 5, 1, 4, 2]
_g3214 = [[H("Line (scrambled)", span=5), None, None, None, None, H("Order"), H("Check")]]
for i, j in enumerate(_show14, 2):
    _g3214.append([C(_ql[j], span=5), None, None, None, None, IN(None, "int"), CHK(f'=IF(@G{i}="","",IF(@G{i}={j + 1},"✔","✘"))')])
_n14 = len(_show14) + 1
_ok14 = f'COUNTIF(@$H$2:@$H${_n14},"✔")={len(_show14)}'
_res14 = _R("\n".join(_ql))
_g3214 += [[None], [SP("Lines in the right place"), None, None, None, OUT(f'=COUNTIF(@H2:@H{_n14},"✔")&" / {len(_show14)}"', ans=f"0 / {len(_show14)}")],
           [None], [H("city", span=2), None, H("orders", span=2), None, H("net_sales", span=2)]]
for row in _res14[1:]:
    r = len(_g3214) + 1
    _g3214.append([OUT(f'=IF({_ok14},{_x(row[0])},"?")', span=2, ans="?"), None,
                   OUT(f'=IF(@B{r}="?","?",SUMPRODUCT(COUNTIFS(tCustomers[customer_id],tOrders[customer_id],tCustomers[city],@B{r})*(tOrders[returned]="No")))', "int", span=2, ans="?"), None,
                   OUT(f'=IF(@B{r}="?","?",SUMPRODUCT(COUNTIFS(tCustomers[customer_id],tOrders[customer_id],tCustomers[city],@B{r})*(tOrders[returned]="No")*tOrders[sales]))', "#,##0",
                       span=2, ans="?")])
I["3.2.14"] = [LV("Put the six lines in order: the result appears when the query would run", _g3214, [
    ("Read the scrambled lines. The class numbers them; type 1 to 6 in column G", "A ✔ or ✘ per line"),
    ("Fix any ✘ until 6 / 6", f"The result appears: {_res14[1][0]} {_res14[1][1]} orders, ₦{_res14[1][2]:,}, then {_res14[2][0]}: as in DB Browser"),
    ("Ask: 'Why must WHERE come before GROUP BY?'", "WHERE throws rows away before they are grouped. To filter groups afterwards you need HAVING"),
    ("Ask: 'Which line would you change to see returns only?'", "WHERE o.returned = 'Yes'. One clause per line makes that easy to find"),
], reset=f"Reset: select @G2:@G{_n14} and press Delete", dv=[(f"@G2:@G{_n14}", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": 6})],
    cf=_CHK(f"@H2:@H{_n14}"))]

# ---------------------------------------------------------------- 3.2.15 finish in Excel: share, cumulative, chart
_st15 = B("3.2.15")
_tot15 = int(_st15.total.sum())
_g3215 = [[SP("Highlight the stores that make up"), None, None, None, IN(0.8, "pct0")],
          [None],
          [H("store", span=2), None, H("total", span=2), None, H("Share"), H("Cumulative"), H("In the group?")]]
_a15 = len(_g3215) + 1
_cum = 0
_grp15 = []
for k, (s, v) in enumerate(zip(_st15.store, _st15.total), 1):
    r = len(_g3215) + 1
    _grp15.append(_cum < 0.8)
    _cum += v / _tot15
    _g3215.append([OUT(f"={{store@{k}}}", span=2, ans=s), None, OUT(f"={{total@{k}}}", "#,##0", span=2, ans=int(v)), None,
                   OUT(f"=@D{r}/SUM(@$D${_a15}:@$D${_a15 + len(_st15) - 1})", "pct", ans=v / _tot15),
                   OUT(f"=SUM(@$D${_a15}:@D{r})/SUM(@$D${_a15}:@$D${_a15 + len(_st15) - 1})", "pct", ans=_cum),
                   OUT(f'=IF(@G{r}-@F{r}<@$F$1,"✔","")', ans="✔" if _grp15[-1] else "")])
_b15 = len(_g3215)
_n80 = sum(_grp15)
_g3215 += [[None], [SP("Stores needed"), None, None, None, OUT(f'=COUNTIF(@H{_a15}:@H{_b15},"✔")&" of {len(_st15)}"', ans=f"{_n80} of {len(_st15)}")]]
_c50 = sum(1 for i in range(len(_st15)) if _st15.total[:i].sum() / _tot15 < 0.5)
I["3.2.15"] = [LV("SQL did the grouping; Excel does the rest", _g3215, [
    ("Read the table and the chart", f"{_st15.store[0]} alone is {_st15.total[0] / _tot15:.0%} of sales; {_n80} stores make up 80%"),
    ("Change @F1 to 50%", f"{_c50} stores: half the sales come from very few places"),
    ("Change {total@1} (the pasted Bodija total) to 1000000", "Share, cumulative, the group and the chart all recalculate: pasted numbers are ordinary cells now"),
    ("Ask: 'What did SQL do and what did Excel do?'", "SQL filtered, joined and grouped 30 raw rows. Excel added shares, a running total and a chart"),
], reset=f"Reset: 80% in @F1; {int(_st15.total[0])} back in {{total@1}}", dv=[("@F1", {"validate": "decimal", "criteria": "between", "minimum": 0.05, "maximum": 1})],
    cf=[(f"@B{_a15}:@H{_b15}", f'=@$H{_a15}="✔"', "pick")],
    chart=dict(type="bar", cats=f"@B{_a15}:@B{_b15}", vals=[f"@D{_a15}:@D{_b15}"], title="Sales by store (pasted from the SQL result)", labels=True, y_fmt="#,##0", height=260))]


# ============================================================================================================== 3.3
import datetime as _dt3

# ---------------------------------------------------------------- 3.3.1 one plug, many databases
_dbs = [("SQLite", "SQLite3 ODBC Driver", "one .db file", "No"),
        ("SQL Server", "ODBC Driver 18 for SQL Server", "a server on the network", "Yes"),
        ("MySQL", "MySQL ODBC 8.0 Unicode Driver", "a server on the network", "Yes"),
        ("PostgreSQL", "PostgreSQL Unicode (x64)", "a server on the network", "Yes"),
        ("Oracle", "Oracle in OraClient19Home1", "a server on the network", "Yes")]
_dbn = [d[0] for d in _dbs]
_pick = lambda i: f"INDEX({_arr([d[i] for d in _dbs])},MATCH(@F1,{_arr(_dbn)},0))"
_g331 = [[SP("The database"), None, None, None, IN("SQLite", span=2)],
         [None],
         [SP("Driver to install (once per PC)"), None, None, None, OUT("=" + _pick(1), span=5, ans=_dbs[0][1])],
         [SP("Where the data lives"), None, None, None, OUT("=" + _pick(2), span=5, ans=_dbs[0][2])],
         [SP("Needs a user name and password?"), None, None, None, OUT("=" + _pick(3), ans="No")],
         [SP("What you click in Excel"), None, None, None, OUT('="Data > Get Data > From Other Sources > From ODBC"', span=6, ans="Data > Get Data > From Other Sources > From ODBC")],
         [None],
         [SP("The chain"), None, None, None, OUT(f'="Excel → ODBC → "&@F3&" → "&@F1', span=8, ans=f"Excel → ODBC → {_dbs[0][1]} → SQLite")]]
I["3.3.1"] = [LV("One plug, many databases: what changes and what does not", _g331, [
    ("Read the chain for SQLite", f"Excel talks to ODBC, ODBC talks to the {_dbs[0][1]}, the driver reads shop.db"),
    ("Change @F1 to SQL Server", f"A different driver ({_dbs[1][1]}) and a password, but the same click in Excel"),
    ("Change @F1 to MySQL, then Oracle", "Only the driver changes. That is what a standard plug means"),
    ("Ask: 'Is ODBC a database?'", "No: it stores nothing. It is the adaptor between Excel and whatever database sits behind it"),
], reset="Reset: SQLite in @F1", dv=[("@F1", _dbn)])]

# ---------------------------------------------------------------- 3.3.2 match the bits
_g332 = [[SP("Excel is (File > Account > About Excel)"), None, None, None, IN("64-bit", span=2)],
         [SP("ODBC driver installed"), None, None, None, IN("64-bit", span=2)],
         [SP("DSN created in ODBC Data Sources"), None, None, None, IN("64-bit", span=2)],
         [None],
         [SP("Driver matches Excel?"), None, None, None, CHK('=IF(@F2="none","✘ no driver installed",IF(OR(@F2="both",@F2=@F1),"✔ yes","✘ "&@F2&" driver, "&@F1&" Excel"))')],
         [SP("Excel can see the DSN?"), None, None, None, CHK('=IF(@F3=@F1,"✔ yes","✘ the DSN lives in the "&@F3&" list; "&@F1&" Excel looks in the other one")')],
         [SP("What Excel says"), None, None, None, OUT('=IF(AND(LEFT(@F5,1)="✔",LEFT(@F6,1)="✔"),"✔ connected: the Navigator lists the tables","✘ Data source name not found and no default driver specified")',
                                                     span=8, ans="✔ connected: the Navigator lists the tables")]]
I["3.3.2"] = [LV("Match the bits: Excel, driver and DSN must agree", _g332, [
    ("Read the result", "64-bit everywhere: ✔ connected"),
    ("Change @F2 to 32-bit", "✘ Data source name not found: the most common ODBC error (3.3.7)"),
    ("Change @F2 to 64-bit and @F3 to 32-bit", "✘ again: the DSN was made in the 32-bit tool, so 64-bit Excel cannot see it"),
    ("Change @F2 to both and @F3 to 64-bit", "✔: installing both drivers is the safe choice on shared PCs"),
    ("Windows search: ODBC Data Sources (64-bit) > Drivers tab", "SQLite3 ODBC Driver is listed"),
], reset="Reset: 64-bit in @F1:@F3", dv=[("@F1", ["64-bit", "32-bit"]), ("@F2", ["64-bit", "32-bit", "both", "none"]), ("@F3", ["64-bit", "32-bit"])],
    cf=_CHK("@F5:@F7"))]

# ---------------------------------------------------------------- 3.3.3 DSN builder
_path0 = r"S:\ETEH\Week3_Data\shop.db"
_g333 = [[SP("DSN name"), None, None, None, IN("shop", span=2)],
         [SP("Driver"), None, None, None, IN("SQLite3 ODBC Driver", span=4)],
         [SP("Database file"), None, None, None, IN(_path0, span=6)],
         [None],
         [SP("What the workbook stores"), None, None, None, OUT('="DSN="&@F1&";"', span=4, ans="DSN=shop;")],
         [SP("The same without a DSN"), None, None, None, OUT('="Driver={"&@F2&"};Database="&@F3&";"', span=8, ans=f"Driver={{SQLite3 ODBC Driver}};Database={_path0};")],
         [None],
         [SP("Name has no spaces?"), None, None, None, CHK('=IF(ISNUMBER(FIND(" ",@F1)),"✘ avoid spaces: shop_db, not shop db","✔")')],
         [SP("Points at a .db file?"), None, None, None, CHK('=IF(RIGHT(@F3,3)=".db","✔","✘ the path should end in .db")')],
         [SP("Can colleagues reach the file?"), None, None, None,
          CHK('=IF(OR(ISNUMBER(SEARCH("Desktop",@F3)),ISNUMBER(SEARCH("Downloads",@F3))),"✘ only you can reach a file on your Desktop or in Downloads","✔ a shared location")')]]
I["3.3.3"] = [LV("DSN builder: one saved connection, used by every workbook", _g333, [
    ("Read @F5 and @F6", "With a DSN the workbook only stores DSN=shop; without one it carries the driver and the full path"),
    (r"Change @F3 to C:\Users\Ada\Desktop\shop.db", "✘ only Ada can refresh: the common mistake in this topic"),
    ("Change @F1 to shop db", "✘ avoid spaces: names with spaces are easy to mistype in connection strings"),
    ("Ask: 'The file moves to a new drive. What do you change?'", "Only the DSN, once. Every workbook that says DSN=shop keeps working"),
], reset=f"Reset: shop in @F1; SQLite3 ODBC Driver in @F2; {_path0} in @F3", cf=_CHK("@F8:@F10"))]

# ---------------------------------------------------------------- 3.3.4 where does the password go?
_rows334 = [("Typed into the SQL or the connection string: PWD=Lagos123", "Unsafe", "Anyone who opens the file can read it"),
            ("Saved in Excel's Data Source Settings", "Safe", "Stored by Windows for your login, not in the workbook"),
            ("In a cell on a hidden sheet", "Unsafe", "Unhide takes two clicks"),
            ("Windows sign-in (no password typed at all)", "Safe", "The server trusts your Windows account"),
            ("Written in an email with the workbook", "Unsafe", "Emails are forwarded and archived"),
            ("A read-only account made just for reports", "Safe", "Even if leaked, it cannot change data")]
_g334, _n334 = quiz(_rows334, head=("Where the password is", "Safe or unsafe?", "Check", "Why"))
_s4 = _n334 + 4
_g334 += [[None], [SP("Scan a connection string"), None, None, None, IN("DSN=shop;", span=8)],
          [SP("Scanner says"), None, None, None, CHK(f'=IF(OR(ISNUMBER(SEARCH("PWD=",@F{_s4})),ISNUMBER(SEARCH("Password=",@F{_s4}))),"✘ a password is stored inside the file","✔ no password in the file")')]]
I["3.3.4"] = [LV("Safe or unsafe? Where credentials should live", _g334, [
    ("Read each line. The class votes Safe or Unsafe in column F", "A tick or the right answer, and why"),
    (f"Read @F{_s4 + 1}", "✔ DSN=shop; has no password: SQLite has none, and the DSN holds no secrets"),
    (f"Type DSN=sales;UID=ada;PWD=Lagos123 in @F{_s4}", "✘ a password is stored inside the file: anyone with the workbook has it"),
    ("Data > Get Data > Data Source Settings", "Saved credentials live here, per user, not in the file"),
], reset=f"Reset: select @F2:@F{_n334} and press Delete; DSN=shop; in @F{_s4}", dv=[(f"@F2:@F{_n334}", ["Safe", "Unsafe"])],
    cf=_CHK(f"@H2:@H{_n334}") + _CHK(f"@F{_s4 + 1}"))]

# ---------------------------------------------------------------- 3.3.5 whole table or SQL?
_oo = B("3.3.9")
_sids = list(_S.store_id)
_g335 = [[SP("Orders in the database"), None, None, None, IN(30, "#,##0", span=2)],
         [SP("Stores"), None, None, None, IN(8, "int")],
         [SP("Import method"), None, None, None, IN("Whole table", span=2)],
         [None],
         [SP("Rows that come into Excel"), None, None, None, OUT('=IF(@F3="Whole table",@F1,@F2)', "#,##0", span=2, ans=30)],
         [SP("Columns"), None, None, None, OUT('=IF(@F3="Whole table",8,2)', "int", ans=8)],
         [SP("Cells"), None, None, None, OUT("=@F5*@F6", "#,##0", span=2, ans=240)],
         [SP("Fits on one sheet (1,048,576 rows)?"), None, None, None, CHK('=IF(@F5<=1048576,"✔ yes","✘ no: too many rows for a sheet")')],
         [None],
         [H("What SQL sends back: SELECT store_id, SUM(sales) AS total … GROUP BY store_id", span=12)],
         [H("store_id", span=2), None, H("total", span=2)]]
_a35 = len(_g335) + 1
_tot35 = _oo.groupby("store_id").sales.sum()
for sid in _sids:
    r = len(_g335) + 1
    _g335.append([C(sid, span=2), None, OUT(f"=SUMIFS(tOrdersOdbc[sales],tOrdersOdbc[store_id],@B{r})", "#,##0", span=2, ans=int(_tot35.get(sid, 0)))])
I["3.3.5"] = [LV("Whole table or SQL? Count what crosses the wire", _g335, [
    ("Read the counts", "Whole table: 30 rows × 8 columns = 240 cells"),
    ("Change @F3 to SQL", f"8 rows × 2 columns = 16 cells: the totals below, already added up by the database"),
    ("Set @F3 to Whole table. Change @F1 to 2000000", "✘ 2,000,000 rows will not fit on a sheet"),
    ("Change @F3 to SQL", "8 rows, whatever the size of the database: the work happens where the data is"),
    ("Ask: 'When would you still import the whole table?'", "When you need the detail: every order, to slice many ways in a PivotTable"),
], reset="Reset: 30 in @F1; 8 in @F2; Whole table in @F3", dv=[("@F3", ["Whole table", "SQL"])], cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 3.3.6 refresh: who is up to date?
_ins = 76000
_s07 = int(_oo.sales[_oo.store_id == "ST07"].sum())
_g336 = [[SP("INSERT of SM-1031 run in DB Browser?"), None, None, None, IN("No")],
         [SP("Data > Refresh All in Excel?"), None, None, None, IN("No")],
         [SP("Did the refresh fail (DB Browser locked the file)?"), None, None, None, IN("No")],
         [None],
         [H("", span=4), None, None, None, H("Database", span=2), None, H("Excel table", span=2)],
         [C("Rows in orders", span=4), None, None, None, OUT('=30+IF(@F1="Yes",1,0)', "int", span=2, ans=30), None,
          OUT('=IF(AND(@F2="Yes",@F3="No"),@F6,30)', "int", span=2, ans=30)],
         [C("Ogui (ST07) sales", span=4), None, None, None, OUT(f'=SUMIFS(tOrdersOdbc[sales],tOrdersOdbc[store_id],"ST07")+IF(@F1="Yes",{_ins},0)', "#,##0", span=2, ans=_s07), None,
          OUT(f'=IF(AND(@F2="Yes",@F3="No"),@F7,SUMIFS(tOrdersOdbc[sales],tOrdersOdbc[store_id],"ST07"))', "#,##0", span=2, ans=_s07)],
         [None],
         [SP("Status"), None, None, None, CHK('=IF(@H6=@F6,"✔ Excel matches the database",IF(@F3="Yes","✘ refresh failed: old numbers still showing","✘ stale: the database has "&@F6&" rows, Excel shows "&@H6))')]]
I["3.3.6"] = [LV("Refresh: who is up to date?", _g336, [
    ("Read the table", "Database and Excel both have 30 rows: ✔"),
    ("Change @F1 to Yes (the INSERT ran)", f"The database has 31 rows and Ogui ₦{_s07 + _ins:,}; Excel still shows 30: ✘ stale"),
    ("Change @F2 to Yes", "Refresh All pulls SM-1031 in: 31 rows, no re-import"),
    ("Change @F3 to Yes", "✘ refresh failed: Excel keeps the old numbers and looks normal. Always glance at the row count after a refresh"),
    ("Do the PRACTICAL above for real, then run its DELETE", "The same three states on the real connection"),
], reset="Reset: No in @F1:@F3", dv=[("@F1:@F3", ["Yes", "No"])], cf=_CHK("@F9"))]

# ---------------------------------------------------------------- 3.3.7 diagnose the message
_causes = ["32/64-bit mismatch", "Moved or renamed .db", "File locked by DB Browser", "Typo in a table or column name", "Wrong password"]
_rows337 = [("Data source name not found and no default driver specified", "32/64-bit mismatch", "Use the 64-bit ODBC tool and driver (3.3.2)"),
            ("unable to open database file", "Moved or renamed .db", "Edit the DSN path"),
            ("database is locked", "File locked by DB Browser", "Write Changes or close DB Browser"),
            ("no such table: order", "Typo in a table or column name", "The table is orders"),
            ("no such column: order_dte", "Typo in a table or column name", "Check Database Structure (3.2.4)"),
            ("Login failed for user 'ada'", "Wrong password", "Re-enter it in Data Source Settings (3.3.4)")]
_g337, _n337 = quiz(_rows337, head=("Error message", "Most likely cause", "Check", "Fix"))
I["3.3.7"] = [LV("Diagnose the message: cause and fix", _g337, [
    ("Read each message aloud. The class names the cause in column F", "A tick or the right cause, and the fix"),
    ("Ask: 'Which word in each message gives it away?'", "'driver' → bits; 'open' → path; 'locked' → DB Browser; 'no such' → spelling; 'Login' → password"),
    ("Ask: 'Why not reinstall everything?'", "Most fixes take one change: the path, the bits, or closing DB Browser"),
], reset=f"Reset: select @F2:@F{_n337} and press Delete", dv=[(f"@F2:@F{_n337}", _causes)], cf=_CHK(f"@H2:@H{_n337}"))]

# ---------------------------------------------------------------- 3.3.8 a CSV is a snapshot
_e0, _r0 = _dt3.date(2025, 3, 2), _dt3.date(2025, 3, 9)
_g338 = [[SP("Exported on"), None, None, None, IN(_e0, "date", span=2)],
         [SP("Report date"), None, None, None, IN(_r0, "date", span=2)],
         [SP("Orders added to the database since the export"), None, None, None, IN(4, "int")],
         [None],
         [SP("Name the file"), None, None, None, OUT('="orders_"&TEXT(@F1,"yyyy-mm-dd")&".csv"', span=4, ans="orders_2025-03-02.csv")],
         [SP("Days old on the report date"), None, None, None, OUT("=@F2-@F1", "int", ans=(_r0 - _e0).days)],
         [SP("Orders missing from the CSV"), None, None, None, OUT("=@F3", "int", ans=4)],
         [SP("Verdict"), None, None, None, CHK('=IF(AND(@F6<=1,@F3=0),"✔ fresh enough","✘ re-export before you report")')],
         [SP("With ODBC instead"), None, None, None, OUT('="Refresh All would bring in the "&@F3&" new order(s)"', span=6, ans="Refresh All would bring in the 4 new order(s)")]]
I["3.3.8"] = [LV("A CSV is a snapshot: how old is yours?", _g338, [
    ("Read the verdict", "7 days old and 4 orders missing: ✘ re-export before you report"),
    ("Change @F3 to 0 and @F2 to 3 Mar 2025", "✔ fresh enough: a day-old export with nothing new"),
    ("Change @F1 to 9 Mar 2025 and @F2 to 9 Mar 2025", "The file name changes to orders_2025-03-09.csv: the date in the name shows its age at a glance"),
    ("Ask: 'When is CSV the right route?'", "No driver allowed, a one-off analysis, or sending data to someone outside the network"),
], reset="Reset: 2 Mar 2025 in @F1; 9 Mar 2025 in @F2; 4 in @F3", cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 3.3.9 reconcile the imported table with the SQL result
_bs = B("3.3.9", 2)
_snm = dict(zip(_S.store, _S.store_id))
_sl = [s for s in _bs.store if s != "All"]
_g339 = [[SP("Store"), None, None, None, IN("Wuse", span=2)],
         [SP("store_id"), None, None, None, OUT(f"=INDEX({_arr(list(_snm.values()))},MATCH(@F1,{_arr(list(_snm))},0))", ans=_snm["Wuse"])],
         [SP("Count returned orders too?"), None, None, None, IN("Yes")],
         [None],
         [H("", span=2), None, H("Excel: live on tOrdersOdbc", span=2), None, H("SQL result (table above)", span=2), None, H("Match?")]]
_ret = '((tOrdersOdbc[returned]="No")+(@$F$3="Yes")>0)'
_rows9 = [("Orders", f"SUMPRODUCT((tOrdersOdbc[store_id]=@$F$2)*{_ret})", "Orders", "int"),
          ("Sales", f"SUMPRODUCT((tOrdersOdbc[store_id]=@$F$2)*{_ret}*tOrdersOdbc[sales])", "Sales", "#,##0"),
          ("Avg order", None, "Avg order", "#,##0")]
_w = _oo[_oo.store_id == _snm["Wuse"]]
_bw = _bs.set_index("store").loc["Wuse"]
for lab, f, col, fm in _rows9:
    r = len(_g339) + 1
    if f is None:
        f = f"ROUND(@D{r - 1}/@D{r - 2},0)"
    v = {"Orders": len(_w), "Sales": int(_w.sales.sum()), "Avg order": round(_w.sales.sum() / len(_w))}[lab]
    _g339.append([C(lab, span=2), None, OUT("=" + f, fm, span=2, ans=v), None,
                  OUT(f"=INDEX({{2:{col}:}},MATCH(@$F$1,{{2:store:}},0))", fm, span=2, ans=int(_bw[col])), None,
                  CHK(f'=IF(@D{r}=@F{r},"✔","✘ off by "&TEXT(ABS(@D{r}-@F{r}),"#,##0"))')])
_n9b = len(_g339)
_wr = _w[_w.returned == "No"]
_rs = _oo[_oo.returned == "Yes"].merge(_S, on="store_id")
I["3.3.9"] = [LV("Reconcile: does Excel agree with the SQL result?", _g339, [
    ("Read the three rows", f"Wuse: {len(_w)} orders, ₦{int(_w.sales.sum()):,}: Excel and SQL agree ✔"),
    ("Change @F3 to No", f"✘ Excel now shows {len(_wr)} orders, ₦{int(_wr.sales.sum()):,}: one Wuse order was returned. The SQL total counted it"),
    ("Change @F1 to Bodija", "✔ again: no Bodija order was returned, so both definitions agree"),
    ("Ask: 'Which stores would show ✘ with returns excluded?'", f"{', '.join(_rs.store)}: one return each"),
    ("Ask: 'Which number goes in the report?'", "Agree the definition first (with or without returns), then make SQL and Excel use the same one"),
], reset="Reset: Wuse in @F1; Yes in @F3", dv=[("@F1", _sl), ("@F3", ["Yes", "No"])], cf=_CHK(f"@H6:@H{_n9b}"))]


# ============================================================================================================== 3.4
_LO, _LC = _w3a.LO, _w3a.LC
_lk_ids = set(_LC.customer_id)
_okL = _LO[_LO.customer_id.isin(_lk_ids)]
_bad = _LO[~_LO.customer_id.isin(_lk_ids)]
_onlyR = _LC[~_LC.customer_id.isin(set(_LO.customer_id))]

# ---------------------------------------------------------------- 3.4.1 merge or append?
_rows341 = [("Add each order's customer name from the customer list", "Merge", "A new COLUMN, looked up by customer_id"),
            ("Stack the January, February and March sales files", "Append", "Same columns, more ROWS"),
            ("Bring each store's zone into the sales table", "Merge", "A lookup on store_id: like XLOOKUP"),
            ("Add the Abuja branch's orders under the Lagos orders", "Append", "Same layout, extra rows"),
            ("Add the product price next to each order line", "Merge", "One more column per row"),
            ("Combine 12 monthly CSV files from one folder", "Append", "From Folder appends them all")]
_g341, _n341 = quiz(_rows341, head=("The job", "Merge or Append?", "Check", "Why"))
_s1 = _n341 + 4
_g341 += [[None], [SP("Rows before: table A"), None, None, None, IN(30, "int"), None, SP("columns", 2), None, IN(8, "int")],
          [SP("Rows before: table B"), None, None, None, IN(12, "int"), None, SP("columns", 2), None, IN(4, "int")],
          [SP("Do"), None, None, None, IN("Merge", span=2)],
          [SP("Result: rows × columns"), None, None, None,
           OUT(f'=IF(@F{_s1 + 2}="Merge",@F{_s1}&" rows × "&(@J{_s1}+@J{_s1 + 1}-1)&" columns (one key column shared)",(@F{_s1}+@F{_s1 + 1})&" rows × "&@J{_s1}&" columns (if the columns match)")',
               span=8, ans="30 rows × 11 columns (one key column shared)")]]
I["3.4.1"] = [LV("Merge or Append? Columns or rows", _g341, [
    ("Read each job. The class says Merge or Append in column F", "A tick or the right answer, and why"),
    (f"Read @F{_s1 + 3}", "Merge 30 orders with 12 customers: still 30 rows, now 11 columns: merge makes the table WIDER"),
    (f"Change @F{_s1 + 2} to Append and @J{_s1 + 1} to 8", "42 rows × 8 columns: append makes the table LONGER"),
    ("Ask: 'Which Excel habit does each one replace?'", "Merge replaces XLOOKUP; Append replaces copy-paste underneath"),
], reset=f"Reset: select @F2:@F{_n341} and press Delete; 30, 8, 12, 4 in the size cells; Merge in @F{_s1 + 2}",
    dv=[(f"@F2:@F{_n341}", ["Merge", "Append"]), (f"@F{_s1 + 2}", ["Merge", "Append"])], cf=_CHK(f"@H2:@H{_n341}"))]

# ---------------------------------------------------------------- 3.4.2 inner join: predict, then prove
_ord_ids = list(_LO.order_id)
_kl = lambda t: f"INDEX({t}[customer_id],MATCH(@F4,{t}[order_id],0))"
_g342 = [[SP("Class guess: rows an Inner join returns"), None, None, None, IN(None, "int")],
         [SP("Rows Inner really returns"), None, None, None, OUT("=SUMPRODUCT(--(COUNTIF(tRight[customer_id],tLeft[customer_id])>0))", "int", ans=len(_okL))],
         [SP("Verdict"), None, None, None, CHK('=IF(@F1="","",IF(@F1=@F2,"✔ spot on","✘ it is "&@F2&": "&(12-@F2)&" orders have no matching customer"))')],
         [SP("Check one order"), None, None, None, IN(_bad.order_id.iloc[0], span=2)],
         [SP("Its customer_id"), None, None, None, OUT("=" + _kl("tLeft"), ans=_bad.customer_id.iloc[0])],
         [SP("Found in tRight?"), None, None, None,
          CHK(f'=IF(COUNTIF(tRight[customer_id],@F5)>0,"✔ kept: "&INDEX(tRight[name],MATCH(@F5,tRight[customer_id],0)),"✘ dropped: no customer "&@F5)')],
         [SP("Sales lost by the Inner join"), None, None, None, OUT("=SUM(tLeft[sales])-SUMPRODUCT((COUNTIF(tRight[customer_id],tLeft[customer_id])>0)*tLeft[sales])", "naira", span=2, ans=int(_bad.sales.sum()))]]
I["3.4.2"] = [LV("Inner join: predict the row count, then prove it", _g342, [
    ("Ask: 'tLeft has 12 orders. How many rows will Inner return?' Type the guess in @F1", f"✔ or ✘ it is {len(_okL)}"),
    (f"Read @F6 for {_bad.order_id.iloc[0]}", f"✘ dropped: no customer {_bad.customer_id.iloc[0]}"),
    (f"Change @F4 to {_bad.order_id.iloc[1]}, then to {_okL.order_id.iloc[0]}", f"{_bad.order_id.iloc[1]} is dropped too ({_bad.customer_id.iloc[1]}); {_okL.order_id.iloc[0]} is kept"),
    ("Read @F7", f"{ng(_bad.sales.sum())} silently vanishes: Inner never warns you"),
    ("Ask: 'When is Inner the right choice?'", "When rows without a match are genuinely not wanted, and you have checked how many there are"),
], reset=f"Reset: clear @F1; {_bad.order_id.iloc[0]} in @F4", dv=[("@F4", _ord_ids)], cf=_CHK("@F3") + _CHK("@F6"))]

# ---------------------------------------------------------------- 3.4.3 left outer: what fills the blanks?
_f3 = lambda col: f'IFERROR(INDEX(tRight2[{col}],MATCH({_kl("tLeft2").replace("@F4", "@F1")},tRight2[customer_id],0)),"null")'
_o3 = _LO.iloc[0]
_c3 = _LC.set_index("customer_id").loc[_o3.customer_id]
_g343 = [[SP("Order"), None, None, None, IN(_o3.order_id, span=2)],
         [None],
         [H("customer_id", span=2), None, H("name", span=3), None, None, H("city", span=2), None, H("segment", span=2)],
         [OUT("=" + _kl("tLeft2").replace("@F4", "@F1"), span=2, ans=_o3.customer_id), None, OUT("=" + _f3("name"), span=3, ans=_c3["name"]), None, None,
          OUT("=" + _f3("city"), span=2, ans=_c3.city), None, OUT("=" + _f3("segment"), span=2, ans=_c3.segment)],
         [None],
         [SP("Rows: Left Outer"), None, None, None, OUT("=COUNTA(tLeft2[order_id])", "int", ans=len(_LO))],
         [SP("Rows with null name"), None, None, None, OUT("=SUMPRODUCT(--(COUNTIF(tRight2[customer_id],tLeft2[customer_id])=0))", "int", ans=len(_bad))],
         [SP("Sales kept that Inner would drop"), None, None, None, OUT("=SUMPRODUCT((COUNTIF(tRight2[customer_id],tLeft2[customer_id])=0)*tLeft2[sales])", "naira", span=2, ans=int(_bad.sales.sum()))],
         [SP("Totals agree with tLeft2?"), None, None, None, CHK('=IF(SUM(tLeft2[sales])=SUMPRODUCT((COUNTIF(tRight2[customer_id],tLeft2[customer_id])>0)*tLeft2[sales])+@F8,"✔ every naira is still here","✘")')]]
I["3.4.3"] = [LV("Left Outer: every order stays; blanks show the gaps", _g343, [
    (f"Read row 4 for {_o3.order_id}", f"{_c3['name']}, {_c3.city}: a normal match"),
    (f"Change @F1 to {_bad.order_id.iloc[0]}", f"null, null, null: the order stays, but nothing matched {_bad.customer_id.iloc[0]}"),
    ("Read @F6:@F8", f"Still {len(_LO)} rows; {len(_bad)} have null names; {ng(_bad.sales.sum())} kept that Inner would lose"),
    ("Ask: 'Why do analysts default to Left Outer?'", "Totals still reconcile with the source, and the nulls point at the data to fix"),
], reset=f"Reset: {_o3.order_id} in @F1", dv=[("@F1", _ord_ids)], cf=_CHK("@F9"))]

# ---------------------------------------------------------------- 3.4.4 the join-kind switcher (all six kinds)
_kinds = ["Inner", "Left Outer", "Right Outer", "Full Outer", "Left Anti", "Right Anti"]
_inc = {"Inner": (1, 0, 0), "Left Outer": (1, 1, 0), "Right Outer": (1, 0, 1), "Full Outer": (1, 1, 1), "Left Anti": (0, 1, 0), "Right Anti": (0, 0, 1)}
_parts = [("Orders matched to a customer", "SUMPRODUCT(--(COUNTIF(tRight3[customer_id],tLeft3[customer_id])>0))", len(_okL)),
          ("Orders with no customer (left only)", "SUMPRODUCT(--(COUNTIF(tRight3[customer_id],tLeft3[customer_id])=0))", len(_bad)),
          ("Customers with no order (right only)", "SUMPRODUCT(--(COUNTIF(tLeft3[customer_id],tRight3[customer_id])=0))", len(_onlyR))]
_g344 = [[SP("Join Kind"), None, None, None, IN("Full Outer", span=2)],
         [None],
         [H("Piece", span=4), None, None, None, H("Rows", span=1), H("In this join?", span=2), None, H("Rows kept", span=5)]]
_a44 = len(_g344) + 1
for i, (lab, f, v) in enumerate(_parts):
    r = len(_g344) + 1
    flags = _arr(["Yes" if _inc[k][i] else "No" for k in _kinds])
    _g344.append([C(lab, span=4), None, None, None, OUT("=" + f, "int", ans=v), OUT(f"=INDEX({flags},MATCH(@$F$1,{_arr(_kinds)},0))", span=2, ans="Yes"), None,
                  BAR(f'=REPT("█",IF(@G{r}="Yes",@F{r},0))&" "&IF(@G{r}="Yes",@F{r},0)', span=5, ans="█" * v + f" {v}")])
_b44 = len(_g344)
_g344 += [[None], [SP("Rows the merge returns"), None, None, None, OUT(f'=SUMPRODUCT((@G{_a44}:@G{_b44}="Yes")*@F{_a44}:@F{_b44})', "int", ans=len(_okL) + len(_bad) + len(_onlyR))]]
_tot44 = {k: sum(p[2] for p, f in zip(_parts, _inc[k]) if f) for k in _kinds}
I["3.4.4"] = [LV("Join-kind switcher: which pieces does each join keep?", _g344, [
    ("Read the bars for Full Outer", f"All three pieces: {len(_okL)} + {len(_bad)} + {len(_onlyR)} = {_tot44['Full Outer']} rows"),
    ("Change @F1 to Inner, then Left Outer", f"{_tot44['Inner']} rows, then {_tot44['Left Outer']}: Left Outer adds the orders with no customer"),
    ("Change @F1 to Right Outer", f"{_tot44['Right Outer']} rows: the matched orders plus {', '.join(_onlyR.customer_id)}, customers who never ordered"),
    ("Change @F1 to Left Anti, then Right Anti", f"{_tot44['Left Anti']} and {_tot44['Right Anti']}: only the leftovers, the rows to investigate"),
    ("Ask: 'Which join answers: which customers have never ordered?'", "Right Anti (or Left Anti with the customer list first)"),
], reset="Reset: Full Outer in @F1", dv=[("@F1", _kinds)], cf=[(f"@G{_a44}:@G{_b44}", f'=@G{_a44}="Yes"', "good")])]

# ---------------------------------------------------------------- 3.4.5 left anti: fix the problem rows
_b1, _b2 = _bad.iloc[0], _bad.iloc[1]
_g345 = [[H("Problem order", span=2), None, H("Key now", span=2), None, H("Corrected key", span=2), None, H("Now matches?", span=6)]]
for i, b in enumerate((_b1, _b2)):
    r = len(_g345) + 1
    _g345.append([C(b.order_id, span=2), None, OUT(f'=INDEX(tLeft4[customer_id],MATCH(@B{r},tLeft4[order_id],0))', span=2, ans=b.customer_id), None, IN(None, span=2), None,
                  CHK(f'=IF(@F{r}="","…",IF(COUNTIF(tRight4[customer_id],@F{r})>0,"✔ "&INDEX(tRight4[name],MATCH(@F{r},tRight4[customer_id],0)),"✘ "&@F{r}&" is not in tRight4 either"))', ans="…")])
_g345 += [[None],
          [SP("Left Anti rows still left"), None, None, None, OUT('=2-COUNTIF(@H2:@H3,"✔*")', "int", ans=2)],
          [SP("Status"), None, None, None, CHK('=IF(@F5=0,"✔ clean: an Inner join would now keep every order","✘ "&@F5&" order(s) still have no customer")', ans="✘ 2 order(s) still have no customer")]]
I["3.4.5"] = [LV("Left Anti: list the problem rows, then fix them", _g345, [
    ("Read the two rows", f"The Left Anti result: {_b1.order_id} ({_b1.customer_id}) and {_b2.order_id} ({_b2.customer_id}) point at customers that do not exist"),
    (f"Ask the class to guess the typo. Type C009 in @F2", f"✔ {_LC.set_index('customer_id').loc['C009', 'name']}: one fixed, one still to go"),
    ("Type C777 in @F3", "✘ C777 is not in tRight4 either: a guess is not a fix"),
    ("Type C007 in @F3", "✔ clean: Left Anti returns 0 rows"),
    ("Ask: 'Where should the real fix happen?'", "In the source system, after checking with whoever entered the order. Anti joins find the rows; people confirm the fix"),
], reset="Reset: clear @F2:@F3", cf=_CHK("@H2:@H3") + _CHK("@F6"))]

# ---------------------------------------------------------------- 3.4.6 expand or aggregate?
_ag = _w3a.ORD.groupby("customer_id").sales.agg(["sum", "count"])
_cid6 = "C001"
_g346 = [[SP("Customer"), None, None, None, IN(_cid6, span=2)],
         [SP("After the merge"), None, None, None, IN("Expand", span=2)],
         [None],
         [SP("Orders this customer has"), None, None, None, OUT("=COUNTIF(tSales5[customer_id],@F1)", "int", ans=int(_ag.loc[_cid6, "count"]))],
         [SP("Rows this customer gets"), None, None, None, OUT('=IF(@F2="Expand",MAX(1,@F4),1)', "int", ans=int(_ag.loc[_cid6, "count"]))],
         [SP("Sum of sales"), None, None, None, OUT('=IF(@F4=0,"null",SUMIFS(tSales5[sales],tSales5[customer_id],@F1))', "naira", span=2, ans=int(_ag.loc[_cid6, "sum"]))],
         [None],
         [SP("Rows in the whole result"), None, None, None,
          OUT('=IF(@F2="Expand",SUMPRODUCT(COUNTIF(tSales5[customer_id],tRight5[customer_id])+(COUNTIF(tSales5[customer_id],tRight5[customer_id])=0)),COUNTA(tRight5[customer_id]))', "int",
              ans=len(_w3a.ORD) + len(_LC) - len(_ag))],
         [SP("Good for"), None, None, None, OUT('=IF(@F2="Expand","detail: every order, with the customer name repeated","a summary: one row and one number per customer")', span=8,
                                                ans="detail: every order, with the customer name repeated")]]
_nev = [c for c in _LC.customer_id if c not in _ag.index]
I["3.4.6"] = [LV("Expand or Aggregate? Count the rows", _g346, [
    ("Read the counts for C001 with Expand", f"{int(_ag.loc[_cid6, 'count'])} rows for C001 and {len(_w3a.ORD) + len(_nev)} rows in total: one per order, plus one null row for each of {', '.join(_nev)}"),
    ("Change @F2 to Aggregate", f"C001 collapses to 1 row (₦{int(_ag.loc[_cid6, 'sum']):,}); the whole result is {len(_LC)} rows, one per customer"),
    (f"Change @F1 to {_nev[0]}", "0 orders: Sum of sales shows null, as in the PRACTICAL above"),
    ("Ask: 'Which one feeds a PivotTable, which one a customer list?'", "Expand feeds a PivotTable (detail); Aggregate is already the summary"),
], reset=f"Reset: {_cid6} in @F1; Expand in @F2", dv=[("@F1", list(_LC.customer_id)), ("@F2", ["Expand", "Aggregate"])])]

# ---------------------------------------------------------------- 3.4.7 the duplicate-key simulator
_o7 = _w3a._o6
_dp = _w3a._dupe
_base_ids = sorted(set(_dp.customer_id))
_m7 = _o7[_o7.customer_id.isin(_base_ids)]
_g347 = [[SP("Customer with a duplicate row"), None, None, None, IN("C002", span=2)],
         [SP("Copies of that customer in the lookup"), None, None, None, IN(2, "int")],
         [None],
         [SP("Orders for that customer"), None, None, None, OUT("=COUNTIF({customer_id:},@F1)", "int", ans=int((_o7.customer_id == "C002").sum()))],
         [SP("Rows after the merge"), None, None, None, OUT(f"={len(_m7)}+(@F2-1)*@F4", "int", ans=len(_m7) + 1)],
         [SP("Total sales after the merge"), None, None, None, OUT(f"={int(_m7.sales.sum())}+(@F2-1)*SUMIFS({{sales:}},{{customer_id:}},@F1)", "naira", span=2,
                                                                   ans=int(_m7.sales.sum() + _o7.sales[_o7.customer_id == "C002"].sum()))],
         [SP("Overstated by"), None, None, None, OUT(f"=@F6-{int(_m7.sales.sum())}", "naira", span=2, ans=int(_o7.sales[_o7.customer_id == "C002"].sum()))],
         [SP("Check"), None, None, None, CHK('=IF(@F2=1,"✔ unique key: the total is right","✘ rows multiplied: "&TEXT(@F7,"#,##0")&" counted twice or more")')]]
_c1 = _o7[_o7.customer_id == "C001"]
I["3.4.7"] = [LV("Duplicate-key simulator: watch the total inflate", _g347, [
    ("Read the rows for C002 with 2 copies", f"{len(_m7) + 1} rows instead of {len(_m7)}; the total is overstated by ₦{int(_o7.sales[_o7.customer_id == 'C002'].sum()):,}: the PRACTICAL above, explained"),
    ("Change @F1 to C001", f"C001 has {len(_c1)} orders, so a duplicate C001 adds {len(_c1)} rows and ₦{int(_c1.sales.sum()):,}"),
    ("Change @F2 to 3", "Each extra copy multiplies again: this is how a report doubles without anyone noticing"),
    ("Change @F2 to 1", "✔ unique key: the fix is Remove Duplicates on customer_id in the lookup BEFORE the merge"),
    ("Ask: 'How do you catch it?'", "Compare row counts before and after any merge. A Left Outer join should never add rows"),
], reset="Reset: C002 in @F1; 2 in @F2", dv=[("@F1", _base_ids)], cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 3.4.8 append: break the headers
_cols8 = list(_w3a.JAN.columns)
_nJ, _nF = len(_w3a.JAN), len(_w3a.FEB)
_g348 = [[H("January header", span=3), None, None, H("February header (type here)", span=3), None, None, H("Lines up?", span=5)]]
for c in _cols8:
    r = len(_g348) + 1
    _g348.append([C(c, span=3), None, None, IN(c, span=3), None, None,
                  CHK(f'=IF(IFERROR(AND(FIND(@B{r},@E{r})=1,LEN(@B{r})=LEN(@E{r})),FALSE),"✔ same column","✘ a new column: blanks in "&@B{r}&" for February")')])
_z8 = len(_g348)
_g348 += [[None],
          [SP("Columns after Append"), None, None, None, OUT(f'={len(_cols8)}+COUNTIF(@H2:@H{_z8},"✘*")', "int", ans=len(_cols8))],
          [SP("Rows after Append"), None, None, None, OUT(f"=COUNTA(tJan[OrderID])+COUNTA(tFeb[OrderID])", "int", ans=_nJ + _nF)],
          [SP("Empty (null) cells created"), None, None, None, OUT(f'=COUNTIF(@H2:@H{_z8},"✘*")*{_nJ + _nF}', "int", ans=0)]]
I["3.4.8"] = [LV("Append: break the headers and watch the nulls", _g348, [
    ("Read the result", f"{len(_cols8)} matching headers: {_nJ + _nF} rows, {len(_cols8)} columns, no nulls"),
    ("Type Amount in @E6 (February calls Sales 'Amount')", f"6 columns and {_nJ + _nF} nulls: January's Amount is empty and February's Sales is empty"),
    ("Type sales (lower case) in @E6", "✘ still: Power Query matches headers exactly, case included"),
    ("Type Sales followed by a space in @E6", "✘ again: an invisible trailing space is enough"),
    ("Ask: 'How do you fix it?'", "Rename the column in the February query before appending, so both say Sales"),
], reset=f"Reset: retype {', '.join(_cols8)} in @E2:@E{_z8}", cf=_CHK(f"@H2:@H{_z8}"))]

# ---------------------------------------------------------------- 3.4.9 append three: pick the months
_q = [("Jan", "tQtr1", _w3a.JAN), ("Feb", "tQtr2", _w3a.FEB), ("Mar", "tQtr3", _w3a.MAR)]
_stores9 = _srt(pd.concat([t for _, _, t in _q]).Store)
_g349 = [[H("Month", span=2), None, H("Include?"), H("Rows", span=2), None, H("Sales", span=2), None, H("Store below", span=2)]]
for m, t, df in _q:
    r = len(_g349) + 1
    _g349.append([C(m, span=2), None, IN("Yes"), OUT(f'=IF(@D{r}="Yes",COUNTA({t}[OrderID]),0)', "int", span=2, ans=len(df)), None,
                  OUT(f'=IF(@D{r}="Yes",SUM({t}[Sales]),0)', "#,##0", span=2, ans=int(df.Sales.sum())), None,
                  OUT(f'=IF(@D{r}="Yes",SUMIFS({t}[Sales],{t}[Store],@$F$7),0)', "#,##0", span=2, ans=int(df.Sales[df.Store == "Wuse"].sum()))])
_g349 += [[C("Appended", span=2), None, None, OUT("=SUM(@E2:@E4)", "int", span=2, ans=len(_w3a._q1)), None, OUT("=SUM(@G2:@G4)", "#,##0", span=2, ans=int(_w3a._q1.Sales.sum())), None,
           OUT("=SUM(@I2:@I4)", "#,##0", span=2, ans=int(_w3a._q1.Sales[_w3a._q1.Store == "Wuse"].sum()))],
          [None],
          [SP("Store"), None, None, None, IN("Wuse", span=2)]]
_nofeb = _w3a._q1[~_w3a._q1.OrderID.isin(_w3a.FEB.OrderID)]
_g9 = _w3a._q1.groupby("Store").Sales.sum()
I["3.4.9"] = [LV("Append three: pick the months, check the totals", _g349, [
    ("Read the Appended row", f"{len(_w3a._q1)} rows, ₦{int(_w3a._q1.Sales.sum()):,}: the same as the PRACTICAL above"),
    ("Change Feb (@D3) to No", f"{len(_nofeb)} rows, ₦{int(_nofeb.Sales.sum()):,}: forgetting one file is easy, so always check the row count"),
    ("Set @D3 back to Yes. Change @F7 to Bodija", f"Bodija across the quarter: ₦{int(_g9['Bodija']):,}, most of it in February"),
    ("Ask: 'Next quarter there are 12 files. What then?'", "Get Data > From Folder: drop the files in one folder and Power Query appends them all on refresh"),
], reset="Reset: Yes in @D2:@D4; Wuse in @F7", dv=[("@D2:@D4", ["Yes", "No"]), ("@F7", _stores9)])]

# ---------------------------------------------------------------- 3.4.10 clean the keys: row by row
_d10 = _w3a._dirty
_g3410 = [[H("order_id", span=2), None, H("Key as typed", span=2), None, H("Power Query: raw", span=3), None, None, H("After Trim + Uppercase", span=4)]]
for k in range(1, len(_d10) + 1):
    r = len(_g3410) + 1
    raw = _d10.customer_id.iloc[k - 1]
    same = raw.strip().upper() == raw
    _g3410.append([C(_d10.order_id.iloc[k - 1], span=2), None, OUT(f'="["&{{customer_id@{k}}}&"]"', span=2, ans=f"[{raw}]"), None,
                   CHK(f'=IF(AND(IFERROR(AND(FIND(UPPER(TRIM({{customer_id@{k}}})),{{customer_id@{k}}})=1,LEN(TRIM({{customer_id@{k}}}))=LEN({{customer_id@{k}}})),FALSE),'
                       f'COUNTIF({{2:customer_id:}},{{customer_id@{k}}})>0),"✔ match","✘ no match")', ans="✔ match" if same else "✘ no match"),
                   None, None, CHK(f'=IF(COUNTIF({{2:customer_id:}},UPPER(TRIM({{customer_id@{k}}})))>0,"✔ "&UPPER(TRIM({{customer_id@{k}}})),"✘")', ans="✔ " + raw.strip().upper())])
_z10 = len(_g3410)
_exact = sum(k.strip().upper() == k and k in _lk_ids for k in _d10.customer_id)
_g3410 += [[C("Matched", span=2), None, None, None, OUT(f'=COUNTIF(@F2:@F{_z10},"✔*")&" / {len(_d10)}"', span=3, ans=f"{_exact} / {len(_d10)}"), None, None,
            OUT(f'=COUNTIF(@I2:@I{_z10},"✔*")&" / {len(_d10)}"', span=4, ans=f"{len(_d10)} / {len(_d10)}")],
           [None],
           [SP("Try your own key"), None, None, None, IN(" c003", span=2)],
           [SP("Cleaned"), None, None, None, OUT(f'="["&UPPER(TRIM(@F{_z10 + 3}))&"]"', span=2, ans="[C003]")],
           [SP("Excel XLOOKUP finds it?"), None, None, None, CHK(f'=IF(COUNTIF({{2:customer_id:}},@F{_z10 + 3})>0,"✔ (Excel ignores case)","✘ (the spaces stop Excel too)")', ans="✘ (the spaces stop Excel too)")]]
_spc = [k for k in _d10.customer_id if k != k.strip()]
I["3.4.10"] = [LV("Clean the keys: why 4 of 8 fail, and how Trim + Uppercase fixes them", _g3410, [
    ("Read the brackets in column D", f"The brackets reveal the hidden spaces: {', '.join('[' + k + ']' for k in _spc)}"),
    ("Read the two Matched counts", f"Raw keys: {_exact} / {len(_d10)}; after Trim + Uppercase: {len(_d10)} / {len(_d10)}"),
    (f"Read @F{_z10 + 5} for ' c003'", "✘: Excel ignores case, but the leading space still stops it"),
    (f"Type c003 (no space) in @F{_z10 + 3}", "✔ in Excel, yet Power Query would still say no: it is case-sensitive"),
    ("Ask: 'Where do you clean: one table or both?'", "Both keys, always: a dirty key on either side breaks the match"),
], reset=f"Reset: type a space then c003 in @F{_z10 + 3}", cf=_CHK(f"@F2:@F{_z10}") + _CHK(f"@I2:@I{_z10}") + _CHK(f"@F{_z10 + 5}"))]


# ============================================================================================================== 3.5
_F5, _D5 = B("3.5.1"), B("3.5.1", 2)
_m5 = _F5.merge(_D5, on="store_id")
_zs = _m5.groupby("zone").sales.sum()
_zones = list(_zs.index)
_tot5 = int(_F5.sales.sum())

# ---------------------------------------------------------------- 3.5.1 forget the relationship
_g351 = [[SP("Relationship fSales → dStore created?"), None, None, None, IN("Yes")],
         [None],
         [H("Rows: dStore[zone]", span=4), None, None, None, H("Sum of fSales[sales]", span=2), None, H("Looks right?", span=4)]]
_a51 = len(_g351) + 1
for z in _zones:
    r = len(_g351) + 1
    _g351.append([C(z, span=4), None, None, None,
                  OUT(f'=IF(@$F$1="Yes",SUMPRODUCT(SUMIFS(fSales[sales],fSales[store_id],dStore[store_id])*(dStore[zone]=@B{r})),SUM(fSales[sales]))', "#,##0", span=2, ans=int(_zs[z])), None,
                  CHK(f'=IF(@F{r}=SUM(fSales[sales]),"✘ every zone = the grand total","✔")', ans="✔")])
_b51 = len(_g351)
_g351 += [[C("Grand Total", span=4), None, None, None, OUT("=SUM(fSales[sales])", "#,##0", span=2, ans=_tot5)],
          [None],
          [SP("Excel's message"), None, None, None, OUT('=IF(@F1="Yes","(none: the PivotTable is correct)","Relationships between tables may be needed.")', span=8, ans="(none: the PivotTable is correct)")]]
I["3.5.1"] = [LV("Forget the relationship: what the PivotTable shows", _g351, [
    ("Read the zone totals", f"South-West ₦{int(_zs['South-West']):,} … they add up to the grand total ₦{_tot5:,}"),
    ("Change @F1 to No", f"✘ every zone shows ₦{_tot5:,}: without a relationship the model cannot tell which sales belong to which zone"),
    ("Ask: 'What does the yellow bar in the Field List say?'", "Relationships between tables may be needed: Excel's hint to link fSales to dStore"),
    ("Change @F1 to Yes", "✔ again: one relationship on store_id, and dStore can slice fSales"),
], reset="Reset: Yes in @F1", dv=[("@F1", ["Yes", "No"])], cf=_CHK(f"@H{_a51}:@H{_b51}"))]

# ---------------------------------------------------------------- 3.5.2 which column can be the 'one' side?
_cols2 = ["store_id", "store", "zone"]
_dc = lambda: f'CHOOSE(MATCH(@F1,{_arr(_cols2)},0),{{2:store_id:}},{{2:store:}},{{2:zone:}})'
_g352 = [[SP("Key column in the dimension (block 2)"), None, None, None, IN("store_id", span=2)],
         [SP("Matched to fact column"), None, None, None, C("store_id", span=2)],
         [None],
         [SP("Rows in the dimension"), None, None, None, OUT("=ROWS({2:store_id:})", "int", ans=len(_D5))],
         [SP("Rows whose value appears more than once"), None, None, None, OUT(f"=SUMPRODUCT(--(COUNTIF({_dc()},{_dc()})>1))", "int", ans=0)],
         [SP("Can it be the ONE side?"), None, None, None, CHK('=IF(@F5=0,"✔ unique: one row per value","✘ duplicates: Excel refuses the relationship")')],
         [SP("Fact rows that find a match"), None, None, None, OUT(f"=SUMPRODUCT(--(COUNTIF({_dc()},{{store_id:}})>0))", "int", ans=len(_F5))],
         [SP("Relationship"), None, None, None,
          OUT('=IF(@F5>0,"✘ none: the dimension column has duplicates",IF(@F7=0,"✘ none: the values never match ST01, ST02 …","✔ one-to-many: dStore["&@F1&"] (1) → fSales[store_id] (*)"))',
              span=8, ans="✔ one-to-many: dStore[store_id] (1) → fSales[store_id] (*)")],
         [SP("ST01 rows on the many side"), None, None, None, OUT('=COUNTIF({store_id:},"ST01")', "int", ans=int((_F5.store_id == "ST01").sum()))]]
_dz = int(_D5.zone.duplicated(keep=False).sum())
I["3.5.2"] = [LV("Which column can be the 'one' side?", _g352, [
    ("Read the result for store_id", f"8 rows, no duplicates, all {len(_F5)} fact rows match: ✔ one-to-many"),
    ("Change @F1 to zone", f"✘ {_dz} of 8 rows share a zone with another store: a zone cannot be the ONE side"),
    ("Change @F1 to store", "Unique, but ✘ no matches: names like Ikeja never equal ST01. The key must hold the same values on both sides"),
    ("Ask: 'Which way does the arrow point, and why?'", "From the one (dStore) to the many (fSales): one store, many sales"),
], reset="Reset: store_id in @F1", dv=[("@F1", _cols2)], cf=_CHK("@F6") + _CHK("@F8"))]

# ---------------------------------------------------------------- 3.5.3 fact or dimension?
_rows353 = [("sales (₦ per order)", "Fact", "A number you add up"),
            ("qty (units per order)", "Fact", "A number you add up"),
            ("store_id", "Both", "The key: in the fact to link, in the dimension as its unique ID"),
            ("store name (Ikeja, Lekki …)", "Dimension", "A description: store it once per store"),
            ("zone (South-West …)", "Dimension", "Used to slice, not to add"),
            ("order_date", "Fact", "When the event happened: it links to the Date table"),
            ("floor_sqm of the store", "Dimension", "Describes the store, not the sale"),
            ("product category", "Dimension", "Describes the product")]
_g353, _n353 = quiz(_rows353, head=("Column", "Fact, Dimension or Both?", "Check", "Why"))
_s3 = _n353 + 4
_g353 += [[None], [SP("Measure"), None, None, None, IN("sales", span=2), None, SP("for store", 2), None, IN("ST03")],
          [SP("Answer from fSales alone"), None, None, None, OUT(f'=IF(@F{_s3}="sales",SUMIFS(fSales[sales],fSales[store_id],@J{_s3}),SUMIFS(fSales[qty],fSales[store_id],@J{_s3}))', "#,##0", span=2,
                                                                 ans=int(_F5.sales[_F5.store_id == "ST03"].sum()))]]
I["3.5.3"] = [LV("Fact or Dimension? Sort the columns", _g353, [
    ("Read each column. The class says Fact, Dimension or Both in column F", "A tick or the right answer, and why"),
    ("Ask: 'What is one row of fSales?'", "One order: the grain. Every number in the row belongs to that one sale"),
    (f"Read @F{_s3 + 1}", f"Bodija (ST03) sales ₦{int(_F5.sales[_F5.store_id == 'ST03'].sum()):,}: keys and numbers are enough to add up"),
    (f"Change @F{_s3} to qty", f"{int(_F5.qty[_F5.store_id == 'ST03'].sum())} units: the same key, another measure"),
], reset=f"Reset: select @F2:@F{_n353} and press Delete; sales in @F{_s3}; ST03 in @J{_s3}",
    dv=[(f"@F2:@F{_n353}", ["Fact", "Dimension", "Both"]), (f"@F{_s3}", ["sales", "qty"]), (f"@J{_s3}", list(_D5.store_id))], cf=_CHK(f"@H2:@H{_n353}"))]

# ---------------------------------------------------------------- 3.5.4 slice the facts by any dimension
_mp = _F5.merge(_P, on="product_id")
_cs = _mp.groupby("category").sales.agg(["sum", "count"])
_g354 = [[H("Dimension", span=2), None, H("Attribute", span=2), None, H("Value (pick)", span=2), None, H("Orders", span=1), H("Sales", span=2), None, H("Share", span=2)],
         [C("dStore", span=2), None, C("zone", span=2), None, IN("South-West", span=2), None,
          OUT("=SUMPRODUCT(COUNTIF(fSales[store_id],{store_id:})*({zone:}=@F2))", "int", ans=int((_m5.zone == "South-West").sum())),
          OUT("=SUMPRODUCT(SUMIFS(fSales[sales],fSales[store_id],{store_id:})*({zone:}=@F2))", "#,##0", span=2, ans=int(_zs["South-West"])), None,
          OUT("=@I2/SUM(fSales[sales])", "pct", span=2, ans=float(_zs["South-West"] / _tot5))],
         [C("dProduct", span=2), None, C("category", span=2), None, IN("Electronics", span=2), None,
          OUT("=SUMPRODUCT(COUNTIF(fSales[product_id],{2:product_id:})*({2:category:}=@F3))", "int", ans=int(_cs.loc["Electronics", "count"])),
          OUT("=SUMPRODUCT(SUMIFS(fSales[sales],fSales[product_id],{2:product_id:})*({2:category:}=@F3))", "#,##0", span=2, ans=int(_cs.loc["Electronics", "sum"])), None,
          OUT("=@I3/SUM(fSales[sales])", "pct", span=2, ans=float(_cs.loc["Electronics", "sum"] / _tot5))],
         [None],
         [SP("Rows: dimension vs fact"), None, None, None, OUT('=ROWS({store_id:})&" stores, "&ROWS({2:product_id:})&" products vs "&COUNTA(fSales[order_id])&" orders"', span=8,
                                                             ans=f"{len(_D5)} stores, {len(_P)} products vs {len(_F5)} orders")]]
_bc = _cs.sort_values("sum")
I["3.5.4"] = [LV("Slice the facts by any dimension", _g354, [
    ("Read row 2", f"South-West: {int((_m5.zone == 'South-West').sum())} orders, {pc(_zs['South-West'] / _tot5)} of sales: the dimension adds the zone, the fact adds the money"),
    ("Change @F2 to North-West", f"{int((_m5.zone == 'North-West').sum())} order, ₦{int(_zs['North-West']):,}: the smallest zone"),
    ("Change @F3 to Groceries, then Fashion", f"₦{int(_cs.loc['Groceries', 'sum']):,}, then ₦{int(_cs.loc['Fashion', 'sum']):,}: a second dimension slicing the same fact table"),
    ("Read row 5", "Dimensions are short (8, 12 rows); the fact is long. That is the star shape"),
], reset="Reset: South-West in @F2; Electronics in @F3", dv=[("@F2", _zones), ("@F3", sorted(_cs.index))])]

# ---------------------------------------------------------------- 3.5.5 does the date table cover the facts?
import datetime as _dt5
_dmin, _dmax = min(_F5.order_date), max(_F5.order_date)
_need = (_dmax - _dt5.date(2025, 1, 1)).days + 1
_g355 = [[SP("Start"), None, None, None, IN(_dt5.date(2025, 1, 1), "date", span=2)],
         [SP("Days"), None, None, None, IN(14, "int")],
         [None],
         [SP("Last date in the table"), None, None, None, OUT("=@F1+@F2-1", "date", span=2, ans=_dt5.date(2025, 1, 14))],
         [SP("First / last order in fSales"), None, None, None, OUT("=MIN(fSales[order_date])", "date", span=2, ans=_dmin), None, OUT("=MAX(fSales[order_date])", "date", span=2, ans=_dmax)],
         [SP("Orders with no date row"), None, None, None, OUT('=COUNTIF(fSales[order_date],"<"&@F1)+COUNTIF(fSales[order_date],">"&@F4)', "int",
                                                             ans=int(sum(1 for d in _F5.order_date if d > _dt5.date(2025, 1, 14))))],
         [SP("Covers every order?"), None, None, None, CHK('=IF(@F6=0,"✔ yes: every order finds its day","✘ no: those orders show as (blank) by month")')],
         [SP("Days needed from this start"), None, None, None, OUT("=MAX(fSales[order_date])-@F1+1", "int", ans=_need)],
         [None],
         [H("Date", span=2), None, H("Year"), H("MonthNumber", span=2), None, H("Month"), H("Day", span=2)]]
_a55 = len(_g355) + 1
for k in range(4):
    r = len(_g355) + 1
    d = _dt5.date(2025, 1, 1) + _dt5.timedelta(days=k)
    _g355.append([OUT(f"=@$F$1+{k}", "date", span=2, ans=d), None, OUT(f"=YEAR(@B{r})", "gen", ans=d.year), OUT(f"=MONTH(@B{r})", "int", span=2, ans=d.month), None,
                  OUT(f'=TEXT(@B{r},"mmm")', ans=d.strftime("%b")), OUT(f'=TEXT(@B{r},"ddd")', span=2, ans=d.strftime("%a"))])
_late = int(sum(1 for d in _F5.order_date if d > _dt5.date(2025, 1, 14)))
I["3.5.5"] = [LV("Does the date table cover every order?", _g355, [
    ("Read the check", f"✘ 14 days stop at 14 Jan, but fSales runs to {_dmax:%d %b %Y}: {_late} orders have no date row"),
    (f"Ask: 'How many days do we need?' Read @F8, then type it in @F2", f"{_need}: ✔ every order finds its day"),
    ("Type 365 in @F2", "✔ still: a full year is the usual choice, and it leaves room for new orders"),
    ("Change @F1 to 1 Feb 2025", "✘ the January orders fall off the front: the table must start on or before the first order"),
], reset="Reset: 1 Jan 2025 in @F1; 14 in @F2", cf=_CHK("@F7"))]

# ---------------------------------------------------------------- 3.5.6 sort by column, and hide the keys
_mon = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
_alpha = sorted(_mon)
_g356 = [[SP("Sort Month by"), None, None, None, IN("Month (A→Z)", span=2)],
         [SP("Hide keys from client tools?"), None, None, None, IN("No")],
         [None],
         [H("Month", span=2), None, H("MonthNumber"), H("A→Z rank"), H("Position", span=2), None, H("The axis shows", span=2)]]
_a56 = len(_g356) + 1
for k, m in enumerate(_mon, 1):
    r = len(_g356) + 1
    _g356.append([C(m, span=2), None, C(k, "int"), OUT(f'=COUNTIF(@$B${_a56}:@$B${_a56 + 5},"<"&@B{r})+1', "int", ans=_alpha.index(m) + 1), C(k, "int", span=2), None,
                  OUT(f'=IF(@$F$1="MonthNumber",INDEX(@$B${_a56}:@$B${_a56 + 5},@F{r}),INDEX(@$B${_a56}:@$B${_a56 + 5},MATCH(@F{r},@$E${_a56}:@$E${_a56 + 5},0)))', span=2,
                      ans=_alpha[k - 1])])
_b56 = len(_g356)
_g356 += [[None],
          [SP("fSales fields in the Field List"), None, None, None,
           OUT('=IF(@F2="Yes","order_id, order_date, qty, sales","order_id, order_date, store_id, product_id, qty, sales")', span=8, ans="order_id, order_date, store_id, product_id, qty, sales")],
          [SP("Check"), None, None, None, CHK(f'=IF(AND(@F1="MonthNumber",@F2="Yes"),"✔ tidy model: months in order, no confusing keys","✘ "&IF(@F1="MonthNumber","","months out of order")&IF(AND(@F1<>"MonthNumber",@F2<>"Yes"),"; ","")&IF(@F2="Yes","","keys still visible"))')]]
I["3.5.6"] = [LV("Sort by Column and hide keys: tidy the model", _g356, [
    ("Read column H", f"{', '.join(_alpha)}: text sorts alphabetically, so April comes first"),
    ("Change @F1 to MonthNumber", "Jan, Feb, Mar, Apr, May, Jun: Sort by Column uses the number behind each name"),
    ("Change @F2 to Yes", "store_id and product_id disappear from fSales: users take store and product from the dimensions instead"),
    ("Ask: 'Why hide store_id in fSales?'", "Someone dragging fSales[store_id] gets a slicer that ignores the relationship; dStore[store] is the one to use"),
], reset="Reset: Month (A→Z) in @F1; No in @F2", dv=[("@F1", ["Month (A→Z)", "MonthNumber"]), ("@F2", ["Yes", "No"])], cf=_CHK(f"@F{_b56 + 3}"))]

# ---------------------------------------------------------------- 3.5.7 copies: VLOOKUP vs a relationship
_D7 = B("3.5.7", 2)
_m7b = B("3.5.7").merge(_D7, on="store_id")
_g357 = [[SP("Fact rows (orders)"), None, None, None, IN(30, "#,##0", span=2)],
         [SP("Dimension rows (stores)"), None, None, None, IN(8, "int")],
         [SP("Columns looked up (store, zone …)"), None, None, None, IN(2, "int")],
         [None],
         [H("", span=4), None, None, None, H("VLOOKUP columns", span=2), None, H("Relationship", span=2)],
         [C("Cells holding the descriptions", span=4), None, None, None, OUT("=@F1*@F3", "#,##0", span=2, ans=60), None, OUT("=@F2*@F3", "#,##0", span=2, ans=16)],
         [None],
         [SP("A zone is renamed"), None, None, None, IN("South-West", span=2)],
         [C("Cells to update", span=4), None, None, None, OUT("=SUMPRODUCT(COUNTIF({store_id:},{2:store_id:})*({2:zone:}=@F8))", "#,##0", span=2, ans=int((_m7b.zone == "South-West").sum())), None,
          OUT("=COUNTIF({2:zone:},@F8)", "int", span=2, ans=int((_D7.zone == "South-West").sum()))],
         [SP("Verdict"), None, None, None, OUT('="The relationship stores "&TEXT(@F6/@H6,"0")&"× fewer description cells"', span=8, ans=f"The relationship stores {round(60 / 16)}× fewer description cells")]]
I["3.5.7"] = [LV("Copies: VLOOKUP columns vs one relationship", _g357, [
    ("Read row 6", "VLOOKUP: 60 copied cells; relationship: 16 stored once"),
    ("Change @F1 to 1000000", "2,000,000 copied cells against still 16: VLOOKUP columns grow with the fact; the dimension does not"),
    ("Read row 9 for South-West", f"Rename the zone: {int((_m7b.zone == 'South-West').sum())} fact cells to fix with VLOOKUP values, or {int((_D7.zone == 'South-West').sum())} rows in dStore"),
    ("Change @F8 to North-West", "1 and 1: the gap is biggest for the busiest zones"),
], reset="Reset: 30 in @F1; 8 in @F2; 2 in @F3; South-West in @F8", dv=[("@F8", _zones)])]


# ============================================================================================================== 3.6A
_DM = B("3.6.3").copy()
_DM["y"] = pd.to_datetime(_DM.date).dt.year
_YRS = ["Both years", "2024", "2025"]
_ys = lambda c: f'IF({c}&""="2025",DATE(2025,1,1),DATE(2024,1,1))'
_ye = lambda c: f'IF({c}&""="2024",DATE(2024,12,31),DATE(2025,12,31))'
_yc = lambda c: f'tSalesDM[date],">="&{_ys(c)},tSalesDM[date],"<="&{_ye(c)}'
_dmy = lambda y: _DM if str(y) == "Both years" else _DM[_DM.y == int(y)]
_FLD = ["store", "zone", "category"]
_items = {f: sorted(_DM[f].unique()) for f in _FLD}
_icol = lambda c: f'CHOOSE(MATCH({c},{_arr(_FLD)},0),tSalesDM[store],tSalesDM[zone],tSalesDM[category])'
_item = lambda c, k: f'IFERROR(INDEX(CHOOSE(MATCH({c},{_arr(_FLD)},0),{_arr(_items["store"])},{_arr(_items["zone"])},{_arr(_items["category"])}),{k}),"")'
_TOT = int(_DM.sales.sum())

# ---------------------------------------------------------------- 3.6.1 which window?
_rows361 = [("Clean a messy column (trim, split, change type)", "Power Query", "Shaping data before it loads"),
            ("Link fSales to dStore on store_id", "Power Pivot", "Relationships live in the Data Model (Diagram View)"),
            ("Mark a Date table", "Power Pivot", "Design > Date Table > Mark as Date Table"),
            ("Drag zone to Rows and sales to Values", "PivotTable", "The report you look at"),
            ("Append January and February files", "Power Query", "Append Queries"),
            ("Hide a key column from the Field List", "Power Pivot", "Hide from Client Tools"),
            ("Show sales as % of Grand Total", "PivotTable", "Value Field Settings > Show Values As")]
_g361, _n361 = quiz(_rows361, head=("The job", "Which window?", "Check", "Why"))
I["3.6.1"] = [LV("Which window? Power Query, Power Pivot or PivotTable", _g361, [
    ("Read each job. The class names the window in column F", "A tick or the right window, and why"),
    ("Ask: 'Put the three in order, from raw file to report'", "Power Query (shape) → Power Pivot (model) → PivotTable (report)"),
    ("Ask: 'Which one stores the data?'", "The Data Model, which you open and manage in Power Pivot. Power Query only describes the steps"),
], reset=f"Reset: select @F2:@F{_n361} and press Delete", dv=[(f"@F2:@F{_n361}", ["Power Query", "Power Pivot", "PivotTable"])], cf=_CHK(f"@H2:@H{_n361}"))]

# ---------------------------------------------------------------- 3.6.2 will the tab appear?
_g362 = [[SP("Excel you are using"), None, None, None, IN("Windows desktop", span=3)],
         [SP("Ticked in COM Add-ins?"), None, None, None, IN("No")],
         [SP("Workbook already has a Data Model?"), None, None, None, IN("No")],
         [None],
         [SP("Power Pivot tab on the ribbon?"), None, None, None,
          CHK('=IF(@F1<>"Windows desktop","✘ not available: Power Pivot is Windows desktop only",IF(@F2="Yes","✔ yes","✘ not yet: tick it in COM Add-ins"))')],
         [SP("Can PivotTables still use the Data Model?"), None, None, None,
          CHK('=IF(@F1="Excel for the web",IF(@F3="Yes","✔ they open and refresh, but you cannot edit the model","✘ you cannot build one here"),"✔ yes: Insert > PivotTable > Add this data to the Data Model")')],
         [SP("Where to click"), None, None, None, OUT('=IF(@F1<>"Windows desktop","Open the file in Excel for Windows",IF(@F2="Yes","Power Pivot > Manage","File > Options > Add-ins > Manage: COM Add-ins > Go"))',
                                                     span=8, ans="File > Options > Add-ins > Manage: COM Add-ins > Go")]]
I["3.6.2"] = [LV("Will the Power Pivot tab appear?", _g362, [
    ("Read the result", "✘ not yet: it ships with Windows Excel but is switched off"),
    ("Change @F2 to Yes", "✔ yes: Power Pivot > Manage opens the model window"),
    ("Change @F1 to Excel for Mac", "✘ not available: the Mac has no Power Pivot window"),
    ("Change @F1 to Excel for the web and @F3 to Yes", "PivotTables built on a model still work, but the model cannot be edited"),
    ("Do it: File > Options > Add-ins > COM Add-ins > tick Microsoft Power Pivot for Excel", "A Power Pivot tab appears"),
], reset="Reset: Windows desktop in @F1; No in @F2:@F3", dv=[("@F1", ["Windows desktop", "Excel for Mac", "Excel for the web"]), ("@F2:@F3", ["Yes", "No"])], cf=_CHK("@F5:@F6"))]

# ---------------------------------------------------------------- 3.6.3 what came into the model?
_g363 = [[SP("Year"), None, None, None, IN("Both years", span=2)],
         [SP("Rows in the model"), None, None, None, OUT(f"=COUNTIFS({_yc('@F1')})", "int", ans=len(_DM))],
         [SP("Sales"), None, None, None, OUT(f"=SUMIFS(tSalesDM[sales],{_yc('@F1')})", "#,##0", span=2, ans=_TOT)],
         [SP("Agrees with the by-year table above?"), None, None, None,
          CHK(f'=IF(@F2=INDEX({{2:Orders:}},MATCH(IF(@F1="Both years","All",@F1&""),{{2:Year:}},0)),"✔ same rows","✘")', ans="✔ same rows")],
         [None],
         [SP("Source loaded as"), None, None, None, IN("Table", span=2)],
         [SP("Rows typed underneath later"), None, None, None, IN(0, "int")],
         [SP("Rows after Refresh"), None, None, None, OUT(f'=COUNTA(tSalesDM[order_id])+IF(@F6="Table",@F7,0)', "int", ans=len(_DM))],
         [SP("Check"), None, None, None, CHK('=IF(OR(@F6="Table",@F7=0),"✔ nothing missed","✘ "&@F7&" new rows never reach the model")')]]
_y24, _y25 = _dmy(2024), _dmy(2025)
I["3.6.3"] = [LV("What came into the model?", _g363, [
    ("Read the counts", f"{len(_DM)} rows, ₦{_TOT:,}: what Power Pivot will show after Add to Data Model"),
    ("Change @F1 to 2024, then 2025", f"{len(_y24)} and {len(_y25)} rows: they match the by-year table above"),
    ("Set @F1 to Both years. Change @F7 to 5", f"{len(_DM) + 5} rows: a Table grows, so new rows come in on Refresh"),
    ("Change @F6 to Fixed range", "✘ 5 new rows never reach the model: always load from a Table, never a fixed range"),
], reset="Reset: Both years in @F1; Table in @F6; 0 in @F7", dv=[("@F1", _YRS), ("@F6", ["Table", "Fixed range"])], cf=_CHK("@F4") + _CHK("@F9"))]

# ---------------------------------------------------------------- 3.6.4 a live PivotTable, with chart
_g364 = [[SP("Rows"), None, None, None, IN("zone", span=2)],
         [SP("Filter: year"), None, None, None, IN("Both years", span=2)],
         [None],
         [H("Row Labels", span=4), None, None, None, H("Sum of sales", span=2), None, H("% of total", span=2)]]
_a64 = len(_g364) + 1
_zv = _DM.groupby("zone").sales.sum()
for k in range(1, 9):
    r = len(_g364) + 1
    it = _items["zone"][k - 1] if k <= 5 else ""
    v = int(_zv[it]) if it else ""
    _g364.append([OUT("=" + _item("@$F$1", k), span=4, ans=it), None, None, None,
                  OUT(f'=IF(@B{r}="","",SUMIFS(tSalesDM[sales],{_icol("@$F$1")},@B{r},{_yc("@$F$2")}))', "#,##0", span=2, ans=v), None,
                  OUT(f'=IF(@B{r}="","",@F{r}/SUMIFS(tSalesDM[sales],{_yc("@$F$2")}))', "pct", span=2, ans=(v / _TOT if it else ""))])
_b64 = len(_g364)
_g364 += [[H("Grand Total", span=4), None, None, None, OUT(f"=SUM(@F{_a64}:@F{_b64})", "#,##0", span=2, ans=_TOT)],
          [SP("Ties back to the source?"), None, None, None, CHK(f'=IF(@F{_b64 + 1}=SUMIFS(tSalesDM[sales],{_yc("@F2")}),"✔ Grand Total = SUM of the source","✘")', ans="✔ Grand Total = SUM of the source")]]
_cs64 = _DM.groupby("category").sales.sum()
_st25 = _y25.groupby("store").sales.sum()
I["3.6.4"] = [LV("A live PivotTable: change the Rows field and the filter", _g364, [
    ("Read the zones", f"South-West ₦{int(_zv['South-West']):,}: {pc(_zv['South-West'] / _TOT)} of both years; the chart redraws from the green cells"),
    ("Change @F1 to category", f"4 rows: Electronics leads with ₦{int(_cs64['Electronics']):,}"),
    ("Change @F1 to store and @F2 to 2025", f"8 rows: {_st25.idxmax()} leads 2025 with ₦{int(_st25.max()):,}"),
    ("Ask: 'What did we just do, in PivotTable words?'", "Dragged a different field to Rows and set a Report Filter: the same as the Field List"),
    ("Do it for real: Insert > PivotTable > From Data Model > zone to Rows, sales to Values", "The same numbers"),
], reset="Reset: zone in @F1; Both years in @F2", dv=[("@F1", _FLD), ("@F2", _YRS)], cf=_CHK(f"@F{_b64 + 2}"),
    chart=dict(type="bar", cats=f"@B{_a64}:@B{_b64}", vals=[f"@F{_a64}:@F{_b64}"], title="Sum of sales", labels=False, y_fmt="#,##0", height=260))]

# ---------------------------------------------------------------- 3.6.5 follow the relationship
_f6, _d6 = B("3.6.5"), B("3.6.5", 2)
_g365 = [[SP("Pick a store (from dStore6)"), None, None, None, IN("Bodija", span=2)],
         [None],
         [SP("1. Its key in dStore6"), None, None, None, OUT("=INDEX(dStore6[store_id],MATCH(@F1,dStore6[store],0))", ans="ST03")],
         [SP("2. Its zone in dStore6"), None, None, None, OUT("=INDEX(dStore6[zone],MATCH(@F1,dStore6[store],0))", span=2, ans="South-West")],
         [SP("3. Rows with that key in fSales6"), None, None, None, OUT("=COUNTIF(fSales6[store_id],@F3)", "int", ans=int((_f6.store_id == "ST03").sum()))],
         [SP("4. Their sales"), None, None, None, OUT("=SUMIFS(fSales6[sales],fSales6[store_id],@F3)", "#,##0", span=2, ans=int(_f6.sales[_f6.store_id == "ST03"].sum()))],
         [None],
         [SP("Zone total (every store in that zone)"), None, None, None, OUT("=SUMPRODUCT(SUMIFS(fSales6[sales],fSales6[store_id],dStore6[store_id])*(dStore6[zone]=@F4))", "#,##0", span=2,
                                                                          ans=int(_f6.merge(_d6, on="store_id").query("zone == 'South-West'").sales.sum()))],
         [SP("The PivotTable path"), None, None, None, OUT('="dStore6["&"zone] = "&@F4&" → store_id "&@F3&" → "&@F5&" rows of fSales6"', span=8,
                                                           ans=f"dStore6[zone] = South-West → store_id ST03 → {int((_f6.store_id == 'ST03').sum())} rows of fSales6")]]
_fm = _f6.merge(_d6, on="store_id")
_sab = _fm[_fm.store == "Sabon Gari"]
I["3.6.5"] = [LV("Follow the relationship: from a dimension field to fact rows", _g365, [
    ("Read steps 1-4 for Bodija", f"ST03 → {int((_f6.store_id == 'ST03').sum())} rows → ₦{int(_f6.sales[_f6.store_id == 'ST03'].sum()):,}: what the model does for every Row label"),
    ("Change @F1 to Lekki", f"Same zone, so the zone total stays ₦{int(_fm.sales[_fm.zone == 'South-West'].sum()):,}"),
    ("Change @F1 to Sabon Gari", f"North-West: {len(_sab)} row, ₦{int(_sab.sales.sum()):,}: the matching line of the PivotTable in the PRACTICAL above"),
    ("Ask: 'Which table do Rows come from, and which do Values come from?'", "Rows from the dimension (dStore6), Values from the fact (fSales6): the relationship joins them"),
], reset="Reset: Bodija in @F1", dv=[("@F1", list(_d6.store))])]

# ---------------------------------------------------------------- 3.6.6 custom column builder (M and its Excel twin)
_fn = [("Date.Year", "year", 'YEAR(@F5)'), ("Date.Month", "month", 'MONTH(@F5)'), ("Date.MonthName", "month_name", 'TEXT(@F5,"mmmm")'),
       ("Date.QuarterOfYear", "quarter", 'ROUNDUP(MONTH(@F5)/3,0)'), ("Date.DayOfWeekName", "day_name", 'TEXT(@F5,"dddd")')]
_r6 = 1
_d0 = pd.Timestamp(_DM.date.iloc[_r6 - 1])
_g366 = [[SP("Function"), None, None, None, IN("Date.Year", span=3)],
         [SP("Row of tSalesDM"), None, None, None, IN(_r6, "int")],
         [None],
         [SP("New column name"), None, None, None, OUT(f"=INDEX({_arr([f[1] for f in _fn])},MATCH(@F1,{_arr([f[0] for f in _fn])},0))", ans="year")],
         [SP("That row's date"), None, None, None, OUT("=INDEX(tSalesDM[date],@F2)", "date", span=2, ans=_d0.date())],
         [SP("Power Query formula"), None, None, None, OUT('="= Table.AddColumn(Source, """&@F4&""", each "&@F1&"([date]))"', span=8, ans='= Table.AddColumn(Source, "year", each Date.Year([date]))')],
         [SP("Value in that row"), None, None, None, OUT("=CHOOSE(MATCH(@F1," + _arr([f[0] for f in _fn]) + ",0)," + ",".join(f[2] for f in _fn) + ")", "gen", span=2, ans=_d0.year)],
         [SP("Excel twin"), None, None, None, OUT("=CHOOSE(MATCH(@F1," + _arr([f[0] for f in _fn]) + ",0)," + ",".join(_x("=" + f[2].replace("@F5", "date")) for f in _fn) + ")", span=6, ans="=YEAR(date)")]]
_d80 = pd.Timestamp(_DM.date.iloc[79])
I["3.6.6"] = [LV("Custom Column builder: M formula and its Excel twin", _g366, [
    ("Read the formula for Date.Year", f"= Table.AddColumn(Source, \"year\", each Date.Year([date])): {_d0.year} for row 1"),
    ("Change @F1 to Date.MonthName, then Date.QuarterOfYear", f"{_d0:%B}, then {(_d0.month - 1) // 3 + 1}: one formula fills every row"),
    ("Change @F2 to 80 and @F1 to Date.Year", f"{_d80.year}: row 80 is past the first 64 rows of 2024"),
    ("Change @F1 to Date.DayOfWeekName", f"{_d80:%A}: useful for 'Which weekday sells most?'"),
    ("Ask: 'Why add it in Power Query, not as an Excel formula?'", "It is rebuilt on every refresh and lands in the model as a real column"),
], reset=f"Reset: Date.Year in @F1; {_r6} in @F2", dv=[("@F1", [f[0] for f in _fn])])]

# ---------------------------------------------------------------- 3.6.7 conditional column rule
_cc = ["returned", "category", "zone"]
_ccol = lambda: f'CHOOSE(MATCH(@F1,{_arr(_cc)},0),tSalesDM[returned],tSalesDM[category],tSalesDM[zone])'
_nret = int((_DM.returned == "Yes").sum())
_g367 = [[SP("If column"), None, None, None, IN("returned", span=2)],
         [SP("equals"), None, None, None, IN("Yes", span=2)],
         [SP("then"), None, None, None, IN("Not net", span=2)],
         [SP("else"), None, None, None, IN("Net", span=2)],
         [None],
         [SP("The M it writes"), None, None, None, OUT('="each if ["&@F1&"] = """&@F2&""" then """&@F3&""" else """&@F4&""""', span=8, ans='each if [returned] = "Yes" then "Not net" else "Net"')],
         [SP("Rows labelled 'then'"), None, None, None, OUT(f"=COUNTIF({_ccol()},@F2)", "int", ans=_nret)],
         [SP("Rows labelled 'else'"), None, None, None, OUT("=COUNTA(tSalesDM[order_id])-@F7", "int", ans=len(_DM) - _nret)],
         [SP("Check"), None, None, None, CHK('=IF(@F7=0,"✘ no row matches: check the spelling (Power Query is case-sensitive)","✔ "&@F7&" rows get "&@F3)')],
         [SP("Excel twin for row 13"), None, None, None, OUT(f'=IF(INDEX({_ccol()},13)=@F2,@F3,@F4)', span=2, ans="Not net" if _DM.returned.iloc[12] == "Yes" else "Net")]]
I["3.6.7"] = [LV("Conditional Column: write the rule, count the rows", _g367, [
    ("Read the M and the counts", f"each if [returned] = \"Yes\" then \"Not net\" else \"Net\": {_nret} Not net, {len(_DM) - _nret} Net"),
    ("Change @F2 to yes (lower case)", "Excel's COUNTIF still finds them, but Power Query would not: there, yes ≠ Yes. Type the exact value"),
    ("Change @F2 to No", "✘ the labels swap: the rule says what you mean only if the value is right"),
    (f"Set @F2 back to Yes. Change @F1 to category, @F2 to Electronics, @F3 to Big ticket, @F4 to Other", f"✔ {int((_DM.category == 'Electronics').sum())} rows get Big ticket"),
], reset="Reset: returned, Yes, Not net, Net in @F1:@F4", dv=[("@F1", _cc)], cf=_CHK("@F9"))]

# ---------------------------------------------------------------- 3.6.8 net, not net, or all?
_g368 = [[SP("Filter: returned"), None, None, None, IN("No (Net)", span=2)],
         [SP("Filter: year"), None, None, None, IN("Both years", span=2)],
         [None],
         [SP("Orders shown"), None, None, None, OUT(f'=IF(@F1="(All)",COUNTIFS({_yc("@F2")}),COUNTIFS(tSalesDM[returned],LEFT(@F1,FIND(" ",@F1&" ")-1),{_yc("@F2")}))', "int",
                                                   ans=len(_DM) - _nret)],
         [SP("Sum of sales"), None, None, None, OUT(f'=IF(@F1="(All)",SUMIFS(tSalesDM[sales],{_yc("@F2")}),SUMIFS(tSalesDM[sales],tSalesDM[returned],LEFT(@F1,FIND(" ",@F1&" ")-1),{_yc("@F2")}))',
                                                   "#,##0", span=2, ans=int(_DM.sales[_DM.returned == "No"].sum()))],
         [SP("Gross for the same year(s)"), None, None, None, OUT(f"=SUMIFS(tSalesDM[sales],{_yc('@F2')})", "#,##0", span=2, ans=_TOT)],
         [SP("Share of gross"), None, None, None, OUT("=@F5/@F6", "pct", ans=float(_DM.sales[_DM.returned == "No"].sum() / _TOT))],
         [SP("Label for the report"), None, None, None, OUT('=IF(@F1="(All)","Gross sales",IF(LEFT(@F1,2)="No","Net sales","Returned sales"))&", "&IF(@F2="Both years","2024 and 2025",@F2&"")', span=6,
                                                            ans="Net sales, 2024 and 2025")]]
_r25 = _y25[_y25.returned == "Yes"]
I["3.6.8"] = [LV("Net, returned or all? Filter the PivotTable", _g368, [
    ("Read the figures", f"Net sales ₦{int(_DM.sales[_DM.returned == 'No'].sum()):,}: the PRACTICAL above"),
    ("Change @F1 to Yes (Returned)", f"{_nret} orders, ₦{int(_DM.sales[_DM.returned == 'Yes'].sum()):,} sent back"),
    ("Change @F2 to 2025", f"{len(_r25)} returns in 2025 worth ₦{int(_r25.sales.sum()):,}"),
    ("Change @F1 to (All)", "Gross: Net + Returned. The label row says which one the report shows"),
    ("Ask: 'Which number goes to the CEO?'", "Agree first. Net is usual; whichever it is, the title must say so"),
], reset="Reset: No (Net) in @F1; Both years in @F2", dv=[("@F1", ["(All)", "No (Net)", "Yes (Returned)"]), ("@F2", _YRS)])]

# ---------------------------------------------------------------- 3.6.9 summarise by: who wins?
_fns9 = ["Sum", "Count", "Average", "Max"]
_g369 = [[SP("Summarise sales by"), None, None, None, IN("Sum", span=2)],
         [None],
         [H("store", span=4), None, None, None, H("Value", span=2), None, H("Rank", span=1)]]
_a69 = len(_g369) + 1
_st = _DM.groupby("store").sales
_sv = {"Sum": _st.sum(), "Count": _st.count(), "Average": _st.mean().round(0), "Max": _st.max()}
for s in _items["store"]:
    r = len(_g369) + 1
    _g369.append([C(s, span=4), None, None, None,
                  OUT(f'=CHOOSE(MATCH(@$F$1,{_arr(_fns9)},0),SUMIFS(tSalesDM[sales],tSalesDM[store],@B{r}),COUNTIFS(tSalesDM[store],@B{r}),'
                      f'ROUND(AVERAGEIFS(tSalesDM[sales],tSalesDM[store],@B{r}),0),MAXIFS(tSalesDM[sales],tSalesDM[store],@B{r}))', "#,##0", span=2, ans=int(_sv["Sum"][s])), None,
                  OUT(f"=RANK(@F{r},@$F${_a69}:@$F${_a69 + 7})", "int", ans=int(_sv["Sum"].rank(ascending=False, method="min")[s]))])
_b69 = len(_g369)
_g369 += [[None], [SP("Top store"), None, None, None, OUT(f'=INDEX(@B{_a69}:@B{_b69},MATCH(1,@H{_a69}:@H{_b69},0))&" ("&COUNTIF(@H{_a69}:@H{_b69},1)&" at rank 1)"', span=4,
                                                             ans=f"{_sv['Sum'].idxmax()} ({int((_sv['Sum'] == _sv['Sum'].max()).sum())} at rank 1)")]]
_w = {k: v.idxmax() for k, v in _sv.items()}
_mx = _sv["Max"]
I["3.6.9"] = [LV("Summarise Values By: the winner changes", _g369, [
    ("Read the Sum column", f"{_w['Sum']} leads with ₦{int(_sv['Sum'].max()):,}"),
    ("Change @F1 to Count", f"{_w['Count']} still leads on orders ({int(_sv['Count'].max())}): Count counts rows, not naira"),
    ("Change @F1 to Average", f"{_w['Average']} jumps to the top (₦{int(_sv['Average'].max()):,} per order); {_w['Sum']} drops"),
    ("Change @F1 to Max", f"{int((_mx == _mx.max()).sum())} stores tie at ₦{int(_mx.max()):,}: a single big order"),
    ("Ask: 'Which one shows the busiest store? The biggest-spending customers?'", "Count shows busy; Average shows big spenders. Pick the summary that answers the question"),
], reset="Reset: Sum in @F1", dv=[("@F1", _fns9)], cf=[(f"@H{_a69}:@H{_b69}", f"=@H{_a69}=1", "good")])]

# ---------------------------------------------------------------- 3.6.10 distinct count: guess, then reveal
_dc10 = lambda c: (f'SUMPRODUCT(((tSalesDM[date]>={_ys(c)})*(tSalesDM[date]<={_ye(c)}))/(COUNTIFS(tSalesDM[customer_id],tSalesDM[customer_id],{_yc(c)})'
                   f'+((tSalesDM[date]<{_ys(c)})+(tSalesDM[date]>{_ye(c)})>0)))')
_g3610 = [[SP("Year"), None, None, None, IN("2025", span=2)],
          [SP("Class guess: distinct customers"), None, None, None, IN(None, "int")],
          [None],
          [SP("Count of customer_id (rows)"), None, None, None, OUT(f"=COUNTIFS({_yc('@F1')})", "int", ans=len(_y25))],
          [SP("Distinct Count of customer_id"), None, None, None, OUT("=" + _dc10("@F1"), "int", ans=int(_y25.customer_id.nunique()))],
          [SP("Verdict"), None, None, None, CHK('=IF(@F2="","",IF(@F2=@F5,"✔ spot on","✘ it is "&@F5))', ans="")],
          [SP("Orders per customer"), None, None, None, OUT("=@F4/@F5", "dec1", ans=len(_y25) / _y25.customer_id.nunique())],
          [None],
          [SP("Check one customer"), None, None, None, IN("C014", span=2)],
          [SP("Their orders that year"), None, None, None, OUT(f"=COUNTIFS(tSalesDM[customer_id],@F9,{_yc('@F1')})", "int", ans=int((_y25.customer_id == "C014").sum()))],
          [SP("Counted by Distinct Count as"), None, None, None, OUT('=IF(@F10>0,1,0)', "int", ans=1)]]
_n24, _n25, _nall = _y24.customer_id.nunique(), _y25.customer_id.nunique(), _DM.customer_id.nunique()
I["3.6.10"] = [LV("Distinct Count: guess, then reveal", _g3610, [
    ("Ask: '80 orders in 2025. How many different customers?' Type the guess in @F2", f"✔ or ✘ it is {_n25}"),
    ("Read @F7", f"{len(_y25) / _n25:.1f} orders per customer: Count would have said 80 'customers'"),
    (f"Read @F10 for C014", f"C014 ordered {int((_y25.customer_id == 'C014').sum())} times in 2025 but counts once"),
    ("Change @F1 to 2024, then Both years", f"{_n24}, then {_nall}, not {_n24} + {_n25} = {_n24 + _n25}: many customers bought in both years"),
    ("Ask: 'Why does Distinct Count need the Data Model box?'", "A normal PivotTable has no Distinct Count; ticking 'Add this data to the Data Model' adds it"),
], reset="Reset: 2025 in @F1; clear @F2; C014 in @F9", dv=[("@F1", _YRS), ("@F9", sorted(_DM.customer_id.unique()))], cf=_CHK("@F6"))]

# ---------------------------------------------------------------- 3.6.11 % of grand total, with a pie
_g3611 = [[SP("Year"), None, None, None, IN("2025", span=2)],
          [SP("Show Values As"), None, None, None, IN("% of Grand Total", span=3)],
          [None],
          [H("zone", span=4), None, None, None, H("Sales", span=2), None, H("Shown", span=2), None, H("", span=4)]]
_a611 = len(_g3611) + 1
_z25 = _y25.groupby("zone").sales.sum()
for z in _items["zone"]:
    r = len(_g3611) + 1
    _g3611.append([C(z, span=4), None, None, None, OUT(f"=SUMIFS(tSalesDM[sales],tSalesDM[zone],@B{r},{_yc('@$F$1')})", "#,##0", span=2, ans=int(_z25[z])), None,
                   OUT(f'=IF(@$F$2="No Calculation",TEXT(@F{r},"#,##0"),TEXT(@F{r}/SUMIFS(tSalesDM[sales],{_yc("@$F$1")}),"0.0%"))', span=2, ans=f"{_z25[z] / _z25.sum():.1%}"), None,
                   BAR(f'=REPT("█",ROUND(40*@F{r}/SUMIFS(tSalesDM[sales],{_yc("@$F$1")}),0))', span=4, ans="█" * round(40 * _z25[z] / _z25.sum()))])
_b611 = len(_g3611)
_g3611 += [[C("Grand Total", span=4), None, None, None, OUT(f"=SUM(@F{_a611}:@F{_b611})", "#,##0", span=2, ans=int(_z25.sum())), None,
            OUT(f'=IF(@F2="No Calculation",TEXT(@F{_b611 + 1},"#,##0"),"100.0%")', span=2, ans="100.0%")]]
_z24 = _y24.groupby("zone").sales.sum()
I["3.6.11"] = [LV("% of Grand Total: each zone's share of the year", _g3611, [
    ("Read 2025", f"South-West {_z25['South-West'] / _z25.sum():.1%}: more than half of 2025, the PRACTICAL above"),
    ("Change @F1 to 2024", f"South-South was {_z24['South-South'] / _z24.sum():.1%} in 2024 against {_z25['South-South'] / _z25.sum():.1%} in 2025: the share fell"),
    ("Change @F2 to No Calculation", "Back to naira: the same field, two ways to show it"),
    ("Ask: 'South-South fell from 2024 to 2025: did its sales fall too?'", f"Yes, in naira too: ₦{int(_z24['South-South']):,} → ₦{int(_z25['South-South']):,}. A share can also fall while sales rise, so check both"),
], reset="Reset: 2025 in @F1; % of Grand Total in @F2", dv=[("@F1", _YRS), ("@F2", ["% of Grand Total", "No Calculation"])],
    chart=dict(type="pie", cats=f"@B{_a611}:@B{_b611}", vals=[f"@F{_a611}:@F{_b611}"], title="Share of sales by zone", labels="pct", height=260))]

# ---------------------------------------------------------------- 3.6.12 ratios beside the PivotTable
_p12 = B("3.6.12")
_p12["aov"] = (_p12.Sales / _p12.Orders).round(0)
_avg12 = round(_p12.Sales.sum() / _p12.Orders.sum())
_g3612 = [[SP("Store"), None, None, None, IN("Bodija", span=2)],
          [None],
          [SP("Sales"), None, None, None, OUT("=INDEX({Sales:},MATCH(@F1,{Store:},0))", "#,##0", span=2, ans=int(_p12.set_index("Store").loc["Bodija", "Sales"]))],
          [SP("Orders"), None, None, None, OUT("=INDEX({Orders:},MATCH(@F1,{Store:},0))", "int", ans=int(_p12.set_index("Store").loc["Bodija", "Orders"]))],
          [SP("Average order value"), None, None, None, OUT("=ROUND(@F3/@F4,0)", "#,##0", span=2, ans=int(_p12.set_index("Store").loc["Bodija", "aov"]))],
          [SP("Share of 2025 sales"), None, None, None, OUT("=@F3/SUM({Sales:})", "pct", ans=float(_p12.set_index("Store").loc["Bodija", "Sales"] / _p12.Sales.sum()))],
          [SP("Chain average order value"), None, None, None, OUT("=ROUND(SUM({Sales:})/SUM({Orders:}),0)", "#,##0", span=2, ans=_avg12)],
          [SP("Above the chain average?"), None, None, None, CHK('=IF(@F5>=@F7,"✔ above: bigger baskets than average","✘ below: smaller baskets than average")')],
          [SP("Wrong way: average of the 8 AOVs"), None, None, None,
           OUT("=ROUND(SUMPRODUCT({Sales:}/{Orders:})/ROWS({Store:}),0)", "#,##0", span=2, ans=int(round((_p12.Sales / _p12.Orders).mean())))]]
_lo12 = _p12.sort_values("aov").iloc[0]
I["3.6.12"] = [LV("Ratios beside the PivotTable: AOV and share", _g3612, [
    ("Read Bodija", f"AOV ₦{int(_p12.set_index('Store').loc['Bodija', 'aov']):,}, {pc(_p12.set_index('Store').loc['Bodija', 'Sales'] / _p12.Sales.sum(), 1)} of 2025 sales: ✔ above the chain's ₦{_avg12:,}"),
    (f"Change @F1 to {_lo12.Store}", f"✘ below: ₦{int(_lo12.aov):,} per order, the smallest baskets"),
    ("Compare @F7 and @F9", f"₦{_avg12:,} vs ₦{int(round((_p12.Sales / _p12.Orders).mean())):,}: averaging the eight AOVs gives every store equal weight. Divide the totals instead"),
    ("Ask: 'Why not type the ratio into the PivotTable itself?'", "Cells inside a PivotTable are overwritten on refresh; ratios belong beside it (or in a measure)"),
], reset="Reset: Bodija in @F1", dv=[("@F1", list(_p12.Store))], cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 3.6.13 bands: move the cut-offs
_cut1, _cut2 = 50000, 200000
_bnd = lambda a, b: (int((_DM.sales < a).sum()), int(((_DM.sales >= a) & (_DM.sales < b)).sum()), int((_DM.sales >= b).sum()))
_g3613 = [[SP("Small if under"), None, None, None, IN(_cut1, "#,##0", span=2)],
          [SP("Medium if under"), None, None, None, IN(_cut2, "#,##0", span=2)],
          [None],
          [H("Band", span=2), None, H("Orders", span=2), None, H("Sales", span=2), None, H("", span=5)]]
_b0 = _bnd(_cut1, _cut2)
_bf = ['COUNTIFS(tSalesDM[sales],"<"&@$F$1)', 'COUNTIFS(tSalesDM[sales],">="&@$F$1,tSalesDM[sales],"<"&@$F$2)', 'COUNTIFS(tSalesDM[sales],">="&@$F$2)']
_bs = ['SUMIFS(tSalesDM[sales],tSalesDM[sales],"<"&@$F$1)', 'SUMIFS(tSalesDM[sales],tSalesDM[sales],">="&@$F$1,tSalesDM[sales],"<"&@$F$2)', 'SUMIFS(tSalesDM[sales],tSalesDM[sales],">="&@$F$2)']
_ssum = [int(_DM.sales[_DM.sales < _cut1].sum()), int(_DM.sales[(_DM.sales >= _cut1) & (_DM.sales < _cut2)].sum()), int(_DM.sales[_DM.sales >= _cut2].sum())]
for i, b in enumerate(["Small", "Medium", "Large"]):
    r = len(_g3613) + 1
    _g3613.append([C(b, span=2), None, OUT("=" + _bf[i], "int", span=2, ans=_b0[i]), None, OUT("=" + _bs[i], "#,##0", span=2, ans=_ssum[i]), None,
                   BAR(f'=REPT("█",ROUND(@D{r}/2,0))&" "&@D{r}', span=5, ans="█" * int(_b0[i] / 2 + 0.5) + f" {_b0[i]}")])
_g3613 += [[C("Total", span=2), None, OUT("=SUM(@D5:@D7)", "int", span=2, ans=len(_DM)), None, OUT("=SUM(@F5:@F7)", "#,##0", span=2, ans=_TOT), None,
            CHK(f'=IF(AND(@D8=COUNTA(tSalesDM[order_id]),@F1<@F2),"✔ every order in exactly one band","✘ check the cut-offs: Small must be below Medium")')],
           [None],
           [SP("Test an amount"), None, None, None, IN(200000, "#,##0", span=2)],
           [SP("Band"), None, None, None, OUT('=IFS(@F10<@F1,"Small",@F10<@F2,"Medium",TRUE,"Large")', ans="Large")]]
_b2 = _bnd(100000, 500000)
I["3.6.13"] = [LV("Bands: move the cut-offs, watch the counts", _g3613, [
    ("Read the bands", f"Small {_b0[0]}, Medium {_b0[1]}, Large {_b0[2]}: the PRACTICAL above"),
    ("Read @F11 for exactly ₦200,000", "Large: 'under 200,000' means 200,000 itself goes up a band. Say 'under', not 'up to'"),
    ("Change @F1 to 100000 and @F2 to 500000", f"Small {_b2[0]}, Medium {_b2[1]}, Large {_b2[2]}: the same orders, a different story"),
    ("Change @F1 to 600000", "✘ check the cut-offs: Small must be below Medium, or the Medium band is empty"),
    ("Ask: 'Which band brings in most of the money?'", f"Large: {_b0[2]} orders but ₦{_ssum[2]:,} of ₦{_TOT:,}"),
], reset=f"Reset: {_cut1:,} in @F1; {_cut2:,} in @F2; 200,000 in @F10", cf=_CHK("@H8"))]

# ---------------------------------------------------------------- 3.6.14 group by: before and after
_ag14 = ["Sum", "Count Rows", "Average"]
_g3614 = [[SP("Group by"), None, None, None, IN("store", span=2)],
          [SP("New column"), None, None, None, IN("Sum", span=2)],
          [None],
          [H("Group", span=4), None, None, None, H("Value", span=2)]]
_a614 = len(_g3614) + 1
for k in range(1, 9):
    r = len(_g3614) + 1
    it = _items["store"][k - 1]
    _g3614.append([OUT("=" + _item("@$F$1", k), span=4, ans=it), None, None, None,
                   OUT(f'=IF(@B{r}="","",CHOOSE(MATCH(@$F$2,{_arr(_ag14)},0),SUMIFS(tSalesDM[sales],{_icol("@$F$1")},@B{r}),COUNTIFS({_icol("@$F$1")},@B{r}),'
                       f'ROUND(AVERAGEIFS(tSalesDM[sales],{_icol("@$F$1")},@B{r}),0)))', "#,##0", span=2, ans=int(_sv["Sum"][it]))])
_b614 = len(_g3614)
_g3614 += [[None],
           [SP("Rows: before → after"), None, None, None, OUT(f'=COUNTA(tSalesDM[order_id])&" → "&COUNTIF(@B{_a614}:@B{_b614},"?*")', span=3, ans=f"{len(_DM)} → 8")],
           [SP("Add up the Value column"), None, None, None, OUT(f"=SUM(@F{_a614}:@F{_b614})", "#,##0", span=2, ans=_TOT)],
           [SP("Same as the source?"), None, None, None,
            CHK(f'=IF(@F{_b614 + 3}=CHOOSE(MATCH(@F2,{_arr(_ag14)},0),SUM(tSalesDM[sales]),COUNTA(tSalesDM[order_id]),-1),"✔ nothing lost in the summary","✘ adding averages gives nonsense: use the overall average, "&TEXT(AVERAGE(tSalesDM[sales]),"#,##0"))')]]
I["3.6.14"] = [LV("Group By: 144 rows in, one row per group out", _g3614, [
    ("Read the result", f"{len(_DM)} → 8 rows; the sums add back to ₦{_TOT:,}: ✔ nothing lost"),
    ("Change @F1 to zone, then category", "5 rows, then 4: one row per distinct value of the Group by column"),
    ("Change @F2 to Count Rows", f"The counts add back to {len(_DM)} ✔"),
    ("Change @F2 to Average", f"✘ adding averages gives nonsense: the overall average is ₦{round(_DM.sales.mean()):,}"),
    ("Ask: 'Group By in Power Query, or a PivotTable?'", "Group By when the summary IS the table you need (smaller model); a PivotTable when people will slice the detail"),
], reset="Reset: store in @F1; Sum in @F2", dv=[("@F1", _FLD), ("@F2", _ag14)], cf=_CHK(f"@F{_b614 + 4}"))]


# ============================================================================================================== 3.6B
_MON6 = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
_DM["m"] = pd.to_datetime(_DM.date).dt.month
_mt = _DM.pivot_table(index="m", columns="y", values="sales", aggfunc="sum")
_mc = _DM.pivot_table(index="m", columns="y", values="sales", aggfunc="count")
_msum = lambda y, m, extra="": f'SUMIFS(tSalesDM[sales],tSalesDM[date],">="&DATE({y},{m},1),tSalesDM[date],"<"&DATE({y},{m}+1,1){extra})'
_mcnt = lambda y, m: f'COUNTIFS(tSalesDM[date],">="&DATE({y},{m},1),tSalesDM[date],"<"&DATE({y},{m}+1,1))'

# ---------------------------------------------------------------- 3.6.15 year × month, live
_g3615 = [[SP("Values"), None, None, None, IN("Sales", span=2)],
          [None],
          [H("Month", span=2), None, H("2024", span=2), None, H("2025", span=2), None, H("Change", span=2)]]
_a615 = len(_g3615) + 1
for m in range(1, 7):
    r = len(_g3615) + 1
    _g3615.append([C(_MON6[m - 1], span=2), None,
                   OUT(f'=IF(@$F$1="Sales",{_msum(2024, m)},{_mcnt(2024, m)})', "#,##0", span=2, ans=int(_mt.loc[m, 2024])), None,
                   OUT(f'=IF(@$F$1="Sales",{_msum(2025, m)},{_mcnt(2025, m)})', "#,##0", span=2, ans=int(_mt.loc[m, 2025])), None,
                   OUT(f"=@F{r}/@D{r}-1", "pct", span=2, ans=float(_mt.loc[m, 2025] / _mt.loc[m, 2024] - 1))])
_b615 = len(_g3615)
_g3615 += [[H("Total", span=2), None, OUT(f"=SUM(@D{_a615}:@D{_b615})", "#,##0", span=2, ans=int(_mt[2024].sum())), None,
            OUT(f"=SUM(@F{_a615}:@F{_b615})", "#,##0", span=2, ans=int(_mt[2025].sum())), None, OUT(f"=@F{_b615 + 1}/@D{_b615 + 1}-1", "pct", span=2, ans=float(_mt[2025].sum() / _mt[2024].sum() - 1))]]
_best = (_mt[2025] / _mt[2024] - 1)
_cbest = (_mc[2025] / _mc[2024] - 1)
I["3.6.15"] = [LV("Year × Month: two years side by side", _g3615, [
    ("Read Jan", f"₦{int(_mt.loc[1, 2024]):,} (2024) vs ₦{int(_mt.loc[1, 2025]):,} (2025): the PRACTICAL above. The chart shows both years per month"),
    ("Ask: 'Which month grew most?' Then read column H", f"{_MON6[_best.idxmax() - 1]}: {_best.max():+.0%}"),
    ("Change @F1 to Orders", f"Counts instead of naira: {_MON6[_cbest.idxmax() - 1]} has the biggest jump in orders ({_cbest.max():+.0%})"),
    ("Ask: 'Why Year in Columns and Month in Rows, not the other way?'", "Six months read down, two years compare across: the eye compares neighbours"),
], reset="Reset: Sales in @F1", dv=[("@F1", ["Sales", "Orders"])], cf=[(f"@H{_a615}:@H{_b615 + 1}", f"=@H{_a615}<0", "bad")],
    chart=dict(type="column", cats=f"@B{_a615}:@B{_b615}", vals=[f"@D{_a615}:@D{_b615}", f"@F{_a615}:@F{_b615}"], names=["2024", "2025"], title="2024 vs 2025 by month",
               y_fmt="#,##0", legend=True, height=260))]

# ---------------------------------------------------------------- 3.6.16 YTD: run it to any month
_ytd = _mt.cumsum()
_g3616 = [[SP("Year to date up to"), None, None, None, IN("Mar", span=2)],
          [None],
          [H("Month", span=2), None, H("2024 YTD", span=2), None, H("2025 YTD", span=2), None, H("In the YTD?", span=2)]]
_a616 = len(_g3616) + 1
for m in range(1, 7):
    r = len(_g3616) + 1
    _g3616.append([C(_MON6[m - 1], span=2), None,
                   OUT(f'=SUMIFS(tSalesDM[sales],tSalesDM[date],">="&DATE(2024,1,1),tSalesDM[date],"<"&DATE(2024,{m}+1,1))', "#,##0", span=2, ans=int(_ytd.loc[m, 2024])), None,
                   OUT(f'=SUMIFS(tSalesDM[sales],tSalesDM[date],">="&DATE(2025,1,1),tSalesDM[date],"<"&DATE(2025,{m}+1,1))', "#,##0", span=2, ans=int(_ytd.loc[m, 2025])), None,
                   OUT(f'=IF({m}<=MATCH(@$F$1,{_arr(_MON6)},0),"✔","")', span=2, ans="✔" if m <= 3 else "")])
_b616 = len(_g3616)
_pick = f"MATCH(@F1,{_arr(_MON6)},0)"
_g3616 += [[None],
           [SP("YTD 2024 / 2025"), None, None, None, OUT(f"=INDEX(@D{_a616}:@D{_b616},{_pick})", "#,##0", span=2, ans=int(_ytd.loc[3, 2024])), None,
            OUT(f"=INDEX(@F{_a616}:@F{_b616},{_pick})", "#,##0", span=2, ans=int(_ytd.loc[3, 2025]))],
           [SP("YTD growth"), None, None, None, OUT(f"=@H{_b616 + 2}/@F{_b616 + 2}-1", "pct", ans=float(_ytd.loc[3, 2025] / _ytd.loc[3, 2024] - 1))]]
_yg = _ytd[2025] / _ytd[2024] - 1
I["3.6.16"] = [LV("Year to date: run the total to any month", _g3616, [
    ("Read YTD at Mar", f"2025 ₦{int(_ytd.loc[3, 2025]):,} vs 2024 ₦{int(_ytd.loc[3, 2024]):,}: {_yg[3]:+.0%}"),
    ("Change @F1 to Feb", f"2025 YTD ₦{int(_ytd.loc[2, 2025]):,}: the PRACTICAL's second number"),
    ("Change @F1 to Jun", f"Half-year: {_yg[6]:+.0%}. Each month's YTD is all months up to it"),
    ("Ask: 'Why does Running Total In restart in January 2025?'", "It runs along Month inside each Year column: one running total per year"),
    ("Ask: 'Why compare YTD, not single months?'", f"Single months jump about (Mar 2025 alone is {_best[3]:+.0%}); YTD smooths the story"),
], reset="Reset: Mar in @F1", dv=[("@F1", _MON6)], cf=[(f"@H{_a616}:@H{_b616}", f'=@H{_a616}="✔"', "good")],
    chart=dict(type="line", cats=f"@B{_a616}:@B{_b616}", vals=[f"@D{_a616}:@D{_b616}", f"@F{_a616}:@F{_b616}"], names=["2024 YTD", "2025 YTD"], title="Running total by year",
               y_fmt="#,##0", legend=True, height=260))]

# ---------------------------------------------------------------- 3.6.17 % difference from: year or month?
_g3617 = [[SP("% Difference From"), None, None, None, IN("(previous) year", span=3)],
          [None],
          [H("Month", span=2), None, H("2024", span=2), None, H("2025", span=2), None, H("% Difference", span=2), None, H("", span=3)]]
_a617 = len(_g3617) + 1
_bm = _DM[_DM.y == 2025].groupby("m").sales.sum()
for m in range(1, 7):
    r = len(_g3617) + 1
    prev = "" if m == 1 else f"@F{r - 1}"
    fm = f'=IF(@$F$1="(previous) year",@F{r}/@D{r}-1,' + ('"")' if m == 1 else f"@F{r}/{prev}-1)")
    _g3617.append([C(_MON6[m - 1], span=2), None, OUT(f"={_msum(2024, m)}", "#,##0", span=2, ans=int(_mt.loc[m, 2024])), None,
                   OUT(f"={_msum(2025, m)}", "#,##0", span=2, ans=int(_mt.loc[m, 2025])), None,
                   OUT(fm, "pct", span=2, ans=float(_mt.loc[m, 2025] / _mt.loc[m, 2024] - 1)), None,
                   BAR(f'=IF(@H{r}="","",IF(@H{r}<0,"▼ down","▲ up"))', span=3, ans="▲ up" if _mt.loc[m, 2025] >= _mt.loc[m, 2024] else "▼ down")])
_b617 = len(_g3617)
_g3617 += [[None], [SP("Half-year growth"), None, None, None, OUT(f"=SUM(@F{_a617}:@F{_b617})/SUM(@D{_a617}:@D{_b617})-1", "pct", ans=float(_mt[2025].sum() / _mt[2024].sum() - 1))]]
_mm = (_bm / _bm.shift(1) - 1)
I["3.6.17"] = [LV("% Difference From: last year, or last month?", _g3617, [
    ("Read column H", f"Every 2025 month is up on 2024; Jan {_best[1]:+.0%}"),
    ("Change @F1 to (previous) month", f"A different question: Feb 2025 vs Jan 2025 is {_mm[2]:+.0%}; Jan is blank (no earlier month in the year)"),
    ("Ask: 'Feb is down on Jan. Is that bad news?'", f"Not necessarily: Feb 2024 also fell {(_mt.loc[2, 2024] / _mt.loc[1, 2024] - 1):+.0%} on Jan. Seasonal dips show up month-on-month; year-on-year removes them"),
    ("Set @F1 back to (previous) year. Read @F" + str(_b617 + 2), f"{_mt[2025].sum() / _mt[2024].sum() - 1:+.0%} for the half-year: the headline growth number"),
], reset="Reset: (previous) year in @F1", dv=[("@F1", ["(previous) year", "(previous) month"])],
    cf=[(f"@H{_a617}:@H{_b617}", f'=AND(@H{_a617}<>"",@H{_a617}<0)', "bad"), (f"@H{_a617}:@H{_b617}", f'=AND(@H{_a617}<>"",@H{_a617}>=0)', "good")])]

# ---------------------------------------------------------------- 3.6.18 column, row or grand total?
_shows = ["% of Column Total", "% of Row Total", "% of Grand Total"]
_zy = _DM.pivot_table(index="zone", columns="y", values="sales", aggfunc="sum")
_g3618 = [[SP("Show Values As"), None, None, None, IN("% of Column Total", span=3)],
          [None],
          [H("Zone", span=4), None, None, None, H("2024", span=2), None, H("2025", span=2), None, H("₦ 2024", span=2), None, H("₦ 2025", span=1)]]
_a618 = len(_g3618) + 1
_zones6 = list(_zy.index)
_n6 = len(_zones6)
for z in _zones6:
    r = len(_g3618) + 1
    _g3618.append([C(z, span=4), None, None, None,
                   OUT(f'=CHOOSE(MATCH(@$F$1,{_arr(_shows)},0),@J{r}/SUM(@J${_a618}:@J${_a618 + _n6 - 1}),@J{r}/(@J{r}+@L{r}),@J{r}/SUM(@J${_a618}:@L${_a618 + _n6 - 1}))', "pct1", span=2,
                       ans=float(_zy.loc[z, 2024] / _zy[2024].sum())), None,
                   OUT(f'=CHOOSE(MATCH(@$F$1,{_arr(_shows)},0),@L{r}/SUM(@L${_a618}:@L${_a618 + _n6 - 1}),@L{r}/(@J{r}+@L{r}),@L{r}/SUM(@J${_a618}:@L${_a618 + _n6 - 1}))', "pct1", span=2,
                       ans=float(_zy.loc[z, 2025] / _zy[2025].sum())), None,
                   OUT(f'=SUMIFS(tSalesDM[sales],tSalesDM[zone],@B{r},tSalesDM[date],"<"&DATE(2025,1,1))', "#,##0", span=2, ans=int(_zy.loc[z, 2024])), None,
                   OUT(f'=SUMIFS(tSalesDM[sales],tSalesDM[zone],@B{r},tSalesDM[date],">="&DATE(2025,1,1))', "#,##0", ans=int(_zy.loc[z, 2025]))])
_b618 = len(_g3618)
_g3618 += [[H("Adds up to 100% along", span=4), None, None, None, OUT(f'=CHOOSE(MATCH(@F1,{_arr(_shows)},0),"each column","each row","the whole table")', span=4, ans="each column")]]
_ss = _zy.loc["South-South"]
I["3.6.18"] = [LV("% of Column, Row or Grand Total: three different questions", _g3618, [
    ("Read South-South", f"{_ss[2024] / _zy[2024].sum():.1%} of 2024 but {_ss[2025] / _zy[2025].sum():.1%} of 2025: its share of each year fell"),
    ("Change @F1 to % of Row Total", f"Each zone's own split between the years: South-South made {_ss[2024] / _ss.sum():.0%} of its two-year sales in 2024"),
    ("Change @F1 to % of Grand Total", "Every cell as a share of both years together: the whole table adds to 100%"),
    ("Ask: 'Which one answers: is South-West becoming more important?'", "% of Column Total: its share of each year, compared across years"),
], reset="Reset: % of Column Total in @F1", dv=[("@F1", _shows)])]

# ---------------------------------------------------------------- 3.6.19 name and format the value field
_fmts19 = [("₦ #,##0", '"₦"#,##0'), ("#,##0", "#,##0"), ("₦ millions", '"₦"0.0,,"m"')]
_g3619 = [[SP("Custom Name"), None, None, None, IN("Sales (₦)", span=3)],
          [SP("Number Format"), None, None, None, IN("₦ #,##0", span=2)],
          [SP("Formatted with"), None, None, None, IN("Value Field Settings", span=3)],
          [None],
          [SP("Name accepted?"), None, None, None,
           CHK('=IF(TRIM(@F1)="","✘ a name is required",IF(@F1="sales","✘ PivotTable field name already exists: try Sales (₦), or add a space","✔ accepted"))')],
          [SP("The header shows"), None, None, None, OUT('=IF(LEFT(@F5,1)="✔",@F1,"Sum of sales")', span=4, ans="Sales (₦)")],
          [SP("Bodija (2025) shows"), None, None, None, OUT(f'=TEXT(SUMIFS(tSalesDM[sales],tSalesDM[store],"Bodija",tSalesDM[date],">="&DATE(2025,1,1)),'
                                                            f'CHOOSE(MATCH(@F2,{_arr([f[0] for f in _fmts19])},0),{",".join(_x(f[1]) for f in _fmts19)}))', span=4,
                                                            ans=f"₦{int(_y25.sales[_y25.store == 'Bodija'].sum()):,}")],
          [SP("Still there after Refresh?"), None, None, None,
           CHK('=IF(@F3="Value Field Settings","✔ yes: the format belongs to the field","✘ maybe not: cell formats can be lost when the layout changes")')]]
_bd = int(_y25.sales[_y25.store == "Bodija"].sum())
I["3.6.19"] = [LV("Name and format the value field", _g3619, [
    ("Read the result", f"Header Sales (₦); Bodija ₦{_bd:,}"),
    ("Change @F2 to ₦ millions", f"₦{_bd / 1e6:.1f}m: shorter numbers for a dashboard; the value itself is unchanged"),
    ("Type sales in @F1", "✘ already exists: a value field cannot take the exact name of a source column"),
    ("Change @F3 to Home > Number format", "✘ maybe not: format through Value Field Settings so it sticks"),
], reset="Reset: Sales (₦) in @F1; ₦ #,##0 in @F2; Value Field Settings in @F3",
    dv=[("@F2", [f[0] for f in _fmts19]), ("@F3", ["Value Field Settings", "Home > Number format"])], cf=_CHK("@F5") + _CHK("@F8"))]

# ---------------------------------------------------------------- 3.6.20 a KPI card
_kpis = ["Sales", "Orders", "Average order value", "Return rate"]
_kf = lambda y: [f'SUMIFS(tSalesDM[sales],{_yc(y)})', f'COUNTIFS({_yc(y)})', f'SUMIFS(tSalesDM[sales],{_yc(y)})/COUNTIFS({_yc(y)})',
                 f'COUNTIFS(tSalesDM[returned],"Yes",{_yc(y)})/COUNTIFS({_yc(y)})']
_kv = lambda d: [d.sales.sum(), len(d), d.sales.sum() / len(d), (d.returned == "Yes").mean()]
_v25, _v24 = _kv(_y25), _kv(_y24)
_g3620 = [[SP("KPI"), None, None, None, IN("Sales", span=3)],
          [SP("Target for 2025"), None, None, None, IN(18000000, "[<1]0.0%;#,##0", span=2)],
          [None],
          [SP("This year (2025)"), None, None, None, OUT(f"=CHOOSE(MATCH(@F1,{_arr(_kpis)},0),{','.join(_kf(chr(34) + '2025' + chr(34)))})", "[<1]0.0%;#,##0", span=2, ans=float(_v25[0]))],
          [SP("Last year (2024)"), None, None, None, OUT(f"=CHOOSE(MATCH(@F1,{_arr(_kpis)},0),{','.join(_kf(chr(34) + '2024' + chr(34)))})", "[<1]0.0%;#,##0", span=2, ans=float(_v24[0]))],
          [SP("Change on last year"), None, None, None, OUT("=@F4/@F5-1", "pct", ans=float(_v25[0] / _v24[0] - 1))],
          [SP("Better is"), None, None, None, OUT('=IF(@F1="Return rate","lower","higher")', ans="higher")],
          [SP("Against target"), None, None, None,
           CHK('=IF(IF(@F7="lower",@F4<=@F2,@F4>=@F2),"✔ on target","✘ off target by "&TEXT(ABS(@F4-@F2),IF(@F1="Return rate","0.0%","#,##0")))')],
          [SP("One-line KPI"), None, None, None,
           OUT('=@F1&": "&TEXT(@F4,IF(@F1="Return rate","0.0%","#,##0"))&" ("&TEXT(@F6,"+0%;-0%")&" on 2024)"', span=8, ans=f"Sales: {int(_v25[0]):,} ({_v25[0] / _v24[0] - 1:+.0%} on 2024)")]]
I["3.6.20"] = [LV("A KPI card: number, comparison, target", _g3620, [
    ("Read the card", f"Sales ₦{int(_v25[0]):,}, {_v25[0] / _v24[0] - 1:+.0%} on 2024: ✔ on target"),
    ("Change @F1 to Average order value and @F2 to 250000", f"₦{_v25[2]:,.0f} per order (+{_v25[2] / _v24[2] - 1:.0%}) but ✘ off target"),
    ("Change @F1 to Return rate and type 8% in @F2", f"{_v25[3]:.1%} against {_v24[3]:.1%} last year: down, and lower is better, so ✔"),
    ("Type 5% in @F2", "✘ off target: the same number judged against a tougher target"),
    ("Ask: 'What makes a number a KPI?'", "A clear definition, a value, and a comparison (last year or target) that says good or bad"),
], reset="Reset: Sales in @F1; 18,000,000 in @F2", dv=[("@F1", _kpis)], cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 3.6.21 hospital KPIs: one long stay
_h = B("3.6.21")
_wards = sorted(_h.Ward.unique())
_g3621 = [[SP("Ward"), None, None, None, IN("All", span=2)],
          [SP("Add one patient: length of stay"), None, None, None, IN(0, "int")],
          [SP("Readmitted?"), None, None, None, IN("No")],
          [None],
          [SP("Discharges"), None, None, None, OUT('=IF(@F1="All",COUNTA({Ward:}),COUNTIF({Ward:},@F1))+IF(@F2>0,1,0)', "int", ans=len(_h))],
          [SP("Bed-days"), None, None, None, OUT('=IF(@F1="All",SUM({LOS:}),SUMIFS({LOS:},{Ward:},@F1))+@F2', "int", ans=int(_h.LOS.sum()))],
          [SP("ALOS (bed-days ÷ discharges)"), None, None, None, OUT("=@F6/@F5", "dec2", ans=float(_h.LOS.sum() / len(_h)))],
          [SP("Readmission rate"), None, None, None,
           OUT('=(IF(@F1="All",COUNTIF({Readmitted:},"Yes"),COUNTIFS({Ward:},@F1,{Readmitted:},"Yes"))+IF(AND(@F2>0,@F3="Yes"),1,0))/@F5', "pct1", ans=float((_h.Readmitted == "Yes").mean()))],
          [SP("Median stay (all wards, no extra patient)"), None, None, None, OUT("=MEDIAN({LOS:})", "dec1", ans=float(_h.LOS.median()))]]
_ob = _h[_h.Ward == "Obeche"]
_al41 = (_h.LOS.sum() + 60) / (len(_h) + 1)
I["3.6.21"] = [LV("Hospital KPIs: what one long stay does to ALOS", _g3621, [
    ("Read All wards", f"{len(_h)} discharges, ALOS {_h.LOS.sum() / len(_h):.2f}, readmission {(_h.Readmitted == 'Yes').mean():.1%}"),
    ("Change @F1 to Mahogany, then Obeche", f"ALOS {_h.LOS[_h.Ward == 'Mahogany'].mean():.2f}, then {_ob.LOS.mean():.2f}: the ward tells you where to look"),
    ("Set @F1 to All. Type 60 in @F2", f"One 60-day stay lifts ALOS to {_al41:.2f}: averages are sensitive to outliers. The median ({_h.LOS.median():.0f}) barely moves"),
    ("Change @F3 to Yes", f"Readmission rises to {((_h.Readmitted == 'Yes').sum() + 1) / (len(_h) + 1):.1%}: one patient moves a small-ward rate a lot"),
], reset="Reset: All in @F1; 0 in @F2; No in @F3", dv=[("@F1", ["All"] + _wards), ("@F3", ["Yes", "No"])])]

# ---------------------------------------------------------------- 3.6.22 university KPIs: move the pass mark
_u = B("3.6.22")
_facs = sorted(_u.Faculty.unique())
_g3622 = [[SP("Pass mark"), None, None, None, IN(50, "int")],
          [None],
          [H("Faculty", span=4), None, None, None, H("Students"), H("Passed"), H("Pass rate", span=2), None, H("", span=5)]]
_a622 = len(_g3622) + 1
for f in _facs:
    r = len(_g3622) + 1
    d = _u[_u.Faculty == f]
    _g3622.append([C(f, span=4), None, None, None, OUT(f"=COUNTIF({{Faculty:}},@B{r})", "int", ans=len(d)),
                   OUT(f'=COUNTIFS({{Faculty:}},@B{r},{{Total:}},">="&@$F$1)', "int", ans=int((d.Total >= 50).sum())),
                   OUT(f"=@G{r}/@F{r}", "pct", span=2, ans=float((d.Total >= 50).mean())), None,
                   BAR(f'=REPT("█",ROUND(20*@H{r},0))', span=5, ans="█" * int(20 * (d.Total >= 50).mean() + 0.5))])
_b622 = len(_g3622)
_g3622 += [[H("All", span=4), None, None, None, OUT(f"=SUM(@F{_a622}:@F{_b622})", "int", ans=len(_u)), OUT(f"=SUM(@G{_a622}:@G{_b622})", "int", ans=int((_u.Total >= 50).sum())),
            OUT(f"=@G{_b622 + 1}/@F{_b622 + 1}", "pct", span=2, ans=float((_u.Total >= 50).mean()))],
           [None], [SP("Average score"), None, None, None, OUT("=AVERAGE({Total:})", "dec1", ans=float(_u.Total.mean()))]]
_p45 = {f: (_u.Total[_u.Faculty == f] >= 45).mean() for f in _facs}
_p60 = {f: (_u.Total[_u.Faculty == f] >= 60).mean() for f in _facs}
I["3.6.22"] = [LV("University KPIs: move the pass mark", _g3622, [
    ("Read the table at 50", f"Overall {(_u.Total >= 50).mean():.0%}; Law {(_u.Total[_u.Faculty == 'Law'] >= 50).mean():.0%} stands out"),
    ("Change @F1 to 60", f"Overall {(_u.Total >= 60).mean():.0%}; Law {_p60['Law']:.0%}, Engineering {_p60['Engineering']:.0%}: a higher bar changes the ranking"),
    ("Change @F1 to 45", f"Overall {(_u.Total >= 45).mean():.0%}: the KPI depends on the definition"),
    ("Ask: 'The average does not move. Why?'", f"{_u.Total.mean():.1f} is the same scores; only the pass definition changed. Report the pass mark with the rate"),
], reset="Reset: 50 in @F1", cf=[(f"@H{_a622}:@H{_b622}", f"=@H{_a622}<0.75", "bad")])]

# ---------------------------------------------------------------- 3.6.23 why doesn't the PivotTable tie?
_last3 = int(_DM.sales.tail(3).sum())
_cd = sorted(_DM.date)[-4]
assert sorted(_DM.date)[-3] > _cd
_cut = f'tSalesDM[date],"<="&IF(@F1="No",DATE({_cd.year},{_cd.month},{_cd.day}),DATE(2099,12,31))'
_g3623 = [[SP("Refreshed since the last 3 orders?"), None, None, None, IN("No")],
          [SP("Filter left on"), None, None, None, IN("(none)", span=3)],
          [None],
          [SP("Source: SUM(tSalesDM[sales])"), None, None, None, OUT("=SUM(tSalesDM[sales])", "#,##0", span=2, ans=_TOT)],
          [SP("PivotTable Grand Total"), None, None, None,
           OUT(f'=CHOOSE(MATCH(@F2,{{"(none)","returned = No","year = 2025"}},0),SUMIFS(tSalesDM[sales],{_cut}),SUMIFS(tSalesDM[sales],tSalesDM[returned],"No",{_cut}),'
               f'SUMIFS(tSalesDM[sales],tSalesDM[date],">="&DATE(2025,1,1),{_cut}))',
               "#,##0", span=2, ans=_TOT - _last3)],
          [SP("Difference"), None, None, None, OUT("=@F4-@F5", "#,##0", span=2, ans=_last3)],
          [SP("Ties?"), None, None, None, CHK('=IF(@F6=0,"✔ Grand Total = source","✘ off by "&TEXT(@F6,"#,##0"))')],
          [SP("Likely cause"), None, None, None,
           OUT('=IF(@F6=0,"Nothing to fix",IF(AND(@F1="No",@F2="(none)"),"Not refreshed: right-click > Refresh",IF(@F1="No","Two causes: refresh AND check the filter","A filter is on: "&@F2)))', span=8,
               ans="Not refreshed: right-click > Refresh")]]
I["3.6.23"] = [LV("Why doesn't the PivotTable tie? Diagnose it", _g3623, [
    ("Read the check", f"✘ off by ₦{_last3:,}: the PivotTable says ₦{_TOT - _last3:,}, the stale figure in the PRACTICAL above"),
    ("Change @F1 to Yes", "✔ Grand Total = source: Refresh fixed it"),
    ("Change @F2 to returned = No", f"✘ off by ₦{int(_DM.sales[_DM.returned == 'Yes'].sum()):,}: a filter left on hides the returns"),
    ("Change @F2 to year = 2025", f"✘ off by ₦{int(_y24.sales.sum()):,}: all of 2024 is filtered out"),
    ("Ask: 'Is a filtered total wrong?'", "Not if the title says so. The check is to explain every naira of difference"),
], reset="Reset: No in @F1; (none) in @F2", dv=[("@F1", ["Yes", "No"]), ("@F2", ["(none)", "returned = No", "year = 2025"])], cf=_CHK("@F7"))]

# ---------------------------------------------------------------- 3.6.24 where does it live?
_places = ["Power Query > Add Column", "Power Query > Group By", "Value Field Settings > Summarise Values By", "Value Field Settings > Show Values As", "Formulas beside the PivotTable"]
_rows3624 = [("Add a Year column to every row", _places[0], "A new column, rebuilt on refresh"),
             ("Count each customer once", _places[2], "Distinct Count (Data Model PivotTable)"),
             ("Year to date by month", _places[3], "Running Total In > Month"),
             ("Load one row per store instead of 144 orders", _places[1], "Summarise before loading"),
             ("Average order value per store", _places[4], "Sales ÷ Orders beside the PivotTable"),
             ("Growth on last year", _places[3], "% Difference From > year (previous)"),
             ("Flag returned orders as Not net", _places[0], "Conditional Column")]
_g3624, _n3624 = quiz(_rows3624, head=("I need …", "Where?", "Check", "Path"))
I["3.6.24"] = [LV("Where does it live? The quick reference as a quiz", _g3624, [
    ("Read each need. The class picks the place in column F", "A tick or the right place, and the exact path"),
    ("Ask: 'Two of the needs use Show Values As. Which ones?'", "Year to date and growth: Show Values As changes how a number is shown, not the data"),
    ("Ask: 'Which places change the data that loads, and which only change the report?'", "Power Query changes the data; Value Field Settings and formulas only change the report"),
], reset=f"Reset: select @F2:@F{_n3624} and press Delete", dv=[(f"@F2:@F{_n3624}", _places)], cf=_CHK(f"@H2:@H{_n3624}"))]


# ============================================================================================================== 3.7 part 1
_Z7 = B("3.7.1")                                     # Zone, Sales (2025)
_zt = int(_Z7.Sales.sum())
_ORD3 = ["Largest first", "Smallest first", "A→Z"]
_srtv = lambda k, n: f'CHOOSE(MATCH(@$F$2,{_arr(_ORD3)},0),LARGE({{Sales:}},{k}),SMALL({{Sales:}},{k}),INDEX({{Sales:}},MATCH({k},COUNTIF({{Zone:}},"<="&{{Zone:}}),0)))'
_ZA = _Z7.sort_values("Zone").reset_index(drop=True)

# ---------------------------------------------------------------- 3.7.1 chart linter, with a live title
_g371 = [[SP("Title (type it)"), None, None, None, IN("Sales by zone", span=8)],
         [SP("Order of the bars"), None, None, None, IN("A→Z", span=2)],
         [SP("Legend showing (one series)?"), None, None, None, IN("Yes")],
         [SP("3-D effect?"), None, None, None, IN("No")],
         [None],
         [SP("Title says the finding?"), None, None, None,
          CHK('=IF(SUMPRODUCT(--ISNUMBER(SEARCH({"%","half","more","most","lead","top","bigg","small","fell","rose","grew","than"},@F1)))+SUMPRODUCT(--ISNUMBER(FIND({0,1,2,3,4,5,6,7,8,9},@F1)))>0,'
              '"✔ it states a finding","✘ it only names the data: say what the reader should see")', ans="✘ it only names the data: say what the reader should see")],
         [SP("Bars sorted?"), None, None, None, CHK('=IF(@F2="A→Z","✘ sorted by name, not by value: the eye has to hunt","✔ sorted by value")')],
         [SP("Clutter"), None, None, None, CHK('=IF(OR(@F3="Yes",@F4="Yes"),"✘ remove "&IF(@F3="Yes","the legend","")&IF(AND(@F3="Yes",@F4="Yes")," and ","")&IF(@F4="Yes","3-D",""),"✔ clean")')],
         [SP("Score"), None, None, None, OUT('=COUNTIF(@F6:@F8,"✔*")&" / 3"', ans="0 / 3")],
         [None],
         [H("Zone", span=4), None, None, None, H("Sales", span=2)]]
_a71 = len(_g371) + 1
for k in range(1, 6):
    _g371.append([OUT(f"=INDEX({{Zone:}},MATCH(@F{len(_g371) + 1},{{Sales:}},0))", span=4, ans=_ZA.Zone.iloc[k - 1]), None, None, None,
                  OUT("=" + _srtv(k, 5), "#,##0", span=2, ans=int(_ZA.Sales.iloc[k - 1]), dyn=True)])
_b71 = len(_g371)
_sw = _Z7.Sales.iloc[0] / _zt
I["3.7.1"] = [LV("Chart linter: one message, sorted, no clutter", _g371, [
    ("Read the score", "0 / 3: the title only names the data, the bars are sorted by name, and there is a legend"),
    ("Change @F3 and @F4 to Yes", "✘ remove the legend and 3-D: one series needs no legend, and 3-D distorts the bars"),
    ("Set them back to No. Change @F2 to Largest first", "✔ sorted: the chart reorders itself"),
    (f"Ask the class for a title that says the finding. Type e.g. South-West brings in {_sw:.0%} of sales in @F1", "✔ 3 / 3: the chart title updates too"),
], reset="Reset: Sales by zone in @F1; A→Z in @F2; Yes in @F3; No in @F4", dv=[("@F2", _ORD3), ("@F3:@F4", ["Yes", "No"])], cf=_CHK("@F6:@F8"),
    chart=dict(type="column", cats=f"@B{_a71}:@B{_b71}", vals=[f"@F{_a71}:@F{_b71}"], title_ref="@F1", labels=False, y_fmt="#,##0", height=250))]

# ---------------------------------------------------------------- 3.7.2 name the part
_parts7 = ["Chart title", "Chart area", "Plot area", "Value axis", "Category axis", "Gridlines", "Legend", "Data labels"]
_rows372 = [("The whole box, edge to edge", "Chart area", "Click the white edge to select it"),
            ("The inner box where the bars are drawn", "Plot area", "Resize it to make room for labels"),
            ("The numbers up the side (0, 2m, 4m …)", "Value axis", "Start it at 0 for columns"),
            ("The zone names along the bottom", "Category axis", "Long names? Use a bar chart"),
            ("Faint lines across the plot", "Gridlines", "Help reading values; keep them light"),
            ("The key that names each series", "Legend", "Only needed with 2+ series"),
            ("The number printed on each bar", "Data labels", "Replace gridlines when exact values matter"),
            ("The sentence at the top", "Chart title", "Write the finding, not just the topic")]
_g372, _n372 = quiz(_rows372, head=("Description", "Part", "Check", "Tip"))
I["3.7.2"] = [LV("Name the part: chart anatomy", _g372, [
    ("Read each description. The class names the part in column F", "A tick or the right name, and a tip"),
    ("Click the chart above > Format > Current Selection drop-down", "The same names, so you can select any part exactly"),
    ("Ask: 'Which two parts compete for the same job?'", "Gridlines and data labels both help read values: keep one"),
], reset=f"Reset: select @F2:@F{_n372} and press Delete", dv=[(f"@F2:@F{_n372}", _parts7)], cf=_CHK(f"@H2:@H{_n372}"))]

# ---------------------------------------------------------------- 3.7.3 chart area or plot area?
_rows373 = [("Move the chart to another spot on the sheet", "Chart area", "Drag the whole box by its edge"),
            ("Give the bars more room inside the box", "Plot area", "Drag the plot area's handles"),
            ("Put a light fill behind the whole chart", "Chart area", "Format Chart Area > Fill"),
            ("Shade only behind the bars", "Plot area", "Format Plot Area > Fill"),
            ("Make the chart exactly 15 cm wide", "Chart area", "Format > Size"),
            ("Make room on the left for long axis labels", "Plot area", "Shrink the plot area, not the chart")]
_g373, _n373 = quiz(_rows373, head=("You want to …", "Select which?", "Check", "How"))
I["3.7.3"] = [LV("Chart area or plot area? Pick the right one to click", _g373, [
    ("Read each job. The class says Chart area or Plot area", "A tick or the right one, and how"),
    ("On the PRACTICAL chart: click the white edge, then between the bars", "8 handles around the box (chart area), then an inner box (plot area)"),
    ("Ask: 'You dragged and the whole chart moved, but you wanted the bars wider. What did you click?'", "The chart area: click inside, between the bars, to get the plot area"),
], reset=f"Reset: select @F2:@F{_n373} and press Delete", dv=[(f"@F2:@F{_n373}", ["Chart area", "Plot area"])], cf=_CHK(f"@H2:@H{_n373}"))]

# ---------------------------------------------------------------- 3.7.4 the truncated axis
_hi, _lo = _Z7.iloc[0], _Z7.iloc[-1]
_g374 = [[SP("Value axis minimum"), None, None, None, IN(0, "#,##0", span=2)],
         [None],
         [H("Zone", span=3), None, None, H("Sales", span=2), None, H("Bar as drawn (from the axis minimum)", span=6)]]
_a74 = len(_g374) + 1
for k in range(1, 6):
    r = len(_g374) + 1
    v = int(_Z7.Sales.iloc[k - 1])
    _g374.append([C(_Z7.Zone.iloc[k - 1], span=3), None, None, OUT(f"={{Sales@{k}}}", "#,##0", span=2, ans=v), None,
                  BAR(f'=REPT("█",MAX(0,ROUND(30*(@E{r}-@$F$1)/(MAX({{Sales:}})-@$F$1),0)))', span=6, ans="█" * int(30 * v / _Z7.Sales.max() + 0.5))])
_b74 = len(_g374)
_g374 += [[None],
          [SP(f"Real ratio: {_hi.Zone} ÷ {_lo.Zone}"), None, None, None, OUT(f"={{Sales@1}}/{{Sales@5}}", "dec1", ans=float(_hi.Sales / _lo.Sales))],
          [SP("Ratio the bars suggest"), None, None, None, OUT(f'=IF({{Sales@5}}<=@F1,"∞ (the bar vanished)",TEXT(({{Sales@1}}-@F1)/({{Sales@5}}-@F1),"0.0"))', ans=f"{_hi.Sales / _lo.Sales:.1f}")],
          [SP("Fair?"), None, None, None, CHK('=IF(@F1=0,"✔ bars start at 0: lengths tell the truth","✘ truncated: the bars exaggerate the gaps")')]]
_m1 = 1000000
I["3.7.4"] = [LV("The truncated axis: how a minimum can lie", _g374, [
    ("Read the bars from 0", f"{_hi.Zone} is {_hi.Sales / _lo.Sales:.1f}× {_lo.Zone}, and the bars agree"),
    ("Type 1000000 in @F1", f"The bars now suggest {(_hi.Sales - _m1) / (_lo.Sales - _m1):.1f}×: ✘ the gap looks far bigger than it is"),
    ("Type 1100000 in @F1", f"{_lo.Zone}'s bar all but disappears: the small zone looks like nothing"),
    ("Ask: 'When is a non-zero minimum OK?'", "On line charts of values that never go near 0 (e.g. a share price): lines show change, not size"),
], reset="Reset: 0 in @F1", cf=_CHK(f"@F{_b74 + 4}"))]

# ---------------------------------------------------------------- 3.7.5 gridlines: how many is too many?
_mx = int(_Z7.Sales.max())
_g375 = [[SP("Major unit (gap between gridlines)"), None, None, None, IN(2000000, "#,##0", span=2)],
         [SP("Data labels on?"), None, None, None, IN("No")],
         [None],
         [SP("Axis maximum (rounded up)"), None, None, None, OUT(f"=CEILING(MAX({{Sales:}}),@F1)", "#,##0", span=2, ans=12000000)],
         [SP("Gridlines drawn"), None, None, None, OUT("=@F4/@F1", "int", ans=6)],
         [SP("Verdict"), None, None, None,
          CHK('=IF(@F2="Yes","✘ labels AND gridlines: delete the gridlines",IF(@F5>10,"✘ too many lines: a busy background",IF(@F5<3,"✘ too few to read values","✔ light and readable")))')]]
I["3.7.5"] = [LV("Gridlines: how many is too many?", _g375, [
    ("Read the verdict", f"6 gridlines up to ₦12m: ✔ light and readable"),
    ("Type 500000 in @F1", f"{-(-_mx // 500000)} lines: ✘ a busy background that fights the bars"),
    ("Type 2000000 in @F1. Change @F2 to Yes", "✘ labels give the exact values, so the gridlines are now clutter"),
    ("Do it on the PRACTICAL chart: click a gridline > Delete", "Cleaner chart"),
], reset="Reset: 2,000,000 in @F1; No in @F2", dv=[("@F2", ["Yes", "No"])], cf=_CHK("@F6"))]

# ---------------------------------------------------------------- 3.7.6 legend: needed or not?
_g376 = [[SP("Series in the chart"), None, None, None, IN(2, "int")],
         [SP("Series named in the title?"), None, None, None, IN("No")],
         [SP("Lines labelled at their ends?"), None, None, None, IN("No")],
         [None],
         [SP("Legend needed?"), None, None, None,
          CHK('=IF(@F1=1,"✘ no: one series, say it in the title and delete the legend",IF(@F3="Yes","✔ no legend needed: the labels do its job",IF(@F2="Yes","✔ the title can carry it, e.g. 2025 (teal) vs 2024 (gold)","✔ yes: keep it, at the bottom or top")))')],
         [None],
         [H("Month", span=2), None, H("2024", span=2), None, H("2025", span=2)]]
_a76 = len(_g376) + 1
for m in range(1, 7):
    _g376.append([C(_MON6[m - 1], span=2), None, OUT(f"={_msum(2024, m)}", "#,##0", span=2, ans=int(_mt.loc[m, 2024])), None, OUT(f"={_msum(2025, m)}", "#,##0", span=2, ans=int(_mt.loc[m, 2025]))])
_b76 = len(_g376)
I["3.7.6"] = [LV("The legend: needed or not?", _g376, [
    ("Read the verdict for this chart", "2 series: ✔ keep the legend (bottom or top)"),
    ("Change @F1 to 1", "✘ no: with one series the legend just repeats the title"),
    ("Change @F1 to 2 and @F3 to Yes", "Label each line at its end instead: the eye does not travel to a key"),
    ("Ask: 'Where should a legend go?'", "Bottom or top, close to the data, in the same order as the series"),
], reset="Reset: 2 in @F1; No in @F2:@F3", dv=[("@F2:@F3", ["Yes", "No"])], cf=_CHK("@F5"),
    chart=dict(type="line", cats=f"@B{_a76}:@B{_b76}", vals=[f"@D{_a76}:@D{_b76}", f"@F{_a76}:@F{_b76}"], names=["2024", "2025"], title="Monthly sales, 2024 vs 2025",
               y_fmt="#,##0", legend=True, height=250))]

# ---------------------------------------------------------------- 3.7.7 data labels: readable numbers
_lf = [("Full", "#,##0"), ("Thousands (k)", '#,##0,"k"'), ("Millions (m)", '0.0,,"m"')]
_g377 = [[SP("Label format"), None, None, None, IN("Full", span=2)],
         [None],
         [H("Zone", span=4), None, None, None, H("Label", span=3), None, None, H("Characters", span=2)]]
_a77 = len(_g377) + 1
for k in range(1, 6):
    r = len(_g377) + 1
    v = int(_Z7.Sales.iloc[k - 1])
    _g377.append([C(_Z7.Zone.iloc[k - 1], span=4), None, None, None,
                  OUT(f"=TEXT({{Sales@{k}}},CHOOSE(MATCH(@$F$1,{_arr([f[0] for f in _lf])},0),{','.join(_x(f[1]) for f in _lf)}))", span=3, ans=f"{v:,}"), None, None,
                  OUT(f"=LEN(@F{r})", "int", span=2, ans=len(f"{v:,}"))])
_b77 = len(_g377)
_g377 += [[None], [SP("Labels short enough (≤ 6 characters)?"), None, None, None, CHK(f'=IF(MAX(@I{_a77}:@I{_b77})<=6,"✔ easy to read on the bars","✘ long labels crowd the chart")', ans="✘ long labels crowd the chart")]]
I["3.7.7"] = [LV("Data labels: make the numbers readable", _g377, [
    ("Read the labels", f"{_Z7.Sales.iloc[0]:,}: 10 characters on a narrow bar. ✘"),
    ("Change @F1 to Millions (m)", f"{_Z7.Sales.iloc[0] / 1e6:.1f}m: ✔ short, and still accurate enough to compare"),
    ("Change @F1 to Thousands (k)", f"{_Z7.Sales.iloc[0] / 1e3:,.0f}k: in between. Pick the shortest that keeps the differences visible"),
    ("Ask: 'Where do you set this on a real chart?'", 'Format Data Labels > Number > Custom: 0.0,,"m"'),
], reset="Reset: Full in @F1", dv=[("@F1", [f[0] for f in _lf])], cf=_CHK(f"@F{_b77 + 2}"))]

# ---------------------------------------------------------------- 3.7.8 title and annotation builder
_ms = B("3.7.8")
_pk = int(_ms.Sales.idxmax())
_g378 = [[SP("Annotate month"), None, None, None, IN(_ms.Month.iloc[_pk], span=2)],
         [None],
         [SP("Title (the finding)"), None, None, None,
          OUT('="Sales peaked in "&INDEX({Month:},MATCH(MAX({Sales:}),{Sales:},0))&" at ₦"&TEXT(MAX({Sales:})/1000000,"0.0")&"m"', span=8,
              ans=f"Sales peaked in {_ms.Month.iloc[_pk]} at ₦{_ms.Sales.max() / 1e6:.1f}m")],
         [SP("Subtitle (what and when)"), None, None, None, OUT('="SuperMart sales, "&INDEX({Month:},1)&"–"&INDEX({Month:},ROWS({Month:}))&" 2025, ₦"', span=8, ans="SuperMart sales, Jan–Jun 2025, ₦")],
         [SP("Annotation on the point"), None, None, None,
          OUT('=@F1&": ₦"&TEXT(INDEX({Sales:},MATCH(@F1,{Month:},0)),"#,##0")&" (rank "&RANK(INDEX({Sales:},MATCH(@F1,{Month:},0)),{Sales:})&" of "&ROWS({Sales:})&")"', span=8,
              ans=f"{_ms.Month.iloc[_pk]}: ₦{int(_ms.Sales.max()):,} (rank 1 of 6)")],
         [None],
         [H("Month", span=2), None, H("Sales", span=2), None, H("Labelled", span=3)]]
_a78 = len(_g378) + 1
for k in range(1, 7):
    r = len(_g378) + 1
    _g378.append([C(_ms.Month.iloc[k - 1], span=2), None, OUT(f"={{Sales@{k}}}", "#,##0", span=2, ans=int(_ms.Sales.iloc[k - 1])), None,
                  OUT(f'=IF(@B{r}=@$F$1,"◀ label here","")', span=3, ans="◀ label here" if k - 1 == _pk else "")])
_b78 = len(_g378)
_low = _ms.iloc[int(_ms.Sales.idxmin())]
I["3.7.8"] = [LV("Titles and annotations: say the finding", _g378, [
    ("Read @F3:@F5", "A title that states the finding, a subtitle for what and when, and one labelled point. The chart title is live"),
    (f"Change @F1 to {_low.Month}", f"The label moves to the low point: ₦{int(_low.Sales):,} (rank 6 of 6)"),
    ("Ask: 'Why label one point, not all six?'", "The annotation points the eye at the one fact you want remembered"),
    ("Do it on the PRACTICAL chart: click the Jan point twice > + > Data Label", "Only Jan is labelled"),
], reset=f"Reset: {_ms.Month.iloc[_pk]} in @F1", dv=[("@F1", list(_ms.Month))], cf=[(f"@F{_a78}:@F{_b78}", f'=@F{_a78}<>""', "good")],
    chart=dict(type="line", cats=f"@B{_a78}:@B{_b78}", vals=[f"@D{_a78}:@D{_b78}"], title_ref="@F3", y_fmt="#,##0", height=250))]

# ---------------------------------------------------------------- 3.7.9 pick the chart for the question
_types = ["Column", "Bar", "Line", "Pie", "Scatter", "Histogram", "Waterfall", "Combo"]
_rows379 = [("How did sales move month by month?", "Line", "Change over time"),
            ("Which of 5 zones sells most?", "Column", "Compare a few items"),
            ("Rank 12 products with long names", "Bar", "Horizontal bars fit long labels"),
            ("What share of the total is each of 4 zones?", "Pie", "Parts of one whole, few slices"),
            ("Does more ad spend mean more sales?", "Scatter", "Two numbers per item"),
            ("How are exam marks spread?", "Histogram", "Counts per bin"),
            ("How did revenue turn into profit?", "Waterfall", "Steps up and down to a total"),
            ("Sales (₦) and margin (%) on one chart", "Combo", "Two scales: secondary axis")]
_g379, _n379 = quiz(_rows379, head=("The question", "Chart type", "Check", "Because"))
I["3.7.9"] = [LV("Pick the chart for the question", _g379, [
    ("Read each question. The class picks the chart type in column F", "A tick or the right type, and why"),
    ("Ask: 'Which word in the question gives it away?'", "'move/over time' → line; 'share' → pie; 'spread' → histogram; 'does … mean' → scatter"),
    ("Ask: 'Pie for 12 products?'", "No: too many slices. Use a sorted bar chart"),
], reset=f"Reset: select @F2:@F{_n379} and press Delete", dv=[(f"@F2:@F{_n379}", _types)], cf=_CHK(f"@H2:@H{_n379}"))]

# ---------------------------------------------------------------- 3.7.10 column chart: sort it live
_g3710 = [[SP("Highlight zone"), None, None, None, IN("South-East", span=2)],
          [SP("Sort"), None, None, None, IN("A→Z", span=2)],
          [None],
          [H("Zone", span=4), None, None, None, H("Sales", span=2), None, H("Highlighted", span=2), None, H("Rest", span=2)]]
_a710 = len(_g3710) + 1
for k in range(1, 6):
    r = len(_g3710) + 1
    _hv = int(_ZA.Sales.iloc[k - 1]) if _ZA.Zone.iloc[k - 1] == "South-East" else 0
    _g3710.append([OUT(f"=INDEX({{Zone:}},MATCH(@F{r},{{Sales:}},0))", span=4, ans=_ZA.Zone.iloc[k - 1]), None, None, None,
                   OUT("=" + _srtv(k, 5), "#,##0", span=2, ans=int(_ZA.Sales.iloc[k - 1]), dyn=True), None,
                   OUT(f'=IF(@B{r}=@$F$1,@F{r},0)', "#,##0", span=2, ans=_hv), None, OUT(f"=@F{r}-@H{r}", "#,##0", span=2, ans=int(_ZA.Sales.iloc[k - 1]) - _hv)])
_b710 = len(_g3710)
_g3710 += [[None], [SP("Rank of the highlighted zone"), None, None, None, OUT(f"=RANK(INDEX({{Sales:}},MATCH(@F1,{{Zone:}},0)),{{Sales:}})&\" of 5\"", ans="2 of 5")]]
I["3.7.10"] = [LV("Column chart: sort it and highlight one bar", _g3710, [
    ("Read the chart", "Zones A→Z; the gold bar is the highlighted zone (column H), the rest are teal (column J)"),
    ("Change @F2 to Largest first", "The bars descend: rank is visible at a glance"),
    ("Change @F1 to North-West", "The gold moves: one colour for the story, grey-ish for the rest"),
    ("Ask: 'Why highlight with colour, not with 3-D or patterns?'", "Colour draws the eye to one bar without distorting lengths"),
], reset="Reset: South-East in @F1; A→Z in @F2", dv=[("@F1", list(_Z7.Zone)), ("@F2", _ORD3)],
    chart=dict(type="column", subtype="stacked", cats=f"@B{_a710}:@B{_b710}", vals=[f"@J{_a710}:@J{_b710}", f"@H{_a710}:@H{_b710}"], names=["Other zones", "Highlighted"],
               title="Sales by zone, 2025", y_fmt="#,##0", height=250, colors=["#2E8B8B", "#D4A017"]))]

# ---------------------------------------------------------------- 3.7.11 bar chart: top N + Others
_pr = B("3.7.11")
_g3711 = [[SP("Show the top"), None, None, None, IN(5, "int"), None, SP("products", 2)],
          [None],
          [H("Product", span=4), None, None, None, H("Sales", span=2), None, H("Share", span=2)]]
_a711 = len(_g3711) + 1
for k in range(1, len(_pr) + 1):
    r = len(_g3711) + 1
    _g3711.append([OUT(f'=IF({k}>@$F$1,"",INDEX({{Product:}},MATCH(LARGE({{Sales:}},{k}),{{Sales:}},0)))', span=4, ans=_pr.Product.iloc[k - 1] if k <= 5 else ""), None, None, None,
                   OUT(f'=IF({k}>@$F$1,"",LARGE({{Sales:}},{k}))', "#,##0", span=2, ans=int(_pr.Sales.iloc[k - 1]) if k <= 5 else ""), None,
                   OUT(f'=IF(@F{r}="","",@F{r}/SUM({{Sales:}}))', "pct", span=2, ans=float(_pr.Sales.iloc[k - 1] / _pr.Sales.sum()) if k <= 5 else "")])
_b711 = len(_g3711)
_oth = int(_pr.Sales.iloc[5:].sum())
_g3711 += [[C("Others", span=4), None, None, None, OUT(f"=SUM({{Sales:}})-SUM(@F{_a711}:@F{_b711})", "#,##0", span=2, ans=_oth), None,
            OUT(f"=@F{_b711 + 1}/SUM({{Sales:}})", "pct", span=2, ans=float(_oth / _pr.Sales.sum()))]]
I["3.7.11"] = [LV("Bar chart: top N products, the rest as Others", _g3711, [
    ("Read the top 5", f"{_pr.Product.iloc[0]} alone is {_pr.Sales.iloc[0] / _pr.Sales.sum():.0%}; the other {len(_pr) - 5} products together are {_oth / _pr.Sales.sum():.0%}"),
    ("Change @F1 to 3", f"Three bars and a bigger Others ({_pr.Sales.iloc[3:].sum() / _pr.Sales.sum():.0%})"),
    ("Change @F1 to 12", "Every product: long labels fit because the bars are horizontal"),
    ("Look at the chart order", "Excel draws bar charts bottom-up: the biggest is at the bottom. Fix it with Categories in reverse order"),
], reset="Reset: 5 in @F1", chart=dict(type="bar", cats=f"@B{_a711}:@B{_b711}", vals=[f"@F{_a711}:@F{_b711}"], title="Top products by sales", y_fmt="#,##0", height=300))]

# ---------------------------------------------------------------- 3.7.12 line chart with a target line
_g3712 = [[SP("Monthly target"), None, None, None, IN(3000000, "#,##0", span=2)],
          [None],
          [H("Month", span=2), None, H("Sales", span=2), None, H("Target", span=2), None, H("Hit?", span=2)]]
_a712 = len(_g3712) + 1
for k in range(1, 7):
    r = len(_g3712) + 1
    _g3712.append([C(_ms.Month.iloc[k - 1], span=2), None, OUT(f"={{Sales@{k}}}", "#,##0", span=2, ans=int(_ms.Sales.iloc[k - 1])), None,
                   OUT("=@$F$1", "#,##0", span=2, ans=3000000), None, CHK(f'=IF(@D{r}>=@F{r},"✔","✘")', ans="✔" if _ms.Sales.iloc[k - 1] >= 3e6 else "✘")])
_b712 = len(_g3712)
_g3712 += [[None], [SP("Months on target"), None, None, None, OUT(f'=COUNTIF(@H{_a712}:@H{_b712},"✔")&" of 6"', ans=f"{int((_ms.Sales >= 3e6).sum())} of 6")]]
I["3.7.12"] = [LV("Line chart with a target line", _g3712, [
    ("Read the chart", f"{int((_ms.Sales >= 3e6).sum())} of 6 months above the ₦3m line"),
    ("Type 2000000 in @F1", f"{int((_ms.Sales >= 2e6).sum())} of 6: the flat target line moves; the sales line does not"),
    ("Type 4000000 in @F1", f"{int((_ms.Sales >= 4e6).sum())} of 6: only the peaks"),
    ("Ask: 'Why a line chart and not columns here?'", "Months are in order: a line shows the up-and-down pattern over time"),
], reset="Reset: 3,000,000 in @F1", cf=_CHK(f"@H{_a712}:@H{_b712}"),
    chart=dict(type="line", cats=f"@B{_a712}:@B{_b712}", vals=[f"@D{_a712}:@D{_b712}", f"@F{_a712}:@F{_b712}"], names=["Sales", "Target"], title="Monthly sales vs target, 2025",
               y_fmt="#,##0", legend=True, height=250))]


# ============================================================================================================== 3.7 part 2
import numpy as _np7

# ---------------------------------------------------------------- 3.7.13 area: monthly or cumulative?
_ma = B("3.7.13")
_g3713 = [[SP("Show"), None, None, None, IN("Monthly", span=2)],
          [None],
          [H("Month", span=2), None, H("Sales", span=2), None, H("Plotted", span=2)]]
_a713 = len(_g3713) + 1
for k in range(1, 7):
    r = len(_g3713) + 1
    _g3713.append([C(_ma.Month.iloc[k - 1], span=2), None, OUT(f"={{Sales@{k}}}", "#,##0", span=2, ans=int(_ma.Sales.iloc[k - 1])), None,
                   OUT(f'=IF(@$F$1="Monthly",@D{r},SUM(@D${_a713}:@D{r}))', "#,##0", span=2, ans=int(_ma.Sales.iloc[k - 1]))])
_b713 = len(_g3713)
I["3.7.13"] = [LV("Area chart: monthly ups and downs, or the volume building up?", _g3713, [
    ("Read the area", "Monthly: the filled shape rises and falls with each month"),
    ("Change @F1 to Cumulative", f"The area only grows, to ₦{int(_ma.Sales.sum()):,} in Jun: the filled area now shows volume building up"),
    ("Ask: 'Which version suits an area chart better?'", "Cumulative: the fill reads as 'how much so far'. For monthly ups and downs a line is cleaner"),
], reset="Reset: Monthly in @F1", dv=[("@F1", ["Monthly", "Cumulative"])],
    chart=dict(type="area", cats=f"@B{_a713}:@B{_b713}", vals=[f"@F{_a713}:@F{_b713}"], title_ref="@F1", y_fmt="#,##0", height=250))]

# ---------------------------------------------------------------- 3.7.14 pie: small slices into Other
_zp = B("3.7.14")
_zpt = _zp.Sales.sum()
_g3714 = [[SP("Group zones below this share into Other"), None, None, None, IN(0, "pct")],
          [None],
          [H("Slice", span=4), None, None, None, H("Sales", span=2), None, H("Share", span=2)]]
_a714 = len(_g3714) + 1
for k in range(1, 6):
    r = len(_g3714) + 1
    _g3714.append([C(_zp.Zone.iloc[k - 1], span=4), None, None, None,
                   OUT(f"=IF({{Sales@{k}}}/SUM({{Sales:}})<@$F$1,0,{{Sales@{k}}})", "#,##0", span=2, ans=int(_zp.Sales.iloc[k - 1])), None,
                   OUT(f"=@F{r}/SUM({{Sales:}})", "pct1", span=2, ans=float(_zp.Sales.iloc[k - 1] / _zpt))])
_b714 = len(_g3714)
_g3714 += [[C("Other", span=4), None, None, None, OUT(f"=SUM({{Sales:}})-SUM(@F{_a714}:@F{_b714})", "#,##0", span=2, ans=0), None,
            OUT(f"=@F{_b714 + 1}/SUM({{Sales:}})", "pct1", span=2, ans=0.0)],
           [None],
           [SP("Slices showing"), None, None, None, OUT(f'=COUNTIF(@F{_a714}:@F{_b714 + 1},">0")', "int", ans=5)],
           [SP("Readable?"), None, None, None, CHK(f'=IF(@F{_b714 + 3}<=5,"✔ 5 slices or fewer","✘ too many slices: use a bar chart")')]]
_sm = _zp[_zp.Sales / _zpt < 0.12]
I["3.7.14"] = [LV("Pie chart: fold the small slices into Other", _g3714, [
    ("Read the pie", f"5 zones; South-West is {_zp.Sales.iloc[0] / _zpt:.1%}"),
    ("Type 12% in @F1", f"{', '.join(_sm.Zone)} fold into Other ({_sm.Sales.sum() / _zpt:.1%}): fewer, bigger slices"),
    ("Type 0% in @F1", "Back to 5 slices: still ✔ readable"),
    ("Ask: 'Two zones are 12.7% and 10.1%. Can you tell which slice is bigger?'", "Barely: angles are hard to compare. If the exact order matters, use a bar chart"),
], reset="Reset: 0% in @F1", cf=_CHK(f"@F{_b714 + 4}"),
    chart=dict(type="pie", cats=f"@B{_a714}:@B{_b714 + 1}", vals=[f"@F{_a714}:@F{_b714 + 1}"], title="Share of 2025 sales by zone", labels="pct", height=260))]

# ---------------------------------------------------------------- 3.7.15 doughnut: the centre label
_dfm = [("₦ millions", '"₦"0.0,,"m"'), ("Full ₦", '"₦"#,##0'), ("Orders count", None)]
_g3715 = [[SP("Centre label shows"), None, None, None, IN("₦ millions", span=2)],
          [SP("Zone to call out"), None, None, None, IN("South-West", span=2)],
          [None],
          [SP("Centre label"), None, None, None,
           OUT(f'=IF(@F1="Orders count",COUNTIFS(tSalesDM[date],">="&DATE(2025,1,1))&" orders",TEXT(SUM({{Sales:}}),IF(@F1="Full ₦",{_x(_dfm[1][1])},{_x(_dfm[0][1])})))', span=4,
               ans=f"₦{_zpt / 1e6:.1f}m")],
          [SP("Call-out"), None, None, None, OUT('=@F2&" "&TEXT(INDEX({Sales:},MATCH(@F2,{Zone:},0))/SUM({Sales:}),"0%")', span=4, ans=f"South-West {_zp.Sales.iloc[0] / _zpt:.0%}")],
          [None],
          [H("Zone", span=4), None, None, None, H("Sales", span=2)]]
_a715 = len(_g3715) + 1
for k in range(1, 6):
    _g3715.append([C(_zp.Zone.iloc[k - 1], span=4), None, None, None, OUT(f"={{Sales@{k}}}", "#,##0", span=2, ans=int(_zp.Sales.iloc[k - 1]))])
_b715 = len(_g3715)
I["3.7.15"] = [LV("Doughnut: put the total in the hole", _g3715, [
    ("Read @F4 and @F5", f"₦{_zpt / 1e6:.1f}m in the centre, South-West {_zp.Sales.iloc[0] / _zpt:.0%} as the call-out. The chart title follows @F4"),
    ("Change @F1 to Full ₦", f"₦{int(_zpt):,}: too long for the hole. Short labels fit"),
    ("Change @F1 to Orders count", "80 orders: the centre can carry a different number from the ring"),
    ("Change @F2 to North-West", f"North-West {_zp.set_index('Zone').loc['North-West', 'Sales'] / _zpt:.0%}: point the reader at one slice"),
], reset="Reset: ₦ millions in @F1; South-West in @F2", dv=[("@F1", [d[0] for d in _dfm]), ("@F2", list(_zp.Zone))],
    chart=dict(type="doughnut", cats=f"@B{_a715}:@B{_b715}", vals=[f"@F{_a715}:@F{_b715}"], title_ref="@F4", labels="pct", height=260))]

# ---------------------------------------------------------------- 3.7.16 scatter: drop one point, watch r
_cp = B("3.7.16")
_cps = ["(none)"] + list(_cp.Campaign)
_w = '({Campaign:}<>@$F$1)'
_g3716 = [[SP("Leave out campaign"), None, None, None, IN("(none)", span=3)],
          [None],
          [SP("Points used"), None, None, None, OUT(f"=SUMPRODUCT(--{_w})", "int", ans=8)],
          [SP("Correlation r"), None, None, None,
           OUT(f"=(@F3*SUMPRODUCT({_w}*{{Spend:}}*{{Sales:}})-SUMPRODUCT({_w}*{{Spend:}})*SUMPRODUCT({_w}*{{Sales:}}))/SQRT((@F3*SUMPRODUCT({_w}*{{Spend:}}^2)-SUMPRODUCT({_w}*{{Spend:}})^2)"
               f"*(@F3*SUMPRODUCT({_w}*{{Sales:}}^2)-SUMPRODUCT({_w}*{{Sales:}})^2))", "dec2", ans=float(_np7.corrcoef(_cp.Spend, _cp.Sales)[0, 1]))],
          [SP("Check (all 8, CORREL)"), None, None, None, OUT("=CORREL({Spend:},{Sales:})", "dec2", ans=float(_np7.corrcoef(_cp.Spend, _cp.Sales)[0, 1]))],
          [SP("Strength"), None, None, None, OUT('=IF(ABS(@F4)>=0.7,"strong",IF(ABS(@F4)>=0.4,"moderate","weak"))&IF(@F4>0," positive"," negative")', span=3, ans="strong positive")],
          [SP("Sales per ₦1 of spend (that campaign)"), None, None, None,
           OUT('=IF(@F1="(none)","",INDEX({Sales:},MATCH(@F1,{Campaign:},0))/INDEX({Spend:},MATCH(@F1,{Campaign:},0)))', "dec2", ans="")]]
_rr = {n: _np7.corrcoef(_cp.Spend[_cp.Campaign != n], _cp.Sales[_cp.Campaign != n])[0, 1] for n in _cp.Campaign}
_hiR, _loR = max(_rr, key=_rr.get), min(_rr, key=_rr.get)
_ci = _cp.set_index("Campaign")
I["3.7.16"] = [LV("Scatter: leave one point out and watch r", _g3716, [
    ("Read r with all 8", f"{_np7.corrcoef(_cp.Spend, _cp.Sales)[0, 1]:.2f}: strong positive, the same as CORREL"),
    (f"Change @F1 to {_loR}", f"r falls to {_rr[_loR]:.2f}: one big-spend point was carrying much of the pattern"),
    (f"Change @F1 to {_hiR}", f"r rises to {_rr[_hiR]:.2f}: it sat below the trend. Its sales per ₦1 is {_ci.loc[_hiR, 'Sales'] / _ci.loc[_hiR, 'Spend']:.2f}"),
    ("Ask: 'With 8 points, how much should we trust r?'", "Carefully: one campaign moves it a lot. Look at the scatter, not only the number, and remember correlation is not causation"),
], reset="Reset: (none) in @F1", dv=[("@F1", _cps)],
    chart=dict(type="scatter", cats="{Spend:}", vals=["{Sales:}"], title="Spend vs sales, 8 campaigns", trend=True, x_title="Spend (₦)", y_title="Sales (₦)", y_fmt="#,##0", height=260))]

# ---------------------------------------------------------------- 3.7.17 combo: why a secondary axis?
_cm = B("3.7.17")
_g3717 = [[SP("Month"), None, None, None, IN("Mar", span=2)],
          [SP("Left axis maximum (₦)"), None, None, None, IN(5000000, "#,##0", span=2)],
          [SP("Right axis maximum (margin)"), None, None, None, IN(0.2, "pct")],
          [None],
          [SP("Sales / margin that month"), None, None, None, OUT("=INDEX({Sales:},MATCH(@F1,{Month:},0))", "#,##0", span=2, ans=int(_cm.set_index("Month").loc["Mar", "Sales"])), None,
           OUT("=INDEX({Margin:},MATCH(@F1,{Month:},0))", "pct1", span=2, ans=float(_cm.set_index("Month").loc["Mar", "Margin"]))],
          [SP("Margin line height, one shared axis"), None, None, None, OUT("=@H5/@F2", "0.0000000%", span=2, ans=float(_cm.set_index("Month").loc["Mar", "Margin"] / 5e6))],
          [SP("Margin line height, secondary axis"), None, None, None, OUT("=@H5/@F3", "pct", span=2, ans=float(_cm.set_index("Month").loc["Mar", "Margin"] / 0.2))],
          [SP("Verdict"), None, None, None, CHK('=IF(@F6<0.01,"✘ on one axis the margin line is flat on the floor: use the secondary axis","✔ visible")', ans="✘ on one axis the margin line is flat on the floor: use the secondary axis")],
          [None],
          [H("Month", span=2), None, H("Sales", span=2), None, H("Margin", span=2)]]
_a717 = len(_g3717) + 1
for k in range(1, 7):
    _g3717.append([C(_cm.Month.iloc[k - 1], span=2), None, OUT(f"={{Sales@{k}}}", "#,##0", span=2, ans=int(_cm.Sales.iloc[k - 1])), None,
                   OUT(f"={{Margin@{k}}}", "pct1", span=2, ans=float(_cm.Margin.iloc[k - 1]))])
_b717 = len(_g3717)
_mmax = _cm.iloc[int(_cm.Margin.idxmax())]
_smin = _cm.iloc[int(_cm.Sales.idxmin())]
assert _smin.Month == _mmax.Month
I["3.7.17"] = [LV("Combo chart: why the margin needs its own axis", _g3717, [
    ("Read @F6 and @F7 for Mar", f"Shared axis: {_mmax.Margin / 5e6:.7%} of the height, invisible. Secondary axis: {_mmax.Margin / 0.2:.0%}"),
    ("Ask: 'Which month has the best margin, and which the lowest sales?'", f"{_mmax.Month} for both ({_mmax.Margin:.1%}, ₦{int(_smin.Sales):,}): the combo shows the trade-off at a glance"),
    ("Change @F1 to Apr", f"Margin {_cm.set_index('Month').loc['Apr', 'Margin']:.1%}: the lowest month"),
    ("Type 0.5 in @F3", "The line squashes to the bottom half: set the right axis to fit the data, and label both axes"),
], reset="Reset: Mar in @F1; 5,000,000 in @F2; 20% in @F3", dv=[("@F1", list(_cm.Month))], cf=_CHK("@F8"),
    chart=dict(type="column", cats=f"@B{_a717}:@B{_b717}", vals=[f"@D{_a717}:@D{_b717}"], names=["Sales"], title="Sales (columns) and margin (line, right axis)",
               combo=dict(vals=f"@F{_a717}:@F{_b717}", name="Margin", y2=True, axis="Margin"), y_fmt="#,##0", height=260))]

# ---------------------------------------------------------------- 3.7.18 waterfall: the stacked-column method, live
_wf = B("3.7.18")
_amt = list(_wf.Amount)
_g3718 = [[SP("Staff"), None, None, None, IN(int(-_amt[2]), "#,##0", span=2)],
          [SP("Rent"), None, None, None, IN(int(-_amt[3]), "#,##0", span=2)],
          [SP("Logistics"), None, None, None, IN(int(-_amt[4]), "#,##0", span=2)],
          [None],
          [H("Step", span=3), None, None, H("Amount", span=2), None, H("Base (hidden)", span=2), None, H("Down", span=2), None, H("Total", span=2)]]
_a718 = len(_g3718) + 1
_steps = list(_wf.Step)
_rev, _cogs = int(_amt[0]), int(_amt[1])
run = _rev
for i, st in enumerate(_steps):
    r = len(_g3718) + 1
    if i == 0:
        am = f"={{Amount@1}}"; base = "=0"; down = "=0"; tot = f"=@E{r}"
        va = (_rev, 0, 0, _rev)
    elif i == len(_steps) - 1:
        am = f"=SUM(@E{_a718}:@E{r - 1})"; base = "=0"; down = "=0"; tot = f"=MAX(0,@E{r})"
        p = _rev + _cogs + sum(_amt[2:5])
        va = (int(p), 0, 0, int(max(0, p)))
    else:
        am = f"={{Amount@2}}" if i == 1 else f"=-@F{i - 1}"
        base = f"=SUM(@E{_a718}:@E{r})"; down = f"=-@E{r}"; tot = "=0"
        run += _amt[i]
        va = (int(_amt[i]), int(run), int(-_amt[i]), 0)
    _g3718.append([C(st, span=3), None, None, OUT(am, "#,##0", span=2, ans=va[0]), None, OUT(base, "#,##0", span=2, ans=va[1]), None,
                   OUT(down, "#,##0", span=2, ans=va[2]), None, OUT(tot, "#,##0", span=2, ans=va[3])])
_b718 = len(_g3718)
_g3718 += [[None], [SP("Profit margin"), None, None, None, OUT(f"=@E{_b718}/@E{_a718}", "pct1", ans=float(_amt[-1] / _rev))],
           [SP("Still profitable?"), None, None, None, CHK(f'=IF(@E{_b718}>0,"✔ profit ₦"&TEXT(@E{_b718},"#,##0"),"✘ a loss of ₦"&TEXT(-@E{_b718},"#,##0"))', ans=f"✔ profit ₦{int(_amt[-1]):,}")]]
_be = _rev + _cogs - int(-_amt[3]) - int(-_amt[4])
I["3.7.18"] = [LV("Waterfall: revenue down to profit (the stacked-column method)", _g3718, [
    ("Read the chart", f"Revenue ₦{_rev:,} steps down to profit ₦{int(_amt[-1]):,} ({_amt[-1] / _rev:.1%}). The base series is white, so the red steps float"),
    ("Type 1200000 in @F1 (staff costs rise)", f"Profit falls to ₦{int(_amt[-1] - (1200000 + _amt[2])):,}: every cost bar is a lever"),
    (f"Ask: 'How high can staff costs go before we make a loss?' Type {_be:,} in @F1", "Profit ₦0: the break-even point"),
    ("Ask: 'Why not use Insert > Waterfall?'", "Use it in Excel 2016 or later (the PRACTICAL above). This stacked method works in any version, and shows how the chart is built"),
], reset=f"Reset: {int(-_amt[2]):,} in @F1; {int(-_amt[3]):,} in @F2; {int(-_amt[4]):,} in @F3", cf=_CHK(f"@F{_b718 + 3}"),
    chart=dict(type="column", subtype="stacked", cats=f"@B{_a718}:@B{_b718}", vals=[f"@G{_a718}:@G{_b718}", f"@I{_a718}:@I{_b718}", f"@K{_a718}:@K{_b718}"],
               names=["Base", "Down", "Total"], colors=["#FFFFFF", "#C0392B", "#2E8B8B"], title="Revenue to profit, Jan-Jun 2025", y_fmt="#,##0", legend=True, height=270))]

# ---------------------------------------------------------------- 3.7.19 funnel: find the leak, fix it
_fu = B("3.7.19")
_g3719 = [[SP("Improve view → cart by (points)"), None, None, None, IN(0, "pct")],
          [None],
          [H("Stage", span=4), None, None, None, H("Visitors", span=2), None, H("Step rate", span=2), None, H("Lost here", span=2)]]
_a719 = len(_g3719) + 1
_vis = list(_fu.Visitors)
for k in range(1, len(_fu) + 1):
    r = len(_g3719) + 1
    if k == 1:
        f = "={Visitors@1}"; rate = '=""'; lost = '=""'
        av = (_vis[0], "", "")
    elif k == 3:
        f = f"=ROUND(@F{r - 1}*({{Visitors@3}}/{{Visitors@2}}+@$F$1),0)"; rate = f"=@F{r}/@F{r - 1}"; lost = f"=@F{r - 1}-@F{r}"
        av = (_vis[2], _vis[2] / _vis[1], _vis[1] - _vis[2])
    elif k in (4, 5):
        f = f"=ROUND(@F{r - 1}*{{Visitors@{k}}}/{{Visitors@{k - 1}}},0)"; rate = f"=@F{r}/@F{r - 1}"; lost = f"=@F{r - 1}-@F{r}"
        av = (_vis[k - 1], _vis[k - 1] / _vis[k - 2], _vis[k - 2] - _vis[k - 1])
    else:
        f = f"={{Visitors@{k}}}"; rate = f"=@F{r}/@F{r - 1}"; lost = f"=@F{r - 1}-@F{r}"
        av = (_vis[k - 1], _vis[k - 1] / _vis[k - 2], _vis[k - 2] - _vis[k - 1])
    _g3719.append([C(_fu.Stage.iloc[k - 1], span=4), None, None, None, OUT(f, "#,##0", span=2, ans=int(av[0])), None,
                   OUT(rate, "pct", span=2, ans=(float(av[1]) if av[1] != "" else "")), None, OUT(lost, "#,##0", span=2, ans=(int(av[2]) if av[2] != "" else ""))])
_b719 = len(_g3719)
_rates = [_vis[i] / _vis[i - 1] for i in range(1, 5)]
_wk = int(_np7.argmin(_rates)) + 1
_g3719 += [[None],
           [SP("Weakest step"), None, None, None, OUT(f'=INDEX(@B{_a719}:@B{_b719},MATCH(MIN(@H{_a719 + 1}:@H{_b719}),@H{_a719}:@H{_b719},0))', span=4, ans=_fu.Stage.iloc[_wk])],
           [SP("Paid customers"), None, None, None, OUT(f"=@F{_b719}", "#,##0", span=2, ans=_vis[4]), None, OUT(f'="+"&TEXT(@F{_b719}-{{Visitors@5}},"#,##0")&" vs today"', span=3, ans="+0 vs today")]]
_s3 = int(_vis[1] * (_vis[2] / _vis[1] + 0.10) + 0.5)
_s4 = int(_s3 * _vis[3] / _vis[2] + 0.5)
_p10 = int(_s4 * _vis[4] / _vis[3] + 0.5)
assert _wk == 2
I["3.7.19"] = [LV("Funnel: find the leak, then fix it", _g3719, [
    ("Read the step rates", f"The weakest step is '{_fu.Stage.iloc[_wk]}': only {_rates[1]:.0%} of product viewers add to cart"),
    ("Ask: 'Where would you spend effort first?'", f"On the weakest step: {_vis[1] - _vis[2]:,} people looked at a product and left"),
    ("Type 10% in @F1", f"Paid rises to {_p10:,} (+{_p10 - _vis[4]:,}) without one extra visitor: the later rates carry the gain down"),
    ("Ask: 'Why a funnel, not a pie?'", "The stages are steps in order, each a subset of the one before: a funnel shows the drop at every step"),
], reset="Reset: 0% in @F1", chart=dict(type="bar", cats=f"@B{_a719}:@B{_b719}", vals=[f"@F{_a719}:@F{_b719}"], title="SuperMart Online funnel, March 2025", labels=True, y_fmt="#,##0", height=250))]

# ---------------------------------------------------------------- 3.7.20 treemap thinking: stores inside a zone
_tm = B("3.7.20")
_tmz = _tm.groupby("Zone").Sales.sum()
_g3720 = [[SP("Zone"), None, None, None, IN("South-West", span=2)],
          [None],
          [H("Store", span=3), None, None, H("Zone", span=2), None, H("Share of zone", span=2), None, H("Box size (share of all)", span=4)]]
_a720 = len(_g3720) + 1
for k in range(1, len(_tm) + 1):
    r = len(_g3720) + 1
    z, v = _tm.Zone.iloc[k - 1], _tm.Sales.iloc[k - 1]
    _g3720.append([C(_tm.Store.iloc[k - 1], span=3), None, None, OUT(f"={{Zone@{k}}}", span=2, ans=z), None,
                   OUT(f'=IF(@E{r}=@$F$1,{{Sales@{k}}}/SUMIFS({{Sales:}},{{Zone:}},@$F$1),"")', "pct", span=2, ans=(float(v / _tmz[z]) if z == "South-West" else "")), None,
                   BAR(f'=REPT(IF(@E{r}=@$F$1,"█","░"),ROUND(40*{{Sales@{k}}}/SUM({{Sales:}}),0))', span=4, ans=("█" if z == "South-West" else "░") * int(40 * v / _tm.Sales.sum() + 0.5))])
_b720 = len(_g3720)
_g3720 += [[None], [SP("Zone total / share of all"), None, None, None, OUT("=SUMIFS({Sales:},{Zone:},@F1)", "#,##0", span=2, ans=int(_tmz["South-West"])), None,
                    OUT("=@F{0}/SUM({{Sales:}})".format(_b720 + 2), "pct", span=2, ans=float(_tmz["South-West"] / _tm.Sales.sum()))]]
_sw3 = _tm[_tm.Zone == "South-West"]
I["3.7.20"] = [LV("Treemap thinking: the size of the group and what is inside", _g3720, [
    ("Read South-West", f"Its {len(_sw3)} stores make {_tmz['South-West'] / _tm.Sales.sum():.0%} of all sales; Lekki alone is {_sw3.Sales.max() / _tmz['South-West']:.0%} of the zone"),
    ("Change @F1 to North-Central", f"Wuse is {_tm.set_index('Store').loc['Wuse', 'Sales'] / _tmz['North-Central']:.0%} of its zone, but the whole zone is only {_tmz['North-Central'] / _tm.Sales.sum():.0%} of sales"),
    ("Change @F1 to North-West", "One store = 100% of its zone: a treemap box with nothing inside"),
    ("Ask: 'When is a treemap a bad idea?'", "When boxes are close in size: areas are hard to compare. Use it for the big picture, then a bar chart for detail"),
], reset="Reset: South-West in @F1", dv=[("@F1", sorted(_tm.Zone.unique()))])]

# ---------------------------------------------------------------- 3.7.21 histogram: live bins
_sc = B("3.7.21")
_g3721 = [[SP("Underflow bin (≤)"), None, None, None, IN(50, "int")],
          [SP("Bin width"), None, None, None, IN(10, "int")],
          [None],
          [H("Bin", span=3), None, None, H("Students", span=2), None, H("", span=6)]]
_a721 = len(_g3721) + 1
_edges = lambda U, W, j: (U + W * (j - 1), U + W * j)
for j in range(0, 6):
    r = len(_g3721) + 1
    if j == 0:
        lab = '="≤"&@$F$1'; cnt = '=COUNTIF({Total:},"<="&@$F$1)'
        la, cv = "≤50", int((_sc.Total <= 50).sum())
    else:
        lab = f'="("&(@$F$1+@$F$2*{j - 1})&", "&(@$F$1+@$F$2*{j})&"]"'
        cnt = f'=COUNTIFS({{Total:}},">"&(@$F$1+@$F$2*{j - 1}),{{Total:}},"<="&(@$F$1+@$F$2*{j}))'
        a, b = _edges(50, 10, j)
        la, cv = f"({a}, {b}]", int(((_sc.Total > a) & (_sc.Total <= b)).sum())
    _g3721.append([OUT(lab, span=3, ans=la), None, None, OUT(cnt, "int", span=2, ans=cv), None, BAR(f'=REPT("█",@E{r})', span=6, ans="█" * cv)])
_b721 = len(_g3721)
_g3721 += [[None],
           [SP("Students counted"), None, None, None, OUT(f"=SUM(@E{_a721}:@E{_b721})", "int", ans=len(_sc))],
           [SP("All 50 in a bin?"), None, None, None, CHK(f'=IF(@F{_b721 + 2}=COUNT({{Total:}}),"✔ yes","✘ "&(COUNT({{Total:}})-@F{_b721 + 2})&" scores fall above the last bin: widen the bins")')],
           [SP("Tallest bin"), None, None, None, OUT(f'=INDEX(@B{_a721}:@B{_b721},MATCH(MAX(@E{_a721}:@E{_b721}),@E{_a721}:@E{_b721},0))&" ("&MAX(@E{_a721}:@E{_b721})&")"', span=3, ans="(50, 60] (17)")]]
_c5 = lambda U, W: [int((_sc.Total <= U).sum())] + [int(((_sc.Total > U + W * (j - 1)) & (_sc.Total <= U + W * j)).sum()) for j in range(1, 6)]
_w5 = _c5(50, 5)
_lab5 = ["≤50"] + [f"({50 + 5 * (j - 1)}, {50 + 5 * j}]" for j in range(1, 6)]
I["3.7.21"] = [LV("Histogram: change the bins, change the story", _g3721, [
    ("Read the bins", "≤50, then bands of 10: the tallest is (50, 60] with 17, as in the PRACTICAL above. The chart redraws"),
    ("Change @F2 to 5", f"Narrower bins: the tallest is {_lab5[int(_np7.argmax(_w5))]} ({max(_w5)}), but ✘ {len(_sc) - sum(_w5)} scores fall above the last bin"),
    ("Change @F2 to 20", "Only 3 useful bars: too wide, the shape disappears"),
    ("Ask: 'Which bin width tells the truth?'", "None is 'the' truth: pick one that shows the shape without noise (10 for exam marks), and say what it is"),
], reset="Reset: 50 in @F1; 10 in @F2", cf=_CHK(f"@F{_b721 + 3}"),
    chart=dict(type="column", cats=f"@B{_a721}:@B{_b721}", vals=[f"@E{_a721}:@E{_b721}"], title="Students per bin", labels=True, height=250))]

# ---------------------------------------------------------------- 3.7.22 box and whisker: five numbers, live
_bx = B("3.7.22")
_mk = '(((@$F$1="All")+({Ward:}=@$F$1))>0)'
_q = lambda d: list(_np7.percentile(d, [0, 25, 50, 75, 100]))
_qa = _q(_bx.LOS)
_fa = _qa[3] + 1.5 * (_qa[3] - _qa[1])
_g3722 = [[SP("Ward"), None, None, None, IN("All", span=2)],
          [None],
          [SP("Patients"), None, None, None, OUT(f"=SUMPRODUCT(--{_mk})", "int", ans=len(_bx))],
          [SP("Min"), None, None, None, OUT(f"=MIN(IF({_mk},{{LOS:}}))", "dec1", ans=_qa[0], dyn=True)],
          [SP("Q1"), None, None, None, OUT(f"=QUARTILE.INC(IF({_mk},{{LOS:}}),1)", "dec1", ans=_qa[1], dyn=True)],
          [SP("Median"), None, None, None, OUT(f"=MEDIAN(IF({_mk},{{LOS:}}))", "dec1", ans=_qa[2], dyn=True)],
          [SP("Q3"), None, None, None, OUT(f"=QUARTILE.INC(IF({_mk},{{LOS:}}),3)", "dec1", ans=_qa[3], dyn=True)],
          [SP("Max"), None, None, None, OUT(f"=MAX(IF({_mk},{{LOS:}}))", "dec1", ans=_qa[4], dyn=True)],
          [SP("Outlier fence (Q3 + 1.5 × IQR)"), None, None, None, OUT("=@F7+1.5*(@F7-@F5)", "dec1", ans=_fa)],
          [SP("Outliers (dots above the whisker)"), None, None, None, OUT(f"=SUMPRODUCT({_mk}*({{LOS:}}>@F9))", "int", ans=int((_bx.LOS > _fa).sum()))],
          [SP("Top of the whisker"), None, None, None, OUT(f"=MAX(IF({_mk}*({{LOS:}}<=@F9),{{LOS:}}))", "dec1", ans=float(_bx.LOS[_bx.LOS <= _fa].max()), dyn=True)],
          [None],
          [SP("The box, 1 character = 1 day"), None, None, None,
           OUT('=REPT(" ",ROUND(@F4,0))&"├"&REPT("─",ROUND(@F5-@F4,0))&"["&REPT("▒",ROUND(@F6-@F5,0))&"|"&REPT("▒",ROUND(@F7-@F6,0))&"]"&REPT("─",ROUND(@F11-@F7,0))&"┤"&REPT(" ",ROUND(@F8-@F11,0))&IF(@F10>0,"•","")', span=8,
               ans=" " * round(_qa[0]) + "├" + "─" * round(_qa[1] - _qa[0]) + "[" + "▒" * round(_qa[2] - _qa[1]) + "|" + "▒" * round(_qa[3] - _qa[2]) + "]" + "─" * round(float(_bx.LOS[_bx.LOS <= _fa].max()) - _qa[3]) + "┤"
               + " " * round(_qa[4] - float(_bx.LOS[_bx.LOS <= _fa].max())) + ("•" if (_bx.LOS > _fa).sum() else ""))]]
_mh = _q(_bx.LOS[_bx.Ward == "Mahogany"])
_ir = _q(_bx.LOS[_bx.Ward == "Iroko"])
I["3.7.22"] = [LV("Box and whisker: five numbers and the outliers", _g3722, [
    ("Read All wards", f"Median {_qa[2]:.0f} days, box {_qa[1]:.0f}-{_qa[3]:.0f}; {int((_bx.LOS > _fa).sum())} stays above the {_fa:.1f}-day fence show as dots"),
    ("Change @F1 to Mahogany", f"Median {_mh[2]:.0f}, box {_mh[1]:.1f}-{_mh[3]:.1f}: a much wider box, and no outliers, because long stays are normal there"),
    ("Change @F1 to Iroko", f"A tight box ({_ir[1]:.1f}-{_ir[3]:.1f}): stays are predictable"),
    (f"Ask: 'Why are the {int((_bx.LOS > _fa).sum())} dots in All not dots in Mahogany?'", "An outlier is unusual for its group: a 16-day stay is odd hospital-wide but typical for Mahogany"),
    ("Note", "These use QUARTILE.INC (as in the tasks above). Excel's chart defaults to Exclusive median, so its box can differ slightly: Format Data Series > Inclusive median matches these"),
], reset="Reset: All in @F1", dv=[("@F1", ["All"] + sorted(_bx.Ward.unique()))])]

# ---------------------------------------------------------------- 3.7.23 sparklines: own scale or shared?
_sp = B("3.7.23")
_mons = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
_gmax = int(_sp[_mons].values.max())
_bars8 = "▁▂▃▄▅▆▇█"
_g3723 = [[SP("Scale"), None, None, None, IN("Each store's own", span=3)],
          [None],
          [H("Store", span=3), None, None, H("Jan → Jun", span=3), None, None, H("Best month", span=2), None, H("Jun vs Jan", span=2)]]
_a723 = len(_g3723) + 1
_gm = "MAX(" + ",".join(f"MAX({{{m}:}})" for m in _mons) + ")"


def _spk(row, scale):
    return "".join(_bars8[int(7 * v / scale + 0.5)] if scale else _bars8[0] for v in row)


for k in range(1, len(_sp) + 1):
    r = len(_g3723) + 1
    row = [int(_sp[m].iloc[k - 1]) for m in _mons]
    rng = f"{{Jan@{k}}}:{{Jun@{k}}}"
    sc = f'IF(@$F$1="Same for all",{_gm},MAX({rng}))'
    f = "=" + "&".join(f'MID("{_bars8}",1+ROUND(7*{{{m}@{k}}}/{sc},0),1)' for m in _mons)
    _g3723.append([C(_sp.Store.iloc[k - 1], span=3), None, None, OUT(f, span=3, ans=_spk(row, max(row))), None, None,
                   OUT(f'=INDEX({_arr(_mons)},MATCH(MAX({rng}),{rng},0))', span=2, ans=_mons[row.index(max(row))]), None,
                   CHK(f'=IF({{Jun@{k}}}>{{Jan@{k}}},"✔ up","✘ down")', ans="✔ up" if row[5] > row[0] else "✘ down")])
_b723 = len(_g3723)
_up = int((_sp.Jun > _sp.Jan).sum())
_flat = [st for st, mx in zip(_sp.Store, _sp[_mons].max(axis=1)) if mx < 0.25 * _gmax]
_g3723 += [[None], [SP("Stores ending June above January"), None, None, None, OUT(f'=COUNTIF(@J{_a723}:@J{_b723},"✔*")&" of {len(_sp)}"', ans=f"{_up} of {len(_sp)}")]]
I["3.7.23"] = [LV("Sparklines: each store's own scale, or one shared scale?", _g3723, [
    ("Read the text sparklines", f"Every store reaches a full bar: on its own scale, each row's best month looks equally big"),
    ("Change @F1 to Same for all", f"Small stores flatten ({', '.join(_flat)}): now the heights compare across rows"),
    ("Read @F" + str(_b723 + 2), f"{_up} of {len(_sp)}: the same answer as the PRACTICAL above"),
    ("Ask: 'Which setting do Excel sparklines use by default?'", "Each its own (Automatic for each sparkline). Use Sparkline > Axis > Same for all when rows should be compared"),
], reset="Reset: Each store's own in @F1", dv=[("@F1", ["Each store's own", "Same for all"])], cf=_CHK(f"@J{_a723}:@J{_b723}"))]


# ============================================================================================================== 3.8
_SL = B("3.8.9")
_TMx = B("3.8.11")
_TMx["m"] = pd.to_datetime(_TMx.OrderDate).dt.month
_K8 = B("3.8.7")

# ---------------------------------------------------------------- 3.8.1 dashboard or report?
_rows381 = [("Fits on one screen, no scrolling", "Dashboard", "Answers a few questions at a glance"),
            ("Forty pages of tables for the auditors", "Report", "Detail for reference, not a glance"),
            ("KPI cards with a comparison to target", "Dashboard", "Number + context = instant reading"),
            ("Every transaction listed for the month", "Report", "Detail belongs in a report or a drill-down"),
            ("Slicers so each manager sees their zone", "Dashboard", "Interactive filtering"),
            ("Monthly narrative explaining each variance", "Report", "Words and depth, read slowly")]
_g381, _n381 = quiz(_rows381, head=("Feature", "Dashboard or Report?", "Check", "Why"))
I["3.8.1"] = [LV("Dashboard or report?", _g381, [
    ("Read each feature. The class says Dashboard or Report", "A tick or the right answer, and why"),
    ("Ask: 'What is the 5-second test?'", "Show the dashboard for 5 seconds: can someone say the main message? If not, simplify"),
    ("Ask: 'Where does the detail go, then?'", "Behind it: a drill-down (3.8.13) or a separate report sheet"),
], reset=f"Reset: select @F2:@F{_n381} and press Delete", dv=[(f"@F2:@F{_n381}", ["Dashboard", "Report"])], cf=_CHK(f"@H2:@H{_n381}"))]

# ---------------------------------------------------------------- 3.8.2 design linter
_g382 = [[SP("Most important KPI placed"), None, None, None, IN("Bottom-right", span=2)],
         [SP("Colours used for data"), None, None, None, IN(7, "int")],
         [SP("3-D charts"), None, None, None, IN(1, "int")],
         [SP("Two zone charts share one scale?"), None, None, None, IN("No")],
         [SP("Charts on the screen"), None, None, None, IN(9, "int")],
         [None],
         [SP("Reading order"), None, None, None, CHK('=IF(@F1="Top-left","✔ top-left, where the eye starts","✘ move it top-left: people read a screen like a page")')],
         [SP("Colour"), None, None, None, CHK('=IF(@F2<=3,"✔ calm","✘ "&@F2&" colours: use grey + one brand colour (+ red/green for good/bad)")')],
         [SP("3-D"), None, None, None, CHK('=IF(@F3=0,"✔ flat","✘ 3-D distorts sizes: make it flat")')],
         [SP("Scales"), None, None, None, CHK('=IF(@F4="Yes","✔ comparable","✘ different scales make small look big: fix both axes the same")')],
         [SP("Amount"), None, None, None, CHK('=IF(@F5<=6,"✔ focused","✘ "&@F5&" charts: keep 4-6 that answer the questions")')],
         [None],
         [SP("Score"), None, None, None, OUT('=COUNTIF(@F7:@F11,"✔*")&" / 5"', ans="0 / 5")]]
I["3.8.2"] = [LV("Design linter: score a dashboard", _g382, [
    ("Read the score", "0 / 5: a cluttered first draft"),
    ("Change @F1 to Top-left and @F3 to 0", "2 / 5: placement and flat charts are quick wins"),
    ("Type 3 in @F2 and 5 in @F5; change @F4 to Yes", "5 / 5: fewer colours, fewer charts, one scale"),
    ("Ask: 'Which fix makes the biggest difference?'", "Usually removing things: fewer charts and colours let the message stand out"),
], reset="Reset: Bottom-right in @F1; 7 in @F2; 1 in @F3; No in @F4; 9 in @F5", dv=[("@F1", ["Top-left", "Top-right", "Bottom-left", "Bottom-right"]), ("@F4", ["Yes", "No"])],
    cf=_CHK("@F7:@F11"))]

# ---------------------------------------------------------------- 3.8.3 audience planner
_aud = ["CEO", "Zone manager", "Finance", "Store staff"]
_plan = {"Question": ["Are we growing and on target?", "Which of my stores needs help?", "Do the numbers tie and margins hold?", "Did we hit today's target?"],
         "Decision": ["Where to invest next quarter", "Where to send stock and staff", "Approve the month-end figures", "Push a promotion this afternoon"],
         "Key KPI": ["Sales vs target, growth on last year", "Sales by store, return rate", "Gross margin, reconciliation to source", "Today's sales vs daily target"],
         "Refresh": ["Monthly", "Weekly", "Monthly, after close", "Daily"],
         "Detail": ["Lowest: 4 cards, 2 charts", "Medium: store table with drill-down", "High: tables that tie to the ledger", "Lowest: one number and a bar"]}
_g383 = [[SP("Audience"), None, None, None, IN("CEO", span=2)], [None]]
for i, (k, v) in enumerate(_plan.items()):
    _g383.append([SP(k), None, None, None, OUT(f"=INDEX({_arr(v)},MATCH(@F1,{_arr(_aud)},0))", span=8, ans=v[0])])
_g383 += [[None], [SP("Questions you plan to answer"), None, None, None, IN(3, "int")],
          [SP("Focused?"), None, None, None, CHK(f'=IF(@F{len(_g383) + 2}<=5,"✔ a few clear questions","✘ too many: split into two dashboards or cut")')]]
_qrow = len(_g383) - 1
I["3.8.3"] = [LV("Plan first: audience → question → decision", _g383, [
    ("Read the plan for the CEO", "A monthly, low-detail view: growth and target"),
    ("Change @F1 to Zone manager, then Store staff", "Different question, decision, refresh and detail: one dashboard rarely suits everyone"),
    (f"Type 9 in @F{_qrow}", "✘ too many questions: a dashboard answers a few well"),
    ("Ask: 'Which line do people skip, and why does it matter most?'", "The decision: if no decision changes, the dashboard is decoration"),
], reset=f"Reset: CEO in @F1; 3 in @F{_qrow}", dv=[("@F1", _aud)], cf=_CHK(f"@F{_qrow + 1}"))]

# ---------------------------------------------------------------- 3.8.4 the grid calculator
_g384 = [[SP("Dashboard columns (B:Q = 16)"), None, None, None, IN(16, "int")],
         [SP("Gap between cards (columns)"), None, None, None, IN(1, "int")],
         [SP("KPI cards in row 1"), None, None, None, IN(4, "int")],
         [None],
         [SP("Card width (columns)"), None, None, None, OUT("=(@F1-(@F3-1)*@F2)/@F3", "0.00", ans=3.25)],
         [SP("Fits the grid exactly?"), None, None, None, CHK('=IF(@F5=INT(@F5),"✔ whole columns: cards line up","✘ "&TEXT(@F5,"0.00")&" columns: change the gap or the number of cards")')],
         [SP("Cards sit in"), None, None, None,
          OUT('=IF(@F5<>INT(@F5),"(not a whole number)",TEXTJOIN(", ",TRUE,IF(SEQUENCE(@F3)<=@F3,CHAR(65+1+(SEQUENCE(@F3)-1)*(@F5+@F2))&":"&CHAR(65+(SEQUENCE(@F3)-1)*(@F5+@F2)+@F5),"")))',
              span=8, ans="(not a whole number)", dyn=True)]]
I["3.8.4"] = [LV("Grid calculator: cards that line up", _g384, [
    ("Read the result", "4 cards, gap 1: 3.25 columns each. ✘ the cards will not line up"),
    ("Change @F2 to 0", "4 columns each: B:E, F:I, J:M, N:Q. ✔"),
    ("Change @F2 to 1 and @F3 to 3", "(16-2)/3 = 4.67 ✘. Try 17 columns in @F1: 5 each, B:F, H:L, N:R"),
    ("Do it: select columns B:Q > width 3; hold Alt while dragging a chart", "Charts snap to the cell grid"),
], reset="Reset: 16 in @F1; 1 in @F2; 4 in @F3", cf=_CHK("@F6"))]

# ---------------------------------------------------------------- 3.8.5 which colour?
_cols5 = ["Grey", "Brand teal", "Red", "Green"]
_rows385 = [("Last year's bars, for context", "Grey", "Context should recede"),
            ("This year's sales line", "Brand teal", "The data you want seen"),
            ("A KPI 12% below target", "Red", "Red means bad, only bad"),
            ("A KPI above target", "Green", "Green means good"),
            ("Axis labels and gridlines", "Grey", "Support, not story"),
            ("The one zone you are talking about", "Brand teal", "Highlight one; grey the rest"),
            ("A decorative banner across the top", "Grey", "Never spend red/green on decoration")]
_g385, _n385 = quiz(_rows385, head=("Element", "Colour", "Check", "Rule"))
I["3.8.5"] = [LV("Colour system: grey, one brand colour, red/green for meaning", _g385, [
    ("Read each element. The class picks the colour in column F", "A tick or the right colour, and the rule"),
    ("Ask: 'Why not use red for the brand?'", "Then every chart looks like bad news: keep red and green for good and bad only"),
    ("Ask: 'About 1 in 12 men cannot tell red from green. What else marks good and bad?'", "▲▼ arrows, + and − signs, or words: never colour alone (3.8.16)"),
], reset=f"Reset: select @F2:@F{_n385} and press Delete", dv=[(f"@F2:@F{_n385}", _cols5)], cf=_CHK(f"@H2:@H{_n385}"))]

# ---------------------------------------------------------------- 3.8.6 type hierarchy check
_g386 = [[SP("Title size (pt)"), None, None, None, IN(18, "int")],
         [SP("KPI number size (pt)"), None, None, None, IN(14, "int")],
         [SP("Label size (pt)"), None, None, None, IN(14, "int")],
         [SP("Fonts used"), None, None, None, IN(3, "int")],
         [None],
         [SP("KPI number stands out?"), None, None, None, CHK('=IF(@F2>=@F1,"✔ the number is the biggest thing","✘ the KPI number should be the largest text (24 bold)")')],
         [SP("Labels quieter than titles?"), None, None, None, CHK('=IF(@F3<@F1,IF(@F3>=9,"✔ readable and quiet","✘ under 9 pt is hard to read"),"✘ labels as big as the title: no hierarchy")')],
         [SP("Fonts"), None, None, None, CHK('=IF(@F4<=2,"✔ consistent","✘ "&@F4&" fonts: use 1 or 2")')],
         [SP("Steps from label to KPI"), None, None, None, OUT('=@F3&" → "&@F1&" → "&@F2&" pt"', span=4, ans="14 → 18 → 14 pt")]]
I["3.8.6"] = [LV("Type hierarchy: what the eye reads first", _g386, [
    ("Read the checks", "✘ ✘ ✘: the KPI is small, labels are as loud as the title, too many fonts"),
    ("Type 24 in @F2", "✔ the number is now the biggest thing on the card"),
    ("Type 10 in @F3 and 1 in @F4", "✔ ✔: labels 10 → title 18 → KPI 24: a clear hierarchy"),
    ("Type 7 in @F3", "✘ too small: 9-10 pt is the floor for labels"),
], reset="Reset: 18 in @F1; 14 in @F2; 14 in @F3; 3 in @F4", cf=_CHK("@F6:@F8"))]

# ---------------------------------------------------------------- 3.8.7 KPI cards for any month range
_g387 = [[SP("From"), None, None, None, IN("Jan", span=2)],
         [SP("To"), None, None, None, IN("Jun", span=2)],
         [None],
         [H("Month", span=2), None, H("In range?", span=2)]]
_a387 = len(_g387) + 1
for k in range(1, 7):
    r = len(_g387) + 1
    _g387.append([C(_K8.Month.iloc[k - 1], span=2), None,
                  OUT(f'=IF(AND({k}>=MATCH(@$F$1,{{Month:}},0),{k}<=MATCH(@$F$2,{{Month:}},0)),1,0)', "int", span=2, ans=1)])
_b387 = len(_g387)
_rg = f"@D{_a387}:@D{_b387}"
_sH, _tH, _oH = int(_K8.Sales.sum()), int(_K8.Target.sum()), int(_K8.Orders.sum())
_g387 += [[None],
          [H("Sales", span=3), None, None, H("vs target", span=3), None, None, H("Orders", span=2), None, H("Avg order", span=3)],
          [OUT(f'="₦"&TEXT(SUMPRODUCT({_rg},{{Sales:}})/1000000,"0.0")&"m"', span=3, ans=f"₦{_sH / 1e6:.1f}m"), None, None,
           OUT(f'=IF(SUMPRODUCT({_rg})=0,"",IF(SUMPRODUCT({_rg},{{Sales:}})>=SUMPRODUCT({_rg},{{Target:}}),"▲ ","▼ ")&TEXT(SUMPRODUCT({_rg},{{Sales:}})/SUMPRODUCT({_rg},{{Target:}})-1,"+0%;-0%"))', span=3,
               ans=("▲ " if _sH >= _tH else "▼ ") + f"{_sH / _tH - 1:+.0%}"), None, None,
           OUT(f"=SUMPRODUCT({_rg},{{Orders:}})", "#,##0", span=2, ans=_oH), None,
           OUT(f'=IF(@H{_b387 + 3}=0,"","₦"&TEXT(SUMPRODUCT({_rg},{{Sales:}})/@H{_b387 + 3},"#,##0"))', span=3, ans=f"₦{_sH / _oH:,.0f}")],
          [N("Card label", span=3), None, None, OUT(f'="vs ₦"&TEXT(SUMPRODUCT({_rg},{{Target:}})/1000000,"0.0")&"m target"', span=3, ans=f"vs ₦{_tH / 1e6:.1f}m target"), None, None, N("orders", span=2), None, N("per order", span=3)]]
_cr = _b387 + 3
_q2 = _K8.iloc[3:6]
_f3 = _K8.iloc[1:3]
I["3.8.7"] = [LV("KPI cards: big number, label, comparison", _g387, [
    ("Read the four cards", f"₦{_sH / 1e6:.1f}m, ▼ {_sH / _tH - 1:+.0%} vs target (just short, so the card is red), {_oH} orders, ₦{_sH / _oH:,.0f} per order"),
    ("Change @F1 to Apr", f"Q2 only: ₦{_q2.Sales.sum() / 1e6:.1f}m, ▲ {_q2.Sales.sum() / _q2.Target.sum() - 1:+.0%} vs target: the card turns green"),
    ("Change @F1 to Feb and @F2 to Mar", f"▼ {_f3.Sales.sum() / _f3.Target.sum() - 1:+.0%}: the weak months on their own"),
    ("Ask: 'What makes a number a card and not just a number?'", "The label and the comparison: ₦3.6m means nothing until it says vs ₦6.0m target"),
    ("Do it: Insert > Shapes > Rectangle > formula bar: = then click a card cell", "The shape shows the live number"),
], reset="Reset: Jan in @F1; Jun in @F2", dv=[("@F1:@F2", list(_K8.Month))],
    cf=[(f"@E{_cr}", f'=LEFT(@E{_cr},1)="▲"', "good"), (f"@E{_cr}", f'=LEFT(@E{_cr},1)="▼"', "bad")])]

# ---------------------------------------------------------------- 3.8.8 which chart for which KPI?
_ct8 = ["Line", "Column + target line", "Doughnut", "Sorted bar", "Card only"]
_rows388 = [("Sales month by month (trend)", "Line", "Time on the x-axis"),
            ("Each month against its target", "Column + target line", "Bars for actuals, a line for the goal"),
            ("Share of sales by channel (3 parts)", "Doughnut", "Parts of one whole, total in the hole"),
            ("Eight stores ranked", "Sorted bar", "Ranking with readable labels"),
            ("Return rate this month", "Card only", "One number + comparison: no chart needed"),
            ("Orders per month (trend)", "Line", "Another trend over time")]
_g388, _n388 = quiz(_rows388, head=("KPI", "Chart", "Check", "Why"))
I["3.8.8"] = [LV("Which chart for which KPI?", _g388, [
    ("Read each KPI. The class picks the chart in column F", "A tick or the right chart, and why"),
    ("Ask: 'When is no chart the best chart?'", "A single number with its comparison: a card says it faster"),
    ("Ask: 'Doughnut for 8 stores?'", "No: too many parts. Use a sorted bar"),
], reset=f"Reset: select @F2:@F{_n388} and press Delete", dv=[(f"@F2:@F{_n388}", _ct8)], cf=_CHK(f"@H2:@H{_n388}"))]

# ---------------------------------------------------------------- 3.8.9 slicer simulator
_zl, _cl = ["(All)"] + sorted(_SL.Zone.unique()), ["(All)"] + sorted(_SL.Category.unique())
_cz = '((@$F$1="(All)")+(tSlice[Zone]=@$F$1)>0)'
_cc8 = '((@$F$2="(All)")+(tSlice[Category]=@$F$2)>0)'
_g389 = [[SP("Slicer: Zone"), None, None, None, IN("(All)", span=2)],
         [SP("Slicer: Category"), None, None, None, IN("(All)", span=2)],
         [None],
         [SP("Orders showing"), None, None, None, OUT(f"=SUMPRODUCT({_cz}*{_cc8})", "int", ans=len(_SL))],
         [SP("Sales showing"), None, None, None, OUT(f"=SUMPRODUCT({_cz}*{_cc8}*tSlice[Sales])", "#,##0", span=2, ans=int(_SL.Sales.sum()))],
         [SP("Biggest order showing"), None, None, None, OUT(f"=MAX(IF({_cz}*{_cc8},tSlice[Sales]))", "#,##0", span=2, ans=int(_SL.Sales.max()), dyn=True)],
         [SP("Status"), None, None, None, CHK('=IF(@F4=0,"✘ no data: this combination is empty (slicers grey such buttons out)","✔ "&@F4&" order(s)")')]]
_nw = _SL[_SL.Zone == "North-West"]
_swe = _SL[(_SL.Zone == "South-West") & (_SL.Category == "Electronics")]
I["3.8.9"] = [LV("Slicer simulator: click a button, the numbers follow", _g389, [
    ("Read the totals", f"(All): {len(_SL)} orders, ₦{int(_SL.Sales.sum()):,}"),
    ("Change @F1 to North-West", f"Only {len(_nw)} order shows, as in the PRACTICAL above"),
    ("Change @F1 to South-West and @F2 to Electronics", f"{len(_swe)} orders, ₦{int(_swe.Sales.sum()):,}: two slicers combine with AND"),
    ("Change @F1 to North-West and @F2 to Fashion", "✘ no data: in a real slicer that button is greyed out"),
], reset="Reset: (All) in @F1:@F2", dv=[("@F1", _zl), ("@F2", _cl)], cf=_CHK("@F7"))]

# ---------------------------------------------------------------- 3.8.10 report connections
_cats = sorted(_SL.Category.unique())
_tops = list(_SL.groupby("Store").Sales.sum().sort_values(ascending=False).index[:4])
_g3810 = [[SP("Zone slicer"), None, None, None, IN("South-West", span=2)],
          [SP("Connected to PivotTable 2?"), None, None, None, IN("No")],
          [None],
          [H("PivotTable 1: stores (connected)", span=4), None, None, None, H("Sales", span=2), None, H("PivotTable 2: by category", span=3), None, None, H("Sales", span=2)]]
_a810 = len(_g3810) + 1
_sw10 = _SL[_SL.Zone == "South-West"]
for k in range(4):
    r = len(_g3810) + 1
    st, ca = _tops[k], _cats[k]
    _st10 = sorted(_sw10.Store.unique())
    _g3810.append([OUT(f'=IFERROR(INDEX(SORT(UNIQUE(FILTER(tSlice[Store],tSlice[Zone]=@$F$1))),{k + 1}),"")', span=4, ans=_st10[k] if k < len(_st10) else "", dyn=True), None, None, None,
                   OUT(f'=IF(@B{r}="","",SUMIFS(tSlice[Sales],tSlice[Store],@B{r},tSlice[Zone],@$F$1))', "#,##0", span=2, ans=int(_sw10.Sales[_sw10.Store == _st10[k]].sum()) if k < len(_st10) else ""), None,
                   C(ca, span=3), None, None,
                   OUT(f'=IF(@$F$2="Yes",SUMIFS(tSlice[Sales],tSlice[Category],@H{r},tSlice[Zone],@$F$1),SUMIFS(tSlice[Sales],tSlice[Category],@H{r}))', "#,##0", span=2,
                       ans=int(_SL.Sales[_SL.Category == ca].sum()))])
_b810 = len(_g3810)
_g3810 += [[None], [SP("Both tell the same story?"), None, None, None,
                    CHK(f'=IF(@F2="Yes","✔ both follow the slicer","✘ PivotTable 2 still shows every zone: Report Connections > tick it")')]]
I["3.8.10"] = [LV("Report Connections: one slicer, two PivotTables", _g3810, [
    ("Read both tables", "PivotTable 1 shows South-West only; PivotTable 2 still shows every zone: ✘ the two disagree"),
    ("Change @F2 to Yes", f"Both follow the slicer: South-West Electronics ₦{int(_sw10.Sales[_sw10.Category == 'Electronics'].sum()):,}"),
    ("Change @F1 to South-East", "Both update together"),
    ("Ask: 'Why is a half-connected dashboard dangerous?'", "The reader assumes every chart is filtered; one that is not tells a different story silently"),
    ("Do it: right-click the slicer > Report Connections > tick both PivotTables", "Both follow the slicer"),
], reset="Reset: South-West in @F1; No in @F2", dv=[("@F1", _zl[1:]), ("@F2", ["Yes", "No"])], cf=_CHK(f"@F{_b810 + 2}"))]

# ---------------------------------------------------------------- 3.8.11 timeline simulator
_tml = ["JAN", "FEB", "MAR"]
_g3811 = [[SP("Timeline from"), None, None, None, IN("FEB", span=2)],
          [SP("Timeline to"), None, None, None, IN("FEB", span=2)],
          [None],
          [SP("Start date"), None, None, None, OUT(f"=DATE(2025,MATCH(@F1,{_arr(_tml)},0),1)", "date", span=2, ans=pd.Timestamp(2025, 2, 1).date())],
          [SP("End date"), None, None, None, OUT(f"=DATE(2025,MATCH(@F2,{_arr(_tml)},0)+1,0)", "date", span=2, ans=pd.Timestamp(2025, 2, 28).date())],
          [SP("Orders"), None, None, None, OUT('=COUNTIFS(tTime[OrderDate],">="&@F4,tTime[OrderDate],"<="&@F5)', "int", ans=int((_TMx.m == 2).sum()))],
          [SP("Sales"), None, None, None, OUT('=SUMIFS(tTime[Sales],tTime[OrderDate],">="&@F4,tTime[OrderDate],"<="&@F5)', "#,##0", span=2, ans=int(_TMx.Sales[_TMx.m == 2].sum()))],
          [SP("Valid range?"), None, None, None, CHK('=IF(@F4<=@F5,"✔ "&TEXT(@F4,"d mmm")&" – "&TEXT(@F5,"d mmm"),"✘ the end is before the start: drag the right handle")')]]
_q1t = _TMx[_TMx.m <= 3]
I["3.8.11"] = [LV("Timeline: drag a date range", _g3811, [
    ("Read FEB", f"₦{int(_TMx.Sales[_TMx.m == 2].sum()):,} from {int((_TMx.m == 2).sum())} orders: the PRACTICAL above"),
    ("Change @F1 to JAN and @F2 to MAR", f"The whole quarter: {len(_q1t)} orders, ₦{int(_q1t.Sales.sum()):,}"),
    ("Change @F1 to MAR and @F2 to JAN", "✘ the end is before the start: a timeline cannot do that, which is why it is safer than typed dates"),
    ("Ask: 'Slicer on a Month column, or a Timeline?'", "Timeline for real dates: it handles days, months, quarters and years from one field"),
], reset="Reset: FEB in @F1:@F2", dv=[("@F1:@F2", _tml)], cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 3.8.12 report filter or slicer?
_g3812 = [[SP("Screen space"), None, None, None, IN("Plenty", span=2)],
          [SP("Users"), None, None, None, IN("Managers who click", span=3)],
          [SP("Must the current filter be visible?"), None, None, None, IN("Yes")],
          [SP("Drives several PivotTables?"), None, None, None, IN("Yes")],
          [None],
          [SP("Points for a slicer"), None, None, None, OUT('=(@F1="Plenty")+(@F2="Managers who click")+(@F3="Yes")+(@F4="Yes")', "int", ans=4)],
          [SP("Use"), None, None, None, OUT('=IF(@F6>=3,"Slicer: visible, clickable, can drive several PivotTables",IF(@F6=2,"Either: a slicer for the main field, filters for the rest","Report Filter: compact, set once by an analyst"))', span=8,
                                             ans="Slicer: visible, clickable, can drive several PivotTables")]]
I["3.8.12"] = [LV("Report Filter or slicer? A quick decision", _g3812, [
    ("Read the recommendation", "4 points: a slicer"),
    ("Change @F1 to Tight and @F2 to Analysts only", "2 points: either. Slicers for the main field, Report Filters for the rest"),
    ("Change @F3 and @F4 to No", "Report Filter: compact, set once"),
    ("Ask: 'What does a Report Filter hide that a slicer shows?'", "Which items are selected: a filter shows '(Multiple Items)'; a slicer lights up each button"),
], reset="Reset: Plenty in @F1; Managers who click in @F2; Yes in @F3:@F4",
    dv=[("@F1", ["Plenty", "Tight"]), ("@F2", ["Managers who click", "Analysts only"]), ("@F3:@F4", ["Yes", "No"])])]

# ---------------------------------------------------------------- 3.8.13 drill-down
_g3813 = [[SP("Double-click the total for zone"), None, None, None, IN("South-West", span=2)],
          [SP("Expand to store level?"), None, None, None, IN("No")],
          [None],
          [SP("Rows on the new sheet"), None, None, None, OUT("=COUNTIF(tSlice[Zone],@F1)", "int", ans=len(_sw10))],
          [SP("Their total"), None, None, None, OUT("=SUMIFS(tSlice[Sales],tSlice[Zone],@F1)", "#,##0", span=2, ans=int(_sw10.Sales.sum()))],
          [SP("Order IDs"), None, None, None, OUT('=TEXTJOIN(", ",TRUE,IF(tSlice[Zone]=@F1,tSlice[OrderID],""))', span=8, ans=", ".join(_sw10.OrderID), dyn=True)],
          [None],
          [H("Store (when expanded)", span=4), None, None, None, H("Sales", span=2)]]
_a813 = len(_g3813) + 1
_stz = _SL.groupby(["Zone", "Store"]).Sales.sum()
_allst = sorted(_SL.Store.unique())
_sws = sorted(_sw10.Store.unique())
for k in range(1, 4):
    r = len(_g3813) + 1
    _g3813.append([OUT(f'=IF(@$F$2="No",IF({k}=1,"(collapsed: click +)",""),IFERROR(INDEX(SORT(UNIQUE(FILTER(tSlice[Store],tSlice[Zone]=@$F$1))),{k}),""))', span=4,
                       ans="(collapsed: click +)" if k == 1 else "", dyn=True), None, None, None,
                   OUT(f'=IF(OR(@B{r}="",@$F$2="No"),"",SUMIFS(tSlice[Sales],tSlice[Store],@B{r},tSlice[Zone],@$F$1))', "#,##0", span=2, ans="")])
_b813 = len(_g3813)
I["3.8.13"] = [LV("Drill-down: double-click a number to see the rows", _g3813, [
    ("Read @F4:@F6", f"South-West: {len(_sw10)} orders, ₦{int(_sw10.Sales.sum()):,}: what double-clicking the total would put on a new sheet"),
    ("Change @F2 to Yes", f"+ expands to the stores: {', '.join(_sws)}"),
    ("Change @F1 to North-Central", "Fewer rows; the stores list follows"),
    ("Ask: 'The drill-down sheet: keep it or delete it?'", "Delete it after reading: it is a static copy and will not refresh"),
], reset="Reset: South-West in @F1; No in @F2", dv=[("@F1", sorted(_SL.Zone.unique())), ("@F2", ["Yes", "No"])])]

# ---------------------------------------------------------------- 3.8.14 assembly checklist
_items14 = ["New sheet named Dashboard", "Gridlines and headings hidden", "KPI cards in row 1, linked to cells", "PivotCharts cut and pasted in (still live)",
            "Slicers connected to every PivotTable", "Source PivotTables moved to a hidden Calc sheet"]
_g3814 = [[H("Step", span=6), None, None, None, None, None, H("Done?")]]
for it in _items14:
    _g3814.append([C(it, span=6), None, None, None, None, None, IN("No")])
_z14 = len(_g3814)
_g3814 += [[None],
           [SP("Progress"), None, None, None, OUT(f'=REPT("█",COUNTIF(@H2:@H{_z14},"Yes")*3)&REPT("░",(ROWS(@H2:@H{_z14})-COUNTIF(@H2:@H{_z14},"Yes"))*3)&"  "&COUNTIF(@H2:@H{_z14},"Yes")&" / "&ROWS(@H2:@H{_z14})', span=8,
                                                     ans="░" * 18 + f"  0 / {len(_items14)}")],
           [SP("Next step"), None, None, None, OUT(f'=IFERROR(INDEX(@B2:@B{_z14},MATCH("No",@H2:@H{_z14},0)),"✔ ready for QA (3.8.17)")', span=8, ans=_items14[0])]]
I["3.8.14"] = [LV("Assembly checklist: build the sheet in order", _g3814, [
    ("Read Next step", f"{_items14[0]}: the list says what to do next"),
    ("Change the first three Done? cells to Yes", "Progress fills; Next step moves on"),
    ("Set all six to Yes", "✔ ready for QA: then run the 3.8.17 checks"),
    ("Ask: 'Why cut and paste the PivotCharts rather than copy?'", "A cut chart stays linked to its PivotTable; copies multiply and confuse"),
], reset=f"Reset: No in @H2:@H{_z14}", dv=[(f"@H2:@H{_z14}", ["Yes", "No"])], cf=[(f"@H2:@H{_z14}", '=@H2="Yes"', "good")])]

# ---------------------------------------------------------------- 3.8.15 will it fit on one page?
_g3815 = [[SP("Columns used"), None, None, None, IN(16, "int")],
          [SP("Column width (characters)"), None, None, None, IN(8.43, "dec2")],
          [SP("Orientation"), None, None, None, IN("Portrait", span=2)],
          [None],
          [SP("Dashboard width (inches)"), None, None, None, OUT("=@F1*(@F2*7+5)/96", "dec1", ans=16 * (8.43 * 7 + 5) / 96)],
          [SP("Printable width (A4, narrow margins)"), None, None, None, OUT('=IF(@F3="Landscape",11.69,8.27)-2*0.25', "dec2", ans=8.27 - 0.5)],
          [SP("Scale needed to fit 1 page wide"), None, None, None, OUT("=MIN(1,@F6/@F5)", "pct0", ans=min(1, (8.27 - 0.5) / (16 * (8.43 * 7 + 5) / 96)))],
          [SP("Readable when printed?"), None, None, None, CHK('=IF(@F7>=0.8,"✔ "&TEXT(@F7,"0%")&" scale","✘ "&TEXT(@F7,"0%")&": 10 pt labels print at "&TEXT(10*@F7,"0.0")&" pt. Use Landscape or narrower columns")')]]
_wd = lambda n, w: n * (w * 7 + 5) / 96
I["3.8.15"] = [LV("Page setup: will it fit on one page?", _g3815, [
    ("Read the result", f"{_wd(16, 8.43):.1f} inches on a {8.27 - 0.5:.2f}-inch page: {min(1, 7.77 / _wd(16, 8.43)):.0%} scale ✘"),
    ("Change @F3 to Landscape", f"{min(1, 11.19 / _wd(16, 8.43)):.0%} ✔: a wide dashboard wants a wide page"),
    ("Change @F3 back to Portrait; type 3 in @F2 (the 3.8.4 grid)", f"{_wd(16, 3):.1f} inches: fits at 100% even in Portrait ✔"),
    ("Type 40 in @F1", f"{_wd(40, 3):.1f} inches: {7.77 / _wd(40, 3):.0%} ✘ again. More columns cost print size"),
    ("Do it: Page Layout > Print Area > Set; Landscape; Width 1 page; File > Export > PDF", "A one-page PDF"),
], reset="Reset: 16 in @F1; 8.43 in @F2; Portrait in @F3", dv=[("@F3", ["Portrait", "Landscape"])], cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 3.8.16 contrast checker + alt text
_lum = lambda c: f'(0.2126*IF({c}/255<=0.03928,{c}/255/12.92,(({c}/255+0.055)/1.055)^2.4)'
_L = lambda r: (f'(0.2126*IF(@F{r}/255<=0.03928,@F{r}/255/12.92,((@F{r}/255+0.055)/1.055)^2.4)+0.7152*IF(@H{r}/255<=0.03928,@H{r}/255/12.92,((@H{r}/255+0.055)/1.055)^2.4)'
                f'+0.0722*IF(@J{r}/255<=0.03928,@J{r}/255/12.92,((@J{r}/255+0.055)/1.055)^2.4))')


def _rl(rgb):
    f = lambda c: c / 255 / 12.92 if c / 255 <= 0.03928 else ((c / 255 + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(rgb[0]) + 0.7152 * f(rgb[1]) + 0.0722 * f(rgb[2])


_t0, _b0c = (170, 170, 170), (255, 255, 255)
_cr0 = (max(_rl(_t0), _rl(_b0c)) + 0.05) / (min(_rl(_t0), _rl(_b0c)) + 0.05)
_g3816 = [[SP("Colour"), None, None, None, H("Red"), None, H("Green"), None, H("Blue")],
          [SP("Text"), None, None, None, IN(_t0[0], "int"), None, IN(_t0[1], "int"), None, IN(_t0[2], "int")],
          [SP("Background"), None, None, None, IN(_b0c[0], "int"), None, IN(_b0c[1], "int"), None, IN(_b0c[2], "int")],
          [None],
          [SP("Contrast ratio"), None, None, None, OUT(f"=(MAX({_L(2)},{_L(3)})+0.05)/(MIN({_L(2)},{_L(3)})+0.05)", "0.0", ans=_cr0)],
          [SP("Normal text (needs 4.5)"), None, None, None, CHK('=IF(@F5>=4.5,"✔ passes","✘ fails: darken the text")')],
          [SP("Large text and charts (needs 3)"), None, None, None, CHK('=IF(@F5>=3,"✔ passes","✘ fails")')],
          [None],
          [SP("Alt text: chart type"), None, None, None, IN("Column chart", span=3)],
          [SP("Alt text: the finding"), None, None, None, IN("South-West highest at ₦10,250,700", span=6)],
          [SP("Alt text"), None, None, None, OUT('=@F9&": "&@F10', span=8, ans="Column chart: South-West highest at ₦10,250,700")],
          [SP("Says the finding?"), None, None, None, CHK('=IF(LEN(@F10)<10,"✘ too short: say what the chart shows","✔ a screen reader can describe it")')]]
I["3.8.16"] = [LV("Accessibility: contrast you can measure, alt text that says the finding", _g3816, [
    ("Read the contrast for light grey text on white", f"{_cr0:.1f}: ✘ fails for normal text. Pale grey labels are the most common accessibility fault"),
    ("Type 89 in @F2, @H2 and @J2 (dark grey)", f"{(_rl((255, 255, 255)) + 0.05) / (_rl((89, 89, 89)) + 0.05):.1f}: ✔ passes"),
    ("Type 46, 139, 139 in the Text row (the brand teal)", f"{(1.05) / (_rl((46, 139, 139)) + 0.05):.1f}: OK for large text and bars, but check it for small labels"),
    ("Clear @F10", "✘ too short: alt text must say what the chart shows, not just 'chart'"),
    ("Do it: right-click a chart > Edit Alt Text; then Review > Check Accessibility", "A list of issues to fix"),
], reset=f"Reset: {_t0[0]} in @F2, @H2, @J2; 255 in @F3, @H3, @J3; Column chart in @F9; South-West highest at ₦10,250,700 in @F10", ok_empty=["@F10"],
    cf=_CHK("@F6:@F7") + _CHK("@F12"))]

# ---------------------------------------------------------------- 3.8.17 QA: break it, then catch it
_g3817 = [[SP("Sales card shows"), None, None, None, IN(_sH, "#,##0", span=2)],
          [SP("Orders card shows"), None, None, None, IN(_oH, "#,##0", span=2)],
          [SP("AOV card shows"), None, None, None, IN(round(_sH / _oH), "#,##0", span=2)],
          [None],
          [SP("Sales ties to source?"), None, None, None, CHK('=IF(@F1=SUM({Sales:}),"✔ = SUM of the source","✘ off by ₦"&TEXT(ABS(@F1-SUM({Sales:})),"#,##0"))')],
          [SP("Orders ties to source?"), None, None, None, CHK('=IF(@F2=SUM({Orders:}),"✔","✘ off by "&ABS(@F2-SUM({Orders:})))')],
          [SP("AOV = Sales ÷ Orders?"), None, None, None, CHK('=IF(ABS(@F3-@F1/@F2)<1,"✔ consistent","✘ should be ₦"&TEXT(@F1/@F2,"#,##0"))')],
          [SP("Verdict"), None, None, None, OUT('=IF(COUNTIF(@F5:@F7,"✔*")=3,"✔ send it","✘ fix "&(3-COUNTIF(@F5:@F7,"✔*"))&" check(s) first")', span=4, ans="✔ send it")]]
_jun = int(_K8.Sales.iloc[-1])
I["3.8.17"] = [LV("QA: break the cards, then catch the errors", _g3817, [
    ("Read the checks", f"All ✔: ₦{_sH:,}, {_oH} orders, AOV ₦{round(_sH / _oH):,}"),
    (f"Ask a learner to type {_sH - _jun:,} in @F1 (June missing)", f"✘ off by ₦{_jun:,}, and the AOV check fails too: one error shows up twice"),
    (f"Set @F1 back to {_sH:,}. Type {_oH - 16} in @F2", "✘ orders off by 16 and AOV inconsistent: a slicer was left on June"),
    ("Ask: 'Which check catches a slicer left on?'", "Tie every card back to the source total, with all slicers cleared"),
], reset=f"Reset: {_sH:,} in @F1; {_oH} in @F2; {round(_sH / _oH):,} in @F3", cf=_CHK("@F5:@F8"))]


import w3b as W3B
# ============================================================================================================== 3.9
_narr = lambda xs: "{" + ",".join(str(int(v)) if float(v).is_integer() else str(v) for v in xs) + "}"
_d25 = _DM[_DM.y == 2025]

# ---------------------------------------------------------------- 3.9.1 SuperMart blueprint, live
_zs9 = ["(All)"] + sorted(_d25.zone.unique())
_cs9 = ["(All)"] + sorted(_d25.category.unique())
_f9 = ('tSalesDM[date],">="&DATE(2025,1,1),tSalesDM[zone],IF(@$F$1="(All)","*",@$F$1),tSalesDM[category],IF(@$F$2="(All)","*",@$F$2)')
_g391 = [[SP("Slicer: Zone"), None, None, None, IN("(All)", span=2)],
         [SP("Slicer: Category"), None, None, None, IN("(All)", span=2)],
         [None],
         [H("Sales", span=3), None, None, H("Orders", span=2), None, H("AOV", span=3), None, None, H("Return rate", span=3)],
         [OUT(f'=SUMIFS(tSalesDM[sales],{_f9})', "#,##0", span=3, ans=int(_d25.sales.sum())), None, None,
          OUT(f"=COUNTIFS({_f9})", "int", span=2, ans=len(_d25)), None,
          OUT('=IF(@E5=0,0,@B5/@E5)', "#,##0", span=3, ans=_d25.sales.sum() / len(_d25)), None, None,
          OUT(f'=IF(@E5=0,0,COUNTIFS({_f9},tSalesDM[returned],"Yes")/@E5)', "pct1", span=3, ans=(_d25.returned == "Yes").mean())],
         [None],
         [H("Month", span=2), None, H("Sales", span=3)]]
_a391 = len(_g391) + 1
for m in range(1, 7):
    r = len(_g391) + 1
    _g391.append([C(_MON6[m - 1], span=2), None,
                  OUT(f'=SUMIFS(tSalesDM[sales],tSalesDM[date],">="&DATE(2025,{m},1),tSalesDM[date],"<"&DATE(2025,{m + 1},1),tSalesDM[zone],IF(@$F$1="(All)","*",@$F$1),tSalesDM[category],IF(@$F$2="(All)","*",@$F$2))',
                      "#,##0", span=3, ans=int(_d25.sales[_d25.m == m].sum()))])
_b391 = len(_g391)
_e9 = _d25[_d25.category == "Electronics"]
_sw9 = _d25[_d25.zone == "South-West"]
_sw9e = _sw9[_sw9.category == "Electronics"]
I["3.9.1"] = [LV("Blueprint 1 brought to life: cards + line + slicers", _g391, [
    ("Read the card row", f"₦{int(_d25.sales.sum()):,} · {len(_d25)} orders · AOV ₦{_d25.sales.sum() / len(_d25):,.0f} · {(_d25.returned == 'Yes').mean():.1%} returned"),
    ("Change @F2 to Electronics", f"₦{int(_e9.sales.sum()):,}, {len(_e9)} orders and {(_e9.returned == 'Yes').mean():.1%} returned: Electronics carries the sales and the returns"),
    ("Change @F1 to South-West", f"{len(_sw9e)} orders; the line chart redraws: every card and chart follows both slicers"),
    ("Ask: 'The blueprint has 4 cards, 2 charts, 2 slicers. Which question does each answer?'", "How much? How many? How big an order? How many came back? When? Where?"),
], reset="Reset: (All) in @F1:@F2", dv=[("@F1", _zs9), ("@F2", _cs9)],
    chart=dict(type="line", cats=f"@B{_a391}:@B{_b391}", vals=[f"@D{_a391}:@D{_b391}"], title="Sales by month, 2025 (follows the slicers)", y_fmt="#,##0", height=240))]

# ---------------------------------------------------------------- 3.9.2 Kingsway: the pass-mark what-if
_U = W3B.UNIV
_tot, _fac, _lev = _narr(_U.Total), _arr(_U.Faculty), _narr(_U.Level)
_lv9 = ["(All)", "100", "200", "300", "400"]
_fl = f'((@$F$2="(All)")+({_lev}&""=@$F$2&"")>0)'
_g392 = [[SP("Pass mark"), None, None, None, IN(50, "int")],
         [SP("Slicer: Level"), None, None, None, IN("(All)", span=2)],
         [None],
         [H("Students", span=2), None, H("Pass rate", span=3), None, None, H("Average score", span=3), None, None, H("Borderline (pass by < 5)", span=4)],
         [OUT(f"=SUMPRODUCT({_fl}*1)", "int", span=2, ans=len(_U)), None,
          OUT(f"=IF(@B5=0,0,SUMPRODUCT({_fl}*({_tot}>=@$F$1))/@B5)", "pct", span=3, ans=(_U.Total >= 50).mean()), None, None,
          OUT(f"=IF(@B5=0,0,SUMPRODUCT({_fl}*{_tot})/@B5)", "dec1", span=3, ans=_U.Total.mean()), None, None,
          OUT(f"=SUMPRODUCT({_fl}*({_tot}>=@$F$1)*({_tot}<@$F$1+5))", "int", span=4, ans=int(((_U.Total >= 50) & (_U.Total < 55)).sum()))],
         [None],
         [H("Faculty", span=3), None, None, H("Pass rate", span=2), None, H("", span=6)]]
_a392 = len(_g392) + 1
_facs = sorted(_U.Faculty.unique())
for fa in _facs:
    r = len(_g392) + 1
    sub = _U[_U.Faculty == fa]
    pr = (sub.Total >= 50).mean()
    _g392.append([C(fa, span=3), None, None,
                  OUT(f'=IFERROR(SUMPRODUCT({_fl}*({_fac}=@B{r})*({_tot}>=@$F$1))/SUMPRODUCT({_fl}*({_fac}=@B{r})),"")', "pct0", span=2, ans=pr), None,
                  BAR(f'=IF(@E{r}="","",REPT("█",ROUND(@E{r}*20,0)))', span=6, ans="█" * int(pr * 20 + 0.5))])
_b392 = len(_g392)
_p55 = (_U.Total >= 55).mean()
_wf = min(_facs, key=lambda f: (_U.Total[_U.Faculty == f] >= 50).mean())
I["3.9.2"] = [LV("Blueprint 2 brought to life: what if the pass mark changes?", _g392, [
    ("Read the cards", f"{len(_U)} students, {(_U.Total >= 50).mean():.0%} pass, average {_U.Total.mean():.1f}; weakest faculty: {_wf}"),
    ("Ask: 'If the pass mark rises to 55, what happens to the pass rate?' Then type 55 in @F1", f"{_p55:.0%}: the borderline card shows who is closest to the line"),
    ("Change @F2 to 100", f"{int((_U.Level == 100).sum())} first-year students only: every card and bar follows the slicer"),
    ("Ask: 'Which card would a head of department act on first?'", "Borderline: these students can still be helped before the exam"),
], reset="Reset: 50 in @F1; (All) in @F2", dv=[("@F2", _lv9)])]

# ---------------------------------------------------------------- 3.9.3 Mercyland: occupancy with a bed count
_HS = W3B.HOSP
_los, _wd3, _rd = _narr(_HS.LOS), _arr(_HS.Ward), _arr(_HS.Readmitted)
_days3 = (pd.Timestamp(_HS.DischargeDate.max()) - pd.Timestamp(_HS.AdmitDate.min())).days
_fw = f'((@$F$1="(All)")+({_wd3}=@$F$1)>0)'
_g393 = [[SP("Slicer: Ward"), None, None, None, IN("(All)", span=2)],
         [SP("Beds in the ward(s)"), None, None, None, IN(5, "int")],
         [SP("Days in the period"), None, None, None, C(_days3, "int")],
         [None],
         [H("Admissions", span=3), None, None, H("ALOS (days)", span=3), None, None, H("Occupancy", span=3), None, None, H("Readmission", span=3)],
         [OUT(f"=SUMPRODUCT({_fw}*1)", "int", span=3, ans=len(_HS)), None, None,
          OUT(f"=IF(@B6=0,0,SUMPRODUCT({_fw}*{_los})/@B6)", "dec2", span=3, ans=_HS.LOS.mean()), None, None,
          OUT(f"=SUMPRODUCT({_fw}*{_los})/(@F2*@F3)", "pct1", span=3, ans=_HS.LOS.sum() / (5 * _days3)), None, None,
          OUT(f'=IF(@B6=0,0,SUMPRODUCT({_fw}*({_rd}="Yes"))/@B6)', "pct1", span=3, ans=(_HS.Readmitted == "Yes").mean())],
         [None],
         [SP("Occupancy verdict"), None, None, None, CHK('=IF(@H6>0.9,"✘ over 90%: no room for emergencies. Add beds or shorten stays",IF(@H6<0.75,"✘ under 75%: beds and staff sit idle","✔ 75–90%: busy but safe"))')],
         [SP("Bed-days used"), None, None, None, OUT(f"=SUMPRODUCT({_fw}*{_los})", "#,##0", ans=int(_HS.LOS.sum()))]]
_occ = lambda b, w=None: (_HS.LOS.sum() if w is None else _HS.LOS[_HS.Ward == w].sum()) / (b * _days3)
_ob = _HS[_HS.Ward == "Obeche"]
I["3.9.3"] = [LV("Blueprint 3 brought to life: occupancy needs a bed count", _g393, [
    ("Read the cards", f"{len(_HS)} admissions, ALOS {_HS.LOS.mean():.2f}, occupancy {_occ(5):.1%}: ✘ over 90%"),
    ("Ask: 'Occupancy needs one number the data does not have. Which?' Then type 6 in @F2", f"The bed count: {_occ(6):.1%} ✔. Occupancy = bed-days used ÷ (beds × days)"),
    ("Change @F1 to Obeche and @F2 to 2", f"{len(_ob)} admissions, ALOS {_ob.LOS.mean():.2f}, occupancy {_occ(2, 'Obeche'):.1%} ✘, readmission {(_ob.Readmitted == 'Yes').mean():.1%}"),
    ("Ask: 'ALOS goes up. Is that bad?'", "Not by itself: check the case mix (3.7.22). Mahogany patients stay longer for good reasons"),
], reset="Reset: (All) in @F1; 5 in @F2", dv=[("@F1", ["(All)"] + sorted(_HS.Ward.unique()))], cf=_CHK("@F8"))]

# ============================================================================================================== 3.10
_EX = W3B.EXT
_cols10 = list(_EX.columns)


def _prof10(c):
    s = _EX[c]
    return dict(n=len(s), u=int(s.nunique()), b=int(s.isna().sum()), sp=int(sum(1 for v in s if isinstance(v, str) and v != v.strip())))


_ch10 = "CHOOSE(MATCH(@$F$1," + _arr(_cols10) + ",0)," + ",".join(f"{{{c}:}}" for c in _cols10) + ")"
_p0 = _prof10("visit_id")
_g3101 = [[SP("Profile column"), None, None, None, IN("visit_id", span=2)],
          [None],
          [SP("Rows"), None, None, None, OUT(f"=ROWS({_ch10})", "int", ans=_p0["n"])],
          [SP("Blank cells"), None, None, None, OUT(f"=COUNTBLANK({_ch10})", "int", ans=_p0["b"])],
          [SP("Distinct values"), None, None, None, OUT(f'=ROWS(UNIQUE(FILTER({_ch10},{_ch10}<>"")))', "int", ans=_p0["u"], dyn=True)],
          [SP("Values with stray spaces"), None, None, None, OUT(f'=SUMPRODUCT(--(LEN({_ch10})<>LEN(TRIM({_ch10}))))', "int", ans=_p0["sp"])],
          [SP("What it tells you"), None, None, None,
           OUT('=IF(AND(@F1="visit_id",@F5<@F3),"✘ an ID should be unique: "&(@F3-@F5)&" duplicate row(s)",IF(@F6>0,"✘ "&@F6&" value(s) with stray spaces: TRIM them",IF(@F4>0,"✘ "&@F4&" blank(s): decide to fill or drop",IF(@F1="ward","✔ but check: "&@F5&" spellings for "&4&" wards","✔ nothing alarming"))))',
               span=8, ans=f"✘ an ID should be unique: {_p0['n'] - _p0['u']} duplicate row(s)")]]
_pw, _pd10 = _prof10("ward"), _prof10("discharge")
I["3.10.1"] = [LV("Profile any column before loading", _g3101, [
    ("Read visit_id", f"{_p0['n']} rows but {_p0['u']} distinct IDs: ✘ {_p0['n'] - _p0['u']} duplicates"),
    ("Change @F1 to ward", f"{_pw['u']} distinct values for 4 wards and {_pw['sp']} with a stray space: spelling problems"),
    ("Change @F1 to discharge", f"{_pd10['b']} blank: a patient with no discharge date cannot have a length of stay"),
    ("Ask: 'Why profile before loading, not after?'", "Fixing once at the source is cheaper than explaining a wrong dashboard later"),
], reset="Reset: visit_id in @F1", dv=[("@F1", _cols10)], cf=_CHK("@F7"))]

# ---------------------------------------------------------------- 3.10.2 a CSV line, and the comma trap
_g3102 = [[SP("Row of the extract (1-18)"), None, None, None, IN(3, "int")],
          [SP("Change its ward to"), None, None, None, IN(None, span=3)],
          [None],
          [SP("Ward used"), None, None, None, OUT(f'=IF(@F2="",INDEX({_arr(_EX.ward)},@F1),@F2)', span=3, ans=_EX.ward.iloc[2])],
          [SP("CSV line"), None, None, None,
           OUT(f'=INDEX({_arr(_EX.visit_id)},@F1)&","&@F4&","&INDEX({_arr(_EX.admit)},@F1)&","&INDEX({_arr(_EX.discharge.fillna(""))},@F1)&","&INDEX({_arr(_EX.readmit)},@F1)', span=9,
               ans=",".join(str(v) for v in _EX.iloc[2].fillna("")))],
          [SP("Fields DB Browser will see"), None, None, None, OUT('=LEN(@F5)-LEN(SUBSTITUTE(@F5,",",""))+1', "int", ans=5)],
          [SP("Import check"), None, None, None, CHK('=IF(@F6=5,"✔ 5 fields, 5 columns","✘ "&@F6&" fields: a comma inside a value splits it. Wrap the value in quotes")')],
          [SP("Safe CSV line"), None, None, None,
           OUT(f'=INDEX({_arr(_EX.visit_id)},@F1)&","&IF(ISNUMBER(SEARCH(",",@F4)),CHAR(34)&@F4&CHAR(34),@F4)&","&INDEX({_arr(_EX.admit)},@F1)&","&INDEX({_arr(_EX.discharge.fillna(""))},@F1)&","&INDEX({_arr(_EX.readmit)},@F1)', span=9,
               ans=",".join(str(v) for v in _EX.iloc[2].fillna("")))]]
I["3.10.2"] = [LV("What DB Browser reads: one CSV line at a time", _g3102, [
    ("Read row 3", f"'{','.join(str(v) for v in _EX.iloc[2].fillna(''))}': the stray space after Iroko survives into the CSV"),
    ("Type Iroko, East Wing in @F2", "✘ 6 fields: the comma splits the ward into two columns"),
    ("Read Safe CSV line", "Excel's Save As CSV adds the quotes for you; hand-typed CSVs often forget"),
    (f"Clear @F2; type {int(_EX.discharge.isna().idxmax()) + 1} in @F1", "The row with no discharge: two commas in a row (,,) import as an empty field"),
    ("Do it: save visits.csv > DB Browser > File > Import > Table from CSV > tick 'Column names in first line'", f"Table visits with {len(_EX)} rows"),
], reset="Reset: 3 in @F1; clear @F2", ok_empty=["@F2"], cf=_CHK("@F7"))]

# ---------------------------------------------------------------- 3.10.3 the cleaning pipeline
_nd, _nb, _nsp = W3B._ndup, W3B._nblank, int(_EX.ward.nunique())
_g3103 = [[H("Power Query step", span=6), None, None, None, None, None, H("Apply?"), None, H("SQL that finds it", span=5)],
          [C("Remove Duplicates (visit_id)", span=6), None, None, None, None, None, IN("No"), None, C("GROUP BY visit_id HAVING COUNT(*) > 1", span=5)],
          [C("Trim + Replace Values on ward", span=6), None, None, None, None, None, IN("No"), None, C("SELECT ward, COUNT(*) … GROUP BY ward", span=5)],
          [C("Filter out blank discharge", span=6), None, None, None, None, None, IN("No"), None, C("WHERE discharge IS NULL OR discharge = ''", span=5)],
          [None],
          [SP("Rows left"), None, None, None, OUT(f'={len(_EX)}-IF(@H2="Yes",{_nd},0)-IF(@H4="Yes",{_nb},0)', "int", ans=len(_EX))],
          [SP("Ward spellings left"), None, None, None, OUT(f'=IF(@H3="Yes",4,{_nsp})', "int", ans=_nsp)],
          [SP("ALOS can be calculated?"), None, None, None, CHK('=IF(@H4="Yes","✔ every row has a discharge date","✘ one row has no discharge: its length of stay is blank")')],
          [SP("Clean?"), None, None, None, CHK(f'=IF(AND(@F6={len(W3B.CLEAN)},@F7=4),"✔ {len(W3B.CLEAN)} clean visits in 4 wards: load it","✘ not yet: "&@F6&" rows, "&@F7&" ward spellings")')]]
I["3.10.3"] = [LV("Cleaning pipeline: switch each step on", _g3103, [
    ("Read the results", f"{len(_EX)} rows, {_nsp} ward spellings: ✘ not clean"),
    ("Ask: 'Which SQL check found each problem?' Read column I", "Each Power Query step answers one SQL check"),
    ("Change @H2 to Yes", f"{len(_EX) - _nd} rows: duplicates gone"),
    ("Change @H3 and @H4 to Yes", f"✔ {len(W3B.CLEAN)} clean visits in 4 wards"),
    ("Ask: 'Why not fix it in the SQL database instead?'", "You can, if you own it. If not, clean in Power Query so the fix reruns on every refresh"),
], reset="Reset: No in @H2:@H4", dv=[("@H2:@H4", ["Yes", "No"])], cf=_CHK("@F8:@F9") + [("@H2:@H4", '=@H2="Yes"', "good")])]

# ---------------------------------------------------------------- 3.10.4 KPIs by ward, and the long-stay effect
_V = W3B.VIS
_g3104 = [[SP("Ward"), None, None, None, IN("(All)", span=2)],
          [SP("Only stays up to (days, blank = all)"), None, None, None, IN(None, "int")],
          [None],
          [SP("Visits"), None, None, None, OUT('=COUNTIFS(tVisits[ward],IF(@F1="(All)","*",@F1),tVisits[days],IF(@F2="",">=0","<="&@F2))', "int", ans=len(_V))],
          [SP("ALOS"), None, None, None, OUT('=IF(@F4=0,"",AVERAGEIFS(tVisits[days],tVisits[ward],IF(@F1="(All)","*",@F1),tVisits[days],IF(@F2="",">=0","<="&@F2)))', "dec2", ans=_V.days.mean())],
          [SP("Readmission rate"), None, None, None, OUT('=IF(@F4=0,"",COUNTIFS(tVisits[ward],IF(@F1="(All)","*",@F1),tVisits[days],IF(@F2="",">=0","<="&@F2),tVisits[readmit],"Yes")/@F4)', "pct", ans=(_V.readmit == "Yes").mean())],
          [SP("Median stay (robust)"), None, None, None, OUT('=MEDIAN(IF((tVisits[ward]=@F1)+(@F1="(All)"),IF((@F2="")+(tVisits[days]<=@F2),tVisits[days])))', "dec1", ans=float(_V.days.median()), dyn=True)],
          [SP("Visits left out"), None, None, None, OUT(f'=IF(@F1="(All)",{len(_V)},COUNTIF(tVisits[ward],@F1))-@F4', "int", ans=0)]]
_v10 = _V[_V.days <= 10]
_mh = _V[_V.ward == "Mahogany"]
I["3.10.4"] = [LV("Hospital KPIs by ward, and what long stays do", _g3104, [
    ("Read All", f"{len(_V)} visits, ALOS {_V.days.mean():.2f}, median {_V.days.median():.0f}, readmission {(_V.readmit == 'Yes').mean():.0%}"),
    ("Change @F1 to Mahogany", f"ALOS {_mh.days.mean():.1f}, as in the PivotTable step"),
    ("Change @F1 to (All); type 10 in @F2", f"ALOS drops to {_v10.days.mean():.2f}; {len(_V) - len(_v10)} long stays left out, but the median stays at {_v10.days.median():.0f}"),
    ("Ask: 'Should the dashboard leave long stays out?'", "No: report them. Show the median beside the mean so long stays do not hide the typical patient"),
], reset="Reset: (All) in @F1; clear @F2", ok_empty=["@F2"], dv=[("@F1", ["(All)"] + sorted(_V.ward.unique()))])]

# ---------------------------------------------------------------- 3.10.5 reconcile: diagnose the gap
_nC = len(W3B.CLEAN)
_g3105 = [[SP("Rows in extract"), None, None, None, C(len(_EX), "int")],
          [SP("Duplicates removed"), None, None, None, C(_nd, "int")],
          [SP("Blank discharge removed"), None, None, None, C(_nb, "int")],
          [SP("Dashboard admissions card shows"), None, None, None, IN(_nC, "int")],
          [None],
          [SP("Expected card"), None, None, None, OUT("=@F1-@F2-@F3", "int", ans=_nC)],
          [SP("Gap (card − expected)"), None, None, None, OUT("=@F4-@F6", "+0;-0;0", ans=0)],
          [SP("Diagnosis"), None, None, None,
           OUT(f'=IF(@F7=0,"✔ reconciles: send it",IF(@F7=@F2,"✘ duplicates were not removed",IF(@F7=@F3,"✘ the blank-discharge row is still in",IF(@F7=@F2+@F3,"✘ neither cleaning step ran: the card counts the raw extract",IF(@F7<0,"✘ rows lost: a filter or slicer is still on","✘ unexplained gap: trace row by row")))))',
               span=8, ans="✔ reconciles: send it")]]
I["3.10.5"] = [LV("Reconcile: diagnose the gap from its size", _g3105, [
    ("Read the diagnosis", f"✔ {_nC} = {len(_EX)} − {_nd} − {_nb}"),
    (f"Type {_nC + _nd} in @F4", f"Gap +{_nd}: ✘ duplicates were not removed"),
    (f"Type {len(_EX)} in @F4", f"Gap +{_nd + _nb}: ✘ the raw extract was loaded"),
    (f"Type {_nC - 5} in @F4", "Gap −5: ✘ a slicer is still filtering the card"),
    ("Ask: 'Why does the size of the gap point to the cause?'", "Each cleaning step removes a known number of rows: match the gap to the step"),
], reset=f"Reset: {_nC} in @F4", cf=[("@F8", '=LEFT(@F8,1)="✔"', "good"), ("@F8", '=LEFT(@F8,1)="✘"', "bad")])]


LIVE = {k: (v if isinstance(v, dict) else dict(live=v)) for k, v in I.items()}
