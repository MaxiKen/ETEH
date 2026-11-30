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
_sym = ["No Data Analysis button on the Data tab", "Analysis ToolPak is not in the Add-ins list", "Ticked it but still no button", "Using Excel on the web", "Using Excel for Mac"]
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


# ============================================================================================================== 4.2
from math import erf, sqrt

_S = B("4.2.1")
_tot = _S.Total.astype(float)
_ndist = lambda x, m, s: 0.5 * (1 + erf((x - m) / (s * sqrt(2))))
_facs2 = ["(All)"] + sorted(_S.Faculty.unique())
_SF = '((@$F$1="(All)")+(tScores[Faculty]=@$F$1)>0)'

# ---------------------------------------------------------------- 4.2.1 one faculty's distribution vs all
_bands = [(40, 49), (50, 59), (60, 69), (70, 79), (80, 89)]
_g421 = [[SP("Faculty"), None, None, None, IN("(All)", span=3)],
         [None],
         [H("Band", span=2), None, H("Students", span=2), None, H("", span=7)]]
_a421 = len(_g421) + 1
for lo, hi in _bands:
    r = len(_g421) + 1
    c = int(((_tot >= lo) & (_tot <= hi)).sum())
    _g421.append([C(f"{lo}–{hi}", span=2), None, OUT(f"=SUMPRODUCT({_SF}*(tScores[Total]>={lo})*(tScores[Total]<={hi}))", "int", span=2, ans=c), None,
                  BAR(f'=REPT("●",@D{r})', span=7, ans="●" * c)])
_b421 = len(_g421)
_g421 += [[None],
          [SP("Students"), None, None, None, OUT(f"=SUM(@D{_a421}:@D{_b421})", "int", ans=len(_S))],
          [SP("Busiest band"), None, None, None, OUT(f"=INDEX(@B{_a421}:@B{_b421},MATCH(MAX(@D{_a421}:@D{_b421}),@D{_a421}:@D{_b421},0))", span=2, ans="50–59")],
          [SP("Bands used"), None, None, None, OUT(f'=COUNTIF(@D{_a421}:@D{_b421},">0")&" of {len(_bands)}"', span=2, ans=f"5 of {len(_bands)}")]]
_fd = lambda f: _S.Total[_S.Faculty == f].astype(float)
_cnt = lambda s: [int(((s >= lo) & (s <= hi)).sum()) for lo, hi in _bands]
assert _cnt(_tot)[1] == max(_cnt(_tot)) and _cnt(_tot).count(max(_cnt(_tot))) == 3
I["4.2.1"] = [LV("A distribution: how many students in each band", _g421, [
    ("Read All", f"{', '.join(map(str, _cnt(_tot)))} students in the 40s to 80s: three equal bands in the middle, thin tails"),
    ("Change @F1 to Arts", f"All {len(_fd('Arts'))} students in two bands ({_fd('Arts').min():.0f}–{_fd('Arts').max():.0f}): a tight distribution"),
    ("Change @F1 to Law", f"Spread over {sum(1 for c in _cnt(_fd('Law')) if c)} bands from {_fd('Law').min():.0f} to {_fd('Law').max():.0f}: same school, very different shape"),
    ("Ask: 'Arts and Law: which average tells you more about a typical student?'", "Arts: the marks hug the average. In Law the average hides a wide spread"),
], reset="Reset: (All) in @F1", dv=[("@F1", _facs2)])]

# ---------------------------------------------------------------- 4.2.2 the 68-95-99.7 rule, tested
_m, _sd = _tot.mean(), _tot.std()
_g422 = [[SP("Within ± how many SDs of the mean"), None, None, None, IN(1, "0.0")],
         [None],
         [SP("Mean / SD"), None, None, None, OUT("=AVERAGE(tScores[Total])", "dec1", ans=_m), None, OUT("=STDEV.S(tScores[Total])", "dec1", ans=_sd)],
         [SP("From – to"), None, None, None, OUT('=TEXT(@F3-@F1*@H3,"0.0")&" – "&TEXT(@F3+@F1*@H3,"0.0")', span=4, ans=f"{_m - _sd:.1f} – {_m + _sd:.1f}")],
         [SP("A normal curve expects"), None, None, None, OUT("=NORM.DIST(@F1,0,1,TRUE)-NORM.DIST(-@F1,0,1,TRUE)", "pct1", ans=_ndist(1, 0, 1) - _ndist(-1, 0, 1))],
         [SP("Actually inside"), None, None, None, OUT("=COUNTIFS(tScores[Total],\">=\"&@F3-@F1*@H3,tScores[Total],\"<=\"&@F3+@F1*@H3)/COUNT(tScores[Total])", "pct1",
                                                           ans=float(((_tot >= _m - _sd) & (_tot <= _m + _sd)).mean()))],
         [SP("Close to normal here?"), None, None, None, CHK('=IF(ABS(@F6-@F5)<=0.08,"✔ within 8 points of the bell curve","✘ "&TEXT(ABS(@F6-@F5),"0%")&" off: the marks are not bell-shaped at this width")')]]
_in = lambda k: float(((_tot >= _m - k * _sd) & (_tot <= _m + k * _sd)).mean())
_ex = lambda k: _ndist(k, 0, 1) - _ndist(-k, 0, 1)
I["4.2.2"] = [LV("The 68–95–99.7 rule: test it on real marks", _g422, [
    ("Ask: 'If the marks were bell-shaped, what share would sit within 1 SD of the mean?'", "About 68%"),
    ("Read @F5 and @F6", f"Expected {_ex(1):.1%}; actually {_in(1):.1%}: {'✔ close' if abs(_in(1) - _ex(1)) <= .08 else '✘ off'}"),
    ("Type 2 in @F1", f"Expected {_ex(2):.1%}; actually {_in(2):.1%}"),
    ("Type 0.5 in @F1", f"Expected {_ex(0.5):.1%}; actually {_in(0.5):.1%}: the centre is {'thinner' if _in(0.5) < _ex(0.5) else 'fuller'} than a bell"),
    ("Ask: 'So can we use NORM.DIST on these marks?'", "Roughly, for big questions; check with a histogram (4.2.3) before relying on it"),
], reset="Reset: 1 in @F1", cf=_CHK("@F7"))]

# ---------------------------------------------------------------- 4.2.3 bin width changes the story (live chart)
_g423 = [[SP("First bin starts at"), None, None, None, IN(40, "int")],
         [SP("Bin width"), None, None, None, IN(10, "int")],
         [None],
         [H("Bin", span=3), None, None, H("Students", span=2)]]
_a423 = len(_g423) + 1
for k in range(8):
    r = len(_g423) + 1
    lo, hi = 40 + 10 * k, 49 + 10 * k
    c = int(((_tot >= lo) & (_tot <= hi)).sum()) if k < 5 else 0
    _g423.append([OUT(f'=IF(@$F$1+{k}*@$F$2>MAX(tScores[Total]),"",(@$F$1+{k}*@$F$2)&"–"&(@$F$1+{k + 1}*@$F$2-1))', span=3, ans=f"{lo}–{hi}" if k < 5 else ""), None, None,
                  OUT(f'=IF(@B{r}="",0,COUNTIFS(tScores[Total],">="&@$F$1+{k}*@$F$2,tScores[Total],"<"&@$F$1+{k + 1}*@$F$2))', "int", span=2, ans=c)])
_b423 = len(_g423)
_g423 += [[None],
          [SP("Students counted"), None, None, None, OUT(f"=SUM(@E{_a423}:@E{_b423})", "int", ans=len(_S))],
          [SP("Every student in a bin?"), None, None, None, CHK(f'=IF(@F{_b423 + 2}=COUNT(tScores[Total]),"✔ all "&COUNT(tScores[Total]),"✘ "&COUNT(tScores[Total])-@F{_b423 + 2}&" missed: start lower or widen the bins")')]]


def _bins(st, w):
    out = []
    k = 0
    while st + k * w <= _tot.max() and k < 8:
        out.append(int(((_tot >= st + k * w) & (_tot < st + (k + 1) * w)).sum()))
        k += 1
    return out


I["4.2.3"] = [LV("Histogram: the bin width changes the story", _g423, [
    ("Read width 10", f"Bars {', '.join(map(str, _bins(40, 10)))}: a flat-topped hill"),
    ("Type 5 in @F2", f"Bars {', '.join(map(str, _bins(40, 5)))}: more detail, and gaps and spikes appear"),
    ("Type 20 in @F2", f"Bars {', '.join(map(str, _bins(40, 20)))}: so coarse the shape disappears"),
    ("Type 10 in @F2 and 50 in @F1", "✘ students below 50 are missed: the first bin must start at or below the minimum"),
    ("Do it: Insert > Histogram > double-click the axis > Bin width 10", "Bars 4, 15, 15, 15, 1"),
], reset="Reset: 40 in @F1; 10 in @F2", cf=_CHK(f"@F{_b423 + 3}"),
    chart=dict(type="column", cats=f"@B{_a423}:@B{_b423}", vals=[f"@E{_a423}:@E{_b423}"], title="Students per bin", labels=True, height=240))]

# ---------------------------------------------------------------- 4.2.4 Pareto: where does the vital few end? (live chart)
_P = B("4.2.4")
_ps = _P.Sales.astype(float)
_cum = (_ps.cumsum() / _ps.sum()).tolist()
_g424 = [[SP("The 'vital few' make up"), None, None, None, IN(0.8, "pct0")],
         [None],
         [H("Product", span=3), None, None, H("Sales", span=2), None, H("Cumulative %", span=2), None, H("Vital few?", span=2)]]
_a424 = len(_g424) + 1
for k in range(len(_P)):
    r = len(_g424) + 1
    _g424.append([OUT(f"=INDEX({{Product:}},{k + 1})", span=3, ans=_P.Product.iloc[k]), None, None,
                  OUT(f"=INDEX({{Sales:}},{k + 1})", "#,##0", span=2, ans=float(_ps.iloc[k])), None,
                  OUT(f"=SUM(@E${_a424}:@E{r})/SUM({{Sales:}})", "pct0", span=2, ans=_cum[k]), None,
                  OUT(f'=IF(OR({k}=0,@G{r - 1 if k else r}<@$F$1),"✔","")' if k else '="✔"', span=2, ans="✔" if (k == 0 or _cum[k - 1] < 0.8) else "")])
_b424 = len(_g424)
_nv = lambda t: sum(1 for k in range(len(_cum)) if k == 0 or _cum[k - 1] < t)
_g424 += [[None],
          [SP("Products in the vital few"), None, None, None, OUT(f'=COUNTIF(@I{_a424}:@I{_b424},"✔")&" of {len(_P)}"', span=2, ans=f"{_nv(0.8)} of {len(_P)}")],
          [SP("Share of products"), None, None, None, OUT(f'=COUNTIF(@I{_a424}:@I{_b424},"✔")/{len(_P)}', "pct0", ans=_nv(0.8) / len(_P))]]
I["4.2.4"] = [LV("Pareto: find the vital few", _g424, [
    ("Ask: 'How many of the 12 products make 80% of sales?' Take guesses", f"{_nv(0.8)} ({_nv(0.8) / len(_P):.0%} of products): the 80/20 shape"),
    ("Type 50% in @F1", f"{_nv(0.5)}: the laptop alone makes {_cum[0]:.0%} of sales"),
    ("Type 95% in @F1", f"{_nv(0.95)} products: the last few percent take many small lines"),
    ("Ask: 'What would you do with the tail?'", "Keep them if customers expect them (noodles bring people in); just do not spend management time there"),
    ("Do it: select the table > Insert > Statistic Chart > Pareto", "Bars largest first with a cumulative % line"),
], reset="Reset: 80% in @F1", cf=[(f"@I{_a424}:@I{_b424}", f'=@I{_a424}="✔"', "good")],
    chart=dict(type="column", cats=f"@B{_a424}:@B{_b424}", vals=[f"@E{_a424}:@E{_b424}"], names=["Sales"], title="Pareto: sales (columns) and cumulative % (line)",
               combo=dict(vals=f"@G{_a424}:@G{_b424}", name="Cumulative %", y2=True, axis="Cumulative %"), y_fmt="#,##0", height=270))]

# ---------------------------------------------------------------- 4.2.5 percentile rank and bands
_g425 = [[SP("A student's mark"), None, None, None, IN(70, "int")],
         [SP("Top band starts at percentile"), None, None, None, IN(0.75, "0.00")],
         [None],
         [SP("Percentile rank"), None, None, None, OUT("=PERCENTRANK.INC(tScores[Total],MEDIAN(MIN(tScores[Total]),@F1,MAX(tScores[Total])))", "pct1", ans=_prk(_tot, 70))],
         [SP("In words"), None, None, None, OUT('="Scored higher than "&TEXT(@F4,"0%")&" of the class"', span=6, ans=f"Scored higher than {_prk(_tot, 70):.0%} of the class")],
         [SP("Top band cut-off mark"), None, None, None, OUT("=PERCENTILE.INC(tScores[Total],@F2)", "dec2", ans=_q(_tot, .75))],
         [SP("Band"), None, None, None, OUT('=IFS(@F1>=@F6,"Top "&TEXT(1-@F2,"0%"),@F1>=MEDIAN(tScores[Total]),"Upper middle",TRUE,"Lower half")', span=3, ans="Upper middle")],
         [None],
         [SP("Students per band: top / upper middle / lower half"), None, None, None, OUT('=COUNTIF(tScores[Total],">="&@F6)', "int", ans=int((_tot >= _q(_tot, .75)).sum())), None,
          OUT('=COUNTIFS(tScores[Total],">="&MEDIAN(tScores[Total]),tScores[Total],"<"&@F6)', "int", ans=int(((_tot >= _tot.median()) & (_tot < _q(_tot, .75))).sum())), None,
          OUT('=COUNTIF(tScores[Total],"<"&MEDIAN(tScores[Total]))', "int", ans=int((_tot < _tot.median()).sum()))]]
I["4.2.5"] = [LV("Percentile rank: higher than what share of the class?", _g425, [
    ("Read mark 70", f"Rank {_prk(_tot, 70):.1%}; the top band starts at {_q(_tot, .75):.0f}, so 70 is Upper middle"),
    ("Type 71 in @F1", f"Rank {_prk(_tot, 71):.1%}: Top 25%. One mark crosses the line"),
    ("Type 0.9 in @F2", f"Top band now starts at {_q(_tot, .9):.1f}: only {int((_tot >= _q(_tot, .9)).sum())} students make it"),
    ("Ask: 'Two students both scored 63. Why is their rank the same?'", "Ties share a rank: PERCENTRANK counts the marks strictly below"),
], reset="Reset: 70 in @F1; 0.75 in @F2")]

# ---------------------------------------------------------------- 4.2.6 z-scores: who did better, relative to their faculty?
_fz = sorted(_S.Faculty.unique())
_zF = lambda c, mk: (f'(@{mk}-AVERAGEIFS(tScores[Total],tScores[Faculty],@{c}))/STDEV.S(IF(tScores[Faculty]=@{c},tScores[Total]))')
_zp = lambda f, x: (x - _fd(f).mean()) / _fd(f).std()
_g426 = [[H("", span=4), None, None, None, H("Student A", span=3), None, None, H("Student B", span=3)],
         [SP("Faculty"), None, None, None, IN("Arts", span=3), None, None, IN("Engineering", span=3)],
         [SP("Mark"), None, None, None, IN(73, "int"), None, None, IN(76, "int")],
         [None],
         [SP("Faculty mean"), None, None, None, OUT("=AVERAGEIFS(tScores[Total],tScores[Faculty],@F2)", "dec1", ans=_fd("Arts").mean()), None, None,
          OUT("=AVERAGEIFS(tScores[Total],tScores[Faculty],@I2)", "dec1", ans=_fd("Engineering").mean())],
         [SP("Faculty SD"), None, None, None, OUT("=STDEV.S(IF(tScores[Faculty]=@F2,tScores[Total]))", "dec1", ans=_fd("Arts").std(), dyn=True), None, None,
          OUT("=STDEV.S(IF(tScores[Faculty]=@I2,tScores[Total]))", "dec1", ans=_fd("Engineering").std(), dyn=True)],
         [SP("z = (mark − mean) ÷ SD"), None, None, None, OUT("=STANDARDIZE(@F3,@F5,@F6)", "+0.00;-0.00", ans=_zp("Arts", 73)), None, None, OUT("=STANDARDIZE(@I3,@I5,@I6)", "+0.00;-0.00", ans=_zp("Engineering", 76))],
         [None],
         [SP("Higher raw mark"), None, None, None, OUT('=IF(@F3=@I3,"tie",IF(@F3>@I3,"A","B"))', ans="B")],
         [SP("Better relative to their faculty"), None, None, None, OUT('=IF(@F7=@I7,"tie",IF(@F7>@I7,"A","B"))', ans="A" if _zp("Arts", 73) > _zp("Engineering", 76) else "B")],
         [SP("Unusual (|z| > 2)?"), None, None, None, CHK('=IF(MAX(ABS(@F7),ABS(@I7))>2,"✔ yes: more than 2 SDs from their faculty mean","✘ neither is unusual")')]]
I["4.2.6"] = [LV("Z-scores: who did better, relative to their faculty?", _g426, [
    ("Ask: 'Arts 73 or Engineering 76: who did better?' Take a vote", "Most say Engineering: 76 is the bigger number"),
    ("Read the z row", f"A {_zp('Arts', 73):+.2f} vs B {_zp('Engineering', 76):+.2f}: Arts marks are tightly packed (SD {_fd('Arts').std():.1f}), so 73 stands out more"),
    ("Change B to Law and 75", f"z {_zp('Law', 75):+.2f}: ✔ unusual, the top of a weak, wide faculty"),
    ("Ask: 'When is comparing z-scores fair?'", "When both groups are roughly bell-shaped and big enough: Arts has only 7 students, so be careful"),
], reset="Reset: Arts and 73 for A; Engineering and 76 for B", dv=[("@F2", _fz), ("@I2", _fz)], cf=_CHK("@F11"))]

# ---------------------------------------------------------------- 4.2.7 pick the summary for the shape
_sm = ["Mean + SD", "Median + IQR", "Top-N share + cumulative %"]
_rows427 = [("Heights of 200 adult women (bell-shaped)", "Mean + SD", "Symmetric: mean and SD describe it fully"),
            ("House rents with a few mansions", "Median + IQR", "Skewed: the median ignores the mansions"),
            ("Sales across 12 products, one product huge", "Top-N share + cumulative %", "Few items carry most: Pareto"),
            ("Hospital length of stay (most short, some very long)", "Median + IQR", "Right-skewed, with outliers"),
            ("Exam marks, mean ≈ median, no outliers", "Mean + SD", "Roughly symmetric"),
            ("Customer spend: 10% of customers give 70% of revenue", "Top-N share + cumulative %", "A concentration question")]
_g427, _n427 = quiz(_rows427, head=("Data", "Summary", "Check", "Why"))
_r427 = len(_g427) + 2
_g427 += [[None], [SP("Live test on tRent (4.1): mean ÷ median"), None, None, None, OUT("=AVERAGE(tRent[AnnualRent])/MEDIAN(tRent[AnnualRent])", "0.00", ans=_rent.mean() / _rent.median())],
          [SP("Rule of thumb"), None, None, None, CHK(f'=IF(ABS(@F{_r427}-1)<=0.1,"✔ within 10%: mean + SD is fine","✘ more than 10% apart: report median + IQR")')]]
I["4.2.7"] = [LV("Pick the summary for the shape", _g427, [
    ("Read each data set. The class picks the summary in column F", "A tick or the right summary, and why"),
    ("Read the live test", f"Rents: mean is {_rent.mean() / _rent.median():.2f}× the median: ✘ report the median + IQR"),
    ("Ask: 'What picture goes with each summary?'", "Mean + SD → histogram; median + IQR → box plot; top-N → Pareto"),
], reset=f"Reset: select @F2:@F{_n427} and press Delete", dv=[(f"@F2:@F{_n427}", _sm)], cf=_CHK(f"@H2:@H{_n427}") + _CHK(f"@F{_r427 + 1}"))]


# ============================================================================================================== 4.3
_D = B("4.3.2")
_vars3 = ["Km", "ActualMins", "Fee", "Rating"]
_Dn = _D[_vars3].astype(float)
_cities = ["(All)"] + sorted(_D.City.unique())

# ---------------------------------------------------------------- 4.3.1 r simulator: direction + noise (live scatter)
_e = [0.8, -0.5, 0.3, -0.9, 0.6, 0.1, -0.7, 0.9, -0.2, -0.6, 0.4, -0.1]
_dirs = ["Up", "Down", "None"]
_g431 = [[SP("Direction"), None, None, None, IN("Up", span=2)],
         [SP("Noise (0 = none, 20 = lots)"), None, None, None, IN(5, "int")],
         [None],
         [SP("r"), None, None, None, OUT(f'=IFERROR(CORREL(@B7:@B18,@D7:@D18),"no spread: r cannot be computed")', "+0.00;-0.00", span=4, ans=None)],
         [SP("In words"), None, None, None,
          OUT('=IF(ISTEXT(@F4),"a flat line has no correlation",IF(ABS(@F4)>=0.7,"strong",IF(ABS(@F4)>=0.3,"moderate","weak"))&IF(@F4>0," positive"," negative"))', span=6, ans=None)],
         [H("x", span=2), None, H("y", span=2)]]
_xs = list(range(1, 13))
for k in range(12):
    r = len(_g431) + 1
    _g431.append([C(_xs[k], "int", span=2), None, OUT(f'=IF(@$F$1="Up",2,IF(@$F$1="Down",-2,0))*@B{r}+@$F$2*{_e[k]}*3', "0.0", span=2, ans=2 * _xs[k] + 5 * _e[k] * 3)])
_rr = lambda d, n: float(np.corrcoef(_xs, [d * 2 * x + n * e * 3 for x, e in zip(_xs, _e)])[0, 1])
_g431[3][4]["ans"] = _rr(1, 5)
_g431[4][4]["ans"] = "moderate positive"
I["4.3.1"] = [LV("r simulator: direction plus noise", _g431, [
    ("Ask: 'Noise 5, going up. Guess r.' Then read @F4", f"r = {_rr(1, 5):+.2f}: moderate, even though the trend is obvious by eye"),
    ("Type 0 in @F2", "r = +1.00: a perfect straight line"),
    ("Type 2, then 20 in @F2", f"{_rr(1, 2):+.2f}, then {_rr(1, 20):+.2f}: the same trend drowned in noise"),
    ("Change @F1 to Down, noise 2", f"{_rr(-1, 2):+.2f}: the sign gives the direction, the size gives the tightness"),
    ("Change @F1 to None, noise 0", "No spread: r cannot be computed. A flat line has no correlation"),
], reset="Reset: Up in @F1; 5 in @F2", dv=[("@F1", _dirs)],
    chart=dict(type="scatter", cats="@B7:@B18", vals=["@D7:@D18"], title="y against x", x_title="x", y_title="y", height=240))]

# ---------------------------------------------------------------- 4.3.2 r by hand
_chX = "CHOOSE(MATCH(@$F$1," + _arr(_vars3) + ",0)," + ",".join(f"tDeliv[{c}]" for c in _vars3) + ")"
_chY = _chX.replace("@$F$1", "@$F$2")
_sxy = lambda a, b: float(((_Dn[a] - _Dn[a].mean()) * (_Dn[b] - _Dn[b].mean())).sum())
_ssq = lambda a: float(np.sqrt(((_Dn[a] - _Dn[a].mean()) ** 2).sum()))
_g432 = [[SP("x"), None, None, None, IN("Km", span=2)],
         [SP("y"), None, None, None, IN("ActualMins", span=2)],
         [None],
         [SP("1. Σ (x − x̄)(y − ȳ): do they move together?"), None, None, None, OUT(f"=SUMPRODUCT(({_chX}-AVERAGE({_chX}))*({_chY}-AVERAGE({_chY})))", "#,##0.0", span=2, ans=_sxy("Km", "ActualMins"))],
         [SP("2. √Σ (x − x̄)²"), None, None, None, OUT(f"=SQRT(SUMPRODUCT(({_chX}-AVERAGE({_chX}))^2))", "#,##0.0", span=2, ans=_ssq("Km"))],
         [SP("3. √Σ (y − ȳ)²"), None, None, None, OUT(f"=SQRT(SUMPRODUCT(({_chY}-AVERAGE({_chY}))^2))", "#,##0.0", span=2, ans=_ssq("ActualMins"))],
         [SP("r = 1 ÷ (2 × 3)"), None, None, None, OUT("=@F4/(@F5*@F6)", "+0.000;-0.000", ans=_Dn.Km.corr(_Dn.ActualMins))],
         [SP("CORREL says"), None, None, None, OUT(f"=CORREL({_chX},{_chY})", "+0.000;-0.000", ans=_Dn.Km.corr(_Dn.ActualMins))],
         [SP("Same?"), None, None, None, CHK('=IF(ABS(@F7-@F8)<0.0005,"✔ the formula and CORREL agree","✘")')]]
_rc = lambda a, b: _Dn[a].corr(_Dn[b])
I["4.3.2"] = [LV("Pearson's r, built by hand", _g432, [
    ("Read Km vs ActualMins", f"Step 1 is big and positive: long trips go with long times. r = {_rc('Km', 'ActualMins'):+.3f}"),
    ("Change @F2 to Rating", f"r = {_rc('Km', 'Rating'):+.3f}: step 1 is small, the pluses and minuses cancel"),
    ("Change @F2 to Km", "r = +1.000: anything correlates perfectly with itself (the matrix diagonal)"),
    ("Ask: 'Why divide by steps 2 and 3?'", "To remove the units: km × minutes becomes a pure number between −1 and +1"),
], reset="Reset: Km in @F1; ActualMins in @F2", dv=[("@F1:@F2", _vars3)], cf=_CHK("@F9"))]

# ---------------------------------------------------------------- 4.3.3 the matrix, per city (heat colours)
_cf3 = '((@$F$1="(All)")+(tDeliv[City]=@$F$1)>0)'
_g433 = [[SP("City"), None, None, None, IN("(All)", span=3)],
         [None],
         [H("", span=2), None] + sum([[H(v, span=2), None] for v in _vars3], [])]
for i, a in enumerate(_vars3):
    row = [L(a, span=2), None]
    for j, b in enumerate(_vars3):
        row += [OUT(f"=CORREL(FILTER(tDeliv[{a}],{_cf3}),FILTER(tDeliv[{b}],{_cf3}))", "0.00", span=2, ans=_rc(a, b), dyn=True), None]
    _g433.append(row)
_g433 += [[None],
          [SP("Strongest pair (not the diagonal)"), None, None, None,
           OUT('=IF(MAX(ABS(@D5),ABS(@D6),ABS(@D7),ABS(@F6),ABS(@F7),ABS(@H7))=ABS(@D6),"Km & Fee",IF(MAX(ABS(@D5),ABS(@D6),ABS(@D7),ABS(@F6),ABS(@F7),ABS(@H7))=ABS(@D5),"Km & ActualMins","another pair"))', span=4, ans="Km & Fee")],
          [SP("Deliveries used"), None, None, None, OUT(f"=SUMPRODUCT({_cf3}*1)", "int", ans=len(_D))]]
_cityr = lambda c, a, b: _D[_D.City == c][a].astype(float).corr(_D[_D.City == c][b].astype(float))
I["4.3.3"] = [LV("Correlation matrix: every pair at once", _g433, [
    ("Read the grid", f"Diagonal all 1; Km–Fee {_rc('Km', 'Fee'):.2f} (the fee is priced by distance); Km–ActualMins {_rc('Km', 'ActualMins'):.2f}; Rating weak with everything"),
    ("Ask: 'Why is the grid a mirror image?'", "r(x, y) = r(y, x): the ToolPak shows only the lower half"),
    ("Change @F1 to Abuja", f"Km–ActualMins drops to {_cityr('Abuja', 'Km', 'ActualMins'):.2f} on {int((_D.City == 'Abuja').sum())} deliveries: small groups wobble"),
    ("Change @F1 to Ibadan", f"Km–Rating {_cityr('Ibadan', 'Km', 'Rating'):+.2f}: check the group sizes before you read anything into small differences"),
], reset="Reset: (All) in @F1", dv=[("@F1", _cities)],
    cf=[("@D4:@J7", "=ABS(@D4)>=0.7", "good"), ("@D4:@J7", "=ABS(@D4)<0.3", "blue")])]

# ---------------------------------------------------------------- 4.3.4 read the ToolPak triangle
_q434 = [("Why is the top-right half of the ToolPak table empty?", "It mirrors the bottom-left", ["It mirrors the bottom-left", "Excel ran out of room", "Those pairs are zero"]),
         ("Why is every diagonal value 1?", "A variable matches itself", ["A variable matches itself", "Excel's default setting", "Rounding"]),
         ("Km vs Fee is 1.000. What does that tell you?", "Fee is priced by km: one is redundant", ["Fee is priced by km: one is redundant", "Fees cause longer trips", "A data error"]),
         ("Rating's values are all small. Meaning?", "Rating barely follows the others", ["Rating barely follows the others", "Ratings are wrong", "Ratings cause delays"]),
         ("Which columns go in the Input Range?", "Number columns side by side", ["Number columns side by side", "Every column including City", "Exactly two columns"])]
_g434, _n434 = quiz([(q, a, "") for q, a, _ in _q434], head=("Question", "Answer", "Check", None))
_r434 = len(_g434) + 2
_g434 += [[None], [SP("ToolPak Km vs ActualMins (type it)"), None, None, None, IN(0.889, "0.000")],
          [SP("CORREL agrees?"), None, None, None, CHK(f'=IF(ABS(@F{_r434}-CORREL(tDeliv[Km],tDeliv[ActualMins]))<0.0005,"✔ "&TEXT(CORREL(tDeliv[Km],tDeliv[ActualMins]),"0.000"),"✘ CORREL gives "&TEXT(CORREL(tDeliv[Km],tDeliv[ActualMins]),"0.000"))')]]
I["4.3.4"] = [LV("Read the ToolPak correlation triangle", _g434, [
    ("Read each question. The class picks the answer in column F", "A tick or the right answer"),
    ("Ask: 'Why not put City in the Input Range?'", "Correlation needs numbers: text columns make the ToolPak stop with an error"),
    (f"Type 0.98 in @F{_r434}", "✘: a mis-copied value is caught against CORREL"),
    ("Do it: Data > Data Analysis > Correlation > Km:Rating with headers > Labels in first row", "The 4 × 4 triangle"),
], reset=f"Reset: select @F2:@F{_n434} and press Delete; 0.889 in @F{_r434}",
    dv=[(f"@F{i}", opts) for i, (_, _, opts) in enumerate(_q434, 2)], cf=_CHK(f"@H2:@H{_n434}") + _CHK(f"@F{_r434 + 1}"))]

# ---------------------------------------------------------------- 4.3.5 one typo hides a link
_F5 = B("4.3.5").astype({"FertiliserKg": float, "YieldTonnes": float})
_y5 = 'IF({FarmID:}="F115",@$F$1,{YieldTonnes:})'
_rf = lambda v: _F5.FertiliserKg.corr(_F5.YieldTonnes.where(_F5.FarmID != "F115", v))
_g435 = [[SP("F115's yield, as typed (tonnes)"), None, None, None, IN(59.5, "0.00")],
         [None],
         [SP("r, every farm"), None, None, None, OUT(f"=CORREL({{FertiliserKg:}},{_y5})", "+0.000;-0.000", ans=_rf(59.5), dyn=True)],
         [SP("r, without F115"), None, None, None, OUT('=CORREL(FILTER({FertiliserKg:},{FarmID:}<>"F115"),FILTER({YieldTonnes:},{FarmID:}<>"F115"))', "+0.000;-0.000", ans=_F5[_F5.FarmID != "F115"].FertiliserKg.corr(_F5[_F5.FarmID != "F115"].YieldTonnes), dyn=True)],
         [SP("F115 vs the other yields (z)"), None, None, None,
          OUT('=(@F1-AVERAGE(FILTER({YieldTonnes:},{FarmID:}<>"F115")))/STDEV.S(FILTER({YieldTonnes:},{FarmID:}<>"F115"))', "+0.0;-0.0", ans=(59.5 - _F5[_F5.FarmID != "F115"].YieldTonnes.mean()) / _F5[_F5.FarmID != "F115"].YieldTonnes.std(), dyn=True)],
         [SP("Verdict"), None, None, None, CHK('=IF(ABS(@F5)>3,"✘ F115 is "&TEXT(ABS(@F5),"0")&" SDs out: check it before trusting r",IF(ABS(@F3-@F4)>0.05,"✘ one farm still moves r by "&TEXT(ABS(@F3-@F4),"0.00"),"✔ F115 no longer distorts r"))')]]
I["4.3.5"] = [LV("Look before you trust r: one typo hides a link", _g435, [
    ("Read 59.5", f"r = {_rf(59.5):+.2f} with F115, {_F5[_F5.FarmID != 'F115'].FertiliserKg.corr(_F5[_F5.FarmID != 'F115'].YieldTonnes):+.2f} without: ✘ one farm hides the link"),
    ("Ask: 'F115 sits 5 SDs above the other farms. What probably happened?'", "A slipped decimal point: 5.95 typed as 59.5"),
    ("Type 5.95 in @F1", f"r = {_rf(5.95):+.2f}: ✔ the link reappears"),
    ("Type 0.595 in @F1", f"r = {_rf(0.595):+.2f}: a small wrong value hurts much less than a huge one"),
    ("Do it: Insert > Scatter on the two columns", "F115 floats far above the cloud"),
], reset="Reset: 59.5 in @F1", cf=_CHK("@F6"))]

# ---------------------------------------------------------------- 4.3.6 if fans caused cold drinks...
_Hh = B("4.3.6").astype({"MaxTempC": float, "Fans": float, "ColdDrinks": float})
_bF = np.polyfit(_Hh.Fans, _Hh.ColdDrinks, 1)
_bT = np.polyfit(_Hh.MaxTempC, _Hh.ColdDrinks, 1)
_g436 = [[SP("Month"), None, None, None, IN("Mar", span=2)],
         [SP("Fans sold that month"), None, None, None, IN(231, "int")],
         [None],
         [SP("Temperature that month (°C)"), None, None, None, OUT("=INDEX(tHeat[MaxTempC],MATCH(@F1,tHeat[Month],0))", "0.0", ans=36.4)],
         [SP("Actual cold drinks"), None, None, None, OUT("=INDEX(tHeat[ColdDrinks],MATCH(@F1,tHeat[Month],0))", "#,##0", ans=1674)],
         [SP("Prediction if fans caused drinks"), None, None, None, OUT("=MAX(0,INTERCEPT(tHeat[ColdDrinks],tHeat[Fans])+SLOPE(tHeat[ColdDrinks],tHeat[Fans])*@F2)", "#,##0", ans=max(0, _bF[1] + _bF[0] * 231))],
         [SP("Prediction from the heat"), None, None, None, OUT("=INTERCEPT(tHeat[ColdDrinks],tHeat[MaxTempC])+SLOPE(tHeat[ColdDrinks],tHeat[MaxTempC])*@F4", "#,##0", ans=_bT[1] + _bT[0] * 36.4)],
         [SP("Which story survives?"), None, None, None,
          OUT('=IF(ABS(@F6-@F5)<0.1*@F5,"Both fit: with the real fan sales you cannot tell the stories apart","Only the heat story: banning fans would not cool anyone\'s thirst")', span=8,
              ans="Both fit: with the real fan sales you cannot tell the stories apart")]]
I["4.3.6"] = [LV("If fans caused cold drinks: ban the fans and see", _g436, [
    ("Read March", f"Actual 1,674 drinks. Both predictions are close ({max(0, _bF[1] + _bF[0] * 231):,.0f} and {_bT[1] + _bT[0] * 36.4:,.0f}): the data cannot tell the stories apart"),
    ("Ask: 'A shop stops selling fans in March. What happens to cold drinks?' Type 0 in @F2",
     f"The fan story predicts {max(0, _bF[1]):,.0f} drinks; the heat story still predicts {_bT[1] + _bT[0] * 36.4:,.0f}"),
    ("Ask: 'Which would really happen?'", "People stay thirsty in 36°C heat: the heat drives both, fans do not drive drinks"),
    ("Change @F1 to Aug and @F2 to 74", "A cool month: both predictions drop together, because both follow the temperature"),
], reset="Reset: Mar in @F1; 231 in @F2", dv=[("@F1", list(_Hh.Month))])]

# ---------------------------------------------------------------- 4.3.7 remove the confounder (partial correlation)
_r3 = _Hh[["MaxTempC", "Fans", "ColdDrinks"]].corr()
_pr = lambda a, b, c: (a - b * c) / np.sqrt((1 - b * b) * (1 - c * c))
_g437 = [[SP("Hold temperature constant?"), None, None, None, IN("No")],
         [SP("Only months at or above (°C)"), None, None, None, IN(None, "0.0")],
         [None],
         [SP("Months used"), None, None, None, OUT('=IF(@F2="",ROWS(tHeat[Month]),COUNTIF(tHeat[MaxTempC],">="&@F2))', "int", ans=12)],
         [SP("r fans vs cold drinks (raw)"), None, None, None,
          OUT('=IF(@F2="",CORREL(tHeat[Fans],tHeat[ColdDrinks]),IFERROR(CORREL(FILTER(tHeat[Fans],tHeat[MaxTempC]>=@F2),FILTER(tHeat[ColdDrinks],tHeat[MaxTempC]>=@F2)),"too few months"))', "+0.00;-0.00",
              ans=_r3.loc["Fans", "ColdDrinks"], dyn=True)],
         [SP("r with temperature held constant"), None, None, None,
          OUT('=IF(@F1="No","(switch on)",(CORREL(tHeat[Fans],tHeat[ColdDrinks])-CORREL(tHeat[Fans],tHeat[MaxTempC])*CORREL(tHeat[ColdDrinks],tHeat[MaxTempC]))/SQRT((1-CORREL(tHeat[Fans],tHeat[MaxTempC])^2)*(1-CORREL(tHeat[ColdDrinks],tHeat[MaxTempC])^2)))',
              "+0.00;-0.00", ans="(switch on)")],
         [SP("Verdict"), None, None, None, CHK('=IF(@F1="No","✘ a confounder can hide in a raw r: hold it constant",IF(ABS(@F6)<0.3,"✔ the link vanishes: temperature was driving both","✔ a link remains after temperature"))')]]
_p37 = _pr(_r3.loc["Fans", "ColdDrinks"], _r3.loc["Fans", "MaxTempC"], _r3.loc["ColdDrinks", "MaxTempC"])
_hot = lambda t: _Hh[_Hh.MaxTempC >= t]
I["4.3.7"] = [LV("Confounding: hold the temperature constant", _g437, [
    ("Read the raw r", f"{_r3.loc['Fans', 'ColdDrinks']:+.2f}: fans and cold drinks look tightly linked"),
    ("Change @F1 to Yes", f"{_p37:+.2f}: ✔ with temperature held constant, the link vanishes"),
    ("Type 35 in @F2", f"Only the {len(_hot(35))} hottest months: raw r falls to {_hot(35).Fans.corr(_hot(35).ColdDrinks):+.2f}. Fix the heat and the 'link' mostly goes"),
    ("Ask: 'Name a confounder in your own work'", "Store size behind both sales and staff; age behind both income and blood pressure; rain behind both umbrellas and traffic"),
], reset="Reset: No in @F1; clear @F2", ok_empty=["@F2"], dv=[("@F1", ["Yes", "No"])], cf=_CHK("@F7"))]

# ---------------------------------------------------------------- 4.3.8 red pen: responsible or overclaiming?
_ok3 = ["Responsible", "Overclaims cause", "Missing r or n"]
_rows438 = [("Longer trips cause slow deliveries.", "Overclaims cause", "'Cause' needs an experiment; say 'linked with'"),
            ("Across 39 deliveries, longer trips were linked with longer times (r = 0.89).", "Responsible", "Says r, n and 'linked with'"),
            ("Distance and time are strongly correlated.", "Missing r or n", "How strong? On how many?"),
            ("Fan sales drive cold-drink sales in Kano.", "Overclaims cause", "Both follow the heat (4.3.7)"),
            ("Over 12 months, fans and cold drinks rose together (r = 0.99), both following temperature.", "Responsible", "Names the confounder"),
            ("Ratings are unrelated to distance.", "Missing r or n", "r = 0.10 on 39 trips: say 'weakly linked', with the numbers")]
_g438, _n438 = quiz(_rows438, head=("Sentence", "Verdict", "Check", "Why"))
I["4.3.8"] = [LV("Red pen: responsible or overclaiming?", _g438, [
    ("Read each sentence. The class gives the verdict in column F", "A tick or the right verdict, and why"),
    ("Ask: 'Which words are red flags?'", "causes, drives, leads to, because of, proves"),
    ("Ask: 'What four things does a responsible sentence carry?'", "r, n, 'linked with', and what else might explain it (plus the scatter)"),
], reset=f"Reset: select @F2:@F{_n438} and press Delete", dv=[(f"@F2:@F{_n438}", _ok3)], cf=_CHK(f"@H2:@H{_n438}"))]


# ============================================================================================================== 4.4
_Kx, _My = _Dn.Km, _Dn.ActualMins
_b4, _a4 = np.polyfit(_Kx, _My, 1)
_sse = lambda a, b: float(((_My - (a + b * _Kx)) ** 2).sum())
_res_sd = float(np.sqrt(_sse(_a4, _b4) / (len(_Kx) - 2)))           # = STEYX
_SL4 = "SLOPE(tDeliv[ActualMins],tDeliv[Km])"
_IN4 = "INTERCEPT(tDeliv[ActualMins],tDeliv[Km])"

# ---------------------------------------------------------------- 4.4.1 fit the line by eye
_g441 = [[SP("Your intercept (minutes at 0 km)"), None, None, None, IN(30, "0.0")],
         [SP("Your slope (minutes per km)"), None, None, None, IN(2, "0.00")],
         [None],
         [SP("Your squared error (SSE)"), None, None, None, OUT("=SUMPRODUCT(({ActualMins:}-(@F1+@F2*{Km:}))^2)", "#,##0", span=2, ans=_sse(30, 2))],
         [SP("Best line's SSE"), None, None, None, OUT("=SUMPRODUCT(({ActualMins:}-(INTERCEPT({ActualMins:},{Km:})+SLOPE({ActualMins:},{Km:})*{Km:}))^2)", "#,##0", span=2, ans=_sse(_a4, _b4))],
         [SP("You are worse by"), None, None, None, OUT("=@F4/@F5-1", "0%", ans=_sse(30, 2) / _sse(_a4, _b4) - 1)],
         [SP("Verdict"), None, None, None, CHK('=IF(@F6<=0.02,"✔ as good as least squares","✘ "&TEXT(@F6,"0%")&" more error than the best line: keep adjusting")')],
         [SP("The best line (reveal last)"), None, None, None, OUT('="Minutes = "&TEXT(INTERCEPT({ActualMins:},{Km:}),"0.0")&" + "&TEXT(SLOPE({ActualMins:},{Km:}),"0.00")&" × km"', span=6, ans=f"Minutes = {_a4:.1f} + {_b4:.2f} × km")]]
I["4.4.1"] = [LV("Fit the line by eye: beat least squares", _g441, [
    ("Ask two learners for an intercept and a slope. Type them in @F1 and @F2", "Their squared error and how far from the best line"),
    ("Type 20 in @F1 and 3 in @F2", f"{_sse(20, 3) / _sse(_a4, _b4) - 1:.0%} worse: close"),
    (f"Type {_a4:.1f} in @F1 and {_b4:.2f} in @F2", "✔ the least-squares line: no other line has a smaller squared error"),
    ("Ask: 'Why square the errors?'", "So misses above and below do not cancel, and big misses count extra"),
], reset="Reset: 30 in @F1; 2 in @F2", cf=_CHK("@F7"))]

# ---------------------------------------------------------------- 4.4.2 one rule, every city?
_cF4 = '((@$F$1="(All)")+(tDeliv[City]=@$F$1)>0)'
_fx, _fy = f"FILTER(tDeliv[Km],{_cF4})", f"FILTER(tDeliv[ActualMins],{_cF4})"


def _cityfit(c):
    s = _D if c == "(All)" else _D[_D.City == c]
    x, y = s.Km.astype(float), s.ActualMins.astype(float)
    b, a = np.polyfit(x, y, 1)
    return a, b, x.corr(y) ** 2, len(s)


_g442 = [[SP("City"), None, None, None, IN("(All)", span=3)],
         [None],
         [SP("Deliveries"), None, None, None, OUT(f"=SUMPRODUCT({_cF4}*1)", "int", ans=len(_D))],
         [SP("Slope (minutes per km)"), None, None, None, OUT(f"=SLOPE({_fy},{_fx})", "0.00", ans=_b4, dyn=True)],
         [SP("Intercept (minutes)"), None, None, None, OUT(f"=INTERCEPT({_fy},{_fx})", "0.0", ans=_a4, dyn=True)],
         [SP("R²"), None, None, None, OUT(f"=RSQ({_fy},{_fx})", "0.00", ans=_Kx.corr(_My) ** 2, dyn=True)],
         [SP("Equation"), None, None, None, OUT('="Minutes = "&TEXT(@F5,"0.0")&" + "&TEXT(@F4,"0.00")&" × km"', span=6, ans=f"Minutes = {_a4:.1f} + {_b4:.2f} × km")],
         [SP("Slope vs all cities"), None, None, None, CHK(f'=IF(ABS(@F4-{_SL4})<=0.3,"✔ within 0.3 min/km of the all-city slope","✘ "&TEXT(@F4-{_SL4},"+0.00;-0.00")&" min/km: a different rule here?")')]]
_ib = _cityfit("Ibadan")
I["4.4.2"] = [LV("Simple regression: does one rule fit every city?", _g442, [
    ("Read All", f"Minutes = {_a4:.1f} + {_b4:.2f} × km, R² {_Kx.corr(_My) ** 2:.2f} on {len(_D)} trips"),
    ("Change @F1 to Lagos", f"Slope {_cityfit('Lagos')[1]:.2f}: ✔ the same rule"),
    ("Change @F1 to Ibadan", f"Slope {_ib[1]:.2f} on only {_ib[3]} trips: ✘ is Ibadan slower per km, or is it noise?"),
    ("Change @F1 to Abuja", f"R² {_cityfit('Abuja')[2]:.2f}: a looser fit on {_cityfit('Abuja')[3]} trips"),
    ("Do it: Data > Data Analysis > Regression > Y: ActualMins, X: Km, Labels", f"Coefficients: Intercept {_a4:.2f}, Km {_b4:.2f}"),
], reset="Reset: (All) in @F1", dv=[("@F1", _cities)], cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 4.4.3 what the coefficients mean
_g443 = [[SP("Trip A (km)"), None, None, None, IN(5, "0.0")],
         [SP("Trip B (km)"), None, None, None, IN(15, "0.0")],
         [None],
         [SP("Predicted minutes, A / B"), None, None, None, OUT(f"={_IN4}+{_SL4}*@F1", "0.0", ans=_a4 + _b4 * 5), None, OUT(f"={_IN4}+{_SL4}*@F2", "0.0", ans=_a4 + _b4 * 15)],
         [SP("Difference"), None, None, None, OUT("=@H4-@F4", "0.0", ans=_b4 * 10)],
         [SP("Check: slope × extra km"), None, None, None, OUT(f"={_SL4}*(@F2-@F1)", "0.0", ans=_b4 * 10)],
         [SP("The slope says"), None, None, None, OUT(f'="Each extra km adds about "&TEXT({_SL4},"0.0")&" minutes"', span=6, ans=f"Each extra km adds about {_b4:.1f} minutes")],
         [SP("The intercept says"), None, None, None, OUT(f'="Even a very short trip takes about "&TEXT({_IN4},"0")&" minutes: pick-up, parking, handover"', span=8, ans=f"Even a very short trip takes about {_a4:.0f} minutes: pick-up, parking, handover")],
         [SP("Share of trip B that is fixed time"), None, None, None, OUT(f"={_IN4}/@H4", "0%", ans=_a4 / (_a4 + _b4 * 15))]]
I["4.4.3"] = [LV("Read the coefficients in minutes", _g443, [
    ("Read A = 5 km, B = 15 km", f"{_a4 + _b4 * 5:.1f} vs {_a4 + _b4 * 15:.1f} minutes: 10 extra km = {_b4 * 10:.1f} extra minutes = slope × 10"),
    ("Ask: 'A rider promises 30-minute delivery. Up to how many km?'", f"(30 − {_a4:.1f}) ÷ {_b4:.2f} ≈ {(30 - _a4) / _b4:.1f} km"),
    ("Type 3 in @F2", f"{_a4 / (_a4 + _b4 * 3):.0%} of a 3 km trip is the fixed part: cutting handover time helps short trips most"),
    ("Ask: 'Does the intercept mean a 0 km trip takes 20 minutes?'", "Not literally: no trip is 0 km. Read it as the fixed part of every trip"),
], reset="Reset: 5 in @F1; 15 in @F2")]

# ---------------------------------------------------------------- 4.4.4 R²: explained vs unexplained
_chX4 = "CHOOSE(MATCH(@$F$1,{\"Km\",\"Fee\",\"Rating\"},0),tDeliv[Km],tDeliv[Fee],tDeliv[Rating])"
_tss = float(((_My - _My.mean()) ** 2).sum())
_r2 = lambda v: _Dn[v].corr(_My) ** 2
_g444 = [[SP("Explain ActualMins with"), None, None, None, IN("Km", span=2)],
         [None],
         [SP("Total variation in minutes"), None, None, None, OUT("=DEVSQ(tDeliv[ActualMins])", "#,##0", span=2, ans=_tss)],
         [SP("Explained by the line"), None, None, None, OUT(f"=RSQ(tDeliv[ActualMins],{_chX4})*@F3", "#,##0", span=2, ans=_r2("Km") * _tss)],
         [SP("Left unexplained"), None, None, None, OUT("=@F3-@F4", "#,##0", span=2, ans=(1 - _r2("Km")) * _tss)],
         [SP("R² = explained ÷ total"), None, None, None, OUT("=@F4/@F3", "0.00", ans=_r2("Km"))],
         [SP("Explained"), None, None, None, BAR('=REPT("█",ROUND(@F6*30,0))&REPT("░",30-ROUND(@F6*30,0))', span=8, ans="█" * int(_r2("Km") * 30 + .5) + "░" * (30 - int(_r2("Km") * 30 + .5)))],
         [SP("In words"), None, None, None, OUT('=TEXT(@F6,"0%")&" of the ups and downs in delivery time line up with "&@F1', span=8, ans=f"{_r2('Km'):.0%} of the ups and downs in delivery time line up with Km")]]
I["4.4.4"] = [LV("R²: how much of the variation the line explains", _g444, [
    ("Read Km", f"R² {_r2('Km'):.2f}: {_r2('Km'):.0%} explained, {1 - _r2('Km'):.0%} left to traffic, weather, waiting"),
    ("Change @F1 to Rating", f"R² {_r2('Rating'):.2f}: almost nothing explained"),
    ("Change @F1 to Fee", f"R² {_r2('Fee'):.2f}: the same as Km, because the fee is priced by distance"),
    ("Ask: 'R² is 0.79. Is the model 79% accurate?'", "No: it explains 79% of the variation. Individual trips can still be 20 minutes off (4.4.5)"),
], reset="Reset: Km in @F1", dv=[("@F1", ["Km", "Fee", "Rating"])])]

# ---------------------------------------------------------------- 4.4.5 predict with a typical range
_g445 = [[SP("Trip length (km)"), None, None, None, IN(8, "0.0")],
         [None],
         [SP("FORECAST.LINEAR"), None, None, None, OUT("=FORECAST.LINEAR(@F1,tDeliv[ActualMins],tDeliv[Km])", "0.0", ans=_a4 + _b4 * 8)],
         [SP("Typical miss (STEYX)"), None, None, None, OUT("=STEYX(tDeliv[ActualMins],tDeliv[Km])", "0.0", ans=_res_sd)],
         [SP("Most trips this long take"), None, None, None, OUT('=TEXT(@F3-2*@F4,"0")&" to "&TEXT(@F3+2*@F4,"0")&" minutes"', span=4, ans=f"{_a4 + _b4 * 8 - 2 * _res_sd:.0f} to {_a4 + _b4 * 8 + 2 * _res_sd:.0f} minutes")],
         [SP("Promise to the customer"), None, None, None, OUT('="Within "&CEILING(@F3+2*@F4,5)&" minutes"', span=4, ans=f"Within {int(np.ceil((_a4 + _b4 * 8 + 2 * _res_sd) / 5) * 5)} minutes")],
         [SP("Inside the data (2.8–24.5 km)?"), None, None, None, CHK('=IF(AND(@F1>=MIN(tDeliv[Km]),@F1<=MAX(tDeliv[Km])),"✔ inside: the prediction is supported","✘ outside the data: the line is a guess here (4.4.6)")')]]
_pp = lambda k: _a4 + _b4 * k
I["4.4.5"] = [LV("Predict, and say how wrong it could be", _g445, [
    ("Ask: 'An 8 km trip. How long?' Then read @F3", f"{_pp(8):.1f} minutes on average"),
    ("Read @F5", f"Most such trips: {_pp(8) - 2 * _res_sd:.0f}–{_pp(8) + 2 * _res_sd:.0f} minutes. The single number hides a ±{2 * _res_sd:.0f}-minute range"),
    ("Type 20 in @F1", f"{_pp(20):.0f} minutes; promise within {int(np.ceil((_pp(20) + 2 * _res_sd) / 5) * 5)}"),
    ("Type 1 in @F1", "✘ outside the data: no trip that short was recorded"),
], reset="Reset: 8 in @F1", cf=_CHK("@F7"))]

# ---------------------------------------------------------------- 4.4.6 one far-out trip drags the line
_g446 = [[SP("Add one trip: km"), None, None, None, IN(None, "0.0")],
         [SP("… and its minutes"), None, None, None, IN(None, "0")],
         [None],
         [H("", span=4), None, None, None, H("39 trips", span=3), None, None, H("With the extra trip", span=3)],
         [SP("Slope"), None, None, None, OUT(f"={_SL4}", "0.00", span=3, ans=_b4), None, None,
          OUT('=IF(OR(@F1="",@F2=""),"?",((COUNT(tDeliv[Km])+1)*(SUMPRODUCT(tDeliv[Km],tDeliv[ActualMins])+@F1*@F2)-(SUM(tDeliv[Km])+@F1)*(SUM(tDeliv[ActualMins])+@F2))/((COUNT(tDeliv[Km])+1)*(SUMSQ(tDeliv[Km])+@F1^2)-(SUM(tDeliv[Km])+@F1)^2))',
              "0.00", span=3, ans="?")],
         [SP("Prediction for 10 km"), None, None, None, OUT(f"={_IN4}+{_SL4}*10", "0.0", span=3, ans=_pp(10)), None, None,
          OUT('=IF(@I5="?","?",(SUM(tDeliv[ActualMins])+@F2)/(COUNT(tDeliv[Km])+1)-@I5*(SUM(tDeliv[Km])+@F1)/(COUNT(tDeliv[Km])+1)+@I5*10)', "0.0", span=3, ans="?")],
         [None],
         [SP("Verdict"), None, None, None, CHK('=IF(@I5="?","✔ no extra trip yet",IF(ABS(@I5-@F5)>0.5,"✘ one trip moved the slope by "&TEXT(@I5-@F5,"+0.00;-0.00")&": check it, or model it separately","✔ the line barely moved"))', ans="✔ no extra trip yet")]]


def _fit_plus(k, m):
    x = np.append(_Kx.values, k)
    y = np.append(_My.values, m)
    b, a = np.polyfit(x, y, 1)
    return a, b


_h = _fit_plus(80, 120)
_n2 = _fit_plus(12, 120)
I["4.4.6"] = [LV("Limits: one far-out trip drags the whole line", _g446, [
    ("Ask: 'One inter-city trip, 80 km in 120 minutes, joins the data. What happens to the slope?' Type 80 and 120", f"Slope {_b4:.2f} → {_h[1]:.2f}: ✘ one trip flattens the rule for all the city trips"),
    ("Read the 10 km prediction", f"{_pp(10):.1f} → {_h[0] + _h[1] * 10:.1f} minutes: city customers get a worse promise because of one highway trip"),
    ("Type 12 in @F1 (keep 120)", f"Slope {_n2[1]:.2f}: a late trip in the middle of the range moves the slope much less than one far outside it"),
    ("Ask: 'So what do we do with long-distance trips?'", "Model them separately: the city line is valid only for 2.8–24.5 km"),
], reset="Reset: clear @F1:@F2", ok_empty=["@F1", "@F2"], cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 4.4.7 report-line linter (type a sentence)
_s0 = "Each km adds about 2.8 minutes to a delivery."
_g447 = [[SP("Report line (type your own)"), None, None, None, IN(_s0, span=9, wrap=True)],
         [None],
         [SP("Gives the equation"), None, None, None, CHK('=IF(AND(ISNUMBER(SEARCH("+",@F1)),ISNUMBER(SEARCH("km",@F1))),"✔","✘ write it out: minutes ≈ a + b × km")')],
         [SP("Gives R²"), None, None, None, CHK('=IF(OR(ISNUMBER(SEARCH("R²",@F1)),ISNUMBER(SEARCH("R2",@F1))),"✔","✘ how much does it explain?")')],
         [SP("Gives n"), None, None, None, CHK('=IF(OR(ISNUMBER(SEARCH("n =",@F1)),ISNUMBER(SEARCH("n=",@F1)),ISNUMBER(SEARCH("deliveries",@F1))),"✔","✘ on how many trips?")')],
         [SP("Gives the valid range"), None, None, None, CHK('=IF(ISNUMBER(SEARCH("valid",@F1)),"✔","✘ say where it holds (2.8-24.5 km)")')],
         [SP("Says association, not cause"), None, None, None, CHK('=IF(ISNUMBER(SEARCH("not proof",@F1))+ISNUMBER(SEARCH("association",@F1))+ISNUMBER(SEARCH("linked",@F1)),"✔","✘ add: association, not proof of cause")')],
         [None],
         [SP("Score"), None, None, None, OUT('=COUNTIF(@F3:@F7,"✔")&" / 5"', ans="0 / 5")]]
I["4.4.7"] = [LV("Report-line linter: type a sentence, get it marked", _g447, [
    ("Read the score", "0 / 5: true, but not a report line"),
    ("Ask the class to dictate a better line. Type it in @F1", "Each element they add turns green"),
    ("Paste the line from the PRACTICAL above into @F1", "5 / 5: equation, R², n, valid range, association"),
    ("Ask: 'Which missing piece is the most dangerous?'", "The valid range: without it someone will predict a 300 km trip"),
], reset=f"Reset: type '{_s0}' in @F1", cf=_CHK("@F3:@F7"))]


# ============================================================================================================== 4.5
_TS = B("4.5.1")
_sm = _TS.Sales_m.astype(float).values
_tt = np.arange(1, 37)
_mn = _TS.MonthNo.astype(int).values
_bT5, _aT5 = np.polyfit(_tt, _sm, 1)
_MON12 = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
_yr = lambda y: _sm[(y - 2023) * 12:(y - 2022) * 12]

# ---------------------------------------------------------------- 4.5.1 one year against the year before (live chart)
_g451 = [[SP("Year"), None, None, None, IN(2025, "0")],
         [None],
         [H("Month", span=2), None, H("This year", span=2), None, H("Year before", span=2)]]
_a451 = len(_g451) + 1
for m in range(1, 13):
    r = len(_g451) + 1
    _g451.append([C(_MON12[m - 1], span=2), None,
                  OUT(f"=SUMIFS(tMonthly[Sales_m],tMonthly[t],(@$F$1-2023)*12+{m})", "0.0", span=2, ans=float(_yr(2025)[m - 1])), None,
                  OUT(f'=IF(@$F$1=2023,NA(),SUMIFS(tMonthly[Sales_m],tMonthly[t],(@$F$1-2024)*12+{m}))', "0.0", span=2, ans=float(_yr(2024)[m - 1]))])
_b451 = len(_g451)
_g451 += [[None],
          [SP("Year total (₦m)"), None, None, None, OUT(f"=SUM(@D{_a451}:@D{_b451})", "0.0", ans=float(_yr(2025).sum()))],
          [SP("Growth on the year before"), None, None, None, OUT(f'=IFERROR(@F{_b451 + 2}/SUM(@F{_a451}:@F{_b451})-1,"(no earlier year)")', "+0.0%;-0.0%", ans=float(_yr(2025).sum() / _yr(2024).sum() - 1))],
          [SP("Equal steps, in time order?"), None, None, None, CHK('=IF(ROWS(tMonthly[t])=MAX(tMonthly[t]),"✔ one value per month, none missing: a proper time series","✘ gaps")')]]
I["4.5.1"] = [LV("A time series: this year against the year before", _g451, [
    ("Read 2025", f"₦{_yr(2025).sum():.1f}m, {_yr(2025).sum() / _yr(2024).sum() - 1:+.1%} on 2024; both lines rise to a December peak"),
    ("Type 2024 in @F1", f"{_yr(2024).sum() / _yr(2023).sum() - 1:+.1%} on 2023: the same shape, a little lower"),
    ("Ask: 'Name the three things you can see in the chart'", "A rising trend, a December spike every year, and month-to-month noise"),
    ("Type 2023 in @F1", "No earlier year: the second line disappears (#N/A is not plotted)"),
], reset="Reset: 2025 in @F1", dv=[("@F1", [2023, 2024, 2025])], cf=_CHK(f"@F{_b451 + 4}"),
    chart=dict(type="line", cats=f"@B{_a451}:@B{_b451}", vals=[f"@D{_a451}:@D{_b451}", f"@F{_a451}:@F{_b451}"], names=["This year", "Year before"], title="Monthly sales (₦m)", legend=True, height=250))]

# ---------------------------------------------------------------- 4.5.2 trend: the window you choose
_win = lambda a, b: float(np.polyfit(_tt[a - 1:b], _sm[a - 1:b], 1)[0])
_g452 = [[SP("From month t"), None, None, None, IN(1, "int")],
         [SP("To month t"), None, None, None, IN(36, "int")],
         [None],
         [SP("From – to"), None, None, None, OUT('=INDEX(tMonthly[Month],@F1)&" – "&INDEX(tMonthly[Month],@F2)', span=4, ans="Jan 2023 – Dec 2025")],
         [SP("Trend (₦m per month)"), None, None, None, OUT('=IF(@F2-@F1<2,"pick at least 3 months",SLOPE(FILTER(tMonthly[Sales_m],(tMonthly[t]>=@F1)*(tMonthly[t]<=@F2)),FILTER(tMonthly[t],(tMonthly[t]>=@F1)*(tMonthly[t]<=@F2))))',
                                                         "+0.00;-0.00", ans=_win(1, 36), dyn=True)],
         [SP("Per year"), None, None, None, OUT('=IF(ISNUMBER(@F5),@F5*12,"")', "+0.0;-0.0", ans=_win(1, 36) * 12)],
         [SP("Story"), None, None, None, CHK('=IF(NOT(ISNUMBER(@F5)),"✘ too short",IF(@F2-@F1<11,"✘ under a year: the season can fake a trend","✔ "&IF(@F5>0,"rising","falling")&" over a full year or more"))')]]
I["4.5.2"] = [LV("Trend: it depends on the window", _g452, [
    ("Read all 36 months", f"+₦{_win(1, 36):.2f}m a month (≈ ₦{_win(1, 36) * 12:.1f}m a year): ✔ the long-run direction"),
    ("Type 10 in @F1 and 12 in @F2", f"Oct–Dec 2023: {_win(10, 12):+.2f} a month: ✘ the run-up to December, not a trend"),
    ("Type 12 in @F1 and 14 in @F2", f"Dec 2023–Feb 2024: {_win(12, 14):+.2f}: ✘ 'sales are collapsing!'. Just January after Christmas"),
    ("Ask: 'What is the shortest honest window for a trend in monthly sales?'", "At least 12 months, so every season is in it once"),
], reset="Reset: 1 in @F1; 36 in @F2", cf=_CHK("@F7"))]

# ---------------------------------------------------------------- 4.5.3 seasonal index, with and without the trend
_raw_ix = [float(_sm[_mn == m].mean() / _sm.mean()) for m in range(1, 13)]
_trend = _aT5 + _bT5 * _tt
_det_ix = [float((_sm / _trend)[_mn == m].mean()) for m in range(1, 13)]
_g453 = [[SP("Take the trend out first?"), None, None, None, IN("No")],
         [None],
         [H("Month", span=2), None, H("Index", span=2), None, H("", span=7)]]
_a453 = len(_g453) + 1
for m in range(1, 13):
    r = len(_g453) + 1
    _g453.append([C(_MON12[m - 1], span=2), None,
                  OUT(f'=IF(@$F$1="No",AVERAGEIFS(tMonthly[Sales_m],tMonthly[MonthNo],{m})/AVERAGE(tMonthly[Sales_m]),SUMPRODUCT((tMonthly[MonthNo]={m})*tMonthly[Sales_m]/(INTERCEPT(tMonthly[Sales_m],tMonthly[t])+SLOPE(tMonthly[Sales_m],tMonthly[t])*tMonthly[t]))/3)',
                      "0.00", span=2, ans=_raw_ix[m - 1]), None,
                  BAR(f'=REPT("█",MAX(0,ROUND((@D{r}-0.7)*40,0)))', span=7, ans="█" * max(0, int((_raw_ix[m - 1] - 0.7) * 40 + .5)))])
_b453 = len(_g453)
_g453 += [[None],
          [SP("Strongest month"), None, None, None, OUT(f"=INDEX(@B{_a453}:@B{_b453},MATCH(MAX(@D{_a453}:@D{_b453}),@D{_a453}:@D{_b453},0))", ans="Dec")],
          [SP("Weakest month"), None, None, None, OUT(f"=INDEX(@B{_a453}:@B{_b453},MATCH(MIN(@D{_a453}:@D{_b453}),@D{_a453}:@D{_b453},0))", ans=_MON12[int(np.argmin(_raw_ix))])]]
I["4.5.3"] = [LV("Seasonality: a seasonal index for every month", _g453, [
    ("Read the raw index", f"Dec {_raw_ix[11]:.2f} (≈ {_raw_ix[11] - 1:+.0%} on an average month); weakest {_MON12[int(np.argmin(_raw_ix))]} {min(_raw_ix):.2f}"),
    ("Ask: 'Is January really that weak, or is it just early in the year?'", "Early months come before a year of growth, so the raw index is biased"),
    ("Change @F1 to Yes", f"Jan {_raw_ix[0]:.2f} → {_det_ix[0]:.2f}; Dec {_raw_ix[11]:.2f} → {_det_ix[11]:.2f}: with the trend removed, the season is cleaner"),
    ("Ask: 'How would a shop use this?'", "Stock and staff December at about 1.3× an average month; plan promotions for the weak months"),
], reset="Reset: No in @F1", dv=[("@F1", ["Yes", "No"])])]

# ---------------------------------------------------------------- 4.5.4 moving average: pick the window (live chart, 2025)
_ma = lambda t, w: float(_sm[max(0, t - w):t].mean())
_g454 = [[SP("Window (months)"), None, None, None, IN(3, "int")],
         [None],
         [H("Month", span=2), None, H("Actual", span=2), None, H("Moving average", span=3)]]
_a454 = len(_g454) + 1
for k in range(12):
    t = 25 + k
    r = len(_g454) + 1
    _g454.append([C(_MON12[k], span=2), None, OUT(f"=INDEX(tMonthly[Sales_m],{t})", "0.0", span=2, ans=float(_sm[t - 1])), None,
                  OUT(f'=AVERAGEIFS(tMonthly[Sales_m],tMonthly[t],">"&{t}-@$F$1,tMonthly[t],"<="&{t})', "0.0", span=3, ans=_ma(t, 3))])
_b454 = len(_g454)
_g454 += [[None],
          [SP("December: actual vs moving average"), None, None, None, OUT(f'=TEXT(@D{_b454},"0.0")&" vs "&TEXT(@F{_b454},"0.0")', span=3, ans=f"{_sm[35]:.1f} vs {_ma(36, 3):.1f}")],
          [SP("Lag"), None, None, None, OUT('="the average trails the actual by about "&TEXT((@F1-1)/2,"0.0")&" month(s)"', span=6, ans="the average trails the actual by about 1.0 month(s)")]]
I["4.5.4"] = [LV("Moving average: choose the window", _g454, [
    ("Read window 3", f"December: {_sm[35]:.1f} actual vs {_ma(36, 3):.1f} average: the spike is softened"),
    ("Type 12 in @F1", f"{_ma(36, 12):.1f} in December: a 12-month window removes the season completely and leaves the trend"),
    ("Type 1 in @F1", "The average equals the actual: no smoothing at all"),
    ("Ask: 'What does a long window cost?'", "Lag: it reacts late. A 12-month average still shows the old level months after a change"),
], reset="Reset: 3 in @F1",
    chart=dict(type="line", cats=f"@B{_a454}:@B{_b454}", vals=[f"@D{_a454}:@D{_b454}", f"@F{_a454}:@F{_b454}"], names=["Actual", "Moving average"], title="2025 sales and moving average (₦m)", legend=True, height=240))]

# ---------------------------------------------------------------- 4.5.5 three forecasts for one month
_g455 = [[SP("Forecast month t (37 = Jan 2026)"), None, None, None, IN(37, "int")],
         [None],
         [SP("Calendar month"), None, None, None, OUT('=INDEX({"Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"},MOD(@F1-1,12)+1)', ans="Jan")],
         [SP("Straight line (FORECAST.LINEAR)"), None, None, None, OUT("=FORECAST.LINEAR(@F1,tMonthly[Sales_m],tMonthly[t])", "0.0", ans=_aT5 + _bT5 * 37)],
         [SP("Same month last year × annual growth"), None, None, None,
          OUT("=INDEX(tMonthly[Sales_m],36-12+MOD(@F1-1,12)+1)*SUMIFS(tMonthly[Sales_m],tMonthly[t],\">=25\")/SUMIFS(tMonthly[Sales_m],tMonthly[t],\">=13\",tMonthly[t],\"<=24\")", "0.0",
              ans=float(_sm[24] * _yr(2025).sum() / _yr(2024).sum()))],
         [SP("FORECAST.ETS (trend + season)"), None, None, None, OUT("=FORECAST.ETS(@F1,tMonthly[Sales_m],tMonthly[t])", "0.0", ans="(Excel works it out)")],
         [None],
         [SP("Line vs seasonal guess"), None, None, None, CHK('=IF(ABS(@F4-@F5)/@F5>0.05,"✘ the straight line misses the season by "&TEXT(ABS(@F4/@F5-1),"0%"),"✔ close: an ordinary month")')]]
_sg = lambda t: float(_sm[24 + (t - 1) % 12] * _yr(2025).sum() / _yr(2024).sum())
I["4.5.5"] = [LV("Three forecasts for the same month", _g455, [
    ("Read January 2026", f"Line {_aT5 + _bT5 * 37:.1f} vs seasonal guess {_sg(37):.1f}: ✘ the line forgets January's dip after Christmas"),
    ("Ask: 'Where will ETS land?' Then read @F6", "Near the seasonal guess: ETS learns both the trend and the 12-month pattern"),
    ("Type 48 in @F1 (Dec 2026)", f"Line {_aT5 + _bT5 * 48:.1f} vs seasonal {_sg(48):.1f}: now the line is far too low for December"),
    ("Type 44 in @F1 (Aug 2026)", f"Line {_aT5 + _bT5 * 44:.1f} vs seasonal {_sg(44):.1f}: ✔ an ordinary month, where the methods agree"),
], reset="Reset: 37 in @F1", cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 4.5.6 MAE and MAPE: which method wins?
_A6 = B("4.5.6")
_act = _A6.Actual.astype(float).values
_fc_lin = _A6.Forecast.astype(float).values
_fc_sn = _sm[18:24] * (1 + 0.10)
_meths = ["Straight line (given)", "Same month last year + growth", "Last actual (June) repeated"]
_g456 = [[SP("Method"), None, None, None, IN(_meths[0], span=5)],
         [SP("Growth for 'last year + growth'"), None, None, None, IN(0.1, "pct0")],
         [None],
         [H("Month", span=2), None, H("Actual", span=2), None, H("Forecast", span=2), None, H("Error", span=2)]]
_a456 = len(_g456) + 1
for k in range(6):
    r = len(_g456) + 1
    _g456.append([OUT(f"=INDEX({{Month:}},{k + 1})", span=2, ans=_A6.Month.iloc[k]), None, OUT(f"=INDEX({{Actual:}},{k + 1})", "0.0", span=2, ans=float(_act[k])), None,
                  OUT(f'=IF(@$F$1={_x(_meths[0])},INDEX({{Forecast:}},{k + 1}),IF(@$F$1={_x(_meths[1])},INDEX(tMonthly[Sales_m],{19 + k})*(1+@$F$2),INDEX(tMonthly[Sales_m],30)))', "0.0", span=2, ans=float(_fc_lin[k])), None,
                  OUT(f"=@D{r}-@F{r}", "+0.0;-0.0", span=2, ans=float(_act[k] - _fc_lin[k]))])
_b456 = len(_g456)
_mae = lambda f: float(np.abs(_act - f).mean())
_mape = lambda f: float((np.abs(_act - f) / _act).mean())
_g456 += [[None],
          [SP("MAE (₦m)"), None, None, None, OUT(f"=SUMPRODUCT(ABS(@H{_a456}:@H{_b456}))/6", "0.00", ans=_mae(_fc_lin))],
          [SP("MAPE"), None, None, None, OUT(f"=SUMPRODUCT(ABS(@H{_a456}:@H{_b456})/@D{_a456}:@D{_b456})/6", "0.0%", ans=_mape(_fc_lin))],
          [SP("Bias (average error)"), None, None, None, OUT(f"=AVERAGE(@H{_a456}:@H{_b456})", "+0.00;-0.00", ans=float((_act - _fc_lin).mean()))],
          [SP("Verdict"), None, None, None, CHK(f'=IF(@F{_b456 + 3}<=0.05,"✔ under 5% average error",IF(@F{_b456 + 4}>0,"✘ "&TEXT(@F{_b456 + 3},"0%")&" off, mostly too low","✘ "&TEXT(@F{_b456 + 3},"0%")&" off, mostly too high"))')]]
_fc_rep = np.repeat(_sm[29], 6)
I["4.5.6"] = [LV("MAE and MAPE: which method wins?", _g456, [
    ("Read the straight line", f"MAPE {_mape(_fc_lin):.1%}, bias {float((_act - _fc_lin).mean()):+.2f}: ✘ it misses the year-end rise"),
    (f"Change @F1 to {_meths[1]}", f"MAPE {_mape(_fc_sn):.1%}: ✔ the season is built in"),
    (f"Change @F1 to {_meths[2]}", f"MAPE {_mape(_fc_rep):.1%}: the naive benchmark. Any method must beat this"),
    ("Type 15% in @F2 (with method 2)", f"MAPE {_mape(_sm[18:24] * 1.15):.1%}: choosing the growth rate matters as much as the method"),
], reset=f"Reset: {_meths[0]} in @F1; 10% in @F2", dv=[("@F1", _meths)], cf=_CHK(f"@F{_b456 + 5}"))]

# ---------------------------------------------------------------- 4.5.7 a confidence band that widens (live chart)
_sey = float(np.sqrt(((_sm - (_aT5 + _bT5 * _tt)) ** 2).sum() / 34))
_z = {0.8: 1.2816, 0.9: 1.6449, 0.95: 1.96}
_g457 = [[SP("Confidence level"), None, None, None, IN(0.95, "pct0")],
         [None],
         [H("Month t", span=2), None, H("Lower", span=2), None, H("Forecast", span=2), None, H("Upper", span=2)]]
_a457 = len(_g457) + 1
for h in range(1, 7):
    r = len(_g457) + 1
    fc = _aT5 + _bT5 * (36 + h)
    hw = 1.96 * _sey * np.sqrt(1 + h / 6)
    _g457.append([C(36 + h, "int", span=2), None,
                  OUT(f"=@F{r}-NORM.S.INV((1+@$F$1)/2)*STEYX(tMonthly[Sales_m],tMonthly[t])*SQRT(1+{h}/6)", "0.0", span=2, ans=fc - hw), None,
                  OUT(f"=FORECAST.LINEAR(@B{r},tMonthly[Sales_m],tMonthly[t])", "0.0", span=2, ans=fc), None,
                  OUT(f"=@F{r}+NORM.S.INV((1+@$F$1)/2)*STEYX(tMonthly[Sales_m],tMonthly[t])*SQRT(1+{h}/6)", "0.0", span=2, ans=fc + hw)])
_b457 = len(_g457)
_g457 += [[None],
          [SP("Band width, month 1 → month 6"), None, None, None, OUT(f'=TEXT(@H{_a457}-@D{_a457},"0.0")&" → "&TEXT(@H{_b457}-@D{_b457},"0.0")&" ₦m"', span=4,
                                                                      ans=f"{2 * 1.96 * _sey * np.sqrt(1 + 1 / 6):.1f} → {2 * 1.96 * _sey * np.sqrt(2):.1f} ₦m")]]
_bw = lambda c, h: 2 * _z[c] * _sey * np.sqrt(1 + h / 6)
I["4.5.7"] = [LV("Confidence band: honest about uncertainty", _g457, [
    ("Read 95%", f"Next month ₦{_aT5 + _bT5 * 37:.1f}m, but anywhere in a ₦{_bw(0.95, 1):.0f}m band; by month 6 the band is ₦{_bw(0.95, 6):.0f}m wide"),
    ("Type 80% in @F1", f"Narrower (₦{_bw(0.8, 1):.0f}m) but wrong more often: 1 month in 5 lands outside"),
    ("Ask: 'Why does the band widen with time?'", "Errors pile up: the further ahead, the less the past tells you"),
    ("Do it: select t and Sales_m > Data > Forecast Sheet > Forecast End 42 > Create", "Excel's own band (from ETS) on a new sheet"),
], reset="Reset: 95% in @F1", dv=[("@F1", {"validate": "list", "source": ["80%", "90%", "95%"]})],
    chart=dict(type="line", cats=f"@B{_a457}:@B{_b457}", vals=[f"@D{_a457}:@D{_b457}", f"@F{_a457}:@F{_b457}", f"@H{_a457}:@H{_b457}"], names=["Lower", "Forecast", "Upper"],
               title="Forecast with a band (straight-line method)", legend=True, height=240))]

# ---------------------------------------------------------------- 4.5.8 which assumption broke? + a shock what-if
_as = ["Trend continues", "Season repeats", "No big shocks"]
_rows458 = [("A rival supermarket opens next door in March", "Trend continues", "Growth slows from now on"),
            ("Easter moves from April to March this year", "Season repeats", "The holiday bump shifts month"),
            ("Fuel price doubles overnight", "No big shocks", "A one-off jolt to every number"),
            ("Bank strike shuts card payments for 2 weeks", "No big shocks", "A sudden dip, then recovery"),
            ("The shop starts selling online and doubles its customers", "Trend continues", "A new, steeper trend"),
            ("Schools resume a month later than usual", "Season repeats", "Back-to-school demand moves")]
_g458, _n458 = quiz(_rows458, head=("What happened", "Assumption broken", "Check", "Why"))
_r458 = len(_g458) + 2
_g458 += [[None], [SP("Shock: sales drop by (from next month)"), None, None, None, IN(0, "pct0")],
          [SP("Straight-line forecast, next month (₦m)"), None, None, None, OUT("=FORECAST.LINEAR(37,tMonthly[Sales_m],tMonthly[t])", "0.0", ans=_aT5 + _bT5 * 37)],
          [SP("What actually happens (₦m)"), None, None, None, OUT(f"=@F{_r458 + 1}*(1-@F{_r458})", "0.0", ans=_aT5 + _bT5 * 37)],
          [SP("Forecast error"), None, None, None, OUT(f"=@F{_r458 + 1}/@F{_r458 + 2}-1", "0%", ans=0)]]
I["4.5.8"] = [LV("Which assumption broke?", _g458, [
    ("Read each event. The class names the assumption it breaks", "A tick or the right assumption, and why"),
    (f"Type 20% in @F{_r458}", "The forecast is 25% too high: no method could have seen the shock coming"),
    ("Ask: 'So is forecasting pointless?'", "No: write the assumptions down, watch for these events, and re-forecast when one happens"),
], reset=f"Reset: select @F2:@F{_n458} and press Delete; 0% in @F{_r458}", dv=[(f"@F2:@F{_n458}", _as)], cf=_CHK(f"@H2:@H{_n458}"))]

# ---------------------------------------------------------------- 4.5.9 method recommender + live check on tMonthly
_g459 = [[SP("Does the series have a trend?"), None, None, None, IN("Yes")],
         [SP("Does it repeat every year?"), None, None, None, IN("Yes")],
         [SP("Months of history"), None, None, None, IN(36, "int")],
         [None],
         [SP("Use"), None, None, None, OUT('=IF(@F2="Yes",IF(@F3>=24,"FORECAST.ETS / Forecast Sheet","Seasonal naive (same month last year): ETS needs 2 full years"),IF(@F1="Yes","FORECAST.LINEAR / trendline","Moving average"))', span=8,
                                             ans="FORECAST.ETS / Forecast Sheet")],
         [None],
         [SP("tMonthly: trend per year (₦m)"), None, None, None, OUT("=SLOPE(tMonthly[Sales_m],tMonthly[t])*12", "+0.0;-0.0", ans=_bT5 * 12)],
         [SP("tMonthly: December index"), None, None, None, OUT("=AVERAGEIFS(tMonthly[Sales_m],tMonthly[MonthNo],12)/AVERAGE(tMonthly[Sales_m])", "0.00", ans=_raw_ix[11])],
         [SP("Your answers match the data?"), None, None, None,
          CHK('=IF(AND((@F7>1)=(@F1="Yes"),(@F8>1.1)=(@F2="Yes")),"✔ trend and season both confirmed","✘ look again: trend "&TEXT(@F7,"+0.0")&" a year, December index "&TEXT(@F8,"0.00"))')]]
I["4.5.9"] = [LV("Choose the method from the shape of the series", _g459, [
    ("Read the recommendation", "Trend + season + 36 months: FORECAST.ETS"),
    ("Type 18 in @F3", "Seasonal naive: ETS needs two full seasons to learn the pattern"),
    ("Change @F2 to No", "✘ the data disagrees: December is 1.3× an average month"),
    ("Change @F1 and @F2 to No", "Moving average: for a flat, noisy series"),
], reset="Reset: Yes in @F1:@F2; 36 in @F3", dv=[("@F1:@F2", ["Yes", "No"])], cf=_CHK("@F9"))]


# ============================================================================================================== 4.6
_BK = dict(P=1200, C=750, U=2400, F=650000)
_pf = lambda P=1200, C=750, U=2400, F=650000: U * (P - C) - F
_NG = '"₦#,##0;-₦#,##0"'
_ngf = "₦#,##0;-₦#,##0"
_ng = lambda v: f"₦{v:,.0f}" if v >= 0 else f"−₦{-v:,.0f}"

# ---------------------------------------------------------------- 4.6.1 base vs what-if, side by side
_g461 = [[H("", span=4), None, None, None, H("Base", span=2), None, H("What-if (type here)", span=2)],
         [SP("Price per loaf (₦)"), None, None, None, OUT("=1200", "naira", span=2, ans=1200), None, IN(1200, "naira", span=2)],
         [SP("Cost per loaf (₦)"), None, None, None, OUT("=750", "naira", span=2, ans=750), None, IN(750, "naira", span=2)],
         [SP("Units sold"), None, None, None, OUT("=2400", "int", span=2, ans=2400), None, IN(2400, "int", span=2)],
         [SP("Fixed costs (₦)"), None, None, None, OUT("=650000", "naira", span=2, ans=650000), None, IN(650000, "naira", span=2)],
         [None],
         [SP("Profit = Units × (Price − Cost) − Fixed"), None, None, None, OUT("=@F4*(@F2-@F3)-@F5", _ngf, span=2, ans=430000), None, OUT("=@H4*(@H2-@H3)-@H5", _ngf, span=2, ans=430000)],
         [SP("Change in profit"), None, None, None, None, None, OUT("=@H7-@F7", "+₦#,##0;-₦#,##0;₦0", span=2, ans=0)],
         [SP("Verdict"), None, None, None, CHK('=IF(@H7=@F7,"✔ no change yet: type a what-if in column H",IF(@H7<0,"✘ the bakery now makes a loss",IF(@H7>@F7,"✔ better by "&TEXT(@H7/@F7-1,"0%"),"✘ worse by "&TEXT(1-@H7/@F7,"0%"))))', span=6)]]
I["4.6.1"] = [LV("What-if: change one input, keep the base beside it", _g461, [
    ("Ask: 'Price up ₦100, or 600 more loaves: which helps more?' Take a vote", "Hands up for each"),
    ("Type 1300 in @H2", f"Profit {_ng(_pf(P=1300))}: +₦240,000"),
    ("Retype 1200 in @H2; type 3000 in @H4", f"{_ng(_pf(U=3000))}: +₦270,000. More loaves wins, just"),
    ("Retype 2400 in @H4; type 800 in @H3 (flour goes up ₦50)", f"{_ng(_pf(C=800))}: ✘ worse by 28%. A small cost rise bites hard"),
], reset="Reset: 1200, 750, 2400, 650000 in @H2:@H5", cf=_CHK("@F9"))]

# ---------------------------------------------------------------- 4.6.2 Goal Seek, worked out exactly + your guess
_lev = ["Units", "Price", "Cost"]
_g462 = [[SP("Target profit (₦)"), None, None, None, IN(0, "naira")],
         [SP("Input to change"), None, None, None, IN("Units")],
         [None],
         [SP("Goal Seek's answer"), None, None, None, OUT('=CHOOSE(MATCH(@F2,{"Units","Price","Cost"},0),(@F1+650000)/(1200-750),750+(@F1+650000)/2400,1200-(@F1+650000)/2400)', "#,##0.0", ans=650000 / 450)],
         [SP("Your guess for that input"), None, None, None, IN(None, "#,##0.0")],
         [SP("Profit with your guess"), None, None, None, OUT('=IF(@F5="","",CHOOSE(MATCH(@F2,{"Units","Price","Cost"},0),@F5*(1200-750),2400*(@F5-750),2400*(1200-@F5))-650000)', _ngf, ans="")],
         [SP("Hot or cold?"), None, None, None,
          CHK('=IF(@F5="","type a guess in the blue cell above",IF(ABS(@F6-@F1)<1000,"✔ on target: that is what Goal Seek finds",IF(ABS(@F6-@F1)<50000,"🔥 hot: ","❄ cold: ")&"₦"&TEXT(ABS(@F6-@F1),"#,##0")&IF(@F6>@F1," too high"," too low")))', span=6, ans="type a guess in the blue cell above")]]
I["4.6.2"] = [LV("Goal Seek: race Excel to the target", _g462, [
    ("Ask: 'How many loaves to break even?' A learner types a guess in @F5", "Hot or cold, and how far off"),
    ("Keep guessing until it says on target. Then read @F4", "1,444.4 loaves: Goal Seek does this guessing for you, in a split second"),
    ("Type 500000 in @F1 (target profit ₦500,000)", f"{(500000 + 650000) / 450:,.1f} loaves"),
    ("Change @F2 to Price", f"₦{750 + 1150000 / 2400:,.2f} a loaf would do it with 2,400 loaves"),
    ("Do it: Data > What-If Analysis > Goal Seek: Set cell = profit, To value 0, By changing = units", "1,444.4: the same answer"),
], reset="Reset: 0 in @F1; Units in @F2; delete @F5", dv=[("@F2", _lev)], cf=_CHK("@F7"), ok_empty=["@F5"])]

# ---------------------------------------------------------------- 4.6.3 limitation: two answers, Goal Seek gives one
# Units fall as price rises: Units = 7200 − 4 × Price. Profit = (7200 − 4P)(P − 750) − 650,000; peak at P = 1275.
_pk = (7200 - 4 * 1275) * (1275 - 750) - 650000
_roots = lambda T: ((10200 - np.sqrt(10200 ** 2 - 16 * (5400000 + 650000 + T))) / 8, (10200 + np.sqrt(10200 ** 2 - 16 * (5400000 + 650000 + T))) / 8)
_g463 = [[SP("Target profit (₦)"), None, None, None, IN(430000, "naira")],
         [SP("Goal Seek starts from price (₦)"), None, None, None, IN(1200, "naira")],
         [None],
         [SP("Units at a price (demand)"), None, None, None, C("Units = 7,200 − 4 × Price", span=6)],
         [SP("Highest profit possible"), None, None, None, OUT("=(7200-4*1275)*(1275-750)-650000", _ngf, ans=_pk), None, OUT('="at ₦1,275"', ans="at ₦1,275")],
         [SP("Prices that hit the target"), None, None, None,
          OUT('=IF(10200^2-16*(6050000+@F1)<0,"none",TEXT((10200-SQRT(10200^2-16*(6050000+@F1)))/8,"₦#,##0")&" and "&TEXT((10200+SQRT(10200^2-16*(6050000+@F1)))/8,"₦#,##0"))', span=5, ans="₦1,200 and ₦1,350")],
         [SP("Goal Seek reports"), None, None, None,
          OUT('=IF(10200^2-16*(6050000+@F1)<0,"\'may not have found a solution\'",TEXT((10200+IF(@F2<=1275,-1,1)*SQRT(10200^2-16*(6050000+@F1)))/8,"₦#,##0")&" only")', span=5, ans="₦1,200 only")],
         [SP("Verdict"), None, None, None,
          CHK('=IF(10200^2-16*(6050000+@F1)<0,"✘ no price reaches it: Goal Seek gives up","✘ one answer shown, one hidden: it depends on where you start")', span=6, ans="✘ one answer shown, one hidden: it depends on where you start")]]
I["4.6.3"] = [LV("Goal Seek's limits: one answer, from where you start", _g463, [
    ("Read the target ₦430,000", "Two prices work, ₦1,200 and ₦1,350; Goal Seek reports only ₦1,200"),
    ("Type 1400 in @F2", "Now it reports ₦1,350: same model, different start, different answer"),
    ("Type 500000 in @F1", f"✘ the best possible is {_ng(_pk)}: Goal Seek says it 'may not have found a solution'"),
    ("Ask: 'Name two more limits'", "Only one input at a time, and it overwrites your input: note the old value or press Ctrl+Z"),
], reset="Reset: 430000 in @F1; 1200 in @F2", cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 4.6.4 one-variable data table (live column chart)
_g464 = [[SP("First price (₦)"), None, None, None, IN(1000, "naira")],
         [SP("Step (₦)"), None, None, None, IN(100, "naira")],
         [None],
         [H("Price", span=2), None, H("Profit", span=2), None, H("", span=6)]]
_a464 = len(_g464) + 1
for k in range(7):
    r = len(_g464) + 1
    P = 1000 + 100 * k
    _g464.append([OUT(f"=@$F$1+{k}*@$F$2", "naira", span=2, ans=P), None, OUT(f"=2400*(@B{r}-750)-650000", _ngf, span=2, ans=_pf(P=P)), None,
                  BAR(f'=IF(@D{r}<0,"loss",REPT("█",ROUND(@D{r}/100000,0)))', span=6, ans="loss" if _pf(P=P) < 0 else "█" * int(_pf(P=P) / 100000 + .5))])
_b464 = len(_g464)
_g464 += [[None],
          [SP("Break-even price"), None, None, None, OUT("=750+650000/2400", "₦#,##0.00", ans=750 + 650000 / 2400)],
          [SP("Each extra ₦1 on price adds"), None, None, None, OUT(f"=(@D{_a464 + 1}-@D{_a464})/@F2", _ngf, ans=2400.0)]]
I["4.6.4"] = [LV("One-variable data table: profit at every price", _g464, [
    ("Ask: 'At ₦1,000 a loaf, profit or loss?' Then read the table", f"Loss: {_ng(_pf(P=1000))}. Break-even is ₦{750 + 650000 / 2400:,.2f}"),
    ("Type 1000 in @F1 and 10 in @F2", "Zoom in: the loss turns to profit between ₦1,020 and ₦1,030"),
    ("Ask: 'Why are the steps between rows all the same?'", "Profit is a straight line in price: every ₦1 adds 2,400 loaves × ₦1"),
    ("Do it: in an empty area, prices down a column, =profit formula one row up and one cell right; select > Data > What-If Analysis > Data Table > Column input = price cell",
     "Excel fills in {=TABLE(,B2)}: the same numbers"),
], reset="Reset: 1000 in @F1; 100 in @F2", cf=[(f"@D{_a464}:@D{_b464}", f"@D{_a464}<0", "bad")],
    chart=dict(type="column", cats=f"@B{_a464}:@B{_b464}", vals=[f"@D{_a464}:@D{_b464}"], names=["Profit"], title="Profit by price", y_fmt="₦#,##0", height=230))]

# ---------------------------------------------------------------- 4.6.5 two-variable data table with live heat
_g465 = [[SP("Cost per loaf (₦)"), None, None, None, IN(750, "naira")],
         [SP("Target profit (₦)"), None, None, None, IN(500000, "naira")],
         [None],
         [H("Price \\ Units", span=2), None, H(1800, span=2), None, H(2400, span=2), None, H(3000, span=2)]]
_a465 = len(_g465) + 1
_us = [1800, 2400, 3000]
for k in range(5):
    P = 1000 + 100 * k
    row = [C(P, "naira", span=2), None]
    for j, U in enumerate(_us):
        col = "DFH"[j]
        row += [OUT(f"={U}*(@B{len(_g465) + 1}-@$F$1)-650000", _ngf, span=2, ans=_pf(P=P, U=U)), None]
    _g465.append(row[:-1])
_b465 = len(_g465)
_loss = lambda c: sum(_pf(P=1000 + 100 * k, U=U, C=c) < 0 for k in range(5) for U in _us)
_hit = lambda c, t: sum(_pf(P=1000 + 100 * k, U=U, C=c) >= t for k in range(5) for U in _us)
_g465 += [[None],
          [SP("Loss-making cells (red)"), None, None, None, OUT(f'=COUNTIF(@D{_a465}:@H{_b465},"<0")', "int", ans=_loss(750))],
          [SP("Cells at or above target (green)"), None, None, None, OUT(f'=COUNTIF(@D{_a465}:@H{_b465},">="&@F2)', "int", ans=_hit(750, 500000))]]
I["4.6.5"] = [LV("Two-variable data table: price × units", _g465, [
    ("Read the grid", f"{_loss(750)} red cells (loss), {_hit(750, 500000)} green (≥ ₦500,000)"),
    ("Ask: 'Flour costs ₦50 more. How many reds?' Then type 800 in @F1", f"{_loss(800)} red, {_hit(800, 500000)} green: the safe area shrinks"),
    ("Type 700 in @F1", f"{_loss(700)} red, {_hit(700, 500000)} green"),
    ("Ask: 'The owner can only reach 1,800 loaves. What must the price be?'", "Read down the 1,800 column: at least ₦1,200 for a profit"),
], reset="Reset: 750 in @F1; 500000 in @F2",
    cf=[(f"@D{_a465}:@H{_b465}", f"AND(ISNUMBER(@D{_a465}),@D{_a465}<0)", "bad"), (f"@D{_a465}:@H{_b465}", f"AND(ISNUMBER(@D{_a465}),@D{_a465}>=@$F$2)", "good")])]

# ---------------------------------------------------------------- 4.6.6 tornado: rank the levers, then check
_sw = lambda P, C, U, F, p: {"Price": 2 * p * U * P, "Cost": 2 * p * U * C, "Units": 2 * p * U * (P - C), "Fixed": 2 * p * F}
_rk = lambda d: {k: 1 + sum(v2 > v for v2 in d.values()) for k, v in d.items()}
_s0 = _sw(1200, 750, 2400, 650000, 0.1)
_g466 = [[SP("Swing each input by ±"), None, None, None, IN(0.1, "pct0")],
         [SP("Base cost per loaf (₦)"), None, None, None, IN(750, "naira")],
         [None],
         [H("Input", span=2), None, H("Profit swing", span=2), None, H("Your rank (1-4)", span=2), None, H("Real rank", span=1), H("Check", span=1), H("", span=3)]]
_a466 = len(_g466) + 1
_swf = {"Price": "2*@$F$1*2400*1200", "Cost": "2*@$F$1*2400*@$F$2", "Units": "2*@$F$1*2400*(1200-@$F$2)", "Fixed": "2*@$F$1*650000"}
for k, nm in enumerate(_swf):
    r = len(_g466) + 1
    _g466.append([C(nm, span=2), None, OUT("=" + _swf[nm], _ngf, span=2, ans=float(_s0[nm])), None, IN(None, "int", span=2), None,
                  OUT(f"=RANK(@D{r},@D{_a466}:@D{_a466 + 3})", "int", ans=_rk(_s0)[nm]),
                  CHK(f'=IF(@F{r}="","",IF(@F{r}=@H{r},"✔","✘"))', ans=""),
                  BAR(f'=REPT("█",ROUND(@D{r}/50000,0))', span=3, ans="█" * int(_s0[nm] / 50000 + .5))])
_b466 = len(_g466)
_s1 = _sw(1200, 1000, 2400, 650000, 0.1)
_g466 += [[None], [SP("Score"), None, None, None, OUT(f'=COUNTIF(@I{_a466}:@I{_b466},"✔")&" / 4"', ans="0 / 4")]]
I["4.6.6"] = [LV("Sensitivity: rank the levers, then check", _g466, [
    ("Ask the class to rank the four inputs by how much a 10% change moves profit. Type their ranks in @F5:@F8", "A tick for each one right"),
    ("Read the real ranks", "Price > Cost > Units > Fixed: price wins because every loaf carries it"),
    ("Type 1000 in @F2 (cost ₦1,000)", f"Fixed now ranks {_rk(_s1)['Fixed']} and Units {_rk(_s1)['Units']}: ✘ thin margins make fixed costs matter more"),
    ("Type 20% in @F1", "Every bar doubles, but the order stays the same: the ranking is what you report"),
], reset="Reset: 10% in @F1; 750 in @F2; delete @F5:@F8", cf=_CHK(f"@I{_a466}:@I{_b466}"), ok_empty=[f"@F{_a466}:@F{_b466}"])]

# ---------------------------------------------------------------- 4.6.7 Scenario Manager, live (column chart)
_sc = [("Worst", 1100, 800, 1800), ("Base", 1200, 750, 2400), ("Best", 1300, 720, 3000)]
_g467 = [[SP("Show scenario"), None, None, None, IN("Base")],
         [None],
         [H("Scenario", span=2), None, H("Price", span=1), H("Cost", span=1), H("Units", span=1), H("Profit", span=2)]]
_a467 = len(_g467) + 1
for nm, P, Cc, U in _sc:
    r = len(_g467) + 1
    _g467.append([C(nm, span=2), None, C(P, "naira"), C(Cc, "naira"), C(U, "int"), OUT(f"=@F{r}*(@D{r}-@E{r})-650000", _ngf, span=2, ans=_pf(P=P, C=Cc, U=U))])
r = len(_g467) + 1
_g467.append([C("Custom (type)", span=2), None, IN(1250, "naira"), IN(760, "naira"), IN(2200, "int"), OUT(f"=@F{r}*(@D{r}-@E{r})-650000", _ngf, span=2, ans=_pf(P=1250, C=760, U=2200))])
_b467 = len(_g467)
_g467 += [[None],
          [SP("Showing: profit"), None, None, None, OUT(f'=INDEX(@G{_a467}:@G{_b467},MATCH(@F1&"*",@B{_a467}:@B{_b467},0))', _ngf, ans=430000)],
          [SP("Gap, worst to best"), None, None, None, OUT(f"=@G{_a467 + 2}-@G{_a467}", _ngf, ans=1200000)],
          [SP("Verdict"), None, None, None, CHK(f'=IF(@F{_b467 + 2}<0,"✘ this scenario loses money: what would we do?","✔ profitable in this scenario")')]]
I["4.6.7"] = [LV("Scenarios: Worst, Base, Best and your own", _g467, [
    ("Ask: 'Before we look: in the worst case, profit or loss?'", "Most guess a small profit"),
    ("Change @F1 to Worst", "−₦110,000: ✘ a loss. Plan for it: a cash buffer, or cheaper flour"),
    (f"Change @F1 to Custom; ask a learner for a price, cost and units; type them in @D{_b467}:@F{_b467}", "Their scenario's profit and bar in the chart"),
    ("Do it: Data > What-If Analysis > Scenario Manager > Add Worst/Base/Best (changing cells Price, Cost, Units) > Show", "The same numbers, switched by Excel"),
], reset=f"Reset: Base in @F1; 1250, 760, 2200 in @D{_b467}:@F{_b467}", dv=[("@F1", ["Worst", "Base", "Best", "Custom"])], cf=_CHK(f"@F{_b467 + 4}"),
    chart=dict(type="column", cats=f"@B{_a467}:@B{_b467}", vals=[f"@G{_a467}:@G{_b467}"], names=["Profit"], title="Profit by scenario", y_fmt="₦#,##0", height=230))]

# ---------------------------------------------------------------- 4.6.8 summary report + how likely is each?
_pp = [-110000, 430000, 1090000]
_g468 = [[H("Scenario", span=2), None, H("Profit", span=2), None, H("Chance (type)", span=2), None, H("Weighted", span=2)]]
_a468 = 2
for k, (nm, w) in enumerate(zip(["Worst", "Base", "Best"], [0.25, 0.5, 0.25])):
    r = len(_g468) + 1
    _g468.append([C(nm, span=2), None, C(_pp[k], _ngf, span=2), None, IN(w, "pct0", span=2), None, OUT(f"=@D{r}*@F{r}", _ngf, span=2, ans=_pp[k] * w)])
_g468 += [[None],
          [SP("Chances add up to"), None, None, None, OUT("=SUM(@F2:@F4)", "0%", ans=1.0)],
          [SP("Expected profit"), None, None, None, OUT("=SUM(@H2:@H4)", _ngf, ans=460000.0)],
          [SP("Chance of a loss"), None, None, None, OUT("=@F2", "0%", ans=0.25)],
          [SP("Check"), None, None, None, CHK('=IF(ROUND(@F6,4)<>1,"✘ the chances must add up to 100%","✔ a summary report plus how likely each case is")')]]
I["4.6.8"] = [LV("Scenario summary: add how likely each case is", _g468, [
    ("Read 25% / 50% / 25%", "Expected profit ₦460,000, a 1-in-4 chance of a loss"),
    ("Ask: 'The owner is worried. Worst case 50%, Base 40%, Best 10%?' Type them in @F2:@F4", f"Expected {_ng(0.5 * -110000 + 0.4 * 430000 + 0.1 * 1090000)}: still positive, but a coin-flip chance of a loss"),
    ("Type 50% in @F2 and leave the rest", "✘ the chances add to 125%: fix them first"),
    ("Do it: Scenario Manager > Summary > Result cells: Profit", "A new sheet with all three side by side. It does not say which is likely: add that yourself"),
], reset="Reset: 25%, 50%, 25% in @F2:@F4", cf=_CHK("@F9"))]

# ---------------------------------------------------------------- 4.6.9 documentation card builder + checker
_g469 = [[SP("Run by"), None, None, None, IN(None, span=4)],
         [SP("Date run"), None, None, None, IN(None, "date")],
         [SP("Changing cells and their range"), None, None, None, IN("Price 1,000-1,400", span=6)],
         [SP("Result cell"), None, None, None, IN("Profit", span=4)],
         [SP("Assumption (one line)"), None, None, None, IN(None, span=8)],
         [None],
         [SP("Has a name"), None, None, None, CHK('=IF(LEN(TRIM(@F1))>1,"✔","✘ who ran it?")', ans="✘ who ran it?")],
         [SP("Has a real date"), None, None, None, CHK('=IF(ISNUMBER(@F2),"✔","✘ when? (a date, not text)")', ans="✘ when? (a date, not text)")],
         [SP("Says what changed, with numbers"), None, None, None, CHK('=IF(SUMPRODUCT(--ISNUMBER(SEARCH({0,1,2,3,4,5,6,7,8,9},@F3)))>0,"✔","✘ give the range tried")', ans="✔")],
         [SP("Names the result"), None, None, None, CHK('=IF(LEN(TRIM(@F4))>0,"✔","✘ which output?")')],
         [SP("States an assumption"), None, None, None, CHK('=IF(LEN(TRIM(@F5))>10,"✔","✘ e.g. Fixed costs stay at ₦650,000")', ans="✘ e.g. Fixed costs stay at ₦650,000")],
         [None],
         [SP("Note to paste beside the model"), None, None, None,
          OUT('=@F4&" tested by changing "&@F3&". "&IF(@F5="","",@F5&". ")&"Run by "&IF(@F1="","?",@F1)&" on "&IF(ISNUMBER(@F2),TEXT(@F2,"d mmm yyyy"),"?")&"."', span=9, wrap=True,
              ans="Profit tested by changing Price 1,000-1,400. Run by ? on ?.")],
         [SP("Score"), None, None, None, OUT('=COUNTIF(@F7:@F11,"✔")&" / 5"', ans="2 / 5")]]
I["4.6.9"] = [LV("Document the what-if: build the note, get it checked", _g469, [
    ("Read the score", "2 / 5: no name, no date, no assumption"),
    ("Ask a learner for their name and today's date. Type them in @F1 and @F2", "4 / 5, and the note fills in"),
    ("Ask: 'What did we assume stays fixed?' Type the answer in @F5", "5 / 5: e.g. 'Fixed costs stay at ₦650,000; cost per loaf ₦750'"),
    ("Type the date as text, e.g. 27th Nov, in @F2", "✘ not a real date: Excel cannot sort or check it"),
    ("Do it: paste the note in a cell next to the model; File > Info > Properties > Comments", "The next person knows what was tested, when and by whom"),
], reset="Reset: delete @F1, @F2, @F5; Price 1,000-1,400 in @F3; Profit in @F4", cf=_CHK("@F7:@F11"), ok_empty=["@F1", "@F2", "@F5"])]


# ============================================================================================================== 4.7
_ZQ = [("North-Central", 896800, 1482660), ("North-West", 410700, 1483800), ("South-East", 854300, 2164400),
       ("South-South", 1059800, 96000), ("South-West", 4736450, 5514250)]
_zn = [z for z, _, _ in _ZQ]
_q1t = sum(a for _, a, _ in _ZQ)
_q2t = sum(b for _, _, b in _ZQ)
_chg = {z: b / a - 1 for z, a, b in _ZQ}


def _zrows(g, pct=False):
    """Append the five zone rows (Zone | Q1 | Q2 [| Change %]) to grid g; return (first, last) grid rows."""
    a = len(g) + 1
    for z, q1, q2 in _ZQ:
        r = len(g) + 1
        row = [C(z, span=2), None, C(q1, "naira", span=2), None, C(q2, "naira", span=2)]
        if pct:
            row += [None, OUT(f"=@F{r}/@D{r}-1", "+0%;-0%", span=2, ans=q2 / q1 - 1)]
        g.append(row)
    return a, len(g)


# ---------------------------------------------------------------- 4.7.1 the 5-second test: table vs story
_g471 = [[H("Zone", span=2), None, H("Q1", span=2), None, H("Q2", span=2)]]
_a471, _b471 = _zrows(_g471)
_r471 = len(_g471) + 2
_g471 += [[None],
          [SP("Which zone needs action today?"), None, None, None, IN(None, span=2)],
          [SP("Show the story"), None, None, None, IN("No")],
          [None],
          [SP("Your answer"), None, None, None, CHK(f'=IF(@F{_r471}="","",IF(@F{_r471}="South-South","✔ right: but how long did it take?","✘ "&@F{_r471}&" grew. Look for the one that fell"))', span=6, ans="")],
          [SP("The story"), None, None, None,
           OUT(f'=IF(@F{_r471 + 1}="Yes","South-South sales fell "&TEXT(1-@F{_a471 + 3}/@D{_a471 + 3},"0%")&" (₦"&TEXT(@D{_a471 + 3},"#,##0")&" → ₦"&TEXT(@F{_a471 + 3},"#,##0")&") while every other zone grew. Call the South-South manager today.","(hidden: set Show the story to Yes)")',
               span=9, wrap=True, ans="(hidden: set Show the story to Yes)")]]
I["4.7.1"] = [LV("The 5-second test: a table against a story", _g471, [
    ("Give the class 5 seconds on the table. Ask: 'Which zone needs action today?' Type their answer in @F" + str(_r471), "Many pick South-West (the biggest numbers) or are still reading"),
    (f"Change @F{_r471 + 1} to Yes", "The story: what happened, by how much, and what to do"),
    ("Ask: 'Which version would a manager act on, and why?'", "The story: nobody has to dig for the problem"),
], reset=f"Reset: delete @F{_r471}; No in @F{_r471 + 1}", dv=[(f"@F{_r471}", _zn), (f"@F{_r471 + 1}", ["Yes", "No"])], cf=_CHK(f"@F{_r471 + 3}"), ok_empty=[f"@F{_r471}"],
    heights={len(_g471) - 1: 34})]

# ---------------------------------------------------------------- 4.7.2 put the three acts in order
_acts = [("Audit South-South stock and staffing this month, before Q3.", 3, "Resolution"),
         ("SuperMart sales grew 35% from Q1 to Q2 across five zones.", 1, "Setup"),
         ("But South-South collapsed by 91%, to just ₦96,000.", 2, "Conflict")]
_g472 = [[H("Sentence", span=4), None, None, None, H("Order (1-3)"), H("Act")]]
for s_, k, nm in _acts:
    r = len(_g472) + 1
    _g472.append([C(s_, span=4, wrap=True), None, None, None, IN(None, "int"), CHK(f'=IF(@F{r}="","",IF(@F{r}={k},"✔ {nm}","✘"))', ans="")])
_g472 += [[None],
          [SP("Your story"), None, None, None,
           OUT('=IFERROR(INDEX(@B2:@B4,MATCH(1,@F2:@F4,0))&" "&INDEX(@B2:@B4,MATCH(2,@F2:@F4,0))&" "&INDEX(@B2:@B4,MATCH(3,@F2:@F4,0)),"(number the sentences 1, 2 and 3)")', span=9, wrap=True,
               ans="(number the sentences 1, 2 and 3)")],
          [SP("Score"), None, None, None, OUT('=COUNTIF(@G2:@G4,"✔*")&" / 3"', ans="0 / 3")]]
I["4.7.2"] = [LV("Three acts: put the story in order", _g472, [
    ("Ask the class: 'Which sentence comes first?' Number the three sentences 1, 2, 3 in @F2:@F4", "A tick and the act name for each correct one; the story reads in their order"),
    ("Try 2, 3, 1 (resolution first)", "'Audit South-South…' before anyone knows why: the reader is lost"),
    ("Ask: 'Which word marks the conflict?'", "'But': it turns the good news into the problem"),
], reset="Reset: delete @F2:@F4", dv=[("@F2:@F4", [1, 2, 3])], cf=_CHK("@G2:@G4"), ok_empty=["@F2:@F4"], heights={1: 30, 2: 30, 3: 30, 5: 34})]

# ---------------------------------------------------------------- 4.7.3 headline generator + word count
_g473 = [[H("Zone", span=2), None, H("Q1", span=2), None, H("Q2", span=2), None, H("Change", span=2)]]
_a473, _b473 = _zrows(_g473, pct=True)
_R3 = f"@B{_a473}:@B{_b473}"
_H3 = f"@H{_a473}:@H{_b473}"
_r473 = len(_g473) + 2
_hl = {"Overall": f"SuperMart sales grew {_q2t / _q1t - 1:.0%} in Q2, to ₦{_q2t / 1e6:.1f}m",
       "Biggest riser": "North-West sales more than tripled in Q2 (+261%)",
       "Biggest faller": "South-South sales fell 91% in Q2 while every other zone grew",
       "Largest zone": f"South-West still brings in {5514250 / _q2t:.0%} of all Q2 sales"}
_g473 += [[None],
          [SP("Headline about"), None, None, None, IN("Biggest faller", span=2)],
          [None],
          [SP("Headline"), None, None, None,
           OUT(f'=CHOOSE(MATCH(@F{_r473},{{"Overall","Biggest riser","Biggest faller","Largest zone"}},0),'
               f'"SuperMart sales grew "&TEXT(SUM(@F{_a473}:@F{_b473})/SUM(@D{_a473}:@D{_b473})-1,"0%")&" in Q2, to ₦"&TEXT(SUM(@F{_a473}:@F{_b473})/1000000,"0.0")&"m",'
               f'INDEX({_R3},MATCH(MAX({_H3}),{_H3},0))&" sales more than "&IF(MAX({_H3})>=2,"tripled","doubled")&" in Q2 ("&TEXT(MAX({_H3}),"+0%")&")",'
               f'INDEX({_R3},MATCH(MIN({_H3}),{_H3},0))&" sales fell "&TEXT(-MIN({_H3}),"0%")&" in Q2 while every other zone grew",'
               f'INDEX({_R3},MATCH(MAX(@F{_a473}:@F{_b473}),@F{_a473}:@F{_b473},0))&" still brings in "&TEXT(MAX(@F{_a473}:@F{_b473})/SUM(@F{_a473}:@F{_b473}),"0%")&" of all Q2 sales")',
               span=9, ans=_hl["Biggest faller"])],
          [SP("Or type your own"), None, None, None, IN(None, span=9)],
          [None],
          [SP("Words"), None, None, None, OUT(f'=LEN(TRIM(IF(@F{_r473 + 3}="",@F{_r473 + 2},@F{_r473 + 3})))-LEN(SUBSTITUTE(TRIM(IF(@F{_r473 + 3}="",@F{_r473 + 2},@F{_r473 + 3}))," ",""))+1', "int",
                                              ans=len(_hl["Biggest faller"].split()))],
          [SP("Has a number?"), None, None, None, CHK(f'=IF(SUMPRODUCT(--ISNUMBER(SEARCH({{0,1,2,3,4,5,6,7,8,9}},IF(@F{_r473 + 3}="",@F{_r473 + 2},@F{_r473 + 3}))))>0,"✔","✘ add the number that proves it")', ans="✔")],
          [SP("Short enough?"), None, None, None, CHK(f'=IF(@F{_r473 + 5}<=15,"✔ a manager can remember it","✘ "&@F{_r473 + 5}&" words: cut to 15 or fewer")')]]
I["4.7.3"] = [LV("The headline: one sentence they remember", _g473, [
    ("Ask: 'Which headline should the Q2 report lead with?' Then read the four choices one by one in @F" + str(_r473), "Overall +35% / North-West tripled / South-South −91% / South-West 51%"),
    ("Ask: 'Which one needs a decision?'", "South-South: the others are good news to note, not act on"),
    (f"Type 'Sales by zone for Q1 and Q2 2025' in @F{_r473 + 3}", "✘ no number: a label, not a message"),
    (f"Type a long sentence in @F{_r473 + 3} with every zone in it", "✘ over 15 words: nobody remembers it"),
], reset=f"Reset: Biggest faller in @F{_r473}; delete @F{_r473 + 3}", dv=[(f"@F{_r473}", list(_hl))], cf=_CHK(f"@F{_r473 + 6}:@F{_r473 + 7}"), ok_empty=[f"@F{_r473 + 3}"])]

# ---------------------------------------------------------------- 4.7.4 message hierarchy quiz
_lv = ["Headline", "Support", "Detail"]
_rows474 = [("South-South sales fell 91% in Q2: act now", "Headline", "The one thing to remember"),
            ("Every other zone grew, so this is local, not national", "Support", "Backs the headline"),
            ("The South-South store reported only 3 trading weeks", "Support", "A likely reason"),
            ("Q1 South-South sales were ₦1,059,800", "Detail", "Evidence for anyone who checks"),
            ("The data came from the POS export of 4 July 2025", "Detail", "Method: appendix"),
            ("North-West grew 261%", "Support", "Good news that frames the total")]
_g474, _n474 = quiz(_rows474, head=("Statement", "Level", "Check", "Why"))
I["4.7.4"] = [LV("Message hierarchy: headline, support or detail?", _g474, [
    ("Read each statement. The class picks Headline, Support or Detail", "A tick, or the right level and why"),
    ("Ask: 'How many headlines can a report have?'", "One. Two headlines means no headline"),
    ("Ask: 'Where do the details go?'", "Underneath, in a table or the appendix: there for checking, not for reading first"),
], reset=f"Reset: select @F2:@F{_n474} and press Delete", dv=[(f"@F2:@F{_n474}", _lv)], cf=_CHK(f"@H2:@H{_n474}"))]

# ---------------------------------------------------------------- 4.7.5 same data, three audiences
_au = ["CEO", "Manager", "Analyst"]
_g475 = [[SP("Audience"), None, None, None, IN("Manager")],
         [SP("Minutes they will give you"), None, None, None, OUT('=CHOOSE(MATCH(@F1,{"CEO","Manager","Analyst"},0),1,5,30)', "int", ans=5)],
         [None],
         [H("Zone", span=2), None, H("Q1", span=2), None, H("Q2", span=2), None, H("Change", span=2), None, H("", span=4)]]
_a475 = len(_g475) + 1
for k, (z, q1, q2) in enumerate(_ZQ):
    r = len(_g475) + 1
    _g475.append([OUT(f'=IF(@$F$1="CEO","",{_x(z)})', span=2, ans=z), None,
                  OUT(f'=IF(@$F$1="Analyst",{q1},"")', "naira", span=2, ans=""), None,
                  OUT(f'=IF(@$F$1="Analyst",{q2},"")', "naira", span=2, ans=""), None,
                  OUT(f'=IF(@$F$1="CEO","",{q2}/{q1}-1)', "+0%;-0%", span=2, ans=q2 / q1 - 1), None,
                  BAR(f'=IF(@$F$1="Manager",IF({q2}<{q1},"▼ act","█"&REPT("█",ROUND(({q2}/{q1}-1)*4,0))),"")', span=4,
                      ans="▼ act" if q2 < q1 else "█" + "█" * int((q2 / q1 - 1) * 4 + .5))])
_b475 = len(_g475)
_g475 += [[None],
          [SP("Lead with"), None, None, None,
           OUT('=CHOOSE(MATCH(@F1,{"CEO","Manager","Analyst"},0),"Q2 ₦10.7m (+35%). Decision: send an audit team to South-South","The zone bars: one ▼, four that grew","The full table, plus how it was built")', span=9,
               ans="The zone bars: one ▼, four that grew")]]
I["4.7.5"] = [LV("Same data, three audiences", _g475, [
    ("Read Manager", "Zones, change and a bar each: South-South stands out"),
    ("Ask: 'The CEO has one minute. What do we show?' Then change @F1 to CEO", "The table empties: one number and one decision"),
    ("Change @F1 to Analyst", "Every figure: Q1, Q2 and the change, so they can check the work"),
    ("Ask: 'What goes wrong if the CEO gets the analyst view?'", "They read numbers instead of deciding, or never finish"),
], reset="Reset: Manager in @F1", dv=[("@F1", _au)])]

# ---------------------------------------------------------------- 4.7.6 titles that state the finding (live chart title)
_ttl = ["Sales by zone", "Q1 vs Q2 sales", "South-South fell 91% while every other zone grew", "Type my own"]
_g476 = [[H("Zone", span=2), None, H("Q1", span=2), None, H("Q2", span=2)]]
_a476, _b476 = _zrows(_g476)
_r476 = len(_g476) + 2
_g476 += [[None],
          [SP("Chart title"), None, None, None, IN(_ttl[0], span=6)],
          [SP("Your own title"), None, None, None, IN(None, span=8)],
          [SP("Title shown"), None, None, None, OUT(f'=IF(@F{_r476}="Type my own",IF(@F{_r476 + 1}="","(type it in the blue cell above)",@F{_r476 + 1}),@F{_r476})', span=8, ans=_ttl[0])],
          [SP("States a finding?"), None, None, None,
           CHK(f'=IF(SUMPRODUCT(--ISNUMBER(SEARCH({{"%","fell","grew","rose","drop","up ","down","doubled","tripled","only"}},@F{_r476 + 2})))>0,"✔ says what the chart proves","✘ a label: the reader still has to find the point")',
               ans="✘ a label: the reader still has to find the point")]]
I["4.7.6"] = [LV("Chart titles that state the finding", _g476, [
    ("Ask: 'What does this chart tell you?' Read the title", "✘ 'Sales by zone' says what it shows, not what it means"),
    ("Change @F" + str(_r476) + " to the South-South title", "✔ the reader knows the point before looking at a bar"),
    (f"Change @F{_r476} to Type my own; ask a learner for a title about North-West; type it in @F{_r476 + 1}", "✔ if it says what happened, e.g. 'North-West sales tripled'"),
], reset=f"Reset: Sales by zone in @F{_r476}; delete @F{_r476 + 1}", dv=[(f"@F{_r476}", _ttl)], cf=_CHK(f"@F{_r476 + 3}"), ok_empty=[f"@F{_r476 + 1}"],
    chart=dict(type="column", cats=f"@B{_a476}:@B{_b476}", vals=[f"@D{_a476}:@D{_b476}", f"@F{_a476}:@F{_b476}"], names=["Q1", "Q2"], title_ref=f"@F{_r476 + 2}",
               legend=True, y_fmt="₦#,##0", height=250))]

# ---------------------------------------------------------------- 4.7.7 highlight one bar + live callout title
_g477 = [[SP("Point at"), None, None, None, IN("South-South", span=2)],
         [None],
         [H("Zone", span=2), None, H("Others", span=2), None, H("Highlighted", span=2)]]
_a477 = len(_g477) + 1
for z, q1, q2 in _ZQ:
    r = len(_g477) + 1
    _g477.append([C(z, span=2), None, OUT(f"=IF(@B{r}=@$F$1,0,{q2})", "naira", span=2, ans=0 if z == "South-South" else q2), None,
                  OUT(f"=IF(@B{r}=@$F$1,{q2},0)", "naira", span=2, ans=q2 if z == "South-South" else 0)])
_b477 = len(_g477)
_g477 += [[None],
          [SP("Callout"), None, None, None,
           OUT(f'=@F1&": "&TEXT(SUMIFS(@F{_a477}:@F{_b477},@B{_a477}:@B{_b477},@F1)/CHOOSE(MATCH(@F1,{{"North-Central","North-West","South-East","South-South","South-West"}},0),896800,410700,854300,1059800,4736450)-1,"+0%;-0%")&" vs Q1"', span=6,
               ans="South-South: -91% vs Q1")]]
I["4.7.7"] = [LV("Annotation: make one bar shout", _g477, [
    ("Read the chart", "Four grey bars, one red: eyes go straight to South-South, −91%"),
    ("Change @F1 to North-West", "The red moves; the callout says +261%. You choose where the reader looks"),
    ("Ask: 'Why grey for the rest, not five colours?'", "Colour means 'look here'. Five colours means look everywhere"),
    ("Do it: click one bar twice > Format Data Point > Fill: red; + > Data Labels; Insert > Shapes > Callout", "The same effect by hand"),
], reset="Reset: South-South in @F1", dv=[("@F1", _zn)],
    chart=dict(type="column", subtype="stacked", cats=f"@B{_a477}:@B{_b477}", vals=[f"@D{_a477}:@D{_b477}", f"@F{_a477}:@F{_b477}"], names=["Others", "Highlighted"],
               colors=["#BFBFBF", "#C0392B"], title_ref=f"@F{_b477 + 2}", y_fmt="₦#,##0", height=240))]

# ---------------------------------------------------------------- 4.7.8 the axis that lies: lie factor (live chart)
_q1w, _q2w = 4736450, 5514250
_lf = lambda m: ((_q2w - m) / (_q1w - m) - 1) / (_q2w / _q1w - 1)
_g478 = [[SP("Value axis starts at (₦)"), None, None, None, IN(0, "naira")],
         [None],
         [H("South-West", span=2), None, H("Real value", span=2), None, H("Bar height drawn", span=2)],
         [C("Q1", span=2), None, C(_q1w, "naira", span=2), None, OUT("=MAX(0,@D4-@F1)", "naira", span=2, ans=_q1w)],
         [C("Q2", span=2), None, C(_q2w, "naira", span=2), None, OUT("=MAX(0,@D5-@F1)", "naira", span=2, ans=_q2w)],
         [None],
         [SP("Real growth"), None, None, None, OUT("=@D5/@D4-1", "+0%", ans=_q2w / _q1w - 1)],
         [SP("Growth the bars suggest"), None, None, None, OUT('=IF(@F4=0,"Q1 bar has vanished",@F5/@F4-1)', "+0%", ans=_q2w / _q1w - 1)],
         [SP("Lie factor (suggested ÷ real)"), None, None, None, OUT('=IF(ISNUMBER(@F8),@F8/@F7,"∞")', "0.0", ans=1.0)],
         [SP("Verdict"), None, None, None, CHK('=IF(NOT(ISNUMBER(@F9)),"✘ misleading: a bar disappears",IF(@F9>1.05,"✘ misleading: the growth looks "&TEXT(@F9,"0.0")&" times bigger than it is","✔ honest: bars are in proportion"))')],
         [SP("Chart title"), None, None, None, OUT('="Axis starts at ₦"&TEXT(@F1,"#,##0")', span=5, ans="Axis starts at ₦0")]]
I["4.7.8"] = [LV("The axis that lies: the lie factor", _g478, [
    ("Read axis 0", f"Q2 is {_q2w / _q1w - 1:.0%} up, and the bars look it"),
    ("Ask: 'Someone wants the growth to look dramatic. What do they do?' Then type 4500000 in @F1", f"The bars suggest +{(_q2w - 4.5e6) / (_q1w - 4.5e6) - 1:.0%}: lie factor {_lf(4.5e6):.0f}"),
    ("Type 4700000 in @F1", f"Lie factor {_lf(4.7e6):.0f}: Q1 is a sliver"),
    ("Ask: 'When is a non-zero axis OK?'", "Line charts of a level (like temperature). Bar length must always start at 0"),
], reset="Reset: 0 in @F1", cf=_CHK("@F10"),
    chart=dict(type="column", cats="@B4:@B5", vals=["@F4:@F5"], names=["Bar drawn"], title_ref="@F11", y_fmt="₦#,##0", height=220))]

# ---------------------------------------------------------------- 4.7.9 build a paragraph: point + evidence + so-what
_pt = ["South-South is the problem zone this quarter.", "Sales went in different directions.", "We looked at the zones."]
_ev = ["Its sales fell 91%, from ₦1,059,800 to ₦96,000.", "The numbers were quite bad.", "See the table in the appendix."]
_sw9 = ["Send an audit team before the Q3 orders are placed.", "This is worth keeping an eye on.", "More analysis may be needed."]
_g479 = [[SP("Point"), None, None, None, IN(_pt[1], span=7)],
         [SP("Evidence"), None, None, None, IN(_ev[1], span=7)],
         [SP("So what"), None, None, None, IN(_sw9[1], span=7)],
         [None],
         [SP("Point makes a claim"), None, None, None, CHK(f'=IF(@F1={_x(_pt[0])},"✔ one clear claim","✘ vague: what exactly?")')],
         [SP("Evidence has numbers"), None, None, None, CHK(f'=IF(@F2={_x(_ev[0])},"✔ the number proves it","✘ no number: why should I believe it?")')],
         [SP("So-what asks for action"), None, None, None, CHK(f'=IF(@F3={_x(_sw9[0])},"✔ who does what, by when","✘ no action: the reader shrugs")')],
         [None],
         [SP("Paragraph"), None, None, None, OUT('=@F1&" "&@F2&" "&@F3', span=9, wrap=True, ans=f"{_pt[1]} {_ev[1]} {_sw9[1]}")],
         [SP("Score"), None, None, None, OUT('=COUNTIF(@F5:@F7,"✔*")&" / 3"', ans="0 / 3")]]
I["4.7.9"] = [LV("A paragraph: point, evidence, so what", _g479, [
    ("Read the paragraph", "0 / 3: it says nothing anyone can use"),
    ("Ask the class to pick a better Point in @F1", "✔ 'South-South is the problem zone this quarter.'"),
    ("Now a better Evidence (@F2) and So what (@F3)", "3 / 3: claim, proof, action"),
    ("Ask: 'Which part do weak reports leave out most?'", "The so-what: they describe and stop"),
], reset=f"Reset: {_pt[1]} / {_ev[1]} / {_sw9[1]} in @F1:@F3", dv=[("@F1", _pt), ("@F2", _ev), ("@F3", _sw9)], cf=_CHK("@F5:@F7"), heights={8: 34})]


# ============================================================================================================== 4.8
import datetime as dt
# ---------------------------------------------------------------- 4.8.1 page budget for a 10-page report
_sec = [("Title page", 1, '=IF(@D{r}=1,"✔ one page","✘ the title page is one page")'),
        ("Executive summary", 3, '=IF(@D{r}<=1,"✔ fits on one page","✘ busy readers stop after page 1: cut to one")'),
        ("Findings", 3, '=IF(@D{r}=MAX(@D{a}:@D{b}),"✔ the body gets the most room","✘ the findings are the report: give them the most pages")'),
        ("Recommendations", 1, '=IF(AND(@D{r}>=1,@D{r}<=@D{f}),"✔ short and specific","✘ at least 1 page, and shorter than the findings")'),
        ("Appendix (method, data)", 2, '=IF(@D{r}>=1,"✔ method and data live here","✘ where do the method and the data go?")')]
_g481 = [[H("Section", span=2), None, H("Pages"), H("Share"), H("", span=4), None, None, None, H("Check", span=5)]]
_a481 = 2
_b481 = 1 + len(_sec)
for k, (nm, pg, rule) in enumerate(_sec):
    r = len(_g481) + 1
    _g481.append([C(nm, span=2), None, IN(pg, "int"), OUT(f"=@D{r}/SUM(@D{_a481}:@D{_b481})", "0%", ans=pg / 10), BAR(f'=REPT("█",@D{r}*2)', span=4, ans="█" * (pg * 2)), None, None, None,
                  CHK(rule.format(r=r, a=_a481, b=_b481, f=_a481 + 2), span=5)])
_g481 += [[None], [SP("Total pages (limit 10)"), None, None, None, OUT(f"=SUM(@D{_a481}:@D{_b481})", "int", ans=10)],
          [SP("Check"), None, None, None, CHK(f'=IF(@F{_b481 + 2}=10,"✔ 10 pages","✘ "&@F{_b481 + 2}&" pages: the limit is 10")')]]
I["4.8.1"] = [LV("Report structure: spend 10 pages wisely", _g481, [
    ("Read the plan", "✘ a 3-page executive summary: it is not a summary any more"),
    ("Ask the class to fix it without going over 10 pages. Type their numbers in @D2:@D6", "e.g. 1, 1, 5, 1, 2: every check turns green"),
    ("Type 0 in @D6 (no appendix)", "✘ where do the method and the data go? And the total is now 9"),
    ("Ask: 'The executive summary comes first. When do you write it?'", "Last: you can only summarise findings you already have"),
], reset="Reset: 1, 3, 3, 1, 2 in @D2:@D6", cf=_CHK(f"@J{_a481}:@J{_b481}") + _CHK(f"@F{_b481 + 3}"))]

# ---------------------------------------------------------------- 4.8.2 executive summary: pick the sentences
_esn = ["Q2 sales were ₦10,741,110, up 35% on Q1.", "North-West grew fastest (+261%).", "South-South fell 91% and needs action.",
        "We recommend an audit of South-South stock and staffing before Q3 orders.", "Data were exported from the POS system on 4 July 2025 and cleaned in Power Query."]
_esf = ['="Q2 sales were ₦"&TEXT(SUM(tZoneQ[Q2]),"#,##0")&", up "&TEXT(SUM(tZoneQ[Q2])/SUM(tZoneQ[Q1])-1,"0%")&" on Q1."',
        '="North-West grew fastest ("&TEXT(SUMIFS(tZoneQ[Q2],tZoneQ[Zone],"North-West")/SUMIFS(tZoneQ[Q1],tZoneQ[Zone],"North-West")-1,"+0%")&")."',
        '="South-South fell "&TEXT(1-SUMIFS(tZoneQ[Q2],tZoneQ[Zone],"South-South")/SUMIFS(tZoneQ[Q1],tZoneQ[Zone],"South-South"),"0%")&" and needs action."',
        '="We recommend an audit of South-South stock and staffing before Q3 orders."',
        '="Data were exported from the POS system on 4 July 2025 and cleaned in Power Query."']
_esl = ["Headline", "Best zone", "Problem zone", "Recommendation", "Method"]
_esd = ["Yes", "Yes", "No", "No", "Yes"]
_g482 = [[H("Sentence", span=2), None, H("Include?", span=2), None, H("Text", span=8)]]
for k in range(5):
    _g482.append([C(_esl[k], span=2), None, IN(_esd[k], span=2), None, OUT(_esf[k], span=8, wrap=True, ans=_esn[k])])
_g482 += [[None],
          [SP("Executive summary"), None, None, None,
           OUT('=TRIM(IF(@D2="Yes",@F2&" ","")&IF(@D3="Yes",@F3&" ","")&IF(@D4="Yes",@F4&" ","")&IF(@D5="Yes",@F5&" ","")&IF(@D6="Yes",@F6,""))', span=9, wrap=True,
               ans=" ".join(_esn[k] for k in range(5) if _esd[k] == "Yes"))],
          [SP("Sentences"), None, None, None, OUT('=COUNTIF(@D2:@D6,"Yes")', "int", ans=3)],
          [SP("Answer first"), None, None, None, CHK('=IF(@D2="Yes","✔ opens with the headline number","✘ start with the answer: total and growth")')],
          [SP("Asks for a decision"), None, None, None, CHK('=IF(@D5="Yes","✔ recommendation included","✘ what should the reader do?")')],
          [SP("Method kept out"), None, None, None, CHK('=IF(@D6="No","✔ method is in the appendix","✘ how the data were cleaned belongs in the appendix")')],
          [SP("3 to 5 sentences"), None, None, None, CHK('=IF(AND(@F9>=3,@F9<=5),"✔ short enough","✘ "&@F9&" sentence(s)")')]]
I["4.8.2"] = [LV("Executive summary: choose what goes in", _g482, [
    ("Read the summary", "✘ no problem zone, no recommendation, and the method is clogging it up"),
    ("Ask: 'Which sentence must go? Which two must come in?' Change @D4 and @D5 to Yes, @D6 to No", "4 sentences, all green: answer, best, problem, action"),
    ("Change @D2 to No", "✘ the reader has to guess the result"),
    ("Ask: 'Why do the numbers update by themselves?'", "Each sentence is a formula on tZoneQ: if the data change, the summary changes"),
], reset="Reset: Yes, Yes, No, No, Yes in @D2:@D6", dv=[("@D2:@D6", ["Yes", "No"])], cf=_CHK("@F10:@F13"),
    heights={1: 30, 2: 22, 3: 22, 4: 30, 5: 30, 7: 64})]

# ---------------------------------------------------------------- 4.8.3 layout: a white-space meter
_g483 = [[SP("Margins (cm)"), None, None, None, IN(1.0, "dec1")],
         [SP("Font size (pt)"), None, None, None, IN(9, "int")],
         [SP("Line spacing"), None, None, None, IN(1.0, "dec2")],
         [SP("Words per paragraph"), None, None, None, IN(180, "int")],
         [SP("Paragraphs per page"), None, None, None, IN(4, "int")],
         [None],
         [SP("Margins"), None, None, None, CHK('=IF(@F1>=2,"✔ room to breathe (and to bind)","✘ cramped: at least 2 cm")')],
         [SP("Font"), None, None, None, CHK('=IF(AND(@F2>=10,@F2<=12),"✔ readable","✘ use 10-12 pt for body text")')],
         [SP("Spacing"), None, None, None, CHK('=IF(@F3>=1.15,"✔ lines do not touch","✘ at least 1.15")')],
         [SP("Paragraph length"), None, None, None, CHK('=IF(@F4<=80,"✔ one idea per paragraph","✘ "&@F4&" words: split it (80 max)")')],
         [SP("Words per page"), None, None, None, OUT("=@F4*@F5", "int", ans=720)],
         [SP("Page density"), None, None, None, CHK('=IF(@F11<=400,"✔ white space left","✘ a wall of text: "&@F11&" words")')],
         [None],
         [SP("Score"), None, None, None, OUT('=COUNTIF(@F7:@F12,"✔*")&" / 5"', ans="0 / 5")],
         [SP("Looks like"), None, None, None, BAR('=REPT("▇",MIN(10,ROUND(@F11/60,0)))&REPT("·",MAX(0,10-ROUND(@F11/60,0)))', span=6, ans="▇" * 10)]]
I["4.8.3"] = [LV("Layout: a white-space meter", _g483, [
    ("Read the page", "0 / 5: tiny font, thin margins, 720 words on one page"),
    ("Ask the class to fix one setting at a time. Start with @F4: type 70", "✔ paragraphs, and the page drops to 280 words"),
    ("Type 2.5, 11, 1.15 in @F1:@F3", "5 / 5: the page has white space"),
    ("Ask: 'Is white space wasted paper?'", "No: it is what lets the eye find the next idea"),
], reset="Reset: 1, 9, 1, 180, 4 in @F1:@F5", cf=_CHK("@F7:@F10") + _CHK("@F12"))]

# ---------------------------------------------------------------- 4.8.4 number format for a report table
_nf = ["Raw", "Thousands separator", "Naira thousands", "Naira millions"]
_g484 = [[SP("Number format"), None, None, None, IN("Raw", span=3)],
         [SP("Decimals (k and m only)"), None, None, None, IN(1, "int")],
         [SP("Format code (Ctrl+1 > Custom)"), None, None, None,
          OUT('=CHOOSE(MATCH(@F1,{"Raw","Thousands separator","Naira thousands","Naira millions"},0),"0","#,##0","₦#,##0"&IF(@F2=0,"","."&REPT("0",@F2))&",""k""","₦#,##0"&IF(@F2=0,"","."&REPT("0",@F2))&",,""m""")', span=4, ans="0")],
         [None],
         [H("Zone", span=2), None, H("Q1", span=2), None, H("Q2", span=2)]]
_a484 = len(_g484) + 1
for z, q1, q2 in _ZQ:
    r = len(_g484) + 1
    _g484.append([C(z, span=2), None, OUT(f"=TEXT({q1},@$F$3)", span=2, ans=str(q1)), None, OUT(f"=TEXT({q2},@$F$3)", span=2, ans=str(q2))])
_b484 = len(_g484)
_g484 += [[C("Total", span=2), None, OUT(f"=TEXT({_q1t},@$F$3)", span=2, ans=str(_q1t)), None, OUT(f"=TEXT({_q2t},@$F$3)", span=2, ans=str(_q2t))],
          [None],
          [SP("Verdict"), None, None, None,
           CHK('=CHOOSE(MATCH(@F1,{"Raw","Thousands separator","Naira thousands","Naira millions"},0),"✘ count the digits: is that 1 million or 10 million?","✔ exact and readable: for a report table","✔ quick to scan; say ₦k in the heading","✔ for a slide; ✘ for an audit: rounding hides differences")', span=8)]]
I["4.8.4"] = [LV("Table design: the number format", _g484, [
    ("Ask: 'South-West Q2: how much is it?' Give 3 seconds", "Most have to count digits: 5514250"),
    ("Change @F1 to Thousands separator", "5,514,250: read at a glance"),
    ("Change @F1 to Naira millions; type 0 in @F2", "North-Central and North-West both show ₦1m and South-South ₦0m: ✘ too much rounding for a table"),
    ("Do it: select the numbers > Ctrl+1 > Custom > paste the code from @F3; Home > Align Right; bold the Total row", "A report-ready table"),
], reset="Reset: Raw in @F1; 1 in @F2", dv=[("@F1", _nf)], cf=_CHK(f"@F{_b484 + 3}"))]

# ---------------------------------------------------------------- 4.8.5 page setup: will it fit on one page wide?
_fit = lambda cols, w, land, narrow: min(1, ((29.7 if land else 21) - 2 * (0.64 if narrow else 1.78)) / (cols * w * 0.2))
_g485 = [[SP("Columns in the table"), None, None, None, IN(12, "int")],
         [SP("Average column width (characters)"), None, None, None, IN(12, "int")],
         [SP("Orientation"), None, None, None, IN("Portrait")],
         [SP("Margins"), None, None, None, IN("Normal")],
         [None],
         [SP("Printable width (cm)"), None, None, None, OUT('=IF(@F3="Portrait",21,29.7)-2*IF(@F4="Normal",1.78,0.64)', "0.0", ans=21 - 3.56)],
         [SP("Table width (cm, about 0.2 cm a character)"), None, None, None, OUT("=@F1*@F2*0.2", "0.0", ans=28.8)],
         [SP("Pages wide at 100%"), None, None, None, OUT("=ROUNDUP(@F7/@F6,0)", "int", ans=2)],
         [SP("Scale for 'Fit all columns on one page'"), None, None, None, OUT("=MIN(1,@F6/@F7)", "0%", ans=_fit(12, 12, False, False))],
         [SP("Verdict"), None, None, None, CHK('=IF(@F9>=0.75,"✔ one page wide and still readable","✘ shrunk to "&TEXT(@F9,"0%")&": too small to read. Change the layout")')]]
I["4.8.5"] = [LV("Page setup: will it fit one page wide?", _g485, [
    ("Read Portrait, Normal", f"2 pages wide; shrinking to fit gives {_fit(12, 12, False, False):.0%}: ✘ too small"),
    ("Change @F3 to Landscape", f"{_fit(12, 12, True, False):.0%}: ✔ readable"),
    ("Change @F4 to Narrow", f"{_fit(12, 12, True, True):.0%}: almost full size"),
    ("Type 20 in @F1", f"{_fit(20, 12, True, True):.0%}: ✘ no setting saves it. Split the table or move detail to the appendix"),
    ("Do it: Page Layout > Orientation, Margins, Width: 1 page; Print Titles > Rows to repeat at top", "Check in File > Print before you send"),
], reset="Reset: 12, 12 in @F1:@F2; Portrait in @F3; Normal in @F4", dv=[("@F3", ["Portrait", "Landscape"]), ("@F4", ["Normal", "Narrow"])], cf=_CHK("@F10"))]

# ---------------------------------------------------------------- 4.8.6 export to PDF: what goes out?
_pub = ["Active sheet", "Entire workbook", "Selection"]
_g486 = [[C("Workbook: Report (2 pages with a print area, 4 without) · Charts (1 page) · RawData (40 pages, customer phone numbers)", span=12, wrap=True)],
         [None],
         [SP("Publish what"), None, None, None, IN("Entire workbook", span=2)],
         [SP("Print area set on Report?"), None, None, None, IN("Yes")],
         [None],
         [SP("Goes into the PDF"), None, None, None,
          OUT('=CHOOSE(MATCH(@F3,{"Active sheet","Entire workbook","Selection"},0),"Report","Report, Charts and RawData","Only the cells you selected")', span=6, ans="Report, Charts and RawData")],
         [SP("Pages"), None, None, None, OUT('=CHOOSE(MATCH(@F3,{"Active sheet","Entire workbook","Selection"},0),IF(@F4="Yes",2,4),IF(@F4="Yes",2,4)+1+40,1)', "int", ans=43)],
         [SP("Safe to send?"), None, None, None,
          CHK('=IF(@F3="Entire workbook","✘ RawData goes out too: 40 pages of customer phone numbers",IF(AND(@F3="Active sheet",@F4="No"),"✘ helper columns print too: set a print area","✔ only the report"))', span=8)]]
I["4.8.6"] = [LV("Export to PDF: check what goes out", _g486, [
    ("Ask: 'Entire workbook: what could go wrong?' Then read @F8", "✘ the raw data sheet, phone numbers included, goes to the client"),
    ("Change @F3 to Active sheet", "✔ 2 pages: just the report"),
    ("Change @F4 to No", "✘ 4 pages: the working columns print too"),
    ("Do it: File > Export > Create PDF/XPS > Options > Active sheet(s); open the PDF and scroll every page", "Never send a PDF you have not opened"),
], reset="Reset: Entire workbook in @F3; Yes in @F4", dv=[("@F3", _pub), ("@F4", ["Yes", "No"])], cf=_CHK("@F8"), heights={0: 32})]

# ---------------------------------------------------------------- 4.8.7 file-name builder
_g487 = [[SP("Project"), None, None, None, IN("ETEH", span=2)],
         [SP("Report"), None, None, None, IN("Q2 Sales Report final", span=4)],
         [SP("Date"), None, None, None, IN(dt.date(2025, 7, 4), "date")],
         [SP("Date style"), None, None, None, IN("yyyy-mm-dd")],
         [SP("Version"), None, None, None, IN(1, "int")],
         [None],
         [SP("File name"), None, None, None, OUT('=SUBSTITUTE(TRIM(@F1&" "&@F2)," ","_")&"_"&TEXT(@F3,@F4)&"_v"&@F5&".xlsx"', span=8, ans="ETEH_Q2_Sales_Report_final_2025-07-04_v1.xlsx")],
         [SP("Next version"), None, None, None, OUT('=SUBSTITUTE(TRIM(@F1&" "&@F2)," ","_")&"_"&TEXT(@F3,@F4)&"_v"&(@F5+1)&".xlsx"', span=8, ans="ETEH_Q2_Sales_Report_final_2025-07-04_v2.xlsx")],
         [None],
         [SP("No 'final'"), None, None, None, CHK('=IF(ISNUMBER(SEARCH("final",@F2)),"✘ \'final\' never is: use the version number","✔")', ans="✘ 'final' never is: use the version number")],
         [SP("Sorts in date order"), None, None, None, CHK('=IF(@F4="yyyy-mm-dd","✔ year first sorts by date","✘ 04-07-2025 sorts before 15-06-2025, though it is later")')],
         [SP("Real date"), None, None, None, CHK('=IF(ISNUMBER(@F3),"✔","✘ type a date")')]]
I["4.8.7"] = [LV("Version control: build the file name", _g487, [
    ("Read the name", "✘ 'final': and the next edit becomes final_final2"),
    ("Delete the word final in @F2", "✔ ETEH_Q2_Sales_Report_2025-07-04_v1.xlsx"),
    ("Change @F4 to dd-mm-yyyy", "✘ day-first names do not sort by date in a folder"),
    ("Ask: 'You fix a typo after sending. What is the new name?'", "Read @F8: _v2. Never overwrite a version someone already has"),
], reset="Reset: Q2 Sales Report final in @F2; yyyy-mm-dd in @F4; 1 in @F5", dv=[("@F4", ["yyyy-mm-dd", "dd-mm-yyyy"])], cf=_CHK("@F10:@F12"))]

# ---------------------------------------------------------------- 4.8.8 review: catch the planted errors
_g488 = [[H("The draft report says", span=4), None, None, None, H("Value (type)", span=2), None, H("Check against tZoneQ", span=6)],
         [C("Q2 sales total (₦)", span=4), None, None, None, IN(10471110, "naira", span=2), None,
          CHK('=IF(@F2=SUM(tZoneQ[Q2]),"✔ ties to the table","✘ the table sums to ₦"&TEXT(SUM(tZoneQ[Q2]),"#,##0"))', span=6)],
         [C("Growth on Q1", span=4), None, None, None, IN(0.35, "pct0", span=2), None,
          CHK('=IF(ROUND(@F3,2)=ROUND(SUM(tZoneQ[Q2])/SUM(tZoneQ[Q1])-1,2),"✔","✘ it is "&TEXT(SUM(tZoneQ[Q2])/SUM(tZoneQ[Q1])-1,"0%"))', span=6)],
         [C("Fastest-growing zone", span=4), None, None, None, IN("North-West", span=2), None,
          CHK('=IF(IFERROR(SUMIFS(tZoneQ[Q2],tZoneQ[Zone],@F4)/SUMIFS(tZoneQ[Q1],tZoneQ[Zone],@F4),0)=MAX(tZoneQ[Q2]/tZoneQ[Q1]),"✔","✘ not the fastest in %: biggest in naira is not the same as fastest")', span=6, ans="✔", dyn=True)],
         [C("South-South change", span=4), None, None, None, IN(-0.91, "+0%;-0%", span=2), None,
          CHK('=IF(ROUND(@F5,2)=ROUND(SUMIFS(tZoneQ[Q2],tZoneQ[Zone],"South-South")/SUMIFS(tZoneQ[Q1],tZoneQ[Zone],"South-South")-1,2),"✔","✘ check the sign and the size")', span=6)],
         [C("Ran Review > Spelling and Check Accessibility?", span=4), None, None, None, IN("No", span=2), None, CHK('=IF(@F6="Yes","✔","✘ run both before sending")', span=6)],
         [None],
         [SP("Ready to send"), None, None, None, OUT('=COUNTIF(@H2:@H6,"✔*")&" / 5"', ans="3 / 5")]]
I["4.8.8"] = [LV("Review: catch the errors before the reader does", _g488, [
    ("Read the checks", "✘ the total: 10,471,110 in the draft, 10,741,110 in the table. Two digits swapped"),
    ("Type 10741110 in @F2", "✔ ties"),
    ("Type South-East in @F4", "✘ South-East gained the most naira (+₦1.31m), but North-West grew fastest (+261%)"),
    ("Change @F6 to Yes", "5 / 5: ready to send"),
    ("Ask: 'Why check against the table with a formula instead of by eye?'", "The eye reads 10,471,110 and 10,741,110 as the same"),
], reset="Reset: 10471110, 35%, North-West, −91%, No in @F2:@F6", dv=[("@F4", _zn), ("@F6", ["Yes", "No"])], cf=_CHK("@H2:@H6"), heights={5: 30})]


# ============================================================================================================== 4.9
# ---------------------------------------------------------------- 4.9.1 build the deck outline, slide by slide
_sty = ["Title", "Headline", "Finding", "Recommendation", "Questions", "Agenda", "Methodology"]
_dk0 = ["Title", "Agenda", "Methodology", "Finding", "Finding", "Headline", "Questions"]
_g491 = [[H("Slide", span=1), H("Type (pick)", span=2), None, H("", span=9)]]
for k in range(7):
    _g491.append([C(k + 1, "int"), IN(_dk0[k], span=2)])
_g491 += [[None],
          [SP("Opens with the title, then the headline"), None, None, None, CHK('=IF(AND(@C2="Title",@C3="Headline"),"✔ the answer comes in the first minute","✘ slide 2 should be the headline: the answer first")', span=8)],
          [SP("Three findings"), None, None, None, CHK('=IF(COUNTIF(@C2:@C8,"Finding")=3,"✔ three: easy to remember","✘ "&COUNTIF(@C2:@C8,"Finding")&" finding slide(s): aim for 3")', span=8)],
          [SP("Recommendation before questions"), None, None, None, CHK('=IF(AND(@C7="Recommendation",@C8="Questions"),"✔ ends on the decision you need","✘ slide 6 recommendation, slide 7 questions")', span=8)],
          [SP("Method kept for the appendix"), None, None, None, CHK('=IF(COUNTIF(@C2:@C8,"Methodology")=0,"✔","✘ methodology belongs in the appendix: show it only if asked")', span=8)],
          [None],
          [SP("Score"), None, None, None, OUT('=COUNTIF(@F10:@F13,"✔*")&" / 4"', ans="0 / 4")]]
I["4.9.1"] = [LV("Presentation structure: build the outline", _g491, [
    ("Read the outline", "0 / 4: the answer is on slide 6, and the method takes up slide 3"),
    ("Ask the class to rebuild it. Change @C2:@C8 as they say", "Title, Headline, Finding, Finding, Finding, Recommendation, Questions: 4 / 4"),
    ("Ask: 'Where does the agenda go?'", "In a short talk, nowhere: the headline is the agenda"),
], reset="Reset: Title, Agenda, Methodology, Finding, Finding, Headline, Questions in @C2:@C8", dv=[("@C2:@C8", _sty)], cf=_CHK("@F10:@F13"))]

# ---------------------------------------------------------------- 4.9.2 match each slide title to the chart that proves it
_chs = ["Zone change bars", "Monthly sales line", "Pie of Q2 by zone", "Store table"]
_rows492 = [("South-South fell 91% while every other zone grew", "Zone change bars", "Compare zones"),
            ("Sales have risen every December for three years", "Monthly sales line", "Change over time"),
            ("South-West brings in half of all Q2 sales", "Pie of Q2 by zone", "Share of a whole"),
            ("Garki and Ogui need a stock check this week", "Store table", "Exact values per store")]
_g492, _n492 = quiz(_rows492, head=("Slide title (the message)", "Chart that proves it", "Check", "Why"))
I["4.9.2"] = [LV("One message per slide: which chart proves the title?", _g492, [
    ("Read each title. The class picks the one chart that proves it", "A tick, or the right chart and the reason"),
    ("Ask: 'Can one slide carry two of these titles?'", "No: two messages means the audience remembers neither"),
    ("Ask: 'Which part of the slide do people read first?'", "The title. So the title is the message, and the chart is the proof"),
], reset=f"Reset: select @F2:@F{_n492} and press Delete", dv=[(f"@F2:@F{_n492}", _chs)], cf=_CHK(f"@H2:@H{_n492}"))]

# ---------------------------------------------------------------- 4.9.3 will the back row read it?
_cont = ["Dark on light", "Light grey on white", "Red on green"]
_g493 = [[SP("Room depth (metres)"), None, None, None, IN(15, "int")],
         [SP("Chart font size (pt)"), None, None, None, IN(10, "int")],
         [SP("Number of bars"), None, None, None, IN(12, "int")],
         [SP("Gridlines"), None, None, None, IN("Yes")],
         [SP("Colours"), None, None, None, IN("Light grey on white", span=3)],
         [None],
         [SP("Smallest font for this room"), None, None, None, OUT("=MAX(14,14+@F1-10)", "0 \"pt\"", ans=19)],
         [SP("Font"), None, None, None, CHK('=IF(@F2>=@F7,"✔ the back row can read it","✘ "&@F2&" pt: the back row sees smudges")')],
         [SP("Bars"), None, None, None, CHK('=IF(@F3<=6,"✔ few enough to compare","✘ "&@F3&" bars: show the top 5 and group the rest")')],
         [SP("Gridlines"), None, None, None, CHK('=IF(@F4="No","✔ clean","✘ gridlines turn to noise on a projector")')],
         [SP("Contrast"), None, None, None, CHK('=IF(@F5="Dark on light","✔ high contrast",IF(@F5="Red on green","✘ 1 man in 12 cannot tell red from green","✘ projectors wash out light grey"))')],
         [None],
         [SP("Score"), None, None, None, OUT('=COUNTIF(@F8:@F11,"✔*")&" / 4"', ans="0 / 4")]]
I["4.9.3"] = [LV("Charts for projection: will the back row read it?", _g493, [
    ("Read the chart settings", "0 / 4: built for a laptop screen, not a 15 m hall"),
    ("Ask the class what to change. Type 20 in @F2, 5 in @F3, No in @F4", "3 / 4"),
    ("Change @F5 to Red on green", "✘ colour-blind viewers lose the message"),
    ("Change @F5 to Dark on light; type 25 in @F1", "✘ a bigger room needs 29 pt: the rule scales with the room"),
], reset="Reset: 15, 10, 12 in @F1:@F3; Yes in @F4; Light grey on white in @F5", dv=[("@F4", ["Yes", "No"]), ("@F5", _cont)], cf=_CHK("@F8:@F11"))]

# ---------------------------------------------------------------- 4.9.4 word counter for a slide
_slide = ("In Q2 2025 total sales across all five zones increased by approximately 35 percent compared with Q1, driven mainly by strong "
          "performance in North-West and South-East, although South-South experienced a very significant decline of around 91 percent "
          "which we believe may be related to stock problems and staffing")
_nw = len(_slide.split())
_g494 = [[SP("Slide text (type or paste)"), None, None, None, IN(_slide, span=9, wrap=True)],
         [None],
         [SP("Words"), None, None, None, OUT('=IF(TRIM(@F1)="",0,LEN(TRIM(@F1))-LEN(SUBSTITUTE(TRIM(@F1)," ",""))+1)', "int", ans=_nw)],
         [SP("Seconds the audience spends reading, not listening"), None, None, None, OUT("=ROUND(@F3/4,0)", "int", ans=int(_nw / 4 + .5))],
         [SP("Against the 30-word limit"), None, None, None, BAR('=REPT("█",MIN(@F3,30))&REPT("▒",MAX(0,@F3-30))', span=9, ans="█" * 30 + "▒" * (_nw - 30))],
         [SP("Verdict"), None, None, None, CHK('=IF(@F3<=30,"✔ the audience can read it and still listen","✘ "&@F3-30&" words too many: say them, do not show them")')]]
I["4.9.4"] = [LV("Text density: count the words on the slide", _g494, [
    ("Read the count", f"{_nw} words: the audience reads for about {int(_nw / 4 + .5)} seconds and stops listening"),
    ("Ask the class to cut it to one line. Type their version in @F1", "e.g. 'Q2 sales +35%; South-South −91%: act now' is 8 words"),
    ("Ask: 'Where do the cut words go?'", "Into your mouth (say them) or into the speaker notes"),
], reset="Reset: paste the original text back into @F1 (or press Ctrl+Z until it returns)", cf=_CHK("@F6"), heights={0: 64})]

# ---------------------------------------------------------------- 4.9.5 consistency audit across five slides
_fonts = ["Calibri", "Arial", "Comic Sans MS"]
_cols = ["Navy", "Teal", "Red"]
_pos = ["Top left", "Centre"]
_sl = [("Calibri", "Navy", "Top left"), ("Calibri", "Navy", "Top left"), ("Arial", "Navy", "Top left"), ("Calibri", "Navy", "Centre"), ("Calibri", "Red", "Top left")]
_g495 = [[H("Slide", span=1), H("Title font", span=2), None, H("Title colour", span=2), None, H("Title position", span=2), None, H("Matches slide 1?", span=4)]]
for k, (f_, c_, p_) in enumerate(_sl):
    r = len(_g495) + 1
    row = [C(k + 1, "int"), IN(f_, span=2), None, IN(c_, span=2), None, IN(p_, span=2), None]
    row.append(CHK('="✔ master"', span=4, ans="✔ master") if k == 0 else
               CHK(f'=IF(AND(@C{r}=@C$2,@E{r}=@E$2,@G{r}=@G$2),"✔","✘ "&IF(@C{r}<>@C$2,"font ","")&IF(@E{r}<>@E$2,"colour ","")&IF(@G{r}<>@G$2,"position",""))', span=4))
    _g495.append(row)
_g495 += [[None], [SP("Slides off-style"), None, None, None, OUT('=COUNTIF(@I3:@I6,"✘*")', "int", ans=3)]]
I["4.9.5"] = [LV("Visual identity: spot the off-style slides", _g495, [
    ("Read the audit", "3 slides break the style: a font, a position and a colour"),
    ("Ask: 'Would the audience notice?' Flip through mentally", "Yes: titles jump around and the eye has to search"),
    ("Fix the three cells", "0 off-style"),
    ("Change @C2 (the master) to Arial", "Now 4 are off: change the master and every slide must follow. That is what Slide Master does"),
], reset="Reset: Arial in @C4; Centre in @G5; Red in @E6 (and Calibri in @C2)", dv=[("@C2:@C6", _fonts), ("@E2:@E6", _cols), ("@G2:@G6", _pos)], cf=_CHK("@I3:@I6"))]

# ---------------------------------------------------------------- 4.9.6 a slide table: few rows, one highlight
_g496 = [[SP("Rows to show"), None, None, None, IN(5, "int")],
         [SP("Columns to show"), None, None, None, IN(4, "int")],
         [SP("Highlight"), None, None, None, IN("South-South", span=2)],
         [None],
         [H("Zone", span=2), None, H("Q1", span=2), None, H("Q2", span=2), None, H("Change", span=2)]]
_a496 = len(_g496) + 1
for k, (z, q1, q2) in enumerate(_ZQ):
    r = len(_g496) + 1
    _g496.append([OUT(f'=IF(@$F$1>={k + 1},{_x(z)},"")', span=2, ans=z), None, OUT(f'=IF(@$F$1>={k + 1},{q1},"")', "naira", span=2, ans=q1), None,
                  OUT(f'=IF(@$F$1>={k + 1},{q2},"")', "naira", span=2, ans=q2), None, OUT(f'=IF(@$F$1>={k + 1},{q2}/{q1}-1,"")', "+0%;-0%", span=2, ans=q2 / q1 - 1)])
_b496 = len(_g496)
_g496 += [[None],
          [SP("Cells on the slide"), None, None, None, OUT("=@F1*@F2", "int", ans=20)],
          [SP("Verdict"), None, None, None, CHK('=IF(AND(@F1<=5,@F2<=4),"✔ readable at a glance: the highlight does the talking","✘ "&@F1*@F2&" cells: nobody reads that from the back. Cut it, or put it in the handout")', span=8)]]
I["4.9.6"] = [LV("Tables on slides: few rows, one highlight", _g496, [
    ("Read the table", "5 × 4 = 20 cells; the South-South row lights up"),
    ("Change @F3 to North-West", "The eye jumps to the new row: the highlight IS the message"),
    ("Type 15 in @F1 and 8 in @F2 (as if pasting the whole store sheet)", "✘ 120 cells: an eye test, not a slide"),
], reset="Reset: 5 in @F1; 4 in @F2; South-South in @F3", dv=[("@F3", _zn)], cf=[(f"@B{_a496}:@H{_b496}", f"@$B{_a496}=@$F$3", "pick")] + _CHK(f"@F{_b496 + 3}"))]

# ---------------------------------------------------------------- 4.9.7 handling questions: choose the response
_resp = ["Repeat it and answer in one sentence", "Show the appendix slide", "Say you will check and email by Friday", "Park it until the end"]
_rows497 = [("'What was total Q2 revenue?'", _resp[0], "Simple fact: answer it"),
            ("'How did you clean the data?'", _resp[1], "The method is in the appendix"),
            ("'What were Garki's sales on 3 March?'", _resp[2], "Not in the deck: never guess"),
            ("'Can we talk about next year's budget?'", _resp[3], "Off-topic: keep the meeting on track"),
            ("'Are you sure South-South really fell 91%?'", _resp[1], "Show the evidence calmly"),
            ("'Why did North-West grow so fast?'", _resp[0], "Short answer; offer detail later")]
_g497, _n497 = quiz(_rows497, head=("Question from the room", "Best response", "Check", "Why"))
I["4.9.7"] = [LV("Handling questions: pick the best response", _g497, [
    ("Read each question aloud as if from the CEO. A learner picks the response", "A tick, or the better response and why"),
    ("Ask: 'Why repeat the question first?'", "Everyone hears it, and you get 3 seconds to think"),
    ("Ask: 'What is the worst answer to the Garki question?'", "A guess. One wrong number and they doubt every number"),
], reset=f"Reset: select @F2:@F{_n497} and press Delete", dv=[(f"@F2:@F{_n497}", _resp)], cf=_CHK(f"@H2:@H{_n497}"))]

# ---------------------------------------------------------------- 4.9.8 timing: does the talk fit the slot?
_g498 = [[SP("Slides"), None, None, None, IN(12, "int")],
         [SP("Minutes per slide"), None, None, None, IN(1.5, "dec1")],
         [SP("Slot (minutes)"), None, None, None, IN(15, "int")],
         [SP("Time for questions (minutes)"), None, None, None, IN(5, "int")],
         [None],
         [SP("Talk time"), None, None, None, OUT("=@F1*@F2", "0.0", ans=18.0)],
         [SP("Time available to talk"), None, None, None, OUT("=@F3-@F4", "0.0", ans=10.0)],
         [SP("Most slides that fit"), None, None, None, OUT("=ROUNDDOWN(@F7/@F2,0)", "int", ans=6)],
         [SP("Timeline (one block = 1 minute)"), None, None, None,
          BAR('=REPT("█",MIN(@F6,@F7))&REPT("▓",MAX(0,@F6-@F7))&REPT("·",MAX(0,@F7-@F6))&" | "&REPT("?",@F4)', span=9, ans="█" * 10 + "▓" * 8 + " | " + "?" * 5)],
         [SP("Verdict"), None, None, None, CHK('=IF(@F6<=@F7,"✔ fits, with "&TEXT(@F7-@F6,"0.0")&" minutes spare","✘ "&TEXT(@F6-@F7,"0.0")&" minutes over: the questions get cut, or the chair cuts you")', span=8)]]
I["4.9.8"] = [LV("Timing: does the talk fit the slot?", _g498, [
    ("Read 12 slides at 1.5 minutes in a 15-minute slot", "✘ 18 minutes of talk, 10 available: the ▓ blocks are the overrun"),
    ("Ask: 'Cut slides or talk faster?' Then type 6 in @F1", "✔ fits exactly: cut slides, never speed up"),
    ("Type 0 in @F4", "Fits, but no time for questions: the decision-makers' doubts are never answered"),
], reset="Reset: 12, 1.5, 15, 5 in @F1:@F4", cf=_CHK("@F10"))]

# ---------------------------------------------------------------- 4.9.9 accessible deck: a real contrast-ratio calculator
def _lum(rgb):
    ch = [c / 255 for c in rgb]
    ch = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in ch]
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]


_cr = lambda a, b: (max(_lum(a), _lum(b)) + 0.05) / (min(_lum(a), _lum(b)) + 0.05)
_L = lambda c: f"IF({c}/255<=0.03928,{c}/255/12.92,(({c}/255+0.055)/1.055)^2.4)"
_g499 = [[H("", span=4), None, None, None, H("Red", span=1), H("Green", span=1), H("Blue", span=1)],
         [SP("Text colour (0-255)"), None, None, None, IN(170, "int"), IN(170, "int"), IN(170, "int")],
         [SP("Background colour (0-255)"), None, None, None, IN(255, "int"), IN(255, "int"), IN(255, "int")],
         [None],
         [SP("Luminance: text / background"), None, None, None,
          OUT(f"=0.2126*{_L('@F2')}+0.7152*{_L('@G2')}+0.0722*{_L('@H2')}", "0.000", ans=_lum((170, 170, 170))),
          OUT(f"=0.2126*{_L('@F3')}+0.7152*{_L('@G3')}+0.0722*{_L('@H3')}", "0.000", ans=_lum((255, 255, 255)))],
         [SP("Contrast ratio"), None, None, None, OUT("=(MAX(@F5:@G5)+0.05)/(MIN(@F5:@G5)+0.05)", '0.0":1"', ans=_cr((170, 170, 170), (255, 255, 255)))],
         [SP("WCAG verdict"), None, None, None, CHK('=IF(@F6>=7,"✔ AAA: excellent",IF(@F6>=4.5,"✔ AA: fine for body text",IF(@F6>=3,"✘ large headings only","✘ fails: many people cannot read it")))', span=6)],
         [None],
         [SP("Alt text on every chart?"), None, None, None, IN("No")],
         [SP("PDF backup on a flash drive?"), None, None, None, IN("No")],
         [SP("Ready"), None, None, None, CHK('=IF(AND(@F6>=4.5,@F9="Yes",@F10="Yes"),"✔ accessible and robust","✘ fix: "&IF(@F6<4.5,"contrast ","")&IF(@F9<>"Yes","alt text ","")&IF(@F10<>"Yes","backup",""))', span=6)]]
I["4.9.9"] = [LV("Accessible decks: measure the contrast", _g499, [
    ("Read light grey on white", f"{_cr((170, 170, 170), (255, 255, 255)):.1f}:1 ✘: it fails the 4.5:1 rule"),
    ("Type 0, 0, 0 in @F2:@H2 (black)", "21:1, the maximum"),
    ("Type 0, 51, 102 in @F2:@H2 (navy)", f"{_cr((0, 51, 102), (255, 255, 255)):.1f}:1 ✔ AAA: dark brand colours work"),
    ("Type 255, 0, 0 in @F2:@H2 (red)", f"{_cr((255, 0, 0), (255, 255, 255)):.1f}:1 ✘: bright red text only works for big headings"),
    ("Change @F9 and @F10 to Yes", "✔ alt text for screen readers, and a backup if the laptop dies"),
], reset="Reset: 170, 170, 170 in @F2:@H2; 255, 255, 255 in @F3:@H3; No in @F9:@F10", dv=[("@F9:@F10", ["Yes", "No"])], cf=_CHK("@F7") + _CHK("@F11"))]

# ---------------------------------------------------------------- 4.9.10 rehearsal log: when does the answer arrive?
_reh = [("Introductions and agenda", 60), ("The answer (headline)", 20), ("Evidence: three findings", 90), ("Recommendation", 20), ("The decision you need", 0)]
_g4910 = [[H("Section", span=4), None, None, None, H("Seconds (type)", span=2), None, H("Starts at", span=2), None, H("", span=4)]]
for k, (nm, sec) in enumerate(_reh):
    r = len(_g4910) + 1
    st = sum(s for _, s in _reh[:k])
    _g4910.append([C(nm, span=4), None, None, None, IN(sec, "int", span=2), None, OUT(f"=SUM(@F2:@F{r})-@F{r}" if k else "=0", '0" s"', span=2, ans=st), None,
                   BAR(f'=REPT("█",ROUND(@F{r}/10,0))', span=4, ans="█" * int(sec / 10 + .5))])
_g4910 += [[None],
           [SP("Total"), None, None, None, OUT("=SUM(@F2:@F6)", "int", ans=190)],
           [SP("Answer in the first 30 seconds"), None, None, None, CHK('=IF(@H3<=30,"✔ they know the point straight away","✘ the answer arrives at "&@H3&" s: half the room has checked their phone")', span=8)],
           [SP("Ends by asking for the decision"), None, None, None, CHK('=IF(@F6>=10,"✔ a clear ask","✘ no ask: the meeting ends and nothing happens")', span=8)],
           [SP("Within 3 minutes"), None, None, None, CHK('=IF(@F8<=180,"✔ "&@F8&" s","✘ "&@F8&" s: over by "&@F8-180)', span=8)]]
I["4.9.10"] = [LV("Delivery: when does the answer arrive?", _g4910, [
    ("Read the rehearsal", "✘ the answer arrives at 60 s and there is no ask"),
    ("Ask: 'What would you cut?' Type 5 in @F2", "✔ the answer at 5 s"),
    ("Type 15 in @F6", "✔ a clear ask, and still under 3 minutes"),
    ("Ask a learner to deliver it now: answer, three findings, recommendation, the ask", "Time it with a phone and type the real seconds"),
], reset="Reset: 60, 20, 90, 20, 0 in @F2:@F6", cf=_CHK("@F9:@F11"))]


# ============================================================================================================== 4.10
# ---------------------------------------------------------------- 4.10.1 one wrong cell flips the decision
_bugs = ["No error", "Price typed as 1020", "Units typed as 240", "Fixed costs counted twice", "Cost points at Price"]
_bugp = {"No error": _pf(), "Price typed as 1020": _pf(P=1020), "Units typed as 240": _pf(U=240), "Fixed costs counted twice": _pf(F=1300000), "Cost points at Price": _pf(C=1200)}
_g4101 = [[SP("Rule: open a second shop if profit is over (₦)"), None, None, None, IN(400000, "naira")],
          [SP("Planted error"), None, None, None, IN("Price typed as 1020", span=4)],
          [None],
          [H("", span=4), None, None, None, H("Correct model", span=2), None, H("Model with the error", span=2)],
          [SP("Profit"), None, None, None, OUT("=2400*(1200-750)-650000", _ngf, span=2, ans=430000), None,
           OUT('=CHOOSE(MATCH(@F2,{"No error","Price typed as 1020","Units typed as 240","Fixed costs counted twice","Cost points at Price"},0),2400*(1200-750)-650000,2400*(1020-750)-650000,240*(1200-750)-650000,2400*(1200-750)-2*650000,2400*(1200-1200)-650000)',
               _ngf, span=2, ans=_bugp["Price typed as 1020"])],
          [SP("Decision"), None, None, None, OUT('=IF(@F5>@F1,"Open it","Do not open")', span=2, ans="Open it"), None, OUT('=IF(@H5>@F1,"Open it","Do not open")', span=2, ans="Do not open")],
          [SP("Audit result"), None, None, None, CHK('=IF(@F6=@H6,IF(@F5=@H5,"✔ no error","✘ wrong number, same decision: still wrong"),"✘ one cell flipped the decision: "&@F6&" became "&@H6)', span=8)]]
I["4.10.1"] = [LV("Why audit: one wrong cell flips the decision", _g4101, [
    ("Ask: 'Price typed as 1020 instead of 1200. Small slip, small effect?' Then read", f"Profit {_ng(_bugp['Price typed as 1020'])} instead of ₦430,000: ✘ 'Do not open'"),
    ("Change @F2 to Units typed as 240", f"{_ng(_bugp['Units typed as 240'])}: one missing zero"),
    ("Change @F2 to Cost points at Price", f"{_ng(_bugp['Cost points at Price'])}: a reference one row off. The kind of error nobody sees by eye"),
    ("Change @F2 to No error", "✔ the models agree. Ask: 'Which of these would you have caught before the meeting?'"),
], reset="Reset: 400000 in @F1; Price typed as 1020 in @F2", dv=[("@F2", _bugs)], cf=_CHK("@F7"))]

# ---------------------------------------------------------------- 4.10.2 trace precedents and dependents: guess first
_cells = ["Units", "Price", "Cost", "Fixed", "Margin", "Revenue", "Total cost", "Profit"]
_prec = {"Units": "(none: an input)", "Price": "(none: an input)", "Cost": "(none: an input)", "Fixed": "(none: an input)",
         "Margin": "Price, Cost", "Revenue": "Units, Price", "Total cost": "Units, Cost, Fixed", "Profit": "Revenue, Total cost"}
_dep = {"Units": "Revenue, Total cost, Profit", "Price": "Margin, Revenue, Profit", "Cost": "Margin, Total cost, Profit", "Fixed": "Total cost, Profit",
        "Margin": "(none: nothing uses it)", "Revenue": "Profit", "Total cost": "Profit", "Profit": "(none: the final output)"}
_ndep = {k: (0 if v.startswith("(") else v.count(",") + 1) for k, v in _dep.items()}
_mdl = [("Units", "2400"), ("Price", "1200"), ("Cost", "750"), ("Fixed", "650000"), ("Margin", "formula: Price − Cost"), ("Revenue", "formula: Units × Price"),
        ("Total cost", "formula: Units × Cost + Fixed"), ("Profit", "formula: Revenue − Total cost")]
_g4102 = [[H("Cell", span=2), None, H("Holds", span=4)]]
for nm, f_ in _mdl:
    _g4102.append([C(nm, span=2), None, C(f_, span=4)])
_r4102 = len(_g4102) + 2
_g4102 += [[None],
           [SP("Click on"), None, None, None, IN("Price", span=2)],
           [SP("Your guess: how many cells depend on it?"), None, None, None, IN(None, "int")],
           [None],
           [SP("Trace Precedents (arrows in)"), None, None, None,
            OUT(f'=CHOOSE(MATCH(@F{_r4102},{{{",".join(_x(c) for c in _cells)}}},0),{",".join(_x(_prec[c]) for c in _cells)})', span=6, ans=_prec["Price"])],
           [SP("Trace Dependents (arrows out)"), None, None, None,
            OUT(f'=CHOOSE(MATCH(@F{_r4102},{{{",".join(_x(c) for c in _cells)}}},0),{",".join(_x(_dep[c]) for c in _cells)})', span=6, ans=_dep["Price"])],
           [SP("Your guess"), None, None, None,
            CHK(f'=IF(@F{_r4102 + 1}="","",IF(@F{_r4102 + 1}=CHOOSE(MATCH(@F{_r4102},{{{",".join(_x(c) for c in _cells)}}},0),{",".join(str(_ndep[c]) for c in _cells)}),"✔ right","✘ count the arrows out again"))', span=6, ans="")]]
I["4.10.2"] = [LV("Trace precedents and dependents: guess the arrows", _g4102, [
    ("Ask: 'If I change Price, how many cells change with it?' Type the class guess in @F" + str(_r4102 + 1), "3: Margin, Revenue and Profit"),
    (f"Change @F{_r4102} to Margin", "Precedents Price and Cost; ✘ no dependents: Margin is calculated but nothing uses it. A dead cell to remove or connect"),
    (f"Change @F{_r4102} to Profit", "Arrows in from Revenue and Total cost; nothing out: the final output"),
    ("Do it: build the model, click Profit > Formulas > Trace Precedents; click again for the next level", "Blue arrows, one level at a time; Remove Arrows to clear"),
], reset=f"Reset: Price in @F{_r4102}; delete @F{_r4102 + 1}", dv=[(f"@F{_r4102}", _cells)], cf=_CHK(f"@F{_r4102 + 5}"), ok_empty=[f"@F{_r4102 + 1}"])]

# ---------------------------------------------------------------- 4.10.3 Evaluate Formula, one step at a time
_g4103 = [[SP("Units"), None, None, None, IN(2400, "int")],
          [SP("Price (₦)"), None, None, None, IN(1200, "naira")],
          [SP("Cost (₦)"), None, None, None, IN(750, "naira")],
          [SP("Fixed (₦)"), None, None, None, IN(650000, "naira")],
          [SP("Evaluate step (0-3)"), None, None, None, IN(0, "int")],
          [None],
          [SP("Formula"), None, None, None, C("Profit:  Units*(Price-Cost)-Fixed", span=6)],
          [SP("Evaluation"), None, None, None,
           OUT('=CHOOSE(MIN(@F5,3)+1,@F1&"*("&@F2&"-"&@F3&")-"&@F4,@F1&"*"&(@F2-@F3)&"-"&@F4,@F1*(@F2-@F3)&"-"&@F4,TEXT(@F1*(@F2-@F3)-@F4,"#,##0"))', span=8, ans="2400*(1200-750)-650000")],
          [SP("What Excel just did"), None, None, None,
           OUT('=CHOOSE(MIN(@F5,3)+1,"Swapped each name for its value","Brackets first: Price − Cost","Then multiply","Then subtract: the result")', span=8, ans="Swapped each name for its value")],
          [SP("Check"), None, None, None, CHK('=IF(@F5>=3,IF(@F1*(@F2-@F3)-@F4>=0,"✔ result reached","✘ result reached, and it is a loss"),"press on: type the next step")', span=6, ans="press on: type the next step")]]
I["4.10.3"] = [LV("Evaluate Formula: step through it", _g4103, [
    ("Read step 0", "2400*(1200-750)-650000: the names swapped for values"),
    ("Type 1, 2, 3 in @F5 in turn, asking 'What does Excel do next?' each time", "2400*450-650000 → 1080000-650000 → 430,000"),
    ("Type 1100 in @F3 and step again", "Margin −100 at step 1: the step where it goes wrong is the step you fix"),
    ("Do it: click the cell > Formulas > Evaluate Formula > Evaluate (repeat); Ctrl+` shows every formula", "The same steps, inside Excel"),
], reset="Reset: 2400, 1200, 750, 650000, 0 in @F1:@F5", cf=_CHK("@F10"))]

# ---------------------------------------------------------------- 4.10.4 numbers stored as text: SUM skips them
_dsl = [("Jan", 184000), ("Feb", 176500), ("Mar", "203000"), ("Apr", 191200), ("May", 188000), ("Jun", 215400)]
_g4104 = [[H("Month", span=2), None, H("Diesel (₦)", span=2), None, H("Stored as", span=2)]]
for m, v in _dsl:
    r = len(_g4104) + 1
    _g4104.append([C(m, span=2), None, IN(v, "int", span=2), None, OUT(f'=IF(ISTEXT(@D{r}),"✘ text",IF(ISNUMBER(@D{r}),"number","(blank)"))', span=2, ans="✘ text" if isinstance(v, str) else "number")])
_g4104 += [[None],
           [SP("SUM(…)"), None, None, None, OUT("=SUM(@D2:@D7)", "#,##0", ans=955100)],
           [SP("SUMPRODUCT(--…) (forces numbers)"), None, None, None, OUT("=SUMPRODUCT(--@D2:@D7)", "#,##0", ans=1158100)],
           [SP("Cells stored as text"), None, None, None, OUT("=SUMPRODUCT(--ISTEXT(@D2:@D7))", "int", ans=1)],
           [SP("Watch Window"), None, None, None, CHK('=IF(@F9=@F10,"✔ the totals agree","✘ SUM is short by ₦"&TEXT(@F10-@F9,"#,##0")&": fix the text cell")', span=6)]]
I["4.10.4"] = [LV("Error checking: the number that is really text", _g4104, [
    ("Ask: 'Total diesel for six months?' Read SUM", "₦955,100. Looks fine…"),
    ("Read the SUMPRODUCT line", "₦1,158,100: ✘ March (₦203,000) was typed as text and SUM silently skipped it"),
    ("Retype 203000 in @D4 as a number", "✔ both totals agree"),
    ("Type '191200 (with the apostrophe) in @D5", "✘ a new text cell: this is how CSV imports break totals"),
    ("Do it: click the green triangle > Convert to Number; Formulas > Watch Window > Add Watch", "The total stays in view while you scroll"),
], reset="Reset: type '203000 (with the apostrophe) in @D4", cf=_CHK("@F12") + [("@F2:@F7", 'LEFT(@F2,1)="✘"', "bad")])]

# ---------------------------------------------------------------- 4.10.5 protection simulator: locked + protected
_pc = [("Units", "Input"), ("Price", "Input"), ("Cost", "Input"), ("Fixed", "Input"), ("Profit", "Formula")]
_g4105 = [[SP("Protect Sheet is"), None, None, None, IN("On", span=2)],
          [None],
          [H("Cell", span=2), None, H("Holds", span=2), None, H("Locked?", span=2), None, H("Can you type in it?", span=2), None, H("Should you?", span=4)]]
_a4105 = len(_g4105) + 1
for nm, kind in _pc:
    r = len(_g4105) + 1
    _g4105.append([C(nm, span=2), None, C(kind, span=2), None, IN("Yes", span=2), None,
                   OUT(f'=IF(AND(@$F$1="On",@F{r}="Yes"),"No (refused)","Yes")', span=2, ans="No (refused)"), None,
                   CHK(f'=IF(@D{r}="Input",IF(@H{r}="Yes","✔ input open","✘ users cannot enter data"),IF(@H{r}="Yes","✘ the formula can be overwritten","✔ formula safe"))', span=4)])
_b4105 = len(_g4105)
_g4105 += [[None], [SP("Score"), None, None, None, OUT(f'=COUNTIF(@J{_a4105}:@J{_b4105},"✔*")&" / 5"', ans="1 / 5")]]
I["4.10.5"] = [LV("Protection: unlock the inputs, then protect", _g4105, [
    ("Read: everything Locked (Excel's default), protection On", "1 / 5: the formula is safe, but nobody can type an input"),
    ("Change @F1 to Off", "Now everything is typeable: ✘ the formula can be overwritten"),
    (f"Change @F1 back to On; change @F{_a4105}:@F{_a4105 + 3} to No", "5 / 5: inputs open, formula protected"),
    ("Do it: select the inputs > Ctrl+1 > Protection > untick Locked; Review > Protect Sheet", "Typing in Profit now shows a warning"),
], reset=f"Reset: On in @F1; Yes in @F{_a4105}:@F{_b4105}", dv=[("@F1", ["On", "Off"]), (f"@F{_a4105}:@F{_b4105}", ["Yes", "No"])], cf=_CHK(f"@J{_a4105}:@J{_b4105}"))]

# ---------------------------------------------------------------- 4.10.6 is a macro worth recording?
_g4106 = [[SP("Minutes to do the task by hand"), None, None, None, IN(6, "int")],
          [SP("Times a month"), None, None, None, IN(8, "int")],
          [SP("Minutes to record and test the macro"), None, None, None, IN(30, "int")],
          [SP("Save as"), None, None, None, IN(".xlsx")],
          [None],
          [SP("Hours saved in a year"), None, None, None, OUT("=(@F1*@F2*12-@F3)/60", "0.0", ans=(6 * 8 * 12 - 30) / 60)],
          [SP("Pays for itself after (runs)"), None, None, None, OUT("=ROUNDUP(@F3/@F1,0)", "int", ans=5)],
          [SP("A year of runs"), None, None, None, BAR('=REPT("█",MIN(60,@F2*12/2))', span=8, ans="█" * 48)],
          [SP("Worth it?"), None, None, None, CHK('=IF(@F6>0,"✔ saves "&TEXT(@F6,"0")&" hours a year","✘ recording takes longer than it saves")')],
          [SP("File type"), None, None, None, CHK('=IF(@F4=".xlsm","✔ the macro is kept","✘ .xlsx deletes the macro when you save")', span=6)]]
I["4.10.6"] = [LV("Record a macro: is it worth it?", _g4106, [
    ("Read: a 6-minute formatting job, 8 times a month", f"{(6 * 8 * 12 - 30) / 60:.1f} hours a year saved; it pays back after 5 runs"),
    ("Type 1 in @F2 and 120 in @F3 (rare task, slow to record)", f"{(6 * 12 - 120) / 60:.1f} hours: ✘ not worth it"),
    ("Look at @F10", "✘ .xlsx: Excel warns, and saving there throws the macro away"),
    ("Change @F4 to .xlsm", "✔ kept"),
    ("Do it: View > Macros > Record Macro > do the formatting > Stop Recording > run it on fresh data", "One click replaces six minutes"),
], reset="Reset: 6, 8, 30 in @F1:@F3; .xlsx in @F4", dv=[("@F4", [".xlsx", ".xlsm"])], cf=_CHK("@F9:@F10"))]

# ---------------------------------------------------------------- 4.10.7 write the header comment for a macro
_g4107 = [[SP("Macro name"), None, None, None, IN("FormatTable", span=3)],
          [SP("What it does"), None, None, None, IN("formats", span=8)],
          [SP("Author"), None, None, None, IN(None, span=3)],
          [SP("Date written"), None, None, None, IN(None, "date")],
          [SP("Input range it expects"), None, None, None, IN(None, span=4)],
          [None],
          [SP("VBA header (paste above Sub)"), None, None, None,
           OUT('="\' Macro: "&@F1&"  |  Purpose: "&@F2&"  |  Expects: "&IF(@F5="","?",@F5)&"  |  By "&IF(@F3="","?",@F3)&" on "&IF(ISNUMBER(@F4),TEXT(@F4,"yyyy-mm-dd"),"?")', span=9, wrap=True,
               ans="' Macro: FormatTable  |  Purpose: formats  |  Expects: ?  |  By ? on ?")],
          [None],
          [SP("Purpose is a full sentence"), None, None, None, CHK('=IF(LEN(TRIM(@F2))-LEN(SUBSTITUTE(TRIM(@F2)," ",""))+1>=5,"✔","✘ \'formats\' what, how? Use 5+ words")', ans="✘ 'formats' what, how? Use 5+ words")],
          [SP("Author and date"), None, None, None, CHK('=IF(AND(@F3<>"",ISNUMBER(@F4)),"✔","✘ who to ask, and how old it is")', ans="✘ who to ask, and how old it is")],
          [SP("Says what it expects"), None, None, None, CHK('=IF(@F5<>"","✔","✘ e.g. Zone table starting at B2: it breaks if the table moves")', ans="✘ e.g. Zone table starting at B2: it breaks if the table moves")]]
I["4.10.7"] = [LV("Document the macro: write its header", _g4107, [
    ("Read the header", "✘ 'formats': the next person has to run it to find out what it does"),
    ("Ask the class for a better purpose. Type it in @F2", "e.g. 'Bolds the header, adds commas and autofits the zone table' ✔"),
    ("Type a learner's name, today's date and 'Zone table at B2:D7' in @F3:@F5", "3 / 3 green: the header is complete"),
    ("Do it: Alt+F11 > the module > paste the header above Sub FormatTable()", "Lines starting with ' are comments: VBA ignores them, people read them"),
], reset="Reset: formats in @F2; delete @F3:@F5", cf=_CHK("@F9:@F11"), ok_empty=["@F3", "@F4", "@F5"], heights={6: 34})]


# ============================================================================================================== 4.11
# ---------------------------------------------------------------- 4.11.1 can the AI do it alone? guess, then reveal
_tasks = ["Draft a SUMIFS formula", "Tell you last month's total sales", "Explain what a formula does", "Decide whether to close a store",
          "Summarise numbers you give it", "Guarantee its formula is right"]
_tk = {"Draft a SUMIFS formula": ("Yes", "It drafts it well", "You: test it on data you can check by hand"),
       "Tell you last month's total sales": ("No", "It cannot see your data, so any number is invented", "You: calculate it in Excel"),
       "Explain what a formula does": ("Yes", "Usually clear and useful", "You: confirm with Evaluate Formula"),
       "Decide whether to close a store": ("No", "It can list factors, but the decision and the blame are human", "You and your manager"),
       "Summarise numbers you give it": ("Yes", "Good drafts, but it may change or add numbers", "You: check every number against the source"),
       "Guarantee its formula is right": ("No", "It can sound sure and still be wrong", "You: nobody else will")}
_g4111 = [[SP("Task"), None, None, None, IN(_tasks[1], span=5)],
          [SP("Your guess: can the AI do it alone?"), None, None, None, IN(None)],
          [SP("Reveal"), None, None, None, IN("No")],
          [None],
          [SP("Can it?"), None, None, None, OUT(f'=IF(@F3="Yes",CHOOSE(MATCH(@F1,{{{",".join(_x(t) for t in _tasks)}}},0),{",".join(_x(_tk[t][0]) for t in _tasks)}),"?")', ans="?")],
          [SP("Why"), None, None, None, OUT(f'=IF(@F3="Yes",CHOOSE(MATCH(@F1,{{{",".join(_x(t) for t in _tasks)}}},0),{",".join(_x(_tk[t][1]) for t in _tasks)}),"")', span=8, ans="")],
          [SP("Who checks"), None, None, None, OUT(f'=IF(@F3="Yes",CHOOSE(MATCH(@F1,{{{",".join(_x(t) for t in _tasks)}}},0),{",".join(_x(_tk[t][2]) for t in _tasks)}),"")', span=8, ans="")],
          [SP("Your guess was"), None, None, None, CHK('=IF(OR(@F2="",@F3<>"Yes"),"",IF(@F2=@F5,"✔ right","✘ not quite: read the why"))', span=4, ans="")]]
I["4.11.1"] = [LV("What a co-pilot can and cannot do: guess first", _g4111, [
    ("Read the task. The class votes Yes/No; type the majority in @F2", "Their guess"),
    ("Change @F3 to Yes", "✘ No: it cannot see your data. Any figure it gives is made up"),
    ("Change @F3 to No; pick another task in @F1; vote again, then reveal", "Work through all six"),
    ("Ask: 'What do all the Yes answers have in common?'", "Drafting and explaining. Checking and deciding stay with you"),
], reset=f"Reset: {_tasks[1]} in @F1; delete @F2; No in @F3", dv=[("@F1", _tasks), ("@F2", ["Yes", "No"]), ("@F3", ["Yes", "No"])], cf=_CHK("@F8"), ok_empty=["@F2"])]

# ---------------------------------------------------------------- 4.11.2 prompt builder: what goes wrong without each part
_pp2 = [("Role", "You are an Excel 2021 analyst.", "It may answer for Google Sheets or Python"),
        ("Context", "Table tSales has columns OrderDate, Store, Sales.", "It invents column names like Region or Amount"),
        ("Task", "Write one formula for total Sales for Ogui in March 2025.", "It cannot answer: nothing was asked"),
        ("Format", "Give the formula only, then one line explaining it.", "A long essay you have to dig through"),
        ("Constraints", "No Microsoft 365-only functions.", "It may use GROUPBY or LAMBDA, which Excel 2021 lacks")]
_g4112 = [[H("Part", span=2), None, H("Include?"), H("Text", span=6), None, None, None, None, None, H("Without it", span=4)]]
_inc0 = ["No", "No", "Yes", "No", "No"]
for k, (nm, tx, risk) in enumerate(_pp2):
    r = len(_g4112) + 1
    _g4112.append([C(nm, span=2), None, IN(_inc0[k]), C(tx, span=6, wrap=True), None, None, None, None, None,
                   CHK(f'=IF(@D{r}="Yes","✔",{_x("✘ " + risk)})', span=4)])
_g4112 += [[None],
           [SP("Prompt to paste"), None, None, None,
            OUT("=TRIM(" + "&".join(f'IF(@D{k + 2}="Yes",@E{k + 2}&" ","")' for k in range(5)) + ")", span=9, wrap=True, ans=_pp2[2][1])],
           [SP("Parts included"), None, None, None, OUT('=COUNTIF(@D2:@D6,"Yes")&" / 5"', ans="1 / 5")]]
I["4.11.2"] = [LV("Prompt structure: build it part by part", _g4112, [
    ("Read the prompt: only the task", "1 / 5: five ways the answer can go wrong are listed on the right"),
    ("Change @D3 (Context) to Yes", "✔ now it knows the real column names"),
    ("Change @D6 (Constraints) to Yes", "✔ no Microsoft 365-only functions"),
    ("Turn on Role and Format", "5 / 5: copy the prompt from the Prompt to paste cell into any AI tool"),
], reset="Reset: No, No, Yes, No, No in @D2:@D6", dv=[("@D2:@D6", ["Yes", "No"])], cf=_CHK("@K2:@K6"), heights={k: 30 for k in range(1, 6)} | {7: 48})]

# ---------------------------------------------------------------- 4.11.3 safe to paste? a privacy linter
_rec = "Adaeze Okafor, 08031234567, adaeze.okafor@gmail.com, Lekki, ₦240,000"
_sch = "Table tSales: OrderDate (date), Store (text), Category (text), Qty (whole number), Sales (₦)"
_g4113 = [[SP("Text you are about to paste"), None, None, None, IN(_rec, span=9, wrap=True)],
          [None],
          [SP("No email addresses"), None, None, None, CHK('=IF(ISNUMBER(SEARCH("@",@F1)),"✘ an email address: personal data","✔")', ans="✘ an email address: personal data")],
          [SP("No phone numbers"), None, None, None,
           CHK('=IF(SUMPRODUCT(--ISNUMBER(SEARCH({"080","081","070","090","091","+234"},@F1)))>0,"✘ looks like a phone number","✔")', ans="✘ looks like a phone number")],
          [SP("Describes columns and types"), None, None, None, CHK('=IF(AND(ISNUMBER(SEARCH("(",@F1)),ISNUMBER(SEARCH("table",@F1))),"✔ a schema: names and types, no records","✘ this is a record, not a schema")',
                                                                 ans="✘ this is a record, not a schema")],
          [None],
          [SP("Verdict"), None, None, None, OUT('=IF(COUNTIF(@F3:@F5,"✘*")=0,"Safe to paste","Do NOT paste")', ans="Do NOT paste")]]
I["4.11.3"] = [LV("Schema prompts: is this safe to paste?", _g4113, [
    ("Read the verdict", "Do NOT paste: a name, a phone number and an email"),
    ("Ask: 'What does the AI actually need to write the formula?'", "Only the table and column names, and their types"),
    (f"Replace @F1 with: {_sch}", "✔ ✔ ✔ Safe to paste"),
    ("Ask: 'The name is gone but the phone number stays. Safe?'", "No: one phone number identifies a person"),
], reset="Reset: paste the customer record back into @F1", cf=_CHK("@F3:@F5") + [("@F7", '@F7="Do NOT paste"', "bad"), ("@F7", '@F7="Safe to paste"', "good")], heights={0: 32})]

# ---------------------------------------------------------------- 4.11.4 test the AI's formula on data you can check
_O4 = _topic("4.11.4")["data"][0]["rows"]
_O4 = pd.DataFrame(_O4[1:], columns=_O4[0])
_o4 = lambda s, m: int(_O4[(_O4.Store == s) & (pd.to_datetime(_O4.OrderDate).dt.month == m)].Sales.sum())
_vers = ["A: SUMIFS with store and dates", "B: SUMIFS with store only", "C: COUNTIFS instead of SUMIFS"]
_stores4 = sorted(_O4.Store.unique())
_m4 = '(MATCH(@F2,{"Jan","Feb","Mar"},0))'
_g4114 = [[SP("Store"), None, None, None, IN("Ogui", span=2)],
          [SP("Month (2025)"), None, None, None, IN("Mar")],
          [SP("AI's formula"), None, None, None, IN(_vers[1], span=5)],
          [None],
          [SP("AI's answer"), None, None, None,
           OUT(f'=CHOOSE(MATCH(LEFT(@F3,1),{{"A","B","C"}},0),SUMIFS({{Sales:}},{{Store:}},@F1,{{OrderDate:}},">="&DATE(2025,{_m4},1),{{OrderDate:}},"<"&DATE(2025,{_m4}+1,1)),SUMIFS({{Sales:}},{{Store:}},@F1),COUNTIFS({{Store:}},@F1,{{OrderDate:}},">="&DATE(2025,{_m4},1),{{OrderDate:}},"<"&DATE(2025,{_m4}+1,1)))',
               "#,##0", ans=int(_O4[_O4.Store == "Ogui"].Sales.sum()))],
          [SP("Orders that match (to add by hand)"), None, None, None, OUT(f'=COUNTIFS({{Store:}},@F1,{{OrderDate:}},">="&DATE(2025,{_m4},1),{{OrderDate:}},"<"&DATE(2025,{_m4}+1,1))', "int", ans=2)],
          [SP("Your hand total (₦)"), None, None, None, IN(None, "#,##0")],
          [SP("Test"), None, None, None, CHK('=IF(@F7="","add the orders up by hand first",IF(@F7=@F5,"✔ the formula passes this test","✘ AI says "&TEXT(@F5,"#,##0")&", you say "&TEXT(@F7,"#,##0")&": find out who is wrong"))', span=8,
                                         ans="add the orders up by hand first")]]
I["4.11.4"] = [LV("AI formulas: test on data you can check by hand", _g4114, [
    ("Ask the class to find the Ogui March orders in the table above and add them. Type their total in @F7", f"₦{_o4('Ogui', 3):,} (275,500 + 9,800)"),
    ("Read the test", f"✘ the AI's version B says ₦{int(_O4[_O4.Store == 'Ogui'].Sales.sum()):,}: it forgot the dates"),
    ("Change @F3 to version C", "✘ 2: it counted the orders instead of adding the sales"),
    ("Change @F3 to version A", "✔ passes. Now change the store or month and test once more"),
], reset=f"Reset: Ogui in @F1; Mar in @F2; {_vers[1]} in @F3; delete @F7", dv=[("@F1", _stores4), ("@F2", ["Jan", "Feb", "Mar"]), ("@F3", _vers)], cf=_CHK("@F8"), ok_empty=["@F7"])]

# ---------------------------------------------------------------- 4.11.5 AI's SQL: reconcile one number with Excel
_O5 = _O4[pd.to_datetime(_O4.OrderDate).dt.month == 3].reset_index(drop=True)
_g4115 = [[SP("Store"), None, None, None, IN("Ogui", span=2)],
          [SP("From"), None, None, None, IN(dt.date(2025, 3, 1), "date")],
          [SP("To"), None, None, None, IN(dt.date(2025, 3, 31), "date")],
          [None],
          [SP("SQL to run on a copy"), None, None, None,
           OUT('="SELECT store, SUM(sales) AS total FROM orders WHERE store = \'"&@F1&"\' AND order_date BETWEEN \'"&TEXT(@F2,"yyyy-mm-dd")&"\' AND \'"&TEXT(@F3,"yyyy-mm-dd")&"\' GROUP BY store;"', span=9, wrap=True,
               ans="SELECT store, SUM(sales) AS total FROM orders WHERE store = 'Ogui' AND order_date BETWEEN '2025-03-01' AND '2025-03-31' GROUP BY store;")],
          [SP("The SQL returned (type)"), None, None, None, IN(275500, "#,##0")],
          [SP("Excel check (SUMIFS on the orders below)"), None, None, None, OUT("", "#,##0", ans=_o4("Ogui", 3))],
          [SP("Reconcile"), None, None, None, CHK('=IF(@F6=@F7,"✔ SQL and Excel agree","✘ off by "&TEXT(@F7-@F6,"#,##0")&": find the missing rows before you trust either")', span=8)],
          [None],
          [H("order_date", span=2), None, H("store", span=2), None, H("sales", span=2)]]
_a4115 = len(_g4115) + 1
for _, rw in _O5.iterrows():
    _g4115.append([C(pd.Timestamp(rw.OrderDate).date(), "date", span=2), None, C(rw.Store, span=2), None, C(int(rw.Sales), "#,##0", span=2)])
_b4115 = len(_g4115)
_g4115[6][4]["v"] = f'=SUMIFS(@F{_a4115}:@F{_b4115},@D{_a4115}:@D{_b4115},@F1,@B{_a4115}:@B{_b4115},">="&@F2,@B{_a4115}:@B{_b4115},"<="&@F3)'
I["4.11.5"] = [LV("AI's SQL: reconcile one number with Excel", _g4115, [
    ("Read the SQL the AI wrote", "Readable: the store, the dates, a SUM and a GROUP BY"),
    ("Read the reconcile line", "✘ the SQL gave 275,500, Excel 285,300: the 9,800 order on 18 March (in the list below) is missing"),
    ("Ask: 'Why might SQL miss it?'", "e.g. order_date stored as text in one row, or a time part on a datetime with BETWEEN. Run SELECT * for that store and month to see"),
    ("Type 285300 in @F6", "✔ agree: now the SQL can be reused"),
], reset="Reset: Ogui in @F1; 2025-03-01 and 2025-03-31 in @F2:@F3; 275500 in @F6", dv=[("@F1", sorted(_O5.Store.unique()))], cf=_CHK("@F8"), heights={4: 34})]

# ---------------------------------------------------------------- 4.11.6 check the AI's explanation against the formula
_lk = [("Lekki", "South-West"), ("Ogui", "South-East"), ("Garki", "North-Central"), ("Trans-Amadi", "South-South")]
_claims = [("MATCH(F2, B2:B50, 0) finds the row where the store name is", "Correct", "0 means exact match"),
           ("INDEX then returns the zone from that row", "Correct", "INDEX picks the value at that position"),
           ("If the store is not listed, MATCH picks the closest name", "Wrong", "With 0 it returns #N/A; no guessing"),
           ("IFERROR turns that #N/A into 'not found'", "Correct", "That is the job of IFERROR"),
           ("The formula is case-sensitive: 'ogui' will not match", "Wrong", "MATCH ignores case")]
_g4116, _n4116 = quiz(_claims, head=("The AI's explanation says", "Correct or wrong?", "Check", "Why"))
_r4116 = len(_g4116) + 2
_g4116 += [[None], [SP("Test it: look up a store"), None, None, None, IN("ogui", span=2)],
           [SP("IFERROR(INDEX(zone, MATCH(store, stores, 0)), \"not found\")"), None, None, None,
            OUT(f'=IFERROR(INDEX({{{",".join(_x(z) for _, z in _lk)}}},MATCH(@F{_r4116},{{{",".join(_x(s) for s, _ in _lk)}}},0)),"not found")', span=3, ans="South-East")],
           [SP("Stores in the lookup"), None, None, None, C(", ".join(s for s, _ in _lk), span=8)]]
I["4.11.6"] = [LV("Explaining formulas: check the AI's explanation", _g4116, [
    ("Read each claim. The class marks it Correct or Wrong", "A tick or the correction"),
    (f"Test the case claim: the lookup @F{_r4116} already says ogui in lower case", "South-East: ✘ the AI was wrong, MATCH ignores case"),
    (f"Type Ikeja in @F{_r4116}", "not found: ✘ no closest match, just IFERROR's message"),
    ("Ask: 'How do you check an explanation without trusting it?'", "Test each claim on a case where you know the answer"),
], reset=f"Reset: select @F2:@F{_n4116} and press Delete; ogui in @F{_r4116}", dv=[(f"@F2:@F{_n4116}", ["Correct", "Wrong"])], cf=_CHK(f"@H2:@H{_n4116}"))]

# ---------------------------------------------------------------- 4.11.7 fact-check the AI's summary
_ai = "Q2 sales rose 53% to ₦10.7m, driven by North-West, which grew 216% thanks to a new marketing campaign. South-South fell 91%."
_g4117 = [[SP("Facts you gave it"), None, None, None, C("Q2 sales ₦10,741,110, up 35% on Q1. South-South fell 91%. North-West grew 261%.", span=9, wrap=True)],
          [SP("AI's summary (edit it)"), None, None, None, IN(_ai, span=9, wrap=True)],
          [None],
          [SP("Growth is 35%"), None, None, None, CHK('=IF(ISNUMBER(SEARCH("35%",@F2)),"✔","✘ the growth figure is wrong (check for 53%: digits swapped)")', span=8, ans="✘ the growth figure is wrong (check for 53%: digits swapped)")],
          [SP("North-West is 261%"), None, None, None, CHK('=IF(ISNUMBER(SEARCH("261%",@F2)),"✔","✘ North-West figure is wrong")', span=8, ans="✘ North-West figure is wrong")],
          [SP("South-South is 91%"), None, None, None, CHK('=IF(ISNUMBER(SEARCH("91%",@F2)),"✔","✘ South-South figure missing or wrong")', span=8, ans="✔")],
          [SP("No invented causes"), None, None, None,
           CHK('=IF(SUMPRODUCT(--ISNUMBER(SEARCH({"thanks to","because","due to","campaign","driven by"},@F2)))>0,"✘ a cause you never gave it: delete it or prove it","✔")', span=8,
               ans="✘ a cause you never gave it: delete it or prove it")],
          [None],
          [SP("Errors left"), None, None, None, OUT('=COUNTIF(@F4:@F7,"✘*")', "int", ans=3)]]
I["4.11.7"] = [LV("AI narrative: check every number it writes", _g4117, [
    ("Read the AI's summary aloud. Ask: 'Would you send this?'", "Most say yes: it sounds professional"),
    ("Read the checks", "3 errors: 53% (swapped digits), 216% (swapped digits), and a 'marketing campaign' it made up"),
    ("Ask the class to dictate a fixed version. Type it in @F2", "0 errors left"),
    ("Ask: 'Which error is the most dangerous?'", "The invented cause: someone may fund another campaign because of it"),
], reset="Reset: paste the AI's original summary back into @F2", cf=_CHK("@F4:@F7"), heights={0: 30, 1: 46})]

# ---------------------------------------------------------------- 4.11.8 redact before you paste
_g4118 = [[H("Field", span=2), None, H("Real value (never paste)", span=4), None, None, None, H("What you paste instead", span=6)],
          [C("Name", span=2), None, IN("Adaeze Okafor", span=4), None, None, None, OUT('="Customer C-"&TEXT(LEN(@D2)*7+3,"000")', span=6, ans=f"Customer C-{len('Adaeze Okafor') * 7 + 3:03d}")],
          [C("Phone", span=2), None, IN("08031234567", span=4), None, None, None, OUT('=IF(LEN(@D3)<7,"(too short)",LEFT(@D3,3)&REPT("*",LEN(@D3)-7)&RIGHT(@D3,4))', span=6, ans="080****4567")],
          [C("Email", span=2), None, IN("adaeze.okafor@gmail.com", span=4), None, None, None, OUT('="(removed)"', span=6, ans="(removed)")],
          [C("Sales (₦)", span=2), None, IN(240000, "naira", span=4), None, None, None, OUT('=TEXT(ROUND(@D5,-4),"₦#,##0")&" (rounded)"', span=6, ans="₦240,000 (rounded)")],
          [None],
          [SP("Line you may paste"), None, None, None, OUT('=@H2&", phone "&@H3&", email "&@H4&", sales "&@H5', span=9, ans=f"Customer C-{len('Adaeze Okafor') * 7 + 3:03d}, phone 080****4567, email (removed), sales ₦240,000 (rounded)")],
          [SP("Name leaked?"), None, None, None, CHK('=IF(ISNUMBER(SEARCH(LEFT(@D2,FIND(" ",@D2&" ")-1),@F7)),"✘ the name is still in the line","✔ no name")')],
          [SP("Full phone leaked?"), None, None, None, CHK('=IF(ISNUMBER(SEARCH(@D3,@F7)),"✘ the full phone number is in the line","✔ masked")')]]
I["4.11.8"] = [LV("Confidential data: redact before you paste", _g4118, [
    ("Ask: 'Can we paste this customer into ChatGPT to analyse?'", "Not as it is: name, phone and email are personal data (NDPA 2023)"),
    ("Read the line you may paste", "An ID, a masked phone, no email, rounded sales: still useful for the analysis"),
    ("Type a learner's (made-up) name and phone in @D2:@D3", "The redacted line updates; both checks stay ✔"),
    ("Ask: 'Even redacted, which data should never go in at all?'", "Patient records, student records, salaries and passwords: use an approved internal tool or none"),
], reset="Reset: Adaeze Okafor, 08031234567, adaeze.okafor@gmail.com, 240000 in @D2:@D5", cf=_CHK("@F8:@F9"))]

# ---------------------------------------------------------------- 4.11.9 does that function exist in Excel 2021?
_f21 = ["SUMIFS", "COUNTIFS", "AVERAGEIFS", "XLOOKUP", "FILTER", "SORT", "UNIQUE", "SEQUENCE", "LET", "TEXTJOIN", "IFS", "SWITCH", "MAXIFS", "MINIFS", "XMATCH", "RANDARRAY",
        "INDEX", "MATCH", "VLOOKUP", "SUMPRODUCT", "IFERROR", "CONCAT", "FORECAST.LINEAR", "FORECAST.ETS"]
_f365 = ["LAMBDA", "TEXTSPLIT", "TEXTBEFORE", "TEXTAFTER", "VSTACK", "HSTACK", "GROUPBY", "PIVOTBY", "TAKE", "DROP", "CHOOSECOLS", "TOCOL", "MAP", "REDUCE", "IMAGE"]
_g4119 = [[SP("Function the AI used (no brackets)"), None, None, None, IN("TEXTSPLIT", span=3)],
          [None],
          [SP("In Excel 2021?"), None, None, None,
           CHK(f'=IF(ISNUMBER(MATCH(UPPER(TRIM(@F1)),{{{",".join(_x(f) for f in _f21)}}},0)),"✔ yes: safe for this course",IF(ISNUMBER(MATCH(UPPER(TRIM(@F1)),{{{",".join(_x(f) for f in _f365)}}},0)),"✘ Microsoft 365 only: #NAME? in Excel 2021","✘ not in either list: the AI may have invented it. Check Microsoft\'s function list"))',
               span=9, ans="✘ Microsoft 365 only: #NAME? in Excel 2021")],
          [SP("What to do"), None, None, None, OUT('=IF(LEFT(@F3,1)="✔","Test it on known data","Ask again: \'Use only Excel 2021 functions\', or rewrite it yourself")', span=9, ans="Ask again: 'Use only Excel 2021 functions', or rewrite it yourself")]]
I["4.11.9"] = [LV("AI limitations: does that function even exist?", _g4119, [
    ("Read TEXTSPLIT", "✘ Microsoft 365 only: in Excel 2021 the cell shows #NAME?"),
    ("Type XLOOKUP in @F1", "✔ yes"),
    ("Type SUMIFSX in @F1", "✘ not in either list: a typical invented function"),
    ("Type GROUPBY in @F1", "✘ 365 only. Ask: 'How would the AI know which Excel you have?' Only if your prompt says so (4.11.2)"),
], reset="Reset: TEXTSPLIT in @F1", cf=_CHK("@F3"))]

# ---------------------------------------------------------------- 4.11.10 the AI-assisted workflow: no step skipped
_wf = [("1. Draft with AI", "Done", "(nothing to show)"), ("2. Test on known data", "Skipped", "An untested formula goes into a report"),
       ("3. Control total ties", "Skipped", "Missing rows go unnoticed (4.12.3)"), ("4. Log what the AI did", "Skipped", "Nobody can check or repeat the work")]
_g41110 = [[H("Step", span=4), None, None, None, H("Status", span=2), None, H("Risk if skipped", span=6)]]
for k, (nm, stt, risk) in enumerate(_wf):
    r = len(_g41110) + 1
    _g41110.append([C(nm, span=4), None, None, None, IN(stt, span=2), None, CHK(f'=IF(@F{r}="Done","✔",{_x("✘ " + risk)})', span=6)])
_g41110 += [[None],
            [SP("Progress"), None, None, None, BAR('=REPT("█",COUNTIF(@F2:@F5,"Done")*5)&REPT("·",(4-COUNTIF(@F2:@F5,"Done"))*5)', span=4, ans="█" * 5 + "·" * 15)],
            [SP("Ready to share?"), None, None, None, CHK('=IF(COUNTIF(@F2:@F5,"Done")=4,"✔ drafted by AI, checked by you","✘ "&COUNTIF(@F2:@F5,"Skipped")&" step(s) skipped: not yet")', span=6)]]
I["4.11.10"] = [LV("An AI-assisted workflow: no step skipped", _g41110, [
    ("Read: drafted with AI, nothing else", "✘ 3 steps skipped: the most common way AI work goes wrong"),
    ("Ask: 'Which step takes longest?' Then change @F3 to Done", "Testing: usually longer than the draft. That is normal"),
    ("Change @F4 and @F5 to Done", "✔ ready to share"),
    ("Ask: 'If the AI saves 20 minutes and the checks take 10, was it worth it?'", "Yes: and the 10 minutes are what make it safe"),
], reset="Reset: Done, Skipped, Skipped, Skipped in @F2:@F5", dv=[("@F2:@F5", ["Done", "Skipped"])], cf=_CHK("@H2:@H5") + _CHK("@F8"))]


# ============================================================================================================== 4.12
_S12 = [("Lekki", "South-West", 4384550), ("Bodija", "South-West", 3310450), ("Ogui", "South-East", 3018700), ("Ikeja", "South-West", 2555700),
        ("Sabon Gari", "North-West", 1894500), ("Wuse", "North-Central", 1727200), ("Trans-Amadi", "South-South", 1155800), ("Garki", "North-Central", 652260)]
_tot12 = sum(v for _, _, v in _S12)

# ---------------------------------------------------------------- 4.12.1 real or hallucination?
_rh = ["Real", "Hallucination"]
_rows4121 = [("'AVERAGEIFS averages the cells that meet several conditions.'", "Real", "A real Excel function"),
             ("'Use =SUMWHERE(Sales, Store=\"Ogui\") to total Ogui.'", "Hallucination", "No such function: it sounds plausible"),
             ("'Your tSales table has a Region column.'", "Hallucination", "It has Store, not Region: it guessed"),
             ("'Q2 sales were up 35% on Q1.' (you gave it the numbers)", "Real", "Matches what you supplied"),
             ("'According to the NBS 2024 Retail Report, Lagos sales grew 12%.'", "Hallucination", "A confident source you cannot find: assume invented"),
             ("'XLOOKUP is available in Excel 2021.'", "Real", "Yes, since Excel 2021")]
_g4121, _n4121 = quiz(_rows4121, head=("The AI said", "Real or hallucination?", "Check", "Why"))
I["4.12.1"] = [LV("Hallucination: real or made up?", _g4121, [
    ("Read each AI statement in a confident voice. The class votes Real or Hallucination", "A tick, or the right answer and why"),
    ("Ask: 'Which ones sounded the most sure?'", "All of them: confidence tells you nothing about truth"),
    ("Ask: 'How do you check the NBS claim?'", "Find the report yourself. No source found = treat it as invented"),
], reset=f"Reset: select @F2:@F{_n4121} and press Delete", dv=[(f"@F2:@F{_n4121}", _rh)], cf=_CHK(f"@H2:@H{_n4121}"))]

# ---------------------------------------------------------------- 4.12.2 recalculate, reconcile: find the missing row
_g4122 = [[SP("The AI says total sales are (₦)"), None, None, None, IN(18046900, "#,##0")],
          [None],
          [SP("Recalculate: SUM of the table"), None, None, None, OUT("=SUM({Sales:})", "#,##0", ans=_tot12)],
          [SP("Gap"), None, None, None, OUT("=@F3-@F1", "+#,##0;-#,##0;0", ans=_tot12 - 18046900)],
          [SP("A row exactly equal to the gap"), None, None, None, OUT('=IF(@F4=0,"(no gap)",IFERROR(INDEX({Store:},MATCH(ABS(@F4),{Sales:},0)),"no single row: look for two, or a typo"))', span=6, ans="Garki")],
          [SP("Verdict"), None, None, None, CHK('=IF(@F4=0,"✔ the AI total ties","✘ "&IF(@F4>0,"short","over")&" by ₦"&TEXT(ABS(@F4),"#,##0")&IF(ISNUMBER(MATCH(ABS(@F4),{Sales:},0)),": it skipped "&@F5,""))', span=8)]]
I["4.12.2"] = [LV("Verify: recalculate and find the gap", _g4122, [
    ("Ask: 'The AI says ₦18,046,900. Do we trust it?' Read the recalculation", f"₦{_tot12:,}: ✘ short by ₦652,260"),
    ("Read the matching row", "Garki: exactly the gap. The AI dropped the last row"),
    ("Type 18699160 in @F1 (a different AI run)", f"Gap {_tot12 - 18699160:+,}: ✔ ties"),
    ("Type 17543360 in @F1", f"Short by ₦{_tot12 - 17543360:,}: Trans-Amadi this time. Same tool, different mistake"),
], reset="Reset: 18046900 in @F1", cf=_CHK("@F6"))]

# ---------------------------------------------------------------- 4.12.3 control total by zone: fill the AI's gaps
_zs = ["North-Central", "North-West", "South-East", "South-South", "South-West"]
_aiz = {"North-Central": 2379460, "North-West": 1894500, "South-East": 3018700, "South-South": None, "South-West": 10250700}
_srcz = {z: sum(v for _, zz, v in _S12 if zz == z) for z in _zs}
_g4123 = [[H("Zone", span=2), None, H("Source (SUMIFS)", span=2), None, H("AI's summary (type)", span=2), None, H("Difference", span=2)]]
for z in _zs:
    r = len(_g4123) + 1
    _g4123.append([C(z, span=2), None, OUT(f"=SUMIFS({{Sales:}},{{Zone:}},@B{r})", "#,##0", span=2, ans=_srcz[z]), None, IN(_aiz[z], "#,##0", span=2), None,
                   OUT(f'=IF(@F{r}="","missing",@F{r}-@D{r})', "+#,##0;-#,##0;0", span=2, ans="missing" if _aiz[z] is None else _aiz[z] - _srcz[z])])
_g4123 += [[C("Total", span=2), None, OUT("=SUM(@D2:@D6)", "#,##0", span=2, ans=_tot12), None, OUT("=SUM(@F2:@F6)", "#,##0", span=2, ans=sum(v for v in _aiz.values() if v)), None,
            OUT("=@F7-@D7", "+#,##0;-#,##0;0", span=2, ans=sum(v for v in _aiz.values() if v) - _tot12)],
           [None],
           [SP("Control total"), None, None, None, CHK('=IF(@H7=0,"✔ the summary ties to the source","✘ off by ₦"&TEXT(ABS(@H7),"#,##0")&": "&COUNTIF(@H2:@H6,"<>0")&" zone(s) to fix")', span=8)]]
I["4.12.3"] = [LV("Control totals: every summary must tie to the source", _g4123, [
    ("Read the totals", f"✘ the AI's summary is short by ₦{_tot12 - sum(v for v in _aiz.values() if v):,}"),
    ("Read the Difference column", "South-South is missing: the AI dropped a whole zone"),
    (f"Type {_srcz['South-South']} in @F5", "✔ ties"),
    ("Type 10250000 in @F6 (a rounding 'tidy-up')", "✘ off by ₦700: even a small difference means something changed"),
], reset="Reset: delete @F5; 10250700 in @F6", cf=_CHK("@F9") + [("@H2:@H6", '@H2="missing"', "bad")], ok_empty=["@F5"])]

# ---------------------------------------------------------------- 4.12.4 plausible but wrong: blank treated as zero
_sum7 = sum(v for s, _, v in _S12 if s != "Ogui")
_g4124 = [[SP("Treat Ogui's blank as"), None, None, None, IN("Zero (what the AI did)", span=3)],
          [SP("Ogui's real sales, once found (₦)"), None, None, None, IN(None, "#,##0")],
          [None],
          [SP("Stores with a number"), None, None, None, OUT("=COUNT({Sales:})", "int", ans=7)],
          [SP("Average, blank skipped (AVERAGE)"), None, None, None, OUT("=AVERAGE({Sales:})", "#,##0", ans=_sum7 / 7)],
          [SP("Average, blank as 0 (the AI: SUM ÷ 8)"), None, None, None, OUT("=SUM({Sales:})/8", "#,##0", ans=_sum7 / 8)],
          [SP("True average (with Ogui's real figure)"), None, None, None, OUT('=IF(@F2="","(find Ogui first)",(SUM({Sales:})+@F2)/8)', "#,##0", ans="(find Ogui first)")],
          [SP("The number you report"), None, None, None, OUT('=IF(@F2<>"",@F7,IF(LEFT(@F1,4)="Zero",@F6,@F5))', "#,##0", ans=_sum7 / 8)],
          [SP("Verdict"), None, None, None,
           CHK('=IF(@F2<>"","✔ the true average, from 8 real numbers",IF(LEFT(@F1,4)="Zero","✘ a zero that is not a zero: the average is "&TEXT(1-@F6/@F5,"0.0%")&" too low","✔ honest: average of 7, and say Ogui is missing"))', span=8)]]
I["4.12.4"] = [LV("Plausible but wrong: the blank that became zero", _g4124, [
    ("Ask: 'The AI says the average store made ₦1,960,058. Plausible?'", "Yes: it looks like a normal number. That is the danger"),
    ("Read the verdict", f"✘ Ogui's blank counted as ₦0: {1 - (_sum7 / 8) / (_sum7 / 7):.1%} too low"),
    ("Change @F1 to Missing (skip it)", f"₦{_sum7 / 7:,.0f}: honest, with a note that Ogui is missing"),
    ("Type 3018700 in @F2 (Ogui's figure turned up)", f"₦{(_sum7 + 3018700) / 8:,.0f}: the true average"),
], reset="Reset: Zero (what the AI did) in @F1; delete @F2", dv=[("@F1", ["Zero (what the AI did)", "Missing (skip it)"])], cf=_CHK("@F9"), ok_empty=["@F2"])]

# ---------------------------------------------------------------- 4.12.5 provenance log: fill every column
_lg = [(dt.date(2025, 7, 2), "ChatGPT", "SUMIFS for Ogui March", "Changed <= to < on the end date", "Hand total of 2 orders"),
       (dt.date(2025, 7, 3), "Copilot", "Zone summary of store sales", "Nothing", None),
       (None, None, None, None, None)]
_g4125 = [[H("Date", span=2), None, H("Tool", span=2), None, H("Prompt (short)", span=2), None, H("What I changed", span=2), None, H("How I checked", span=2), None, H("Complete", span=2)]]
for k, row in enumerate(_lg):
    r = len(_g4125) + 1
    n_ = sum(v is not None for v in row)
    _g4125.append([IN(row[0], "date", span=2), None, IN(row[1], span=2), None, IN(row[2], span=2, wrap=True), None, IN(row[3], span=2, wrap=True), None, IN(row[4], span=2, wrap=True), None,
                   OUT(f'=IF(COUNTA(@B{r}:@J{r})=0,"(unused)",IF(COUNTA(@B{r}:@J{r})=5,"✔ 5 / 5","✘ "&COUNTA(@B{r}:@J{r})&" / 5"))', span=2, ans="(unused)" if n_ == 0 else ("✔ 5 / 5" if n_ == 5 else f"✘ {n_} / 5"))])
_g4125 += [[None],
           [SP("Log status"), None, None, None, CHK('=IF(COUNTIF(@L2:@L4,"✘*")=0,"✔ every AI use can be traced and repeated","✘ "&COUNTIF(@L2:@L4,"✘*")&" entry(ies) incomplete: someone reviewing this cannot check it")', span=8)]]
I["4.12.5"] = [LV("Provenance: log every AI use", _g4125, [
    ("Read the log", "✘ row 2 says how it was changed but not how it was checked"),
    ("Ask: 'Why does how I checked matter most?'", "It is the evidence: without it, the reviewer has to redo the work"),
    ("Type 'Control total vs source' in @J3", "✔ both rows complete"),
    ("Ask the class for today's AI use (real or invented). Fill row 3", "5 / 5: a log anyone can audit"),
], reset="Reset: delete @J3 and @B4:@J4", cf=[("@L2:@L4", 'LEFT(@L2,1)="✔"', "good"), ("@L2:@L4", 'LEFT(@L2,1)="✘"', "bad")] + _CHK("@F6"),
    ok_empty=["@J3", "@B4", "@D4", "@F4", "@H4", "@J4"], heights={1: 30, 2: 30, 3: 30})]

# ---------------------------------------------------------------- 4.12.6 keep, fix or discard?
_g4126 = [[SP("Ties to the control total?"), None, None, None, IN("No")],
          [SP("Uses only Excel 2021 functions?"), None, None, None, IN("Yes")],
          [SP("Can you explain every step?"), None, None, None, IN("Yes")],
          [SP("Fixable in under 10 minutes?"), None, None, None, IN("Yes")],
          [None],
          [SP("Decision"), None, None, None,
           OUT('=IF(@F3="No","DISCARD",IF(@F2="No",IF(@F4="Yes","FIX","DISCARD"),IF(@F1="No",IF(@F4="Yes","FIX","DISCARD"),"KEEP")))', span=2, ans="FIX")],
          [SP("Why"), None, None, None,
           OUT('=IF(@F3="No","You cannot sign off what you cannot explain: start again",IF(AND(@F1="Yes",@F2="Yes"),"Passes the checks: keep it, and log it",IF(@F4="Yes","Fix it, then re-run every check","Faster to write it yourself than to repair it")))', span=9,
               ans="Fix it, then re-run every check")]]
I["4.12.6"] = [LV("Keep, fix or discard the AI's output?", _g4126, [
    ("Read: fails the control total, but explainable and quick to fix", "FIX, then re-run every check"),
    ("Change @F4 to No", "DISCARD: repairing it costs more than starting fresh"),
    ("Change @F4 back to Yes; change @F3 to No", "DISCARD: if you cannot explain it, you cannot defend it"),
    ("Set all four to Yes", "KEEP: and log it (4.12.5)"),
], reset="Reset: No, Yes, Yes, Yes in @F1:@F4", dv=[("@F1:@F4", ["Yes", "No"])],
    cf=[("@F6", '@F6="DISCARD"', "bad"), ("@F6", '@F6="KEEP"', "good"), ("@F6", '@F6="FIX"', "pick")])]

# ---------------------------------------------------------------- 4.12.7 is that a defence?
_rows4127 = [("'The AI said so.'", "No", "The AI is a tool; you are the analyst"),
             ("'I recalculated it and the control totals tie.'", "Yes", "Evidence you checked"),
             ("'Everyone in the office uses this tool.'", "No", "Popularity is not verification"),
             ("'My manager approved the prompt.'", "No", "Approving a prompt is not checking the answer"),
             ("'I logged the prompt, what I changed and how I checked it.'", "Yes", "A trail someone can audit"),
             ("'It was only a first draft.'", "No", "Not once it is in a report someone acts on")]
_g4127, _n4127 = quiz(_rows4127, head=("When the number turns out wrong, you say", "A defence?", "Check", "Why"))
I["4.12.7"] = [LV("Responsibility: is that a defence?", _g4127, [
    ("Read each line as if to an angry finance director. The class decides: a defence or not?", "A tick, or the answer and why"),
    ("Ask: 'What do the two Yes answers have in common?'", "Both are evidence of what you did, not of what the tool did"),
    ("Ask: 'Who signs the report?'", "You. 'The AI said so' is never a defence"),
], reset=f"Reset: select @F2:@F{_n4127} and press Delete", dv=[(f"@F2:@F{_n4127}", ["Yes", "No"])], cf=_CHK(f"@H2:@H{_n4127}"))]

# ---------------------------------------------------------------- 4.12.8 checklist: no tick without evidence
_ck = [("Recalculated key numbers", "Yes", "SUM = ₦18,699,160"), ("Control totals tie", "Yes", None), ("Functions exist in Excel 2021", "Yes", "Only SUMIFS, INDEX, MATCH"),
       ("No personal data was pasted", None, None), ("AI use logged", None, None)]
_g4128 = [[H("Check", span=4), None, None, None, H("Done?", span=1), H("Evidence", span=5), None, None, None, None, H("Status", span=3)]]
for nm, d_, ev in _ck:
    r = len(_g4128) + 1
    _g4128.append([C(nm, span=4), None, None, None, IN(d_), IN(ev, span=5), None, None, None, None,
                   CHK(f'=IF(@F{r}<>"Yes","✘ open",IF(TRIM(@G{r})="","✘ ticked without evidence","✔"))', span=3, ans="✘ open" if d_ != "Yes" else ("✔" if ev else "✘ ticked without evidence"))])
_g4128 += [[None],
           [SP("Checks still open"), None, None, None, OUT('=COUNTIF(@L2:@L6,"✘*")', "int", ans=3)],
           [SP("Progress"), None, None, None, BAR('=REPT("█",COUNTIF(@L2:@L6,"✔")*4)&REPT("·",COUNTIF(@L2:@L6,"✘*")*4)', span=5, ans="█" * 8 + "·" * 12)],
           [SP("Share it?"), None, None, None, CHK('=IF(@F8=0,"✔ all five done, with evidence","✘ not yet: "&@F8&" open")', span=6)]]
I["4.12.8"] = [LV("Verification checklist: no tick without evidence", _g4128, [
    ("Read the checklist", "3 open: two not done, and one ticked with no evidence"),
    ("Ask: 'Control totals tie: Yes. Evidence?' Type 'Zone summary = source, ₦18,699,160' in @G3", "✔"),
    ("Change @F5 and @F6 to Yes", "✘ ticked without evidence, twice: a tick alone proves nothing"),
    ("Add evidence in @G5 and @G6, e.g. 'Schema only, no records' and 'Log row 3'", "✔ all five: share it"),
], reset="Reset: delete @G3, @F5:@G6", dv=[("@F2:@F6", ["Yes", "No"])], cf=_CHK("@L2:@L6") + _CHK("@F10"), ok_empty=["@G3", "@F5", "@F6", "@G5", "@G6"])]


# ============================================================================================================== 4.13
_PT = _topic("4.13.2")["data"][0]["rows"]
_PT = pd.DataFrame(_PT[1:], columns=_PT[0])
_wards = sorted(_PT.Ward.unique())
_diags = sorted(_PT.Diagnosis.unique())

# ---------------------------------------------------------------- 4.13.1 what a breach can cost (NDPA 2023)
_g4131 = [[SP("Organisation's annual gross revenue (₦)"), None, None, None, IN(2000000000, "naira", span=2)],
          [SP("Type of data controller"), None, None, None, IN("Major importance", span=2)],
          [SP("Patient records exposed"), None, None, None, IN(30, "int")],
          [None],
          [SP("Fine floor for this type"), None, None, None, OUT('=IF(@F2="Major importance",10000000,2000000)', "naira", span=2, ans=10000000)],
          [SP("2% of revenue"), None, None, None, OUT("=0.02*@F1", "naira", span=2, ans=40000000)],
          [SP("Maximum fine: the higher of the two"), None, None, None, OUT("=MAX(@F5,@F6)", "naira", span=2, ans=40000000)],
          [SP("People harmed"), None, None, None, BAR('=REPT("👤",MIN(@F3,40))&IF(@F3>40," +"&TEXT(@F3-40,"#,##0"),"")', span=8, ans="👤" * 30)],
          [SP("What the fine does not cover"), None, None, None, C("Lost trust, patients who avoid the hospital, staff time, and the harm to each person", span=9, wrap=True)]]
I["4.13.1"] = [LV("Why ethics: what one breach can cost", _g4131, [
    ("Ask: 'A hospital leaks 30 patient records. Worst-case fine?' Take guesses, then read @F7", "₦40 million: 2% of ₦2 billion revenue, because that beats the ₦10 million floor"),
    ("Type 200000000 in @F1 (a smaller clinic)", "₦10 million: the floor applies"),
    ("Change @F2 to Ordinary; keep the small clinic", "₦4 million (2%) beats the ₦2 million floor"),
    ("Type 5000 in @F3", "The fine does not change with the count. But 5,000 people's diagnoses are out: the real harm is to them"),
], reset="Reset: 2000000000 in @F1; Major importance in @F2; 30 in @F3", dv=[("@F2", ["Major importance", "Ordinary"])], heights={8: 30})]

# ---------------------------------------------------------------- 4.13.2 classify each column
_cls = ["Direct identifier", "Indirect identifier", "Health data (PHI)"]
_rows4132 = [("PatientID", "Direct identifier", "Links straight to one person in hospital records"),
             ("Name", "Direct identifier", "Identifies the person on its own"),
             ("Phone", "Direct identifier", "One number = one person"),
             ("Age", "Indirect identifier", "Combined with ward, can single someone out"),
             ("Ward", "Indirect identifier", "Narrows down who it could be"),
             ("Diagnosis", "Health data (PHI)", "Extra-sensitive once linked to a person")]
_g4132, _n4132 = quiz(_rows4132, head=("Column of tPatients", "What kind of data?", "Check", "Why"))
I["4.13.2"] = [LV("Personal data: classify every column", _g4132, [
    ("Point at each column of tPatients. The class picks the kind of data", "A tick, or the right class and why"),
    ("Ask: 'Age on its own is harmless. True?'", "Not quite: age plus ward can point to one patient (see 4.13.3)"),
    ("Ask: 'Which column makes the others dangerous?'", "Diagnosis: once a person is identified, their health is exposed"),
], reset=f"Reset: select @F2:@F{_n4132} and press Delete", dv=[(f"@F2:@F{_n4132}", _cls)], cf=_CHK(f"@H2:@H{_n4132}"))]

# ---------------------------------------------------------------- 4.13.3 singling out: no names, still identifiable
_u = lambda cols: int((_PT.assign(band=_PT.Age // 10 * 10).groupby(cols)[cols[0]].transform("size") == 1).sum()) if cols else 0
_AGE_EX = 'COUNTIFS(tPatients[Age],tPatients[Age]{w})'
_AGE_BD = 'COUNTIFS(tPatients[Age],">="&FLOOR(tPatients[Age],10),tPatients[Age],"<"&FLOOR(tPatients[Age],10)+10{w})'
_WW = ',tPatients[Ward],tPatients[Ward]'
_g4133 = [[SP("Share Age as"), None, None, None, IN("Exact", span=2)],
          [SP("Share Ward?"), None, None, None, IN("Yes")],
          [SP("Name, Phone, PatientID"), None, None, None, C("removed", span=2)],
          [None],
          [SP("Patients who are the only one with their values"), None, None, None,
           OUT('=IF(@F1="Exact",SUMPRODUCT(--(IF(@F2="Yes",' + _AGE_EX.format(w=_WW) + ',' + _AGE_EX.format(w="") + ')=1)),'
               'IF(@F1="10-year band",SUMPRODUCT(--(IF(@F2="Yes",' + _AGE_BD.format(w=_WW) + ',' + _AGE_BD.format(w="") + ')=1)),'
               'IF(@F2="Yes",SUMPRODUCT(--(COUNTIF(tPatients[Ward],tPatients[Ward])=1)),0)))', "int", ans=_u(["Age", "Ward"]))],
          [SP("Out of"), None, None, None, OUT("=ROWS(tPatients[Age])", "int", ans=30)],
          [SP("Singled out"), None, None, None, BAR('=REPT("█",@F5)&REPT("·",@F6-@F5)', span=8, ans="█" * _u(["Age", "Ward"]) + "·" * (30 - _u(["Age", "Ward"])))],
          [SP("Verdict"), None, None, None, CHK('=IF(@F5=0,"✔ nobody can be singled out from these columns","✘ "&@F5&" patient(s) identifiable without a name: their diagnosis is exposed")', span=8, ans=f"✘ {_u(['Age', 'Ward'])} patient(s) identifiable without a name: their diagnosis is exposed")]]
I["4.13.3"] = [LV("Health data: no names, still identifiable", _g4133, [
    ("Ask: 'Names and phones are gone. Safe to share Age, Ward and Diagnosis?' Then read", f"✘ {_u(['Age', 'Ward'])} of 30 patients are the only one of their age in their ward"),
    ("Change @F1 to 10-year band", f"{_u(['band', 'Ward'])}: much better, still not safe"),
    ("Change @F2 to No", f"{_u(['band'])}: ✔ nobody stands out"),
    ("Ask: 'Who could recognise patient 44, Baobab, pneumonia?'", "A neighbour, a colleague, a relative who visited: that is how PHI leaks"),
], reset="Reset: Exact in @F1; Yes in @F2", dv=[("@F1", ["Exact", "10-year band", "Not shared"]), ("@F2", ["Yes", "No"])], cf=_CHK("@F8"))]

# ---------------------------------------------------------------- 4.13.4 data minimisation: keep only what the question needs
_qs = ["Cases by ward", "Average age by diagnosis", "Call patients for follow-up"]
_cols6 = ["PatientID", "Name", "Phone", "Age", "Ward", "Diagnosis"]
_need = {"Cases by ward": ["Ward", "Diagnosis"], "Average age by diagnosis": ["Age", "Diagnosis"], "Call patients for follow-up": ["PatientID", "Name", "Phone"]}
_g4134 = [[SP("The question"), None, None, None, IN(_qs[0], span=4)],
          [None],
          [H("Column", span=2), None, H("Keep?", span=2), None, H("Needed?", span=2), None, H("Check", span=6)]]
_a4134 = len(_g4134) + 1
for c in _cols6:
    r = len(_g4134) + 1
    nd = '{' + ','.join(_x("Yes" if c in _need[q] else "No") for q in _qs) + '}'
    _g4134.append([C(c, span=2), None, IN("Yes", span=2), None, OUT(f'=INDEX({nd},MATCH(@$F$1,{{{",".join(_x(q) for q in _qs)}}},0))', span=2, ans="Yes" if c in _need[_qs[0]] else "No"), None,
                   CHK(f'=IF(@D{r}=@F{r},"✔",IF(@D{r}="Yes","✘ not needed: delete it","✘ needed: keep it"))', span=6)])
_b4134 = len(_g4134)
_g4134 += [[None], [SP("Columns that should not be there"), None, None, None, OUT(f'=COUNTIFS(@D{_a4134}:@D{_b4134},"Yes",@F{_a4134}:@F{_b4134},"No")', "int", ans=4)]]
I["4.13.4"] = [LV("Data minimisation: keep only what the question needs", _g4134, [
    ("Read: every column kept for 'Cases by ward'", "✘ 4 columns are not needed, including names and phones"),
    (f"Ask the class which to delete. Change @D{_a4134}:@D{_b4134} to No as they say", "0: Ward and Diagnosis are enough"),
    ("Change @F1 to Call patients for follow-up", "Now names and phones ARE needed, and Diagnosis is not: the question decides"),
], reset=f"Reset: {_qs[0]} in @F1; Yes in @D{_a4134}:@D{_b4134}", dv=[("@F1", _qs), (f"@D{_a4134}:@D{_b4134}", ["Yes", "No"])], cf=_CHK(f"@H{_a4134}:@H{_b4134}"))]

# ---------------------------------------------------------------- 4.13.5 small-count suppression on a ward × diagnosis table
_g4135 = [[SP("Hide counts below"), None, None, None, IN(5, "int")],
          [None],
          [H("Ward", span=1)] + [H(d_) for d_ in _diags]]
_a4135 = len(_g4135) + 1
_ct = pd.crosstab(_PT.Ward, _PT.Diagnosis)
for w in _wards:
    r = len(_g4135) + 1
    row = [C(w)]
    for j, d_ in enumerate(_diags):
        n_ = int(_ct.loc[w, d_]) if d_ in _ct.columns else 0
        row.append(OUT(f'=IF(AND(COUNTIFS(tPatients[Ward],@B{r},tPatients[Diagnosis],{_x(d_)})>0,COUNTIFS(tPatients[Ward],@B{r},tPatients[Diagnosis],{_x(d_)})<@$F$1),"<"&@$F$1,COUNTIFS(tPatients[Ward],@B{r},tPatients[Diagnosis],{_x(d_)}))',
                       ans=(f"<5" if 0 < n_ < 5 else n_)))
    _g4135.append(row)
_b4135 = len(_g4135)
_last = "CDEFGHI"[len(_diags) - 1]
_nsup = int(((_ct > 0) & (_ct < 5)).sum().sum())
_g4135 += [[None],
           [SP("Cells hidden"), None, None, None, OUT(f'=SUMPRODUCT(--(LEFT(@C{_a4135}:@{_last}{_b4135},1)="<"))', "int", ans=_nsup)],
           [SP("Publishable?"), None, None, None, CHK('=IF(@F1>=5,"✔ no group smaller than "&@F1&" can be singled out","✘ a threshold under 5 can reveal individuals")', span=8)]]
I["4.13.5"] = [LV("Aggregation: hide the small counts", _g4135, [
    ("Read the table at threshold 5", f"{_nsup} cells show <5; only Obeche hypertension (11) and diabetes (5) can be published"),
    ("Ask: 'The one malaria case in Iroko: why hide it?'", "Anyone who knows a malaria patient was in Iroko now knows who it is"),
    ("Type 1 in @F1", "Every count shows: ✘ the table now reveals individuals"),
    ("Type 10 in @F1", "Only Obeche hypertension survives: safer, but less useful. The threshold is a trade-off"),
], reset="Reset: 5 in @F1", cf=[(f"@C{_a4135}:@{_last}{_b4135}", f'LEFT(@C{_a4135},1)="<"', "blue")] + _CHK(f"@F{_b4135 + 3}"))]

# ---------------------------------------------------------------- 4.13.6 purpose and consent
_pur = ["OK: same purpose", "Ask for consent first", "Not allowed"]
_rows4136 = [("Use ward counts to plan nurse rotas", "OK: same purpose", "Running the hospital is why the data was collected"),
             ("Send patients SMS adverts for a pharmacy partner", "Not allowed", "A new purpose they never agreed to; marketing needs consent"),
             ("Share named records with a university study", "Ask for consent first", "Research is a new purpose: ask first, or fully anonymise"),
             ("Remind diabetes patients of their next check-up", "OK: same purpose", "Part of their care"),
             ("Sell the phone list to a loan company", "Not allowed", "No lawful basis at all"),
             ("Publish ward totals with small counts hidden", "OK: same purpose", "Aggregated and anonymised (4.13.5)")]
_g4136, _n4136 = quiz(_rows4136, head=("Proposed use of tPatients", "Allowed?", "Check", "Why"))
I["4.13.6"] = [LV("Consent and purpose: is this use allowed?", _g4136, [
    ("Read each proposal. The class decides", "A tick, or the right answer and why"),
    ("Ask: 'The data is already in our system. Why can't we use it for anything?'", "People gave it for their care, not for any purpose: the purpose limits the use"),
    ("Ask: 'What is a lawful basis?'", "Consent, a contract, a legal duty, vital interests, a public task, or legitimate interest (NDPA s.25)"),
], reset=f"Reset: select @F2:@F{_n4136} and press Delete", dv=[(f"@F2:@F{_n4136}", _pur)], cf=_CHK(f"@H2:@H{_n4136}"))]

# ---------------------------------------------------------------- 4.13.7 fairness: the four-fifths check
_LN = [("Lagos", 240, 156), ("Oyo", 120, 70), ("Kano", 150, 48), ("Rivers", 110, 66), ("Borno", 60, 15)]
_g4137 = [[SP("Flag if a rate is below this share of the best"), None, None, None, IN(0.8, "pct0")],
          [None],
          [H("State", span=2), None, H("Applicants", span=1), H("Approved", span=1), H("Rate", span=1), H("÷ best", span=1), H("", span=4), None, None, None, H("Flag", span=3)]]
_a4137 = len(_g4137) + 1
_bestr = max(a / n for _, n, a in _LN)
for st, n_, a_ in _LN:
    r = len(_g4137) + 1
    _g4137.append([C(st, span=2), None, C(n_, "int"), IN(a_, "int"), OUT(f"=@E{r}/@D{r}", "0%", ans=a_ / n_), OUT(f"=@F{r}/MAX(@F${_a4137}:@F${_a4137 + 4})", "0%", ans=a_ / n_ / _bestr),
                   BAR(f'=REPT("█",ROUND(@F{r}*20,0))', span=4, ans="█" * int(a_ / n_ * 20 + .5)), None, None, None,
                   CHK(f'=IF(@G{r}<@$F$1,"✘ check for bias","✔")', span=3)])
_b4137 = len(_g4137)
_g4137 += [[None], [SP("States flagged"), None, None, None, OUT(f'=COUNTIF(@L{_a4137}:@L{_b4137},"✘*")', "int", ans=sum(a / n / _bestr < 0.8 for _, n, a in _LN))]]
I["4.13.7"] = [LV("Fairness: compare rates, not counts", _g4137, [
    ("Ask: 'Kano had 48 approvals, Borno 15. Which state is treated worst?' Then read the rates", "Borno 25%, Kano 32% vs Lagos 65%: both flagged (under 80% of the best)"),
    ("Ask: 'Does a flag prove the rule is unfair?'", "No: it says look closer. Maybe income or documents differ. But you must check before using the rule"),
    (f"Type 79 in @E{_a4137 + 2} (Kano approvals)", "53%, which is 81% of Lagos's 65%: the flag just clears. Kano needed 31 more approvals out of 150"),
    ("Type 45% in @F1", "Only Borno flagged: whoever picks the threshold decides who counts as treated unfairly"),
], reset=f"Reset: 80% in @F1; 156, 70, 48, 66, 15 in @E{_a4137}:@E{_b4137}", cf=_CHK(f"@L{_a4137}:@L{_b4137}"))]

# ---------------------------------------------------------------- 4.13.8 retention: when must this file be deleted?
_g4138 = [[SP("Data collected on"), None, None, None, IN(dt.date(2019, 3, 1), "date")],
          [SP("Keep for (years, from the policy)"), None, None, None, IN(5, "int")],
          [SP("Today"), None, None, None, IN(dt.date(2025, 7, 4), "date")],
          [SP("File encrypted with a password?"), None, None, None, IN("No")],
          [SP("Sent by email as raw records?"), None, None, None, IN("Yes")],
          [None],
          [SP("Delete by"), None, None, None, OUT("=EDATE(@F1,12*@F2)", "date", ans=dt.datetime(2024, 3, 1))],
          [SP("Status"), None, None, None, CHK('=IF(@F3>@F7,"✘ "&TEXT(@F3-@F7,"#,##0")&" days overdue: delete or anonymise now","✔ within the retention period ("&TEXT(@F7-@F3,"#,##0")&" days left)")', span=8)],
          [SP("Handling"), None, None, None, CHK('=IF(AND(@F4="Yes",@F5="No"),"✔ encrypted, and never emailed raw","✘ "&IF(@F4<>"Yes","not encrypted; ","")&IF(@F5="Yes","raw records went by email",""))', span=8)]]
I["4.13.8"] = [LV("Retention and secure handling", _g4138, [
    ("Read the status", "✘ overdue since March 2024: keeping data longer than needed is a breach in itself"),
    ("Type 7 in @F2 (a longer policy)", "✔ within the period, until 2026"),
    ("Read the handling line", "✘ not encrypted, and emailed raw"),
    ("Change @F4 to Yes and @F5 to No", "✔ File > Info > Protect Workbook > Encrypt with Password; share a link with access control instead of an attachment"),
], reset="Reset: 2019-03-01, 5, 2025-07-04 in @F1:@F3; No in @F4; Yes in @F5", dv=[("@F4:@F5", ["Yes", "No"])], cf=_CHK("@F8:@F9"))]

# ---------------------------------------------------------------- 4.13.9 governance: least-privilege access review
_acc = ["None", "Aggregated only", "Full records"]
_ppl = [("Data owner (Head of Records)", "Full records", "Full records"), ("Analyst (ward reports)", "Full records", "Aggregated only"),
        ("Intern", "Full records", "None"), ("IT administrator", "Full records", "Full records"), ("Marketing officer", "Aggregated only", "None")]
_g4139 = [[H("Person", span=4), None, None, None, H("Has (type)", span=2), None, H("Needs", span=2), None, H("Review", span=4)]]
for nm, has, need in _ppl:
    r = len(_g4139) + 1
    _g4139.append([C(nm, span=4), None, None, None, IN(has, span=2), None, C(need, span=2), None,
                   CHK(f'=IF(@F{r}=@H{r},"✔",IF(MATCH(@F{r},{{"None","Aggregated only","Full records"}},0)>MATCH(@H{r},{{"None","Aggregated only","Full records"}},0),"✘ too much: reduce","✘ too little: they cannot do the job"))', span=4)])
_g4139 += [[None], [SP("Accounts to fix"), None, None, None, OUT('=COUNTIF(@J2:@J6,"✘*")', "int", ans=3)],
           [SP("Access log kept?"), None, None, None, IN("No")],
           [SP("Governance"), None, None, None, CHK('=IF(AND(@F8=0,@F9="Yes"),"✔ named owner, least privilege, and a log","✘ not yet")', span=6)]]
I["4.13.9"] = [LV("Governance: who should see what?", _g4139, [
    ("Read the review", "3 accounts with more access than the job needs: the intern can see every diagnosis"),
    ("Ask the class to fix each one. Change @F3, @F4 and @F6", "0 to fix"),
    ("Change @F9 to Yes", "✔ a named owner, least privilege, and a log of who used what"),
    ("Ask: 'Why does the analyst only need aggregated data?'", "Ward reports need counts, not names (4.13.4)"),
], reset="Reset: Full records in @F2:@F5; Aggregated only in @F6; No in @F9", dv=[("@F2:@F6", _acc), ("@F9", ["Yes", "No"])], cf=_CHK("@J2:@J6") + _CHK("@F10"))]


# ============================================================================================================== 4.14
# ---------------------------------------------------------------- 4.14.1 is this benchmark fit to compare with?
_bm = [("A: ALOS, 2024 full year, all patients incl. maternity", "ALOS", "Year", "All patients"),
       ("B: ALOS, 2024 full year, adults on general wards", "ALOS", "Year", "Adults, general wards"),
       ("C: ALOS, 2025 Q1, adults on general wards", "ALOS", "Q1 2025", "Adults, general wards"),
       ("D: Bed occupancy, 2025 Q1, adults on general wards", "Occupancy", "Q1 2025", "Adults, general wards")]
_bml = [b[0] for b in _bm]
_pick = lambda k: "{" + ",".join(_x(b[k]) for b in _bm) + "}"
_bmM = "MATCH(@F2,{" + ",".join(_x(b) for b in _bml) + "},0)"
_g4141 = [[SP("Ours"), None, None, None, C("ALOS (days) · 2025 Q1 · adults on general wards", span=8)],
          [SP("Benchmark offered"), None, None, None, IN(_bml[0], span=8)],
          [None],
          [SP("Same metric?"), None, None, None, CHK(f'=IF(INDEX({_pick(1)},{_bmM})="ALOS","✔ same definition","✘ a different measure: not comparable at all")', span=8)],
          [SP("Same period?"), None, None, None, CHK(f'=IF(INDEX({_pick(2)},{_bmM})="Q1 2025","✔ same quarter","✘ a different period: seasons and changes in practice differ")', span=8)],
          [SP("Same population?"), None, None, None, CHK(f'=IF(INDEX({_pick(3)},{_bmM})="Adults, general wards","✔ same patients","✘ different patients: maternity stays are short and pull the average down")', span=8)],
          [None],
          [SP("Fitness"), None, None, None, OUT('=COUNTIF(@F4:@F6,"✔*")&" / 3"', ans="1 / 3")],
          [SP("Use it?"), None, None, None, CHK('=IF(COUNTIF(@F4:@F6,"✔*")=3,"✔ fit to compare",IF(LEFT(@F4,1)="✘","✘ a different measure: find another benchmark",IF(COUNTIF(@F4:@F6,"✔*")=2,"✘ not as it is: usable with a clear caveat","✘ find a better benchmark")))', span=8)]]
I["4.14.1"] = [LV("Benchmark fitness: definition, period, population", _g4141, [
    ("Ask: 'Which benchmark would you compare our ALOS with?' Take a vote, then read A", "1 / 3: the same measure, but a different year and patients"),
    ("Change @F2 to B", "2 / 3: usable with a caveat about the year"),
    ("Change @F2 to C", "✔ 3 / 3: a perfect match, and rare in real life"),
    ("Change @F2 to D", "✘ a different measure: no caveat can fix that"),
], reset=f"Reset: {_bml[0]} in @F2", dv=[("@F2", _bml)], cf=_CHK("@F4:@F6") + _CHK("@F9"))]

# ---------------------------------------------------------------- 4.14.2 extract from the PDF, then re-add to verify
_g4142 = [[H("Ward type", span=2), None, H("Typed from the PDF", span=2)],
          [C("Medical", span=2), None, IN(5.2, "0.0", span=2)],
          [C("Surgical", span=2), None, IN(8.4, "0.0", span=2)],
          [C("Maternity", span=2), None, IN(2.5, "0.0", span=2)],
          [C("Paediatric", span=2), None, IN(3.9, "0.0", span=2)],
          [None],
          [SP("Our average of the rows"), None, None, None, OUT("=AVERAGE(@D2:@D5)", "0.00", ans=(5.2 + 8.4 + 2.5 + 3.9) / 4)],
          [SP("The PDF's own total row says"), None, None, None, C(4.1, "0.0")],
          [SP("Verify"), None, None, None, CHK('=IF(ROUND(@F7,2)=@F8,"✔ the copy matches the PDF","✘ off by "&TEXT(@F7-@F8,"+0.00;-0.00")&": a figure was mis-typed. Check each against the PDF")', span=8)],
          [SP("Which row? Read each against the PDF"), None, None, None, C("Medical 5.2 · Surgical 4.8 · Maternity 2.5 · Paediatric 3.9", span=8)]]
I["4.14.2"] = [LV("Extract and verify: re-add the PDF's figures", _g4142, [
    ("Read the verify line", "✘ the average is 5.00, the PDF says 4.1: something was typed wrong"),
    ("Ask the class to compare each row with the PDF line", "Surgical: 8.4 typed, 4.8 in the PDF. Digits swapped"),
    ("Type 4.8 in @D3", "✔ 4.10: the copy matches"),
    ("Ask: 'Why check against the PDF's own total, not just re-read?'", "Your eyes repeat the same mistake; the arithmetic does not"),
], reset="Reset: 8.4 in @D3", cf=_CHK("@F9"))]

# ---------------------------------------------------------------- 4.14.3 put both on the same period (and size)
_g4143 = [[H("Month (Q1 2025)", span=2), None, H("Our admissions", span=2)],
          [C("Jan", span=2), None, IN(24, "int", span=2)],
          [C("Feb", span=2), None, IN(16, "int", span=2)],
          [C("Mar", span=2), None, IN(20, "int", span=2)],
          [None],
          [SP("Benchmark figure"), None, None, None, IN(220, "int")],
          [SP("The benchmark is per"), None, None, None, IN("year")],
          [SP("Compare as"), None, None, None, IN("Raw (no conversion)", span=3)],
          [None],
          [SP("Ours, per month"), None, None, None, OUT("=AVERAGE(@D2:@D4)", "0.0", ans=20.0)],
          [SP("Ours, on the benchmark's period"), None, None, None,
           OUT('=IF(@F8="Raw (no conversion)",SUM(@D2:@D4),@F10*CHOOSE(MATCH(@F7,{"year","quarter","month"},0),12,3,1))', "0", ans=60)],
          [SP("Gap vs benchmark"), None, None, None, OUT("=@F11/@F6-1", "+0%;-0%", ans=60 / 220 - 1)],
          [SP("Verdict"), None, None, None, CHK('=IF(@F8="Raw (no conversion)","✘ a quarter against a year: of course we look tiny","✔ like with like: "&TEXT(@F12,"+0%;-0%")&" vs the benchmark")', span=8)]]
I["4.14.3"] = [LV("Same period before you compare", _g4143, [
    ("Ask: 'We had 60 admissions; the benchmark hospital has 220. Are we failing?' Read the raw gap", "−73%: ✘ but that is one quarter against a full year"),
    ("Change @F8 to Converted", f"Annualised 240: {240 / 220 - 1:+.0%}. We are slightly busier, not failing"),
    ("Change @F7 to quarter and type 55 in @F6", f"Same idea: our quarter is 60 against their 55, {60 / 55 - 1:+.0%}"),
    ("Ask: 'What else must match besides the period?'", "Size: both are 40-bed hospitals, or compare per bed"),
], reset="Reset: 24, 16, 20 in @D2:@D4; 220 in @F6; year in @F7; Raw (no conversion) in @F8",
    dv=[("@F7", ["year", "quarter", "month"]), ("@F8", ["Raw (no conversion)", "Converted"])], cf=_CHK("@F13"))]

# ---------------------------------------------------------------- 4.14.4 missing wards: report the gap and the range
_g4144 = [[H("Ward", span=2), None, H("ALOS (days)", span=2)],
          [C("Baobab", span=2), None, IN(None, "0.0", span=2)],
          [C("Iroko", span=2), None, IN(5.6, "0.0", span=2)],
          [C("Mahogany", span=2), None, IN(10.6, "0.0", span=2)],
          [C("Obeche", span=2), None, IN(None, "0.0", span=2)],
          [None],
          [SP("If a missing ward is as low as"), None, None, None, IN(2.9, "0.0")],
          [SP("… or as high as"), None, None, None, IN(10.9, "0.0")],
          [None],
          [SP("Missing share"), None, None, None, OUT("=COUNTBLANK(@D2:@D5)/ROWS(@D2:@D5)", "0%", ans=0.5)],
          [SP("Average of what we have"), None, None, None, OUT('=IF(COUNT(@D2:@D5)=0,"(no data)",AVERAGE(@D2:@D5))', "0.0", ans=8.1)],
          [SP("Could really be"), None, None, None,
           OUT('=TEXT((SUM(@D2:@D5)+COUNTBLANK(@D2:@D5)*@F7)/4,"0.0")&" to "&TEXT((SUM(@D2:@D5)+COUNTBLANK(@D2:@D5)*@F8)/4,"0.0")&" days"', span=4, ans="5.5 to 9.5 days")],
          [SP("Report line"), None, None, None,
           OUT('="ALOS "&TEXT(@F11,"0.0")&" days from "&COUNT(@D2:@D5)&" of 4 wards ("&TEXT(@F10,"0%")&" missing); could be "&@F12', span=9, ans="ALOS 8.1 days from 2 of 4 wards (50% missing); could be 5.5 to 9.5 days")],
          [SP("Safe to publish as a single number?"), None, None, None, CHK('=IF(@F10<=0.25,"✔ little missing","✘ too much missing: give the range, not one number")', span=8)]]
I["4.14.4"] = [LV("Missing data: say how much, and what it could mean", _g4144, [
    ("Read the average", "8.1 days, from only 2 of 4 wards: ✘ half the hospital is missing"),
    ("Read 'Could really be'", "5.5 to 9.5 days: the honest answer is a range"),
    ("Type 4.2 in @D2 (Baobab arrives)", "3 of 4 wards, 25% missing: ✔ the range narrows"),
    ("Ask: 'Why not just divide by 4 and treat the blanks as 0?'", "That claims two wards discharge patients instantly (the 4.12.4 trap)"),
], reset="Reset: delete @D2 and @D5; 2.9 in @F7; 10.9 in @F8", cf=_CHK("@F14"), ok_empty=["@D2", "@D5"])]

# ---------------------------------------------------------------- 4.14.5 the decision memo, built from live numbers
_cav = ["Benchmark is surgical only and a different year", "None needed", "The benchmark is from a private hospital abroad"]
_dec = ["Audit discharge delays in Mahogany (10.6 days) before setting a target", "Tell the wards to cut ALOS by 43% this quarter", "Do nothing"]
_g4145 = [[SP("Our ALOS (days)"), None, None, None, IN(6.88, "0.00")],
          [SP("Discharges behind it"), None, None, None, IN(60, "int")],
          [SP("Benchmark ALOS (days)"), None, None, None, IN(4.8, "0.0")],
          [SP("Caveat"), None, None, None, IN(_cav[1], span=8)],
          [SP("Decision"), None, None, None, IN(_dec[1], span=8)],
          [None],
          [SP("Finding"), None, None, None, OUT('="Our ALOS is "&TEXT(@F1,"0.0")&" days ("&@F2&" discharges, Q1 2025)."', span=9, ans="Our ALOS is 6.9 days (60 discharges, Q1 2025).")],
          [SP("Comparison"), None, None, None, OUT('="Benchmark "&TEXT(@F3,"0.0")&" days: we are "&TEXT(ABS(@F1/@F3-1),"0%")&IF(@F1>@F3," longer."," shorter.")', span=9, ans="Benchmark 4.8 days: we are 43% longer.")],
          [SP("Caveat"), None, None, None, OUT('=@F4&"."', span=9, ans=_cav[1] + ".")],
          [SP("Decision"), None, None, None, OUT('=@F5&"."', span=9, ans=_dec[1] + ".")],
          [None],
          [SP("Has a caveat"), None, None, None, CHK(f'=IF(@F4={_x(_cav[0])},"✔ the limits are on the table",IF(@F4={_x(_cav[1])},"✘ every benchmark needs one","✘ true maybe, but name the real mismatch (type and year)"))', span=8)],
          [SP("Decision fits the evidence"), None, None, None, CHK(f'=IF(@F5={_x(_dec[0])},"✔ investigate first, then set a target",IF(@F5={_x(_dec[2])},"✘ a 43% gap needs some action","✘ too strong for an imperfect benchmark"))', span=8)]]
I["4.14.5"] = [LV("The decision memo: finding, comparison, caveat, decision", _g4145, [
    ("Read the memo", "✘ no caveat, and a decision far stronger than the evidence"),
    (f"Change @F4 to: {_cav[0]}", "✔ the reader knows how far to trust the comparison"),
    (f"Change @F5 to the Mahogany audit", "✔ a proportionate next step"),
    ("Type 5.1 in @F1", "The memo rewrites itself: 6% longer. Ask: 'Is a 6% gap worth an audit?'"),
], reset=f"Reset: 6.88, 60, 4.8 in @F1:@F3; {_cav[1]} in @F4; {_dec[1]} in @F5", dv=[("@F4", _cav), ("@F5", _dec)], cf=_CHK("@F12:@F13"))]


LIVE = {k: (v if isinstance(v, dict) else dict(live=v)) for k, v in I.items()}
