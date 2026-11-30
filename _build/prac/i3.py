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


def CHK(f):
    """A live ✔ / ✘ check cell."""
    return OUT(f, wrap=False)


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
    ("Change @F3 to No (and @F2 back to AND)", f"Big orders that WERE returned: {_c8(200000, 'and', 0)} row(s). NOT flips condition B"),
    ("Set AND, NOT = Yes, then change @F1 to 400000", f"{_c8(400000, 'and', 1)} rows: a stricter A shrinks the green box"),
    ("Ask: 'Which word makes results smaller, AND or OR?'", "AND (both must pass) shrinks; OR (either passes) grows"),
], reset="Reset: 200000 in @F1; AND in @F2; Yes in @F3", dv=[("@F2", ["AND", "OR"]), ("@F3", ["Yes", "No"])],
    cf=[(c.replace("@", "@"), f"={_inc(a, b)}", "good") for (a, b), c in _cells8.items()])]


LIVE = {k: (v if isinstance(v, dict) else dict(live=v)) for k, v in I.items()}
