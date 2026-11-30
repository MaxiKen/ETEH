"""Week 4 INTERACTIVE blocks: one tailored live demo per topic (tutor-only).

Each entry adds live=[LV(...)] to a topic: a small grid of blue input cells, red cells to correct, orange typed values,
green live formulas, dropdowns and conditional formats, plus numbered steps (do -> the class sees).
Numbers quoted in the steps are computed here from the same rows the topic shows, so the text agrees with the cells."""
import pandas as pd

from ikit import BAR, C, H, HL, IN, L, LV, N, OUT, TY, n0, ng
from w4 import MODULES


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




# ============================================================================================================== 4.1
import numpy as np

_R = B("4.1.1")
_rent = _R.AnnualRent.astype(float)
_q = lambda s, p: float(np.percentile(s, p * 100))          # = QUARTILE.INC / PERCENTILE.INC
_types = ["(All)"] + sorted(_R.Type.unique())
_TF = '((@$F$1="(All)")+(tRent[Type]=@$F$1)>0)'

# ---------------------------------------------------------------- 4.1.1 describe a group in five numbers
_g411 = [[SP("Describe the listings of type"), None, None, None, IN("(All)", span=2)],
         [None],
         [SP("How many (n)"), None, None, None, OUT(f"=SUMPRODUCT({_TF}*1)", "int", ans=len(_R))],
         [SP("Centre: mean"), None, None, None, OUT(f"=SUMPRODUCT({_TF}*tRent[AnnualRent])/@F3", "naira", span=2, ans=_rent.mean())],
         [SP("Centre: median"), None, None, None, OUT(f"=MEDIAN(IF({_TF},tRent[AnnualRent]))", "naira", span=2, ans=_rent.median(), dyn=True)],
         [SP("Spread: SD"), None, None, None, OUT(f"=STDEV.S(IF({_TF},tRent[AnnualRent]))", "naira", span=2, ans=_rent.std(), dyn=True)],
         [SP("Lowest – highest"), None, None, None,
          OUT(f'=TEXT(MIN(IF({_TF},tRent[AnnualRent])),"#,##0")&" – "&TEXT(MAX(IF({_TF},tRent[AnnualRent])),"#,##0")', span=4, ans=f"{_rent.min():,.0f} – {_rent.max():,.0f}", dyn=True)],
         [SP("Shape"), None, None, None, CHK('=IF(@F4>@F5*1.1,"✘ mean well above median: a few expensive listings pull it up (right-skewed)",IF(@F4<@F5*0.9,"✘ mean below median: a few cheap ones pull it down","✔ mean ≈ median: fairly symmetric"))')],
         [None],
         [SP("In one sentence"), None, None, None,
          OUT('=@F3&" listings; a typical one rents for ₦"&TEXT(@F5,"#,##0")&" (median), most within about ₦"&TEXT(@F6,"#,##0")&" of the average."', span=9,
              ans=f"{len(_R)} listings; a typical one rents for ₦{_rent.median():,.0f} (median), most within about ₦{_rent.std():,.0f} of the average.")]]
_ty = lambda t: _R.AnnualRent[_R.Type == t].astype(float)
I["4.1.1"] = [LV("Five numbers describe 30 listings", _g411, [
    ("Read All", f"{len(_R)} listings, mean ₦{_rent.mean():,.0f}, median ₦{_rent.median():,.0f}: ✘ the mean sits above the median"),
    ("Change @F1 to Duplex", f"Only {len(_ty('Duplex'))} listings, SD ₦{_ty('Duplex').std():,.0f}: a tiny group with a huge spread"),
    ("Change @F1 to Mini flat", f"Median ₦{_ty('Mini flat').median():,.0f}, mean ₦{_ty('Mini flat').mean():,.0f}"),
    ("Ask: 'Which number would you give a friend looking for a flat?'", "The median and the range: the mean is pulled by the few expensive ones"),
], reset="Reset: (All) in @F1", dv=[("@F1", _types)], cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 4.1.2 add a mansion: the mean moves
_n, _s = len(_R), _rent.sum()
_g412 = [[SP("Add one more listing, rent (₦)"), None, None, None, IN(None, "#,##0", span=2)],
         [None],
         [SP("Mean of the 30"), None, None, None, OUT("=AVERAGE(tRent[AnnualRent])", "naira", span=2, ans=_rent.mean())],
         [SP("Mean with the new listing"), None, None, None, OUT('=IF(@F1="","?",(SUM(tRent[AnnualRent])+@F1)/(COUNT(tRent[AnnualRent])+1))', "naira", span=2, ans="?")],
         [SP("The mean moved by"), None, None, None, OUT('=IF(@F1="","?",@F4-@F3)', "naira", span=2, ans="?")],
         [SP("Listings now below the mean"), None, None, None, OUT('=IF(@F1="","?",COUNTIF(tRent[AnnualRent],"<"&@F4)&" of "&(COUNT(tRent[AnnualRent])+1))', span=2, ans="?")]]
_m50 = (_s + 50e6) / (_n + 1)
I["4.1.2"] = [LV("Add a mansion: watch the mean move", _g412, [
    ("Ask: 'One Banana Island mansion at ₦50,000,000 joins the list. How far does the average move?' Take guesses", "Write two or three guesses on the board"),
    ("Type 50000000 in @F1", f"The mean jumps to ₦{_m50:,.0f} (+₦{_m50 - _rent.mean():,.0f}); {int((_rent < _m50).sum())} of {_n + 1} listings are now below 'average'"),
    ("Type 1000000 in @F1", f"A cheap one moves it down only ₦{_rent.mean() - (_s + 1e6) / (_n + 1):,.0f}: far values pull hardest"),
    ("Ask: 'When is the mean still the right number?'", "When you need the total: budget = mean × count. For a 'typical' rent, use the median (4.1.3)"),
], reset="Reset: clear @F1", ok_empty=["@F1"])]

# ---------------------------------------------------------------- 4.1.3 the median, found by hand
_bd = ["(All)", "1", "2", "3", "4"]
_BF = '((@$F$1="(All)")+(tRent[Bedrooms]&""=@$F$1&"")>0)'
_g413 = [[SP("Bedrooms"), None, None, None, IN("(All)", span=2)],
         [None],
         [SP("Listings (n)"), None, None, None, OUT(f"=SUMPRODUCT({_BF}*1)", "int", ans=_n)],
         [SP("Middle position(s) when sorted"), None, None, None, OUT('=IF(ISODD(@F3),(@F3+1)/2&"","positions "&@F3/2&" and "&(@F3/2+1))', span=4, ans=f"positions {_n // 2} and {_n // 2 + 1}")],
         [SP("Value(s) there"), None, None, None,
          OUT(f'=IF(ISODD(@F3),TEXT(SMALL(IF({_BF},tRent[AnnualRent]),(@F3+1)/2),"#,##0"),TEXT(SMALL(IF({_BF},tRent[AnnualRent]),@F3/2),"#,##0")&" and "&TEXT(SMALL(IF({_BF},tRent[AnnualRent]),@F3/2+1),"#,##0"))',
              span=6, ans=f"{sorted(_rent)[14]:,.0f} and {sorted(_rent)[15]:,.0f}", dyn=True)],
         [SP("Median"), None, None, None, OUT(f"=MEDIAN(IF({_BF},tRent[AnnualRent]))", "naira", span=2, ans=_rent.median(), dyn=True)],
         [SP("Mean"), None, None, None, OUT(f"=SUMPRODUCT({_BF}*tRent[AnnualRent])/@F3", "naira", span=2, ans=_rent.mean())],
         [SP("Mean above median by"), None, None, None, OUT("=@F7/@F6-1", "+0%;-0%", ans=_rent.mean() / _rent.median() - 1)]]
_bb = lambda b: _R.AnnualRent[_R.Bedrooms == b].astype(float)
I["4.1.3"] = [LV("The median: sort, then take the middle", _g413, [
    ("Read All", f"30 listings: even, so the median is the average of positions 15 and 16 = ₦{_rent.median():,.0f}"),
    ("Change @F1 to 2", f"{len(_bb(2))} listings: odd, one middle value. Mean is {_bb(2).mean() / _bb(2).median() - 1:+.0%} above the median"),
    ("Ask: 'Which listing pulls the 2-bedroom mean up?' Look at tRent", "L204 (Lekki, ₦5,240,000) and L205 (Ikeja GRA, ₦4,700,000)"),
    ("Change @F1 to 4", f"Mean {_bb(4).mean() / _bb(4).median() - 1:+.0%} vs the median: here the cheap Bodija and Surulere listings pull it down"),
], reset="Reset: (All) in @F1", dv=[("@F1", _bd)])]

# ---------------------------------------------------------------- 4.1.4 the mode: which columns have one?
_c4 = ["Bedrooms", "Type", "Area", "AnnualRent"]
_ch4 = "CHOOSE(MATCH(@$F$1," + _arr(_c4) + ",0)," + ",".join(f"tRent[{c}]" for c in _c4) + ")"


def _mode(c):
    vc = _R[c].astype(str).value_counts()
    return (None, 1) if vc.iloc[0] == 1 else (vc.index[0], int(vc.iloc[0]))


_m4 = _mode("Bedrooms")
_g414 = [[SP("Column"), None, None, None, IN("Bedrooms", span=2)],
         [None],
         [SP("Most frequent value (mode)"), None, None, None,
          OUT(f'=IFERROR(INDEX({_ch4},MODE.SNGL(MATCH({_ch4},{_ch4},0)))&"","no value repeats")', span=4, ans=_m4[0], dyn=True)],
         [SP("How many times"), None, None, None, OUT(f'=IF(@F3="no value repeats",1,COUNTIF({_ch4},@F3))', "int", ans=_m4[1])],
         [SP("Different values"), None, None, None, OUT(f"=ROWS(UNIQUE({_ch4}))", "int", ans=int(_R.Bedrooms.nunique()), dyn=True)],
         [SP("Is the mode useful here?"), None, None, None, CHK('=IF(@F4=1,"✘ every value is different: a mode means nothing (typical for prices)",IF(@F4/30>=0.2,"✔ a clear favourite: "&TEXT(@F4/30,"0%")&" of listings","✘ weak: the top value is only "&TEXT(@F4/30,"0%")))')]]
_mt, _ma = _mode("Type"), _mode("Area")
I["4.1.4"] = [LV("Mode: great for categories, useless for prices", _g414, [
    ("Read Bedrooms", f"{_m4[0]} bedrooms, {_m4[1]} times: ✔ the most common size"),
    ("Change @F1 to Type", f"{_mt[0]} ({_mt[1]} of 30): the mode is the only 'average' a text column has"),
    ("Change @F1 to AnnualRent", "✘ no value repeats: every rent is different, so the mode means nothing"),
    ("Ask: 'How could you get a useful mode for rents?'", "Band them first (₦1-2m, ₦2-3m, …) and take the most common band (4.2.3)"),
], reset="Reset: Bedrooms in @F1", dv=[("@F1", _c4)], cf=_CHK("@F6"))]

# ---------------------------------------------------------------- 4.1.5 the typo trap: range vs IQR
_r15 = float(_R.AnnualRent[_R.ListingID == "L215"].iloc[0])
_RX = 'IF(tRent[ListingID]="L215",@$F$1,tRent[AnnualRent])'
_g415 = [[SP("L215's rent, as typed (₦)"), None, None, None, IN(_r15, "#,##0", span=2)],
         [None],
         [H("", span=4), None, None, None, H("Range (max − min)", span=3), None, None, H("IQR (Q3 − Q1)", span=3)],
         [SP("Correct data"), None, None, None, OUT("=MAX(tRent[AnnualRent])-MIN(tRent[AnnualRent])", "#,##0", span=3, ans=_rent.max() - _rent.min()), None, None,
          OUT("=QUARTILE.INC(tRent[AnnualRent],3)-QUARTILE.INC(tRent[AnnualRent],1)", "#,##0", span=3, ans=_q(_rent, .75) - _q(_rent, .25))],
         [SP("With the typed value"), None, None, None, OUT(f"=MAX({_RX})-MIN({_RX})", "#,##0", span=3, ans=_rent.max() - _rent.min(), dyn=True), None, None,
          OUT(f"=QUARTILE.INC({_RX},3)-QUARTILE.INC({_RX},1)", "#,##0", span=3, ans=_q(_rent, .75) - _q(_rent, .25), dyn=True)],
         [SP("Change"), None, None, None, OUT("=@F5/@F4", '0.0"×"', span=3, ans=1.0), None, None, OUT("=@I5/@I4", '0.0"×"', span=3, ans=1.0)],
         [None],
         [SP("Which one survived?"), None, None, None, CHK('=IF(@F6>1.5,"✘ the range exploded; the IQR barely moved: report the IQR",IF(@F6<1,"✔ range shrank: L215 was the maximum","✔ no damage yet"))')]]
_rx = _rent.where(_R.ListingID != "L215", 106e6)
I["4.1.5"] = [LV("The typo trap: one extra zero vs range and IQR", _g415, [
    ("Read both rows", f"Same numbers: range ₦{_rent.max() - _rent.min():,.0f}, IQR ₦{_q(_rent, .75) - _q(_rent, .25):,.0f}"),
    ("Ask: 'Someone typed an extra zero for L215. Which measure will suffer?' Then type 106000000 in @F1",
     f"Range ×{(_rx.max() - _rx.min()) / (_rent.max() - _rent.min()):.1f}; IQR ×{(_q(_rx, .75) - _q(_rx, .25)) / (_q(_rent, .75) - _q(_rent, .25)):.2f}"),
    ("Type 3000000 in @F1", "The range shrinks: L215 was the top listing, so the next one becomes the maximum"),
    ("Ask: 'So which spread goes on a report about typical rents?'", "The IQR: it ignores the top and bottom quarter, so one bad value cannot wreck it"),
], reset=f"Reset: {_r15:,.0f} in @F1", cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 4.1.6 SD: sample or population, and what 'typical distance' means
_g416 = [[SP("Type"), None, None, None, IN("(All)", span=2)],
         [SP("These listings are"), None, None, None, IN("A sample of the market", span=4)],
         [None],
         [SP("n"), None, None, None, OUT(f"=SUMPRODUCT({_TF}*1)", "int", ans=_n)],
         [SP("Mean"), None, None, None, OUT(f"=SUMPRODUCT({_TF}*tRent[AnnualRent])/@F4", "naira", span=2, ans=_rent.mean())],
         [SP("STDEV.S (sample)"), None, None, None, OUT(f"=STDEV.S(IF({_TF},tRent[AnnualRent]))", "naira", span=2, ans=_rent.std(), dyn=True)],
         [SP("STDEV.P (population)"), None, None, None, OUT(f"=STDEV.P(IF({_TF},tRent[AnnualRent]))", "naira", span=2, ans=_rent.std(ddof=0), dyn=True)],
         [SP("Difference"), None, None, None, OUT("=@F6/@F7-1", "0.0%", ans=_rent.std() / _rent.std(ddof=0) - 1)],
         [SP("Use"), None, None, None, OUT('=IF(@F2="A sample of the market","STDEV.S: you are estimating the whole market","STDEV.P: these are all the listings you care about")', span=8,
                                             ans="STDEV.S: you are estimating the whole market")],
         [SP("Within 1 SD of the mean"), None, None, None,
          OUT(f'=SUMPRODUCT({_TF}*(ABS(tRent[AnnualRent]-@F5)<=@F6))&" of "&@F4', span=2, ans=f"{int(((_rent - _rent.mean()).abs() <= _rent.std()).sum())} of {_n}")]]
_d4 = _ty("Duplex")
I["4.1.6"] = [LV("Standard deviation: the typical distance from the mean", _g416, [
    ("Read All", f"SD ₦{_rent.std():,.0f}: {int(((_rent - _rent.mean()).abs() <= _rent.std()).sum())} of 30 rents sit within one SD of the mean"),
    ("Change @F1 to Duplex", f"n = {len(_d4)}: STDEV.S is {_d4.std() / _d4.std(ddof=0) - 1:.1%} bigger than STDEV.P. Small samples need the correction"),
    ("Change @F2 to Every listing we care about", "STDEV.P: the choice depends on the question, not the data"),
    ("Ask: 'Why not report the variance?'", f"It is in naira squared ({_rent.var():,.0f}): nobody can picture that. SD is back in naira"),
], reset="Reset: (All) in @F1; A sample of the market in @F2", dv=[("@F1", _types), ("@F2", ["A sample of the market", "Every listing we care about"])])]

# ---------------------------------------------------------------- 4.1.7 CV: bigger spread, or bigger prices?
_cv = B("4.1.7")
_ars = list(_cv.Area)
_g417 = [[SP("Area A"), None, None, None, IN("Bodija", span=3)],
         [SP("Area B"), None, None, None, IN("Old GRA PH", span=3)],
         [None],
         [H("", span=4), None, None, None, H("Area A", span=3), None, None, H("Area B", span=3)],
         [SP("Mean"), None, None, None, OUT("=INDEX({Mean:},MATCH(@$F$1,{Area:},0))", "#,##0", span=3, ans=1668333), None, None, OUT("=INDEX({Mean:},MATCH(@$F$2,{Area:},0))", "#,##0", span=3, ans=4832857)],
         [SP("SD"), None, None, None, OUT("=INDEX({SD:},MATCH(@$F$1,{Area:},0))", "#,##0", span=3, ans=467565), None, None, OUT("=INDEX({SD:},MATCH(@$F$2,{Area:},0))", "#,##0", span=3, ans=1132383)],
         [SP("CV = SD ÷ mean"), None, None, None, OUT("=@F6/@F5", "pct1", span=3, ans=467565 / 1668333), None, None, OUT("=@I6/@I5", "pct1", span=3, ans=1132383 / 4832857)],
         [None],
         [SP("Judged by SD"), None, None, None, OUT('=IF(@F6>@I6,@F1,@F2)&" looks more variable ("&TEXT(MAX(@F6,@I6)/MIN(@F6,@I6),"0.0")&"× the SD)"', span=8, ans="Old GRA PH looks more variable (2.4× the SD)")],
         [SP("Judged by CV"), None, None, None, OUT('=IF(@F7>@I7,@F1,@F2)&" is more variable relative to its prices"', span=8, ans="Bodija is more variable relative to its prices")],
         [SP("Same verdict?"), None, None, None, CHK('=IF((@F6>@I6)=(@F7>@I7),"✔ SD and CV agree","✘ they disagree: the SD was just reflecting bigger prices")')]]
I["4.1.7"] = [LV("Coefficient of variation: bigger spread, or bigger prices?", _g417, [
    ("Ask: 'Bodija or Old GRA PH: where are rents less predictable?' Take a vote", "Most say Old GRA: its SD is 2.4× bigger"),
    ("Read the CV row", f"Bodija {467565 / 1668333:.1%} vs Old GRA {1132383 / 4832857:.1%}: ✘ relative to its prices, Bodija varies more"),
    ("Change @F2 to Lekki Phase 1", f"SD and CV agree: Lekki varies more on both ({2543163 / 7526000:.1%})"),
    ("Ask: 'When must you use CV, not SD?'", "Whenever the groups have very different averages: rents in Lekki vs Bodija, or salaries vs bonuses"),
], reset="Reset: Bodija in @F1; Old GRA PH in @F2", dv=[("@F1:@F2", _ars)], cf=_CHK("@F11"))]

# ---------------------------------------------------------------- 4.1.8 percentiles and a budget
def _prk(xs, x):
    """Excel PERCENTRANK.INC (3 significant digits, truncated)."""
    xs = sorted(xs); n = len(xs)
    x = min(max(x, xs[0]), xs[-1])
    if x in xs:
        r = sum(v < x for v in xs) / (n - 1)
    else:
        i = max(k for k, v in enumerate(xs) if v < x)
        ra, rb = i / (n - 1), (i + 1) / (n - 1)
        r = ra + (x - xs[i]) / (xs[i + 1] - xs[i]) * (rb - ra)
    return int(r * 1000 + 1e-9) / 1000


_g418 = [[SP("Percentile (0 to 1)"), None, None, None, IN(0.9, "0.00")],
         [SP("My annual budget (₦)"), None, None, None, IN(3000000, "#,##0", span=2)],
         [None],
         [SP("PERCENTILE.INC"), None, None, None, OUT("=PERCENTILE.INC(tRent[AnnualRent],@F1)", "naira", span=2, ans=_q(_rent, .9))],
         [SP("In words"), None, None, None, OUT('=TEXT(@F1,"0%")&" of listings rent for ₦"&TEXT(@F4,"#,##0")&" or less"', span=8, ans=f"90% of listings rent for ₦{_q(_rent, .9):,.0f} or less")],
         [SP("Listings at or below it"), None, None, None, OUT('=COUNTIF(tRent[AnnualRent],"<="&@F4)&" of "&COUNT(tRent[AnnualRent])', span=2, ans=f"{int((_rent <= _q(_rent, .9)).sum())} of 30")],
         [None],
         [SP("Listings I can afford"), None, None, None, OUT('=COUNTIF(tRent[AnnualRent],"<="&@F2)', "int", ans=int((_rent <= 3e6).sum()))],
         [SP("My budget's percentile rank"), None, None, None, OUT('=PERCENTRANK.INC(tRent[AnnualRent],MEDIAN(MIN(tRent[AnnualRent]),@F2,MAX(tRent[AnnualRent])))', "pct0", ans=_prk(_rent, 3e6))],
         [SP("Verdict"), None, None, None, CHK('=IF(@F9>=0.5,"✔ above the median: plenty of choice","✘ below the median: "&@F8&" listings to choose from")')]]
I["4.1.8"] = [LV("Percentiles: where does a value sit?", _g418, [
    ("Read P90", f"₦{_q(_rent, .9):,.0f}: 90% of listings rent for that or less"),
    ("Type 0.25 in @F1, then 0.75", f"Q1 ₦{_q(_rent, .25):,.0f} and Q3 ₦{_q(_rent, .75):,.0f}: quartiles are just the 25th and 75th percentiles"),
    ("Ask: 'With ₦3m a year, how much of the market can you rent?'", f"{int((_rent <= 3e6).sum())} listings: ✘ below the median"),
    ("Type 5000000 in @F2", f"{int((_rent <= 5e6).sum())} listings: ✔ above the median"),
], reset="Reset: 0.9 in @F1; 3,000,000 in @F2", cf=_CHK("@F10"))]

# ---------------------------------------------------------------- 4.1.9 the fence: move the multiplier
_q1, _q3 = _q(_rent, .25), _q(_rent, .75)
_g419 = [[SP("Fence multiplier (× IQR)"), None, None, None, IN(1.5, "0.0")],
         [None],
         [SP("Q1 / Q3"), None, None, None, OUT("=QUARTILE.INC(tRent[AnnualRent],1)", "#,##0", span=2, ans=_q1), None, OUT("=QUARTILE.INC(tRent[AnnualRent],3)", "#,##0", span=2, ans=_q3)],
         [SP("Lower fence"), None, None, None, OUT("=@F3-@F1*(@H3-@F3)", "#,##0", span=2, ans=_q1 - 1.5 * (_q3 - _q1))],
         [SP("Upper fence"), None, None, None, OUT("=@H3+@F1*(@H3-@F3)", "#,##0", span=2, ans=_q3 + 1.5 * (_q3 - _q1))],
         [SP("Outliers"), None, None, None, OUT('=COUNTIF(tRent[AnnualRent],">"&@F5)+COUNTIF(tRent[AnnualRent],"<"&@F4)', "int", ans=int((_rent > _q3 + 1.5 * (_q3 - _q1)).sum()))],
         [SP("Which listings"), None, None, None,
          OUT('=IF(@F6=0,"(none)",TEXTJOIN(", ",TRUE,IF((tRent[AnnualRent]>@F5)+(tRent[AnnualRent]<@F4),tRent[ListingID]&" ₦"&TEXT(tRent[AnnualRent],"#,##0"),"")))', span=8,
              ans=", ".join(f"{i} ₦{v:,.0f}" for i, v in zip(_R.ListingID, _rent) if v > _q3 + 1.5 * (_q3 - _q1)), dyn=True)],
         [SP("Lower fence below zero?"), None, None, None, CHK('=IF(@F4<0,"✔ no rent can be negative: only high outliers are possible here","✔ both fences are live")')]]
_fn = lambda k: [i for i, v in zip(_R.ListingID, _rent) if v > _q3 + k * (_q3 - _q1)]
I["4.1.9"] = [LV("The 1.5 × IQR fence: move it and see who is flagged", _g419, [
    ("Read 1.5", f"Upper fence ₦{_q3 + 1.5 * (_q3 - _q1):,.0f}: {', '.join(_fn(1.5))} flagged"),
    ("Type 1 in @F1", f"{len(_fn(1))} flagged: {', '.join(_fn(1))}. A tighter fence flags more"),
    ("Type 3 in @F1", f"{len(_fn(3)) or 'None'}: 3 × IQR is the 'extreme outlier' fence"),
    ("Ask: 'L215 is flagged. Do we delete it?'", "No: check it. A ₦10.6m Lekki duplex is real. Delete only proven errors, and say so in the report"),
], reset="Reset: 1.5 in @F1", cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 4.1.10 ToolPak troubleshooter
_sym = ["No Data Analysis button on the Data tab", "Analysis ToolPak is not in the Add-ins list", "Ticked it, still no button", "Using Excel on the web", "Using Excel for Mac"]
_fix = ["File > Options > Add-ins > Manage: Excel Add-ins > Go > tick Analysis ToolPak",
        "Run the Office installer (Modify) or ask IT: the add-in was not installed",
        "Close and reopen Excel; check File > Options > Add-ins > Disabled Items",
        "Not available online: use formulas (AVERAGE, STDEV.S, QUARTILE.INC) or the desktop app",
        "Tools > Excel Add-ins > tick Analysis ToolPak"]
_g4110 = [[SP("Symptom"), None, None, None, IN(_sym[0], span=8)],
          [None],
          [SP("Fix"), None, None, None, OUT(f"=INDEX({_arr(_fix)},MATCH(@F1,{_arr(_sym)},0))", span=9, ans=_fix[0])],
          [SP("Can I still do 4.1 without it?"), None, None, None, CHK('=IF(ISNUMBER(AVERAGE(tRent[AnnualRent])),"✔ yes: every number in 4.1 also has a formula","✘")')]]
I["4.1.10"] = [LV("ToolPak troubleshooter: symptom → fix", _g4110, [
    ("Read the first symptom", "The usual case: it is installed but switched off"),
    ("Change @F1 to Using Excel on the web", "Not available online: the formulas still work"),
    ("Ask the class: 'Who has the Data Analysis button now?' Hands up", "Those without it pick their symptom in @F1 and follow the fix"),
    ("Do it: File > Options > Add-ins > Manage: Excel Add-ins > Go > tick Analysis ToolPak > OK", "Data > Data Analysis appears on the right"),
], reset=f"Reset: {_sym[0]} in @F1", dv=[("@F1", _sym)], cf=_CHK("@F4"))]

# ---------------------------------------------------------------- 4.1.11 check the ToolPak output against formulas
_ske = float(_rent.skew())
_kur = float(_rent.kurt())
_tp = [("Mean", "=AVERAGE(tRent[AnnualRent])", _rent.mean()), ("Standard Error", "=STDEV.S(tRent[AnnualRent])/SQRT(COUNT(tRent[AnnualRent]))", _rent.std() / np.sqrt(_n)),
       ("Median", "=MEDIAN(tRent[AnnualRent])", _rent.median()), ("Standard Deviation", "=STDEV.S(tRent[AnnualRent])", _rent.std()),
       ("Kurtosis", "=KURT(tRent[AnnualRent])", _kur), ("Skewness", "=SKEW(tRent[AnnualRent])", _ske),
       ("Range", "=MAX(tRent[AnnualRent])-MIN(tRent[AnnualRent])", _rent.max() - _rent.min()), ("Sum", "=SUM(tRent[AnnualRent])", _s), ("Count", "=COUNT(tRent[AnnualRent])", _n)]
_g4111 = [[H("ToolPak line", span=4), None, None, None, H("ToolPak shows", span=2), None, H("Formula gives", span=2), None, H("Check", span=2)]]
for i, (nm, f, v) in enumerate(_tp, 2):
    _g4111.append([C(nm, span=4), None, None, None, TY(round(v, 4) if abs(v) < 100 else round(v, 2), "#,##0.00", span=2), None, OUT(f, "#,##0.00", span=2, ans=v), None,
                   CHK(f'=IF(ABS(@F{i}-@H{i})<0.01,"✔","✘ off by "&TEXT(@F{i}-@H{i},"#,##0.00"))', span=2)])
_z11 = len(_g4111)
_g4111 += [[None], [SP("Lines that agree"), None, None, None, OUT(f'=COUNTIF(@J2:@J{_z11},"✔")&" / {len(_tp)}"', span=2, ans=f"{len(_tp)} / {len(_tp)}")]]
I["4.1.11"] = [LV("Check the ToolPak output, line by line", _g4111, [
    ("Read the table", f"{len(_tp)} / {len(_tp)}: the orange cells are what the ToolPak printed; each agrees with its formula"),
    ("Ask: 'Standard Error. What is it?'", f"SD ÷ √n = ₦{_rent.std() / np.sqrt(_n):,.0f}: how far the mean of another 30 listings might land"),
    ("Ask: 'Skewness is positive. What does that say?'", f"{_ske:.2f}: a long right tail, the same story as mean > median"),
    ("Type 2511790 in the Standard Deviation ToolPak cell, then 4075000 in Median", "✘ on both: a copied-wrong value is caught at once"),
], reset="Reset: retype the original values (or Ctrl+Z)", cf=[(f"@J2:@J{_z11}", '=LEFT(@J2,1)="✔"', "good"), (f"@J2:@J{_z11}", '=LEFT(@J2,1)="✘"', "bad")])]

# ---------------------------------------------------------------- 4.1.12 honest-sentence builder
_g4112 = [[SP("Centre to report"), None, None, None, IN("Mean", span=2)],
          [SP("Spread to report"), None, None, None, IN("SD", span=2)],
          [SP("Mention the outlier?"), None, None, None, IN("No")],
          [None],
          [SP("Your sentence"), None, None, None,
           OUT('="A typical listing rents for ₦"&TEXT(IF(@F1="Mean",AVERAGE(tRent[AnnualRent]),MEDIAN(tRent[AnnualRent])),"#,##0")&" a year ("&LOWER(@F1)&"; "&IF(@F2="SD","SD ₦"&TEXT(STDEV.S(tRent[AnnualRent]),"#,##0"),"middle half ₦"&TEXT(QUARTILE.INC(tRent[AnnualRent],1),"#,##0")&"–₦"&TEXT(QUARTILE.INC(tRent[AnnualRent],3),"#,##0"))&")"&IF(@F3="Yes","; 1 very expensive listing lifts the average.",".")',
               span=9, ans=f"A typical listing rents for ₦{_rent.mean():,.0f} a year (mean; SD ₦{_rent.std():,.0f}).")],
          [None],
          [SP("Skewed data: median, not mean"), None, None, None, CHK('=IF(@F1="Median","✔","✘ the mean is pulled up by the expensive few")')],
          [SP("Spread that suits the median"), None, None, None, CHK('=IF(@F2="IQR","✔","✘ SD assumes symmetry: use the IQR")')],
          [SP("Says how many outliers"), None, None, None, CHK('=IF(@F3="Yes","✔","✘ the reader cannot judge the tail")')],
          [SP("Honesty score"), None, None, None, OUT('=COUNTIF(@F7:@F9,"✔")&" / 3"', ans="0 / 3")]]
I["4.1.12"] = [LV("Write the honest sentence", _g4112, [
    ("Read the sentence", "0 / 3: 'mean and SD' is the lazy default, and this data is skewed"),
    ("Change @F1 to Median", f"₦{_rent.median():,.0f}: closer to what most people pay"),
    ("Change @F2 to IQR and @F3 to Yes", "3 / 3: the honest version from the PRACTICAL above"),
    ("Ask: 'When would mean and SD be fine?'", "When the mean ≈ the median and there are no outliers: symmetric data"),
], reset="Reset: Mean in @F1; SD in @F2; No in @F3", dv=[("@F1", ["Mean", "Median"]), ("@F2", ["SD", "IQR"]), ("@F3", ["Yes", "No"])], cf=_CHK("@F7:@F9"))]


LIVE = {k: (v if isinstance(v, dict) else dict(live=v)) for k, v in I.items()}
